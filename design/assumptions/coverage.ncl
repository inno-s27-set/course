let r = import "../registry.ncl" in
{
  prior-programming = {
    item = { unresolved = "Prior C and Java programming experience" },
    scope = "Running Java programs is expected background. No Python fluency or measured setup proficiency follows.",
    source = "design/curriculum/overview.md#L179-L185",
  },
  local-startup = {
    item = r.competencies.run-known-revision,
    scope = "Week 1 setup precedes local startup. Partner-assisted success does not verify individual readiness or revision selection.",
    source = "design/plans/plan/PLAN-02/plan.ncl · requires (setup), lab",
  },
  patch-application = {
    item = r.competencies.prepare-change,
    scope = "Prior patch application, without evidence of independent patch design.",
    source = "design/plans/plan/PLAN-03/plan.ncl · inputs.assumed.background",
  },
  staging-deployment = {
    item = r.competencies.verify-deployment,
    scope = "Previous staging deployment expected. No individual diagnostic supplied.",
    source = "design/plans/plan/PLAN-03/plan.ncl · inputs.assumed.background, requires",
  },
  staging-patch = {
    item = r.competencies.verify-deployment,
    scope = "Prior staging use and patch application expected. No individual verification supplied.",
    source = "design/plans/plan/PLAN-04/plan.ncl · inputs.assumed.background",
  },
  inspect-container = {
    item = r.tools.docker-compose,
    scope = "Inspect a running container before interpreting its publication.",
    source = "labs/lab-04/lab/exercises/exercise-02/exercise.ncl · Assume",
  },
  trace-access = {
    item = r.competencies.trace-behavior,
    scope = "Staging precedes this investigation. Prior request tracing does not establish session or ownership knowledge.",
    source = "design/plans/plan/PLAN-05/plan.ncl · requires, outcomes.expected.scope",
  },
  inspect-caller = {
    item = r.tools.python-debugger,
    scope = "Earlier caller inspection is requested. No diagnostic establishes unaided debugger setup or breakpoint choice.",
    source = "labs/lab-05/lab/exercises/exercise-04/exercise.ncl · Draft exercise",
  },
  correlate-request = {
    item = r.competencies.trace-behavior,
    scope = "Prior request correlation and persistence practice expected.",
    source = "design/plans/plan/PLAN-07/plan.ncl · inputs.assumed.background",
  },
  locate-handler = {
    item = r.competencies.locate-code,
    scope = "First attempt before hints. Week 6 asks for handler location without verifying unaided route matching.",
    source = "design/curriculum/week-7.md#L18-L36",
  },
  inspect-workflow = {
    item = r.competencies.interpret-ci-run,
    scope = "Earlier workflow inspection expected. Independent interpretation of a job report remains unverified.",
    source = "design/plans/plan/PLAN-08/plan.ncl · requires (revision)",
  },
  distinguish-tallies = {
    item = r.competencies.evaluate-check,
    scope = "Prior tally comparison includes a distinguishing example. It cannot establish unaided case selection.",
    source = "labs/lab-07/lab/exercises/exercise-04/README.md#design-a-check",
  },
  trace-timeout = {
    item = r.competencies.trace-behavior,
    scope = "Prior staging and handler work expected. Timeout correlation without a response remains unverified.",
    source = "design/plans/plan/PLAN-09/plan.ncl · requires",
  },
  stale-revision = {
    item = r.tools.git,
    scope = "Select a revision check only if evidence suggests stale deployment.",
    source = "design/delivery/evaluate-evidence.md#L202-L206",
  },
  stopped-service = {
    item = r.tools.docker,
    scope = "Select a service check if evidence suggests a stopped service. No universal Docker requirement.",
    source = "design/delivery/evaluate-evidence.md#L202-L206",
  },
  trace-handler = {
    item = r.competencies.trace-behavior,
    scope = "Prior handler investigation expected. No diagnostic of independent boundary selection.",
    source = "design/plans/plan/PLAN-10/plan.ncl · requires, check",
  },
  compare-repairs = {
    item = r.competencies.evaluate-repairs,
    scope = "Earlier counting and quality practice precede the workshop. Supplied examples do not establish independent case design.",
    source = "design/plans/plan/PLAN-10/plan.ncl · requires, outcomes.expected.scope",
  },
  frozen-revision = {
    item = r.competencies.run-known-revision,
    scope = "Have the frozen Week 10 revision and fixture ready before the individual slot. No incoming diagnostic.",
    source = "design/assessment/exam.md#lab-11-timing-sheet",
  },
  separate-replay = {
    item = { unresolved = "Keep replay edits separate from the frozen submission" },
    scope = "Use original inputs and both repairs while preserving submitted work.",
    source = "design/plans/plan/PLAN-11/plan.ncl · software-requirements",
  },
} | { _ | (import "../curriculum/coverage-types.ncl").Assumption }
