<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/verify_deployment.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:verify_deployment · Verify a deployed revision

## Expected performance

The student can decide whether a specified endpoint serves the reviewed and tested revision and whether the required behavior is visible there.

## Observable evidence

- Compare the reviewed revision with the CI run and the build identifier returned by the target service.
- Replay the required scenario at that endpoint and compare the result with the requirement.
- Report version identity and behavior separately.
  If the identifier is missing, leave identity unresolved.

## Practice and individual evidence

- **Lab practice.**
  Check the vote switch on staging after a guided deployment.
- **Possible individual demonstration.**
  Given a changed build, show all three identifiers and the observed counts.
  Explain how a stale build could still pass the scenario.
- **Passing minimum.**
  None proposed for this target.
  The local repair exam supplies no staging or CI comparison.

See the [shared limits on live assessment](../README.md#what-the-exam-can-establish).

## Dependencies

[Judging compliance](judge_compliance.md) supports the behavior verdict.

## Permitted support

The [shared conditions for independent work](../README.md#conditions-for-independent-work) apply.
Staff supply the review and CI records, staging URL, build lookup and guided deployment steps.

## Why it matters

A customer may still be using an older build after the reviewed change passes CI.
