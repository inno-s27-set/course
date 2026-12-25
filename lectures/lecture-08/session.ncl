let contracts = import "../../design/contracts.ncl" in
let r = import "../../design/registry.ncl" in
{
  minutes = 90,
  problem | contracts.problem = {
    context = "Poll 17 ends with Ana switched from A to B and Ben on A, so the expected result is one vote each.",
    observed = "CI is green while a changed vote counts for the wrong choice, because the check compares only the total.",
    expected = "A check that separates A and B fails on the faulty tally and passes on a correct one, including a zero count.",
    stakes = "A passing pipeline is evidence only for the journeys it ran. The class result needs a check that can see a wrong split.",
  },
  focus = "Replay the poll-17 switch in both directions, Ana A to B and back, with the total fixed at two. A unit check gives quick feedback on the rule. A slower browser check also exercises integration and rendering. Compare which failures each could reveal. Use CI to name the strongest claim a green run supports and one concrete case it leaves untested, such as a single A vote counted as 1/1.",
  introduce = [r.concepts.test_oracle.id, r.concepts.measurement_boundary.id, r.competencies.evaluate_check, r.competencies.interpret_ci_run],
  slides | Array contracts.slide = [
    { id = "wrong-split", teaching = { "%{r.concepts.test_oracle.id}" = "introduce" } },
    { id = "choose-a-check", teaching = { "%{r.competencies.evaluate_check}" = "introduce" } },
    {
      id = "ci-claim",
      teaching = {
        "%{r.concepts.measurement_boundary.id}" = "introduce",
        "%{r.competencies.interpret_ci_run}" = "introduce",
      },
    },
  ],
  mentioned_tools = [r.tools.github_actions.id],
  demonstrated_tools = [r.tools.pytest.id],
}
