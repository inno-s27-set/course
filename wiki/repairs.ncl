{
  id = "TOPIC:repairs",
  concepts = {
    distinguishing_case = {
      id = "CONCEPT@TOPIC:repairs//distinguishing_case",
      key = "distinguishing_case",
      kind = "concept",
      title = "Distinguishing test case",
      definition = m%"
        A distinguishing test case gives different outcomes under two proposed implementations.
        Start with the [requirement](requirements.md) and calculate the expected result.
        Read each [diff](patches.md) and write down the condition where the implementations make different decisions.
        Choose a reachable input that satisfies that condition.
        If the requirement permits both outcomes, the case distinguishes behavior but cannot decide correctness.
      "%,
    },
    counterexample = {
      id = "CONCEPT@TOPIC:repairs//counterexample",
      key = "counterexample",
      kind = "concept",
      title = "Counterexample",
      definition = m%"
        A counterexample is one valid case that contradicts a general claim.
        A repair that handles only the reported examples can overfit the tests.
        Look for constants, special branches or ignored inputs.
        Try a different value in the same [input group](testing.md#equivalence_partitioning) and check the exact result.
      "%,
    },
    regression = {
      id = "CONCEPT@TOPIC:repairs//regression",
      key = "regression",
      kind = "concept",
      title = "Regression",
      definition = m%"
        A regression is behavior that worked before a change and fails afterwards under equivalent conditions.
        Establish a [baseline](experiments.md#baseline) for each row in each copy.
        Apply one candidate per copy, verify the running build and repeat each row from its starting fixture.

        Reject a candidate if a valid case contradicts the requirement.
        Recheck the chosen version against the original failure and the control through the user interface.
        Preserve a regression test for the defect.
        If both repairs fail, report both failures.
        If the evidence leaves a tie, say what further check could resolve it.
      "%,
    },
  },
  principles = {
    passing_examples = {
      id = "PRIN@TOPIC:repairs//passing_examples",
      key = "passing_examples",
      kind = "principle",
      title = "Passing examples leave untested behavior open",
      definition = m%"
        Two repairs can agree on every supplied example.
        Create a prediction table before running them.
        Include the original failure, a previously working control and the distinguishing case.
        For each row, record the expected result and both predictions separately from the observations.
      "%,
    },
  },
  article = {
    title = "Comparing proposed repairs",
    sections = [
      concepts.distinguishing_case,
      concepts.counterexample,
      principles.passing_examples,
      concepts.regression,
    ],
  },
}
