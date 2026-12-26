{
  id = "CMP:determine_requirement",
  key = "determine_requirement",
  title = "Determine which requirement applies",
  status = "proposed",
  expected_performance = "Given versioned rules and a concrete case, the student can identify the applicable expectation or explain why the rules cannot yield a unique answer.",
  observable_evidence = [
    "Match the release, actor and starting state to the scope of each rule.",
    "Derive the expected result under each applicable clause.",
    m%"
      Distinguish a superseded rule from a live conflict.
      Give a case that exposes the conflict and state what needs clarification.
    "%,
  ],
  lab_practice = m%"
    Compare a release that counts every vote cast with one that counts only the latest vote per voter.
    Predict the vote counts for a switch under each rule.
  "%,
  exam = {
    coverage = "Not required",
    summary = "Resolving the rule for a given case",
    individual_evidence = m%"
      For a changed release, compare “only the owner may close” with “any teacher may close”.
      Use a second teacher to show the conflict if both rules remain active and give the verdict if the first was retired.
    "%,
    minimum = m%"
      None proposed for this target.
      The exam supplies the mandatory criteria for the incident.
    "%,
  },
  dependencies = m%"
    None within SET.
    An applicable rule provides the expectation for [judging compliance](judge_compliance.md).
  "%,
  permitted_support = m%"
    The [shared conditions for independent work](../README.md#conditions-for-independent-work) apply.
    Staff supply a release label, dated rules, their status and an example action.
  "%,
  rationale = m%"
    A reviewer can run a precise test against an obsolete rule or approve a change by silently choosing between incompatible requirements.
    See the [quality example](../../plans/quality.md#instructor-example--a-requirement-changes).
  "%,
} | (import "../competency.ncl")
