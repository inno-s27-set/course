let contracts = import "../../design/contracts.ncl" in
let r = import "../../design/registry.ncl" in
{
  minutes = 90,
  problem | contracts.problem = {
    context = "In poll 17 Ana switches from A to B. A partner merges a results-link correction and the class still sees the wrong poll results.",
    observed = "The merged change is on the branch, but the deployed page still does not show the corrected destination.",
    expected = "Both poll links work on staging for the merged revision, and the change that broke them is identifiable.",
    stakes = "A correct change that never reaches deployment looks like a counting fault. Revision identity separates the two.",
  },
  focus = "Return to poll 17 with Ana switched from A to B and poll 18 as the untouched control. Trace the wrong results link to the change that altered its destination, then verify the merged revision on staging. Protected branches make review visible but add a dependency on a partner. Compare a direct push using the same change. Close by naming the running revision separately from the checkout that produced it.",
  introduce = [r.competencies.prepare_change, r.competencies.verify_deployment, r.competencies.trace_behavior],
  slides | Array contracts.slide = [
    { id = "opening-incident" },
    { id = "trace-link", teaching = { "%{r.competencies.trace_behavior}" = "introduce" } },
    { id = "prepare-change", teaching = { "%{r.competencies.prepare_change}" = "introduce" } },
    { id = "verify-deployment", teaching = { "%{r.competencies.verify_deployment}" = "introduce" } },
    { id = "compare-direct-push", teaching = { "%{r.competencies.prepare_change}" = "guided" } },
  ],
  mentioned_tools = [r.tools.browser.id],
  demonstrated_tools = [r.tools.git.id, r.tools.github.id],
}
