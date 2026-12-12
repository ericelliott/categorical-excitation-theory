# Empirical discovery and experiments

We use real measured classical and quantum optical interactions to discover the relational functions of one candidate world model. Three experimental archives supply interference and detector-count scans, frustrated-interference coincidences, and photonic coincidence and polarization-resolved arrival-time measurements. The shared reconstruction pipeline learns constraints and candidate operations from development observations, freezes the partial field, and predicts held-out observations through its lenses. Standard quantum equations are not used in this discovery pipeline.

## Data availability

The [dataset inventory](datasets.md) documents five archives, source links, fingerprints, learning roles and evaluation protocols. The nonlinear fixed-position data inform v12; Delft outcomes and nonlinear position scans remain reserved.

## Contextual bridge audit

[Proof, controls and qualification](bridge/report.md) · [Executable](bridge/bridge.py) · [Results](bridge/results.json). We stop adding apparatus-specific chart data. The exact positive-Gram overlap calculation identifies the missing cross-section contractions and the number of independent bridge measurements needed to identify them in the interior. The 64 hidden-geometry controls validate the numerical method; no new physical law or real-data predictive improvement is claimed. Delft outcomes are untouched. The existing v13 artifact is unchanged.

## Current v13 reconstruction

[Protocol](v13/protocol.md) · [Report and mathematical construction](v13/report.md) · [Frozen field](base_field_v13_partial.json) · [Held-out results](v13/results.json)

The shared spectral measure improves held-out joint-distribution TV by 16% relative to a separable spectrum, with no target calibration. The proposed extra correlation transfer fails against conditional independence. The v12 constraints are preserved; all regression predictions use the same v13 artifact. The partial field is not a demonstrated unified intrinsic algebra.

## v12 audit

[Protocol](protocol.md) · [Report](review_results.md) · [Frozen field](base_field_v12_partial.json). Nonlinear subset composition rejects the fixed additive-amplitude model, but the learned correction loses to a constant baseline. The sinusoidal baseline defeats the v11 fringe model. These are retained negative results.

## Historical v11 results

| Test | Result |
| --- | --- |
| Hidden linear programs | 40 recovered; 4,000 unseen compositions predicted to numerical precision |
| Quantum coincidence contrast | MAE 0.12705; autoregressive baseline 0.16240 |
| Classical detector contrast | MAE 0.13672; autoregressive baseline 0.12992 |
| Unseen polarization block, total counts | 2.35% relative error; constant baseline 5.13% |
| Conditional fourfold coincidence bounds | 882/882 covered; 24 point-identified; simpler count constraints explain the bounds |

The contrast tests use eight initial samples per held-out scan for both models. Count bounds use measured lower-order counts from the target context. The archived results are development evidence; the physical generator connecting the experimental domains remains unidentified.

The [generative field methodology](generative_field_methodology.md) and [executable discovery protocol](discovery_methodology.md) describe the construction, proof conditions, splits, baselines and limitations.

## Historical empirical reconstruction (v11)

Use [cet_discover.py](cet_discover.py) to build and test [the v11 partial field](base_field_v11_partial.json). See [empirical results](empirical_results.json), [synthetic seed one](synthetic_results.json), [synthetic seed two](synthetic_results_seed2.json), and [inherited regression results](regression_results.json). Reproduction commands and split definitions are in [discovery methodology](discovery_methodology.md).

## Historical empirical reconstruction (v10)

The earlier candidate is [one partial relational constraint presentation](base_field_v10_partial.json). The reconstruction and prediction interface is [cet_one_field.py](cet_one_field.py). See [development results](cet_one_field_results.json) and [methodology revision](cet_methodology_revision.md). It is not an identified global physical field.

With the three original archives in DATA_DIR (filenames listed in the script), run:

    python -m pip install numpy pandas scipy
    python experiments/cet_one_field.py build DATA_DIR /tmp/cet-field.json
    python experiments/cet_one_field.py test DATA_DIR /tmp/cet-field.json /tmp/cet-results.json

To score the committed frozen candidate without reconstructing it, use the committed field JSON instead of /tmp/cet-field.json in the test command. The archive hashes and conditioning limitations are recorded in the artifacts. The earlier scripts below are historical benchmarks and development baselines, not the current CET prediction interface.

# Quantum lens benchmarks

## Reproduction

Python 3.10+ and NumPy are required.

    python -m pip install numpy
    python experiments/quantum_lenses.py

The script defines 348 assertions with absolute tolerance 1e-10 and zero relative tolerance. Run it to verify the results. No random sampling or fitting is used.

## Model

The fixed source is a density operator rho. The lens parameter is a POVM (a tuple of positive effects summing to identity). The setter replaces only the context; the readout is Tr(rho E_i). Unitary changes of measurement basis are represented by conjugating effects. The code treats arrays as immutable by convention; the frozen dataclass does not enforce deep immutability.

## Benchmarks

- Lens laws: four assertions.
- Interference and open interferometer: 33 phase points.
- Partial which-path marking: three marker overlaps at each phase.
- Quantum eraser: unconditional uniform distribution and complementary conditional fringes at 33 phases.
- CHSH: ideal singlet value 2 sqrt(2).
- No-signaling: both marginals across 25 setting pairs.
- Peres-Mermin contextuality: six commuting contexts, parity contradiction.
- Rabi oscillation: 17 rotation angles.
- Quantum Zeno: five measurement counts; conditional survival uses the standard repeated projective measurement assumption.
- Entanglement swapping: joint Bell-basis probabilities for two initially entangled pairs.

## Empirical anchors

These are ideal theoretical benchmarks of experimentally studied phenomena, not a fit to raw experimental data. Relevant experimental literature includes:

- Tonomura et al., Demonstration of single-electron buildup of an interference pattern, American Journal of Physics 57, 117 (1989), https://doi.org/10.1119/1.16104
- Hensen et al., Loophole-free Bell inequality violation using electron spins separated by 1.3 kilometres, Nature 526, 682 (2015), https://doi.org/10.1038/nature15759
- Kirchmair et al., State-independent experimental test of quantum contextuality, Nature 460, 494 (2009), https://doi.org/10.1038/nature08172
- Kim et al., A delayed choice quantum eraser, Physical Review Letters 84, 1 (2000), https://doi.org/10.1103/PhysRevLett.84.1
- Itano et al., Quantum Zeno effect, Physical Review A 41, 2295 (1990), https://doi.org/10.1103/PhysRevA.41.2295
- Pan et al., Experimental entanglement swapping, Physical Review Letters 80, 3891 (1998), https://doi.org/10.1103/PhysRevLett.80.3891

## Interpretation and limitations

The common lens interface reproduces the ideal quantum predictions without changing its source during readout. This is a consistency demonstration using standard quantum mechanics, not a derivation of Hilbert spaces, the Born rule, tensor products, unitary dynamics, or measurement instruments from CET. The Zeno benchmark assumes conditional projection and is not a full history-space construction. Each preparation has its own fixed density operator; a single universal field encompassing all preparations has not been constructed. These ideal benchmarks contain no experimental raw data, noise model, uncertainty analysis, or independent empirical discrimination. The separate Bell pilots are exploratory quantum-model fits; their data provenance and numerical results require independent verification. They do not establish CET's underlying ontology. A classical joint assignment to all contextual outcomes is excluded by the Bell and Peres-Mermin results under their respective assumptions.
