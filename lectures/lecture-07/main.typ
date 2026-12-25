#let data = json("lecture.json")
#let notes = sys.inputs.at("notes", default: "no") == "yes"
#let ink = rgb("#102c39")
#let teal = rgb("#00685f")
#let mint = rgb("#dbf5e8")
#let sand = rgb("#fff0cc")
#let paper = rgb("#faf9f4")
#let mono = "DejaVu Sans Mono"
#set document(title: data.document_title)
#set page(width: 960pt, height: 540pt, margin: (x: 52pt, y: 34pt), fill: paper)
#set text(font: ("Arial", "Libertinus Serif"), size: 25pt, fill: ink)
#set par(leading: .5em)
#let label(body) = text(font: mono, size: 15pt, weight: "bold", fill: teal, body)
#let panel(body, color: mint) = block(width: 100%, fill: color, inset: 19pt, radius: 8pt, body)
#let pair(a, b) = grid(columns: (1fr, 1fr), gutter: 36pt, a, b)
#let rows(headers, ..cells) = {
  set text(size: 23pt)
  table(columns: (1fr,) * headers.len(), stroke: none, inset: 10pt,
    align: center, fill: (_, y) => if y == 0 { ink } else if calc.odd(y) { mint } else { white },
    ..headers.map(h => text(fill: white, weight: "bold", h)), ..cells.pos())
}
#let sql(file) = block(width: 100%, fill: ink, inset: 18pt, radius: 8pt, {
  set text(fill: white, font: mono, size: 22pt)
  set par(leading: .32em)
  for line in read(file).trim().split("\n") { line; linebreak() }
})
#let slides = data.slides
#let paragraph(value) = {
  for (i, part) in value.split("*").enumerate() {
    if calc.odd(i) { strong(part) } else { part }
  }
}
#let render(item) = {
  if "lead" in item { text(size: 31pt, item.lead); v(12pt) }
  if "scores" in item {
    let (a, x, b, y) = item.scores
    pair(panel([#strong(a) #h(1fr) #text(size: 60pt, x)]),
         panel([#strong(b) #h(1fr) #text(size: 60pt, y)], color: sand))
  }
  if "columns" in item { pair(..item.columns.map(render)) }
  if "sql" in item { sql(item.sql) }
  if "text" in item {
    panel({
      if "heading" in item { strong(item.heading); linebreak() }
      if "label" in item { label(item.label); linebreak() }
      if "highlight" in item { text(size: 44pt, weight: "bold", item.highlight); linebreak() }
      item.text
    }, color: if item.at("warm", default: false) { sand } else { mint })
  } else if "label" in item { label(item.label) }
  if "headers" in item {
    if "sql" in item { v(6pt) }
    rows(item.headers, ..item.cells)
  }
  if "paragraphs" in item {
    for (i, p) in item.paragraphs.enumerate() {
      if i > 0 { v(6pt) }
      paragraph(p)
    }
  }
  if "steps" in item { v(6pt); enum(..item.steps) }
  if "footer" in item {
    if "columns" in item or "sql" in item { v(8pt) }
    item.footer
  }
}
#let activities = data.lecture.activities
#let ids = activities.map(a => a.slides).flatten()
#assert.eq(ids.sorted(), slides.keys().sorted())
#assert.eq(activities.map(a => a.minutes).sum(), data.lecture.minutes)
#let start = 0
#for (i, a) in activities.enumerate() {
  let end = start + a.minutes
  let first = ids.position(id => id == a.slides.first()) + 1
  let last = first + a.slides.len() - 1
  for id in (if notes { (a.slides.first(),) } else { a.slides }) {
    let s = slides.at(id)
    let n = ids.position(key => key == id) + 1
    pagebreak(weak: true)
    label[SET  /  07   #h(20pt) #upper(a.title) #h(1fr) #if notes [#start–#end min] else [#upper(s.coverage.at("boppps", default: "")) #h(12pt) #n / #ids.len()]]
    v(9pt)
    text(size: 38pt, weight: "bold", if notes [Slides #first–#last · #a.title] else if "use_problem" in s { data.question } else { s.title })
    v(12pt)
    if notes {
      set text(size: 16pt)
      set par(spacing: .7em)
      label[#a.stage · #data.plan_id · #a.id · #a.outcomes.join(", ") · #a.actor]
      parbreak()
      strong[Setup ] + a.at("software_need", default: a.at("no_software", default: ""))
      parbreak()
      strong[Task ] + a.task
      parbreak()
      strong[Support ] + (if "reminder" in a { a.reminder + " " } else { "" }) + a.support
      parbreak()
      panel(a.results.join(" "))
      v(1fr)
      for (offset, entry) in a.coverage.enumerate() {
        parbreak()
        strong(str(first + offset) + "  " + entry.subject)
        h(1fr)
        text(fill: teal, entry.at("boppps", default: "") + " · " + entry.method + " · " + entry.level)
      }
      parbreak()
      label((a.teaching.pairs().map(((id, role)) => id + " (" + role + ")") + a.operations.map(op => op.tools).flatten().dedup()).join(" · "))
    } else {
      v(1fr)
      render(s)
      v(1fr)
      panel(text(size: 22pt, weight: "bold", s.cue), color: if a.actor == "student" { sand } else { mint })
    }
  }
  start = end
}
