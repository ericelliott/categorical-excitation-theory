# CET: one field, simple composable rules

Historical v10 methodology revision, now incorporated in the repository. The active synthesis extension is [generative field reconstruction](generative_field_methodology.md); v10's results are preserved as development evidence.

## AGENTS.md

- CET posits exactly one physical field. All observations constrain the same reconstruction; experimental charts describe observational access. Partial constraints do not imply separate physical fields or establish that the global structure is identified.
- Use all eligible development observations to discover and validate shared constraints, preserving provenance, calibration, uncertainties and reasons for excluding incompatible or unparsed measurements. Seal evaluation outcomes until predictions have been scored; then incorporate them in a later version.
- Discover the smallest justified collection of reusable generators and relations. Compose those functions to construct the Hilbert representation. Derive the inner product from positive relational functionals where supported. Leave unidentified relations and mixed moments unresolved.
- Favor a handful of simple rules as a research preference, not an assumed numerical cap or physical axiom. Additional complexity must resolve a specific defect and demonstrate independent predictive benefit or mathematical necessity. Include field, lens, apparatus and residual complexity in comparisons. Do not add degrees of freedom simply to make tests pass.
- Only the shared reconstruction pipeline may write a new field version. Every CET backtest must import the same frozen field and predictive interface. No backtest-specific fitting, field construction or fallback interpolation. Separate labeled benchmarks may fit on the training split.
- Distinguish predictions conditional on other target-setting measurements from genuinely unobserved configurations. Record all conditioning inputs. A software composition identity is not empirical confirmation.
- Compare against the simplest sufficient rule. A constraint solver earns no new predictive credit when a simpler inequality implies the same bound. Require nontrivial shared intrinsic structure and independently tested transfer before qualifying the reconstruction as a physical field.

## .agents/skills/review/SKILL.md

Add a mandatory architecture audit: verify that all available observations enter shared constraint discovery or have explicit exclusion reasons; trace each prediction through the imported field's generators, relations, Hilbert construction and lens. Verify the artifact hash before and after each test. Audit the complexity of every additional rule, calibration and readout. Compare against the simplest adequate bound and independent physical/statistical baselines. Reject experiment-specific fitting and disguised lookup tables. Distinguish conditional bounds, out-of-band predictions, and fresh confirmation.

## .agents/skills/revise/SKILL.md

Rebuild only through the common reconstruction pipeline. Prefer removing unsupported complexity to adding fitted functions. Discover and validate generators and relations before constructing their Hilbert representation. Preserve unresolved extensions. Move prediction logic into the shared field interface; backtests only provide lens parameters and score outcomes. Preserve failures and rerun ablations.

## .agents/skills/fix/SKILL.md

Each iteration must review the one-field architecture, assumption gate, and simplicity requirement; revise justified constraints; rebuild and freeze one candidate; run backtests importing that version; and review results. Stop at an explicitly partial reconstruction when further structure is not identifiable. Do not claim success because a test can be made to pass with additional arbitrary complexity.

## Manuscript: a conditional construction

For jointly compatible detector events indexed by a nonempty subset S of four detectors, let m(S) be the measured intersection mass. If these are intersections of a common finite additive event measure, the exact-pattern masses are

    w(S) = sum_{T superset S} (-1)^(|T|-|S|) m(T).

The nonnegativity of every w(S) is necessary and sufficient for a realization on the nonempty event patterns. This follows from finite Möbius inversion. The nonempty patterns omit events on which no detector fires, whose count is not identified.

The indicator inner product is G(S,T)=m(S union T), and G=Z diag(w) Z^T, where Z(S,T)=1 if S is a subset of T and zero otherwise. Thus G is positive semidefinite, and quotienting null directions produces a local Hilbert representation. Because Z is invertible, its dimension equals the number of nonzero pattern masses. This is not physical dimensionality. Intersection of indicators is associative and commutative within a compatible event context, and addition of disjoint measures is additive.

Missing moments are constrained through nonnegative atom masses. Do not choose a point in the feasible set without justification. With every proper intersection known, each atom mass is affine in the missing full intersection and imposes an upper or lower bound; their intersection gives sharp bounds. This construction neither assumes nor supplies a joint classical event algebra across incompatible contexts, nor identifies an intrinsic global Hilbert metric. The event semantics themselves must be verified independently of algebraic consistency.

## Development backtest

The three previously inspected archives were used in selected count schemas. The field artifact is a single partial constraint presentation with local event relations and two apparatus-specific response hypotheses. It does not identify a single global Hilbert realization. The conditional fourfold bounds in the hyperentanglement data are entirely accounted for by the simpler triple-coincidence upper bound. No nontrivial cross-apparatus intrinsic generator was found. No fresh confirmatory evidence exists in these archives.
