"""Finite observable algebra discovery. No QM; matrices recovered from observations."""
from dataclasses import dataclass, replace
from itertools import product
from pathlib import Path
import hashlib, json, sys, re, zipfile
import numpy as np


def words(alphabet, depth):
    return [w for n in range(depth+1) for w in product(alphabet, repeat=n)]


def factor(H, shifted, rank=None, tol=1e-10):
    H=np.asarray(H,float); u,s,v=np.linalg.svd(H,full_matrices=False)
    if rank is None: rank=int(np.sum(s>s[0]*tol))
    if rank<1 or rank>len(s) or s[rank-1]<=s[0]*np.finfo(float).eps:
        raise ValueError('unresolved numerical rank')
    U=u[:,:rank]*np.sqrt(s[:rank]); V=np.sqrt(s[:rank])[:,None]*v[:rank]
    M={a:np.linalg.pinv(U)@np.asarray(B)@np.linalg.pinv(V) for a,B in shifted.items()}
    return U,V,M,s


@dataclass(frozen=True)
class Program:
    alphabet: tuple
    matrices: tuple
    beta: tuple
    alpha: tuple
    def op(self,a): return np.asarray(self.matrices[self.alphabet.index(a)])
    def matrix(self,w):
        if w and len(set(w))==1: return np.linalg.matrix_power(self.op(w[0]),len(w))
        M=np.eye(len(self.beta))
        for a in w: M=M@self.op(a)
        return M
    def read(self,w,alpha=None):
        return float(np.asarray(self.alpha if alpha is None else alpha)@self.matrix(w)@self.beta)
    def aggregate(self,prefix,depth,alphabet=None):
        # Weighted-linear hypothesis: equal-weight sum of all suffix paths.
        A=sum((self.op(a) for a in (self.alphabet if alphabet is None else alphabet)),np.zeros((len(self.beta),)*2))
        return float(np.asarray(self.alpha)@self.matrix(prefix)@np.linalg.matrix_power(A,depth)@self.beta)
    def to_dict(self): return dict(alphabet=self.alphabet,matrices=self.matrices,beta=self.beta,alpha=self.alpha)
    @classmethod
    def from_dict(cls,d):
        return cls(tuple(d['alphabet']),tuple(tuple(tuple(row) for row in M) for M in d['matrices']),tuple(d['beta']),tuple(d['alpha']))


def make_program(M,beta,alpha):
    return Program.from_dict(dict(alphabet=list(M),matrices=[m.tolist() for m in M.values()],beta=list(beta),alpha=list(alpha)))


@dataclass(frozen=True)
class Lens:
    field: Program
    demand: tuple=()
    def set(self,w): return replace(self,demand=tuple(w))
    def read(self): return self.field.read(self.demand)


def discover(observations,alphabet,depth,rank=None):
    P=words(alphabet,depth); H=np.array([[observations[p+q] for q in P] for p in P])
    B={a:np.array([[observations[p+(a,)+q] for q in P] for p in P]) for a in alphabet}
    U,V,M,s=factor(H,B,rank)
    return make_program(M,V[:,0],U[0]),s


def relations(P,depth=2,tol=1e-7):
    # Propose shortest representatives of equivalent observed generator actions.
    reps=[]; found=[]
    for w in words(P.alphabet,depth):
        M=P.matrix(w)
        for q,N in reps:
            if np.linalg.norm(M-N)<=tol*max(1.,np.linalg.norm(M),np.linalg.norm(N)):
                found.append((w,q));break
        else: reps.append((w,M))
    return found


def discriminate(candidates,pool,observe,tol=1e-8):
    # Finite candidate set. Query only the most discriminating available lens.
    candidates=list(candidates); pool=list(pool); history=[]
    while len(candidates)>1 and pool:
        scores=[np.ptp([p.read(w) for p in candidates]) for w in pool]; i=int(np.argmax(scores))
        if scores[i]<=tol:break
        w=pool.pop(i); y=observe(w); history.append((w,y))
        candidates=[p for p in candidates if abs(p.read(w)-y)<=tol]
        if not candidates:break
    return candidates,history


