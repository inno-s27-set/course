<script lang="ts">
  import { tick, untrack } from "svelte"
  import type { Dataset } from "./dataset"
  import Paths from "./Paths.svelte"
  import { createIndex, distinct, empty } from "./search"
  let { data }: { data: Dataset } = $props()
  const index = untrack(() => createIndex(data))
  const {byId, rows, topics} = index
  const params = new URLSearchParams(location.hash.slice(1))
  function readFilters() {
    const values = {...empty}
    const current = new URLSearchParams(location.hash.slice(1))
    for (const key of Object.keys(empty) as (keyof typeof empty)[]) values[key] = current.get(key) ?? ""
    return values
  }
  const initial = readFilters()
  let filters = $state(initial)
  let selected = $state(params.get("item") ?? "")
  let row = $derived(index.records.get(selected))
  let results = $derived(index.results(filters))
  let gaps = $state(["Reviewed gap", "Unknown"].includes(initial.review))
  let heading = $state<HTMLElement>()
  let search = $state<HTMLInputElement>()
  const pilot = $derived(data.weeks.find(w => w.key === "count"))
  const fields = $derived([
    ["kind", "Kind", distinct(rows.map(r => r.item.kind))],
    ["role", "Teaching role", distinct(data.events.map(e => e.role))],
    ["guidance", "Guidance", distinct(data.events.map(e => e.guidance))],
    ["review", "Review state", ["Evidence gaps", "Reviewed gap", "Unknown"]],
    ["status", "Status", distinct(rows.map(r => r.status))],
    ["evidence", "Evidence", distinct(rows.map(r => r.evidence))],
  ] as const)
  function url(id = "") {
    const p = new URLSearchParams()
    for (const [key, value] of Object.entries(filters)) if (value) p.set(key, value)
    if (id) p.set("item", id)
    return "#" + p
  }
  function reset(preset: Partial<typeof empty> = {}) {
    filters = {...empty, ...preset}
    search?.focus()
  }
  async function navigate() {
    const previous = selected
    filters = readFilters()
    selected = new URLSearchParams(location.hash.slice(1)).get("item") ?? ""
    gaps = ["Reviewed gap", "Unknown"].includes(filters.review)
    await tick()
    if (row) { heading?.focus(); window.scrollTo(0, 0) }
    else (document.getElementById(previous) ?? search)?.focus()
  }
  $effect(() => {
    if (!row) history.replaceState(null, "", url())
  })
</script>

<svelte:window onhashchange={navigate} />
<header>
  <span class="brand">Software Engineering Tools</span>
  <h1>Curriculum explorer</h1>
  <p>{data.weeks.length} weeks · {rows.length} items · {data.events.length} events</p>
