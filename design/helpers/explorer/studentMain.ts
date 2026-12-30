import { mount } from "svelte";
import Student from "./Student.svelte";
import type { StudentDataset } from "./studentDataset";

const target = document.querySelector("main")!;
try {
  const data: StudentDataset = JSON.parse(document.getElementById("dataset")!.textContent!);
  if (data.version !== 1 || ![data.weeks, data.items, data.activities].every(Array.isArray))
    throw new Error("Unsupported snapshot");
  mount(Student, { target, props: { data } });
} catch {
  target.setAttribute("role", "alert");
  target.textContent = "This student snapshot is damaged or incompatible. Download a fresh copy of explorer.html.";
}
