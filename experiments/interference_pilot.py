import numpy as np
from dataclasses import dataclass, replace
# Crary & Kramer, UMN, spring 2018:
# https://sites.google.com/a/umn.edu/mxp/student-projects/spring-2018/s18_youngs-double-slit-experiment-with-single-photons-and-quantum-eraser
observed=np.array([.160,.0406,.138]); se=np.array([.002,.0006,.002])
@dataclass(frozen=True)
class Lens:
    field: np.ndarray
    theta: str
    def set(self,theta): return replace(self,theta=theta)
    def read(self):
        a,b=self.field
        if self.theta=='open': a,b=a[:,None],b[:,None]
        else:
            a=a[:,None]*np.array([1.,0.]); b=b[:,None]*np.array([0.,1.])
            if self.theta=='eraser':
                axis=np.ones(2)/np.sqrt(2); a,b=a@axis,b@axis
        return np.sum(abs(a+b)**2,axis=-1) if a.ndim==2 else abs(a+b)**2
f=np.array([[1.,1.],[1.,-1.]]); f.flags.writeable=False
l=Lens(f,'open'); ideal=[]
for theta in ['open','marked','eraser']:
    y=l.set(theta).read(); ideal.append((y.max()-y.min())/(y.max()+y.min()))
pred=observed[0]*np.array(ideal)
print('ideal',ideal,'predicted',pred,'observed',observed)
print('marked z',(observed[1]-pred[1])/se[1])
print('eraser z',(observed[2]-pred[2])/np.hypot(se[0],se[2]))
