"""Shared relational measure from compatible complete polarization sections. No QM equations."""
import hashlib,json,sys,time,zipfile
from dataclasses import dataclass,replace
from pathlib import Path
import numpy as np
from cet_nonlinear import UnifiedField

BASIS=('HV','DA','RL'); N=35
TRAIN=tuple((i,j) for i in range(3) for j in range(3) if i>=j)
VAL=((0,1),); TEST=((0,2),(1,2))

def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def dump(p,d):Path(p).write_text(json.dumps(d,separators=(',',':'))+'\n')
def load(archive,blocks):
    out={}
    with zipfile.ZipFile(archive) as z:
        prefix='dataset/Polarisation Resolved TOFS/JSI_'
        for i,j in blocks:
            a=np.empty((2,2,N,N))
            for u,x in enumerate(BASIS[i]):
                for v,y in enumerate(BASIS[j]):
                    raw=z.read(prefix+x+y+'.csv').decode().replace('\n',',').rstrip(',\r')
                    b=np.fromstring(raw,sep=',').reshape(700,700)
                    assert np.isfinite(b).all() and (b>=0).all()
                    a[u,v]=b.reshape(N,20,N,20).sum((1,3))
            assert a.sum()>0
            out[i,j]=a/a.sum()
    return out

def moments(p):return p.sum((0,1)),p[0].sum(0)-p[1].sum(0),p[:,0].sum(0)-p[:,1].sum(0),p[0,0]-p[0,1]-p[1,0]+p[1,1]
def div(a,b):return np.divide(a,b,out=np.zeros_like(a),where=b>0)
def joint(m,a,b,c):
    a=np.clip(a,-m,m);b=np.clip(b,-m,m)
    c=np.clip(c,-m+abs(a+b),m-abs(a-b))
    p=np.array([[m+a+b+c,m+a-b-c],[m-a+b-c,m-a-b+c]])/4
    assert p.min()>-1e-12 and abs(p.sum()-1)<1e-10
    return np.maximum(p,0)
def stats(p,q):
    # Fixed numerical scoring floor, applied equally to all candidates; not fitted.
    q=np.maximum(q,1e-12);q=q/q.sum()
    return {'tv':float(.5*np.abs(p-q).sum()),'cross_entropy_nats':float(-(p*np.log(q)).sum())}

@dataclass(frozen=True)
class SpectralField:
    prior:UnifiedField
    m:tuple
    a:tuple
    b:tuple
    observed_c:tuple
    mode:str
    archive_hash:str
    @classmethod
    def load(cls,path):
        d=json.loads(Path(path).read_text())['spectral_relation']
        # Tuples of tuples; no mutable numpy buffers retained in field.
        return cls(UnifiedField.load(path),tuple(d['m']),tuple(map(tuple,d['a'])),tuple(map(tuple,d['b'])),tuple((tuple(k),tuple(v)) for k,v in d['observed_c']),d['mode'],d['archive_sha256'])
    @property
    def provenance(self):return self.prior.provenance
    def read(self,theta):
        kind,*p=theta
        if kind!='spectral':return self.prior.read(theta)
        i,j,res,*mode=p
        q=self.spectral(i,j,mode[0] if mode else 'selected')
        if res==N:return q
        if res==7:return q.reshape(2,2,7,5,7,5).sum((3,5))
        raise ValueError(res)
    def spectral(self,i,j,mode):
        m=np.array(self.m).reshape(N,N);a=np.array(self.a[i]).reshape(N,N)*m;b=np.array(self.b[j]).reshape(N,N)*m
        refs=dict(self.observed_c)
        if mode=='selected':
            if (i,j) in refs:return joint(m,a,b,m*np.array(refs[i,j]).reshape(N,N))
            mode=self.mode
        if mode=='separable':return joint(m,m*a.sum(),m*b.sum(),m*a.sum()*b.sum())
        if mode=='local_independence':return joint(m,a,b,div(a*b,m))
        raise ValueError(mode)

    def candidate(self,i,j,mode,train):
        # Benchmarks and the rejected residual-transfer hypothesis use training data only.
        if mode in ('separable','local_independence'):return self.spectral(i,j,mode)
        m=np.array(self.m).reshape(N,N);a=np.array(self.a[i]).reshape(N,N)*m;b=np.array(self.b[j]).reshape(N,N)*m
        rev=train[j,i].transpose(1,0,2,3)
        if mode=='reverse':return rev
        if mode=='reverse_shape':return rev.sum((2,3))[:,:,None,None]*m
        if mode=='transfer':
            r,ar,br,cr=moments(rev);return joint(m,a,b,div(a*b,m)+m*(div(cr,r)-div(ar,r)*div(br,r)))
        raise ValueError(mode)

