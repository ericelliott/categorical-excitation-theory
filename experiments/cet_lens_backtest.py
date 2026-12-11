import numpy as np
from scipy.optimize import minimize_scalar
from scipy.special import xlogy
from scipy.stats import chi2
from dataclasses import dataclass, replace
C=np.array([[23,3,4,23],[33,11,5,30],[22,10,6,24],[4,20,21,6]])
angles=[(a,b) for a in [0,np.pi/2] for b in [-3*np.pi/4-.026*np.pi,3*np.pi/4+.026*np.pi]]
def field(v,m):
    f=np.zeros((2,2,5,m)); h=np.arange(1,m+1,dtype=float); h/=np.linalg.norm(h)
    f[0,1,0]=np.sqrt(v/2)*h; f[1,0,0]=-np.sqrt(v/2)*h
    for i in range(4): f[i//2,i%2,i+1]=np.sqrt((1-v)/4)*h[::-1]
    f.flags.writeable=False
    return f
def basis(t):
    c,s=np.cos(t/2),np.sin(t/2); return np.array([[c,s],[-s,c]])
@dataclass(frozen=True)
class Lens:
    source: np.ndarray
    theta: tuple
    def set(self,theta): return replace(self,theta=theta)
    def get(self): return self.theta
    def read(self):
        a,b=map(basis,self.theta)
        x=np.einsum('ai,ijhm->ajhm',a,self.source)
        x=np.einsum('bj,ajhm->abhm',b,x)
        return np.sum(abs(x)**2,axis=(2,3)).ravel()
def predict(v,m=64):
    l=Lens(field(v,m),angles[0]); return np.array([l.set(t).read() for t in angles])
def fit(idx):
    return minimize_scalar(lambda v:-np.sum(xlogy(C[idx],predict(v)[idx])),bounds=(0,1),method='bounded').x
if __name__=='__main__':
    parity=np.array([1,-1,-1,1]); signs=np.array([1,1,1,-1]); n=C.sum(1)
    v=fit(np.arange(4)); p=predict(v); obs=C@parity/n
    for m in [1,16,64,256]: np.testing.assert_allclose(predict(v,m),p,atol=1e-12)
    qm=(1-v*np.cos(np.array([a-b for a,b in angles]))[:,None]*parity)/4
    np.testing.assert_allclose(p,qm,atol=1e-12)
    l=Lens(field(v,64),angles[0]); assert l.set(angles[1]).source is l.source; assert l.set(l.get()).get()==l.get(); assert l.set(angles[1]).set(angles[2]).get()==l.set(angles[2]).get()
    print('dimension',l.source.size,'visibility',v,'observed',obs,'predicted',p@parity,'CHSH',signs@obs,signs@p@parity)
    dev=2*np.sum(xlogy(C,C/(n[:,None]*p))); print('deviance',dev,'p',chi2.sf(dev,11))
    held=[]
    for i in range(4):
        t=fit(np.arange(4)!=i); q=predict(t)[i]; held.append(q@parity); print('heldout',i,t,held[-1])
    print('MAE',np.mean(abs(obs-held)),'QM max difference',np.max(abs(p-qm)))
