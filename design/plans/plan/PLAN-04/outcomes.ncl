let r = import "../../../registry.ncl" in
{
  verify-build = {
    items = [r.competencies.verify-deployment.id],
    targets = [
      r.competencies.verify-deployment.indicators.match-build.levels.basic,
    ],
    rationale = "Students compare the supplied revision with checkout and running identifiers using a prepared lookup. Selecting a CI artifact remains untested.",
    level = "Apply",
    requires = [],
    action = "Deploy the requested revision over SSH and identify the running build.",
    criterion = "Match the requested revision to the checkout and running build, reporting each identifier separately.",
    limit = "Use the supplied build and identity checks.",
  },
  locate-failed-hop = {
    targets = [
      r.competencies.localize-reachability-failure.indicators.compare-probes.levels.basic,
      r.competencies.localize-reachability-failure.indicators.bound-failure.levels.basic,
      r.competencies.trace-behavior.indicators.compare-trace.levels.basic,
    ],
    rationale = "The supplied probes let students compare expected and observed responses. Changing only the destination on the VM narrows the failure without requiring probe selection.",
    level = "Analyze",
    requires = [],
    items = [r.concepts.loopback-address.id, r.concepts.published-port.id, r.principles.loopback-only-publication.id],
    action = "Locate the failed hop using three direct requests.",
    criterion = "Explain the three initial results using the running binding.",
    limit = "Use the supplied route and probes. A missing event alone cannot locate the failure.",
  },
  verify-publication = {
    targets = [
      r.competencies.localize-reachability-failure.indicators.compare-probes.levels.basic,
      r.competencies.trace-behavior.indicators.match-events.levels.basic,
    ],
    rationale = "Students repeat the prepared probes after the supplied patch and match each response to its event. They do not design a new route.",
    level = "Analyze",
    requires = [],
    items = [r.concepts.loopback-address.id, r.concepts.published-port.id, r.principles.loopback-only-publication.id],
    action = "Verify the corrected publication and viewer isolation.",
    criterion = "Match all three responses to events and verify the private viewer.",
    limit = "Use the supplied route and patch. A missing event alone cannot locate the failure.",
  },
} | (import "../../../contracts.ncl").outcome-definitions
