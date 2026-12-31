# Week 1 setup and recovery

You can start setup on your own laptop during Lab 1 or try the checks below before class.
If a step fails, [record the first problem](#what-to-bring-if-blocked) and come to the lab for help.
The before-class checks work even if the lab repository is still closed.

## Before class

1. **Choose your environment.**
   The lab instructions assume Linux or macOS.
   On Windows, the course recommends native Linux with dual boot, but you can use WSL.
   In WSL, run the checks in a Linux terminal and keep your checkout in the Linux filesystem, for example under `~/projects`.
2. **Check access.**
   Sign in to GitHub with the account you’ll use for your fork.
   Check that you can open SET in Moodle for [course materials](README.md#find-my-week).
3. **Check your tools.**
   Open a text file in your editor.
   In a terminal, run each command separately.

   ```sh
   git --version
   nix --version
   docker version
   ```

   Git and Nix should each print a version.
   For Docker, look for both **Client** and **Server** versions.
   If the command is missing, check the installation for your platform.
   If only the client responds, check that Docker is running and that your account can reach the service.
   Retry the failed command.

## In class

Start with the checks above or resume at your first unfinished step.
Use the published lab README for the exact commands and expected results.

1. Fork the released repository, clone your fork and open the checkout in a terminal.
   Run `git remote -v` and check locally that `origin` points to your fork.
2. Enter the supplied [development shell](../wiki/devshell.md) with `nix develop` beside `flake.nix`.
   Check a tool named by the lab, for example `command -v uv` if the shell supplies `uv`.
   Expect an executable path.
   If it works in only one terminal, [compare command lookup](../wiki/devshell.md#compare-command-lookup) in the two shells using your local checkout.
   The wiki example uses a VM.
3. Follow the lab’s dependency installation steps and run its local check.
   If the tool runs but a library is missing, revisit the dependency step.
   Compare the result with the README’s expected output.
4. Open a fresh terminal, return to the checkout, re-enter the shell and repeat the local check.
   A passing GitHub build or a working partner’s laptop cannot verify your own setup.

Use the [university VM](../wiki/ssh.md) for staging when a lab asks for it.
You can check local readiness without VM access.

## What to bring if blocked

Check the [wiki by symptom](../wiki/README.md#symptoms).
Tell a TA your platform, the first failing step, the command with sensitive arguments removed, what you expected and what happened.
Share only a short, sanitized error.
Leave out passwords, tokens, private keys, private logs and full terminal captures.

> On WSL, `docker version` prints the client version but cannot connect to the server.
> I expected both versions and got the same error after starting Docker.

[Student handbook](README.md) · [Setup FAQ](faq.md#setup)