def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def synthetic(seed):
    # Oracle lives exclusively in this validation harness. Learner sees words and values.
    rng=np.random.default_rng(seed); alphabet=('a','b','c'); results=[]
    for d in (1,2,3,4):
        for trial in range(5):
            A=rng.normal(size=(d,d)); A=A/max(1,np.linalg.norm(A,2))*0.9
            B=rng.normal(size=(d,d)); B=B/max(1,np.linalg.norm(B,2))*0.9
            C=(A@B,B@A,A@A,B@B,rng.normal(size=(d,d)))[trial]
            if trial==4:C=C/max(1,np.linalg.norm(C,2))*0.9
            M={'a':A,'b':B,'c':C}; x=rng.normal(size=d); y=rng.normal(size=d)
            def oracle(w):
                v=x.copy()
                for a in w:v=v@M[a]
                return float(v@y)
            obs={w:oracle(w) for w in words(alphabet,7)}
            P,s=discover(obs,alphabet,3); P=Program.from_dict(json.loads(json.dumps(P.to_dict())))
            lens=Lens(P); test=[tuple(rng.choice(alphabet,size=int(rng.integers(8,15)))) for _ in range(100)]
            error=max(abs(lens.set(w).read()-oracle(w)) for w in test)
            rel=relations(P); expected=(('a','b'),('b','a'),('a','a'),('b','b'),None)[trial]
            macro=expected is None or any(w==expected and np.allclose(P.matrix(q),P.op('c')) for w,q in rel)
            agg=P.aggregate((),7,('a','b')); explicit=sum(oracle(w) for w in product(('a','b'),repeat=7))
            refined=sum(P.aggregate((a,),6,('a','b')) for a in ('a','b'))
            assert lens.field is lens.set(('a',)).field and lens.demand==()
            assert len(P.beta)==d and error<1e-7 and macro and abs(agg-explicit)<1e-7 and abs(agg-refined)<1e-7
            results.append(dict(hidden_dimension=d,recovered_dimension=len(P.beta),max_error=error,relation_case=trial,macro_found=macro if expected is not None else None,aggregate_error=abs(agg-explicit),refinement_error=abs(agg-refined),condition=float(s[0]/s[d-1])))
    # Learn competing ranks from the same initial observation block; reserve later
    # words for active queries, then untouched longer words for evaluation.
    M={'a':np.diag([.3,.7])}; x=np.array([1.,1.]); y=np.array([.5,.5])
    def active_oracle(w):return float(x@np.linalg.matrix_power(M['a'],len(w))@y)
    ob={w:active_oracle(w) for w in words(('a',),3)}
    C=[discover(ob,('a',),1,rank=r)[0] for r in (1,2)]
    survivors,history=discriminate(C,words(('a',),8)[4:],active_oracle)
    active_error=max(abs(survivors[0].read(w)-active_oracle(w)) for w in words(('a',),15)[9:])
    assert len(survivors)==1 and active_error<1e-8
    return dict(seed=seed,cases=results,active_queries=history,active_survivors=len(survivors),active_heldout_error=active_error)


def scans(archive):
    import pandas as pd
    out=[]
    with zipfile.ZipFile(archive) as z:
        for n in sorted(z.namelist()):
            m=re.search(r'/4b/(classical|quantum)/fringe_scan_[cq]_background_(\d+)\.csv$',n)
            if not m:continue
            d=pd.read_csv(z.open(n)); kind=m[1]; idx=int(m[2]); pos=d.trombone_pos.to_numpy()
            if kind=='classical': a,b=d.sing_1550a,d.sing_1550b
            else:a=d.coin_1550a_810a+d.coin_1550b_810b;b=d.coin_1550a_810b+d.coin_1550b_810a
            assert len(pos)==41 and np.all(np.diff(pos)>0) and np.all(a+b>0)
            out.append((kind,idx,np.asarray((a-b)/(a+b)),float(np.max(abs(np.diff(pos)-.05)))))
    assert len(out)==28
    return out


def shift_candidate(train,width,rank):
    H=[]; B=[]
    for _,_,y,_ in train:
        for i in range(len(y)-width): H.append(y[i:i+width]); B.append(y[i+1:i+width+1])
    U,V,M,s=factor(H,{'shift':B},rank)
    return make_program(M,V[:,0],np.zeros(rank)),np.linalg.pinv(V),s


@dataclass(frozen=True)
class PhysicalField:
    shift: Program
    encoder: tuple
    inherited: object
    @property
    def provenance(self):return self.inherited.provenance
    @classmethod
    def load(cls,path):
        from cet_one_field import Field
        d=json.loads(Path(path).read_text()); old=d['inherited_constraints']
        return cls(Program.from_dict(d['shift_program']),tuple(map(tuple,d['encoder'])),Field(tuple(old['rates']),tuple(old['response']),tuple(old['sha256'])))
    def read(self,theta):
        kind,*args=theta
        if kind!='shift':return self.inherited.read(theta)
        calibration,i=args
        alpha=np.asarray(calibration)@np.asarray(self.encoder)
        return self.shift.read(('shift',)*i,alpha)


