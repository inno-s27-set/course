<script lang="ts">
  import { untrack } from "svelte"
  import type { Dataset, Entity, Finding, Occurrence } from "./dataset"
  import type { createIndex } from "./search"

  type Row = ReturnType<typeof createIndex>["rows"][number]
  let { data, row, url, byId }: {
    data: Dataset
    row: Row
    url: (id: string) => string
    byId: (id: string) => Entity
  } = $props()

  // The parent keys this view by record. Follow the finite paths published by
  // the Python analysis, including its order comparisons and cycle endpoints.
  const { event, exercise, demands, downstream, background, boundaries, sequence } = untrack(() => {
    const events = new Map(data.events.map(e => [e.id, e]))
    const event = (id: string) => events.get(id)!
    const exercise = new Map<string, string>()
    for (const r of data.relations) {
      if (r.kind === "contains" && byId(r.origin).kind === "exercise") exercise.set(r.target, r.origin)
      if (r.kind === "checkpoint") exercise.set(r.origin, r.target)
    }
    const seen = new Set(row.events.map(e => e.id))
    const demands = data.findings.filter(f => f.triggers.some(id => seen.has(id)))
    const downstream = data.findings.filter(f =>
      f.earlier.some(id => seen.has(id)) || f.path.slice(1).some(id => row.children.has(id)))
    const background = data.background.filter(b =>
      row.mappedWeeks.has(b.week) || row.children.has(b.item))
    const boundaries = data.boundaries.filter(b => row.children.has(b.owner) || row.children.has(b.item))
    const sequence = row.links.filter(l => l.kind === "sequence")
    return {event, exercise, demands, downstream, background, boundaries, sequence}
  })
  const timing = [["earlier", "Earlier opportunities"], ["uncertain", "Order unknown"], ["later", "Later teaching"]] as const
</script>

{#snippet record(id: string)}
  <a href={url(id)}>{byId(id).kind === "unresolved" ? byId(id).title + " (unresolved)" : id}</a>
{/snippet}

{#snippet occurrence(e: Occurrence)}
  <div>
    {@render record(e.week)} · {e.location} · {@render record(e.owner)}
    {#if e.operation} · operation {e.operation}{/if}
    {#if !e.orderKnown} · order unknown{/if}
    {#if exercise.has(e.owner)} · exercise {@render record(exercise.get(e.owner)!)}{/if}
    <br />{e.evidence} · {e.actor} · {e.role} {e.actions.join(", ")} · performance {e.performance} · {e.guidance} guidance
    {#if e.level} · {@render record(e.level)}{/if}
    <div class="muted">Support · {e.support || "No public detail"}</div>
  </div>
{/snippet}

{#snippet path(f: Finding)}
  <details class="path">
    <summary>
      {f.path.length === 1 ? "Direct" : "Indirect"} · {event(f.triggers[0]).role} · {byId(f.path[f.path.length - 1]).title}
      · Preparation {f.preparation}{f.cycle ? " · Cycle" : ""}
      <span class="muted">{event(f.triggers[0]).owner}</span>
    </summary>
    <p>{@render record(f.path[0])}</p>
    {#each f.steps as citation, i}
      <p>→ {@render record(f.path[i+1])} · {citation}</p>
    {/each}
    {#each f.triggers as id}{@render occurrence(event(id))}{/each}
    {#each f.comparisons as comparison}<p>{comparison}</p>{/each}
    <p>Prior introduction {f.introduction} · Preparation {f.preparation} · Review {f.severity}</p>
    {#if f.cycle}
      <p>Cycle detected. Review stops at the repeated requirement.</p>
    {:else if !f.matches.length}
      <p>No earlier match established for this performance, decision and guidance.</p>
    {/if}
    {#each timing as [key, label]}
      {#if f[key].length}
        <strong>{label} ({f[key].length})</strong>
        {#each f[key] as id}
          <div class="opportunity">
            {#if f.matches.includes(id)}<b>Match</b>
            {:else if key === "earlier"}<span class="muted">Context only</span>{/if}
            {@render occurrence(event(id))}
          </div>
        {/each}
      {/if}
    {/each}
    <a href={"preparation.md#week-" + Number(event(f.triggers[0]).week.slice(-2))}>Preparation review ↗</a>
  </details>
{/snippet}

{#if row.check}
  <h3>Assessment evidence</h3>
  <p>{row.check.format} · {row.check.classification} · guidance {row.check.guidance}</p>
  {#if row.evidence === "Quiz"}
    <p>Individual reasoning on the assigned variant. A selected answer cannot establish independent tool use.</p>
  {:else if row.evidence === "Sample"}
    <p>The TA observes only the selected action. Guided completion counts for participation and earns no points.</p>
  {:else if row.evidence === "Practice"}
    <p>Optional rehearsal gives no evidence that every student attempted the check.</p>
  {:else}
    <p>A shared result cannot identify each student’s decisions. Individual evidence remains unverified.</p>
  {/if}
  <p>Only assessed targets earn evidence. Prerequisites and tool mentions earn no assessment credit.</p>
  {#each demands.filter(f => f.comparisons.length) as f}
    <p>{@render record(f.path[0])} · {f.comparisons.join(" / ")}</p>
  {:else}
    <p>No exact assessment target mapped.</p>
  {/each}
  <a href="assessment.md">Assessment review ↗</a>
{/if}
{#if sequence.length}
  <h3>Explicit sequence</h3>
  {#each sequence as link}
    <p>{link.direction === "→" ? "Follows" : "Followed by"} {@render record(link.other.id)}</p>
  {/each}
{/if}
{#if boundaries.length}
  <h3>Exercise entry and step assumptions</h3>
  <p>Covered means earlier teaching was mapped. Another exercise in the same lab may be skipped.</p>
  {#each boundaries as b}
    <p><strong>{b.status}</strong> · {b.role} #{b.order} · {@render record(b.owner)} · {@render record(b.item)}</p>
  {/each}
{/if}
{#if background.length}
  <details>
    <summary>Weekly entry assumptions ({background.length})</summary>
    <p>Expected background supplies no teaching evidence.</p>
    {#each background as b}
      <p>{@render record(b.week)} · {@render record(b.item)} · {b.scope} · {b.source}</p>
    {/each}
  </details>
{/if}
{#if demands.length || ["activity", "exercise", "check", "level", "unresolved"].includes(row.item.kind)}
  <h3>Preparation paths ({demands.length})</h3>
  <div class="demands">
    {#each demands as f}{@render path(f)}
    {:else}<p>No reviewed path available. Preparation remains unknown.</p>{/each}
  </div>
{/if}
{#if downstream.length}
  <h3>Downstream uses ({downstream.length})</h3>
  <p>Candidates for review if teaching moves. Compare other opportunities before concluding that a gap would appear.</p>
  <div class="downstream">
    {#each downstream as f}{@render path(f)}{/each}
  </div>
{/if}

<style>
  h3 { margin:1.6rem 0 .5rem }
  p { margin:.5rem 0 }
  details { border-top:1px solid #d1ddda; padding:.7rem 0 }
  summary { font-weight:600; cursor:pointer }
  summary, a, b { color:#075f57; text-underline-offset:.18em }
  .opportunity { margin:.5rem 0; padding:.7rem; background:#f1f6f5; border-left:3px solid #508f82 }
  summary .muted { display:block; margin-left:1rem }
  .muted { color:#49616b; font-size:.9rem }
</style>
