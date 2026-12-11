import numpy as np
from scipy.stats import chi2, binomtest
from scipy.special import xlogy
# Hensen 2015, counts from https://www.mdpi.com/2673-9909/3/2/23 Table A1
c=np.array([[23,3,4,23],[33,11,5,30],[22,10,6,24],[4,20,21,6]])
s=np.array([1,1,1,-1]); parity=np.array([1,-1,-1,1]); n=c.sum(1); w=(c*(s[:,None]*parity==1)).sum(1)
def probs(v): return (1+v*s[:,None]*parity/np.sqrt(2))/4
def fit(idx): return np.clip(np.sqrt(2)*(2*w[idx].sum()/n[idx].sum()-1),0,1)
v=fit(np.arange(4)); p=probs(v); obs=c@parity/n
print('N',n,'wins',w,'observed',obs,'S',s@obs,'visibility',v)
print('predictions',s*v/np.sqrt(2),'deviance',2*np.sum(xlogy(c,c/(n[:,None]*p))))
print('asymptotic p',chi2.sf(2*np.sum(xlogy(c,c/(n[:,None]*p))),11))
for i in range(4):
    t=fit(np.arange(4)!=i); q=probs(t)[i]; print('heldout',i,'v',t,'pred',s[i]*t/np.sqrt(2),'logscore',c[i]@np.log(q))
print('iid game p',binomtest(w.sum(),n.sum(),.75,alternative='greater').pvalue)
