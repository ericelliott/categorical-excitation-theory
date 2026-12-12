# v13: predicting complete observational sections from a shared spectral measure

## Result and scope

A shared spectral-polarization representation improves prediction of two completely withheld basis-pair blocks (eight outcome histograms), without target counts, target marginals or target calibration. Average total variation (TV) falls from 0.0464160 for a polarization-independent spectral shape to 0.0390016 (15.97% relative reduction). Cross entropy also decreases on both blocks. The best model is conditional independence of the two polarization outcomes given the joint arrival-time bin. Transferring residual correlations from the reversed block loses on validation; the simple shared conditional-independence model itself is the strongest baseline, so there is no evidence for an additional intrinsic correlation generator. The full predeclared superiority criterion over this stronger baseline is not met. This is a real predictive improvement over the separable and reversed-context models, not evidence of a new physical law. The archived data were previously inspected; coarse aggregate counts were used by earlier versions. The new fit does not read those parameters. No fresh confirmation, intrinsic Hilbert metric, or cross-apparatus unification is established.

## Mathematical construction

For a complete binary outcome partition at each local setting (x,y) and a common spectral cell z, define four real moments of the normalized joint measure: M=sum_ab P(a,b,z), A_x=sum_ab a P(a,b,z), B_y=sum_ab b P(a,b,z), C_xy=sum_ab ab P(a,b,z), where a,b are +/-1. If the total and local marginal measures agree on overlapping sections, the first three moments are functions only of z, (x,z), and (y,z) respectively. Orthogonality of the four characters on {+1,-1}^2 gives the unique inverse:

    P(a,b,z) = (M(z) + a A_x(z) + b B_y(z) + ab C_xy(z))/4.

For each z, positivity is equivalent to |A|,|B| <= M and -M+|A+B| <= C <= M-|A-B|. The first three moments can be recovered by summation of any complete observed block covering the relevant local setting. No information about C for a wholly missing block follows from those marginal identities alone; any choice in the interval yields a compatible pairwise measure. The conditional-independence candidate C=A B/M (zero when M=0) is one feasible choice, not a deduction of the axioms. It corresponds to composing local conditional distributions on a shared spectral measure. On training blocks, observed C/M is retained and constrained to the feasible interval. These are context-wise joint measures, not a global joint assignment to incompatible settings. Each compatible block has a Hilbert realization via square-root probability vectors; this does not recover a common intrinsic field metric. Summing over finer spectral bins produces compatible coarser lenses without refitting. No temporal update is involved.

The empirical estimator pools the total distribution M over six training blocks and estimates A/M and B/M from matching local contexts by ratio of summed observed signed marginals to summed spectral masses. The candidate freezes these functions, the observed C functions and the selected continuation rule together. The reference/transfer baselines load training data separately; raw training histograms and test outcomes are not stored in the field. The dense empirical functions are finite chart data, not a compact universal algebra. The field inherits v12's local constraints and response candidates unchanged; it remains a partial presentation, not a demonstrated unified field. An initial implementation stored full training reference histograms in the artifact; refactoring separated them into baseline-only inputs and made the training-context cross moments explicit. The refactored test metrics agree exactly with the initial run. No new candidate or tuning was introduced after evaluation.

## Results

| Model | Validation TV | HV x RL test TV | DA x RL test TV | Test mean TV | Test mean cross entropy (nats) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Separable spectral shape | .055244 | .069588 | .023244 | .046416 | 6.101707 |
| Reversed-context joint probabilities and pooled spectrum | .060060 | .067933 | .042051 | .054992 | 6.103888 |
| Reversed-context full distribution | .066719 | .065727 | .041426 | .053577 | 6.103200 |
| Shared spectral conditional independence | .045938 | .060106 | .017897 | .039002 | 6.100043 |
| Transferred residual | .066815 | .062323 | .018406 | .040365 | 6.100472 |

36 histograms, 700x700 native bins, grouped into 9 complete measurement blocks. Six train, one validates, two test, with 35x35 coarse spectral cells. Test normalization is scoring only, not a calibration input. Target count rates are not predicted in this experiment. Only two held-out blocks; bins and counts are not independent experimental replicates. No statistical significance or cross-domain prediction claim is made. Training block reconstruction TV ranges from .01372 to .02953, so the overlap constraints are approximate in measured data. Predicted common total and local marginal identities hold to 3.47e-18; these are construction checks. Fine/coarse restriction matches exactly within numerical tolerance.

## Three-gate assessment

1. Physical insight: quantified nonseparable polarization/spectral dependence with cross-context predictive benefit on this preparation. No additional transferable cross-outcome residual, no intrinsic cross-apparatus law, and no claim of novelty for conditional independence itself. Partial result; the full stronger-baseline criterion fails.
2. Generalizable discovery: proved exact marginal identifiability and feasible extension interval for any compatible binary partitions. Reusable solver/field interface and explicit nonidentifiability boundary; not yet tested across apparatus types. Positive result for local section completion only.
3. Tractability: build 2.76s, score 2.82s, full regression/audit 5.09s wall time on the current CPU environment (final refactored run); peak RSS <=188 MB (decimal). Within the predeclared 60s/1GB budget. Stop; do not fit more candidates against these test blocks.

## Reproduction

Requires Python, NumPy, pandas, SciPy and libarchive (for inherited nonlinear regression). From this directory:

    python cet_spectral.py build /path/to/dataset.zip base_field_v12_partial.json base_field_v13_partial.json
    python cet_spectral.py test /path/to/dataset.zip base_field_v13_partial.json results.json
    python regress_v13.py /path/to/all/archives base_field_v13_partial.json regressions

Frozen SHA-256: 4085a876b7e87cc86ae235160e49f919f2c7ba6884620cc1e15040d175c553af. All inherited regressions use the same loaded SpectralField with unchanged earlier partial constraints. Delft and nonlinear position scans were not read. Independent confirmation requires another preparation or an independently calibrated cross-apparatus map. The current data cannot identify Delft spin joint probabilities from these optical conditional marginals; preserve the reserved outcomes.
