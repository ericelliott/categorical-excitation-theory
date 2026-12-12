# Generative field reconstruction

The proposed [generative synthesis and lazy evaluation methodology](generative_field_methodology.md) extends the single-field architecture: synthesize one program from empirical relational constraints, construct its justified Hilbert realization, and evaluate demanded sections through frozen lenses. The [v11 discovery implementation and recovery protocol](discovery_methodology.md) implements finite-rank observable generator recovery, short-relation discovery, active discrimination and conditional lazy aggregation. It does not yet implement general monadic or wavelet synthesis.

## Current empirical reconstruction (v11)

Use [cet_discover.py](cet_discover.py) to build and test [the v11 partial field](base_field_v11_partial.json). See [empirical results](empirical_results.json), [synthetic seed one](synthetic_results.json), [synthetic seed two](synthetic_results_seed2.json), and [inherited regression results](regression_results.json). Reproduction commands and split definitions are in [discovery methodology](discovery_methodology.md).

## Historical empirical reconstruction (v10)

The current candidate is [one partial relational constraint presentation](base_field_v10_partial.json). The reconstruction and prediction interface is [cet_one_field.py](cet_one_field.py). See [development results](cet_one_field_results.json) and [methodology revision](cet_methodology_revision.md). It is not an identified global physical field.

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
