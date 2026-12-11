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
