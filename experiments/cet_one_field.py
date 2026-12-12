"""One partial CET reconstruction; development evidence only. No QM.
python cet_one_field.py build DATA_DIR FIELD.json
python cet_one_field.py test DATA_DIR FIELD.json RESULTS.json
All predictive functions belong to the frozen field, not the test runner.
"""
import hashlib,json,sys,zipfile,re
from pathlib import Path
from dataclasses import dataclass,replace
import numpy as np
import pandas as pd
from scipy.optimize import linprog
NAMES=('data.zip','doi_10_5061_dryad_7m0cfxq59__v20250718.zip','dataset.zip')
PAIRS=('HV','DA','RL')

def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def counts(root):
    exposures={}; optical=[]; hom={}; tof={}
    with zipfile.ZipFile(root/NAMES[0]) as z:
        for n in z.namelist():
            m=re.search(r'repeated_measurement_count_time_(\d+(?:p\d+)?)\.csv$',n)
            if m:
                d=pd.read_csv(z.open(n));t=float(m[1].replace('p','.'))
                assert d.iloc[:,0].nunique()==d.iloc[:,5].nunique()==1
                exposures[t]=d.iloc[:,[1,2,3,4,6,7,8,9]].to_numpy()
            elif '4b/quantum/' in n and n.endswith('.csv'):
                d=pd.read_csv(z.open(n)); optical.append(d)
    with zipfile.ZipFile(root/NAMES[1]) as z:
        fi=np.loadtxt(z.open('VBI_Coincidence_20230707.dat'))
    with zipfile.ZipFile(root/NAMES[2]) as z:
        for n in z.namelist():
            if 'Data_Measurement_Basis_' in n:
                d=pd.read_csv(z.open(n)); labels=['T1','R1','T2','R2']
                hom[('minus' if '_minus_' in n else 'plus',n[-6:-4])]={sum(1<<labels.index(k) for k in c.split('_')[1:]):d[c].to_numpy() for c in d.columns[1:]}
            elif 'Polarisation Resolved TOFS/JSI_' in n and n.endswith('.csv'):
                a=np.fromstring(z.read(n).decode().replace('\n',',').rstrip(','),sep=',');assert a.size==490000 and np.all(a>=0)
                tof[n[-6:-4]]=int(a.sum())
    assert len(hom)==12 and len(tof)==36 and len(fi)==1184
    totals=np.array([[sum(tof[a+b] for a in p for b in q) for q in PAIRS] for p in PAIRS])
    return exposures,optical,fi,hom,totals

def fi_moments(row,full=False):
    m={1:row[4],2:row[5],4:row[6],8:row[7],3:row[9],12:row[10]}
    if full:m[15]=row[8]
    return m

def event_bounds(m,target=15):
    # Nonnegative exact-pattern masses on nonempty subsets, no assumed trial universe.
    # For observed singletons, this polytope is bounded. No global compatibility
    # across different experimental contexts is assumed.
    masks=range(1,16); rows=np.array([[int(s&t==t) for s in masks] for t in m]); y=np.array(list(m.values()),float)
    c=np.array([int(s&target==target) for s in masks],float)
    a=linprog(c,A_eq=rows,b_eq=y,bounds=(0,None),method='highs');b=linprog(-c,A_eq=rows,b_eq=y,bounds=(0,None),method='highs')
    if not(a.success and b.success):return None
    return (float(a.fun),float(-b.fun))

def full_proper_bounds(m):
    # Möbius inversion: x_S = sum_{T superset S} (-1)^|T-S| m_T.
    # All proper intersections known; only m_15 missing.
    lo,hi=0.,float('inf')
    for s in range(1,15):
        a=sum((-1)**(t.bit_count()-s.bit_count())*m[t] for t in range(1,15) if t&s==s)
        if (4-s.bit_count())%2:hi=min(hi,a)
        else:lo=max(lo,-a)
    return (lo,hi) if lo<=hi else None

def atoms(m):
    return np.array([sum((-1)**(t.bit_count()-s.bit_count())*m[t] for t in range(1,16) if t&s==s) for s in range(1,16)])

def gram(m):
    # Inner products induced by the locally compatible counting functional.
    # Indicator products correspond to union of event-index subsets.
    return np.array([[m[s|t] for t in range(1,16)] for s in range(1,16)],float)

