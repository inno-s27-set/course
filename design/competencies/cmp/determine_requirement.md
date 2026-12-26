<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/determine_requirement.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:determine_requirement · Determine which requirement applies

## Expected performance

Given versioned rules and a concrete case, the student can identify the applicable expectation or explain why the rules cannot yield a unique answer.

## Observable evidence

- Match the release, actor and starting state to the scope of each rule.
- Derive the expected result under each applicable clause.
- Distinguish a superseded rule from a live conflict.
  Give a case that exposes the conflict and state what needs clarification.

## Practice and individual evidence

- **Lab practice.**
  Compare a release that counts every vote cast with one that counts only the latest vote per voter.
  Predict the vote counts for a switch under each rule.
- **Possible individual demonstration.**
  For a changed release, compare “only the owner may close” with “any teacher may close”.
  Use a second teacher to show the conflict if both rules remain active and give the verdict if the first was retired.
- **Passing minimum.**
  None proposed for this target.
  The exam supplies the mandatory criteria for the incident.

See the [shared limits on live assessment](../README.md#what-the-exam-can-establish).

## Dependencies

None within SET.
An applicable rule provides the expectation for [judging compliance](judge_compliance.md).

## Permitted support

The [shared conditions for independent work](../README.md#conditions-for-independent-work) apply.
Staff supply a release label, dated rules, their status and an example action.

## Why it matters

A reviewer can run a precise test against an obsolete rule or approve a change by silently choosing between incompatible requirements.
See the [quality example](../../plans/quality.md#instructor-example--a-requirement-changes).
