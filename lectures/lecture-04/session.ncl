let r = import "../../design/registry.ncl" in
{
  introduce = [r.concepts.loopback_address, r.concepts.published_port, r.principles.loopback_only_publication],
  minutes = 90,
  focus = "Building from source makes the checkout visible but takes time and can diverge from CI. Compare pulling a pinned image. Trace a laptop request through a published VM port to Caddy and the application. Predict which destinations a loopback-only mapping accepts. Introduce the exam format.",
}