@dataclass(frozen=True)
class Lens:
    field:SpectralField
    demand:tuple
    def set(self,demand):return replace(self,demand=tuple(demand))
    def read(self):return self.field.read(self.demand)

MODES=('separable','reverse_shape','reverse','local_independence','transfer')
def build(archive,prior,out):
    train=load(archive,TRAIN); ms={k:moments(p) for k,p in train.items()};m=np.mean([q[0] for q in ms.values()],axis=0)
    # Pool counts on matched local settings; ratios are estimated only from observed contexts.
    a=[div(sum(q[1] for (x,y),q in ms.items() if x==i),sum(q[0] for (x,y),q in ms.items() if x==i)) for i in range(3)]
    b=[div(sum(q[2] for (x,y),q in ms.items() if y==j),sum(q[0] for (x,y),q in ms.items() if y==j)) for j in range(3)]
    d=json.loads(Path(prior).read_text());d['status']='partial candidate; shared spectral-polarization relation; intrinsic cross-apparatus law unidentified'
    # Store only the learned common marginal functions and observed cross-moment functions.
    # Raw training histograms remain in the source archive, not the field.
    d['spectral_relation']=dict(m=m.ravel().tolist(),a=[x.ravel().tolist() for x in a],b=[x.ravel().tolist() for x in b],observed_c=[[list(k),div(q[3],q[0]).ravel().tolist()] for k,q in ms.items()],mode='local_independence',archive_sha256=sha(archive),previous_sha256=sha(prior),protocol_sha256=sha(Path(__file__).with_name('protocol.md')),train=[list(k) for k in TRAIN],validation=[list(k) for k in VAL],test=[list(k) for k in TEST],resolution=N)
    dump(out,d); f=SpectralField.load(out);v=load(archive,VAL); scores={mode:stats(v[VAL[0]],f.candidate(*VAL[0],mode,train)) for mode in MODES}
    selected=min(('local_independence','transfer'),key=lambda mode:scores[mode]['tv']);
    if selected!='local_independence':raise RuntimeError('selected transfer requires separate justified residual realization; not implemented')
    d['spectral_relation'].update(mode=selected,validation_scores=scores);dump(out,d)
    print(json.dumps({'selected':selected,'validation':scores},indent=2))

def test(archive,field,out):
    h=sha(field);f=SpectralField.load(field);assert f.archive_hash==sha(archive);train=load(archive,TRAIN);y=load(archive,TEST);l=Lens(f,('spectral',*TEST[0],N));result={}
    for k,p in y.items():
        q=l.set(('spectral',*k,N)).read();assert l.set(('spectral',*k,7)).field is f
        assert np.allclose(l.set(('spectral',*k,7)).read(),q.reshape(2,2,7,5,7,5).sum((3,5)))
        result[str(k)]={mode:stats(p,f.candidate(*k,mode,train)) for mode in MODES};assert np.allclose(q,f.candidate(*k,f.mode,train))
    av={mode:{metric:float(np.mean([r[mode][metric] for r in result.values()])) for metric in ('tv','cross_entropy_nats')} for mode in MODES}
    assert sha(field)==h
    dump(out,dict(field_sha256=h,archive_sha256=f.archive_hash,selected=f.mode,blocks=result,mean=av,refinement_consistent=True,field_unchanged=True));print(json.dumps({'selected':f.mode,'blocks':result,'mean':av},indent=2))
if __name__=='__main__':
    t=time.monotonic(); {'build':build,'test':test}[sys.argv[1]](*sys.argv[2:]);print('seconds',time.monotonic()-t)
