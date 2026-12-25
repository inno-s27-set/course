{
  id = "TOPIC:patches",
  concepts = {
    working_tree = {
      id = "CONCEPT@TOPIC:patches//working_tree",
      key = "working_tree",
      kind = "concept",
      title = "Working tree",
      definition = m%"
        The working tree contains the files you edit in a Git checkout.
        Run `git rev-parse HEAD` there to record the current commit.
        Run `git status --short` to see staged, unstaged and untracked changes.
        An empty listing leaves ignored files such as local settings unchecked.
        Record the original commit before making disposable copies.
        A directory copied without Git metadata has no independent commit history.
      "%,
    },
    unified_diff = {
      id = "CONCEPT@TOPIC:patches//unified_diff",
      key = "unified_diff",
      kind = "concept",
      title = "Unified diff",
      definition = m%"
        A unified diff describes edits in groups called hunks.
        The first two lines identify the old and new paths.
        The hunk header gives the old and new line ranges.
        A space marks unchanged context, a minus marks a removal and a plus marks an addition.

        ```diff
        --- a/label.txt
        +++ b/label.txt
        @@ -1,2 +1,2 @@
         Delivery
        -Standrad
        +Standard
        ```

        Read the paths and every hunk before applying a change.
        Check that the copy contains the expected old lines.
      "%,
    },
    patch = {
      id = "CONCEPT@TOPIC:patches//patch",
      key = "patch",
      kind = "concept",
      title = "Applying a patch with GNU patch",
      definition = m%"
        On a Linux host with GNU patch, start in an empty disposable directory.
        Save the diff above as `label.patch` with a final newline.
        Keep the leading space before the context line.

        ```sh
        printf 'Delivery\nStandrad\n' > label.txt
        patch --dry-run -p1 < label.patch
        ```

        The [shell](shell.md) sends the file to the command’s standard input.
        The option `-p1` strips one path component so `a/label.txt` maps to `label.txt`.
        If the preview succeeds without offsets or fuzz, apply it once and inspect the file.

        ```sh
        patch -p1 < label.patch
        cat label.txt
        ```

        Expect the second line to read `Standard`.
        A reversed patch warning can mean the change is already present.
        Decline reversal and check the file.
        For a missing file, check the current directory and path prefix.
        A rejected hunk can leave other edits applied.
        Inspect any `.rej` file and retry from a fresh copy of the intended base.
        Rebuild and [verify the running version](integration.md) before testing.
      "%,
    },
  },
  article = {
    title = "Inspecting and applying source changes",
    sections = [
      concepts.working_tree,
      concepts.unified_diff,
      concepts.patch,
    ],
  },
}
