let { resources, .. } = import "../../plans/teaching.ncl" in
fun session lab =>
  let { EX-01, EX-02, EX-03, EX-04, .. } = lab.exercises in
  let inspect = EX-02.activities.inspect in
  let lookup = session.activities.lookup in
  {
    materials = m%"
    %{lab.environment}.
    %{resources EX-01.activities.start}.
    %{resources lookup}.
    %{resources EX-03.activities.compare}.
    %{resources EX-04.activities.choose}.
  "%,
    help = "%{lookup.support} After the first attempt, offer lab hints, a partner or TA help.",
    instructions = m%"
    [Finding the vote handler](../../../curriculum/week-7.md#finding-the-vote-handler) is required on the first attempt.
    Earlier practice remains unverified.
    %{EX-01.activities.start.task} %{inspect.support} Stop if the working comparison fails.
    Separate observations from predictions and supplied decisions.
  "%,
    delivery = (import "../../delivery/lab-guidance.ncl").lab-07,
    assessment = (import "../../assessment/lab-guidance.ncl").lab-07,
  }
