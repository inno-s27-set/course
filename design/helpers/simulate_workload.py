"""Simulate one TA serving a queue of hypothetical lab requests."""
import argparse
from dataclasses import dataclass
import tomllib

from plans import HELPERS, ROUTINE, load_plans

STUDY = HELPERS.parent / "studies" / "ta-workload"


@dataclass(frozen=True)
class Request:
    kind: str
    arrival: int
    duration: int
    start: int | None


def simulate(arrivals, *, start, stop, help_minutes, check_minutes, leave_minutes):
    durations = dict(help=help_minutes, due=check_minutes, optional=check_minutes, leave=leave_minutes)
    priority = dict(help=0, due=0, leave=1, optional=2)
    pending = [(priority[k], t, k) for k, times in arrivals.items() for t in times]
    results = []
    now = start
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


def historical():
    config = tomllib.loads((STUDY / "historical/debugging-gym.toml").read_text())
    scenarios = config.pop("scenarios")
    variants = config.pop("variants")
    for name, arrivals in scenarios.items():
        report(name, arrivals, **config)
    for name, variant in variants.items():
        arrivals = scenarios[variant["base"]]
        changes = {k: variant[k] for k in arrivals if k in variant}
        options = {k: variant.get(k, v) for k, v in config.items()}
        report(name, arrivals | changes, **options)


def schedule(plan, briefing, closing):
    lab = plan.get("lab", {})
    if not lab.get("routine"):
        raise ValueError("requires the shared lab routine")
    activities = plan.get("activities", [])
    eligible = {c["checkpoint"] for c in plan.get("checks", []) if "checkpoint" in c}
    if not activities or not eligible:
        raise ValueError("needs timed activities with practical checkpoints")
    quiz, setup, review, recovery = (minutes for minutes, _ in ROUTINE)
    elapsed = quiz + setup
    checkpoints = {}
    for step in activities:
        elapsed += step["minutes"]
        if step["id"] in eligible:
            checkpoints[step["id"]] = elapsed
    if checkpoints.keys() != eligible:
        raise ValueError("unknown checkpoint activity")
    if elapsed + review + recovery != lab["minutes"]:
        raise ValueError("activity times disagree with the lab budget")
    return dict(support=quiz + briefing, first=min(checkpoints.values()),
                last=max(checkpoints.values()), peer_review_end=elapsed + review,
                stop=lab["minutes"] - closing)


def requests(events, *sources):
    arrivals = {kind: [] for kind in ("help", "due", "optional", "leave")}
    for source in sources:
        for event, groups in source.items():
            for kind, offsets in groups.items():
                arrivals[kind].extend(events[event] + offset for offset in offsets)
    return arrivals


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--historical", action="store_true", help="replay Debugging Gym")
    mode.add_argument("--plan", metavar="PLAN-NNN")
    mode.add_argument("--all", action="store_true", help="review every teaching plan")
    args = parser.parse_args()
    if args.historical:
        historical()
        return
    plans = {p["id"]: p for p in load_plans().values()}
    if args.plan and args.plan not in plans:
        parser.error(f"unknown plan {args.plan}")
    config = tomllib.loads((STUDY / "scenarios.toml").read_text())
    scenarios = config.pop("scenarios")
    common = config.pop("common")
    briefing, closing = config.pop("briefing"), config.pop("closing")
    for ident in ([args.plan] if args.plan else plans):
        try:
            events = schedule(plans[ident], briefing, closing)
        except ValueError as exc:
            if args.plan:
                parser.error(f"{ident}: {exc}")
            print(f"{ident}: skipped, {exc}")
            continue
        print(f"{ident} (hypothetical): support {events['support']}–{events['stop']}, "
              f"first and last checkpoints {events['first']}, {events['last']}")
        for name, scenario in scenarios.items():
            report(name, requests(events, common, scenario), start=events["support"],
                   stop=events["stop"], **config)


if __name__ == "__main__":
    main()
