let r = import "registry.ncl" in
{
  id = "TOPIC:python",

  tools = {
    uv = {
      id = "TOOL@TOPIC:python//uv",
      key = "uv",
      kind = "tool",
      course_term = true,
      title = "uv",
      definition = m%"
        uv is a Python package and project manager.
        It resolves dependencies, creates virtual environments and runs commands in a project’s environment.
      "%,
      examples = [{ body = "Run `uv --version` to check the version selected by your shell." }],
      related = [r.concepts.shell.path.id, r.concepts.devshell.devshell.id],
    },
    ruff = {
      id = "TOOL@TOPIC:python//ruff",
      key = "ruff",
      kind = "tool",
      course_term = true,
      title = "Ruff",
      definition = m%"
        Ruff is a Python linter and formatter.
        The linter flags potential problems in source code, and the formatter applies a consistent layout.
      "%,
    },
    pyright = {
      id = "TOOL@TOPIC:python//pyright",
      key = "pyright",
      kind = "tool",
      course_term = true,
      title = "Pyright",
      definition = m%"
        Pyright is a static type checker for Python.
        It uses annotations and inferred types to detect incompatible uses of values without running the program.
      "%,
    },
    python_interpreter = {
      id = "TOOL@TOPIC:python//python_interpreter",
      key = "python_interpreter",
      kind = "tool",
      course_term = true,
      title = "Python interpreter",
      definition = m%"
        A Python interpreter executes Python code from scripts, modules or an interactive prompt.
        It resolves imports using the active Python environment.
      "%,
    },
    poe = {
      id = "TOOL@TOPIC:python//poe",
      key = "poe",
      kind = "tool",
      course_term = true,
      title = "Poe the Poet (poe)",
      definition = m%"
        Poe the Poet (`poe`) is a task runner for Python projects.
        It maps task names to commands, Python functions or sequences of other tasks.
      "%,
    },
    ty = {
      id = "TOOL@TOPIC:python//ty",
      key = "ty",
      kind = "tool",
      course_term = true,
      title = "ty",
      definition = m%"
        ty is a static type checker and language server for Python.
        It reports type errors and provides editors with type information about the code.
      "%,
    },
  },

  article = {
    title = "Python project tools",
    sections = [
      tools.uv,
      tools.ruff,
      tools.pyright,
      tools.python_interpreter,
      tools.poe,
      tools.ty,
    ],
  },
}
