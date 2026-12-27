let r = import "../../../registry.ncl" in
let contracts = import "../../../contracts.ncl" in
let { resources, .. } = import "../../teaching.ncl" in
let session = import "../../../../lectures/lecture-07/session.ncl" in
let LAB = import "../../../../labs/lab-07/lab/lab.ncl" in
let { EX-01, EX-02, EX-03, EX-04, .. } = LAB.exercises in
let inspect = EX-02.activity.inspect in
let lookup = session.activity.lookup in
{
  coverage = import "./coverage.ncl",
  swp-evidence = (import "../../../curriculum/swp-evidence.ncl").count,
  quiz = "QUIZ-07",
  key = "count",
  status = "draft",
  title = "Why does Ana’s vote still count for A after the total is fixed?",
  notes = "../plans/database",
  swp = "Changed acceptance criteria",
  requires = ["handler", "persistence"],
  level = "Analyze",
  check = "Trace the switch by ID. Explain 3/0, 2/0 and 1/1 from the replay. Choose an input that separates the tally candidates and defend both verdicts.",
  limit = "Adapt supplied filters and interpret a supplied join. Keep the replay local. No patch deployment, debugger inspection or schema design is scheduled.",
  question = "Can the total be right when the choices are wrong?",
  help = "%{lookup.support} After the first attempt, offer lab hints, a partner or TA help.",
  materials = "%{lab.environment}. %{resources EX-01.activity.start}. %{resources lookup}. %{resources EX-03.activity.compare}. %{resources EX-04.activity.choose}.",
  context = "Exercises 1 and 2 verify the app and trace a vote. Exercise 3 models two faults without changing it. Exercise 4 compares functions on independent inputs. See the [pilot decisions and gaps](../../../curriculum/week-7.md).",
  background = "Assume prior practice with persistence and request correlation. [Finding the vote handler](../../../curriculum/week-7.md#finding-the-vote-handler) is required on the first attempt. Earlier practice remains unverified.",
  instructions = "%{EX-01.activity.start.task} %{inspect.support} Stop if the working comparison fails. Separate observations from predictions and supplied decisions.",
  support-notes = "Exercise budgets are estimates. TASK-116 must time setup, resets, waiting and help. Serve due and overdue checks before early requests.",
  assessment-notes = "Sample the working trace and the candidate verdicts. The [grading cases](../../../assessment/assessment.md#week-7-counting-checks) require a separate submitted build and checker. No points follow from a replay alone.",
  lecture = session,
  checks = contracts.ordered check-order check-by-id,
  check-order | not_exported = ["quiz"],
  check-by-id | not_exported | contracts.check-definitions = {
    quiz = {
      teaching-evidence = [
        {
          item = r.competencies.evaluate-check.id,
          role = "check",
          evidence = "planned",
          performance = "changed-case",
          guidance = "independent",
          location = "quiz",
          anchor = "Proposed paper claim",
          timing = "unknown",
          locator = "checks.quiz",
          scope = "Judge a different claim",
          support = m%"
            Paper inputs supplied.
            Separate from QUIZ-07.
          "%,
        },
      ],
      no-software = "Use supplied test inputs on paper.",
      tested-tools = [],
      kind = "Proposed quiz",
      evidence = "Ask students to judge a different claim using supplied test inputs.",
      limit = "This probes individual reasoning but cannot demonstrate that the student ran the tests.",
    },
  },
  lab = LAB,
}
