# Lecture Polls labs

Students fork the published repository for each lab.
A regular course clone needs no instructor credentials.
Git skips the private Week 7 checkout during a recursive clone or a default submodule update.

## Repository names

Use the two-digit week number in each [repository name](../design/delivery/lab-lifecycle.md#repository-isolation).

| Role | Week 7 |
| --- | --- |
| Private instructor repository | `inno-s27-set/lab-07` |
| Published repository | `inno-s27-set/inno-s27-set-lab-07` |
| Student fork | `<username>/inno-s27-set-lab-07` |

## Instructor checkout

With read access to [lab-07](https://github.com/inno-s27-set/lab-07), run these commands from the course root after cloning or changing course revisions.

```sh
git submodule update --init --checkout -- labs/lab-07
git submodule status -- labs/lab-07
```

The explicit `--checkout` overrides `update = none` and checks out the recorded commit with a detached HEAD.
A leading space in the status output confirms the pin.
A `+` means the checkout differs from the course revision.

Keep other [independent lab repositories](../design/delivery/lab-lifecycle.md#prepare-and-publish-a-lab) in local clones under `labs/variants/` and clones of student releases under `labs/published/`.
Git ignores both directories in the course repository.

## Shared corrections

From the course root, set `source_lab` to the clone where the correction originated, `old` and `new` to its tested commits and `lab` to a clean clone under `labs/variants/`.
Choose a requirement shared by both labs from the [Lecture Polls index](lab-07/docs/functional-requirements/README.md).
Confirm that the same file describes the same behavior in both revisions of the source lab and in the target lab.
For example, to share a correction to voting, inspect the patch and check that it applies cleanly.

```sh
record=docs/functional-requirements/fr/FR-003.md
patch=$(mktemp)
git -C "$source_lab" diff "$old" "$new" -- "$record" > "$patch"
cat "$patch"
git -C "$lab" status --short
git -C "$lab" apply --check "$patch"
```

If the checkout is clean and the change belongs in this lab, run the following commands.

```sh
git -C "$lab" apply "$patch"
git -C "$source_lab" show "$new:$record" | diff -u - "$lab/$record"
```

Review any remaining differences for lab-specific behavior.
Check links from the copied record and update the target lab’s requirements index if its entry changed.
Run the lab checks before updating its recorded revisions.
