// Kiểm thử đầu-cuối tab Sách trên bản tự host (web/index.html) với sách thật trong books/.
// Chạy: node tests/web/book.e2e.mjs        (cần Playwright: npm i -g playwright, có Chromium)
import { spawn } from "node:child_process";
import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";
import path from "node:path";
import assert from "node:assert/strict";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const BOOK = path.join(ROOT, "books/ielts_target_5_0");
const PORT = 8000 + Math.floor(Math.random() * 900);

function loadPlaywright(){
  for(const base of [import.meta.url, "file:///opt/node-tools/node_modules/", path.join(process.execPath, "../../lib/node_modules/")]){
    try{ return createRequire(base)("playwright"); }catch(e){ /* thử chỗ khác */ }
  }
  console.log("SKIP: chưa cài Playwright"); process.exit(0);
}
const { chromium } = loadPlaywright();

const server = spawn("python3", [path.join(ROOT, "web/serve.py"), "--port", String(PORT)], { stdio: "ignore" });
const stop = () => { try{ server.kill(); }catch(e){} };
process.on("exit", stop);
await new Promise(r => setTimeout(r, 800));

const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 390, height: 844 } });
const page = await ctx.newPage();
const errors = [];
page.on("pageerror", e => errors.push(e.message));
let pdfBytes = 0;
page.on("response", r => { if(r.url().endsWith(".pdf") && r.status() < 300) pdfBytes += Number(r.headers()["content-length"] || 0); });

const step = async (name, fn) => { process.stdout.write("· " + name + " … "); await fn(); console.log("ok"); };
// Thẻ IELTS Target 5.0 trong danh sách sách (Giai đoạn 0 đứng trước nó)
const targetCard = () => page.locator("#p-book .bk-lib", { has: page.locator("h3", { hasText: /^IELTS Target 5\.0$/ }) });
const URL0 = `http://localhost:${PORT}/web/index.html`;

