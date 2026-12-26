let r = import "../../../registry.ncl" in
{
  verify-build = {
    items = [r.competencies.verify-deployment.id],
    targets = [r.competencies.verify-deployment.id],
    rationale = "Comparing checkout and running build detects a stale deployment. The revision is supplied.",
    level = "Apply",
    requires = [],
    action = "Deploy the requested revision over SSH and identify the running build.",
    criterion = "Match the requested revision to the checkout and running build, reporting each identifier separately.",
    limit = "Use the supplied build and identity checks.",
  },
  locate-failed-hop = {
    targets = [r.competencies.localize-reachability-failure.id, r.competencies.trace-behavior.id],
    rationale = "The VM request to its own assigned IP isolates the destination change. The prepared probes leave independent probe selection untested.",
    level = "Analyze",
    requires = [],
    items = [r.concepts.loopback-address.id, r.concepts.published-port.id, r.principles.loopback-only-publication.id],
    action = "Locate the failed hop using three direct requests.",
    criterion = "Explain the three initial results using the running binding.",
    limit = "Use the supplied route and probes. A missing event alone cannot locate the failure.",
  },
  verify-publication = {
    targets = [r.competencies.localize-reachability-failure.id, r.competencies.trace-behavior.id],
    rationale = "The VM request to its own assigned IP isolates the destination change. The prepared probes leave independent probe selection untested.",
    level = "Analyze",
    requires = [],
    items = [r.concepts.loopback-address.id, r.concepts.published-port.id, r.principles.loopback-only-publication.id],
    action = "Verify the corrected publication and viewer isolation.",
    criterion = "Match all three responses to events and verify the private viewer.",
    limit = "Use the supplied route and patch. A missing event alone cannot locate the failure.",
  },
} | (import "../../../contracts.ncl").outcome-definitions