def predict(P,encoder,calibration,n,field=None):
    if field is not None:
        from cet_one_field import Lens as PhysicalLens
        lens=PhysicalLens(field,('shift',tuple(calibration),0))
        return np.array([lens.set(('shift',tuple(calibration),i)).read() for i in range(len(calibration),n)])
    alpha=np.asarray(calibration)@np.asarray(encoder)
    return np.array([P.read(('shift',)*i,alpha) for i in range(len(calibration),n)])


def fit_ar(train,rank):
    X=[];Y=[]
    for _,_,y,_ in train:
        for i in range(rank,len(y)):X.append([1.,*y[i-rank:i]]);Y.append(y[i])
    return np.linalg.lstsq(X,Y,rcond=None)[0]


def ar_predict(coef,cal,n):
    vals=list(cal);r=len(coef)-1
    for _ in range(len(cal),n):vals.append(float(np.dot(coef,[1.,*vals[-r:]])))
    return np.array(vals[len(cal):])


def score(P,encoder,data,width,field=None,ar=None):
    out={}
    for kind in ('classical','quantum'):
        errs=[]; base=[]; persistence=[]; arerr=[]
        for k,i,y,_ in data:
            if k!=kind:continue
            p=predict(P,encoder,y[:width],len(y),field); t=y[width:]
            errs.extend(abs(p-t));base.extend(abs(y[:width].mean()-t));persistence.extend(abs(y[width-1]-t))
            if ar is not None:arerr.extend(abs(ar_predict(ar,y[:width],len(y))-t))
        out[kind]=dict(mae=float(np.mean(errs)),constant=float(np.mean(base)),persistence=float(np.mean(persistence)),n=len(errs))
        if ar is not None:out[kind]['ar_baseline']=float(np.mean(arerr))
    return out


def build(archive,v10,out,width=8):
    data=scans(archive); train=[x for x in data if x[1]<8]; val=[x for x in data if 8<=x[1]<11]
    candidates=[]
    for r in range(1,width+1):
        P,E,s=shift_candidate(train,width,r); metrics=score(P,E,val,width)
        candidates.append((np.mean([x['mae'] for x in metrics.values()]),r,P,E,s,metrics))
    _,r,P,E,s,metrics=min(candidates,key=lambda x:(x[0],x[1]))
    ar_candidates=[fit_ar(train,k) for k in range(1,width+1)]
    ar=min(ar_candidates,key=lambda c:np.mean([np.mean(abs(ar_predict(c,y[:width],len(y))-y[width:])) for _,_,y,_ in val]))
    old=json.loads(Path(v10).read_text())
    assert sha(archive)==old['sha256'][0]
    field=dict(status='partial candidate; no cross-apparatus intrinsic law established',inherited_constraints=old,shift_program=P.to_dict(),encoder=E.tolist(),width=width,rank=r,archive_sha256=sha(archive),split='IDs 0-7 train, 8-10 validation, 11-13 test in each chart; first 8 points conditional calibration',singular_values=s.tolist(),validation=[dict(rank=x[1],metrics=x[-1]) for x in candidates],nominal_step=.05,ar_baseline=ar.tolist())
    Path(out).write_text(json.dumps(field,indent=2)+'\n');return field


def test(archive,field):
    before=sha(field);d=json.loads(Path(field).read_text());assert d['archive_sha256']==sha(archive)
    f=PhysicalField.load(field);P=f.shift;data=[x for x in scans(archive) if x[1]>=11]
    result=dict(field_hash=before,rank=d['rank'],heldout=score(P,d['encoder'],data,d['width'],f,d['ar_baseline']),max_nominal_step_deviation=max(x[3] for x in data),qualification='conditional new-scan response extrapolation; development evidence; no intrinsic unification')
    assert sha(field)==before;return result


if __name__=='__main__':
    action,*args=sys.argv[1:]
    if action=='synthetic':result=synthetic(int(args[0]))
    elif action=='build':result=build(*args)
    elif action=='test':result=test(*args)
    elif action=='regression':
        from cet_one_field import test as previous_test
        root,field,out=args; result=previous_test(Path(root),field,out,field=PhysicalField.load(field))
    else:raise ValueError(action)
    print(json.dumps(result,indent=2))
