"""Build the offline SET review with Python 3.11+."""
if not __package__:
    import _bootstrap

import argparse
from html import escape
import re

from competency_model import load_competencies, model
from course_evidence import CourseEvidence
from format_views import format_page
from plans import CURRICULUM, HELPERS, competency_page, generated_notice


RELATIONS = {
    "practice": ("Practice", "Practises"),
    "check": ("Evidence", "Checks"),
    "requires": ("Requires", "Prepares for"),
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
            if links or label == "Practice":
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
            .replace("@cards@", "\n".join(cards)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    evidence = CourseEvidence.load()
    pilot = evidence.plans["count"]
    with evidence.database() as db:
        path = CURRICULUM / "competencies.html"
        output = format_page(path, html(db, pilot))
        coverage = list(db.execute("SELECT * FROM coverage ORDER BY week,id"))
    if args.check:
        if not path.exists() or path.read_text() != output:
            raise SystemExit("Regenerate with uv run python design/helpers/render/render_competencies.py")
    else:
        path.write_text(output)
    for row in coverage:
        print(f"W{row['week']} {row['id']} · {row['activities']} activities · "
              f"{row['checks']} checks · gap: " +
              ("partial minimum" if row["minima"] else "no individual minimum"))
