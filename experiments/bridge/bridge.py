"""Exact finite Gram-overlap identification controls; no physical data read."""
import json
import time
import numpy as np


def factor_psd(a):
    w, v = np.linalg.eigh(a)
    tol = 1e-10 * max(1., np.max(abs(w), initial=0.))
    if np.min(w, initial=0.) < -tol:
        raise ValueError('incompatible Gram data')
    keep = w > tol
    return v[:, keep] * np.sqrt(w[keep])


def overlap(h, x, y, a, b):
    # h=anchor Gram; x=left-anchor; y=right-anchor; a,b=local Grams.
    hp = np.linalg.pinv(h)
    if not (np.allclose(x, x @ hp @ h) and np.allclose(y, y @ hp @ h)):
        raise ValueError('incompatible anchor support')
    return x @ hp @ y.T, factor_psd(a-x@hp@x.T), factor_psd(b-y@hp@y.T)


def recover(queries, values, shape):
    d = np.asarray(queries).reshape(-1, np.prod(shape))
    k = np.linalg.lstsq(d, values, rcond=None)[0]
    if not np.allclose(d@k, values):
        raise ValueError('incompatible bridge observations')
    return k.reshape(shape), d


def unresolved(d, target):
    t = target.ravel()
    return t - np.linalg.pinv(d) @ (d@t)


def run(seed=20261212):
    start = time.perf_counter(); rng = np.random.default_rng(seed)
    maxerr = maxbound = maxwitness = 0.; trials = 0; predictions = 0
    for ra in range(1,5):
        for rb in range(1,5):
            for anchor_rank in (0, 1, 2, 3):
                # Redundant anchor (singular Gram) deliberately included.
                m,n = ra+2,rb+2
                H = rng.normal(size=(anchor_rank+1,anchor_rank))
                X = rng.normal(size=(m,anchor_rank)); Y = rng.normal(size=(n,anchor_rank))
                U = rng.normal(size=(m,ra)); V = rng.normal(size=(n,rb))
                T = rng.normal(size=(ra,rb)); T *= .7/np.linalg.norm(T,2)
                base,L,R = overlap(H@H.T,X@H.T,Y@H.T,X@X.T+U@U.T,Y@Y.T+V@V.T)
                truth = X@Y.T+U@T@V.T
                actual = np.linalg.pinv(L)@(truth-base)@np.linalg.pinv(R).T
                assert np.linalg.norm(actual,2)<1
                lo = base - np.outer(np.linalg.norm(L,axis=1),np.linalg.norm(R,axis=1))
                hi = 2*base-lo
                assert np.all(truth>=lo-1e-9) and np.all(truth<=hi+1e-9)
                # Each scalar interval is sharp: a rank-one contraction aligns residuals.
                for i in range(m):
                    for j in range(n):
                        q = np.outer(L[i],R[j]); k = q/np.linalg.norm(q)
                        maxbound=max(maxbound,abs(base[i,j]+np.sum(q*k)-hi[i,j]))
                # Select only rank-increasing measured cross pairs, never query target combinations.
                queries=[]; values=[]; rank=0
                for i,j in rng.permutation([(i,j) for i in range(m) for j in range(n)]):
                    q=np.outer(L[i],R[j]); nr=np.linalg.matrix_rank(np.array(queries+[q]).reshape(-1,ra*rb))
                    if nr>rank: queries.append(q); values.append(truth[i,j]-base[i,j]); rank=nr
                    if rank==ra*rb: break
                assert rank==ra*rb and len(queries)==ra*rb
                # One fewer measurement: explicit indistinguishable admissible alternatives.
                if rank>1:
                    _,D = recover(queries[:-1],values[:-1],(ra,rb))
                else: D=np.zeros((0,ra*rb))
                z=unresolved(D,queries[-1]).reshape(ra,rb); z/=np.linalg.norm(z,2)
                delta=.5*(1-np.linalg.norm(actual,2)); kp=actual+delta*z; km=actual-delta*z
                assert max(np.linalg.norm(kp,2),np.linalg.norm(km,2))<=1+1e-10
                assert np.allclose(D@kp.ravel(),D@km.ravel())
                gap=abs(np.sum(queries[-1]*(kp-km))); assert gap>1e-10
                maxwitness=max(maxwitness,gap)
                est,_=recover(queries,values,(ra,rb))
                for _ in range(20):
                    p=rng.normal(size=m); q=rng.normal(size=n)
                    observed=p@truth@q; pred=p@(base+L@est@R.T)@q
                    maxerr=max(maxerr,abs(observed-pred)/max(1.,abs(observed)))
                    predictions+=1
                trials+=1
    # Exact compact positive-field countermodels: uniform two bits; Bob's sign is unconstrained.
    bits=np.array([[-1,-1],[-1,1],[1,-1],[1,1]])
    assert np.array_equal(bits.T@bits/4,np.eye(2))
    assert np.array_equal(bits.T@(-bits)/4,-np.eye(2))
    assert maxerr<1e-8 and maxbound<1e-8
    return dict(seed=seed,hidden_geometries=trials,unseen_linear_demands=predictions,
                maximum_normalized_error=maxerr,maximum_sharp_bound_error=maxbound,
                ambiguous_one_fewer_bridge_cases=trials,maximum_witness_gap=maxwitness,
                compact_countermodels_cross_moments=['I','-I'],seconds=time.perf_counter()-start,
                scope='synthetic exact controls; no Delft or other physical outcomes read')


if __name__=='__main__':
    print(json.dumps(run(),indent=2))
