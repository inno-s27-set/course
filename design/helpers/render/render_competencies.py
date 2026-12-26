"""Build the offline SET review with Python 3.11+."""
if not __package__:
    import _bootstrap

import argparse
from html import escape
import re
import sqlite3

from render.render_competency_records import generate as competency_records
from format_views import format_page
from render.render_scope import render_pilot
from plans import ACTIVITY_ID, OPERATION_ID, SLUG, check_levels, competency_page, grouped_targets, target_parts
from plans import CURRICULUM, HELPERS, export_nickel, generated_notice, load_plans, outcome_ref, scheduled, validate


# Drafts without a local key use the plan ID. Other items use course references.
REVIEW_ID = re.compile(
    rf"(?:PLAN-[0-9]{{2}}|OUT@PLAN-[0-9]{{2}}//{SLUG.pattern}"
    rf"|CHECK@LAB-[0-9]{{2}}//EX-[0-9]{{2}}//{SLUG.pattern}"
    rf"|EX@LAB-[0-9]{{2}}//EX-[0-9]{{2}}(?://{SLUG.pattern})?"
    rf"|{ACTIVITY_ID.pattern}|{OPERATION_ID.pattern})"
)


def load_competencies(curriculum=CURRICULUM):
    return export_nickel(curriculum / "competencies.ncl")


def model(plans, pilot, data):
    validate(plans)
    render_pilot(pilot)
    targets = data["targets"]
    if targets.keys() != {k for k, w in plans.items() if "check" in w}:
        raise ValueError("Each scheduled problem needs one exit target")
    for key, plan in plans.items():
        if "checks" not in plan:
            continue
        profiles = data["pilot"] if key == pilot["key"] else data.get("checks", {}).get(key, {})
        if profiles.keys() != {c["id"] for c in plan["checks"]}:
            raise ValueError(f"Classify every check in {key} exactly once")
        for ident, (status, evidence) in profiles.items():
            if status not in {"Agreed", "Proposed"} or evidence not in {
                "Sample", "Result", "Completeness", "Practice", "Quiz"
            }:
                raise ValueError(f"Invalid pilot evidence for {ident}")
    db = sqlite3.connect(":memory:")
    db.row_factory = sqlite3.Row
    try:
        populate(db, plans, pilot, data, targets)
    except Exception:
        db.close()
        raise
    return db


