let contracts = import "../../design/contracts.ncl" in
let r = import "../../design/registry.ncl" in
{
  minutes = 90,
  problem | contracts.problem = {
    context = "Mira owns poll 17. Ana and Ben vote A, Ana switches to B, and Mira tries to close the poll so the class can see the result.",
    observed = "Mira is refused when closing her own poll, although she signed in as a teacher.",
    expected = "The owner can close poll 17, another teacher cannot, and a signed-out request is refused for a different reason.",
    stakes = "If authentication and ownership are conflated, the result in poll 17 is never revealed and every count is disputed.",
  },
  focus = "Follow the Mira teacher session through one closing request for poll 17, with poll 18 owned by someone else as the control. Demonstrate a breakpoint, caller inspection and resume in the session lookup. Server sessions allow central revocation but require a lookup. Compare a self-contained signed token before expiry. Finish by changing one thing at a time -- no session, wrong teacher, right owner -- and predicting where the request stops.",
  introduce = [r.concepts.authorization.id, r.competencies.verify_access_rule, r.competencies.trace_behavior, r.competencies.locate_code],
  slides | Array contracts.slide = [
    { id = "owner-refused", teaching = { "%{r.concepts.authorization.id}" = "introduce" } },
    {
      id = "session-lookup",
      teaching = {
        "%{r.competencies.locate_code}" = "introduce",
        "%{r.competencies.trace_behavior}" = "introduce",
      },
    },
    { id = "revocation-comparison", teaching = { "%{r.concepts.authorization.id}" = "guided" } },
    { id = "vary-one-thing", teaching = { "%{r.competencies.verify_access_rule}" = "introduce" } },
  ],
  mentioned_tools = [r.tools.browser_devtools.id, r.tools.openobserve.id, r.tools.browser.id],
  demonstrated_tools = [r.tools.python_debugger.id],
}
