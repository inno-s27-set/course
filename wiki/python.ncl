fun r => {
  title = "Python project tools",
  sections = [
    {
      key = "uv", kind = "tool",
      title = "uv",
      definition = "uv is a Python package and project manager. It resolves dependencies, creates virtual environments and runs commands in a project’s environment.",
      examples = [{body = "Run `uv --version` to check the version selected by your shell."}],
      related = [r.concepts.shell.path, r.concepts.devshell.devshell],
    },
  ],
}
