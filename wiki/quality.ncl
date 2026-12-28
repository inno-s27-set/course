let r = import "registry.ncl" in
{
  id = "TOPIC:quality",

  article = {
    title = "Evaluating quality claims",
    members = [r.concepts.testing.measurement-boundary.id],
    sections = [
      {
        title = "Find the applicable requirement",
        introduction = m%"
          Start with the person affected and the outcome they need.
          A photographer waiting to see a preview cares about time until the image appears.
          An API timer can miss decoding and drawing in the browser.
          Performance concerns the delay under a given load.
          Reliability includes recovery after an interruption.
          Maintainability concerns how easily the team can change the preview format without breaking other uses.

          Identify the deployed revision.
          Follow the requirement active for that release to the change, acceptance example and test report.
          Check when a replacement takes effect.
          A deprecated rule can still apply during a transition.
          A test for a superseded rule can reject a correct change.
        "%,
        examples = [
          {
            body = m%"
          Release 1 makes all previews public.
          Release 2 restricts new previews to members.
          A guest opening a new preview distinguishes the rules.
          If both apply to that request, one requires access and the other forbids it.
          Resolve the conflict before scoring a test.
        "%
          }
        ],
      },
      {
        title = "Check the workload before the score",
        introduction = m%"
          Replace “fast” with a success condition, a threshold and a workload.
          Match the build, machine, client location, data and cache settings.
          Check warm-up, retries, timeouts and the [measurement boundary](testing.md#measurement-boundary).
          A single functional run can establish the expected content while leaving performance under concurrent use unknown.
        "%,
        examples = [
          {
            body = m%"
          Five clients each start one request per second.
          Starting all five together creates a burst.
          Spacing starts 200 ms apart gives the same total but can produce shorter queues.
          Compare dispatch times and client IDs with the intended schedule.
        "%
          }
        ],
        body = m%"
          Check for missed starts and duplicate records.
          Exclude warm-up and wait for outstanding attempts to complete or time out.
          Missing records can leave the verdict unresolved.
          Count each measured attempt once.
          For a timely, correct response, check status, content and elapsed time together.
          Keep failures and timeouts in the denominator.
          Compare the unrounded fraction with the target.

          Report the run, counts and conditions.
          A passing run leaves higher loads and other environments open.
          When reviewing a patch, trace each claim to a case that could disprove it.
          Repeat with one relevant condition changed and check an unaffected case for regressions.
        "%,
      },
    ],
  },
} | (import "contracts.ncl").Topic
