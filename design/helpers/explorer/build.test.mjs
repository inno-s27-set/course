import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import {
  mkdtempSync,
  readdirSync,
  readFileSync,
  rmSync,
  writeFileSync,
} from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import test from "node:test";
import { pathToFileURL } from "node:url";
import { chromium } from "playwright";

test("the public fixture runs from a single deterministic file offline", async (t) => {
  const dir = mkdtempSync(join(tmpdir(), "explorer-"));
  t.after(() => rmSync(dir, { recursive: true, force: true }));
  const output = join(dir, "explorer.html");
  const build = (...args) =>
    execFileSync(
      process.execPath,
      ["build.mjs", "fixture.json", "--output", output, ...args],
      { stdio: "pipe" },
    );
  build();
  const html = readFileSync(output, "utf8");
  assert.deepEqual(readdirSync(dir), ["explorer.html"]);
  assert.doesNotMatch(html, /sourceMappingURL/);
  build("--check");
  build();
  assert.equal(readFileSync(output, "utf8"), html);

  const browser = await chromium.launch();
  t.after(() => browser.close());
  const page = await browser.newPage({ offline: true });
  const requests = [];
  page.on("request", (request) => requests.push(request.url()));
  const url = pathToFileURL(output).href;
  await page.goto(url);
  const fixture = JSON.parse(readFileSync("fixture.json", "utf8"));
  assert.equal(await page.evaluate(() => navigator.onLine), false);
  assert.deepEqual(requests, [url]);
  assert.equal(await page.evaluate(() => window.injected), undefined);
  assert.equal(await page.locator("b").count(), 0);
  assert.ok(
    (await page.locator("main").textContent()).includes(
      fixture.entities[0].title,
    ),
  );
  assert.deepEqual(
    JSON.parse(await page.locator("#dataset").textContent()),
    fixture,
  );

  for (const bad of ["{", '{"version":99}', '{"version":1}']) {
    writeFileSync(
      output,
      html.replace(/(id="dataset">).*?<\/script>/s, `$1${bad}</script>`),
    );
    await page.reload();
    assert.match(
      await page.getByRole("alert").textContent(),
      /damaged or incompatible/,
    );
  }
  assert.throws(() => build("--check"), /Stale/);
});
