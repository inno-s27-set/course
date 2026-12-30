let topics = (import "../../../wiki/registry.ncl").topics in
{
  key = "run-known-revision",
  title = "Run a known revision",
  status = "proposed",
  description = "Given a prepared checkout and a requested revision, the student can establish which code is running and whether it is ready for a repeatable check.",
  rationale = "A teammate needs to know which version produced a result before trying to reproduce it.",
  indicators-order = ["identify-checkout", "start-and-check", "interpret-run", "judge-readiness", "activate-shell", "verify-runtime", "capture-process", "run-command", "read-docker-version", "check-fixture", "connect-host"],
  indicators = {
    connect-host = {
      action = "Open an SSH session on the assigned host",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [topics.ssh.tools.ssh],
          performance = "Use the supplied SSH destination and check which host answers.",
          evidence = "Show the destination and remote host identity against the assignment.",
        },
        intermediate = {
          tools = [topics.ssh.tools.ssh],
          performance = "Choose between two SSH destinations and verify the selected host independently of its checkout.",
          evidence = "Show the chosen target, remote identity and assignment record.",
        },
        advanced = {
          tools = [topics.ssh.tools.ssh],
          performance = "Resolve a misleading SSH alias when two hosts have identical checkouts.",
          evidence = "Trace the effective destination and verify the remote identity before continuing.",
        },
      },
    },
    check-fixture = {
      action = "Check the starting state of an application",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Follow the supplied reload check for the named user and verify both records are in their expected starting state.",
          evidence = "Show the active user and the state of each named record after reload.",
        },
        intermediate = {
          tools = [],
          performance = "Choose a user and records that distinguish a fresh fixture from a previous run.",
          evidence = "Justify the chosen records and compare each observed state with its expected value.",
        },
        advanced = {
          tools = [],
          performance = "Resolve inconsistent starting states across sessions before reusing a fixture.",
          evidence = "Compare fresh reads under matched identities and flag any state that still needs a reset.",
        },
      },
    },
    read-docker-version = {
      action = "Read Docker client and server availability",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [topics."containers/storage".tools.docker],
          performance = "Read docker version output and distinguish a responding server from a client reporting a connection failure.",
          evidence = "Point to the Client section and either the Server section or the connection error. Leave the cause open.",
        },
        intermediate = {
          tools = [topics."containers/storage".tools.docker],
          performance = "Compare docker version reports from two contexts and identify which server answered each client.",
          evidence = "Match each context to its client version and server version or connection result.",
        },
        advanced = {
          tools = [topics."containers/storage".tools.docker],
          performance = "Reconcile conflicting Docker version reports after a context change.",
          evidence = "Align the active endpoints and timed responses and identify which server availability claims remain unresolved.",
        },
      },
    },
    run-command = {
      action = "Run a supplied command in the intended shell",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [topics.shell.tools.terminal-and-shell],
          performance = "Enter the given command in the specified shell and recognize when the shell cannot find the executable.",
          evidence = "Show the shell and command with its output or the shell’s lookup error.",
        },
        intermediate = {
          tools = [topics.shell.tools.terminal-and-shell],
          performance = "For a different checkout, select the working directory and check which executable the shell resolves.",
          evidence = "Show the directory, lookup result and invocation tied to that path.",
        },
        advanced = {
          tools = [topics.shell.tools.terminal-and-shell],
          performance = "Investigate different command resolution in two shell sessions.",
          evidence = "Compare aliases and search paths, then repeat the invocation with an explicit path to isolate the difference.",
        },
      },
    },
    identify-checkout = {
      action = "Match a checkout to the requested revision",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Compare the revision shown for the marked directory with the requested identifier and explain the result.",
          evidence = "Working path, requested identifier and actual identifier.",
        },
        intermediate = {
          tools = [topics.integration.tools.git],
          performance = "Compare Git revisions across prepared directories, select a checkout and justify the choice from its revision.",
          evidence = "Selected path and identifier comparison with a reason for excluding a different checkout.",
        },
        advanced = {
          tools = [topics.integration.tools.git],
          performance = "When directories share a revision but contain local edits, inspect the Git diffs and explain what the identifier alone establishes.",
          evidence = "Revision matches, working tree differences and a qualified identity claim.",
        },
      },
    },
    start-and-check = {
      action = "Start a repeatable smoke check",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Follow the supplied start and reset instructions, run the example smoke test and explain what it exercises.",
          evidence = "Launch directory, reset result, test command and observed output.",
        },
        intermediate = {
          tools = [],
          performance = "For a changed scenario, start from the selected checkout, reset the fixture, then choose, run and justify a smoke test.",
          evidence = "Launch and reset records, the test result and a reason the test exercises the required behavior.",
        },
        advanced = {
          tools = [],
          performance = "When an older process may still serve requests, isolate the intended instance and explain what the smoke check can verify.",
          evidence = "Process-to-checkout evidence, a fresh fixture and a scoped smoke result.",
        },
      },
    },
    interpret-run = {
      action = "Distinguish a startup failure from an incorrect result",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Use the supplied run records to distinguish a missing script from a completed run with incorrect output.",
          evidence = "Standard output, standard error and exit status for both runs, with the expected result and a reason for each verdict.",
        },
        intermediate = {
          tools = [],
          performance = "For a different failed run, select a control that distinguishes command lookup, program startup and result errors.",
          evidence = "A justified control, matched observations and the earliest failure they establish.",
        },
        advanced = {
          tools = [],
          performance = "When a wrapper hides a failed step, isolate that step and explain which success claims still hold.",
          evidence = "Separate results and statuses for the wrapper and the underlying step with a bounded conclusion.",
        },
      },
    },
    judge-readiness = {
      action = "Judge readiness from revision and test evidence",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Use supplied output and exit status to explain why a passing test can accompany a revision mismatch.",
          evidence = "Both test signals and an explicit mismatch report.",
        },
        intermediate = {
          tools = [],
          performance = "For a new run, reconcile revision, exit status and output and justify proceeding or stopping.",
          evidence = "A readiness decision citing each signal and any conflicting evidence.",
        },
        advanced = {
          tools = [],
          performance = "When a command exits successfully despite skipped work, inspect the output and explain which readiness claims remain open.",
          evidence = "Evidence of skipped work, identity comparison and a qualified decision.",
        },
      },
    },
    activate-shell = {
      action = "Activate the locked project shell in the intended session",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [topics.shell.tools.terminal-and-shell, topics.devshell.tools.nix],
          performance = "Run nix develop in a fresh terminal and explain the change in command lookup.",
          evidence = "Show the project directory, activation result and executable paths before and after activation.",
        },
        intermediate = {
          tools = [topics.shell.tools.terminal-and-shell, topics.devshell.tools.nix],
          performance = "Choose the working directory for nix develop in another checkout and verify command lookup in the new shell.",
          evidence = "Show how the chosen directory, lock file and resolved executable agree.",
        },
        advanced = {
          tools = [topics.shell.tools.terminal-and-shell, topics.devshell.tools.nix],
          performance = "Run nix develop from nested and clean shells to investigate a path already present before activation.",
          evidence = "Compare a clean retry with the nested session and explain what matching paths leave unknown about dependencies.",
        },
      },
    },
    verify-runtime = {
      action = "Verify which interpreter executes the case",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [topics.shell.tools.terminal-and-shell, topics.python.tools.python-interpreter],
          performance = "Resolve the supplied command in the shell and explain which Python interpreter ran the first case.",
          evidence = "Show the lookup, running executable, version and output.",
        },
        intermediate = {
          tools = [topics.python.tools.python-interpreter],
          performance = "Choose between two Python interpreters for a changed project and run the test.",
          evidence = "Match the observed version to the project constraint and show the selected executable and test result.",
        },
        advanced = {
          tools = [topics.python.tools.python-interpreter],
          performance = "Investigate disagreement between a launcher and direct Python invocation.",
          evidence = "Show both runtime identities and a controlled rerun, separating the effect of runtime selection from unresolved environment differences.",
        },
      },
    },
    capture-process = {
      action = "Capture a command’s output, diagnostics and exit status separately",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [topics.shell.tools.terminal-and-shell],
          performance = "In the shell, redirect both streams and save the status immediately.",
          evidence = "Label the invocation, two files and code and explain an empty stream.",
        },
        intermediate = {
          tools = [topics.shell.tools.terminal-and-shell],
          performance = "Adapt the shell redirections and status capture to a different command.",
          evidence = "Compare two labelled sets of streams and codes and identify which invocation failed and why.",
        },
        advanced = {
          tools = [topics.shell.tools.terminal-and-shell],
          performance = "Investigate a shell pipeline that hides a failure.",
          evidence = "Show stage statuses and an isolated rerun and bound which stage the evidence implicates.",
        },
      },
    },
  },
} | (import "../competency.ncl")
