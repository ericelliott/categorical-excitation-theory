# Data availability and experimental provenance

The three archives used in v10/v11 are development data. The nonlinear fixed-position archive informs v12; Delft outcomes remain reserved. Neither contributes to v11. All five local archive SHA-256 digests have been computed. The first three match the frozen field's recorded provenance. Publisher-side byte identity has not been independently checked.

| Dataset and source | Local archive | Measured quantities and use |
| --- | --- | --- |
| [Fast quantum interferometry with energy-entangled photons](https://doi.org/10.5061/dryad.1rn8pk154), Dryad | data.zip | Classical singles, quantum coincidence scans, stage positions, repeated detector exposures. Learn count constraints, exposure response and shared fringe recurrence. |
| [Bell inequality violation in frustrated interference](https://doi.org/10.5061/dryad.7m0cfxq59), Dryad | doi_10_5061_dryad_7m0cfxq59__v20250718.zip | 1,184 records of settings, singles, twofold and fourfold coincidences. Learn compatible-event constraints and test conditional fourfold bounds. |
| [Photonic hyperentanglement in polarisation and frequency via joint spectrum shaping](https://zenodo.org/records/18833943), Zenodo | dataset.zip | Polarization-resolved time-of-flight histograms and coincidence scans. Test conditional event bounds and aggregate throughput in an unmeasured polarization block. |
| [Experimental Higher-Order Interference in a Nonlinear Triple Slit](https://doi.org/10.5281/zenodo.5775886), Zenodo | hoiDataPublic.rar | Eight configurations of three optical inputs, repeated output power readings and position scans. Fixed-position cycles inform v12; position scans reserved. |
| Hensen et al., [Loophole-free Bell-inequality violation using electron spins separated by 1.3 kilometres](https://doi.org/10.4121/uuid:6e19e9b2-4a2d-40b5-8dd3-a660bf3c0a31), 4TU.ResearchData (2015); [article](https://doi.org/10.1038/nature15759) | Delft electron-spin Bell experiment.zip | 4,746 candidate event records, timestamps, local random settings, heralding and readout detection times, run identifiers and validity markers. Reserve raw outcomes for cross-apparatus evaluation of a frozen correlation model. |

The Delft and hyperentanglement source records have been independently located. The two Dryad and nonlinear-interference identifiers are recorded from acquisition provenance; their DOI redirects could not be independently opened during this documentation pass.

## SHA-256 archive fingerprints

```
ab1edd1d929e83e7b30152a4bda11929f13d655633d0cb3c789fec6a4c44fe4b  data.zip
50191ae617faa7c7c804c6818b30908402156f52a75613d73f3964767178187c  doi_10_5061_dryad_7m0cfxq59__v20250718.zip
a521b5d28653b50565900138201a3f3e93d42b853850c053a1351eb9909e0952  dataset.zip
de3047ac52facc69bacd037f93ee9c06532a3c21f9a0259b7a7f78337f7e24e3  hoiDataPublic.rar
c28eb0f075759aef620a0b2e00a70fd675ce712bc8214d11c103f5a3d29492c0  Delft electron-spin Bell experiment.zip
```

## Executed learning and evaluation (v11)

- Interferometry: scan IDs 0–7 train, 8–10 select rank, 11–13 test; eight initial contrast samples per test scan calibrate the readout, with the remaining 33 predicted. Exposure durations up to one second train the rate hypothesis, longer exposures test it. These are conditional response tests, not evidence that an intrinsic physical law has been identified.
- Frustrated interference: file VBI_Coincidence_20230707.dat, zero-based rows 0–895 train and 896–1183 test. Lower-order measured counts from the target row condition the fourfold bound. No prediction of the joint distribution from settings alone.
- Hyperentanglement: minus-preparation scans (594 records) constrain compatible event geometry, plus-preparation scans (594 records) test conditional bounds. Aggregate 36 polarization-resolved histograms into nine basis-pair blocks; eight train the throughput hypothesis, RL/RL withheld. This predicts total counts, not the full spectral distribution. Unused archive members are not training inputs.

## Proposed nonlinear-interference investigation

Register complete acquisition cycles and positions, preserving repeated readings and all eight input configurations, including the blocked baseline. Partition entire cycles before using outcomes to select models; reserve positions for a distinct transfer evaluation. Compare lower-order and higher-order effective subset response hypotheses, account for correlated readings and drift, and report cycle-level uncertainty. For measured output power m(S), test

    I3 = m(ABC) - m(AB) - m(AC) - m(BC) + m(A) + m(B) + m(C) - m(empty).

Nonzero I3 in a nonlinear apparatus does not imply violation of quantum mechanics or the Born rule. Opening and closing inputs changes the physical interaction. Do not assume these responses are a quantum measure on a common event space. Exclude accompanying simulations from empirical learning and scoring. A prediction conditioned on seven measured configurations must be labeled conditional. This protocol is proposed, not executed.

## Reserved Delft electron-spin evaluation

The archive contains bell_open_data.txt (4,746 candidate records), bell_open_data_header.ods (column descriptions), bell_open_data_readme.rtf and bell_open_data_analysis_example.py (the authors' trial selection and CHSH analysis). Candidate records are not all valid Bell trials. Fix the authors' published heralding, invalid-marker, excitation and spin readout definitions before scoring, without tuning filters on outcomes. Register the accepted-event set and uncertainty procedure when the evaluation is executed.

Use the entire eligible trial set as a reserved cross-apparatus test of a model frozen before outcome inspection. Predeclare the mapping from local settings to lens demands, joint probability predictions, and scoring against simple correlation and independent quantum benchmarks. No Delft outcome fitting or calibration is permitted for this transfer claim. A feasibility check of a correlation bound or reproducing the published CHSH statistic is not an independent prediction. If the frozen model cannot predict the joint outcomes, record that limitation rather than fitting a new generator.

Only archive contents, record count and schema/analysis documentation were inspected in this registration pass. Outcome values were not analyzed. This is an outcome-unexamined local archive, not a blinded experiment: the published aggregate results and earlier exploratory Delft fits are known. Any prior Delft-derived parameters must be excluded from the candidate being evaluated. Fresh independent confirmation remains necessary.

## Historical benchmarks

Earlier Bell pilots refer to published Delft counts and assumed quantum response structure. Their raw-data provenance has not been independently verified and they are excluded from v11. Ideal quantum benchmarks and reproducibly seeded synthetic program tests are separate from empirical field reconstruction.

## Reproducibility

Record source version, archive hash, measurement semantics, calibration, eligible and excluded data, exact split membership, model selection and evaluation role. Register each dataset in this inventory and cite it in the manuscript before reporting results. Use all eligible development observations in the shared reconstruction; freeze the entire candidate before evaluating reserved outcomes. Once inspected, outcomes become development evidence for later revisions.

## Executed v12 and v13

Nonlinear fixed-position cycles 640–699 train, 700–719 validate, 720–740 test, using all eight subset acquisition means. See [v12 report](review_results.md). The position scans remain reserved. For v13 the hyperentanglement archive's 36 polarization-resolved time-of-flight histograms are aggregated from 700×700 to 35×35 cells. Six complete basis-pair blocks (lower triangular with basis order HV, DA, RL) train, HV×DA validates, HV×RL and DA×RL test. No target totals or local marginals enter the model. This is previously inspected development data, not fresh independent confirmation. See the [v13 protocol](v13/protocol.md).
