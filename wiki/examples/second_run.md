<!--
This file is generated. Do not edit it directly.
Edit wiki/examples/second_run.ncl or its imports instead.
Regenerate with build.py.
-->

# A thumbnail job succeeds on its second run

A fictional photo service must generate a thumbnail on the first request for a new album.
The first job reports a missing output directory.
After a worker restart, the same command succeeds.
Did restarting fix the worker?

## Separate restart from stored state

Keep the image, user and source photo fixed.
Use disposable album directories on a mounted volume.
If a restart is necessary, a retry in the same worker should fail.
If a failed job leaves a directory that makes the retry succeed, the directory should appear after failure and a retry should work without restarting.

Start with a fresh album.
The first job fails and leaves an empty output directory.
A retry under the same worker PID produces the thumbnail.
The restart was unnecessary, but other state could have changed too.

## Test the directory alone

Start each trial in a fresh worker on the same build with a new copy of the original album.
For the second trial create only the empty output directory with the worker’s usual permissions.

| Trial | Directory before first request | First result      | Directory afterwards |
| ----- | ------------------------------ | ----------------- | -------------------- |
| A     | Absent                         | Missing directory | Empty                |
| B     | Empty                          | Success           | Contains thumbnail   |
| C     | Absent                         | Missing directory | Empty                |

The failure returns when the original fixture is restored.
A mounted directory survives worker replacement, so a restart alone does not recreate trial A.
The result supports a dependency on directory existence.
Inspect the order of creation and writing before blaming a particular line of code.

Topics · [Designing a controlled comparison](../experiments.md) · [Where containers store data](../containers/storage.md)

Terms · [Baseline](../experiments.md#baseline) · [State left by one run can change the next result](../experiments.md#isolate_runs) · [Named volume](../containers/storage.md#named_volume)

[All worked examples](README.md)
