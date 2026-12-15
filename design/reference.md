# Course reference and early troubleshooting

Introduce users and permissions in the lecture for the first lab that needs them.
Make troubleshooting available before the first setup task.
Looking up a topic early carries no expectation of mastering it before instruction.

## Proposed reference structure

Use two routes into the same material.
Link lab steps directly to relevant sections and give students a searchable symptom index for unexpected failures.
A concept page should explain the idea, connect it to adjacent concepts, give an observable example and link back to relevant symptoms.

The previous [devShell page](../external/inno-se-toolkit/se-toolkit-lab-8/wiki/nix-devshell.md) links tools, environment variables, shell sessions and development environments.
The [SSH page](../external/inno-se-toolkit/se-toolkit-lab-4/wiki/ssh.md#permission-denied-publickey) indexes errors by their actual messages.
Reuse these patterns.
Check any copied commands against this year's supported environments.

## Navigation requirement and delivery proposal

Students should be able to open the relevant explanation from a lab step and resume at that step without losing their place.
Setup help must be available while the development environment is still broken.

Proposed baseline for a pilot — maintain common concepts once in the course repository.
When preparing a lab release, export a pinned copy of the Markdown and its assets into the lab's tracked `wiki/` directory.
Record the source revision and check relative links, headings and images in the released tree.
Keep lab-specific paths, startup commands and expected results in the lab.
Fix shared material at the source and refresh only the affected lab snapshots.
This costs repository space and a release step, while preserving independent updates and local navigation after a normal clone.

Give the same novice two tasks in a fresh checkout before starting any services.

1. Follow a link from a lab step to the exact devShell section, open a related concept and return to the original instruction.
2. Find help for `Permission denied (publickey)` starting only with the error message.

Observe lost positions, time searching and requests for help.
If navigation or search causes difficulty, compare a locally served site rendering both lab and wiki with the same tasks.
Retain a direct Markdown route to setup help.

## Example day-one index

| Symptom | First observation | Follow-up |
| --- | --- | --- |
| `pnpm: command not found` | Check the host and working directory, then run `command -v pnpm` before and after entering the supplied devShell. | If it appears only inside the shell, explain how the shell finds executables through PATH. |
| SSH reports `Permission denied (publickey)` | Check the target host, remote username and selected identity against the VM instructions. | Follow the SSH authentication guide. File permissions on the destination directory are checked only after login. |
| A local command cannot write a file | Run `whoami`, `pwd` and `ls -ld .` in the affected directory. Inspect the file itself if it exists. | Compare the acting identity with ownership and permissions. A service may run as a different user. |

If unresolved, give the TA the command, host, directory, relevant error and checks already attempted.
Keep secrets and private keys out of screenshots and shared output.

## Later lesson on users and permissions

When the first relevant failure occurs, explain user and group identity, file ownership, permissions, process identity and the effect of elevated privileges.
Use a failed write to a supplied lab directory.
Ask students to identify the process user, compare it with the directory permissions and predict which change would allow the intended write.
Verify the repair under the original identity.
For an individual quiz, give a case where the student can write but a service cannot and ask which identity and directory evidence would explain the difference.
