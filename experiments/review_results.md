# v12 nonlinear response and periodic baseline audit

## Result

The nonlinear three-input power data reject fixed additive-amplitude subset semantics. Using the eight independently measured input configurations, the third-order Möbius coefficient is nonzero on all 21 held-out acquisition cycles (mean 57.2181 mW; range 17.9928–78.1463 mW). The mean Gram matrix inferred from lower-order responses has eigenvalues -26.7978, 24.6602, 404.1789 mW; all 21 cycle Gram matrices have negative minimum eigenvalues. This rules out a single fixed set of additive Hilbert vectors whose squared-sum norms equal the measured powers above a common background. It does not rule out Hilbert geometry of the underlying field or standard quantum mechanics, because the input configurations change nonlinear interaction dynamics.

For a set function m, Möbius inversion gives the unique coefficients c(S)=sum_{T subset S} (-1)^(|S|-|T|)m(T), with m(S)=sum_{T subset S}c(T). Substituting m(S)=m(empty)+||sum_{i in S}v_i||^2 forces c(S)=0 for |S|>2 and yields a positive semidefinite real Gram matrix G with diagonal c({i}) and off-diagonal c({i,j})/2. Conversely, if those high-order coefficients vanish and G is positive semidefinite, a real Gram factorization constructs such vectors. This establishes necessary and sufficient conditions for that restricted model, not a physical measurement axiom.

The stationary third-order coefficient learned from 60 cycles is 60.5955 mW; it beats the pairwise candidate on 20 validation cycles (MAE 8.3983 vs 63.9325 mW). On 21 evaluation cycles, the conditional all-open MAE is 13.7747 mW, versus 57.2181 mW for the pairwise candidate and 13.5365 mW for the training mean of all-open power. The correction reduces pairwise error but fails the constant baseline. Three contiguous groups of seven cycles have means 58.5546, 56.8417 and 56.2580 mW. Descriptive moving-block bootstrap intervals for blocks of length 3, 5 and 7 are recorded in the results; assumptions of stationarity and block exchangeability are not established. The 84,000 power readings are not independent replicates; the evaluation has 21 acquisition cycles. The degree-three unconditional subset model is saturated on three inputs and provides no discovery of a reusable intrinsic generator.

## Periodic-signal ablation (reviewer request)

A sinusoid plus offset admits a rank-three shift realization. We fitted shared and separate frequencies from the v11 training scans on the nominal sampling grid, selected between them on the original validation split, and fitted per-scan offset and sine/cosine coefficients using only the same eight initial calibration samples as the CET and AR models. Separate frequencies won validation. Held-out contrast MAE was 0.02262 classical and 0.05593 quantum, compared with 0.13672 and 0.12705 for the shared Hankel realization. The stronger sinusoidal baseline explains the predictive advantage over autoregression. These previously inspected optical scans cannot demonstrate intrinsic cross-domain transfer. The baseline search uses a finite numerical frequency grid and local refinement, not a certified global optimum. This is a separate benchmark; it is not added as an intrinsic field law.

## Field status

One frozen v12 partial artifact preserves v11 and adds the stationary nonlinear response as an explicitly apparatus-specific candidate. The nonlinear lens and inherited optical and coincidence tests all use this artifact through UnifiedField. No intrinsic cross-apparatus relation is established. The previous optical and count metrics are unchanged; all inherited checks passed. The field is not qualified as a global physical realization. No position-scan values, simulations, or Delft outcomes were read by these scripts. No new blind confirmation or derivation of strong positivity is claimed. The next target is a composition test on linear multipath interactions or a justified contextual joint-correlation law that makes predictions before accessing Delft outcomes.

## Reproduction

From this directory (requires Python 3.10+, NumPy, pandas, SciPy and system libarchive):

    python cet_nonlinear.py build DATA_DIR/hoiDataPublic.rar base_field_v11_partial.json base_field_v12_partial.json
    python cet_nonlinear.py test DATA_DIR/hoiDataPublic.rar base_field_v12_partial.json nonlinear_results.json
    python periodic_baseline.py DATA_DIR/data.zip periodic_baseline_results.json
    python regress.py DATA_DIR base_field_v12_partial.json

The split and candidate rules were written to protocol.md before reading outcome values from the held-out cycles. The archive had previously been inspected at the schema level and its published scientific conclusion is known; this is not independent blinded confirmation.
