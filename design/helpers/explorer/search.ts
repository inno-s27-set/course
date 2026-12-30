import type { Dataset, Entity, Week } from "./dataset";

export const empty = {
  q: "",
  kind: "",
  topic: "",
  week: "",
  role: "",
  guidance: "",
  review: "",
  status: "",
  evidence: "",
};
export const columns = [
  "introduce",
  "assume",
  "practice",
  "assessment",
] as const;
export const distinct = (values: string[]) =>
  [...new Set(values.filter(Boolean))].sort();

// Perform the joins once per snapshot. Filter the original event stream to
// keep its display order and count one occurrence even via several paths.
export function createIndex(data: Dataset) {
  const items = new Map(data.entities.map((e) => [e.id, e]));
  const byId = (id: string) => items.get(id)!;
  const weeks = new Map(data.weeks.map((w) => [w.id, w]));
  const topics = data.entities.filter((e) => e.kind === "topic");
  const coverage = new Set(
    data.mappings.map((m) => [m.week, m.item, m.role].join("|")),
  );
  function missing(id: string, week: Week) {
    return columns.filter(
      (role) => !coverage.has([week.id, id, role].join("|")),
    );
  }
  const grouped = new Map<string, Set<string>>();
  for (const { origin, kind, target } of data.relations) {
    if (!["contains", "member", "indicator", "level"].includes(kind)) continue;
    if (!grouped.has(origin)) grouped.set(origin, new Set());
    grouped.get(origin)!.add(target);
  }
  function descendants(id: string) {
    const ids = new Set([id]);
    for (const ref of ids) grouped.get(ref)?.forEach((child) => ids.add(child));
    return ids;
  }
  const contents = data.weeks.map((w) => ({
    week: w.id,
    ids: descendants(w.id),
  }));
  function collect(item: Entity) {
    const { id, title, kind } = item;
    const children = descendants(id);
    const links = data.relations.filter(
      (r) => r.origin === id || r.target === id,
    );
    const members = topics.filter(
      (t) => t.id === id || grouped.get(t.id)?.has(id),
    );
    const events = data.events.filter(
      (e) => children.has(e.owner) || children.has(e.item) || e.week === id,
    );
    const mappings = data.mappings.filter((m) => children.has(m.item));
    const progression = data.progression.filter((p) => p.item === id);
    const catalogue = data.catalogue.find((c) => c.item === id);
    const decision = data.decisions.find((d) => d.item === id);
    const check = data.checks.find((c) => c.id === id);
    const week = weeks.get(id);
    const status = (
      check?.status ||
      week?.status ||
      decision?.status ||
      ""
    ).toLowerCase();
    const evidence = check?.evidence || "";
    const mappedWeeks = new Set([
      ...contents.filter((c) => c.ids.has(id)).map((c) => c.week),
      ...mappings.map((m) => m.week),
      ...events.map((e) => e.week),
      ...progression.map((p) => p.week),
      ...links
        .filter((l) => l.kind === "mapped" && weeks.has(l.target))
        .map((l) => l.target),
    ]);
    const scoped = [
      "concept",
      "principle",
      "tool",
      "competency",
      "level",
    ].includes(kind);
    const timeline = data.weeks.map((w) => ({
      week: w,
      events: events.filter((e) => e.week === w.id),
      stages: progression.filter((p) => p.week === w.id),
      roles: data.mappings
        .filter((m) => m.week === w.id && m.item === id)
        .map((m) => m.role),
      missing: scoped ? missing(id, w) : [],
      reviewed: w.reviewed.includes(id),
    }));
    const search = [
      id,
      title,
      week?.key,
      catalogue?.description,
      catalogue?.gap,
      status,
      evidence,
      ...members.map((t) => t.title),
      ...progression.map((p) => [p.stage, p.detail, p.source].join(" ")),
      ...events.filter((e) => e.owner === id).map((e) => e.item),
    ]
      .join(" ")
      .toLowerCase();
    return {
      item,
      children,
      search,
      members,
      events,
      timeline,
      catalogue,
      decision,
      check,
      links: links.map((link) => ({
        direction: link.origin === id ? "→" : "←",
        kind: link.kind,
        other: byId(link.origin === id ? link.target : link.origin),
      })),
      week,
      status,
      evidence,
      mappedWeeks,
      scoped,
    };
  }
  const rows = data.entities.map(collect);
  const records = new Map(rows.map((row) => [row.item.id, row]));
  function results(f: typeof empty) {
    const query = f.q.trim().toLowerCase();
    return rows
      .filter((row) => {
        if (f.kind && row.item.kind !== f.kind) return false;
        if (f.topic && !row.members.some((t) => t.id === f.topic)) return false;
        if (f.status && row.status !== f.status) return false;
        if (f.evidence && row.evidence !== f.evidence) return false;
        if (
          f.review === "Evidence gaps" &&
          !row.catalogue?.gap &&
          !row.check?.reviewGap
        )
          return false;
        if (f.review === "Reviewed gap" || f.review === "Unknown") {
          if (
            !row.timeline.some(
              (t) =>
                (!f.week || t.week.id === f.week) &&
                t.missing.length &&
                t.reviewed === (f.review === "Reviewed gap"),
            )
          )
            return false;
        } else if (f.week && !row.mappedWeeks.has(f.week)) return false;
        if (
          (f.role || f.guidance) &&
          !row.events.some(
            (e) =>
              (!f.week || e.week === f.week) &&
              (!f.role || f.role === e.role) &&
              (!f.guidance || f.guidance === e.guidance),
          )
        )
          return false;
        return row.search.includes(query);
      })
      .sort((a, b) => {
        const rank = (e: Entity) =>
          !query
            ? 0
            : e.id.toLowerCase() === query
              ? 3
              : e.title.toLowerCase() === query
                ? 2
                : e.title.toLowerCase().includes(query)
                  ? 1
                  : 0;
        return rank(b.item) - rank(a.item);
      });
  }
  return { byId, records, results, topics, rows };
}
