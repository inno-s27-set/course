import { mount } from "svelte";
import App from "./App.svelte";
import type { Dataset } from "./dataset";

const target = document.querySelector("main")!;
try {
  const data: Dataset = JSON.parse(
    document.getElementById("dataset")!.textContent!,
  );
  if (
    data.version !== 3 ||
    ![
      data.boundaries,
      data.background,
      data.catalogue,
      data.progression,
      data.entities,
      data.weeks,
      data.events,
      data.checks,
      data.relations,
      data.decisions,
      data.mappings,
      data.findings,
    ].every(Array.isArray)
  )
    throw new Error("Unsupported snapshot");
  mount(App, { target, props: { data } });
} catch {
  target.setAttribute("role", "alert");
  target.textContent =
    "This curriculum snapshot is damaged or incompatible. Download a fresh copy of explorer.html.";
}
