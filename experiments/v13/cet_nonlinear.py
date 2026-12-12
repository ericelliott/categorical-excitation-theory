"""Discover subset-response order and test conditional composition, without QM.
Usage: python cet_nonlinear.py build ARCHIVE V11 V12; python cet_nonlinear.py test ARCHIVE V12 RESULTS
Requires numpy and libarchive. No Delft or position-scan outcomes are read.
"""
from dataclasses import dataclass
from pathlib import Path
import hashlib, io, json, re, sys
import numpy as np
from hoi_extract import members
from cet_discover import PhysicalField
from cet_one_field import Lens

TRAIN=range(640,700); VALID=range(700,720); TEST=range(720,741)
PAT=re.compile(r'/fixedZ/cycle(\d+)_pos_idx0_state_idx(\d+)\.txt$')
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load_cycles(archive,cycles):
    wanted=set(cycles); data={c:{} for c in wanted}
    def eligible(n):
        m=PAT.search(n);return bool(m and int(m[1]) in wanted)
    for name,raw in members(archive,eligible):
        cycle=int(PAT.search(name)[1]);s=raw.decode();match=re.search(r'^# state: \[([01]), ([01]), ([01])\]',s,re.M)
        if not match:raise ValueError(name)
        mask=sum(int(b)<<i for i,b in enumerate(match.groups())); assert mask not in data[cycle]
        d=np.loadtxt(io.StringIO(s),delimiter=';',comments='#');assert d.shape==(500,2) and np.isfinite(d).all() and np.all(d[:,1]>=0)
        assert re.search(r'^# pos \(mm\): 0\.0000\s*$',s,re.M)
        data[cycle][mask]=float(d[:,1].mean())
    assert all(set(row)==set(range(8)) for row in data.values())
    return np.array([[data[c][s] for s in range(8)] for c in sorted(wanted)])

def mobius(y):
    y=np.asarray(y); return np.stack([sum((-1)**((s^t).bit_count())*y[...,t] for t in range(8) if t&s==t) for s in range(8)],axis=-1)
def reconstruct(c,degree=3):
    return np.array([sum(c[t] for t in range(8) if t&s==t and t.bit_count()<=degree) for s in range(8)])
def pairwise_predict(y):return y[...,3]+y[...,5]+y[...,6]-y[...,1]-y[...,2]-y[...,4]+y[...,0]
def mae(x):return float(np.mean(abs(x)))

@dataclass(frozen=True)
class UnifiedField:
    inherited: PhysicalField
    coefficients: tuple
    degree: int
    archive_hash: str
    @property
    def provenance(self):return self.inherited.provenance
    @classmethod
    def load(cls,path):
        d=json.loads(Path(path).read_text());n=d['nonlinear_subset'];return cls(PhysicalField.load(path),tuple(n['coefficients']),n['selected_degree'],n['archive_sha256'])
    def read(self,theta):
        kind,*args=theta
        if kind=='nonlinear_subset':
            mask,degree=args;return float(sum(c for t,c in enumerate(self.coefficients) if t&mask==t and t.bit_count()<=degree))
        if kind=='nonlinear_conditional':
            known,degree=args
            if len(known)!=7:raise ValueError('seven lower-order measurements required')
            p=pairwise_predict(np.array([*known,0.]))
            return float(p+(self.coefficients[7] if degree==3 else 0.))
        return self.inherited.read(theta)

