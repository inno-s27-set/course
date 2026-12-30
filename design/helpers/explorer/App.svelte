<script lang="ts">
  import type { Dataset } from "./dataset"
  let { data }: { data: Dataset } = $props()
</script>

<header>
  <span>Software Engineering Tools</span>
  <h1>Curriculum explorer</h1>
  <p>{data.weeks.length} weeks · {data.entities.length} items · {data.events.length} events</p>
</header>
<ul>
  {#each data.entities as item (item.id)}
    <li><strong>{item.title}</strong> <small>{item.kind} · {item.id}</small></li>
  {/each}
</ul>

<style>
  :global(body) {
    margin: 0;
    background: #fafbf8;
    color: #182d35;
    font: 1rem/1.5 system-ui, sans-serif;
    overflow-wrap: anywhere;
  }
  :global(main) { max-width: 70rem; margin: auto; padding: clamp(1rem, 4vw, 3rem); }
  header span { color: #126657; font-weight: 650; }
  h1 { font-size: clamp(2rem, 5vw, 3rem); margin: 0; letter-spacing: -.04em; }
  ul { list-style: none; padding: 0; }
  li { border-top: 1px solid #ccd7d5; padding: .75rem 0; }
  small { display: block; color: #415b62; }
</style>
