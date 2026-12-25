{
  id = "TOPIC:requirements",
  concepts = {
    functional_requirement = {
      id = "CONCEPT@TOPIC:requirements//functional_requirement",
      key = "functional_requirement",
      kind = "concept",
      title = "Functional requirement",
      definition = m%"
        A functional requirement states what the system must do under specified conditions.
        Find the applicable version and identify the actor, action and observable outcome.
        Record any ambiguity before using the rule as a [test oracle](testing.md#test_oracle).

        Suppose a library allows a member to renew an active loan once for seven days if nobody has reserved the book.
        Does the extension start today or on the old due date?
        A test needs that decision from the specification.
      "%,
    },
    acceptance_criterion = {
      id = "CONCEPT@TOPIC:requirements//acceptance_criterion",
      key = "acceptance_criterion",
      kind = "concept",
      title = "Acceptance criterion",
      definition = m%"
        An acceptance criterion gives a checkable condition for accepting the behavior.
        Write down the starting facts, the action and what a reader should observe afterwards.

        If the rule specifies an extension from the old due date, take an eligible loan due on 10 May.
        Renew on 6 May and expect 17 May.
        Renewing on 10 May would conceal a calculation that starts from today.
      "%,
    },
    state_transition = {
      id = "CONCEPT@TOPIC:requirements//state_transition",
      key = "state_transition",
      kind = "concept",
      title = "State transition",
      definition = m%"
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
      "%,
    },
  },
  principles = {
    independent_expectation = {
      id = "PRIN@TOPIC:requirements//independent_expectation",
      key = "independent_expectation",
      kind = "principle",
      title = "Derive the expected result independently of the implementation",
      definition = m%"
        Calculate the answer from the rule before looking at the run.
        Copying the program’s calculation into a test can reproduce the same mistake.
        If the requirement leaves an outcome open, identify what needs clarification in the [report](evidence.md).
      "%,
    },
  },
  article = {
    title = "Deriving expected behavior",
    sections = [
      concepts.functional_requirement,
      concepts.acceptance_criterion,
      concepts.state_transition,
      principles.independent_expectation,
    ],
  },
}
