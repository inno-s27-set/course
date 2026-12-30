import assert from "node:assert/strict";
import { readFileSync, mkdtempSync, writeFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import test from "node:test";
import { pathToFileURL } from "node:url";
import { chromium } from "playwright";

test("published offline catalogue, exact timelines and keyboard history", async (t) => {
  const browser = await chromium.launch();
  t.after(() => browser.close());
  const page = await browser.newPage({ offline: true });
  page.setDefaultTimeout(3500);
  const errors = [];
  page.on("pageerror", (e) => errors.push(e.message));
  const path = "../../views/explorer.html";
  await page.goto(pathToFileURL(path).href);
  const data = JSON.parse(await page.locator("#dataset").textContent());
  const search = page.getByRole("searchbox");
  const filter = (name, value) =>
    page.getByRole("combobox", { name, exact: true }).selectOption(value);
  const first = page.locator(".result").first();
  const back = async () => {
    await page.goBack();
    await search.waitFor();
  };
  const article = page.locator("article");
  const open = async (query) => {
    await search.fill(query);
    await search.press("Tab");
    assert.ok(await first.evaluate((e) => e === document.activeElement));
    await page.keyboard.press("Enter");
    await article.waitFor();
    assert.equal(
      await page.evaluate(() => document.activeElement.tagName),
      "H2",
    );
  };
  await filter("Week", "PLAN-03");
  await filter("Kind", "concept");
  await filter("Teaching role", "practise");
  await filter("Guidance", "guided");
  await open("Named volume");
  assert.match(await article.innerText(), /practise apply · guided/);
  assert.match(
    await article.innerText(),
    /Leave the layer and volume labels visible/,
  );
  assert.match(await article.innerText(), /course checkout/);
  assert.equal(
    await page.getByText("Week 3 evidence ↗").getAttribute("href"),
    "../plans/plan/PLAN-03/evidence.md",
  );
  await page.getByRole("checkbox").check();
  assert.equal(await article.locator("section").count(), 11);
  assert.match(
    await article.innerText(),
    /Unknown · introduce, assume, practice, assessment/,
  );
  await back();
  assert.equal(await search.inputValue(), "Named volume");
  assert.equal(await page.getByLabel("Guidance").inputValue(), "guided");
  assert.ok(await first.evaluate((e) => e === document.activeElement));
  await search.fill("Loopback address");
  assert.equal(await page.locator("output").innerText(), "0 results");
  await page.getByText("Reset all").click();
  await open("CONCEPT@TOPIC:networking//loopback-address");
  assert.match(await article.innerText(), /assume apply/);
  assert.match(await article.innerText(), /practise explain · guided/);
  assert.match(await article.innerText(), /check recognize · guided/);
  await page.getByText("Week 4 evidence ↗").waitFor();
  await back();
  await open("LVL@CMP:run-known-revision//run-command/basic");
  await page.getByText("Week 1 evidence ↗").waitFor();
  assert.match(await article.innerText(), /ACT@LAB-01/);
  await back();
  await page.getByText("CMP targets").click();
  assert.equal(
    await page.locator(".result").count(),
    data.catalogue.filter((r) => r.item.startsWith("CMP:")).length,
  );
  await open("CMP:inspect-stored-state");
  const weeks = await article.locator("section h4 a").evaluateAll((links) =>
    links.map((link) => new URLSearchParams(link.hash.slice(1)).get("item")),
  );
  assert.deepEqual(weeks, [...new Set(weeks)].sort());
  assert.ok(weeks.includes("PLAN-03") && weeks.includes("PLAN-07"));
  assert.match(await article.innerText(), /Staff supply the lookup/);
  await back();
  await page.getByText("Weekly problems").click();
  assert.equal(await page.locator(".result").count(), 11);
  await page.getByText("Week 7 pilot").click();
  await filter("Evidence", "Sample");
  await filter("Status", "proposed");
  assert.ok((await page.locator(".result").count()) > 0);
  await page.getByRole("button", { name: "Evidence gaps" }).click();
  assert.ok((await page.locator(".result").count()) > 0);
  await page.getByText("Reset all").click();
  const members = data.relations.filter((r) => r.kind === "member");
  const shared = members.find((r) =>
    members.some((s) => s.origin !== r.origin && s.target === r.target),
  );
  await search.fill(shared.target);
  for (const edge of members.filter((r) => r.target === shared.target)) {
    await filter("Topic", edge.origin);
    assert.equal(
      await page
        .locator(".result")
        .evaluateAll(
          (els, id) => els.filter((e) => e.id === id).length,
          shared.target,
        ),
      1,
    );
  }

  // Exercise a scoped absence even when no current week is marked reviewed.
  const dir = mkdtempSync(join(tmpdir(), "reviewed-"));
  t.after(() => rmSync(dir, { recursive: true, force: true }));
  data.weeks[10].reviewed.push("CONCEPT@TOPIC:networking//loopback-address");
  const file = join(dir, "reviewed.html");
  writeFileSync(
    file,
    readFileSync(path, "utf8").replace(
      /(id="dataset">).*?<\/script>/s,
      (_, prefix) =>
        prefix + JSON.stringify(data).replaceAll("<", "\\u003c") + "</script>",
    ),
  );
  await page.goto(pathToFileURL(file).href);
  await filter("Week", "PLAN-11");
  await filter("Review state", "Reviewed gap");
  await open("Loopback address");
  assert.match(
    await article.innerText(),
    /Reviewed gap · introduce, assume, practice, assessment/,
  );
  assert.deepEqual(errors, []);
});
