let contracts = import "../../design/contracts.ncl" in
let r = import "../../design/registry.ncl" in
{
  introduce = [r.concepts.loopback_address.id, r.concepts.published_port.id, r.principles.loopback_only_publication.id],
  slides | Array contracts.slide = [
    { id = "source-versus-image" },
    { id = "laptop-path", teaching = { "%{r.concepts.published_port.id}" = "introduce" } },
    {
      id = "predict-destinations",
      teaching = {
        "%{r.concepts.loopback_address.id}" = "introduce",
        "%{r.principles.loopback_only_publication.id}" = "introduce",
      },
    },
    { id = "exam-format" },
  ],
  minutes = 90,
  problem | contracts.problem = {
    context = "A developer tests the staging API on the VM. A teammate tries it from a laptop on the lab network.",
    observed = "The API answers on VM loopback. The laptop cannot connect at the assigned VM address and port.",
    expected = "Both hosts should reach the API while the administrative viewer stays private.",
    stakes = "The team needs to let a customer try the release without exposing administrative data.",
  },
  focus = "Building from source makes the checkout visible but takes time and can diverge from CI. Compare pulling a pinned image. Trace a laptop request through a published VM port to Caddy and the application. Predict which destinations a loopback-only mapping accepts. Introduce the exam format.",
}
