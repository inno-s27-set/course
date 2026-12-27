let terms = (import "contracts.ncl").terms in
let r = import "registry.ncl" in
{
  id = "TOPIC:python",

  concepts | terms id = {
    dictionary = {
      kind = "concept",
      course-term = true,
      title = "Python dictionary",
      definition = m%"
        A dictionary maps each key to one value.
        Assigning to an existing key replaces its value while keeping the number of keys unchanged.
      "%,
      examples = [{ body = m%"After `seats = {"Ana": 4}` and `seats["Ana"] = 7`, looking up `seats["Ana"]` gives `7` and `len(seats)` is still `1`."% }],
    },
  },

  tools | terms id = {
    uv = {
      kind = "tool",
      course-term = true,
      title = "uv",
      definition = m%"
        uv is a Python package and project manager.
        It resolves dependencies, creates virtual environments and runs commands in a project’s environment.
      "%,
      examples = [{ body = m%"Run `uv --version` to check the version selected by your shell."% }],
      related = [r.concepts.shell.path.id, r.concepts.devshell.devshell.id],
    },
    ruff = {
      kind = "tool",
      course-term = true,
      title = "Ruff",
      definition = m%"
        Ruff is a Python linter and formatter.
        The linter flags potential problems in source code, and the formatter applies a consistent layout.
      "%,
    },
    pyright = {
      kind = "tool",
      course-term = true,
      title = "Pyright",
      definition = m%"
        Pyright is a static type checker for Python.
        It uses annotations and inferred types to detect incompatible uses of values without running the program.
      "%,
    },
    python-interpreter = {
      kind = "tool",
      course-term = true,
      title = "Python interpreter",
      definition = m%"
        A Python interpreter executes Python code from scripts, modules or an interactive prompt.
        It resolves imports using the active Python environment.
      "%,
    },
    poe = {
      kind = "tool",
      course-term = true,
      title = "Poe the Poet (poe)",
      definition = m%"
        Poe the Poet (`poe`) is a task runner for Python projects.
        It maps task names to commands, Python functions or sequences of other tasks.
      "%,
    },
    ty = {
      kind = "tool",
      course-term = true,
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
      concepts.dictionary,
      tools.uv,
      tools.ruff,
      tools.pyright,
      tools.python-interpreter,
      tools.poe,
      tools.ty,
    ],
  },
}
