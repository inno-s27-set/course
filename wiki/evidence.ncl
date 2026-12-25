{
  id = "TOPIC:evidence",
  concepts = {
    prediction = {
      id = "CONCEPT@TOPIC:evidence//prediction",
      key = "prediction",
      kind = "concept",
      title = "Prediction",
      definition = m%"
        A prediction states what you expect to observe if a particular explanation holds.
        Record it before the run so an unexpected result remains visible.
        The requirement describes what should happen even when your hypothesis predicts a failure.
      "%,
    },
    observation = {
      id = "CONCEPT@TOPIC:evidence//observation",
      key = "observation",
      kind = "concept",
      title = "Observation",
      definition = m%"
        An observation records what a source showed.
        An interpretation explains what you think it means.
        “Request r8 returned an empty list” is an observation.
        “The database lost the records” is an interpretation that still needs a storage check.
      "%,
    },
    run_record = {
      id = "CONCEPT@TOPIC:evidence//run_record",
      key = "run_record",
      kind = "concept",
      title = "Investigation record",
      definition = m%"
        Keep one entry per attempt.
        Save the raw evidence before resetting the fixture.
        Remove credentials and personal data from shared extracts.

        | Field            | What to record                                                               |
        | ---------------- | ---------------------------------------------------------------------------- |
        | Identity         | Source commit, applied patch, running build, environment and time window     |
        | Setup            | Seed, reset check, account role and initial state                            |
        | Case             | Ordered actions, exact inputs and requirement                                |
        | Before execution | Expected result and prediction for each hypothesis                           |
        | After execution  | Actual values, request ID, response, matching event and any independent read |
        | Decision         | Which prediction failed, which explanations remain and the next check        |

        Link repeated attempts by case name.
        Keep their [request IDs](observability.md) distinct.
        Label any later database read with its own time and note intervening writes.
      "%,
    },
  },
  principles = {
    scope_of_evidence = {
      id = "PRIN@TOPIC:evidence//scope_of_evidence",
      key = "scope_of_evidence",
      kind = "principle",
      title = "Evidence supports a claim only under the observed conditions",
      definition = m%"
        State the claim, cite the observations and explain why they favor it over an alternative.
        Two changes occurring together establish a correlation.
        Use a [controlled comparison](experiments.md) to test whether one caused the other.

        For example, a fresh read finds the missing records under the expected account.
        That weighs against deletion at read time.
        A filter or a later restoration could also explain the observations.
        Check the query and intervening writes before claiming a cause.
      "%,
    },
  },
  article = {
    title = "Recording and justifying conclusions",
    sections = [
      concepts.prediction,
      concepts.observation,
      concepts.run_record,
      principles.scope_of_evidence,
    ],
  },
}
