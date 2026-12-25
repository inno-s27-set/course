let contracts = import "../../design/contracts.ncl" in
let r = import "../../design/registry.ncl" in
{
  minutes = 90,
  problem | contracts.problem = {
    context = "The familiar poll 17 case returns: Ana votes A, Ben votes A, Ana changes to B, Mira closes the poll, and poll 18 stays untouched.",
    observed = "The result reports two A and zero B instead of one each, although the stored choices show the latest choice of Ana as B.",
    expected = "Only the latest accepted choice per voter in poll 17 counts, so the result is one A and one B, zeros included.",
    stakes = "This is the Lab 10 investigation: separate a faulty tally from a lost switch, test both candidate repairs, and justify the choice.",
  },
  focus = "Revisit one incident and compare two earlier choices under changed constraints. Explain which benefit is lost and which cost remains. Reproduce the failure and the single-A comparison case from the same faulty revision and seed, match the response to its log event by request ID, and predict what each candidate repair returns before running it. Choose an input that distinguishes the candidates -- a lone A vote separates the correct tally from a repair that special-cases two votes -- then verify the chosen repair against FR-005 on both original cases and report predictions, observations and limits.",
  introduce = [r.competencies.reproduce_discrepancy, r.competencies.diagnose_discrepancy, r.competencies.evaluate_repairs, r.competencies.judge_compliance, r.competencies.evaluate_check, r.competencies.communicate_evidence, r.principles.latest_accepted_update.id],
  slides | Array contracts.slide = [
    { id = "incident-review" },
    {
      id = "reproduce",
      teaching = {
        "%{r.competencies.reproduce_discrepancy}" = "introduce",
        "%{r.principles.latest_accepted_update.id}" = "introduce",
      },
    },
    { id = "diagnose", teaching = { "%{r.competencies.diagnose_discrepancy}" = "introduce" } },
    { id = "distinguish-repairs", teaching = { "%{r.competencies.evaluate_repairs}" = "introduce" } },
    {
      id = "verify-and-report",
      teaching = {
        "%{r.competencies.communicate_evidence}" = "introduce",
        "%{r.competencies.evaluate_check}" = "introduce",
        "%{r.competencies.judge_compliance}" = "introduce",
      },
    },
  ],
  mentioned_tools = [r.tools.git.id, r.tools.docker_compose.id, r.tools.psql.id, r.tools.openobserve.id],
  demonstrated_tools = [],
}