try{
  await step("mở app, đặt tên học viên, các tab cũ vẫn chạy", async () => {
    await page.goto(URL0);
    await page.fill("#suName", "E2E Học Viên");
    await page.click("#suSave");
    for(const tab of ["road", "practice", "res", "docs", "prog", "today"]){
      await page.click(`nav button[data-go="${tab}"]`);
      assert.ok(await page.isVisible("#p-" + tab), tab);
    }
    assert.ok((await page.locator("#tBlocks .blk").count()) > 0);
  });

  await step("menu Sách: danh sách sách kèm trình độ và thời lượng", async () => {
    await page.click('nav button[data-go="book"]');
    await page.waitForSelector("#p-book .bk-lib");
    const lib = await page.textContent("#p-book");
    assert.match(lib, /IELTS Target 5\.0/);
    assert.match(lib, /Band 3\.5 → 5\.0/);
    assert.match(lib, /Khoảng 4–5,5 tháng/);
    assert.match(lib, /Cambridge IELTS 20 General Training/);          // sách trong lộ trình chưa nhập
    assert.match(lib, /Chưa nhập vào app/);
    // Giai đoạn 0 đứng trước IELTS Target 5.0 trong nhóm IELTS: A1 chưa có sách, A2 đã nhập; sách từ vựng học song song
    // (Oxford Word Skills Basic, đợt 26) đứng ngay trước IELTS Target 5.0
    const titles = await page.locator("#p-book .bk-lib h3").allTextContents();
    assert.deepEqual(titles.slice(0, 4), ["English Unlimited A1 Starter", "English Unlimited A2 Elementary", "Oxford Word Skills Basic", "IELTS Target 5.0"]);
    assert.match(await page.locator("#p-book .bk-lib").first().textContent(), /Chưa nhập vào app/);
  });

  await step("chi tiết sách: đủ section, unit, 120 phiên và phiên kế tiếp", async () => {
    await targetCard().locator(".btn-primary").click();
    await page.waitForSelector("#p-book .bk-next");
    assert.match(await page.textContent("#p-book .bk-next"), /Unit 1 · Speaking & Vocabulary/);
    assert.equal(await page.locator("#p-book .bk-unit").count(), 21);  // 15 unit + 3 review + 3 test
    assert.equal(await page.locator("#p-book .bk-row").count(), 120);
    assert.equal(await page.locator("#p-book .phase-head").count(), 3);
  });

  await step("Unit 1 có 17 video bài giảng đủ sáu phần, xếp như trong sách, mở video từ thẻ unit", async () => {
    const u1 = page.locator("#p-book .bk-unit", { hasText: "Unit 1 · Life" });
    assert.equal(await u1.locator(".bk-vids button").count(), 17);
    assert.deepEqual(await u1.locator(".bk-vgroup-t").allTextContents(),
      ["Speaking & Vocabulary", "Listening", "Reading", "Writing", "Consolidation", "Exam practice"]);
    assert.match(await u1.locator(".bk-vgroup").last().textContent(), /Exam practice: Listening[\s\S]*Exam practice: Reading/);
    assert.match(await u1.locator(".bk-vgroup").first().textContent(),
      /Speaking 1[\s\S]*Speaking 2[\s\S]*Speaking practice 1[\s\S]*Speaking practice 2[\s\S]*Speaking practice 3[\s\S]*Speaking practice 4[\s\S]*Vocabulary 1–3/);
    assert.match(await u1.locator(".bk-vids").textContent(), /Writing 1: organizing your writing[\s\S]*Writing 2: types of letter[\s\S]*Writing 3: organizing points/);
    await u1.locator(".bk-vids button").first().click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 1 · Speaking & Vocabulary/);
    assert.equal(await page.locator("#p-book video").count(), 7);                 // + 4 video luyện nói thêm (hỏi đáp, thi thử)
    const src = await page.locator("#p-book video").first().getAttribute("src");
    assert.match(src, /books\/ielts_target_5_0\/lessons\/U01-speaking-1\.mp4$/);
    const got = await page.evaluate(async u => {
      const r = await fetch(u, { headers: { Range: "bytes=0-99" } });
      return [r.status, (await r.arrayBuffer()).byteLength];
    }, src);
    assert.deepEqual(got, [206, 100]);                                  // tua được: máy chủ trả từng đoạn
    const v1 = page.locator("#p-book .bk-video").first();
    assert.equal(await v1.locator(".bk-chaps button").count(), 8);
    // Chromium của Playwright không có H.264: app phải báo rõ thay vì im lặng; trình duyệt thật thì phát được
    const mp4 = await page.evaluate(() => document.createElement("video").canPlayType('video/mp4; codecs="avc1.64001F, mp4a.40.2"'));
    if(!mp4) assert.match(await v1.locator(".bk-msg").textContent(), /không phát được video MP4/);
    else await page.waitForFunction(() => document.querySelector("#p-book video").duration > 60, null, { timeout: 15000 });
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
    // 4 video luyện nói thêm (hỏi đáp qua lại, thi thử) mở từ thẻ unit, trong phiên Speaking & Vocabulary
    await page.locator("#p-book .bk-unit", { hasText: "Unit 1 · Life" }).locator(".bk-vids button", { hasText: "Speaking practice 4" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 1 · Speaking & Vocabulary/);
    const practice = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(practice.filter(f => f.includes("practice")),
      ["U01-speaking-practice.mp4", "U01-speaking-practice-2.mp4", "U01-speaking-practice-3.mp4", "U01-speaking-practice-4.mp4"]);
    const p4 = page.locator("#lesson-U01-speaking-practice-4");
    assert.match(await p4.locator(".bk-vid-t").textContent(), /Speaking practice 4: daily life, names, photos/);
    assert.ok(await p4.locator(".bk-chaps button").count() >= 5);
    const p4src = await p4.locator("video").getAttribute("src");
    assert.equal(await page.evaluate(async u => (await fetch(u, { headers: { Range: "bytes=0-99" } })).status, p4src), 206);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
    // video Writing mở đúng phiên Writing của Unit 1
    await page.locator("#p-book .bk-unit", { hasText: "Unit 1 · Life" }).locator(".bk-vids button", { hasText: "Writing 1" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 1 · Writing/);
    assert.equal(await page.locator("#p-book video").count(), 3);
    assert.match(await page.locator("#p-book video").first().getAttribute("src"), /lessons\/U01-writing-1\.mp4$/);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
    // video luyện đề mở phiên Consolidation & Exam practice: một video ôn tập + hai video luyện đề
    await page.locator("#p-book .bk-unit", { hasText: "Unit 1 · Life" }).locator(".bk-vids button", { hasText: "Exam practice: Listening" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 1 · Consolidation & Exam practice/);
    const srcs = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs, ["U01-consolidation.mp4", "U01-exam-listening.mp4", "U01-exam-reading.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
  });

  await step("Unit 2 có 16 video đủ sáu phần (+ 4 video luyện nói thêm); nút Listening mở phiên Listening có 3 video", async () => {
    const u2 = page.locator("#p-book .bk-unit", { hasText: "Unit 2 · Learning" });
    assert.equal(await u2.locator(".bk-vids button").count(), 16);
    assert.deepEqual(await u2.locator(".bk-vgroup-t").allTextContents(),
      ["Speaking & Vocabulary", "Listening", "Reading", "Writing", "Consolidation", "Exam practice"]);
    assert.match(await u2.locator(".bk-vgroup").first().textContent(),
      /Vocabulary 1 & Speaking 1[\s\S]*Speaking 2 & Vocabulary 2[\s\S]*Speaking practice 1[\s\S]*Speaking practice 2[\s\S]*Speaking practice 3[\s\S]*Speaking practice 4/);
    // 4 video luyện nói thêm (đợt 24) mở từ thẻ unit, trong phiên Speaking & Vocabulary
    await u2.locator(".bk-vids button", { hasText: "Speaking practice 1" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 2 · Speaking & Vocabulary/);
    const sv = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(sv, ["U02-speaking-1.mp4", "U02-speaking-2.mp4", "U02-speaking-practice.mp4",
      "U02-speaking-practice-2.mp4", "U02-speaking-practice-3.mp4", "U02-speaking-practice-4.mp4"]);
    assert.ok(await page.locator("#lesson-U02-speaking-practice .bk-chaps button").count() >= 5);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
    await u2.locator(".bk-vids button", { hasText: "Listening 2: practise listening" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 2 · Listening/);
    const srcs = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs, ["U02-listening-1.mp4", "U02-listening-2.mp4", "U02-listening-3.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
  });

  await step("Unit 3 có 15 video đủ sáu phần (+ 4 video luyện nói thêm); nút Writing 2 mở phiên Writing", async () => {
    const u3 = page.locator("#p-book .bk-unit", { hasText: "Unit 3 · Work" });
    assert.equal(await u3.locator(".bk-vids button").count(), 15);
    assert.deepEqual(await u3.locator(".bk-vgroup-t").allTextContents(),
      ["Speaking & Vocabulary", "Listening", "Reading", "Writing", "Consolidation", "Exam practice"]);
    assert.match(await u3.locator(".bk-vgroup").first().textContent(),
      /Speaking 1 & Vocabulary 1[\s\S]*Speaking 2[\s\S]*Speaking practice 1[\s\S]*Speaking practice 2[\s\S]*Speaking practice 3[\s\S]*Speaking practice 4/);
    // 4 video luyện nói thêm (đợt 25) mở từ thẻ unit, trong phiên Speaking & Vocabulary
    await u3.locator(".bk-vids button", { hasText: "Speaking practice 4" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 3 · Speaking & Vocabulary/);
    const sv = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(sv, ["U03-speaking-1.mp4", "U03-speaking-2.mp4", "U03-speaking-practice.mp4",
      "U03-speaking-practice-2.mp4", "U03-speaking-practice-3.mp4", "U03-speaking-practice-4.mp4"]);
    assert.ok(await page.locator("#lesson-U03-speaking-practice-4 .bk-chaps button").count() >= 5);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
    await u3.locator(".bk-vids button", { hasText: "a letter of application" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 3 · Writing/);
    const srcs = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs, ["U03-writing-1.mp4", "U03-writing-2.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
  });

  await step("Unit 4 có 11 video đủ sáu phần (đợt 31, có hình trong sách); nút Exam practice: Writing mở phiên Consolidation & Exam practice", async () => {
    const u4 = page.locator("#p-book .bk-unit", { hasText: "Unit 4 · Achievements" });
    assert.equal(await u4.locator(".bk-vids button").count(), 11);
    assert.deepEqual(await u4.locator(".bk-vgroup-t").allTextContents(),
      ["Speaking & Vocabulary", "Listening", "Reading", "Writing", "Consolidation", "Exam practice"]);
    await u4.locator(".bk-vids button", { hasText: "Exam practice: Writing" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 4 · Consolidation & Exam practice/);
    const srcs = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs, ["U04-consolidation.mp4", "U04-exam-reading.mp4", "U04-exam-writing.mp4"]);
    assert.ok(await page.locator("#lesson-U04-exam-writing .bk-chaps button").count() >= 5);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
  });

  await step("Unit 5 có 11 video đủ sáu phần (đợt 35: hình trong sách, đáp án hiện sau), từ 5 phút; nút Exam practice: Listening mở phiên Consolidation & Exam practice", async () => {
    const u5 = page.locator("#p-book .bk-unit", { hasText: "Unit 5 · Thoughts" });
    assert.equal(await u5.locator(".bk-vids button").count(), 11);
    assert.deepEqual(await u5.locator(".bk-vgroup-t").allTextContents(),
      ["Speaking & Vocabulary", "Listening", "Reading", "Writing", "Consolidation", "Exam practice"]);
    const labels = await u5.locator(".bk-vids button").allTextContents();
    assert.ok(labels.every(t => { const m = t.match(/· (\d+):\d\d$/); return m && +m[1] >= 5; }), "video Unit 5 từ 5 phút: " + labels);
    await u5.locator(".bk-vids button", { hasText: "Exam practice: Listening" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 5 · Consolidation & Exam practice/);
    const srcs = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs, ["U05-consolidation.mp4", "U05-exam-listening.mp4", "U05-exam-reading.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
  });

  await step("Unit 6 có 11 video đủ sáu phần (đợt 51: hình trong sách, đáp án hiện sau, phụ đề bài nghe), từ 5 phút; nút Exam practice: Listening mở phiên Consolidation & Exam practice", async () => {
    const u6 = page.locator("#p-book .bk-unit", { hasText: "Unit 6 · Place" });
    assert.equal(await u6.locator(".bk-vids button").count(), 11);
    assert.deepEqual(await u6.locator(".bk-vgroup-t").allTextContents(),
      ["Speaking & Vocabulary", "Listening", "Reading", "Writing", "Consolidation", "Exam practice"]);
    const labels = await u6.locator(".bk-vids button").allTextContents();
    assert.ok(labels.every(t => { const m = t.match(/· (\d+):\d\d$/); return m && +m[1] >= 5; }), "video Unit 6 từ 5 phút: " + labels);
    await u6.locator(".bk-vids button", { hasText: "Exam practice: Listening — a lecture" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 6 · Consolidation & Exam practice/);
    const srcs = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs, ["U06-consolidation.mp4", "U06-exam-listening-1.mp4", "U06-exam-listening-2.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
  });

  await step("Unit 7 có 11 video đủ sáu phần (đợt 52: hình trong sách, đáp án hiện sau, phụ đề bài nghe), từ 5 phút; nút Reading 2 mở phiên Reading, nút Exam practice: Reading 2 mở phiên Consolidation & Exam practice", async () => {
    const u7 = page.locator("#p-book .bk-unit", { hasText: "Unit 7 · Movement" });
    assert.equal(await u7.locator(".bk-vids button").count(), 11);
    assert.deepEqual(await u7.locator(".bk-vgroup-t").allTextContents(),
      ["Speaking & Vocabulary", "Listening", "Reading", "Writing", "Consolidation", "Exam practice"]);
    const labels = await u7.locator(".bk-vids button").allTextContents();
    assert.ok(labels.every(t => { const m = t.match(/· (\d+):\d\d$/); return m && +m[1] >= 5; }), "video Unit 7 từ 5 phút: " + labels);
    await u7.locator(".bk-vids button", { hasText: "Reading 2: practise" }).click();   // không lẫn với Exam practice: Reading 2
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 7 · Reading/);
    const srcs = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs, ["U07-reading-1.mp4", "U07-reading-2.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
    await u7.locator(".bk-vids button", { hasText: "Exam practice: Reading 2" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 7 · Consolidation & Exam practice/);
    const srcs2 = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs2, ["U07-consolidation.mp4", "U07-exam-reading-1.mp4", "U07-exam-reading-2.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
  });

  await step("Unit 8 có 11 video đủ sáu phần (đợt 53: hình trong sách, đáp án hiện sau, phụ đề bài nghe), từ 5 phút; nút Listening 2 mở phiên Listening, nút Reading 3 mở phiên Reading, nút Exam practice: Writing 1 mở phiên Consolidation & Exam practice", async () => {
    const u8 = page.locator("#p-book .bk-unit", { hasText: "Unit 8 · Time" });
    assert.equal(await u8.locator(".bk-vids button").count(), 11);
    assert.deepEqual(await u8.locator(".bk-vgroup-t").allTextContents(),
      ["Speaking & Vocabulary", "Listening", "Reading", "Writing", "Consolidation", "Exam practice"]);
    const labels = await u8.locator(".bk-vids button").allTextContents();
    assert.ok(labels.every(t => { const m = t.match(/· (\d+):\d\d$/); return m && +m[1] >= 5; }), "video Unit 8 từ 5 phút: " + labels);
    await u8.locator(".bk-vids button", { hasText: "Listening 2: practise" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 8 · Listening/);
    const srcs = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs, ["U08-listening-1.mp4", "U08-listening-2.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
    await u8.locator(".bk-vids button", { hasText: "Reading 3: practising completing a summary" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 8 · Reading/);
    const srcs2 = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs2, ["U08-reading-1.mp4", "U08-reading-2.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
    await u8.locator(".bk-vids button", { hasText: "Exam practice: Writing 1" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 8 · Consolidation & Exam practice/);
    const srcs3 = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs3, ["U08-consolidation.mp4", "U08-exam-writing-1.mp4", "U08-exam-writing-2.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
  });

  await step("Unit 9 có 12 video đủ sáu phần (đợt 54: hình trong sách, đáp án hiện sau, phụ đề bài nghe), từ 5 phút; nút video mở đúng phiên", async () => {
    const u9 = page.locator("#p-book .bk-unit", { hasText: "Unit 9 · Money" });
    assert.equal(await u9.locator(".bk-vids button").count(), 12);
    assert.deepEqual(await u9.locator(".bk-vgroup-t").allTextContents(),
      ["Speaking & Vocabulary", "Listening", "Reading", "Writing", "Consolidation", "Exam practice"]);
    const labels = await u9.locator(".bk-vids button").allTextContents();
    assert.ok(labels.every(t => { const m = t.match(/· (\d+):\d\d$/); return m && +m[1] >= 5; }), "video Unit 9 từ 5 phút: " + labels);
    await u9.locator(".bk-vids button", { hasText: "Listening 2B: the whole survey" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 9 · Listening/);
    const srcs1 = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs1, ["U09-listening-1.mp4", "U09-listening-2.mp4", "U09-listening-3.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
    await u9.locator(".bk-vids button", { hasText: "Reading 2:" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 9 · Reading/);
    const srcs2 = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs2, ["U09-reading-1.mp4", "U09-reading-2.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
    await u9.locator(".bk-vids button", { hasText: "Writing 2:" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 9 · Writing/);
    const srcs3 = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs3, ["U09-writing-1.mp4", "U09-writing-2.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
    await u9.locator(".bk-vids button", { hasText: "Exam practice: Listening 2" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 9 · Consolidation & Exam practice/);
    const srcs5 = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs5, ["U09-consolidation.mp4", "U09-exam-listening-1.mp4", "U09-exam-listening-2.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
  });

  await step("Unit 10 có 13 video đủ sáu phần (đợt 55: hình trong sách, đáp án hiện sau, phụ đề bài nghe), từ 5 phút; nút video mở đúng phiên", async () => {
    const u10 = page.locator("#p-book .bk-unit", { hasText: "Unit 10 · Feelings" });
    assert.equal(await u10.locator(".bk-vids button").count(), 13);
    assert.deepEqual(await u10.locator(".bk-vgroup-t").allTextContents(),
      ["Speaking & Vocabulary", "Listening", "Reading", "Writing", "Consolidation", "Exam practice"]);
    const labels = await u10.locator(".bk-vids button").allTextContents();
    assert.ok(labels.every(t => { const m = t.match(/· (\d+):\d\d$/); return m && +m[1] >= 5; }), "video Unit 10 từ 5 phút: " + labels);
    await u10.locator(".bk-vids button", { hasText: "Listening 3: practise classifying" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 10 · Listening/);
    const srcs1 = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs1, ["U10-listening-1.mp4", "U10-listening-2.mp4", "U10-listening-3.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
    await u10.locator(".bk-vids button", { hasText: "Reading 3:" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 10 · Reading/);
    const srcs2 = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs2, ["U10-reading-1.mp4", "U10-reading-2.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
    await u10.locator(".bk-vids button", { hasText: "the letter" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 10 · Writing/);
    const srcs3 = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs3, ["U10-writing-1.mp4", "U10-writing-2.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
    await u10.locator(".bk-vids button", { hasText: "Exam practice: Reading 2" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 10 · Consolidation & Exam practice/);
    const srcs5 = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs5, ["U10-consolidation.mp4", "U10-exam-reading-1.mp4", "U10-exam-reading-2.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
  });

  await step("Unit 11 có 13 video đủ sáu phần (đợt 56: hình trong sách, đáp án hiện sau, phụ đề bài nghe), từ 5 phút; nút video mở đúng phiên", async () => {
    const u11 = page.locator("#p-book .bk-unit", { hasText: "Unit 11 · Health" });
    assert.equal(await u11.locator(".bk-vids button").count(), 13);
    assert.deepEqual(await u11.locator(".bk-vgroup-t").allTextContents(),
      ["Speaking & Vocabulary", "Listening", "Reading", "Writing", "Consolidation", "Exam practice"]);
    const labels = await u11.locator(".bk-vids button").allTextContents();
    assert.ok(labels.every(t => { const m = t.match(/· (\d+):\d\d$/); return m && +m[1] >= 5; }), "video Unit 11 từ 5 phút: " + labels);
    await u11.locator(".bk-vids button", { hasText: "Listening 2: practice with flow charts" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 11 · Listening/);
    const srcs1 = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs1, ["U11-listening-1.mp4", "U11-listening-2.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
    await u11.locator(".bk-vids button", { hasText: "Reading 3:" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 11 · Reading/);
    const srcs2 = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs2, ["U11-reading-1.mp4", "U11-reading-2.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
    await u11.locator(".bk-vids button", { hasText: "Writing 2: nouns that help" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 11 · Writing/);
    const srcs3 = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs3, ["U11-writing-1.mp4", "U11-writing-2.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
    await u11.locator(".bk-vids button", { hasText: "Exam Practice, Writing E–F" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 11 · Consolidation & Exam practice/);
    const srcs5 = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs5, ["U11-consolidation-1.mp4", "U11-consolidation-2.mp4", "U11-exam-writing-1.mp4", "U11-exam-writing-2.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
  });

  await step("Unit 12 có 18 video đủ sáu phần (đợt 57: hình trong sách, đáp án hiện sau, phụ đề bài nghe), từ 5 phút; nút video mở đúng phiên", async () => {
    const u12 = page.locator("#p-book .bk-unit", { hasText: "Unit 12 · Nature" });
    assert.equal(await u12.locator(".bk-vids button").count(), 18);
    assert.deepEqual(await u12.locator(".bk-vgroup-t").allTextContents(),
      ["Speaking & Vocabulary", "Listening", "Reading", "Writing", "Consolidation", "Exam practice"]);
    const labels = await u12.locator(".bk-vids button").allTextContents();
    assert.ok(labels.every(t => { const m = t.match(/· (\d+):\d\d$/); return m && +m[1] >= 5; }), "video Unit 12 từ 5 phút: " + labels);
    await u12.locator(".bk-vids button", { hasText: "Listening 4B: hurricanes and floods" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 12 · Listening/);
    const srcs1 = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs1, ["U12-listening-1.mp4", "U12-listening-2.mp4", "U12-listening-3.mp4", "U12-listening-4.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
    await u12.locator(".bk-vids button", { hasText: "Reading 3B–E: summary, true – false – not given" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 12 · Reading/);
    const srcs2 = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs2, ["U12-reading-1.mp4", "U12-reading-2.mp4", "U12-reading-3.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
    await u12.locator(".bk-vids button", { hasText: "Writing 3: the two main paragraphs" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 12 · Writing/);
    const srcs3 = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs3, ["U12-writing-1.mp4", "U12-writing-2.mp4", "U12-writing-3.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
    await u12.locator(".bk-vids button", { hasText: "Exam Practice, Listening C: avalanches" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 12 · Consolidation & Exam practice/);
    const srcs5 = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs5, ["U12-consolidation-1.mp4", "U12-consolidation-2.mp4", "U12-exam-listening-1.mp4", "U12-exam-listening-2.mp4", "U12-exam-listening-3.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
  });

  await step("Unit 13 có 17 video đủ sáu phần (đợt 58: hình trong sách, đáp án hiện sau, phụ đề bài nghe), từ 5 phút; nút video mở đúng phiên", async () => {
    const u13 = page.locator("#p-book .bk-unit", { hasText: "Unit 13 · Construction" });
    assert.equal(await u13.locator(".bk-vids button").count(), 17);
    assert.deepEqual(await u13.locator(".bk-vgroup-t").allTextContents(),
      ["Speaking & Vocabulary", "Listening", "Reading", "Writing", "Consolidation", "Exam practice"]);
    const labels = await u13.locator(".bk-vids button").allTextContents();
    assert.ok(labels.every(t => { const m = t.match(/· (\d+):\d\d$/); return m && +m[1] >= 5; }), "video Unit 13 từ 5 phút: " + labels);
    await u13.locator(".bk-vids button", { hasText: "Listening 3: the Millennium Dome" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 13 · Listening/);
    const srcs1 = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs1, ["U13-listening-1.mp4", "U13-listening-2.mp4", "U13-listening-3.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
    await u13.locator(".bk-vids button", { hasText: "Reading 3: numbers, benefits and problems" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 13 · Reading/);
    const srcs2 = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs2, ["U13-reading-1.mp4", "U13-reading-2.mp4", "U13-reading-3.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
    await u13.locator(".bk-vids button", { hasText: "Writing 3: correct the letter" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 13 · Writing/);
    const srcs3 = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs3, ["U13-writing-1.mp4", "U13-writing-2.mp4", "U13-writing-3.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
    await u13.locator(".bk-vids button", { hasText: "Exam practice: Reading 2, paragraphs and summary" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 13 · Consolidation & Exam practice/);
    const srcs5 = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs5, ["U13-consolidation-1.mp4", "U13-consolidation-2.mp4", "U13-exam-reading-1.mp4", "U13-exam-reading-2.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
  });

  await step("Unit 14 có 19 video đủ sáu phần (đợt 59: hình trong sách, đáp án hiện sau, phụ đề bài nghe), từ 5 phút; nút video mở đúng phiên", async () => {
    const u14 = page.locator("#p-book .bk-unit", { hasText: "Unit 14 · Technology" });
    assert.equal(await u14.locator(".bk-vids button").count(), 19);
    assert.deepEqual(await u14.locator(".bk-vgroup-t").allTextContents(),
      ["Speaking & Vocabulary", "Listening", "Reading", "Writing", "Consolidation", "Exam practice"]);
    const labels = await u14.locator(".bk-vids button").allTextContents();
    assert.ok(labels.every(t => { const m = t.match(/· (\d+):\d\d$/); return m && +m[1] >= 5; }), "video Unit 14 từ 5 phút: " + labels);
    await u14.locator(".bk-vids button", { hasText: "Listening 2: the space shuttle and ovens" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 14 · Listening/);
    const srcs1 = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs1, ["U14-listening-1.mp4", "U14-listening-2.mp4", "U14-listening-3.mp4", "U14-listening-4.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
    await u14.locator(".bk-vids button", { hasText: "Reading 3: key vocabulary, prepositions" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 14 · Reading/);
    const srcs2 = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs2, ["U14-reading-1.mp4", "U14-reading-2.mp4", "U14-reading-3.mp4", "U14-reading-4.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
    await u14.locator(".bk-vids button", { hasText: "Writing 2: add your own example" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 14 · Writing/);
    const srcs3 = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs3, ["U14-writing-1.mp4", "U14-writing-2.mp4", "U14-writing-3.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
    await u14.locator(".bk-vids button", { hasText: "Exam practice: Writing 2, write and check" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 14 · Consolidation & Exam practice/);
    const srcs5 = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs5, ["U14-consolidation-1.mp4", "U14-consolidation-2.mp4", "U14-exam-writing-1.mp4", "U14-exam-writing-2.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
  });

  await step("Unit 15 có 28 video đủ sáu phần (đợt 60: hình trong sách, đáp án hiện sau, phụ đề bài nghe), từ 5 phút; nút video mở đúng phiên", async () => {
    const u15 = page.locator("#p-book .bk-unit", { hasText: "Unit 15 · Society" });
    assert.equal(await u15.locator(".bk-vids button").count(), 28);
    assert.deepEqual(await u15.locator(".bk-vgroup-t").allTextContents(),
      ["Speaking & Vocabulary", "Listening", "Reading", "Writing", "Consolidation", "Exam practice"]);
    const labels = await u15.locator(".bk-vids button").allTextContents();
    assert.ok(labels.every(t => { const m = t.match(/· (\d+):\d\d$/); return m && +m[1] >= 5; }), "video Unit 15 từ 5 phút: " + labels);
    await u15.locator(".bk-vids button", { hasText: "Listening 3: transfer and check" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 15 · Listening/);
    const srcs1 = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs1, ["U15-listening-1.mp4", "U15-listening-2.mp4", "U15-listening-3.mp4", "U15-listening-4.mp4", "U15-listening-5.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
    await u15.locator(".bk-vids button", { hasText: "Reading 3: key vocabulary, passive -ing" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 15 · Reading/);
    const srcs2 = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs2, ["U15-reading-1.mp4", "U15-reading-2.mp4", "U15-reading-3.mp4", "U15-reading-4.mp4", "U15-reading-5.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
    await u15.locator(".bk-vids button", { hasText: "Writing 3: choosing the best lines (2)" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 15 · Writing/);
    const srcs3 = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs3, ["U15-writing-1.mp4", "U15-writing-2.mp4", "U15-writing-3.mp4", "U15-writing-4.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
    await u15.locator(".bk-vids button", { hasText: "Exam practice: Writing 2, a composition about prison" }).click();
    await page.waitForSelector("#p-book .bk-video");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 15 · Consolidation & Exam practice/);
    const srcs5 = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(srcs5, ["U15-consolidation-1.mp4", "U15-consolidation-2.mp4", "U15-consolidation-3.mp4", "U15-exam-listening-1.mp4", "U15-exam-listening-2.mp4", "U15-exam-reading-1.mp4", "U15-exam-reading-2.mp4", "U15-exam-writing-1.mp4", "U15-exam-writing-2.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
  });

  await step("mở phiên, xem trang sách qua đoạn PDF nhỏ", async () => {
    await page.click("#p-book .bk-next .btn-primary");
    await page.click("#p-book .bk-act .btn-primary");
    await page.waitForFunction(() => {
      const c = document.querySelector(".bk-viewer canvas");
      const m = document.querySelector(".bk-viewer .bk-msg");
      return c && c.width > 100 && m && m.hidden;
    }, null, { timeout: 30000 });
    assert.match(await page.textContent(".bk-vfoot"), /Trang 10 trong sách/);
    await page.click(".bk-vfoot button:last-child");           // trang sau
    await page.waitForFunction(() => /Trang 11/.test(document.querySelector(".bk-vfoot").textContent));
    assert.ok(pdfBytes < 15e6, "tải quá nhiều PDF: " + pdfBytes);
    // phóng to / thu nhỏ: cỡ trang đổi theo mức %, thu nhỏ được dưới mức vừa khung, phím 0 về 100%
    const cw = () => page.evaluate(() => document.querySelector(".bk-viewer canvas").getBoundingClientRect().width);
    const zl = () => page.textContent(".bk-vbar .bk-zoom");
    const w0 = await cw();
    assert.equal(await zl(), "100%");
    await page.click('.bk-vbar button[aria-label="Phóng to"]');
    await page.click('.bk-vbar button[aria-label="Phóng to"]');
    assert.equal(await zl(), "150%");
    await page.waitForFunction(w => document.querySelector(".bk-viewer canvas").getBoundingClientRect().width > w * 1.45, w0);
    await page.keyboard.press("0");
    await page.click('.bk-vbar button[aria-label="Thu nhỏ"]');
    await page.click('.bk-vbar button[aria-label="Thu nhỏ"]');
    assert.equal(await zl(), "50%");
    assert.ok(await page.isDisabled('.bk-vbar button[aria-label="Thu nhỏ"]'));
    await page.waitForFunction(w => document.querySelector(".bk-viewer canvas").getBoundingClientRect().width < w * 0.55, w0);
    await page.click('.bk-vbar button[aria-label="Vừa khung"]');
    await page.waitForFunction(w => Math.abs(document.querySelector(".bk-viewer canvas").getBoundingClientRect().width - w) < 2, w0);
    await page.click(".bk-vbar button:last-child");            // đóng
  });

  await step("hoàn thành phiên: cộng giờ học, chuyển sang phiên kế tiếp", async () => {
    await page.click("#p-book .card button.btn-primary >> text=Bắt đầu phiên");
    await page.fill("#bkMin", "60");
    await page.fill("#bkNote", "e2e");
    await page.click("text=Hoàn thành phiên");
    await page.waitForSelector("#p-book .bk-next");
    assert.match(await page.textContent("#p-book .bk-next"), /Unit 1 · Listening/);
    const hours = await page.evaluate(() => { const d = new Date(); const k = d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); return S.hours[k]; });
    assert.equal(hours, 1);
  });

  await step("chọn học tự do Unit 7, rồi quay về theo lộ trình", async () => {
    await page.locator("#p-book .bk-unit", { hasText: "Unit 7 · Movement" }).locator("button.btn").first().click();
    await page.waitForSelector("#p-book .bk-act");
    assert.match(await page.textContent("#p-book .reader-title"), /Unit 7 · Speaking & Vocabulary/);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
    assert.match(await page.textContent("#p-book .bk-next"), /unit tự chọn[\s\S]*Unit 7 · Speaking/);
    await page.click("#p-book .bk-next >> text=Quay về theo lộ trình");
    await page.waitForFunction(() => /Unit 1 · Listening/.test(document.querySelector("#p-book .bk-next").textContent));
  });

  await step("phiên Listening phát được audio", async () => {
    await page.click("#p-book .bk-next .btn-primary");
    await page.waitForFunction(() => { const a = document.querySelector("#p-book audio"); return a && a.duration > 0; }, null, { timeout: 15000 });
    await page.click("#p-book .bk-ctl >> text=+5s");
    assert.ok(await page.evaluate(() => document.querySelector("#p-book audio").currentTime) >= 4.9);
    await page.click("#p-book .reader-bar button");
  });

  await step("lặp khi nghe: lặp track, lặp cả danh sách, đoạn A–B, hẹn giờ dừng, lặp chương video", async () => {
    await page.click("#p-book .bk-next .btn-primary");
    await page.waitForFunction(() => { const a = document.querySelector("#p-book audio"); return a && a.duration > 0; }, null, { timeout: 15000 });
    const bar = page.locator("#p-book .bk-audio");
    assert.deepEqual(await bar.locator(".bk-rep .seg button").allTextContents(), ["Tắt", "Track này", "Cả 3 track"]);
    assert.equal(await bar.locator('.bk-rep button[aria-pressed="true"]').textContent(), "Tắt");
    const audio = fn => page.evaluate(fn);
    const playNearEnd = async () => {
      await page.waitForFunction(() => document.querySelector("#p-book audio").duration > 1);   // track mới đã tải xong độ dài
      await audio(() => { const a = document.querySelector("#p-book audio"); a.muted = true; a.currentTime = a.duration - 0.4; return a.play(); });
    };
    const playingTrack = i => page.waitForFunction(i => {
      const a = document.querySelector("#p-book audio"), bs = [...document.querySelectorAll("#p-book .bk-audio .bk-tracks button")];
      return bs[i].getAttribute("aria-pressed") === "true" && !a.paused && a.currentTime < 5;
    }, i, { timeout: 15000 });
    const laps = async () => Number(((await bar.locator(".bk-rep-info").textContent()).match(/Đã nghe hết (\d+) lượt/) || [0, 0])[1]);

    // lặp track này: hết track thì phát lại chính nó từ đầu, đếm một lượt
    await bar.locator(".bk-rep button", { hasText: "Track này" }).click();
    await playNearEnd();
    await playingTrack(0);
    assert.equal(await laps(), 1);

    // lặp cả danh sách: hết track thì sang track sau, hết track cuối quay về track đầu
    await bar.locator(".bk-rep button", { hasText: "Cả 3 track" }).click();
    for(const next of [1, 2, 0]){ await playNearEnd(); await playingTrack(next); }
    assert.equal(await laps(), 4);
    const saved = await audio(() => Object.keys(localStorage).filter(k => k.endsWith(":repeat:audio")).map(k => JSON.parse(localStorage.getItem(k))));
    assert.deepEqual(saved, [{ mode: "all", sleep: 0 }]);
    const day = await audio(() => Object.keys(localStorage).filter(k => k.endsWith(":listen")).map(k => JSON.parse(localStorage.getItem(k))));
    assert.equal(day.length, 1);
    assert.ok(day[0].sec > 0 && /^\d{4}-\d\d-\d\d$/.test(day[0].d));
    assert.match(await bar.locator(".bk-rep-info").textContent(), /Hôm nay \d+:\d\d/);

    // đoạn A–B: phát tới B thì quay về A
    await audio(() => { const a = document.querySelector("#p-book audio"); a.pause(); a.currentTime = 1; });
    await bar.locator(".bk-abrow button", { hasText: /^A$/ }).click();
    await audio(() => { document.querySelector("#p-book audio").currentTime = 3; });
    await bar.locator(".bk-abrow button", { hasText: /^B$/ }).click();
    assert.equal(await bar.locator(".bk-ab").textContent(), "Lặp 0:01 → 0:03");
    await audio(() => { const a = document.querySelector("#p-book audio"); a.currentTime = 2.5; return a.play(); });
    await page.waitForFunction(() => /Đã nghe hết 5 lượt/.test(document.querySelector("#p-book .bk-audio .bk-rep-info").textContent), null, { timeout: 10000 });
    const t = await audio(() => { const a = document.querySelector("#p-book audio"); a.pause(); return a.currentTime; });
    assert.ok(t >= 1 && t < 3.5, String(t));
    await bar.locator(".bk-abrow button", { hasText: "Bỏ lặp A–B" }).click();
    assert.equal(await bar.locator(".bk-ab").textContent(), "");

    // hẹn giờ dừng: tính lại từ lúc chọn, nhớ cùng chế độ lặp
    await bar.locator("select.bk-sleep").selectOption("15");
    assert.match(await bar.locator(".bk-rep-info").textContent(), /\(còn 15:00\)/);
    assert.deepEqual(await audio(() => JSON.parse(localStorage.getItem(Object.keys(localStorage).find(k => k.endsWith(":repeat:audio"))))), { mode: "all", sleep: 15 });

    // hết giờ hẹn thì dừng phát: cho đồng hồ của trang chạy nhanh, mỗi bước 90 giây
    const before = await audio(() => JSON.parse(localStorage.getItem(Object.keys(localStorage).find(k => k.endsWith(":listen")))).sec);
    await audio(() => { const a = document.querySelector("#p-book audio"); a.currentTime = 0; window.__realNow = Date.now; window.__skip = 0;
      Date.now = () => window.__realNow() + window.__skip; return a.play(); });
    for(let k = 0; k < 15 && !(await audio(() => document.querySelector("#p-book audio").paused)); k++){
      await audio(() => { window.__skip += 90000; });
      await page.waitForTimeout(400);
    }
    await audio(() => { Date.now = window.__realNow; });
    assert.ok(await audio(() => document.querySelector("#p-book audio").paused));
    assert.match(await bar.locator(".bk-rep-info").textContent(), /Đã dừng theo hẹn giờ 15 phút · .*Lần này 0:00 · Hôm nay/);
    const after = await audio(() => JSON.parse(localStorage.getItem(Object.keys(localStorage).find(k => k.endsWith(":listen")))).sec);
    assert.ok(after - before >= 900 && after - before < 1100, before + " → " + after);

    // video trong cùng hoạt động: thanh lặp riêng và nút "Lặp chương này"
    const vrep = page.locator("#p-book .bk-rep", { hasText: "Cả 2 video" });
    assert.deepEqual(await vrep.locator(".seg button").allTextContents(), ["Tắt", "Video này", "Cả 2 video"]);
    const v1 = page.locator("#p-book .bk-video").first();
    await v1.locator(".bk-vloop button", { hasText: "Lặp chương này" }).click();
    assert.match(await v1.locator(".bk-ab").textContent(), /^Lặp chương 0:00 → 0:\d\d$/);
    const ch2 = (await v1.locator(".bk-chaps button").nth(2).textContent()).split(" ")[0];
    await v1.locator(".bk-chaps button").nth(2).click();             // đang lặp chương: chọn chương khác thì lặp chương đó
    assert.match(await v1.locator(".bk-ab").textContent(), new RegExp("^Lặp chương " + ch2 + " → \\d+:\\d\\d$"));
    await v1.locator(".bk-vloop button", { hasText: "Bỏ lặp A–B" }).click();

    // trả về mặc định cho các bước sau
    await bar.locator("select.bk-sleep").selectOption("0");
    await bar.locator(".bk-rep button", { hasText: "Tắt" }).click();
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
  });

  await step("tải lại trang, tiến độ sách vẫn còn", async () => {
    await page.reload();
    await page.click('nav button[data-go="book"]');
    await page.waitForSelector("#p-book .bk-lib");
    assert.match(await targetCard().textContent(), /Đã xong 1\/120 phiên/);
    await targetCard().locator(".btn-primary").click();
    await page.waitForSelector("#p-book .bk-stat");
    assert.match(await page.textContent("#p-book .bk-stat"), /1\/120/);
  });

  await step("nhập file từ máy vào IndexedDB", async () => {
    await page.click("#p-book summary >> text=Quản lý file sách");
    await page.setInputFiles('#p-book input[type="file"]', [
      path.join(BOOK, "Target5.0_Listening_R_audio/Unit1_listening_1c.mp3"),
      path.join(BOOK, "web/course-book-p0011-0022.pdf"),
      path.join(ROOT, "README.md"),
    ]);
    await page.waitForFunction(() => /Đã lưu 2 file/.test(document.querySelector("#p-book .bk-msg:last-of-type")?.textContent || "")
      || [...document.querySelectorAll("#p-book .bk-msg")].some(e => /Đã lưu 2 file/.test(e.textContent)), null, { timeout: 15000 });
  });

  await step("trình xem đọc trang từ đoạn PDF đã nhập (không qua máy chủ)", async () => {
    await page.route("**/books/**/web/course-book-p0011-0022.pdf", r => r.abort());   // máy chủ không còn file này
    await page.click("#p-book .bk-row >> nth=0");
    await page.click("#p-book .bk-act .btn-primary");
    await page.waitForFunction(() => {
      const c = document.querySelector(".bk-viewer canvas");
      const m = document.querySelector(".bk-viewer .bk-msg");
      return c && c.width > 100 && m && m.hidden;
    }, null, { timeout: 30000 });
    await page.click(".bk-vbar button:last-child");
  });

  await step("Giai đoạn 0 (English Unlimited A2): video Intro, Unit 1–14; phiên Unit 6 mở đúng trang in sau chỗ quét trùng, track theo nhãn CD", async () => {
    await page.click('nav button[data-go="book"]');
    await page.waitForSelector("#p-book .bk-lib");
    const card = page.locator("#p-book .bk-lib", { hasText: "English Unlimited A2 Elementary" });
    const text = await card.textContent();
    assert.match(text, /Elementary · CEFR A1 → A2/);
    assert.match(text, /15 unit · 4 test · 171 track audio/);
    assert.match(text, /79 phiên × 60 phút/);
    assert.match(text, /(^|\D)59 video bài giảng/);                    // file 08 mục 6.8: Intro 3 video, Unit 1–14 mỗi unit 4 video
    await card.locator(".btn-primary").click();
    await page.waitForSelector("#p-book .bk-next");
    assert.equal(await page.locator("#p-book .bk-unit").count(), 19);   // Intro + 14 unit + 3 Achievement test + mốc A2 Key
    assert.equal(await page.locator("#p-book .bk-row").count(), 79);
    // video bài giảng từ 5 phút (bài dài thì hơn 10 phút, đợt 33), xếp theo thứ tự phiên (Bài 1, Bài 2, Target, Explore); nút Grammar mở phiên Intro thứ hai
    const skills = {
      "Intro · About you": ["Speaking", "Listening", "Grammar"],
      "Unit 1 · People in your life": ["Listening", "Reading", "Speaking", "Explore"],
      "Unit 2 · Away from home": ["Listening", "Reading", "Speaking", "Explore"],
      "Unit 3 · Your time": ["Reading", "Listening", "Speaking", "Explore"],        // bài 3.1 là bài đọc, 3.2 là bài nghe; đợt 34: làm lại như Unit 5
      "Unit 4 · Changes": ["Reading", "Listening", "Speaking", "Explore"],          // đợt 31: có hình trong sách; đợt 34: làm lại như Unit 5
      "Unit 5 · Your space": ["Reading", "Listening", "Speaking", "Explore"],       // đợt 32: đáp án sau bài đọc, bảng từ A2 cuối video
      "Unit 6 · What would you like?": ["Listening", "Reading", "Speaking", "Explore"],   // đợt 61: 6.1 là bài nghe (mua sắm), 6.2 là bài đọc (rau quả lạ)
      "Unit 7 · Work-life balance": ["Reading", "Listening", "Speaking", "Explore"],   // đợt 62
      "Unit 8 · What's she like?": ["Listening", "Reading", "Speaking", "Explore"],   // đợt 63
      "Unit 9 · Getting around": ["Listening", "Reading", "Speaking", "Explore"],   // đợt 64
      "Unit 10 · Getting together": ["Reading", "Listening", "Speaking", "Explore"],   // đợt 65
      "Unit 11 · Journeys": ["Listening", "Reading", "Speaking", "Explore"],   // đợt 66
      "Unit 12 · Are you OK?": ["Listening", "Reading", "Speaking", "Explore"],   // đợt 67
      "Unit 13 · Experiences": ["Reading", "Listening", "Speaking", "Explore"],   // đợt 68
      "Unit 14 · Choices": ["Reading", "Listening", "Speaking", "Explore"],   // đợt 69
    };
    const labels = [];
    for(const [unit, want] of Object.entries(skills)){
      const got = await page.locator("#p-book .bk-unit", { hasText: unit }).locator(".bk-vids button").allTextContents();
      assert.deepEqual(got.map(t => t.replace(/^▶ (\w+).*/, "$1")), want, unit);
      labels.push(...got);
    }
    assert.ok(labels.every(t => { const m = t.match(/· (\d+):\d\d$/); return m && +m[1] >= 5; }), "video dài từ 5 phút: " + labels);
    const u5 = await page.locator("#p-book .bk-unit", { hasText: "Unit 5 · Your space" }).locator(".bk-vids button").allTextContents();
    assert.ok(u5.some(t => +t.match(/· (\d+):\d\d$/)[1] >= 10), "bài 5.2 dài hơn 10 phút, không cắt bài (đợt 33): " + u5);
    const intro = page.locator("#p-book .bk-unit", { hasText: "Intro · About you" });
    await intro.locator(".bk-vids button", { hasText: "Grammar" }).click();
    await page.waitForSelector("#p-book .bk-video");
    const isrc = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(isrc, ["U00-personal-info.mp4"]);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
    const t1 = page.locator("#p-book .bk-unit", { hasText: "Achievement test 1" });
    assert.match(await t1.textContent(), /chưa có sách Test/);
    const u6 = page.locator("#p-book .bk-unit", { hasText: "Unit 6 · What would you like?" });
    assert.match(await u6.textContent(), /Trang 50–57 · 5 phiên/);
    if(!(await u6.locator("details").evaluate(d => d.open))) await u6.locator("summary").click();
    await u6.locator(".bk-row").first().click();
    await page.waitForSelector("#p-book .bk-act");
    const act = page.locator("#p-book .bk-act").first();
    assert.deepEqual(await act.locator(".bk-refs button").allTextContents(), ["Mở trang 50–51", "Teacher's Book tr. 59–60"]);
    assert.deepEqual(await act.locator(".bk-tracks button").allTextContents(), ["2.15", "2.16", "2.17", "2.18"]);
    await page.waitForFunction(() => { const a = document.querySelector("#p-book audio"); return a && a.duration > 0; }, null, { timeout: 15000 });
    assert.match(await page.evaluate(() => document.querySelector("#p-book audio").currentSrc), /_CD2\/Track%20No15\.mp3$/);
    const chunk = page.waitForResponse(r => /\/web\/course-book-u6-p0052-0059\.pdf$/.test(r.url()) && r.status() < 300);
    await act.locator(".bk-refs .btn-primary").click();       // PDF trang 51 là trang 49 quét trùng: trang in 50 = PDF 52
    await chunk;
    await page.waitForFunction(() => /Trang 50 trong sách/.test(document.querySelector(".bk-vfoot").textContent), null, { timeout: 30000 });
    await page.click(".bk-vbar button:last-child");
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
  });

  await step("Oxford Word Skills Basic: 92 phiên 30 phút; Unit 1–80 mỗi unit một video (7–10 phút, unit khó tới 15 phút) và một video nghe – viết 10 phút; phiên Review có video chữa bài; phiên Unit 6 mở trang sách và Answer key", async () => {
    await page.click('nav button[data-go="book"]');
    await page.waitForSelector("#p-book .bk-lib");
    const card = page.locator("#p-book .bk-lib", { hasText: "Oxford Word Skills Basic" });
    const text = await card.textContent();
    assert.match(text, /Elementary – Pre-intermediate · CEFR A1 → A2/);
    assert.match(text, /81 unit · 11 test · 172 video bài giảng/);       // sách không kèm audio (thiếu CD-ROM); đợt 50: + video Review
    assert.match(text, /92 phiên × 30 phút/);
    await card.locator(".btn-primary").click();
    await page.waitForSelector("#p-book .bk-next");
    assert.equal(await page.locator("#p-book .bk-unit").count(), 92);   // Starter unit + 80 unit + 11 Review
    assert.equal(await page.locator("#p-book .bk-row").count(), 92);
    // file 09 mục 5: mỗi unit một video 7–10 phút (không đếm ngược, có phần nói), gắn vào phiên duy nhất của unit;
    // unit khó (đợt 29) dài tới 15 phút vì có thêm ôn tập và luyện nói chung; đợt 36: thêm video nghe – viết khoảng 10 phút
    const units = ["Unit 1 · Numbers", "Unit 2 · The time", "Unit 3 · Days and dates", "Unit 4 · Countries and nationalities",
                   "Unit 5 · Classroom vocabulary", "Unit 6 · English language words", "Unit 7 · Questions about language",
                   "Unit 8 · Personal information", "Unit 9 · Filling in a form", "Unit 10 · My family", "Unit 11 · Physical actions",
                   "Unit 12 · Parts of the body", "Unit 13 · Describing people", "Unit 14 · Character", "Unit 15 · Relationships",
                   "Unit 16 · Feelings", "Unit 17 · My routine", "Unit 18 · Clothes", "Unit 19 · Buying clothes", "Unit 20 · Money",
                   "Unit 21 · The weather", "Unit 22 · Illness", "Unit 23 · At the chemist's",    // đợt 37: module Everyday life
                   "Unit 24 · Meat and fish", "Unit 25 · Fruit and vegetables", "Unit 26 · Buying food",
                   "Unit 27 · In a café", "Unit 28 · In a restaurant",                             // đợt 38: Food and drink
                   "Unit 29 · Buses", "Unit 30 · Trains", "Unit 31 · Directions", "Unit 32 · Roads and traffic",
                   "Unit 33 · Signs and notices",                                                   // đợt 39: Getting around
                   "Unit 34 · My country", "Unit 35 · My town", "Unit 36 · The countryside", "Unit 37 · Shops",
                   "Unit 38 · My home", "Unit 39 · The kitchen", "Unit 40 · Bedroom and bathroom",
                   "Unit 41 · The living room",                                                     // đợt 40: Places
                   "Unit 42 · My school", "Unit 43 · University", "Unit 44 · Jobs", "Unit 45 · Describing a job",
                   "Unit 46 · Using a computer", "Unit 47 · Email and the internet",               // đợt 41: Study and work
                   "Unit 48 · Likes and dislikes", "Unit 49 · Sport", "Unit 50 · Free time",       // đợt 42: Hobbies and interests
                   "Unit 51 · Music", "Unit 52 · Films", "Unit 53 · The media",
                   "Unit 54 · Arranging a holiday", "Unit 55 · Booking a hotel room",              // đợt 43: Holidays
                   "Unit 56 · At the airport", "Unit 57 · Beach holidays", "Unit 58 · Sightseeing holidays",
                   "Unit 59 · The bank and post office",
                   "Unit 60 · Meeting people", "Unit 61 · Special greetings",                      // đợt 44: Social English
                   "Unit 62 · Asking for information", "Unit 63 · Asking for things", "Unit 64 · Invitations",
                   "Unit 65 · Suggestions", "Unit 66 · Offers", "Unit 67 · Saying sorry",
                   "Unit 68 · Opinions", "Unit 69 · Using the phone",
                   "Unit 70 · Common adjectives",
                   "Unit 71 · Common adverbs",
                   "Unit 72 · Irregular verbs",
                   "Unit 73 · Phrasal verbs",
                   "Unit 74 · Prepositions of time",
                   "Unit 75 · Time words and phrases",
                   "Unit 76 · Prepositions of place and movement",
                   "Unit 77 · Link words (1)",
                   "Unit 78 · Link words (2)",
                   "Unit 79 · 'have' and 'have got'",
                   "Unit 80 · 'get'"];                                                 // đợt 49: Language
    const hard = ["Unit 10 · My family", "Unit 13 · Describing people", "Unit 14 · Character", "Unit 16 · Feelings",
                  "Unit 17 · My routine", "Unit 19 · Buying clothes", "Unit 22 · Illness", "Unit 26 · Buying food",
                  "Unit 28 · In a restaurant", "Unit 30 · Trains", "Unit 32 · Roads and traffic", "Unit 35 · My town",
                  "Unit 38 · My home", "Unit 39 · The kitchen", "Unit 42 · My school", "Unit 43 · University",
                  "Unit 45 · Describing a job", "Unit 48 · Likes and dislikes",
                  "Unit 49 · Sport", "Unit 50 · Free time", "Unit 52 · Films",
                  "Unit 53 · The media", "Unit 55 · Booking a hotel room", "Unit 56 · At the airport",
                  "Unit 59 · The bank and post office", "Unit 60 · Meeting people", "Unit 62 · Asking for information",
                  "Unit 63 · Asking for things", "Unit 66 · Offers", "Unit 69 · Using the phone",
                  "Unit 71 · Common adverbs", "Unit 72 · Irregular verbs", "Unit 73 · Phrasal verbs", "Unit 75 · Time words and phrases", "Unit 76 · Prepositions of place and movement", "Unit 78 · Link words (2)", "Unit 79 · 'have' and 'have got'"];
    for(const unit of units){
      const got = await page.locator("#p-book .bk-unit", { hasText: unit }).locator(".bk-vids button").allTextContents();
      assert.equal(got.length, 2, unit);
      const m = got[0].match(/^▶ I can .* · (\d+):\d\d$/);
      const top = hard.includes(unit) ? 15 : 10;
      assert.ok(m && +m[1] >= (hard.includes(unit) ? 10 : 7) && +m[1] < top, unit + ": " + got[0]);
      const d = got[1].match(/^▶ Dictation · listen and write: .* · (\d+):\d\d$/);
      assert.ok(d && +d[1] >= 9 && +d[1] <= 10, unit + ": " + got[1]);
    }
    // đợt 50: phiên Review cuối module có video chữa đủ bài trên các trang Review (7–15 phút; Language hai video)
    const reviews = [["Review · Basic English", ["Units 1–7 · pages 23–25"]], ["Review · People", ["Units 8–16 · pages 42–45"]],
                     ["Review · Everyday life", ["Units 17–23 · pages 61–64"]], ["Review · Food and drink", ["Units 24–28 · pages 75–77"]],
                     ["Review · Getting around", ["Units 29–33 · pages 87–89"]], ["Review · Places", ["Units 34–41 · pages 105–108"]],
                     ["Review · Study and work", ["Units 42–47 · pages 122–125"]],
                     ["Review · Hobbies and interests", ["Units 48–53 · pages 138–140"]], ["Review · Holidays", ["Units 54–59 · pages 150–152"]],
                     ["Review · Social English", ["Units 60–69 · pages 168–171"]],
                     ["Review · Language", ["Units 70–75 · pages 193–196", "Units 76–80 · pages 196–198"]]];   // sáu trang: hai video
    for(const [title, labels] of reviews){
      const got = await page.locator("#p-book .bk-unit", { hasText: title }).locator(".bk-vids button").allTextContents();
      assert.equal(got.length, labels.length, title);
      labels.forEach((label, i) => {
        const m = got[i].match(/^▶ (.*) · (\d+):\d\d$/);
        assert.ok(m && m[1] === label && +m[2] >= 7 && +m[2] < 15, title + ": " + got[i]);
      });
    }
    const u6 = page.locator("#p-book .bk-unit", { hasText: "Unit 6 · English language words" });
    assert.match(await u6.textContent(), /Trang 21 · 1 phiên/);         // unit một trang: không ghi "Trang 21–21"
    assert.match(await page.locator("#p-book .bk-unit", { hasText: "Unit 4 · Countries" }).textContent(), /Trang 18–19 · 1 phiên/);
    await u6.locator(".bk-vids button").first().click();
    await page.waitForSelector("#p-book .bk-video");
    const vsrc = await page.locator("#p-book video").evaluateAll(vs => vs.map(v => v.getAttribute("src").replace(/^.*\//, "")));
    assert.deepEqual(vsrc, ["U06-language-words.mp4", "U06-language-words-dictation.mp4"]);   // cùng phiên của unit
    const act = page.locator("#p-book .bk-act").first();
    assert.match(await act.textContent(), /English language words · từ vựng, bài tập, nói/);   // tên phiên mang chủ đề unit
    assert.match(await act.textContent(), /không đếm ngược/);
    assert.deepEqual(await act.locator(".bk-refs button").allTextContents(), ["Mở trang 21", "Answer key tr. 206"]);
    assert.equal(await act.locator(".bk-tracks button").count(), 0);
    const chunk = page.waitForResponse(r => /\/web\/course-book-p0022-0022\.pdf$/.test(r.url()) && r.status() < 300);
    await act.locator(".bk-refs .btn-primary").click();       // bản quét thiếu trang trắng: trang in 21 = PDF 22
    await chunk;
    await page.waitForFunction(() => /Trang 21 trong sách/.test(document.querySelector(".bk-vfoot").textContent), null, { timeout: 30000 });
    await page.click(".bk-vbar button:last-child");
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
  });

  await step("thẻ từ vựng kiểu Anki chia theo unit (đợt 45–46): mỗi unit Oxford có Học ngẫu nhiên và Xem tất cả; Ôn từ vựng gom thẻ đến hạn", async () => {
    assert.equal(await page.locator("#p-book > .bk-vocab").count(), 0);          // không còn thanh gộp theo module
    assert.equal(await page.locator("#p-book .bk-unit .bk-vocab").count(), 80);  // Unit 1–80 (đợt 49: Language từng unit)
    assert.match(await page.textContent("#p-book .bk-vreview"), /3739 từ ở 80 unit/);
    const u60 = page.locator("#p-book .bk-unit", { hasText: "Unit 60 · Meeting people" });
    const bar = u60.locator(".bk-vocab");
    assert.match(await bar.textContent(), /Từ vựng · 46 từ/);
    assert.match(await bar.textContent(), /20 mới/);                             // 20 từ mới mỗi ngày mỗi unit, như Anki
    await bar.locator("button", { hasText: "Học ngẫu nhiên" }).click();
    await page.waitForSelector("#p-book .bk-fcard .bk-show");
    assert.match(await page.textContent("#p-book .reader-title"), /Từ vựng · Unit 60 · Meeting people/);
    assert.equal(await page.locator("#p-book .bk-grades").count(), 0);   // chưa hiện đáp án thì chưa chấm
    await page.keyboard.press("Space");
    assert.deepEqual(await page.locator("#p-book .bk-grades button").allTextContents(), ["Lại1 ph", "Khó6 ph", "Được10 ph", "Dễ4 ngày"]);
    await page.keyboard.press("3");                                      // Được: thẻ mới gặp lại sau 10 phút
    await page.waitForSelector("#p-book .bk-fcard .bk-show");
    assert.match(await page.locator("#p-book .bk-srs-n").first().textContent(), /18 mới\s*1 đang học/);
    const saved = await page.evaluate(() => Object.entries(localStorage).filter(([k]) => /:book:oxford-word-skills-basic$/.test(k))
      .flatMap(([, v]) => Object.entries(JSON.parse(v).vocab || {})));
    assert.deepEqual(saved.map(([id, x]) => [id.split(":")[0], x.q, x.step]), [["U60", "learn", 1]]);
    await page.click("#p-book .reader-bar button");                      // quay về đúng thẻ Unit 60
    await page.waitForSelector("#p-book .bk-vreview");
    const at = await u60.boundingBox();
    assert.ok(at.y >= 0 && at.y < 844, "Unit 60 nằm trong màn hình: " + at.y);
    assert.match(await bar.textContent(), /19 mới\s*1 đang học/);
    assert.match(await page.textContent("#p-book .bk-vreview"), /Đã học 1\/3739 từ ở 1\/80 unit/);
    await bar.locator("button", { hasText: "Xem tất cả" }).click();
    await page.waitForSelector("#p-book .bk-vlist");
    assert.equal(await page.locator("#p-book .bk-vrow").count(), 46);
    assert.deepEqual(await page.locator("#p-book .bk-vgrp .eyebrow").allTextContents(), ["Từ trong sách · 30 từ", "Từ thêm theo chủ đề · 16 từ"]);
    assert.equal(await page.locator("#p-book .bk-vrow .bk-st.learn").count(), 1);
    await page.check("#p-book .bk-vhide input");                         // ẩn nghĩa để tự kiểm tra, chạm vào từ thì hiện
    const vi = page.locator("#p-book .bk-vrow .bk-vvi").first();
    assert.equal(await vi.isVisible(), false);
    await page.locator("#p-book .bk-vrow").first().click();
    assert.equal(await vi.isVisible(), true);
    await page.locator("#p-book button", { hasText: "Học tất cả" }).click();
    await page.waitForSelector("#p-book .bk-fcard .bk-show");
    assert.match(await page.locator("#p-book .bk-srs-n").first().textContent(), /4\d mới\s*\d đang học/);   // cả 46 từ của unit, trộn ngẫu nhiên
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-vreview");
    await page.locator("#p-book .bk-vreview button", { hasText: "Ôn thẻ đến hạn" }).click();   // thẻ đang học của mọi unit, không có từ mới
    await page.waitForSelector("#p-book .bk-fcard .bk-show");
    assert.match(await page.textContent("#p-book .reader-title"), /Ôn từ vựng · Oxford Word Skills Basic/);
    assert.doesNotMatch(await page.locator("#p-book .bk-srs-n").first().textContent(), /mới/);
    assert.match(await page.textContent("#p-book .bk-fc-top"), /Unit 60 · Meeting people/);
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
  });

  await step("thẻ từ đồng bộ (đợt 45): mỗi module một tài liệu db (thẻ chia theo unit), tiến độ sách không chứa thẻ, chỉ ghi tài liệu đổi", async () => {
    // db giả trong trang (như claude.use("db")): ghi lại mọi lần đọc / ghi
    const ctx2 = await browser.newContext({ viewport: { width: 390, height: 844 } });
    await ctx2.addInitScript(() => {
      const store = new Map(), log = [];
      const doc = path => ({ id: path.split("/").pop(), path,
        get: async () => { log.push(["get", path]); return { exists: store.has(path), data: () => JSON.parse(store.get(path)), metadata: {} }; },
        set: async data => { log.push(["set", path]); store.set(path, JSON.stringify(data)); },
        update: async data => { store.set(path, JSON.stringify(Object.assign(JSON.parse(store.get(path) || "{}"), data))); },
        delete: async () => { store.delete(path); },
        onSnapshot: () => () => {} });
      const db = { doc, collection: () => ({ get: async () => ({ docs: [], empty: true, size: 0, forEach(){} }) }) };
      window.__db = { store, log };
      window.claude = { use: async name => name === "db" ? db : null };
    });
    const p2 = await ctx2.newPage();
    p2.on("pageerror", e => errors.push(e.message));
    try{
      await p2.goto(URL0);
      await p2.fill("#suName", "E2E Đồng Bộ");
      await p2.click("#suSave");
      // máy khác đã học một thẻ của Social English (Unit 60), ôn sau 4 ngày
      const base = await p2.evaluate(() => {
        const id = "oxford-word-skills-basic", sec = "M10";
        const card = "U60:" + BookCore.vocabKey(BOOKS[id].vocab.U60[0][0]);
        const st = { q: "review", step: 0, ivl: 4, ease: 2500, reps: 2, lapses: 0, f: "2026-11-27", due: Date.now() + 4 * 86400000, t: Date.now() - 60000 };
        const path = "students/" + PROFILE.slug + "/books/" + id;
        window.__db.store.set(path + "/vocab/" + sec, BookCore.stableJSON(BookCore.vocabDoc(id, sec, { [card]: st })));
        return path;
      });
      const count = (op, p) => p2.evaluate(([op, p]) => window.__db.log.filter(x => x[0] === op && x[1] === p).length, [op, p]);
      await p2.click('nav button[data-go="book"]');
      await p2.waitForFunction(p => window.__db.log.some(x => x[0] === "set" && x[1] === p), base);
      assert.equal(await count("get", base + "/vocab/M10"), 1);
      assert.equal(await count("get", base + "/vocab/M01"), 1);                // mỗi module có thẻ một lần đọc
      const ox = p2.locator("#p-book .bk-lib", { has: p2.locator("h3", { hasText: /^Oxford Word Skills Basic$/ }) });
      await ox.locator(".btn-primary").click();
      const u60 = p2.locator("#p-book .bk-unit", { hasText: "Unit 60 · Meeting people" }).locator(".bk-vocab");
      await p2.waitForFunction(() => {
        const u = [...document.querySelectorAll("#p-book .bk-unit")].find(x => x.dataset.item === "U60");
        return !!u && /đã học 1/.test(u.querySelector(".bk-vocab").textContent);
      });
      await u60.locator("button", { hasText: "Học ngẫu nhiên" }).click();
      await p2.waitForSelector("#p-book .bk-fcard .bk-show");
      await p2.keyboard.press("Space");
      await p2.keyboard.press("3");
      await p2.waitForFunction(p => window.__db.log.some(x => x[0] === "set" && x[1] === p), base + "/vocab/M10");
      const docs = await p2.evaluate(() => Object.fromEntries([...window.__db.store].map(([k, v]) => [k, JSON.parse(v)])));
      assert.equal("vocab" in docs[base], false);                                // tiến độ sách không chứa thẻ
      assert.equal(Object.keys(docs[base + "/vocab/M10"].cards).length, 2);      // thẻ của máy khác + thẻ vừa học
      assert.deepEqual(Object.keys(docs).filter(k => k.includes("/vocab/")), [base + "/vocab/M10"]);
      assert.equal(await count("set", base), 1);                                  // chấm thẻ không ghi lại tiến độ sách
      assert.equal(await count("set", base + "/vocab/M10"), 1);
      await p2.click('nav button[data-go="book"]');                              // mở lại tab Sách trong 5 phút: không đọc lại thẻ
      await p2.waitForFunction(p => window.__db.log.filter(x => x[0] === "get" && x[1] === p).length === 2, base);
      await p2.waitForTimeout(300);
      assert.equal(await count("get", base + "/vocab/M10"), 1);
      assert.equal(await count("set", base), 1);
    }finally{
      await ctx2.close();
    }
  });

  await step("lộ trình N5 (GENKI I): phiên Part B mở trang Textbook qua đoạn PDF của bài, đủ track và video", async () => {
    await page.click('nav button[data-go="book"]');
    await page.waitForSelector("#p-book .bk-lib");
    const card = page.locator("#p-book .bk-lib", { hasText: "GENKI I (3rd Edition)" });
    const text = await card.textContent();
    assert.match(text, /JLPT N5 · CEFR A1/);
    assert.match(text, /286 track audio/);
    assert.match(text, /28 video bài giảng/);                    // Unit 0: 7 video 7–10 phút, bài 1–3: 4 video kỹ năng, bài 4: 6 video (đợt 75), bài 5: 3 clip
    await card.locator(".btn-primary").click();
    await page.waitForSelector("#p-book .bk-next");
    const u0 = page.locator("#p-book .bk-unit", { hasText: "Unit 0" });             // học hệ chữ, chào hỏi, số đếm không cần mở sách
    const v0 = await u0.locator(".bk-vids button").allTextContents();
    assert.deepEqual(v0.map(t => t.replace(/^▶ (\w+).*/, "$1")),                  // đúng thứ tự học
      [...Array(4).fill("Hiragana"), "Katakana", "Greetings", "Numbers"]);
    const u1 = page.locator("#p-book .bk-unit", { hasText: "Unit 1 · New Friends" });
    assert.match(await u1.textContent(), /Trang 36–55 · 6 phiên/);
    const vids = await u1.locator(".bk-vids button").allTextContents();
    assert.deepEqual(vids.map(t => t.replace(/^▶ (\w+).*/, "$1")), ["Listening", "Speaking", "Writing", "Reading"]);
    const mins = t => { const m = t.match(/· (\d+):\d\d$/); return m ? +m[1] : -1; };
    assert.ok(v0.every(t => mins(t) >= 7 && mins(t) <= 10), "video Unit 0 dài 7–10 phút: " + v0);     // đợt 27: gom 19 video ngắn thành 7
    assert.ok(vids.every(t => mins(t) >= 5), "video bài 1 dài 5–10 phút: " + vids);
    const u4 = await page.locator("#p-book .bk-unit", { hasText: "Unit 4 · The First Date" }).locator(".bk-vids button").allTextContents();
    assert.deepEqual(u4.map(t => t.replace(/^▶ ([A-Za-z]+(?: \d)?).*/, "$1")),      // đủ mọi bài tập của bài 4 (đợt 75), đúng thứ tự phiên
      ["Listening", "Speaking 1", "Speaking 2", "Speaking 3", "Writing", "Reading"]);
    assert.ok(u4.every(t => mins(t) >= 5), "video bài 4 từ 5 phút: " + u4);
    await u1.locator(".bk-vids button", { hasText: "Speaking" }).click();            // video Speaking → phiên Part B
    await page.waitForSelector("#p-book .bk-video");
    const act = page.locator("#p-book .bk-act").first();
    assert.match(await act.textContent(), /Mở trang 46–53/);
    const tracks = await act.locator(".bk-tracks button").allTextContents();
    assert.deepEqual([tracks.length, tracks[0], tracks.at(-1)], [15, "K01-09", "K01-23"]);
    await page.waitForFunction(() => { const a = document.querySelector("#p-book audio"); return a && a.duration > 0; }, null, { timeout: 15000 });
    assert.equal(await act.locator(".bk-audio button", { hasText: "Tapescript của track" }).isVisible(), false);   // GENKI không có tapescript
    const chunk = page.waitForResponse(r => /\/books\/Genki\/web\/course-book-p0044-0063\.pdf$/.test(r.url()) && r.status() < 300);
    await act.locator(".bk-refs .btn-primary").click();
    await chunk;
    await page.waitForFunction(() => /Trang 46/.test(document.querySelector(".bk-vfoot").textContent), null, { timeout: 30000 });
    await page.click(".bk-vbar button:last-child");
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
  });

  await step("màn hình rộng: nội dung trải hết bề ngang bên phải menu, video to nhưng vừa màn hình", async () => {
    await page.setViewportSize({ width: 1440, height: 900 });
    await page.click('nav button[data-go="book"]');
    await page.waitForSelector("#p-book .bk-lib");
    const navW = (await page.locator("nav").boundingBox()).width;          // menu dọc bên trái (210px)
    const main = await page.locator("main.wrap").boundingBox();
    assert.ok(Math.abs(main.x - navW) < 2 && main.x + main.width > 1440 - 20, "main: " + JSON.stringify(main));
    assert.ok((await page.locator("header .wrap").boundingBox()).width > 1100);
    const card = page.locator("#p-book .bk-lib", { hasText: "Oxford Word Skills Basic" });
    await card.locator(".btn-primary").click();
    await page.waitForSelector("#p-book .bk-next");
    await page.locator("#p-book .bk-unit", { hasText: "Unit 6 · English language words" }).locator(".bk-vids button").first().click();
    await page.waitForSelector("#p-book .bk-video video");
    const v = await page.locator("#p-book .bk-video video").first().boundingBox();
    assert.ok(v.width > 900 && v.height < 900 - 150, "video: " + JSON.stringify(v));   // to hơn hẳn cột 700px cũ, vẫn nằm trọn trong màn hình
    await page.click("#p-book .reader-bar button");
    await page.waitForSelector("#p-book .bk-next");
    await page.setViewportSize({ width: 390, height: 844 });
  });

  await step("xem checklist triển khai ngay trong app", async () => {
    await page.click('nav button[data-go="book"]');
    assert.match(await page.textContent("#p-book"), /Đã xong\s*\d+\/\d+ task/);
    await page.click("#p-book >> text=Checklist triển khai");
    await page.waitForSelector("#docView:not([hidden])");
    assert.equal(await page.textContent("#docTitle"), "Checklist triển khai agent");
    assert.ok(await page.locator("#docBody .md-cb.on").count() > 10);
    await page.click("#docBody a[data-doc] >> text=05-lich-su-thay-doi.md");   // link tương đối giữa tài liệu
    await page.waitForFunction(() => document.getElementById("docTitle").textContent === "Lịch sử thay đổi");
  });

  assert.deepEqual(errors, [], "lỗi JS trên trang: " + errors.join(" | "));
  console.log("E2E OK");
}catch(e){
  console.error("\nE2E FAIL:", e.message);
  await page.screenshot({ path: path.join(ROOT, "e2e-fail.png"), fullPage: true }).catch(() => {});
  process.exitCode = 1;
}finally{
  await browser.close();
  stop();
}
