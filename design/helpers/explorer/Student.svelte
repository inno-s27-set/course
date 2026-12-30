<script lang="ts">
  import { tick, untrack } from "svelte";
  import type { StudentDataset, StudentItem, StudentWeek } from "./studentDataset";
  import { distinct } from "./search";

  let props: { data: StudentDataset } = $props();
  const data = untrack(() => props.data);
  type Entry = StudentWeek | StudentItem;
  const entries = [...data.weeks, ...data.items.slice().sort((a,b) => a.title.localeCompare(b.title))];
  const index = new Map(entries.map(e => [e.id, e]));
  const title = (e: Entry) => "number" in e ? `Week ${e.number}` : e.title;
  const kind = (e: Entry) => "number" in e ? "week" : e.kind;
  const categories = ["All", "Weeks", "Topics", "Terms", "Skills", "Tools"];
  const activities = distinct(data.activities.map(a => a.kind));
  const rows = entries.map(entry => {
    const members = "members" in entry ? entry.members : [];
    const events = data.activities.filter(a =>
      a.week === entry.id || a.item === entry.id || members.includes(a.item));

    const words = "number" in entry
      ? [entry.session, entry.problem, entry.goal, ...entry.exercises]
      : entry.aliases;
    const text = [title(entry), ...words, ...members.map(id => title(index.get(id)!)), ...events.map(a => a.action)].join(" ").toLowerCase();
    return { entry, events, text };
  });
  let query = $state(""), category = $state("All"), week = $state(""), activity = $state("");
  let trail = $state.raw<Entry[]>([]);
  let heading = $state<HTMLHeadingElement>();
  let search = $state<HTMLInputElement>();
  let origin = "";
  const selected = $derived(trail.at(-1));
  const relatedEvents = $derived(data.activities
    .filter(a => a.item === selected?.id || a.week === selected?.id)
    .map(event => ({ event, related: index.get(event.item === selected?.id ? event.week : event.item)! })));
  const terms = $derived(query.trim().toLowerCase().split(/\s+/));
  const results = $derived(rows.filter(({entry, events, text}) =>
    (category === "All" || category.toLowerCase() === kind(entry) + "s") &&
    terms.every(term => text.includes(term)) &&
    ((!activity && (!week || entry.id === week)) ||
      events.some(a => (!week || a.week === week) && (!activity || a.kind === activity)))
  ));
  async function navigate(next: Entry[]) {
    if (!trail.length) origin = next[0].id;
    trail = next;
    await tick();
    if (trail.length) heading?.focus();
    else (document.getElementById(origin) ?? search)?.focus();
  }
  function clear() {
    query = week = activity = "";
    category = "All";
    search?.focus();
  }
</script>

<header>
  <div class="brand"><strong>SET</strong> Software Engineering Tools</div>
  <nav aria-label="Course resources">
    <a href="../faq.md">FAQ</a>
    <a href="README.md">Markdown guides</a>
    <a href="../practice.md">Practice cases</a>
  </nav>
</header>
<p class="hint">Explore offline. Underlined links open files in a matching course checkout. Online resources in those files need a connection.</p>

