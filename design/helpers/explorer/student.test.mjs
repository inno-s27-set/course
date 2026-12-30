import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import test from "node:test";
import { pathToFileURL } from "node:url";
import { chromium } from "playwright";

test("a downloaded student explorer works offline with a keyboard", async (t) => {
  const dir = mkdtempSync(join(tmpdir(), "student-"));
  t.after(() => rmSync(dir, { recursive: true, force: true }));
  const file = join(dir, "explorer.html");
  const html = readFileSync("../../../students/views/explorer.html", "utf8");
  writeFileSync(file, html);
  const browser = await chromium.launch();
  t.after(() => browser.close());
  const page = await browser.newPage({
    offline: true,
    viewport: { width: 320, height: 640 },
  });
  page.setDefaultTimeout(3500);
  const requests = [];
  page.on("request", (r) => requests.push(r.url()));
  const url = pathToFileURL(file).href;
  await page.goto(url);
  const fits = async () =>
    assert.ok(await page.evaluate(() => document.body.scrollWidth <= innerWidth));
  const key = (k) => page.keyboard.press(k);
  const search = page.getByRole("searchbox");
  const button = (name) => page.getByRole("button", { name });
  const heading = page.locator("h1");
  const tabTo = async (locator) => {
    for (let i = 0; i < 20; i++) {
      if (await locator.evaluate((el) => el === document.activeElement)) return;
      await key("Tab");
    }
    assert.fail("Could not tab to " + locator);
  };
  await fits();
  await tabTo(search);
  await page.keyboard.type("named volume");
  await key("Tab");
  await key("Home");
  await key("ArrowDown");
  await key("ArrowDown");
  await key("ArrowDown");
  assert.equal(await page.getByRole("combobox", { name: "Week" }).inputValue(), "PLAN-03");
  await key("Tab");
  await key("p");
  assert.equal(await page.getByRole("combobox", { name: "Activity" }).inputValue(), "Practice");
  const named = button(/term named volume/i);
  await tabTo(named);
  await key("Enter");
  assert.equal(await heading.innerText(), "Named volume");
  assert.equal(await page.getByText("Wiki reference").getAttribute("href"), "../../wiki/containers/storage.md#named-volume");
  await tabTo(button(/practice week 3/i));
  await key("Enter");
  assert.equal(await heading.innerText(), "Week 3");
  await fits();
  assert.match(await page.locator("article").innerText(), /Verify the storage repair/);
  await key("Shift+Tab");
  await key("Shift+Tab");
  await key("Enter");
  assert.equal(await search.inputValue(), "named volume");
  assert.ok(await named.evaluate((el) => document.activeElement === el));
  await button("Topics").press("Enter");
  await button(/Where containers store data/).press("Enter");
  await button(/^Named volume/i).press("Enter");
  assert.equal(await heading.innerText(), "Named volume");
  await button(/Back to results/).press("Enter");
  await button("Clear filters").press("Enter");
  await page.keyboard.type("no-such-topic");
  await page.getByText("No matches").waitFor();
  await button("Show everything").press("Enter");
  await page.keyboard.type("two causes");
  await button("Skills").press("Enter");
  await button(/Explain why two causes fit/).press("Enter");
  assert.match(await page.locator("article").innerText(), /Independent\s+Week 7/i);
  await fits();
  assert.deepEqual(requests, [url]);

  // Revalidate the actual embedded bytes and check deterministic packaging.
  const input = join(dir, "snapshot.json");
  const payload = JSON.parse(await page.locator("#dataset").textContent());
  writeFileSync(input, JSON.stringify(payload));
  const check = () => execFileSync(process.execPath, [
    "build.mjs", "--student", input, "--check", "--output", file,
  ], { stdio: "pipe" });
  check();
  payload.weeks[0].answers = "PRIVATE_KEY";
  writeFileSync(input, JSON.stringify(payload));
  assert.throws(check, /Unexpected or missing fields/);
  writeFileSync(file, html.replace(/(id="dataset">).*?<\/script>/s, "$1{}</script>"));
  await page.reload();
  assert.match(await page.getByRole("alert").innerText(), /fresh copy/);
});
