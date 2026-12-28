let terms = (import "contracts.ncl").terms in
let r = import "registry.ncl" in
{
  id = "TOPIC:integration",

  concepts | terms id = {
    revision-identity = {
      kind = "concept",
      course-term = true,
      title = "Revision identity",
      definition = m%"
        A Git commit ID identifies a snapshot and its history.
        A branch name can move, and a merge can produce a new ID even when the files match the reviewed change.
        Compare the ID recorded at checkout in CI with the ID captured when the running code was built or started.
        A server that reads the current branch name on every request can misidentify an old process.
      "%,
      examples = [
        {
          body = m%"
            After a merge, a checkout advances from R to M.
            A process started from R can still answer requests with R until it is replaced.
          "%,
        },
      ],
    },
    ci-outcome = {
      kind = "concept",
      course-term = true,
      title = "CI check outcome",
      definition = m%"
        A check result describes the command that ran for a particular event and revision.
        Inspect the log for the command and its outcome.
        A failed setup can prevent a test from starting.
        A skipped or absent test leaves the behavior unobserved.
      "%,
      examples = [
        {
          body = m%"
            A unit test passes and the deployment step is skipped.
            The result supports the tested calculation and leaves the staging response unknown.
          "%,
        },
      ],
    },
    protected-merge = {
      kind = "concept",
      course-term = true,
      title = "Protected merge",
      definition = m%"
        A branch rule can require an approving review before a pull request can merge into the target branch.
        Match the approved change to the final diff, check the target repository and branch, and record the resulting commit.
        Approval records participation and leaves the quality of the review open.
      "%,
      examples = [
        {
          body = m%"
            A reviewer approves a change to a link.
            The author then changes the destination again.
            Ask the reviewer to inspect the new diff before merging.
          "%,
        },
      ],
    },
  },

  tools | terms id = {
    git = {
      kind = "tool",
      course-term = true,
      title = "Git",
      definition = m%"
        Git is a distributed version control system.
        It records snapshots of files in commits and tracks how branches of history diverge and merge.
      "%,
    },
    github = {
      kind = "tool",
      course-term = true,
      title = "GitHub",
      definition = "GitHub hosts Git repositories and supports collaboration through issues, pull requests and code reviews.",
    },
    github-actions = {
      kind = "tool",
      course-term = true,
      title = "GitHub Actions",
      definition = m%"
        GitHub Actions runs automated workflows in response to repository events or manual requests.
        Each workflow defines jobs that run on machines called runners.
      "%,
    },
    lab-script = {
      kind = "tool",
      course-term = true,
      title = "Course script (./lab)",
      definition = m%"
        The course script (`./lab`) groups lab commands in one place.
        Its proposed deploy command checks the repository and working tree before updating the staging instance from the student’s fork.
      "%,
    },
  },

  article = {
    title = "Continuous integration and deployment",
    sections = [
      {
        title = "Read a workflow run",
        introduction = m%"
          Continuous integration (CI) checks changes frequently as developers combine their work.
          Follow a branch through a pull request, its checks and the merge.
          Record the revision each run actually tested.
          A pull request can test a temporary merge commit that differs from the eventual branch tip.

          In GitHub Actions, an event and its filters determine whether a workflow starts.
          Each job runs steps on a runner.
          Follow job dependencies to the first failed step.
          A skipped job supplies no test result.
          Inspect the selected inputs and the test report saved as a run artifact.
          On a protected branch, peer approval and required checks can be separate merge conditions.

          Compare environment variable names across environments.
          Check whether required secrets are available without printing their values.
          A cache can speed up a build, but its key must account for inputs that change the cached result.
        "%,
        examples = [
          {
            body = m%"
            A push to a feature branch skips a workflow limited to pushes on main.
            A green formatting check on the branch tells you nothing about the tests in that workflow.
          "%
          },
          {
            body = m%"
            A cache key uses only the operating system.
            After a lockfile change the runner restores an old dependency directory.
            Compare the installed versions with the lockfile before trusting the cached environment.
          "%
          },
        ],
      },
      {
        title = "Follow the release",
        body = m%"
          Continuous delivery keeps a verified change ready to release.
          Continuous deployment also sends passing changes to production automatically.
          A staging environment lets you check a release before users receive it.

          For a manual source deployment, connect to the staging host and inspect the repository remote, branch, working tree and commit.
          Preserve local edits and resolve mismatches before updating.
          Fetch the intended revision, verify it and follow the project's build and startup procedure.
          Updating Git files alone leaves an existing [container](containers/storage.md) running its old image.

          Building on the host repeats work and can pick up different dependencies.
          Pulling a prebuilt image by digest lets several hosts run the same artifact.
          Deploying directly from CI saves manual steps but requires authorized network access to the target.
          A runner can still build and test when only a person connected over a VPN can reach staging.
        "%,
      },
      {
        title = "Verify identity and behavior separately",
        body = m%"
          Compare the intended revision, the tested revision, the checkout and the build identifier reported by the running process.
          Use metadata embedded during the build.
          Without that evidence, leave the running revision unresolved.
          Even identical builds may have different settings and data.
          Run a small behavior check on the host, then repeat it from the intended [client](networking.md).
        "%,
      },
      concepts.revision-identity,
      concepts.ci-outcome,
      concepts.protected-merge,
      tools.git,
      tools.github,
      tools.github-actions,
      tools.lab-script,
    ],
  },
}