def populate(db, plans, pilot, data, targets):
    db.executescript("""
        PRAGMA foreign_keys = ON;
        CREATE TABLE session(week INTEGER PRIMARY KEY, lab_minutes INTEGER);
        CREATE TABLE item(
            id TEXT PRIMARY KEY, week INTEGER, kind TEXT, title TEXT, body TEXT,
            level TEXT, minutes INTEGER, status TEXT, evidence TEXT,
            CHECK(status IN ('Agreed','Proposed','')),
            CHECK(evidence IN ('Practice','Sample','Result','Completeness','Quiz',
                               'Required minimum','Rubric','')));
        CREATE TABLE link(
            src TEXT REFERENCES item, relation TEXT, dst TEXT REFERENCES item,
            PRIMARY KEY(src,relation,dst));
        CREATE TABLE cmp(id TEXT PRIMARY KEY, title TEXT, gap TEXT,
                         performance TEXT);
        CREATE TABLE progression(
            cmp TEXT REFERENCES cmp, plan TEXT REFERENCES item, stage TEXT,
            detail TEXT, source TEXT REFERENCES item);
        CREATE TABLE mapping(
            cmp TEXT REFERENCES cmp, item TEXT REFERENCES item, PRIMARY KEY(cmp,item));
        CREATE VIEW coverage AS
          SELECT o.id, o.week, count(DISTINCT a.id) activities,
                 count(DISTINCT coalesce(boundary.dst, c.id)) checks,
                 count(DISTINCT CASE WHEN c.status='Agreed' AND
                   c.evidence='Required minimum' THEN c.id END) minima
          FROM item o LEFT JOIN link l ON l.src=o.id
          LEFT JOIN item a ON a.id=l.dst AND l.relation='practice'
          LEFT JOIN item c ON c.id=l.dst AND l.relation='check'
          LEFT JOIN link boundary ON boundary.src=c.id AND boundary.relation='checkpoint'
          WHERE o.kind IN ('Competency','Outcome') GROUP BY o.id;
    """)
    links = []

    def pilot_ref(local):
        return outcome_ref(pilot["id"], local)

    def add(key, kind, title, *paragraphs, level="", minutes=0, status="", evidence=""):
        if not REVIEW_ID.fullmatch(key) or not all(
                s.strip() for s in (title, *paragraphs)):
            raise ValueError(f"Invalid ID or blank content in {key}")
        db.execute("INSERT INTO item VALUES(?,?,?,?,?,?,?,?,?)",
                   (key, number, kind, title, "\n".join(paragraphs), level,
                    minutes, status, evidence))

    def connect(key, relation, refs):
        links.extend((key, relation, ref) for ref in refs)

    assessed = {}

    def add_check(c, plan, classification):
        status, evidence = classification
        if "checkpoint" in c:
            connect(c["id"], "checkpoint", [c["checkpoint"]])
        assessed[c["id"]] = c.get("assesses", [])
        limits = " · ".join(filter(None, [c.get("guidance"), c["limit"]]))
        add(c["id"], "Check", c["kind"], c["evidence"], limits, check_levels(c, plan["outcomes"]),
            status=status, evidence=evidence)

    profiles = data["profiles"]
    for key, plan in plans.items():
        number = plan["week"]
        db.execute("INSERT INTO session VALUES(?,?)", (number, plan.get("lab", {}).get("minutes")))
        if key not in targets:
            add(key, "Draft", plan["title"], plan.get("question") or plan["problem"]["observed"])
            continue
        t = targets[key]
        focus = (plan.get("lecture") or plan["lab"])["focus"]
        add(key, "Competency", t["name"], t["task"], t["why"],
            "SWP 2026 · " + t["source"], plan["title"], "Session focus · " + focus,
            profiles.get(key, profiles["routine"]),
            "Success · " + plan["check"], plan["limit"], "Gap · " + t["gap"],
            level=plan["level"])
        connect(key, "requires", plan["requires"])
        if plan.get("activities"):
            for ref, exercise in plan["exercises"].items():
                if exercise.get("checkpoint") and exercise.get("activities"):
                    add(ref, "Exercise", exercise["title"], "Questions follow the final operation.")
                if not exercise.get("activities"):
                    add(ref, "Activity", exercise["title"], minutes=exercise["minutes"])
                    connect(key, "practice", [ref])
        if key != pilot["key"]:
            if plan.get("activities"):
                for step in plan["activities"]:
                    if step.get("actor") == "staff":
                        continue
                    aid = step["id"] if "exercise" in step else f"{key}-{step['id']}"
                    add(aid, "Activity", step["task"], minutes=step["minutes"])
                    connect(key, "practice", [aid])
            else:
                for i, (minutes, task) in enumerate(plan["lab"]["tasks"], 1):
                    aid = f"{key}-{i}"
                    add(aid, "Activity", task, minutes=minutes)
                    connect(key, "practice", [aid])
            for c in plan.get("checks", []):
                add_check(c, plan, data["checks"][key][c["id"]])
                connect(key, "check", [c["id"]])
        if key == "access":
            add("debug-visit", "Check", "Formative debugger visit · labs 5–6",
                "After guided practice, each student chooses a breakpoint for a changed request, "
                "runs to it, shows the TA a relevant value and the caller, predicts the response "
                "and resumes to check it.",
                "Record which decisions the TA supplied. Guided work counts only for participation. "
                "The visit earns no points and has no proficiency minimum.",
                status="Proposed", evidence="Sample")
            for session in ("access", "handler"):
                connect(session, "check", ["debug-visit"])
        if plan["lab"].get("routine"):
            early = number <= 5
            period = "2–5" if early else "6–9"
            prompt = ("Find the running service or identify the checkout and show how you verified it."
                      if early else "Repeat a request and match a parameter, record or log entry.")
            add(f"{key}-sample", "Check", f"Practical participation · weeks {period}", prompt,
                "One demonstration in this period is mandatory. This week is one option. "
                "Guidance and incorrect answers count for participation.",
                status="Agreed", evidence="Sample")
            connect(key, "check", [f"{key}-sample"])
        if key not in ("workshop", "defense"):
            cid = f"{key}-criterion"
            add(cid, "Check", "Candidate individual check", plan["check"],
                "No separate pass threshold for this performance.",
                status="Proposed", evidence="Practice")
            connect(key, "check", [cid])
        if key == pilot["key"]:
            for o in pilot["outcomes"]:
                oid = pilot_ref(o["id"])
                add(oid, "Outcome", o["action"], profiles["routine"], pilot["materials"],
                    "Success · " + o["criterion"], o["limit"], level=o["level"])
                connect(oid, "requires", [pilot_ref(ref) for ref in o["requires"]] or plan["requires"])
                connect(oid, "develops", [key, *data["extra-competencies"].get(oid, [])])
            for a in pilot["activities"]:
                staff = a.get("actor") == "staff"
                add(a["id"], "Demonstration" if staff else "Activity", a["task"],
                    "Guidance · " + a["support"], minutes=a["minutes"])
                if staff:
                    continue
                connect(key, "practice", [a["id"]])
                for oid in a["outcomes"]:
                    connect(pilot_ref(oid), "practice", [a["id"]])
            for c in pilot["checks"]:
                add_check(c, plan, data["pilot"][c["id"]])
                for oid in c["outcomes"]:
                    connect(pilot_ref(oid), "check", [c["id"]])

    if not data["extra-competencies"].keys() <= {pilot_ref(o["id"]) for o in pilot["outcomes"]}:
        raise ValueError("Unknown pilot outcome")
    for key, refs in data["extra-competencies"].items():
        if not set(refs) <= targets.keys():
            raise ValueError(f"Unknown competency for {key}")
    for c in data["final"]:
        if c["target"] not in ("workshop", "defense"):
            raise ValueError("Final criteria must reference the investigation or defense")
        number = plans[c["target"]]["week"]
        add(c["id"], "Check", c["title"], c["criterion"],
            status="Proposed", evidence="Rubric")
        connect(c["target"], "check", [c["id"]])
    db.executemany("INSERT INTO link VALUES(?,?,?)", links)
    records = competency_records(check=True)
    if data["gaps"].keys() != records.keys():
        raise ValueError("Describe the evidence gap for every CMP record")
    for ref in sorted(records):
        record = records[ref]
        title = f"{ref} · {record['title']}"
        gap = data["gaps"][ref]
        if not gap.strip():
            raise ValueError(f"Missing gap for {ref}")
        db.execute("INSERT INTO cmp VALUES(?,?,?,?)",
                   (ref, title, gap, record["description"]))

    def map_item(key, refs):
        if not isinstance(refs, list) or not refs or len(set(refs)) != len(refs):
            raise ValueError(f"Expected distinct CMP references for {key}")
        for ref in refs:
            if ref not in records:
                raise ValueError(f"Invalid CMP reference for {key}: {ref}")
            db.execute("INSERT INTO mapping VALUES(?,?)", (ref, key))

    for key, target in targets.items():
        map_item(key, target["practice"])
    for outcome in pilot["outcomes"]:
        map_item(pilot_ref(outcome["id"]), list(grouped_targets(outcome)))
    checks = {row[0] for row in db.execute("SELECT id FROM item WHERE kind='Check'")}
    if data["check-targets"].keys() != checks:
        raise ValueError("Map every check to CMP records exactly once")
    for key, refs in data["check-targets"].items():
        owners = {target_parts(level)[0] for level in assessed.get(key, [])}
        map_item(key, refs + sorted(owners.difference(refs)))

    add_progression(db, plans, data, assessed)