def build(archive,previous,out):
    train=load_cycles(archive,TRAIN);val=load_cycles(archive,VALID)
    coeff=mobius(train).mean(0);assert np.allclose(reconstruct(coeff),train.mean(0))
    candidates={str(k):mae(pairwise_predict(val)+(coeff[7] if k==3 else 0)-val[:,7]) for k in (2,3)}
    degree=min((2,3),key=lambda k:(candidates[str(k)],k))
    d=json.loads(Path(previous).read_text());d['status']='partial candidate; nonlinear apparatus response added; no intrinsic unification';d['nonlinear_subset']=dict(archive_sha256=sha(archive),previous_field_sha256=sha(previous),protocol_sha256=sha(Path(__file__).with_name('protocol.md')),coefficients=coeff.tolist(),selected_degree=degree,validation_conditional_mae_mW=candidates,split={'train':[640,699],'validation':[700,719],'test':[720,740]},measurement='cycle mean optical power mW; state labels from header',scope='fixed position only; empirical effective response, not intrinsic field law')
    Path(out).write_text(json.dumps(d,indent=2)+'\n');return d['nonlinear_subset']

def gram(y):
    c=mobius(y);g=np.diag(c[[1,2,4]]);g[0,1]=g[1,0]=c[3]/2;g[0,2]=g[2,0]=c[5]/2;g[1,2]=g[2,1]=c[6]/2;return g

def test(archive,field,out,loaded=None):
    before=sha(field); f=UnifiedField.load(field) if loaded is None else loaded;assert (f.prior.archive_hash if loaded is not None else f.archive_hash)==sha(archive)
    y=load_cycles(archive,TEST);lens=Lens(f,('nonlinear_subset',0,0));assert lens.set(('nonlinear_subset',1,1)).field is f
    c=mobius(y);assert np.allclose(np.stack([reconstruct(row) for row in c]),y)
    pred={str(k):np.array([lens.set(('nonlinear_conditional',tuple(row[:7]),k)).read() for row in y]) for k in (2,3)}
    base=lens.set(('nonlinear_subset',7,3)).read();unc={str(k):mae(np.array([lens.set(('nonlinear_subset',s,k)).read() for s in range(8)])-y) for k in (1,2,3)}
    eig=np.linalg.eigvalsh(np.stack([gram(row) for row in y]));g=gram(y.mean(0));i3=c[:,7];rng=np.random.default_rng(20261212);ci={}
    for k in (3,5,7):
        starts=rng.integers(0,len(i3)-k+1,size=(10000,int(np.ceil(len(i3)/k))));samples=i3[(starts[...,None]+np.arange(k)).reshape(10000,-1)[:,:len(i3)]].mean(1);ci[str(k)]=np.quantile(samples,[.025,.975]).tolist()
    result=dict(field_sha256=before,archive_sha256=(f.prior.archive_hash if loaded is not None else f.archive_hash),n_cycles=len(y),n_power_readings=int(y.size*500),selected_degree=(f.prior.degree if loaded is not None else f.degree),train_i3_mW=(f.prior.coefficients[7] if loaded is not None else f.coefficients[7]),test_i3_mean_mW=float(i3.mean()),test_i3_range_mW=[float(i3.min()),float(i3.max())],test_i3_by_cycle_mW=i3.tolist(),test_i3_block_means_mW=[float(a.mean()) for a in np.split(i3,3)],descriptive_block_bootstrap_95pct_mW=ci,conditional_mae_mW={k:mae(p-y[:,7]) for k,p in pred.items()},constant_all_open_mae_mW=mae(base-y[:,7]),unconditional_all_states_mae_mW=unc,test_mean_power_mW=y.mean(0).tolist(),gram_of_mean=g.tolist(),gram_of_mean_eigenvalues_mW=np.linalg.eigvalsh(g).tolist(),non_psd_cycles=int(np.sum(eig[:,0]<-1e-8)),smallest_eigenvalue_range_mW=[float(eig[:,0].min()),float(eig[:,0].max())],interpretation='effective nonlinear response only; no quantum violation or intrinsic transfer; test conditional on seven lower-order powers; block bootstrap descriptive under dependence assumptions; degree 3 unconditional is a saturated table')
    assert sha(field)==before; Path(out).write_text(json.dumps(result,indent=2)+'\n');return result
if __name__=='__main__':
    action,*args=sys.argv[1:];print(json.dumps({'build':build,'test':test}[action](*args),indent=2))
