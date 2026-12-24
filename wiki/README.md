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
- [SSH keys](ssh.md#ssh-keys) — Which key belongs on the VM?
- [Container writable layer](containers/storage.md#container_writable_layer)
- [Named volume](containers/storage.md#named_volume)
- [Bind mount](containers/storage.md#bind_mount)
- [Loopback address](networking.md#loopback_address)
- [Published port](networking.md#published_port)
- [Authorization](access.md#authorization)
- [Test oracle](testing.md#test_oracle)
- [Measurement boundary](testing.md#measurement_boundary)
- [Composite key](database.md#composite_key)
- [Current state and event history](database.md#current_state_and_event_history)
- [Server (client-server architecture)](architecture.md#server)
- [Server (machine)](infrastructure.md#server)

## Principles

- [A container keeps its writable layer across restarts](containers/storage.md#restart_preserves_writable_layer)
- [A replacement can reuse mounted data](containers/storage.md#replacement_reuses_mounted_data)
- [A loopback-only publication excludes direct requests to the host IP](networking.md#loopback_only_publication)
- [The latest accepted update determines a replacement value](database.md#latest_accepted_update)
- [Moving one item between groups preserves the total](database.md#moving_preserves_total)

## Tools

- [uv](python.md#uv)

## Symptoms

- [Permission denied (publickey)](ssh.md#permission-denied-publickey) when connecting to the VM
- [uv: command not found](devshell.md#missing-command) or `zsh: command not found: uv`
- [The wrong version of uv runs](devshell.md#different-versions) after entering the lab shell

[Contributing and keeping links working](CONTRIBUTING.md)
