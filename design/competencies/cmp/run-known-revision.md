<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/run-known-revision.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->

# CMP:run-known-revision · Run a known revision

## Description

Given a prepared checkout and a requested revision, the student can establish which code is running and whether it is ready for a repeatable check.

## Why it matters

A teammate needs to know which version produced a result before trying to reproduce it.

## Proficiency by indicator

See [proposed SET expectations](../../curriculum/expectations.md) for the meaning of entry, minimum and target.
These proposals do not change grading rules.

### Match a checkout to the requested revision (`identify-checkout`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Compare the revision shown for the marked directory with the requested identifier and explain the result.
  **Evidence.**
  Working path, requested identifier and actual identifier.
  **Tools.** None
- **Intermediate.**
  Compare Git revisions across prepared directories, select a checkout and justify the choice from its revision.
  **Evidence.**
  Selected path and identifier comparison with a reason for excluding a different checkout.
  **Tools.** `TOOL@TOPIC:integration//git`
- **Advanced.**
  When directories share a revision but contain local edits, inspect the Git diffs and explain what the identifier alone establishes.
  **Evidence.**
  Revision matches, working tree differences and a qualified identity claim.
  **Tools.** `TOOL@TOPIC:integration//git`

### Start a repeatable smoke check (`start-and-check`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Follow the supplied start and reset instructions, run the example smoke test and explain what it exercises.
  **Evidence.**
  Launch directory, reset result, test command and observed output.
  **Tools.** None
- **Intermediate.**
  For a changed scenario, start from the selected checkout, reset the fixture, then choose, run and justify a smoke test.
  **Evidence.**
  Launch and reset records, the test result and a reason the test exercises the required behavior.
  **Tools.** None
- **Advanced.**
  When an older process may still serve requests, isolate the intended instance and explain what the smoke check can verify.
  **Evidence.**
  Process-to-checkout evidence, a fresh fixture and a scoped smoke result.
  **Tools.** None

### Distinguish a startup failure from an incorrect result (`interpret-run`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Use the supplied run records to distinguish a missing script from a completed run with incorrect output.
  **Evidence.**
  Standard output, standard error and exit status for both runs, with the expected result and a reason for each verdict.
  **Tools.** None
- **Intermediate.**
  For a different failed run, select a control that distinguishes command lookup, program startup and result errors.
  **Evidence.**
  A justified control, matched observations and the earliest failure they establish.
  **Tools.** None
- **Advanced.**
  When a wrapper hides a failed step, isolate that step and explain which success claims still hold.
  **Evidence.**
  Separate results and statuses for the wrapper and the underlying step with a bounded conclusion.
  **Tools.** None

### Judge readiness from revision and test evidence (`judge-readiness`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Use supplied output and exit status to explain why a passing test can accompany a revision mismatch.
  **Evidence.**
  Both test signals and an explicit mismatch report.
  **Tools.** None
- **Intermediate.**
  For a new run, reconcile revision, exit status and output and justify proceeding or stopping.
  **Evidence.**
  A readiness decision citing each signal and any conflicting evidence.
  **Tools.** None
- **Advanced.**
  When a command exits successfully despite skipped work, inspect the output and explain which readiness claims remain open.
  **Evidence.**
  Evidence of skipped work, identity comparison and a qualified decision.
  **Tools.** None

### Activate the locked project shell in the intended session (`activate-shell`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Run nix develop in a fresh terminal and explain the change in command lookup.
  **Evidence.**
  Show the project directory, activation result and executable paths before and after activation.
  **Tools.** `TOOL@TOPIC:shell//terminal-and-shell`, `TOOL@TOPIC:devshell//nix`
- **Intermediate.**
  Choose the working directory for nix develop in another checkout and verify command lookup in the new shell.
  **Evidence.**
  Show how the chosen directory, lock file and resolved executable agree.
  **Tools.** `TOOL@TOPIC:shell//terminal-and-shell`, `TOOL@TOPIC:devshell//nix`
- **Advanced.**
  Run nix develop from nested and clean shells to investigate a path already present before activation.
  **Evidence.**
  Compare a clean retry with the nested session and explain what matching paths leave unknown about dependencies.
  **Tools.** `TOOL@TOPIC:shell//terminal-and-shell`, `TOOL@TOPIC:devshell//nix`

### Verify which interpreter executes the case (`verify-runtime`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Resolve the supplied command in the shell and explain which Python interpreter ran the first case.
  **Evidence.**
  Show the lookup, running executable, version and output.
  **Tools.** `TOOL@TOPIC:shell//terminal-and-shell`, `TOOL@TOPIC:python//python-interpreter`
