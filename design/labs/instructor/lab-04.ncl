let { resources, .. } = import "../../plans/teaching.ncl" in
fun session lab =>
  let { EX-01, EX-02, EX-03, .. } = lab.exercises in
  let verify = EX-01.activities."verify-build" in
  let probe = EX-02.activities.probe in
  {
    materials = m%"
    %{lab.environment}.
    %{resources verify}.
    %{resources probe}.
    %{resources EX-03.activities.retest}.
  "%,
    help = "%{verify.support} %{EX-02.capabilities.response}",
    instructions = "%{session.problem.expected} %{EX-02.capabilities.binding} Keep the [viewer tunnel](../../../delivery/verify-release.md#staging-access-paths) separate from direct application requests.",
    delivery = (import "../../delivery/lab-guidance.ncl").lab-04 EX-02,
    assessment = (import "../../assessment/lab-guidance.ncl").lab-04,
  }
