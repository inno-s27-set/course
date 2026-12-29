<!--
This file is generated. Do not edit it directly.
Edit wiki/README.ncl, wiki/wiki.ncl or their imports instead.
Regenerate with build.py.
-->

# SET student reference

Start here even if you cannot connect to your VM or run the lab yet.
Use **Find** in your browser to look up an error.
Open a link in a new tab to keep your place in the lab.

## Topics

- [Nix devShell](devshell.md)
- [How a shell finds a command](shell.md)
- [SSH access to the lab VM](ssh.md)
- [Where containers store data](containers/storage.md)
- [Connecting to a container](networking.md)
- [Continuous integration and deployment](integration.md)
- [Who can change a resource?](access.md)
- [Checking results and measuring time](testing.md)
- [Deriving expected behavior](requirements.md)
- [Investigating a failure](investigation.md)
- [Designing a controlled comparison](experiments.md)
- [Comparing proposed repairs](repairs.md)
- [Recording and justifying conclusions](evidence.md)
- [Inspecting and applying source changes](patches.md)
- [Evaluating quality claims](quality.md)
- [Identifying rows and tracking changes](database.md)
- [Client-server architecture](architecture.md)
- [Inspecting a web page](browser.md)
- [Debugging a backend request](backend.md)
- [Following requests through telemetry](observability.md)
- [Machines that host services](infrastructure.md)
- [Python project tools](python.md)

[Worked examples](examples/README.md)

## Concepts

- [Nix devShell](devshell.md#compare-command-lookup) (development shell) — Which copy of a tool does the lab use?
- [Shell sessions](shell.md#shell-sessions) — Why does a command work in only one terminal?
- [PATH](shell.md#path) (search path) — How does the shell choose between two copies?
- [Standard output and standard error](shell.md#standard-streams)
- [Exit status](shell.md#exit-status)
- [SSH keys](ssh.md#ssh-keys) — Which key belongs on the VM?
- [Container writable layer](containers/storage.md#container-writable-layer)
- [Container mount](containers/storage.md#container-mount)
- [Named volume](containers/storage.md#named-volume)
- [Bind mount](containers/storage.md#bind-mount)
- [Loopback address](networking.md#loopback-address)
- [Published port](networking.md#published-port)
- [Revision identity](integration.md#revision-identity)
- [CI check outcome](integration.md#ci-outcome)
- [Protected merge](integration.md#protected-merge)
- [Authorization](access.md#authorization)
- [Test oracle](testing.md#test-oracle)
- [Equivalence partitioning](testing.md#equivalence-partitioning)
- [Boundary value analysis](testing.md#boundary-value-analysis)
- [Measurement boundary](testing.md#measurement-boundary)
- [Functional requirement](requirements.md#functional-requirement)
- [Acceptance criterion](requirements.md#acceptance-criterion)
- [State transition](requirements.md#state-transition)
- [Failure](investigation.md#failure)
- [Hypothesis](investigation.md#hypothesis)
- [Fault localization](investigation.md#fault-localization)
- [Test fixture](experiments.md#test-fixture)
- [Baseline](experiments.md#baseline)
- [Controlled experiment](experiments.md#controlled-experiment)
- [Repeatability and reproducibility](experiments.md#repeatability)
- [Distinguishing test case](repairs.md#distinguishing-case)
- [Counterexample](repairs.md#counterexample)
- [Regression](repairs.md#regression)
- [Prediction](evidence.md#prediction)
- [Observation](evidence.md#observation)
- [Investigation record](evidence.md#run-record)
- [Working tree](patches.md#working-tree)
- [Unified diff](patches.md#unified-diff)
- [Applying a patch with GNU patch](patches.md#patch)
- [Composite key](database.md#composite-key)
- [Current state and event history](database.md#current-state-and-event-history)
- [Server (client-server architecture)](architecture.md#server)
- [Server (machine)](infrastructure.md#server)
- [Python dictionary](python.md#dictionary)

## Principles

- [A container keeps its writable layer across restarts](containers/storage.md#restart-preserves-writable-layer)
- [A replacement can reuse mounted data](containers/storage.md#replacement-reuses-mounted-data)
- [A loopback-only publication excludes direct requests to the host IP](networking.md#loopback-only-publication)
- [Derive the expected result independently of the implementation](requirements.md#independent-expectation)
- [A shared prediction cannot distinguish two explanations](investigation.md#shared-prediction)
- [State left by one run can change the next result](experiments.md#isolate-runs)
- [Passing examples leave untested behavior open](repairs.md#passing-examples)
- [Evidence supports a claim only under the observed conditions](evidence.md#scope-of-evidence)
- [The latest accepted update determines a replacement value](database.md#latest-accepted-update)
- [Moving one item between groups preserves the total](database.md#moving-preserves-total)

## Tools

- [VS Code](devshell.md#vs-code)
- [Nix](devshell.md#nix)
- [Nickel](devshell.md#nickel)
- [direnv](devshell.md#direnv)
- [pnpm](devshell.md#pnpm)
- [GitLens](devshell.md#gitlens)
- [ripgrep](shell.md#ripgrep)
- [Terminal and shell](shell.md#terminal-and-shell)
- [jq](shell.md#jq)
- [SSH](ssh.md#ssh)
- [Docker](containers/storage.md#docker)
- [Docker Compose](containers/storage.md#docker-compose)
- [curl](networking.md#curl)
- [Git](integration.md#git)
- [GitHub](integration.md#github)
- [GitHub Actions](integration.md#github-actions)
- [Course script (./lab)](integration.md#lab-script)
- [pytest](testing.md#pytest)
- [Playwright](testing.md#playwright)
- [psql](database.md#psql)
- [pgAdmin](database.md#pgadmin)
- [PostgreSQL](database.md#postgresql)
- [Browser](browser.md#browser)
- [Browser DevTools](browser.md#browser-devtools)
- [Python debugger](backend.md#python-debugger)
- [Swagger UI](backend.md#swagger-ui)
- [FastAPI](backend.md#fastapi)
- [OpenObserve](observability.md#openobserve)
- [uv](python.md#uv)
- [Ruff](python.md#ruff)
- [Pyright](python.md#pyright)
- [Python interpreter](python.md#python-interpreter)
- [Poe the Poet (poe)](python.md#poe)
- [ty](python.md#ty)

## Symptoms

- [Both repairs pass](examples/shipping-fee.md) on the reported inputs
- [The second run succeeds](examples/second-run.md) with the same command
- [The displayed value is wrong](examples/missing-minutes.md) despite a successful request
- [Permission denied (publickey)](ssh.md#permission-denied-publickey) when connecting to the VM
- [uv: command not found](devshell.md#missing-command) or `zsh: command not found: uv`
- [The wrong version of uv runs](devshell.md#different-versions) after entering the lab shell

[Contributing and keeping links working](CONTRIBUTING.md)
