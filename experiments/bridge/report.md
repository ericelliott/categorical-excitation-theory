# Contextual bridge identifiability

## Question and result

Can the local relational geometry of two observational sections determine their joint outcomes without fitting those outcomes? Under a common positive Gram hypothesis, the answer is exactly controlled by the residual cross-section contraction. This mathematical audit is a stopping test for the Generative Field Conjecture, not a new fit to optical data. Existing v13 remains unchanged and no Delft outcome is opened.

## Exact result

For shared anchor Gram H, left/right anchor cross-Grams X,Y, and local Grams A,B, take full-column-rank factors LL^T=A-X H^+ X^T and RR^T=B-Y H^+ Y^T. All positive Gram completions in unrestricted dimension have cross-Gram C=X H^+ Y^T+L K R^T, where the operator norm of K is at most one. This is the Schur residual block factorization (related to [classical PSD completion](https://www.sciencedirect.com/science/article/pii/S0024379508005016)). The sharp half-width of any linear demand <W,C> is the nuclear norm of L^T W R. With exact measured bridge coefficients and an interior feasible K, a target is identified iff its coefficient L^T W R belongs to their span. Otherwise an arbitrarily small signed perturbation along its orthogonal residual gives indistinguishable feasible models. Full cross-Gram identification requires exactly rank(L)*rank(R) independent scalar bridge measurements in the interior; boundary and special target cases can require fewer. See manuscript for proof. This applies to calibrated Gram observations, not arbitrary count tables; it does not derive the physical correlation law.

A compact counterexample uses two fair signs u,v. Alice reads u,v; Bob reads either u,v or -u,-v. Both have local means zero, local Gram I, compatible marginals and positive global geometry, yet cross-Grams I and -I. Equal sign coding gives equal description length. If the observations impose no link from optical to spin charts, taking the product with either fixed source preserves the optical data. Such independent extensions are deliberately not qualified field reconstructions. They show why compactness and local consistency alone cannot select the Delft law.

## Bounded qualification

64 hidden geometries, residual ranks 1–4 on either side, anchor ranks 0–3, including singular anchors. Recover from independent bridge observations; choose rank-increasing queries by their coefficients, not outcomes. Predict 20 additional random linear demands per geometry. Remove one bridge to verify a constructive ambiguity witness. Test sharp single-entry bounds. Seed 20261212. Budget 10 seconds and 256 MB; stop at completion or a failed assertion. The exact synthetic test is a qualification control, not a physical prediction or proof of novelty over prior art.

Run: OPENBLAS_NUM_THREADS=1 python bridge.py

Results: 64/64 recovered; 1,280 unseen demands, maximum normalized absolute error 3.744984183873257e-11; every case remains ambiguous with one fewer bridge. Sharp single-entry bound error 2.6645352591003757e-15. Actual process wall time 1.12s; peak RSS 96,780 KiB (approximately 99 MB decimal). The internal numerical loop took 0.0835s.

## Three gates and compression

Physical: a rigorous nonidentifiability result for the proposed cross-context inference, but no new physical law or empirical predictive gain. General method: exact recovery/ambiguity and query selection for the conditional Gram class. Tractability: passed. Explanatory compression: no new physical generator qualifies; do not create another versioned chart field. The decisive next data are independently calibrated bridge observations that constrain mixed optical/spin relations, or a justified physical composition axiom making the target identifiable. Neither is currently available. Do not use reserved Delft outcomes to choose the bridge. Existing optical data do not establish that their chart functions determine spin correlators. A linear multipath dataset is another candidate only if it measures discriminating shared relations, not merely the known absence of third-order interference.
