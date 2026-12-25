let contracts = import "../../design/contracts.ncl" in
let r = import "../../design/registry.ncl" in
{
  minutes = 90,
  problem | contracts.problem = {
    context = "On staging, requesting the closed poll 17 result succeeds once and times out on a later attempt.",
    observed = "The dashboard counts failures, but repeated events for one timed-out request make the count hard to read.",
    expected = "Each attempt is matched by request ID to its events, and failed requests are counted distinctly from log events.",
    stakes = "A verdict about the poll 17 result needs every attempt, including failures, inside a stated timing boundary.",
  },
  focus = "Trace two requests for the same closed poll 17 result, one successful and one timed out, recording the ID the client saw before dispatch. A dashboard summarizes frequency but can obscure repeated events for one request. Compare the underlying logs and a trace of one attempt. Reconcile the dashboard count with distinct failed requests grouped by ID, and state what a missing event can and cannot prove.",
  introduce = [r.concepts.measurement_boundary.id, r.competencies.reconcile_metric, r.competencies.trace_behavior],
  slides | Array contracts.slide = [
    { id = "two-requests", teaching = { "%{r.competencies.trace_behavior}" = "introduce" } },
    { id = "dashboard-versus-logs", teaching = { "%{r.concepts.measurement_boundary.id}" = "introduce" } },
    { id = "reconcile-count", teaching = { "%{r.competencies.reconcile_metric}" = "introduce" } },
  ],
  mentioned_tools = [r.tools.browser.id],
  demonstrated_tools = [r.tools.openobserve.id],
}
