let contracts = import "../../design/contracts.ncl" in
let r = import "../../design/registry.ncl" in
{
  minutes = 90,
  problem | contracts.problem = {
    context = "Poll 17 is open and the switch of Ana from A to B is a valid vote change.",
    observed = "The API returns the wrong HTTP status for the valid switch, although the stored choice changes.",
    expected = "A valid switch returns success, and a switch after closure is rejected, with the branch value visible at the decision point.",
    stakes = "A wrong status makes clients and logs disagree about an accepted vote, which later investigations must disentangle.",
  },
  focus = "Pause a second request for the switch of Ana in poll 17 and show its input and caller, keeping the unchanged vote of Ben as the control. Separating the FastAPI handler and service makes a rule easier to test in isolation but adds a call to trace. Compare an inline rule. Finish by naming the value that selected the branch and predicting the status for a switch after Mira closes the poll.",
  introduce = [r.competencies.locate_code, r.competencies.explain_transformation, r.competencies.trace_behavior],
  slides | Array contracts.slide = [
    { id = "paused-request", teaching = { "%{r.competencies.trace_behavior}" = "introduce" } },
    { id = "handler-versus-service", teaching = { "%{r.competencies.locate_code}" = "introduce" } },
    { id = "branch-value", teaching = { "%{r.competencies.explain_transformation}" = "introduce" } },
  ],
  mentioned_tools = [r.tools.fastapi.id],
  demonstrated_tools = [r.tools.python_debugger.id],
}
