let external = import "../external.ncl" in
let contracts = import "../contracts.ncl" in
let r = import "../registry.ncl" in
{
  defense = [
    {
      item = r.competencies.communicate-evidence.id,
      role = "practise",
      evidence = "planned",
      performance = "explain",
      guidance = "unknown",
      anchor = "2026 customer handover",
      timing = "unknown",
      source = external.customer-handover,
      scope = "Communicate troubleshooting guidance and known limitations",
      support = m%"
        Historical customer-facing documentation requirement.
        Oral reasoning samples only part of this work.
      "%,
    },
  ],
  workshop = [
    {
      item = r.competencies.communicate-evidence.id,
      role = "practise",
      evidence = "planned",
      performance = "apply",
      guidance = "unknown",
      anchor = "2026 bug report",
      timing = "unknown",
      source = external.bug-reports,
      scope = "Document reproducible steps, environment, expected and actual behavior and fix criteria",
      support = m%"
        Template requirement.
        No prior proficiency inferred.
      "%,
    },
  ],
  telemetry = [
    {
      item = r.competencies.communicate-evidence.id,
      role = "practise",
      evidence = "planned",
      performance = "apply",
      guidance = "unknown",
      anchor = "Customer trial",
      timing = "unknown",
      source = external.customer-trial,
      scope = "Record customer use and turn reported problems into traceable actions",
      support = m%"
        Historical trial expectation.
        Telemetry can support follow-up without establishing the customer's experience.
      "%,
    },
  ],
  quality = [
    {
      item = r.competencies.interpret-ci-run.id,
      role = "practise",
      evidence = "planned",
      performance = "apply",
      guidance = "unknown",
      anchor = "2026 release acceptance",
      timing = "unknown",
      source = external.continuous-integration,
      scope = "Verify protected-branch CI evidence",
      support = "Run links, reports and documented exceptions required.",
    },
    {
      item = r.competencies.judge-compliance.id,
      role = "practise",
      evidence = "planned",
      performance = "apply",
      guidance = "unknown",
      anchor = "2026 release acceptance",
      timing = "unknown",
      source = external.acceptance-testing,
      scope = "Document customer acceptance runs",
      support = m%"
        Three active scenarios.
        One browser replay samples only a single journey.
      "%,
    },
  ],
  count = [
    {
      item = r.competencies.judge-compliance.id,
      role = "practise",
      evidence = "planned",
      performance = "apply",
      guidance = "unknown",
      anchor = "2026 verification",
      timing = "unknown",
      source = external.merge-checks,
      scope = "Verify acceptance criteria before merge",
      support = m%"
        Maintain affected tests.
        The local exercise compares functions only.
      "%,
    },
  ],
  handler = [
    {
      item = r.competencies.trace-behavior.id,
      role = "practise",
      evidence = "planned",
      performance = "explain",
      guidance = "unknown",
      anchor = "2026 assignments",
      timing = "unknown",
      source = external.sequence-diagrams,
      scope = "Explain a multi-component request and its boundaries",
      support = m%"
        SWP requires a sequence diagram.
        Week 6 traces supplied code only.
      "%,
    },
    {
      item = r.competencies.judge-compliance.id,
      role = "practise",
      evidence = "planned",
      performance = "apply",
      guidance = "unknown",
      anchor = "2026 assignments",
      timing = "unknown",
      source = external.maintenance,
      scope = "Verify maintenance acceptance criteria before merge",
      support = m%"
        Keep affected tests current.
        Running supplied checks samples only part of this work.
      "%,
    },
  ],
  access = [
    {
      item = r.competencies.verify-deployment.id,
      role = "practise",
      evidence = "planned",
      performance = "apply",
      guidance = "unknown",
      anchor = "2026 customer access",
      timing = "unknown",
      source = external.customer-access,
      scope = "Provide customer and TA access to the increment",
      support = "No owner-only poll rule specified.",
    },
    {
      item = r.competencies.prevent-credential-disclosure.id,
      role = "assume",
      evidence = "planned",
      performance = "apply",
      guidance = "unknown",
      anchor = "2026 customer access",
      timing = "unknown",
      source = external.private-evidence,
      scope = "Separate private access details from public evidence",
      support = "Private submission channel specified.",
    },
  ],
  staging = [
    {
      item = r.competencies.verify-deployment.id,
      role = "practise",
      evidence = "planned",
      performance = "apply",
      guidance = "unknown",
      anchor = "Sprint release",
      timing = "unknown",
      source = external.sprint-release,
      scope = "Make the released increment accessible to the customer and TA",
      support = m%"
        Agreed access method allowed.
        One laptop check cannot establish continued availability.
      "%,
    },
  ],
  persistence = [
    {
      item = r.competencies.communicate-evidence.id,
      role = "practise",
      evidence = "planned",
      performance = "explain",
      guidance = "unknown",
      anchor = "Development process",
      timing = "unknown",
      source = external.development-setup,
      scope = "Document reproducible development setup",
      support = m%"
        Containers are one option.
        The lab can supply evidence about required mounts.
      "%,
    },
  ],
  revision = [
    {
      item = r.tools.git.id,
      role = "practise",
      evidence = "planned",
      performance = "apply",
      guidance = "unknown",
      anchor = "2026 individual contributions",
      timing = "unknown",
      source = external.individual-contributions,
      scope = "Push an individual commit",
      support = "Historical individual requirement.",
    },
    {
      item = r.tools.github.id,
      role = "practise",
      evidence = "planned",
      performance = "apply",
      guidance = "unknown",
      anchor = "2026 individual contributions",
      timing = "unknown",
      source = external.individual-contributions,
      scope = "Open an issue-linked PR and approve a peer change",
      support = m%"
        SWP also requires a meaningful comment.
        SET approval metadata cannot establish its quality.
      "%,
    },
  ],
  setup = [
    {
      item = r.competencies.run-known-revision.id,
      role = "practise",
      evidence = "planned",
      performance = "apply",
      guidance = "unknown",
      anchor = "2026 expectations",
      timing = "unknown",
      source = external.runnable-foundation,
      scope = "Verify a runnable foundation",
      support = m%"
        Mocks allowed.
        Local smoke testing covers only the tested environment.
      "%,
    },
    {
      item = r.tools.github.id,
      role = "practise",
      evidence = "planned",
      performance = "apply",
      guidance = "unknown",
      anchor = "2026 expectations",
      timing = "unknown",
      source = external.individual-contributions,
      scope = "Review a pull request",
      support = m%"
        Each member must approve and comment.
        Guided patch review alone cannot establish comment quality.
      "%,
    },
  ],
} | { _ | contracts.evidence }
