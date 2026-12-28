let r = import "../../registry.ncl" in
let { resources, .. } = import "../../plans/teaching.ncl" in
fun session lab =>
  let { EX-01, EX-02, EX-04, .. } = lab.exercises in
  let baseline = EX-01.activities.baseline in
  let isolate = session.activities.isolate in
  {
    materials = m%"
    %{lab.environment}.
    %{resources EX-02.activities.recover}.
    %{resources EX-04.activities.repair}.
  "%,
    help = "%{baseline.support} Each student operates their own instance with wiki syntax and TA help available.",
    instructions = "Lecture — %{isolate.support} Lab — %{baseline.task} Record PostgreSQL uptime before intervention.",
    delivery = (import "../../delivery/lab-guidance.ncl").lab-03,
    assessment = (import "../../assessment/lab-guidance.ncl").lab-03,
    staff-tools = {
      "ACT@LAB-03//EX-01//baseline" = [r.tools.curl.id, r.tools.docker-compose.id],
      "ACT@LAB-03//EX-02//recover" = [r.tools.curl.id, r.tools.docker-compose.id],
      "ACT@LAB-03//EX-03//compare" = [r.tools.curl.id, r.tools.docker-compose.id],
      "ACT@LAB-03//EX-04//repair" = [r.tools.curl.id, r.tools.docker-compose.id, r.tools.lab-script.id],
    },
  }
