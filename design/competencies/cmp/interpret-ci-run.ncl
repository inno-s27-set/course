let topics = (import "../../../wiki/registry.ncl").topics in
{
  key = "interpret-ci-run",
  title = "Interpret a CI run",
  status = "proposed",
  description = "The student can determine which checks ran for a change, where execution stopped and which results remain unavailable.",
  rationale = m%"
    A release reviewer can match the right revision to staging yet mistake a missing API result for a failing assertion.
    See the [integration example](../../delivery/verify-release.md#match-a-passing-run-to-the-deployed-revision).
  "%,
  indicators-order = ["match-run", "locate-stop", "interpret-results", "read-actions"],
  indicators = {
    read-actions = {
      action = "Inspect a GitHub Actions run",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [topics.integration.tools.github-actions],
          performance = "Open the named GitHub Actions job and locate its trigger, ref, checkout and check output.",
          evidence = "Show the run URL and fields with the command and its result or skipped status.",
        },
        intermediate = {
          tools = [topics.integration.tools.github-actions],
          performance = "Select the relevant GitHub Actions run among several events for the same head and inspect the executed steps.",
          evidence = "Show the selected run, rejected event and checkout and command evidence.",
        },
        advanced = {
          tools = [topics.integration.tools.github-actions],
          performance = "Distinguish reruns and partial retries in GitHub Actions and reconstruct which checks actually ran on the candidate.",
          evidence = "Link attempts to jobs, checkout IDs and step outcomes and identify missing results.",
        },
      },
    },
    match-run = {
      action = "Match a CI run to a change",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Use highlighted log headers to explain which run belongs to the supplied revision and event.",
          evidence = "Matching revision and trigger fields.",
        },
        intermediate = {
          tools = [],
          performance = "From new logs, select the relevant run and explain why a similar run is irrelevant.",
          evidence = "Run identifier, revision, event and reason for excluding the alternative.",
        },
        advanced = {
          tools = [],
          performance = "When reruns share a revision and event, distinguish attempts and explain which results can be combined.",
          evidence = "Attempt history, result provenance and any missing association.",
        },
      },
    },
    locate-stop = {
      action = "Locate the step that stopped a job",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Follow a marked workflow path and explain the diagnostic at the failed step.",
          evidence = "Job, step and quoted diagnostic.",
        },
        intermediate = {
          tools = [],
          performance = "For a changed workflow, follow dependencies and justify which failure blocked a downstream job.",
          evidence = "A dependency path and the failed step’s log message.",
        },
        advanced = {
          tools = [],
          performance = "When parallel jobs fail, trace each blocking path and explain where the logs cannot establish a common cause.",
          evidence = "Distinct stopping points, diagnostics and unresolved causal links.",
        },
      },
    },
    interpret-results = {
      action = "Determine check outcomes and the next action",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Use supplied status labels to explain why a skipped check has no result and what to do next.",
          evidence = "Passed, failed and skipped checks with a log-supported next step.",
        },
        intermediate = {
          tools = [],
          performance = "For another run, classify each check and justify the next action from the available results.",
          evidence = "A status list, unobserved results and the log entry motivating the action.",
        },
        advanced = {
          tools = [],
          performance = "When a partial rerun succeeds, reconcile attempts and explain which checks still need execution.",
          evidence = "Per-attempt outcomes, remaining gaps and a justified rerun scope.",
        },
      },
    },
  },
} | (import "../competency.ncl")
