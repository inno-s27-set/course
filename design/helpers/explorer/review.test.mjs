import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";
import { pathToFileURL } from "node:url";
import { chromium } from "playwright";

test("offline pilot, incomplete plan and defense agree with Markdown", async (t) => {
  const browser = await chromium.launch();
  t.after(() => browser.close());
  const page = await browser.newPage({ offline: true });
  page.setDefaultTimeout(4000);
  const file = pathToFileURL("../../views/explorer.html").href;
  const article = page.locator("article");
  const open = async (id) => {
    await page.goto(file + "#item=" + encodeURIComponent(id));
    await article.locator(":scope > small").filter({ hasText: id }).waitFor();
    const source = await article
      .locator(":scope > a")
      .first()
      .getAttribute("href");
    return readFileSync(new URL(source, file), "utf8");
  };
  const view = (name) => readFileSync("../../views/" + name + ".md", "utf8");

  const activity = await open("ACT@LAB-07//EX-02//inspect");
  assert.match(activity, /capture the switch/);
  assert.match(await article.innerText(), /capture the switch/);
  const level = "LVL@CMP:inspect-stored-state//query-psql/intermediate";
  assert.ok((await article.innerText()).includes(level));
  assert.ok(view("tools").includes(level));
  assert.match(await article.innerText(), /independent guidance/);

  await open("CHECK@QUIZ-05//q2");
  assert.match(await article.innerText(), /Target needs review/);
  assert.match(view("readiness"), /CHECK@QUIZ-05\/\/q2 target needs review/);
  const partial = await open("EX@LAB-05//EX-01");
  assert.ok(partial);
  assert.match(await article.innerText(), /No reviewed path available/);
  assert.match(view("readiness"), /EX@LAB-05\/\/EX-01 incomplete checkpoint/);

  const defense = await open("PLAN-11");
  assert.match(defense, /PLAN-10/);
  assert.match(await article.innerText(), /Follows PLAN-10/);
  assert.match(await article.innerText(), /order unknown/);
  await article
    .getByRole("link", { name: "PLAN-10", exact: true })
    .first()
    .click();
  await article
    .locator(":scope > small")
    .filter({ hasText: "PLAN-10" })
    .waitFor();
  assert.match(await article.innerText(), /Followed by PLAN-11/);
  assert.match(
    view("assessment"),
    /Week 10 investigation[\s\S]*Week 11 defense/,
  );
});
