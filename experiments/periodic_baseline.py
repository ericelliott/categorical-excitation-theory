"""Equal-information periodic baseline for the previously inspected v11 scans.
Training estimates frequencies on the nominal scan index; every held-out scan
fits only its offset and sine/cosine coefficients from the first eight samples.
No frequency is estimated from held-out outcomes. This is development evidence.
"""
from pathlib import Path
import json,sys
import numpy as np
from scipy.optimize import minimize_scalar
from cet_discover import scans

def design(n,w):
    i=np.arange(n);return np.column_stack((np.ones(n),np.cos(w*i),np.sin(w*i)))
def fit_freq(ys):
    Y=np.column_stack(ys);n=len(ys[0])
    def loss(w):
        X=design(n,w);return float(np.sum((X@np.linalg.lstsq(X,Y,rcond=None)[0]-Y)**2))
    # Nyquist interval on the measured nominal sampling grid. Search dense grid,
    # then refine every local minimum; endpoints avoid singular basis columns.
    grid=np.linspace(1e-5,np.pi-1e-5,2049);ls=[loss(w) for w in grid]
    minima=[(ls[0],grid[0]),(ls[-1],grid[-1])]
    for j in range(1,len(grid)-1):
        if ls[j]<=ls[j-1] and ls[j]<=ls[j+1]:
            opt=minimize_scalar(loss,bounds=(grid[j-1],grid[j+1]),method='bounded');minima.append((opt.fun,opt.x))
    return min(minima)[1]
def errors(data,frequencies):
    out={}
    for k in ('classical','quantum'):
        e=[]
        for kind,idx,y,_ in data:
            if kind!=k:continue
            X=design(len(y),frequencies[k]);c=np.linalg.lstsq(X[:8],y[:8],rcond=None)[0];e.extend(abs(X[8:]@c-y[8:]))
        out[k]=float(np.mean(e))
    return out

def run(archive):
    data=scans(archive);train=[x for x in data if x[1]<8];val=[x for x in data if 8<=x[1]<11];test=[x for x in data if x[1]>=11]
    w=fit_freq([y for _,_,y,_ in train]);freqs={'shared':dict(classical=w,quantum=w),'separate':{k:fit_freq([y for kind,_,y,_ in train if kind==k]) for k in ('classical','quantum')}}
    validation={n:errors(val,f) for n,f in freqs.items()};selected=min(validation,key=lambda n:(np.mean(list(validation[n].values())),n!='shared'))
    return dict(frequencies_rad_per_nominal_step=freqs,validation_mae=validation,selected=selected,test_mae=errors(test,freqs[selected]),qualification='prior development scans; same eight calibration points; no target-dependent frequency fitting')
if __name__=='__main__':
    r=run(sys.argv[1]);Path(sys.argv[2]).write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2))
