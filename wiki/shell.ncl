let r = import "registry.ncl" in
{
  id = "TOPIC:shell",

  concepts = {
    shell_session = {
      id = "CONCEPT@TOPIC:shell//shell_session",
      key = "shell_session",
      kind = "concept",
      target = "shell-sessions",
      title = "Shell sessions",
      question = "Why does a command work in only one terminal?",
      definition = m%"
        A shell is the program that reads your commands.
        Each running copy has its own session, including a working directory and environment variables.
        A new shell inherits settings from the process that starts it.
        Changing a setting in the new shell leaves its parent and other open terminals alone.
      "%,
      body = m%"
        Try the [devShell comparison](devshell.md#compare-command-lookup).
        The middle command starts a child shell and finishes automatically.
        With interactive `nix develop`, type `exit` once at the child prompt to return to the parent.
        Running `exit` again could close your VM connection.
      "%,
    },
    path = {
      id = "CONCEPT@TOPIC:shell//path",
      key = "path",
      kind = "concept",
      title = "PATH",
      aliases = ["search path"],
      question = "How does the shell choose between two copies?",
      definition = "For an external command like `uv`, the shell searches the directories in `PATH` from left to right.",
      heading = "PATH",
      introduction = m%"
        In a VM terminal, run these commands from any directory.

        ```sh
        printf '%s\n' "$PATH"
        command -v uv
        ```

        Colons separate the directories.
      "%,
      examples = [
        {
          body = m%"
        If `/home/student/.local/bin` comes before `/usr/bin` and both contain an executable named `uv`, the first one wins.
      "%
        }
      ],
      body = m%"
        A directory alone does not tell you whether it contains the program.
        Use the lookup result to check your prediction.
        If it describes an alias or function, the shell has a definition for that name that can take precedence over the search.

        [Missing command](devshell.md#missing-command) · [Unexpected version](devshell.md#different-versions) · [All concepts](README.md#concepts)
      "%,
    },
  },

  tools = {
    ripgrep = {
      id = "TOOL@TOPIC:shell//ripgrep",
      key = "ripgrep",
      kind = "tool",
      course_term = true,
      title = "ripgrep",
      definition = m%"
        ripgrep (`rg`) is a command-line search tool that finds lines matching a pattern across files and directories.
        By default it respects Git ignore rules.
      "%,
    },
    terminal_and_shell = {
      id = "TOOL@TOPIC:shell//terminal_and_shell",
      key = "terminal_and_shell",
      kind = "tool",
      course_term = true,
      title = "Terminal and shell",
      definition = m%"
        A terminal displays text and passes keyboard input to a running program.
        A shell interprets commands, starts programs and connects their input and output.
      "%,
    },
    jq = {
      id = "TOOL@TOPIC:shell//jq",
      key = "jq",
      kind = "tool",
      course_term = true,
      title = "jq",
      definition = m%"
        jq is a command-line processor for JSON.
        Its filters select, transform and combine values from JSON input.
      "%,
    },
  },

  article = {
    title = "How a shell finds a command",
    footer = false,
    sections = [
      concepts.shell_session,
      concepts.path,
      {
        title = "Read a command that copies a workspace",
        body = m%"
          Read this illustration from the source directory in a Linux shell.
          Each destination must be a new sibling directory outside the source.

          ```sh
          for copy in trial_one trial_two; do
              mkdir "../$copy" && tar -cf - . | tar -xf - -C "../$copy"
          done
          ```

          The loop assigns each name to `copy` in turn.
          The pipeline runs only if directory creation succeeds.
          The first tar writes an archive of the current directory to standard output.
          The pipe feeds it to the second tar, which extracts into the destination.
          This copies hidden files too.
          Use disposable input without credentials and verify each destination before editing.
          In `patch -p1 < change.patch`, the shell instead connects a file to [the command’s input](patches.md).

          The expression `$(basename "$PWD")` captures the current directory name.
          In `export REVISION=$(basename "$PWD")`, later child processes inherit that label.
          In `REVISION=trial_one printenv REVISION`, only that command receives the override.
          A label identifies a run by convention.
          Check the actual source and running build separately.
        "%,
      },
      tools.ripgrep,
      tools.terminal_and_shell,
      tools.jq,
    ],
  },
}
