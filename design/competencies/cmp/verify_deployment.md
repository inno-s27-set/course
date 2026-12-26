<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/verify_deployment.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:verify_deployment · Verify a deployed revision

## Expected performance

The student can decide whether a specified endpoint serves the reviewed and tested revision and whether the required behavior is visible there.

## Why it matters

A customer may still be using an older build after the reviewed change passes CI.

## Observable evidence

- Compare the reviewed revision with the CI run and the build identifier returned by the target service.
- Replay the required scenario at that endpoint and compare the result with the requirement.
- Report version identity and behavior separately.
  If the identifier is missing, leave identity unresolved.
