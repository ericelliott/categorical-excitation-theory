---
name: fix
description: Review and revise CET mathematics, empirical reconstruction, and predictions until actionable violations and prediction errors are resolved or explicitly blocked.
---

# /fix

Primary requirement: predictions must follow from CET's mathematical structure and empirically reconstructed relational invariants. Interpolated lookup tables, generic regressors, and independent models packaged as a shared field are baselines, not CET realizations.

## /review

Inspect the manuscript, implementation, field artifacts, data provenance, and actual execution results. Trace each prediction from empirical constraints through learned intrinsic relational functions, admissible categorical morphisms, and parametric lenses of the frozen field.

Stack-rank issues by severity. For each, identify evidence, violated requirement, root cause, proposed minimal fix, and regression risk.

Check:
- Relational invariants are the primary reconstruction objects; coordinate choices are representations, not physical structure.
- The field itself is learned jointly from compatible observations; lenses do not absorb all learned structure.
- Every predictive function is derived from stated CET constraints or learned within a justified admissible class. Distinguish deductions, empirical constraints, and modeling priors.
- Composition relations have independent empirical or mathematical justification.
- Identifiability is assessed up to structure-preserving equivalence; unresolved ambiguity yields prediction bounds.
- Complexity accounts for field, lenses, and residuals; test cross-experiment transfer and ablate shared structure.
- Apparatus calibration, uncertainty, and observation semantics are respected.
- No imported QM mechanism, target encoding, arbitrary coordinate alignment, or held-out leakage.
- Incorrect predictions are investigated as possible failures of the theory, reconstruction, calibration, or implementation. Do not assume the theory is correct.
- Claims, proofs, code, artifacts, and actual execution results agree.

## /revise

Resolve the highest-priority actionable issues with minimal effective changes. Preserve foundational tenets and established results unless evidence warrants an explicit theoretical revision. Update mathematical constraints before implementation when the defect is mathematical. Reconstruct the shared field from training data, freeze it, and test through lenses. Compare with regression baselines and independent models. Preserve failed results. Once inspected, held-out data become development data; use fresh untouched observations for confirmatory tests. Never tune to a target and call the result a prediction.

## Loop

```
/fix {
  issues = /review
  while actionableImportantIssues(issues) {
    /revise(issues)
    executeReproducibleChecks()
    issues = /review
    if blockedOrNoProgress: break
  }
  report(resolved, remaining, evidence, blockers)
}
```

Stop when important actionable issues are resolved, or when missing evidence, nonidentifiability, or lack of progress blocks a justified revision. Do not manufacture constraints or endlessly tune. Report unresolved failures and what evidence could discriminate alternatives.
