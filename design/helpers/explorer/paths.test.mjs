import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import test from "node:test";
import { pathToFileURL } from "node:url";
import { chromium } from "playwright";

test("offline preparation, downstream navigation and assessment limits", async (t) => {
  const browser = await chromium.launch();
  t.after(() => browser.close());
  const page = await browser.newPage({ offline: true });
  page.setDefaultTimeout(4000);
  const errors = [];
  page.on("pageerror", (e) => errors.push(e.message));
  const file = pathToFileURL("../../views/explorer.html").href;
  const open = async (id, source = file) => {
    await page.goto(source + "#item=" + encodeURIComponent(id));
    await page.locator("article > small").filter({ hasText: id }).waitFor();
  };
  const check = "CHECK@LAB-01//EX-02//overwrite";
  const activity = "ACT@LAB-01//EX-02//trace";
  const direct = page.locator(".demands .path").filter({
    has: page.locator("summary", { hasText: /^Direct/ }),
  });
  const article = page.locator("article");
  await open(check);
  assert.equal(await direct.count(), 3);
  const assessment = readFileSync("../../views/assessment.md", "utf8");
  const preparation = readFileSync("../../views/preparation.md", "utf8");
  for (const text of [
    "Demonstration · Proposed · Optional practice · guidance guided",
    "apply · Proposed · apply, explain",
    "LVL@CMP:explain-transformation//predict-values/basic",
  ]) {
    assert.ok((await article.innerText()).includes(text));
    assert.ok(assessment.includes(text));
  }
  const indirect = page.locator(".demands .path").filter({
    has: page.locator("summary", { hasText: /^Indirect/ }),
  });
  await indirect.locator("summary").click();
  for (const text of [
    "CONCEPT@TOPIC:database//current-state-and-event-history",
    "wiki/database.md#latest-accepted-update",
    "Preparation unknown",
    "Selecting the last accepted update per key",
  ]) {
    assert.ok((await indirect.innerText()).includes(text));
    assert.ok(preparation.includes(text));
  }
  assert.match(await indirect.innerText(), /Later teaching/);
  await direct.first().locator("summary").click();
  assert.equal(await direct.first().locator(".opportunity").count(), 3);
  await direct.first().getByText(activity, { exact: true }).click();
  await page.locator("article > small").filter({ hasText: activity }).waitFor();
  const downstream = page
    .locator(".downstream .path")
    .filter({ hasText: check })
    .first();
  await downstream.locator("summary").click();
  assert.match(await article.innerText(), /Candidates for review/);
  assert.match(await downstream.innerText(), /ACT@PLAN-01\/\/dict-prediction/);
  await downstream
    .getByRole("link", { name: check, exact: true })
    .first()
    .click();
  await page.locator("article > small").filter({ hasText: check }).waitFor();

  await open("CHECK@LAB-01//EX-01//restart");
  const uncertain = direct.filter({ hasText: "Order unknown" }).first();
  await uncertain.locator("summary").click();
  assert.match(await uncertain.innerText(), /Order unknown/);
  await open("CHECK@LAB-03//EX-02//recovery-demo");
  assert.match(await article.innerText(), /Sample · individual if selected/);
  await page.getByText(/Weekly entry assumptions/).click();
  assert.match(await article.innerText(), /Prior patch application/);
  await open("EX@LAB-02//EX-01");
  assert.match(await article.innerText(), /Covered · entry #6/);
  await open("ACT@PLAN-03//layers");
  assert.match(
    await article.innerText(),
    /Followed by ACT@PLAN-03\/\/predict-storage/,
  );

  // The published course currently has no cycles. Build one bounded path
  // ending at its starting item and exercise it in the same offline browser.
  const data = JSON.parse(await page.locator("#dataset").textContent());
  const trigger = data.events.find((e) => e.owner === check);
  const finding = data.findings.find((f) => f.triggers.includes(trigger.id));
  finding.path.push(trigger.item);
  finding.steps.push("Fixture · recursive requirement");
  finding.cycle = true;
  finding.matches = [];
  const dir = mkdtempSync(join(tmpdir(), "cycle-"));
  t.after(() => rmSync(dir, { recursive: true, force: true }));
  const input = join(dir, "data.json");
  const output = join(dir, "cycle.html");
  writeFileSync(input, JSON.stringify(data));
  execFileSync(process.execPath, ["build.mjs", input, "--output", output]);
  await open(check, pathToFileURL(output).href);
  await page.locator(".demands summary").filter({ hasText: "Cycle" }).click();
  assert.match(await article.innerText(), /Cycle detected/);
  assert.deepEqual(errors, []);
});
