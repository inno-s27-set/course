# Lecture Polls labs

Students fork the published repository for each lab.
A regular course clone needs no instructor credentials.
Git skips the private baseline during a recursive clone or a default submodule update.

## Instructor checkout

With read access to [lab-base](https://github.com/inno-s27-set/lab-base), run these commands from the course root after cloning or changing course revisions.

```sh
git submodule update --init --checkout -- labs/base
git submodule status -- labs/base
```

The explicit `--checkout` overrides `update = none` and checks out the recorded commit with a detached HEAD.
A leading space in the status output confirms the pin.
A `+` means the checkout differs from the course revision.

Keep [lab branches](../design/delivery/lab-lifecycle.md#prepare-and-publish-a-lab) in local worktrees under `labs/variants/` and clones of student releases under `labs/published/`.
Git ignores both directories in the course repository.
