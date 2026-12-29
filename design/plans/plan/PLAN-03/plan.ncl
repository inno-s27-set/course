let claims = import "../../../assumptions/coverage.ncl" in
let r = import "../../../registry.ncl" in
let session = import "../../../../lectures/lecture-03/session.ncl" in
let LAB = import "../../../../labs/lab-03/lab/lab.ncl" in
{
  inputs.assumed = {
    background = [claims.patch-application, claims.staging-deployment],
    tools = [r.tools.terminal-and-shell],
    scope = "Prior staging experience extends only to running a supplied command. Manual deployment remains unverified.",
  },
  outcomes.expected = {
    knowledge = [
      { item = r.principles.replacement-reuses-mounted-data, actions = ["apply"] },
    ],
    tools = [r.tools.docker-compose],
    scope = m%"
      Predict and verify which votes persist under a changed mount configuration.
      Relate the image, service logs, container IDs and mount paths to a keyed vote before and after replacement.
      Distinguish a failed read from an empty result and explain the scope of reset.
      Defer full manual teardown, orchestration and backup administration.
    "%,
  },
  quiz = "QUIZ-03",
  key = "persistence",
  status = "draft",
  requires = ["setup", "revision"],
  context = "Follow the [teaching links](#teaching-links) to see which parts of the [worked example](../../../delivery/verify-release.md#check-what-survives-container-replacement) students use.",
  lecture = session,
  lab = LAB,
}
