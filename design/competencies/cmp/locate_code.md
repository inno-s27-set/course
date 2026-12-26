<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/locate_code.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:locate_code · Locate code by responsibility

## Expected performance

Given a user action and a component map, the student can find the code that makes a specified decision.

## Observable evidence

- Identify the relevant route and its handler.
- Follow the calls to the operation that implements the rule.
- Show how the action reaches that operation and distinguish it from nearby code that only forwards or displays the value.

Following a disclosed change can demonstrate how the action reaches the operation.
Naming the changed line alone shows neither that trace nor independent location.
For independent evidence, observe the search for a related responsibility outside the supplied diff, with its location left open.

## Practice and individual evidence

- **Lab practice.**
  Follow the results route to the function that counts the votes.
- **Possible individual demonstration.**
  Start from a vote request and show where the application decides whether voting is still open.
  Explain why the handler alone does not settle the question.
- **Passing minimum.**
  None proposed for this target.
  The exam can supply the relevant function or accept a trace using logs.

See the [shared limits on live assessment](../README.md#what-the-exam-can-establish).

## Dependencies

None within SET.
Students can locate a rule before [explaining its execution](explain_transformation.md).

## Permitted support

The [shared conditions for independent work](../README.md#conditions-for-independent-work) apply.
Staff supply a component map, route list, searchable source and a worked route.

## Why it matters

A maintainer who can read a supplied function may still change the display when the shared calculation needs attention.
See the [architecture example](../../plans/architecture.md#proposed-teaching-and-assessment-for-agreed-outcomes).
