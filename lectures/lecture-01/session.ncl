let contracts = import "../../design/contracts.ncl" in
let r = import "../../design/registry.ncl" in
{
  minutes = 90,
  problem | contracts.problem = {
    context = "A teammate clones Lecture Polls and tries to run the vote counter for one voter who switches from A to B.",
    observed = "The counter is not available in a new terminal, or a host Python with different packages runs instead.",
    expected = "The same pinned tools run the counter and predict that only the latest choice counts.",
    stakes = "Every later week builds on this checkout. An unreproducible start makes later faults impossible to compare.",
  },
  focus = "Start the running poll-17 example in its smallest form: Ana votes A, then switches to B, and a Python dictionary keyed by voter predicts her latest choice. Predict the latest choice for each voter in a Python dictionary. A Nix shell pins project tools but requires activation in each new terminal. Compare what a host installation makes available. Finish by running a known revision from a fresh checkout and recording any step done only on a partner machine.",
  introduce = [r.competencies.run_known_revision, r.competencies.explain_transformation],
  slides | Array contracts.slide = [
    { id = "predict-latest-choice", teaching = { "%{r.competencies.explain_transformation}" = "introduce" } },
    { id = "dict-prediction", teaching = { "%{r.competencies.explain_transformation}" = "guided" } },
    { id = "shell-versus-host" },
    { id = "fresh-checkout", teaching = { "%{r.competencies.run_known_revision}" = "introduce" } },
  ],
  mentioned_tools = [r.tools.terminal_and_shell.id, r.tools.direnv.id],
  demonstrated_tools = [r.tools.nix.id, r.tools.python_interpreter.id],
}
