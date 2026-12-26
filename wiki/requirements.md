<!--
This file is generated. Do not edit it directly.
Edit wiki/requirements.ncl or its imports instead.
Regenerate with build.py.
-->

# Deriving expected behavior

<a id="functional_requirement"></a>

## Functional requirement

A functional requirement states what the system must do under specified conditions.
Find the applicable version and identify the actor, action and observable outcome.
Record any ambiguity before using the rule as a [test oracle](testing.md#test_oracle).

Suppose a library allows a member to renew an active loan once for seven days if nobody has reserved the book.
Does the extension start today or on the old due date?
A test needs that decision from the specification.

<a id="acceptance_criterion"></a>

## Acceptance criterion

An acceptance criterion gives a checkable condition for accepting the behavior.
Write down the starting facts, the action and what a reader should observe afterwards.

If the rule specifies an extension from the old due date, take an eligible loan due on 10 May.
Renew on 6 May and expect 17 May.
Renewing on 10 May would conceal a calculation that starts from today.

<a id="state_transition"></a>

## State transition

A state transition describes how an operation takes a system from one state to another.
A precondition describes what must hold before the operation.
A postcondition describes what must hold after it.

| Before                    | Action      | Expected outcome          |
| ------------------------- | ----------- | ------------------------- |
| Eligible loan, due 10 May | Renew       | Due 17 May, renewal used  |
| Renewal used, due 17 May  | Renew again | Refused, still due 17 May |

An invariant is a property that must hold in every valid state.
Here the number of successful renewals per loan must stay between zero and one.
Check both the response and a fresh read of the loan.

<a id="independent_expectation"></a>

## Derive the expected result independently of the implementation

Calculate the answer from the rule before looking at the run.
Copying the program’s calculation into a test can reproduce the same mistake.
If the requirement leaves an outcome open, identify what needs clarification in the [report](evidence.md).

## Worked examples

- [Two shipping repairs pass the original checks](examples/shipping_fee.md)

[All concepts](README.md#concepts)
