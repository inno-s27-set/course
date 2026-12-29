{
  key = "run-known-revision",
  title = "Run a known revision",
  status = "proposed",
  description = "Given a prepared checkout and a requested revision, the student can establish which code is running and whether it is ready for a repeatable check.",
  rationale = "A teammate needs to know which version produced a result before trying to reproduce it.",
  indicators-order = ["identify-checkout", "start-and-check", "interpret-run", "judge-readiness", "activate-shell", "verify-runtime", "capture-process"],
  indicators = {
    identify-checkout = {
      action = "Match a checkout to the requested revision",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          performance = "Use the marked directory and explain how its revision compares with the request.",
          evidence = "Working path, requested identifier and actual identifier.",
        },
        intermediate = {
          performance = "Among prepared directories, select a checkout and justify the choice from its revision.",
          evidence = "Selected path and identifier comparison with a reason for excluding a different checkout.",
        },
        advanced = {
          performance = "When directories share a revision but contain local edits, check the differences and explain what the identifier alone establishes.",
          evidence = "Revision matches, working tree differences and a qualified identity claim.",
        },
      },
    },
    start-and-check = {
      action = "Start a repeatable smoke check",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          performance = "Follow the supplied start and reset instructions, run the example smoke test and explain what it exercises.",
          evidence = "Launch directory, reset result, test command and observed output.",
        },
        intermediate = {
          performance = "For a changed scenario, start from the selected checkout, reset the fixture, then choose, run and justify a smoke test.",
          evidence = "Launch and reset records, the test result and a reason the test exercises the required behavior.",
        },
        advanced = {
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
          performance = "Use supplied commands to distinguish a missing script from a completed run with incorrect output.",
          evidence = "Standard output, standard error and exit status for both runs, with the expected result and a reason for each verdict.",
        },
        intermediate = {
          performance = "For a different failed run, select a control that distinguishes command lookup, program startup and result errors.",
          evidence = "A justified control, matched observations and the earliest failure they establish.",
        },
        advanced = {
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
          performance = "Use supplied output and exit status to explain why a passing test can accompany a revision mismatch.",
          evidence = "Both test signals and an explicit mismatch report.",
        },
        intermediate = {
          performance = "For a new run, reconcile revision, exit status and output and justify proceeding or stopping.",
          evidence = "A readiness decision citing each signal and any conflicting evidence.",
        },
        advanced = {
          performance = "When a command exits successfully despite skipped work, inspect the output and explain which readiness claims remain open.",
          evidence = "Evidence of skipped work, identity comparison and a qualified decision.",
        },
      },
    },
    activate-shell = {
      action = "Activate the locked project shell in the intended session",
      intrinsic = "TOOL@TOPIC:devshell//nix",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          performance = "Enter the designated shell in a fresh terminal and explain the change in command lookup.",
          evidence = "Show the project directory, activation result and both paths.",
        },
        intermediate = {
          performance = "Choose the shell for another checkout.",
          evidence = "Show how the chosen directory, lock file and resolved executable agree.",
        },
        advanced = {
          performance = "Investigate a nested shell that already exposes the expected path.",
          evidence = "Compare a clean retry with the nested session and explain what matching paths leave unknown about dependencies.",
        },
      },
    },
    verify-runtime = {
      action = "Verify which interpreter executes the case",
      examples = ["TOOL@TOPIC:python//python-interpreter"],
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          performance = "Resolve the supplied command and explain which Python ran the first case.",
          evidence = "Show the lookup, running executable, version and output.",
        },
        intermediate = {
          performance = "Select between two runtimes for a changed project.",
          evidence = "Match the observed version to the project constraint and show the selected executable and test result.",
        },
        advanced = {
          performance = "Investigate disagreement between a launcher and direct invocation.",
          evidence = "Show both runtime identities and a controlled rerun, separating the effect of runtime selection from unresolved environment differences.",
        },
      },
    },
    capture-process = {
      action = "Capture a command’s output, diagnostics and exit status separately",
      intrinsic = "TOOL@TOPIC:shell//terminal-and-shell",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          performance = "Redirect both streams and save the status immediately.",
          evidence = "Label the invocation, two files and code and explain an empty stream.",
        },
        intermediate = {
          performance = "Adapt the capture to a different command.",
          evidence = "Compare two labelled sets of streams and codes and identify which invocation failed and why.",
        },
        advanced = {
          performance = "Investigate a pipeline that hides a failure.",
          evidence = "Show stage statuses and an isolated rerun and bound which stage the evidence implicates.",
        },
      },
    },
  },
} | (import "../competency.ncl")
