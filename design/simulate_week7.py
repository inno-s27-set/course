"""Paper exercise for one TA. Times are minutes from the start of week 7."""
from dataclasses import dataclass

# Each tuple lists request times, one per student in that category.
# The first two priority requests in the last two scenarios are overdue.
SCENARIOS = {
    "Normal": {
        "help": (22, 30, 42, 58, 72, 90, 110, 132),
        "due": (78, 81, 86, 92, 105, 124, 130),
        "optional": (84, 128),
        "leave": (144, 148, 152, 155, 158, 160, 161, 163),
    },
    "Busy": {
        "help": (22, 25, 39, 40, 40, 40, 41, 41, 42, 76, 78, 79, 80, 81, 82, 113, 125, 136),
        "due": (80, 81, 82, 85, 88, 100, 124, 128, 133),
        "optional": (83, 129),
        "leave": (151, 155, 158, 159, 160, 161, 162, 163),
    },
    "Late rush": {
        "help": (22, 30, 42, 58, 72, 90, 110, 132, 143, 148),
        "due": (130, 135, 140, 143, 146, 148, 150, 152, 154),
        "optional": (156, 157),
        "leave": (160,) * 14,
    },
}


@dataclass(frozen=True)
class Request:
    kind: str
    arrival: int
    duration: int
    start: int | None


def simulate(arrivals, *, leave_minutes=1, check_minutes=3, stop=170):
    durations = dict(help=5, due=check_minutes, optional=check_minutes, leave=leave_minutes)
    priority = dict(help=0, due=0, leave=1, optional=2)
    pending = [(priority[k], t, k) for k, times in arrivals.items() for t in times]
    results = []
    now = 20
    while pending:
        now = max(now, min(t for _, t, _ in pending))
        job = min(job for job in pending if job[1] <= now)
        pending.remove(job)
        _, t, kind = job
        duration = durations[kind]
        if now + duration > stop:
            results.append(Request(kind, t, duration, None))
        else:
            results.append(Request(kind, t, duration, now))
            now += duration
    return results


def report(name, arrivals, **options):
    jobs = simulate(arrivals, **options)
    used = sum(j.duration for j in jobs if j.start is not None)
    print(f"{name}: {used} TA minutes used, {sum(j.duration for j in jobs)} requested")
    for kind in ("help", "due", "optional", "leave"):
        group = [j for j in jobs if j.kind == kind]
        waits = [j.start - j.arrival for j in group if j.start is not None]
        print(f"  {kind}: {len(waits)}/{len(group)} served, max wait {max(waits, default='—')}")


if __name__ == "__main__":
    for name, times in SCENARIOS.items():
        report(name, times)
    rush = SCENARIOS["Late rush"]
    earlier = dict(rush, due=(80, 82, 84, 86, 88, 90, 150, 152, 154))
    report("Six earlier checks", earlier)
    report("Two-minute departure reviews", rush, leave_minutes=2)
    report("Four-minute checks", rush, check_minutes=4)
    report("Five more minutes for individual requests", rush, stop=175)
    report("Six earlier checks and two-minute reviews", earlier, leave_minutes=2)
