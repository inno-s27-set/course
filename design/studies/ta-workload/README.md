# TA workload

How many students can one TA visit before the lab closes if six required checks move to the first checkpoint?
Run the [simulator](../../helpers/simulate_workload.py) from the repository root with Python 3.11 or later.

```sh
python3 design/helpers/simulate_workload.py --plan PLAN-007
python3 design/helpers/simulate_workload.py --all
```

The helper reads the [teaching plans](../../plans/README.md) and the shared lab routine.
It adds activity times after the quiz and setup, counting each activity once.
The first and last checkpoints are the completion times of the earliest and latest activities referenced by a check's `checkpoint`.
The comparison skips plans without the shared routine or timed checkpoints and explains each omission.

## Change the assumptions

Edit [scenarios.toml](scenarios.toml) to change the hypothetical demand for 25 students.
The two scenarios use the same help requests, optional checks and departure reviews.
Only the timing of required checks changes.
Each array entry represents one arrival in minutes after the named event.

| Event | When it occurs |
| --- | --- |
| `support` | After the quiz and TA briefing |
| `first`, `last` | At the first or last eligible checkpoint |
| `peer_review_end` | After the investigations and peer review |

The offsets adapt the [Debugging Gym late rush](historical/debugging-gym.md) to the current Week 7 schedule.
Applying them to other plans lets you compare schedules under the same assumptions.
Actual student demand and progress may differ.

The TA finishes each visit before taking another.
Help and required checks take priority in arrival order, with required checks winning ties.
Departure reviews come next, then optional checks.
A visit that would overlap the closing block stays unserved, and a shorter visit may still fit.
The output gives minutes used and requested, counts served and the longest wait among served students.
Use these estimates to plan observations. They cannot establish staffing adequacy.

## Reproduce the historical study

Run `python3 design/helpers/simulate_workload.py --historical` to replay the [original scenarios and sensitivity checks](historical/debugging-gym.md).
Their [fixed inputs](historical/debugging-gym.toml) use elapsed minutes from the original lab start and remain independent of teaching plan edits.