{#if selected}
  <nav aria-label="Return">
    <button onclick={() => navigate([])}>← Back to results</button>
    {#if trail.length > 1}
      <button onclick={() => navigate(trail.slice(0,-1))}>← {title(trail[trail.length-2])}</button>
    {/if}
  </nav>
  <article>
    <small>{kind(selected)}</small>
    <h1 tabindex="-1" bind:this={heading}>{title(selected)}</h1>
    {#if "number" in selected}
      <strong>{selected.session}</strong>
      <p>{selected.problem}</p>
      <h2>What to learn</h2>
      <p>{selected.goal}</p>
      <nav aria-label="Week resources">
        <a href={selected.guide}>Catch-up guide</a>
        <a href={selected.revision}>Revision</a>
      </nav>
      {#if selected.earlier.length}
        <h2>Revisit first</h2>
        <nav aria-label="Earlier weeks">
          {#each selected.earlier as id}
            <button onclick={() => navigate([...trail, index.get(id)!])}>{title(index.get(id)!)}</button>
          {/each}
        </nav>
      {/if}
      <h2>What to try</h2>
      {#each selected.exercises as exercise}
        <p>{exercise}</p>
      {:else}
        <p>See the catch-up guide for this session.</p>
      {/each}
    {:else}
      {#if selected.aliases.length}<p>{selected.aliases.join(" · ")}</p>{/if}
      <nav aria-label="Further reading">
        {#if selected.resource}<a href={selected.resource}>{selected.kind === "skill" ? "Skill guide" : "Wiki reference"}</a>
        {:else}Reference unavailable.{/if}
        {#if selected.procedure}<a href={selected.procedure}>Procedure</a>{/if}
      </nav>
    {/if}
    {#if "members" in selected && selected.kind === "topic"}
      <h2>Related terms and tools</h2>
      <p>Filters match activities of individual members. Open a term or tool to see its weeks.</p>
      {#each selected.members as id}
        <button class="row" onclick={() => navigate([...trail, index.get(id)!])}>{title(index.get(id)!)}</button>
      {:else}<p>No members recorded yet.</p>{/each}
    {:else}
      <h2>Planned activities</h2>
      {#each relatedEvents as {event, related}}
        <button class="row" onclick={() => navigate([...trail, related])}>
          <small>{event.kind}</small>
          <strong>{title(related)}</strong>
          {#if event.action !== title(related) && event.action !== title(selected)}{event.action}{/if}
        </button>
      {:else}<p>No activities recorded yet. Plans may be incomplete.</p>{/each}
    {/if}
  </article>
{:else}
  <h1>Explore the course</h1>
  <section aria-label="Find course material">
    <label>Search<input type="search" placeholder="Try named volume or Docker" bind:this={search} bind:value={query} /></label>
    <label>Week<select bind:value={week}>
      <option value="">Any week</option>
      {#each data.weeks as w}<option value={w.id}>{title(w)}</option>{/each}
    </select></label>
    <label>Activity<select bind:value={activity}>
      <option value="">Any activity</option>
      {#each activities as a}<option>{a}</option>{/each}
    </select></label>
    <button onclick={clear}>Clear filters</button>
  </section>
  <nav aria-label="Browse by category">
    {#each categories as c}
      <button aria-pressed={category === c} onclick={() => category = c}>{c}</button>
    {/each}
  </nav>
  {#if (category === "Topics" || category === "All") && (week || activity)}
    <p class="hint">Topics appear when a member has a matching activity.</p>
  {/if}
  <p role="status">{results.length} {results.length === 1 ? "result" : "results"}</p>
  {#each results as {entry, events} (entry.id)}
    <button class="row" id={entry.id} onclick={() => navigate([entry])}>
      <small>{"number" in entry ? entry.session : entry.kind}</small>
      <strong>{title(entry)}</strong>
      {#if "number" in entry}{entry.goal}
      {:else if entry.kind === "topic"}{entry.members.length} related terms and tools
      {:else if events.length}{[...new Set(events.map(a => title(index.get(a.week)!)))].join(" · ")}
      {:else}No activities recorded yet{/if}
    </button>
  {:else}
    <h2>No matches</h2>
    <p>Try fewer words or clear the filters to search every category and week.</p>
    <button onclick={clear}>Show everything</button>
  {/each}
{/if}

<style>
  :global(body) { margin: 0; background: #f6f7f4; color: #172d36; font: 1rem/1.5 system-ui, sans-serif; }
  :global(main) { max-width: 60rem; margin: auto; padding: 1.2rem clamp(1rem,4vw,3rem) 4rem; overflow-wrap: anywhere; }
  header, nav, .brand { display:flex; flex-wrap:wrap; align-items:center; gap:.6rem; }
  header { justify-content:space-between; border-bottom:1px solid #bacdca; padding-bottom:1rem; }
  header nav, article nav { gap:1rem; }
  .brand { font-weight:600; font-size:.95rem; }
  .brand strong { background:#124e52; color:white; padding:.4rem .6rem; border-radius:.4rem; letter-spacing:.08em; }
  a { color:#00635d; text-underline-offset:.2em; }
  .hint, [role=status] { color:#45616a; font-size:.9rem; }
  h1 { font-size:clamp(1.8rem,4vw,2.6rem); letter-spacing:-.035em; line-height:1.15; margin:1.7rem 0 1rem; }
  h2 { font-size:1.25rem; margin-top:2rem; }
  section { display:grid; grid-template-columns:2fr 1fr 1.3fr auto; gap:.8rem; align-items:end; margin-bottom:1rem; }
  label { font-size:.875rem; font-weight:600; min-width:0; }
  button, select, input { font:inherit; color:inherit; border:1px solid #9cb3b4; background:white; border-radius:.5rem; min-height:2.8rem; padding:.5rem .85rem; }
  select, input { display:block; margin-top:.3rem; box-sizing:border-box; width:100%; font-size:1rem; font-weight:400; }
  button { cursor:pointer; font-weight:600; }
  button:hover { background:#e7f4ef; border-color:#12675f; }
  button[aria-pressed=true] { color:white; background:#124e52; border-color:#124e52; }
  :focus-visible { outline:3px solid #b44909; outline-offset:3px; }
  .row { position:relative; display:grid; gap:.2rem; width:100%; padding:1rem 2.4rem 1rem 1.1rem; margin:.6rem 0; text-align:left; font-weight:400; border-color:#d2dfdc; }
  .row::after { content:"→"; position:absolute; top:1rem; right:1rem; color:#00635d; }
  small { color:#00635d; font-size:.76rem; letter-spacing:.08em; font-weight:700; text-transform:uppercase; }
  .row strong { font-size:1.12rem; }
  article { max-width:46rem; margin:1.6rem auto; }
  article h1 { margin-top:.4rem; }
  @media (max-width: 48rem) {
    section { grid-template-columns:1fr 1.3fr; }
    label:first-child, section button { grid-column:1/-1; }
    button, select { padding-inline:.5rem; }
    nav { gap:.4rem; }
    nav[aria-label="Browse by category"] { display:grid; grid-template-columns:repeat(3,1fr); }
  }
</style>
