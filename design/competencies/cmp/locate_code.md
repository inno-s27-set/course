<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/locate_code.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:locate_code · Locate code by responsibility

## Description

Given a user action and a component map, the student can find the code that makes a specified decision.

## Why it matters

A maintainer who can read a supplied function may still change the display when the shared calculation needs attention.
See the [architecture example](../../plans/architecture.md#proposed-teaching-and-assessment-for-agreed-outcomes).

## Proficiency by indicator

See [proposed SET expectations](../../curriculum/expectations.md) for the meaning of entry, minimum and target. These proposals do not change grading rules.

### Find the handler for an action (`find_handler`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Use a worked route to explain which handler receives the request.
  **Evidence.**
  Method, path and handler registration.
- **Intermediate.**
  For a changed action, choose the matching route and justify the handler from the source.
  **Evidence.**
  The request matched to a registration and handler definition.
- **Advanced.**
  When routes overlap, apply dispatch order and explain which configuration could alter the match.
  **Evidence.**
  Competing routes, precedence evidence and any unresolved routing condition.

### Follow calls to the rule implementation (`follow_calls`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Follow marked calls and explain where the rule takes effect.
  **Evidence.**
  An ordered chain from handler to decision line.
- **Intermediate.**
  For a new rule, select the relevant calls and justify the path to the implementing operation.
  **Evidence.**
  Call sites linked to definitions and the final operation.
- **Advanced.**
  When dispatch depends on runtime configuration, trace alternative implementations and explain which path remains uncertain.
  **Evidence.**
  Possible call chains and the condition selecting each.

### Distinguish a decision from forwarding or display (`show_responsibility`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Given two marked lines, explain which computes the result and which displays it.
  **Evidence.**
  The decision expression and the value passed onward.
- **Intermediate.**
  For another action, justify the responsible location by showing how the action reaches it and what nearby code merely forwards.
  **Evidence.**
  A source path and contrasting roles for the decision and a nearby use.
- **Advanced.**
  When validation and presentation both alter a value, separate their effects and explain what source inspection alone leaves open.
  **Evidence.**
  A value path, distinct decisions and a runtime condition still to verify.