def check_realization(m):
    w=atoms(m)
    if np.any(w<0):return None
    Z=np.array([[int(t&s==s) for t in range(1,16)] for s in range(1,16)],float)
    V=Z*np.sqrt(w)[None,:]
    assert np.allclose(V@V.T,gram(m),rtol=1e-10,atol=1e-7)
    # Z is invertible, so rank of Gram equals number of positive atoms.
    return int(np.count_nonzero(w))

def design(i,j):return [1,int(i==1),int(i==2),int(j==1),int(j==2)]
@dataclass(frozen=True)
class Field:
    rates:tuple
    response:tuple
    provenance:tuple
    rule_ids:tuple=('nonnegative_additive_measure','stationary_exposure_candidate','separable_throughput_candidate')
    @classmethod
    def load(cls,path):
        d=json.loads(Path(path).read_text());return cls(tuple(d['rates']),tuple(d['response']),tuple(d['sha256']))
    def read(self,theta):
        kind,*p=theta
        if kind=='exposure':return float(p[0])*np.asarray(self.rates)
        if kind=='throughput':return float(np.exp(np.dot(design(*p),self.response)))
        if kind=='intersection':
            m=dict(p[0]);return full_proper_bounds(m) if set(m)==set(range(1,15)) else event_bounds(m)
        raise ValueError(kind)
@dataclass(frozen=True)
class Lens:
    field:Field
    theta:tuple
    def get(self):return self.theta
    def set(self,theta):return replace(self,theta=theta)
    def read(self):return self.field.read(self.theta)

def build(root,path):
    exp,opt,fi,hom,tof=counts(root)
    # All calibration/training constraints from the selected schemas enter the one
    # artifact. Target labels are not used in the calculations below.
    ts=sorted(t for t in exp if t<=1);rates=sum((exp[t].sum(0) for t in ts),np.zeros(8))/sum(t*len(exp[t]) for t in ts)
    ij=[(i,j) for i in range(3) for j in range(3) if (i,j)!=(2,2)]
    response=np.linalg.lstsq([design(i,j) for i,j in ij],np.log([tof[i,j] for i,j in ij]),rcond=None)[0]
    # Validate the same additive-measure constraint on training records from all archives.
    violations=0;nopt=0
    for d in opt:
        for a in ('1550a','1550b'):
            for b in ('810a','810b'):
                c=d[f'coin_{a}_{b}'];violations+=int(((c>d[f'sing_{a}'])|(c>d[f'sing_{b}'])|(c<0)).sum());nopt+=len(c)
    fitfi=fi[:28*32];nfi=sum(event_bounds(fi_moments(r,True)) is None for r in fitfi)
    fit_hom=[v for (p,k),v in hom.items() if p=='minus']; nhom=0; nbad=0; rank=[]
    for d in fit_hom:
        for i in range(len(d[15])):
            m={k:v[i] for k,v in d.items()};w=atoms(m);nbad+=int(np.any(w<0));nhom+=1
            # Local GNS: inner product of event indicators is w-weighted.
            # Rank = number of nonzero exact-pattern atoms, not physical dimension.
            r=check_realization(m)
            if r is not None:rank.append(r)
    field={'status':'one partial relational constraint presentation; no identified global Hilbert metric or unified physical field','sha256':[digest(root/n) for n in NAMES],'archives':list(NAMES),'rates':rates.tolist(),'response':response.tolist(),'rules':{'nonnegative_additive_measure':'compatible local event inclusion and refinement; intersection bounds by feasible atom masses; local GNS from any feasible measure','stationary_exposure_candidate':'mu(t)=r*t, empirical apparatus hypothesis','separable_throughput_candidate':'log N_ij = u_i+v_j, empirical apparatus hypothesis, not intrinsic field law'},'train':{'exposure_records':sum(len(exp[t]) for t in ts),'optical_containment_checks':nopt,'optical_violations':violations,'frustrated_records':len(fitfi),'frustrated_infeasible':nfi,'hom_minus_records':nhom,'hom_minus_infeasible':nbad,'hom_local_gns_rank_range':[min(rank),max(rank)],'tof_training_blocks':len(ij)},'split':{'exposure':'<=1s train, >1s test','frustrated':'rows 0:896 train; 896:1184 conditional test','hom':'minus train, plus conditional test','tof':'all except RL/RL train'},'unknown':['global mixed moments / cross-apparatus intertwiners','unseen-context joint count law','fundamental geometry'],'scope':'selected documented count schemas, other archive members preserved by reference; not a reconstruction of every measurement','confirmation':'all archives previously inspected; development only'}
    Path(path).write_text(json.dumps(field,indent=2)+'\n');return field

