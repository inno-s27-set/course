<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/verify-deployment.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:verify-deployment · Verify a deployed revision

## Description

The student can decide whether a specified endpoint serves the reviewed and tested revision and whether the required behavior is visible there.

## Why it matters

A customer may still be using an older build after the reviewed change passes CI.

## Proficiency by indicator

See [proposed SET expectations](../../curriculum/expectations.md) for the meaning of entry, minimum and target.
These proposals do not change grading rules.

### Match the served build to the reviewed revision (`match-build`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Use a marked build lookup to explain how the target identifier compares with review and CI records.
  **Evidence.**
  Endpoint, reviewed revision, tested revision and returned build identifier.
  **Tools.** None
- **Intermediate.**
  For a changed release, select the relevant CI run and justify the mapping from its artifact to the served build.
  **Evidence.**
  A trace from review through CI to the endpoint with any mismatch identified.
  **Tools.** None
- **Advanced.**
  When requests return different builds, compare samples and explain which revision claims remain unsupported.
  **Evidence.**
  Per-request build identities, CI links and limits on claiming a uniform deployment.
  **Tools.** None

### Check required behavior at the target endpoint (`replay-endpoint`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Follow a supplied staging replay and explain the result against the requirement.
  **Evidence.**
  Target URL, input, expected and observed behavior.
  **Tools.** None
- **Intermediate.**
  For a different release, choose a case exercising the required behavior and justify the endpoint verdict.
  **Evidence.**
  An endpoint-specific replay and a requirement-based comparison.
  **Tools.** None
- **Advanced.**
  When cached responses could mask a change, adapt the replay and explain which observations establish fresh behavior.
  **Evidence.**
  Contrasting requests, freshness evidence and a verdict bounded to the observed responses.
  **Tools.** None

### Report build identity and behavior separately (`report-findings`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Given a passing scenario and no build identifier, explain why identity remains unresolved.
  **Evidence.**
  A behavior verdict and a separate unknown identity finding.
  **Tools.** None
- **Intermediate.**
  For a new release, weigh build and replay evidence separately and justify each conclusion.
  **Evidence.**
  Two findings with independent citations, including any missing identifier.
  **Tools.** None
- **Advanced.**
  When mixed builds yield conflicting results, partition the report and explain which behavior can be assigned to each revision.
  **Evidence.**
  Build-specific findings, unassigned responses and limits on a deployment-wide conclusion.
  **Tools.** None

### Compare the running release with the requested revision (`compare-release`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Compare the build ID from the given endpoint with the requested commit independently of the checkout.
  **Evidence.**
  Show the endpoint, requested ID and returned ID or explain why a missing ID leaves identity open.
  **Tools.** None
- **Intermediate.**
  Choose a probe after a checkout change and determine whether the running release changed.
  **Evidence.**
  Show the requested revision, probe target and serving IDs before and after the change.
  **Tools.** None
- **Advanced.**
  When replicas disagree, determine which release claims the observations support.
  **Evidence.**
  Group build readings by target and time and identify any unverified replicas.
  **Tools.** None
