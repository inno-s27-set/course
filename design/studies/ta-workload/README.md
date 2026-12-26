# TA workload

How many students can one TA visit before the lab closes if six required checks move to the first checkpoint?
Run the [simulator](../../helpers/simulate_workload.py) from the repository root with the course’s uv environment.

```sh
uv run python design/helpers/simulate_workload.py --plan PLAN-07
uv run python design/helpers/simulate_workload.py --all
```

The helper reads the [teaching plans](../../plans/README.md) and the shared lab routine.
It adds activity times after the quiz and setup, counting each activity once.
The first and last checkpoints occur when the earliest and latest exercises with questions finish.
All questions in an exercise share one visit opportunity and add no minutes.
The comparison skips plans without the shared routine or timed checkpoints and explains each omission.

## Change the assumptions

Edit [scenarios.ncl](scenarios.ncl) to change the hypothetical demand for 25 students.
The two scenarios use the same help requests, optional checks and departure reviews.
Only the timing of required checks changes.
Each array entry represents one arrival in minutes after the named event.

| Event             | When it occurs                           |
| ----------------- | ---------------------------------------- |
| `support`         | After the quiz and TA briefing           |
| `first`, `last`   | At the first or last checkpoint          |
| `peer-review-end` | After the investigations and peer review |

Applying the same offsets to other plans lets you compare schedules under the same assumptions.
Actual student demand and progress may differ.

The TA finishes each visit before taking another.
Help and required checks take priority in arrival order, with required checks winning ties.
Departure reviews come next, then optional checks.
A visit that would overlap the closing block stays unserved, and a shorter visit may still fit.
The output gives minutes used and requested, counts served and the longest wait among served students.
Use these estimates to plan observations.
They cannot establish staffing adequacy.