def test(root,path,out,field=None):
    exp,opt,fi,hom,tof=counts(root);f=Field.load(path) if field is None else field;l=Lens(f,('exposure',0.));before=digest(path)
    assert f.provenance==tuple(digest(root/n) for n in NAMES)
    assert l.set(l.get())==l and l.set(('exposure',1.)).set(('exposure',2.))==l.set(('exposure',2.))
    assert l.set(('exposure',3.)).field is f
    assert np.allclose(l.set(('exposure',.3)).read()+l.set(('exposure',.7)).read(),l.set(('exposure',1.)).read())
    exposure=[]
    for t in sorted(t for t in exp if t>1):
        pred=l.set(('exposure',t)).read();y=exp[t].mean(0);exposure.append({'seconds':t,'mean_channel_relative_error':float(np.mean(abs(pred-y)/y))})
    rows=[]
    for r in fi[28*32:]:
        m=fi_moments(r);bound=l.set(('intersection',tuple(m.items()))).read();rows.append((bound,r[8],min(m[3],m[12])))
    def summary(rows):
        assert all(b is not None for b,y,p in rows)
        return {'n':len(rows),'coverage':int(sum(b[0]<=y<=b[1] for b,y,p in rows)),'mean_width':float(np.mean([b[1]-b[0] for b,y,p in rows])),'mean_pair_only_width':float(np.mean([p for b,y,p in rows])),'mean_target':float(np.mean([y for b,y,p in rows])),'singleton_predictions':int(sum(b[0]==b[1] for b,y,p in rows))}
    sf=summary(rows);rows=[];triple_width=[];gs=[]
    for (prep,k),d in hom.items():
        if prep!='plus':continue
        for i,y in enumerate(d[15]):
            m={k:v[i] for k,v in d.items() if k!=15};bound=l.set(('intersection',tuple(m.items()))).read();rows.append((bound,y,min(m[3],m[12])));triple_width.append(min(v for k,v in m.items() if k.bit_count()==3))
            if i==0: # independent LP cross-check, both endpoints satisfy all observations
                assert np.allclose(bound,event_bounds(m))
                for endpoint in bound:
                    w=atoms({**m,15:endpoint});assert np.all(w>=0)
                    assert check_realization({**m,15:endpoint}) is not None
                    for k,v in m.items():assert sum(w[s-1] for s in range(1,16) if s&k==k)==v
                gs.append(k)
    sh=summary(rows);sh['mean_triple_only_width']=float(np.mean(triple_width))
    pred=l.set(('throughput',2,2)).read();y=int(tof[2,2]);base=float(np.mean([tof[i,j] for i in range(3) for j in range(3) if (i,j)!=(2,2)]))
    assert before==digest(path)
    result={'status':'development; one imported frozen partial field; no QM','field_sha256':before,'exposure':exposure,'frustrated_conditional':sf,'hom_conditional':sh,'tof_whole_block':{'predicted':pred,'observed':y,'relative_error':abs(pred-y)/y,'constant_relative_error':abs(base-y)/y},'checks':{'lens_laws':True,'frozen_hash':True,'endpoint_feasibility':True,'lp_agreement':True,'local_gram_factorization':True},'limitations':['conditional coincidence tests use measured lower-order counts at target settings; not out-of-band joint predictions','stationarity and separable throughput are empirical candidate response rules','no globally identified Hilbert representation or cross-experiment transfer of intrinsic generator','no fresh confirmation','additive event model requires common event definitions; consistency does not prove the hardware counting semantics']}
    Path(out).write_text(json.dumps(result,indent=2)+'\n');return result
if __name__=='__main__':
    action,root,path,*rest=sys.argv[1:];root=Path(root);print(json.dumps(build(root,path) if action=='build' else test(root,path,rest[0]),indent=2))
