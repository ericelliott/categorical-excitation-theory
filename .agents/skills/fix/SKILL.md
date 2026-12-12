---
name: fix
description: Iterate CET review, revision, and backtesting until issues are resolved or explicitly blocked.
---

# /fix

Use [review](../review/SKILL.md) and [revise](../revise/SKILL.md).

```
/fix {
  issues = /review
  while actionableImportantIssues(issues) {
    /revise(issues)
    executeReproducibleChecks()
    issues = /review
    if blockedOrNoProgress: break
  }
  report(resolved, remaining, evidence, blockers, qualification)
}
```

CET predictions must arise from empirically reconstructed invariants and justified compositional constraints. A generic interpolator is only a baseline. Stop when evidence is insufficient; do not fabricate constraints or promote a failed model. Run a final review after every revision, including instructions, mathematics, code, and results. Distinguish candidate field, development backtest, and confirmed physical model.

The final review must verify the assumption gate in AGENTS.md. A partial feasible reconstruction is a valid stopping point when data do not identify a common relational algebra. Passing software checks, parameter-free fitting or ordinary counting identities alone cannot qualify a field.

## Single-field reconstruction requirement

Each iteration must review the one-field architecture, assumption gate, and simplicity requirement; revise justified constraints; rebuild and freeze one candidate; run backtests importing that version; and review results. Stop at an explicitly partial reconstruction when further structure is not identifiable. Do not claim success because a test can be made to pass with additional arbitrary complexity.

## Generative field loop

Follow [generative field reconstruction](../../../experiments/generative_field_methodology.md). Each iteration discovers or revises empirical constraints, synthesizes a candidate shared computational algebra, solves for its semantic and Hilbert realization, freezes one presentation, evaluates demanded sections and reviews accuracy, complexity, refinement consistency and transfer. Separate implementation checks from physical evidence. Stop at a partial presentation if the data do not identify a justified next rule. Do not invent a wavelet basis, monad semantics or recurrence to rescue a test.

Run the executable [discovery protocol](../../../experiments/discovery_methodology.md) for implemented subsets. Review identifiability, then revise shared generators or request the most discriminating missing observations. Execute blind synthetic qualification, empirical transfer, and inherited regressions using one frozen physical artifact; preserve failures and stop at the supported observable subset.

## Research priorities

Require all three experiment selection gates in AGENTS.md before each new experiment or iteration: discriminating physical insight, reusable discovery mechanism, and a practical bounded resource budget. Preserve negative results and independently held-out data. Review actual predictive improvement, transfer, and resource use after execution; stop or redesign if a gate fails.

## Explanatory compression qualification

Apply the central explanatory compression criterion in AGENTS.md. Audit total description cost at matched scope and precision, including all learned chart data, parameters and readouts. Require demonstrated generator reuse or replacement of independent descriptions and nontrivial predictive evidence. Do not add chart functions to rescue a failed model. When equally compact programs are observationally equivalent on development data but differ on the target, report ambiguity and identify discriminating bridge observations before using reserved outcomes.
