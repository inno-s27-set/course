let r = import "registry.ncl" in
{
  id = "TOPIC:integration",

  tools = {
    git = {
      id = "TOOL@TOPIC:integration//git",
      key = "git",
      kind = "tool",
      course_term = true,
      title = "Git",
      definition = m%"
        Git is a distributed version control system.
        It records snapshots of files in commits and tracks how branches of history diverge and merge.
      "%,
    },
    github = {
      id = "TOOL@TOPIC:integration//github",
      key = "github",
      kind = "tool",
      course_term = true,
      title = "GitHub",
      definition = "GitHub hosts Git repositories and supports collaboration through issues, pull requests and code reviews.",
    },
    github_actions = {
      id = "TOOL@TOPIC:integration//github_actions",
      key = "github_actions",
      kind = "tool",
      course_term = true,
      title = "GitHub Actions",
      definition = m%"
        GitHub Actions runs automated workflows in response to repository events or manual requests.
        Each workflow defines jobs that run on machines called runners.
      "%,
    },
    lab_script = {
      id = "TOOL@TOPIC:integration//lab_script",
      key = "lab_script",
      kind = "tool",
      course_term = true,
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
      tools.git,
      tools.github,
      tools.github_actions,
      tools.lab_script,
    ],
  },
}
