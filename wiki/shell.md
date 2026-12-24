# How a shell finds a command

## Shell sessions

A shell is the program that reads your commands.
Each running copy has its own session, including a working directory and environment variables.
A new shell inherits settings from the process that starts it.
Changing a setting in the new shell leaves its parent and other open terminals alone.

Try the [devShell comparison](devshell.md#compare-command-lookup).
The middle command starts a child shell and finishes automatically.
With interactive `nix develop`, type `exit` once at the child prompt to return to the parent.
Running `exit` again could close your VM connection.

## PATH

For an external command like `uv`, the shell searches the directories in `PATH` from left to right.

In a VM terminal, run these commands from any directory.

```sh
printf '%s\n' "$PATH"
command -v uv
```

Colons separate the directories.

> **Example.** If `/home/student/.local/bin` comes before `/usr/bin` and both contain an executable named `uv`, the first one wins.

A directory alone does not tell you whether it contains the program.
Use the lookup result to check your prediction.
If it describes an alias or function, the shell has a definition for that name that can take precedence over the search.

[Missing command](devshell.md#missing-command) · [Unexpected version](devshell.md#different-versions) · [All concepts](README.md#concepts)