def add_progression(db, plans, data, assessed):
    def add(ref, key, stage, detail, source=None):
        db.execute("INSERT INTO progression VALUES(?,?,?,?,?)",
                   (ref, key, stage, detail, source))

    reviews = data.get("progression", {})
    if reviews.keys() - plans.keys():
        raise ValueError("Unknown progression plan")
    guidance = {}
    for key, plan in plans.items():
        practice = set(data["targets"].get(key, {}).get("practice", []))
        reviewed = set()
        for stage, refs, detail in reviews.get(key, []):
            if stage not in {"Modelling", "Guided practice", "Independent attempt",
                             "Independent assessment", "Assumed", "Unknown support"} or not (
                    refs and set(refs) <= practice and detail.strip()):
                raise ValueError(f"Invalid progression decision in {key}")
            for ref in refs:
                add(ref, key, stage, detail)
                reviewed.add(ref)
        for ref in sorted(practice - reviewed):
            add(ref, key, "Unknown support", "Decision ownership has not been reviewed.")
        help_text = plan.get("help") or data["profiles"].get(key)
        if help_text:
            for ref in sorted(practice):
                add(ref, key, "Plan support", help_text)
        for outcome in plan.get("outcomes", []):
            oid = outcome["id"]
            activities = [a["id"] for a in scheduled(plan)
                          if oid in a["outcomes"] and a.get("actor") != "staff"]
            for ref, paths in grouped_targets(outcome).items():
                detail = ", ".join(paths) + " · " + (", ".join(activities) or "No mapped activity")
                add(ref, key, outcome_ref(plan["id"], oid), detail)
        for check in plan.get("checks", []):
            guidance[check["id"]] = check.get("guidance", "support unknown")

    # A shared observation has one check ID but several eligible weeks.
    # Follow the check links, including those from individual pilot outcomes.
    checks = db.execute("""
        SELECT DISTINCT m.cmp, p.id, c.id, c.status, c.evidence
        FROM mapping m JOIN item c ON c.id=m.item
        JOIN link l ON l.dst=c.id AND l.relation='check'
        JOIN item owner ON owner.id=l.src
        JOIN item p ON p.week=owner.week AND p.kind='Competency'
        ORDER BY p.week,c.rowid""")
    for ref, key, cid, status, evidence in checks:
        detail = status
        if evidence == "Sample":
            detail += " · " + guidance.get(cid, "guidance allowed")
        elif evidence == "Result":
            detail += " · Student method unobserved"
        elif evidence == "Practice":
            detail += " · " + guidance.get(cid, "support unknown")
        if cid in assessed:
            paths = [path for owner, path in map(target_parts, assessed[cid]) if owner == ref]
            detail += " · " + ("Can assess " + ", ".join(paths) if paths else "Indicator levels unresolved")
        add(ref, key, evidence, detail, cid)