</header>
{#if row}
  {#key row.item.id}
  <a class="back" href={url()}>← Back to results</a>
  <article>
    <small>{row.item.kind} · {row.item.id}</small>
    <h2 tabindex="-1" bind:this={heading}>{row.item.title}</h2>
    <a href={"../../" + row.item.source}>Source · {row.item.source}</a>
    <p class="note">Source documents require a course checkout with this file in design/views/.</p>
    {#if row.status || row.evidence}<p>{row.status} {row.evidence}</p>{/if}
    {#if row.catalogue}
      {#if row.catalogue.minutes}<p>{row.catalogue.minutes} min</p>{/if}
      <p class="description">{row.catalogue.description}</p>
      {#if row.catalogue.gap}<p class="warning">Evidence gap · {row.catalogue.gap}</p>{/if}
    {/if}
    {#if row.check?.reviewGap}<p class="warning">Target needs review</p>{/if}
    {#if row.decision}
      {#if row.decision.entry}<p>Entry · {row.decision.entry} / Minimum · {row.decision.minimum} / Target · {row.decision.target}</p>{/if}
      {#if row.decision.actions.length}<p>Expected actions · {row.decision.actions.join(", ")}</p>{/if}
      {#each row.decision.findings as finding}<p>{finding}</p>{/each}
    {/if}
    <Paths {data} {row} {url} {byId} />
    {#if row.links.length}
      <details>
        <summary>Related records ({row.links.length})</summary>
        {#each row.links as {direction, kind, other}}
          <p>{direction} {kind} · <a href={url(other.id)}>{other.title} · {other.id}</a></p>
        {/each}
      </details>
    {/if}
    <h3>Timeline · {row.events.length} events</h3>
    <p class="note">Planned and authored opportunities do not establish individual attainment.</p>
    {#if row.scoped}
      <label class="toggle"><input type="checkbox" bind:checked={gaps} /> Show reviewed gaps and unknown roles for all weeks</label>
    {/if}
    {#each row.timeline as t}
      {#if t.events.length || t.roles.length || t.stages.length || row.mappedWeeks.has(t.week.id) || (gaps && row.scoped)}
        <section>
          <h4><a href={url(t.week.id)}>{byId(t.week.id).title}</a></h4>
          <a href={"../plans/plan/" + t.week.id + "/evidence.md"}>Week {t.week.number} evidence ↗</a>
          {#if t.roles.length}<p>Mapped roles · {t.roles.join(", ")}</p>{/if}
          {#if gaps && t.missing.length}
            <p class="warning">{t.reviewed ? "Reviewed gap" : "Unknown"} · {t.missing.join(", ")}</p>
          {/if}
          {#each t.stages as p}
            <p><strong>{p.stage}</strong> · {p.detail} {#if p.source}<a href={url(p.source)}>{p.source}</a>{/if}</p>
          {/each}
          {#each t.events as e}
            <div class="event">
              <strong>{e.role} {e.actions.join(", ") || (e.performance === "unknown" ? "" : e.performance)}</strong>
              · {e.guidance} guidance · {e.actor} · {e.evidence}
              <div><a href={url(e.item)}>{e.item}</a>{#if e.level} · <a href={url(e.level)}>{e.level}</a>{/if}</div>
              <div>{e.location} · <a href={url(e.owner)}>{e.owner}</a>
                {#if e.operation} · operation {e.operation}{/if}{#if !e.orderKnown} · order unknown{/if}
              </div>
              <div class="note">Support · {e.support || "No public detail"}</div>
            </div>
          {/each}
        </section>
      {/if}
    {/each}
    {#if !row.events.length}<p>No exact events recorded. Missing evidence does not establish a gap.</p>{/if}
  </article>
  {/key}
{:else}
  <nav aria-label="Quick filters">
    <button onclick={() => reset({kind: "competency"})}>CMP targets</button>
    <button onclick={() => reset({kind: "week"})}>Weekly problems</button>
    {#if pilot}<button onclick={() => reset({week: pilot?.id})}>Week {pilot.number} pilot</button>{/if}
    <button onclick={() => reset({review: "Evidence gaps"})}>Evidence gaps</button>
  </nav>
  <div class="layout">
    <aside>
      <div class="bar"><strong>Filters</strong><button onclick={() => reset()}>Reset all</button></div>
      <label>Week<select bind:value={filters.week}><option value="">All weeks</option>
        {#each data.weeks as w}<option value={w.id}>Week {w.number}</option>{/each}
      </select></label>
      <label>Topic<select bind:value={filters.topic}><option value="">All topics</option>
        {#each topics as t}<option value={t.id}>{t.title}</option>{/each}
      </select></label>
      {#each fields as [key, label, options]}
        <label>{label}<select bind:value={filters[key]}><option value="">All</option>
          {#each options as value}<option>{value}</option>{/each}
        </select></label>
      {/each}
    </aside>
    <div>
      <input type="search" aria-label="Search records" placeholder="Search by name, ID or keyword" bind:value={filters.q} bind:this={search} />
      <output aria-live="polite">{results.length} results</output>
      {#each results as r (r.item.id)}
        <a class="result" href={url(r.item.id)} id={r.item.id}>
          <span>{r.item.kind}</span>
          <div><strong>{r.item.title}</strong><small>{r.item.id} {r.status} {r.evidence}</small></div>
          <span aria-hidden="true">→</span>
        </a>
      {:else}
        <p>No results. Try another search or reset the filters.</p>
      {/each}
    </div>
  </div>
{/if}

<style>
  :global(body) { margin:0; background:#f7f9f8; color:#17313b; font:1rem/1.55 system-ui,sans-serif; overflow-wrap:anywhere }
  :global(main) { max-width:72rem; margin:auto; padding:clamp(1rem,4vw,3rem) }
  :global(*:focus-visible) { outline:3px solid #bf6200; outline-offset:3px }
  header { padding-bottom:1.5rem }
  .brand, .result span { color:#11695e; font-weight:700; letter-spacing:.08em; text-transform:uppercase; font-size:.76rem }
  h1,h2,h3,h4,p { margin:.4rem 0 }
  h1 { font-size:clamp(2rem,5vw,3rem); line-height:1.12; letter-spacing:-.045em }
  h2 { line-height:1.25; font-size:1.8rem }
  h3 { margin-top:2rem }
  h4 { font-size:1.1rem }
  a { color:#075f57; text-underline-offset:.18em }
  nav,.bar,.toggle { display:flex; align-items:center; gap:.6rem; flex-wrap:wrap }
  nav { margin-bottom:1.5rem }
  .bar { justify-content:space-between; grid-column:1/-1 }
  button,select,input { box-sizing:border-box; font:inherit; color:inherit; border-radius:.45rem; border:1px solid #afc1bf; background:white; padding:.46rem .7rem }
  button,summary { cursor:pointer; font-weight:600; color:#075f57 }
  button:hover,.result:hover { background:#e2f2ec }
  input[type=search] { padding:.85rem 1rem }
  select,input[type=search] { width:100% }
  label { display:block; font-size:.9rem; font-weight:600 }
  select { display:block; margin-top:.2rem; font-weight:400 }
  .layout { display:grid; grid-template-columns:15rem minmax(0,1fr); gap:2rem }
  aside { display:grid; gap:.7rem; align-self:start; padding:1.1rem; background:#e9efed; border-radius:.7rem }
  output { display:block; padding:1rem 0; font-weight:600 }
  .result { display:grid; grid-template-columns:7rem 1fr auto; align-items:center; gap:.6rem; color:inherit; text-decoration:none; padding:1rem .5rem; border-top:1px solid #d1ddda }
  .result span:last-child { font-size:1.2rem }
  small,.note,header p { display:block; color:#49616b }
  .note { font-size:.9rem }
  article { background:white; padding:clamp(1rem,4vw,2rem); margin-top:1rem; border:1px solid #d1ddda; border-radius:.8rem }
  .description { white-space:pre-line; line-height:1.8 }
  details,section { margin-top:1rem; border-top:1px solid #d1ddda; padding-top:1rem }
  .event,.warning { margin:.8rem 0; padding:.75rem 1rem; background:#f1f6f5; border-left:3px solid #508f82 }
  .warning { background:#fff6df; border-color:#b97b20 }
  @media(max-width:42rem) {
    .layout { grid-template-columns:1fr; gap:1rem }
    aside { grid-template-columns:repeat(2,minmax(0,1fr)) }
    .result { grid-template-columns:minmax(0,1fr) }
    .result span:last-child { display:none }
  }
</style>
