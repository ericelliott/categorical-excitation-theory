# Recovering a lens-observable generative algebra

The [dataset inventory](datasets.md) registers every empirical archive and documents its measured quantities, learning role and evaluation status. The proposed nonlinear and Delft tests must be distinguished from the executed v11 optical results.

We investigate whether finite measurements of real physical interactions can reveal the rules generating the single timeless field. The recovery theorem establishes when a finite observable quotient can be learned from compositional measurements and predict unmeasured compositions. Its rank measures observable state complexity, not physical dimensionality. The first implementation targets composable word observations with a finite linear realization; more general monadic, nonlinear and typed branching algebras require additional discovery.

## Recovery theorem

Let A be a finite alphabet of justified composable operations, with identity the empty word. Suppose an observation h(w) admits a minimal finite linear realization h(w)=alpha M_w beta of dimension r over the reals. Choose finite prefix and suffix sets P,Q containing the empty word. Let H[p,q]=h(pq) and H_a[p,q]=h(paq). If rank(H)=r, the observable generator actions are determined up to simultaneous similarity. For any rank factorization H=UV with U full column rank and V full row rank, put M'_a=U^+ H_a V^+, alpha'=U[empty,:], beta'=V[:,empty]. Then h(w)=alpha' M'_w beta' for every word, not only measured words.

Proof: write H=LR with rows L_p=alpha M_p and columns R_q=M_q beta. Both have rank r. Since H=UV, an invertible S exists with U=LS and V=S^-1 R. Thus H_a=L M_a R and M'_a=S^-1 M_a S. The boundary vectors transform by S and S^-1, so products telescope. Finite spanning prefix and suffix sets exist for minimal finite realizations; in a single-object alphabet, words of length at most r-1 suffice to span each reachable/observable space by the usual dimension-growth argument. A finite observed rank plateau alone cannot certify the hypothesis that the global observable rank is r.

If measurements are noisy, rank truncation and factorization are candidate models. Select rank on independent validation observations, report singular values, conditioning and errors; no exact recovery guarantee follows. Unobserved typed compositions remain unknown; do not treat unrelated settings as a monoid. The matrix coordinates are not an intrinsic Hilbert metric. The observable quotient admits an ordinary finite-dimensional Hilbert representation, but physical inner products require justified positive forms.

## Discovery algorithm

1. Register measurements with typed composable paths and provenance. Build H and shifted blocks from independent observed compositions. Do not complete missing entries arbitrarily. If the data do not span a candidate realization, report the missing measurements.
2. Factor H; recover the generator actions using the theorem. Learn relations by searching short compositional expressions whose recovered actions agree. An equality of actions implies equality in every continuation in the identified quotient; test the relation on independently observed paths. Use such relations to propose reusable abstractions; accept factoring or rewriting only if it reduces the total encoded program length and preserves semantics. The implementation initially proposes short relations, not a general library learner.
3. Use competing candidate presentations to choose the next observation: maximize their predicted disagreement over admissible unmeasured queries (or disagreement relative to calibrated uncertainty). Filter candidates with the newly acquired measurement. Finite candidate elimination is sound if the true model is included and measurements are exact; it cannot guarantee discovery outside the class. A closed candidate set with no distinguishing query is observationally equivalent on the available query pool. Keep final tests sealed.
4. Freeze one presentation including any initialization and lens maps. A word lens selects a compositional context, never mutates the program. Where a weighted linear semantics is justified, sums of alternative paths are evaluated by distributivity. A demand for an aggregate over all length-n continuations can use a matrix power of the sum of their generators, rather than enumerate paths. Refining by first symbol partitions that aggregate; consistency follows from distributivity. This is a conditional branching/refinement theorem, not a quantum measurement law or a derived wavelet basis.
5. Test blind hidden programs (generator dimension and coefficients unavailable to learner); longer unseen compositions; relation recovery; active discrimination; lazy versus explicit aggregation; and noisy empirical transfer. Synthetic universes qualify the algorithm, not separate physical fields. All physical tests must query the same frozen partial field, including inherited constraints; a new local response hypothesis is not proof of global unification.

## Evaluation scope

The empirical pilot uses the existing optical archives. Classical single-detector contrast and quantum coincidence contrast are observable response charts, not assumed to be identical physical states. Nominal scan index is a candidate repeated operation; recorded position jitter limits this approximation. One shared shift action is learned from training scans; select rank on disjoint validation scans and evaluate on held-out scan IDs with a fixed initial calibration window. Compare with persistence, constant-window and validation-selected shared autoregression baselines. The common initial window has eight points and candidate ranks 1 through 8. Use scan IDs 0–7 for training, 8–10 for validation and 11–13 for testing in each chart. Other v10 constraints remain unchanged; cross-apparatus intrinsic generators and joint-outcome predictions remain unresolved. No fresh independent confirmation is available from these previously inspected archives.

## Reproduction and executed results

Run from the experiments directory with NumPy, pandas and SciPy installed:

```sh
python cet_discover.py synthetic 20261212
python cet_discover.py synthetic 20261213
python cet_discover.py build DATA_DIR/data.zip base_field_v10_partial.json base_field_v11_partial.json
python cet_discover.py test DATA_DIR/data.zip base_field_v11_partial.json
python cet_discover.py regression DATA_DIR base_field_v11_partial.json regression_results.json
```

Forty hidden finite linear programs (dimensions 1–4, two random seeds, four different compositional equalities and independently generated controls) recovered observable dimension and predicted 4,000 longer sampled words to maximum absolute error 1.67e-15. All 32 planted relations were recovered in the identified actions; aggregate and refinement errors were below 1e-12. An active query discriminated between rank-one and rank-two candidates learned from an initial block. This qualifies only this finite-linear hypothesis class. No automatic library compression or general nonlinear synthesis is implemented.

The empirical candidate has rank three. On six test scans, the conditional contrast MAE is 0.13672 classical and 0.12705 quantum (99 points each); validation-selected shared autoregression yields 0.12992 and 0.16240. Constant-window means yield 0.30355 and 0.56780. The classical autoregression is stronger; the spectral model is stronger on the quantum scans. The inherited v10 tests ran against the same v11 field and retained their results. No quantum formalism was used. These previously inspected archives supply development evidence only. No physical wavelet law or cross-apparatus intrinsic generator has been identified.

## Subsequent audits

See [v12 baseline audit](review_results.md): sinusoidal baselines beat the shared shift model. See [v13 spectral reconstruction](v13/report.md) for a nonperiodic test of compatible observational sections. The three experiment selection gates in the generative methodology govern new tests.