RELATIONS = {
    "practice": ("Practice", "Practises"),
    "check": ("Evidence", "Checks"),
    "requires": ("Requires", "Prepares for"),
    "develops": ("Contributes to", "Pilot outcomes"),
    "checkpoint": ("At exercise end", "Exercise question"),
}


def html(db, pilot):
    def clean(s):
        return escape(re.sub(r'\[([^]]+)\]\([^)]+\)', r'\1', s))

    def anchor(r):
        return f'<a href="#{r["id"]}">{r["id"]}</a>'

    rows = list(db.execute("""
        SELECT i.*, c.activities,c.checks,c.minima FROM item i
        LEFT JOIN coverage c ON i.id=c.id ORDER BY i.week,i.rowid
    """))
    cards = []
    weeks = list(db.execute("""
        SELECT week,id FROM item WHERE kind IN ('Competency','Draft') ORDER BY week"""))
    for ref, title, gap, performance in db.execute("SELECT * FROM cmp ORDER BY id"):
        linked = list(db.execute("""
            SELECT i.* FROM mapping m JOIN item i ON i.id=m.item
            WHERE m.cmp=? ORDER BY i.week,i.rowid""", (ref,)))
        groups = {
            "Practice": {"", "Practice"},
            "Lab observation · guidance allowed": {"Sample"},
            "Automatic result": {"Result"},
            "Report completeness": {"Completeness"},
            "Quiz reasoning": {"Quiz"},
            "Individual exam pilot": {"Rubric"},
        }
        body = f'<p>{clean(performance)}</p>'
        body += '<details><summary>Progression by week</summary>'
        entries = {}
        for key, stage, detail, source in db.execute("""
                SELECT plan,stage,detail,source FROM progression WHERE cmp=? ORDER BY rowid""",
                (ref,)):
            label = escape(stage)
            if stage == "Result":
                label = "Automatic result"
            elif stage == "Practice":
                label = "Practice prompt"
            if source:
                label += f' <a href="#{source}">{source}</a>'
            entries.setdefault(key, []).append(f'<li>{label} · {clean(detail)}</li>')
        for week, key in weeks:
            path = f"../plans/plan/PLAN-{week:02}/README.md"
            body += f'\n<footer><a href="{path}">Week {week}</a>'
            if key in entries:
                body += f' · <a href="#{key}">{key}</a>'
                body += '<ul>' + ''.join(entries[key]) + '</ul>'
            else:
                body += ' · No mapping'
            body += '</footer>'
        body += '\n</details>'
        for label, types in groups.items():
            links = " ".join(anchor(i) for i in linked
                             if i["evidence"] in types and i["id"] not in ("workshop", "defense"))
            if links or label in ("Practice", "Individual exam pilot"):
                body += f'<footer>{label} · {links or "None mapped"}</footer>'
        sessions = " ".join(anchor(i) for i in linked if i["id"] in ("workshop", "defense"))
        if sessions:
            body += f'<footer>Exam sessions · {sessions}</footer>'
        agreed = {i["evidence"] for i in linked if i["status"] == "Agreed"}
        if agreed == {"Result"}:
            body += "<strong>Automatic results only among agreed checks</strong>"
        cards.append(f'''<article id="{ref}" data-kind="CMP">
            <small>Lecture Polls · target review</small>
            <h2><a href="../competencies/cmp/{competency_page(ref)}">{clean(title)}</a></h2>
            {body}<strong>Gap · {clean(gap)}</strong></article>''')
    for r in rows:
        key = r["id"]
        meta = [f'W{r["week"]}', r["kind"], key, r["level"], r["status"], r["evidence"]]
        if r["minutes"]:
            meta.append(f'{r["minutes"]} min')
        body = "".join(f'<p>{clean(p)}</p>' for p in r["body"].splitlines())
        if r["activities"] is not None:
            warning = "Partial minimum" if r["minima"] else "No individual minimum"
            if not r["activities"] or not r["checks"]:
                warning += " · Missing practice or check"
            body += f'<strong>{warning}</strong>'
        refs = db.execute("SELECT cmp AS id FROM mapping WHERE item=? ORDER BY cmp", (key,))
        links = " ".join(map(anchor, refs))
        if links:
            body += f'<footer>Targets {links}</footer>'
        for rel, labels in RELATIONS.items():
            for (src, dst), label in zip([("src", "dst"), ("dst", "src")], labels):
                refs = db.execute(f"""SELECT i.id FROM link l JOIN item i ON i.id=l.{dst}
                    WHERE l.{src}=? AND relation=? ORDER BY i.rowid""", (key, rel))
                links = " ".join(map(anchor, refs))
                if links:
                    body += f'<footer>{label} {links}</footer>'
        cards.append(f'''<article id="{key}" data-week="{r['week']}" data-kind="{r['kind']}"
            data-evidence="{r['evidence']}" data-status="{r['status']}">
            <small>{" · ".join(filter(None,meta))}</small>
            <h2>{clean(r["title"])}</h2>{body}</article>''')
    schedule = db.execute("""SELECT week,title,lab_minutes FROM item JOIN session USING(week)
        WHERE kind IN ('Competency','Draft') ORDER BY week""")
    nav = "".join(f'<button value="{week}">W{week} · {clean(title)}'
                  + (f' · {minutes} min' if minutes is not None else '') + '</button>'
                  for week, title, minutes in schedule)
    options = "".join(f'<option>{x}</option>' for x in sorted({r["evidence"] for r in rows} - {""}))
    number = db.execute("SELECT week FROM item WHERE id=?", (pilot["key"],)).fetchone()[0]
    notice = generated_notice("render_competencies.py",
                              "design/curriculum/competencies.ncl",
                              "design/plans/plan/PLAN-*/plan.ncl",
                              "design/competencies/cmp/*.ncl",
                              "design/helpers/review.template.html")
    return ((HELPERS / "review.template.html").read_text().replace("@notice@", notice)
            .replace("@schedule@", nav)
            .replace("@pilot-week@", str(number)).replace("@options@", options)
            .replace("@help@", clean(pilot["help"]))
            .replace("@cards@", "\n".join(cards)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    plans = load_plans()
    pilot = plans["count"]
    db = model(plans, pilot, load_competencies())
    path = CURRICULUM / "competencies.html"
    output = format_page(path, html(db, pilot))
    coverage = list(db.execute("SELECT * FROM coverage ORDER BY week,id"))
    db.close()
    if args.check:
        if not path.exists() or path.read_text() != output:
            raise SystemExit("Regenerate with uv run python design/helpers/render/render_competencies.py")
    else:
        path.write_text(output)
    for row in coverage:
        print(f"W{row['week']} {row['id']} · {row['activities']} activities · "
              f"{row['checks']} checks · gap: " +
              ("partial minimum" if row["minima"] else "no individual minimum"))
