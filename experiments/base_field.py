"""Empirical scalar field baseline in a Gaussian RKHS; no QM dynamics.
Inputs must be numeric, calibrated, comparable coordinates and scalar observations.
Kernel choice is a modeling prior, not a physical law.
"""
from dataclasses import dataclass, replace
import numpy as np

def kernel(x,y):
    return np.exp(-0.5*np.sum((x[:,None,:]-y[None,:,:])**2,axis=-1))

@dataclass(frozen=True)
class Field:
    centers: tuple
    coefficients: tuple
    origin: tuple
    scale: tuple
    @classmethod
    def fit(cls,x,y,regularization=1e-6):
        x=np.asarray(x,float); y=np.asarray(y,float)
        assert x.ndim==2 and y.shape==(len(x),) and len(x)>0
        assert np.isfinite(x).all() and np.isfinite(y).all()
        assert regularization>0
        origin=x.mean(0); scale=x.std(0)
        scale=np.where(scale>0,scale,1.)
        z=(x-origin)/scale
        a=np.linalg.solve(kernel(z,z)+regularization*np.eye(len(z)),y)
        return cls(tuple(map(tuple,z)),tuple(a),tuple(origin),tuple(scale))
    def evaluate(self,theta):
        z=(np.atleast_2d(theta)-self.origin)/self.scale
        return kernel(z,np.asarray(self.centers))@self.coefficients

@dataclass(frozen=True)
class Lens:
    field: Field
    theta: tuple
    def get(self): return self.theta
    def set(self,theta): return replace(self,theta=tuple(theta))
    def read(self): return float(self.field.evaluate(self.theta)[0])

if __name__=="__main__":
    # Previously transcribed aggregate observations; provenance not reverified.
    # Context labels have no calibrated metric: do not fit them as coordinates.
    # Synthetic data below exercise software only, not physical predictions.
    x=np.array([[0.],[1.],[2.]])
    f=Field.fit(x,np.array([2.,3.,5.]))
    l=Lens(f,(0.,))
    assert l.set(l.get())==l
    assert l.set((1.,)).get()==(1.,)
    assert l.set((1.,)).set((2.,))==l.set((2.,))
    assert l.set((2.,)).field is f
    assert np.max(abs(f.evaluate(x)-[2,3,5]))<1e-4
    print("Software checks passed; no empirical backtest performed.")
