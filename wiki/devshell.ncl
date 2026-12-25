let r = import "registry.ncl" in
{
  id = "TOPIC:devshell",

  tools = {
    vs_code = {
      id = "TOOL@TOPIC:devshell//vs_code",
      key = "vs_code",
      kind = "tool",
      course_term = true,
      title = "VS Code",
      definition = "Visual Studio Code (VS Code) is a source code editor with an integrated terminal, debugging tools and extensions for individual languages.",
    },
    nix = {
      id = "TOOL@TOPIC:devshell//nix",
      key = "nix",
      kind = "tool",
      course_term = true,
      title = "Nix",
      definition = "Nix is a package manager and build system that can provide a project-specific development shell with a defined set of tools and dependencies.",
    },
    nickel = {
      id = "TOOL@TOPIC:devshell//nickel",
      key = "nickel",
      kind = "tool",
      course_term = true,
      title = "Nickel",
      definition = m%"
        Nickel is a configuration language for defining, combining and validating structured data.
        We generate almost all the documentation in the course repository from Nickel files.
      "%,
      examples = [
        {
          body = m%"
        This entry lives in `devshell.ncl`.
        The wiki build uses its title to create both the heading on this page and the link in the tool index.
      "%
        }
      ],
    },
    direnv = {
      id = "TOOL@TOPIC:devshell//direnv",
      key = "direnv",
      kind = "tool",
      course_term = true,
      title = "direnv",
      definition = "direnv is a shell extension that loads environment variables from an authorized `.envrc` file on entering a directory and restores the previous environment on leaving it.",
    },
    pnpm = {
      id = "TOOL@TOPIC:devshell//pnpm",
      key = "pnpm",
      kind = "tool",
      course_term = true,
      title = "pnpm",
      definition = m%"
        pnpm is a JavaScript package manager.
        It installs project dependencies from a shared package store and runs scripts defined in `package.json`.
      "%,
    },
    gitlens = {
      id = "TOOL@TOPIC:devshell//gitlens",
      key = "gitlens",
      kind = "tool",
      course_term = true,
      title = "GitLens",
      definition = "GitLens is a VS Code extension that displays Git history alongside source code, including the commit that last changed a line.",
    },
  },

  concepts = {
    devshell = {
      id = "CONCEPT@TOPIC:devshell//devshell",
      key = "devshell",
      kind = "concept",
      title = "Nix devShell",
      aliases = ["development shell"],
      question = "Which copy of a tool does the lab use?",
      definition = m%"
        A devShell gives a project a set of tools and environment variables.
        The lab defines them in `flake.nix`.
        Running `nix develop` starts a new [shell session](shell.md#shell-sessions) with those settings.
        It can change which program runs when you type a name like `uv`, the Python project manager.
      "%,
      target = "compare-command-lookup",
      footer = false,
    },
  },

  article =
    concepts.devshell
    & {
      sections = [
        {
          title = "Compare command lookup",
          introduction = m%"
          In the **VM**, open a fresh terminal in the observability lab checkout beside `flake.nix`.
          Before entering the devShell, predict whether the VM already has `uv`.
          Run these three lines in order.

          ```sh
          command -v uv || echo "uv not found"
          nix develop --command bash -c 'command -v uv || echo "uv not found"'
          command -v uv || echo "uv not found"
          ```

          The middle line asks Nix to run one lookup in Bash inside the devShell and then return.
          The other two lines run in your original shell.
          If Nix reports an error, the middle lookup may never have run.
          Resolve that setup error first.
        "%,
          examples = [
            {
              body = m%"
          On a machine with a user-installed copy, the paths might look like this (shortened).

          ```text
          /home/student/.local/bin/uv
          /nix/store/…-uv-…/bin/uv
          /home/student/.local/bin/uv
          ```

          The middle lookup found the lab copy earlier on [PATH](shell.md#path).
          The last lookup shows that the original shell still selects the user copy.
        "%
            }
          ],
          body = m%"
          The course VM already includes `uv`, so finding it outside the devShell is normal.
          If all three paths match, you have no evidence that the selected executable changed.
          Other environment settings can still differ.
        "%,
        },
        {
          title = "Missing command",
          body = m%"
          If only the middle lookup finds `uv`, run `nix develop` in the lab directory.
          Wait for the prompt, then run `command -v uv` again in that terminal.
          Continue the lab there once it prints a path.
          If the middle lookup also says `uv not found`, check that you opened the correct VM and the lab directory whose flake supplies `uv`.
          Repeat the comparison there before installing anything.
        "%,
        },
        {
          title = "Different versions",
          body = m%"
          In the interactive devShell, run `command -v uv` and `uv --version`.
          Compare the path with the middle result and the version with the lab requirement.
          Shell startup files can put a personal installation first even after Nix starts Bash.
          If the versions disagree, show the TA the paths and versions before changing your shell settings.

          [Back to symptoms](README.md#symptoms)
        "%,
        },
        tools.vs_code,
        tools.nix,
        tools.nickel,
        tools.direnv,
        tools.pnpm,
        tools.gitlens,
      ],
    },
}