- **Intermediate.**
  Choose between two Python interpreters for a changed project and run the test.
  **Evidence.**
  Match the observed version to the project constraint and show the selected executable and test result.
  **Tools.** `TOOL@TOPIC:python//python-interpreter`
- **Advanced.**
  Investigate disagreement between a launcher and direct Python invocation.
  **Evidence.**
  Show both runtime identities and a controlled rerun, separating the effect of runtime selection from unresolved environment differences.
  **Tools.** `TOOL@TOPIC:python//python-interpreter`

### Capture a command’s output, diagnostics and exit status separately (`capture-process`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  In the shell, redirect both streams and save the status immediately.
  **Evidence.**
  Label the invocation, two files and code and explain an empty stream.
  **Tools.** `TOOL@TOPIC:shell//terminal-and-shell`
- **Intermediate.**
  Adapt the shell redirections and status capture to a different command.
  **Evidence.**
  Compare two labelled sets of streams and codes and identify which invocation failed and why.
  **Tools.** `TOOL@TOPIC:shell//terminal-and-shell`
- **Advanced.**
  Investigate a shell pipeline that hides a failure.
  **Evidence.**
  Show stage statuses and an isolated rerun and bound which stage the evidence implicates.
  **Tools.** `TOOL@TOPIC:shell//terminal-and-shell`

### Run a supplied command in the intended shell (`run-command`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Enter the given command in the specified shell and recognize when the shell cannot find the executable.
  **Evidence.**
  Show the shell and command with its output or the shell’s lookup error.
  **Tools.** `TOOL@TOPIC:shell//terminal-and-shell`
- **Intermediate.**
  For a different checkout, select the working directory and check which executable the shell resolves.
  **Evidence.**
  Show the directory, lookup result and invocation tied to that path.
  **Tools.** `TOOL@TOPIC:shell//terminal-and-shell`
- **Advanced.**
  Investigate different command resolution in two shell sessions.
  **Evidence.**
  Compare aliases and search paths, then repeat the invocation with an explicit path to isolate the difference.
  **Tools.** `TOOL@TOPIC:shell//terminal-and-shell`

### Read Docker client and server availability (`read-docker-version`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Read docker version output and distinguish a responding server from a client reporting a connection failure.
  **Evidence.**
  Point to the Client section and either the Server section or the connection error. Leave the cause open.
  **Tools.** `TOOL@TOPIC:containers/storage//docker`
- **Intermediate.**
  Compare docker version reports from two contexts and identify which server answered each client.
  **Evidence.**
  Match each context to its client version and server version or connection result.
  **Tools.** `TOOL@TOPIC:containers/storage//docker`
- **Advanced.**
  Reconcile conflicting Docker version reports after a context change.
  **Evidence.**
  Align the active endpoints and timed responses and identify which server availability claims remain unresolved.
  **Tools.** `TOOL@TOPIC:containers/storage//docker`

### Check the starting state of an application (`check-fixture`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Follow the supplied reload check for the named user and verify both records are in their expected starting state.
  **Evidence.**
  Show the active user and the state of each named record after reload.
  **Tools.** None
- **Intermediate.**
  Choose a user and records that distinguish a fresh fixture from a previous run.
  **Evidence.**
  Justify the chosen records and compare each observed state with its expected value.
  **Tools.** None
- **Advanced.**
  Resolve inconsistent starting states across sessions before reusing a fixture.
  **Evidence.**
  Compare fresh reads under matched identities and flag any state that still needs a reset.
  **Tools.** None

### Open an SSH session on the assigned host (`connect-host`)

**Entry** Pending · **Minimum** Pending · **Target** Pending

- **Basic.**
  Use the supplied SSH destination and check which host answers.
  **Evidence.**
  Show the destination and remote host identity against the assignment.
  **Tools.** `TOOL@TOPIC:ssh//ssh`
- **Intermediate.**
  Choose between two SSH destinations and verify the selected host independently of its checkout.
  **Evidence.**
  Show the chosen target, remote identity and assignment record.
  **Tools.** `TOOL@TOPIC:ssh//ssh`
- **Advanced.**
  Resolve a misleading SSH alias when two hosts have identical checkouts.
  **Evidence.**
  Trace the effective destination and verify the remote identity before continuing.
  **Tools.** `TOOL@TOPIC:ssh//ssh`
