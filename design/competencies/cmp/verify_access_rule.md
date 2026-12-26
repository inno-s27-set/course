<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/verify_access_rule.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:verify_access_rule · Verify an access rule

## Expected performance

Given an access rule, the student can establish whether the permitted actor can perform an action and the restricted actor is prevented from changing state.

## Observable evidence

- Choose an authorized control and a restricted session for the same resource.
- Compare responses and resulting state from equivalent starting conditions.
- Explain whether the evidence distinguishes enforcement from a broken action or a misleading response.

## Practice and individual evidence

- **Lab practice.**
  Try closing an open poll as another teacher and as its owner.
- **Possible individual demonstration.**
  For a different poll, identify the owner and show whether voting remains open after denial and closes after the owner acts.
  Explain why a denial message alone is insufficient.
- **Passing minimum.**
  None proposed for this target.
  The exam may sample a different quality criterion.
  Checking vote counts tells us nothing about who is allowed to vote.

See the [shared limits on live assessment](../README.md#what-the-exam-can-establish).

## Dependencies

[Judging compliance](judge_compliance.md) supplies the basis for the verdict.

## Permitted support

The [shared conditions for independent work](../README.md#conditions-for-independent-work) apply.
Staff supply an ownership rule, two teacher sessions, a working close request and reset instructions.

## Why it matters

A release reviewer needs to check both that unauthorized changes are blocked and that legitimate users can still work.
