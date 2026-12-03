// Chạy: node --test "tests/web/*.test.mjs"
import { test } from "node:test";
import assert from "node:assert/strict";
import { createRequire } from "node:module";
import { readFileSync, existsSync } from "node:fs";

const require = createRequire(import.meta.url);
const C = require("../../web/src/book/core.js");

const plan = {
  startWeek: 6, sessionsPerWeek: 6,
  sessions: Array.from({ length: 14 }, (_, i) => ({
    id: "S1-U01-" + (i + 1), seq: i + 1, item: "U01", section: "S1",
    step: ["speaking-vocab", "listening", "reading", "writing-learn", "writing-review", "consolidation", "workbook"][i % 7],
    core: [0, 3, 4].includes(i % 7), title: "s" + (i + 1)
  }))
};

test("phiên kế tiếp là phiên chưa xong đầu tiên, bỏ qua phiên đã xong hoặc đã bỏ", () => {
  let p = C.emptyProgress("b");
  assert.equal(C.nextSession(plan, p).id, "S1-U01-1");
  p = C.setSession(p, "S1-U01-1", { st: "done" }, 1);
  p = C.setSession(p, "S1-U01-2", { st: "skipped" }, 2);
  p = C.setSession(p, "S1-U01-3", { st: "doing" }, 3);
  assert.equal(C.nextSession(plan, p).id, "S1-U01-3");
  const c = C.counts(plan, p);
  assert.deepEqual([c.done, c.skipped, c.doing, c.todo], [1, 1, 1, 11]);
});

test("tuần dự kiến theo cài đặt, và dự báo tuần xong theo số phiên còn lại", () => {
  let p = C.emptyProgress("b");
  assert.equal(C.plannedWeek(plan, p, plan.sessions[6]), 7);          // phiên 7, 6 phiên/tuần
  p = C.setSettings(p, { sessionsPerWeek: 7 }, 1);
  assert.equal(C.plannedWeek(plan, p, plan.sessions[6]), 6);
  assert.equal(C.projectFinishWeek(plan, p, 1), 7);                    // 14 phiên / 7 → tuần 6–7
  assert.equal(C.projectFinishWeek(plan, p, 10), 11);                  // đang trễ: tính từ tuần hiện tại
  plan.sessions.forEach(s => { p = C.setSession(p, s.id, { st: "done" }, 2); });
  assert.equal(C.projectFinishWeek(plan, p, 10), null);
});

test("phiên lõi không bao giờ được bỏ qua", () => {
  plan.sessions.forEach(s => assert.equal(C.canSkip(s), !s.core));
  assert.equal(C.canSkip({ core: true }), false);
});

test("hợp nhất theo từng phiên: bản ghi mới hơn thắng, không mất phiên của máy kia", () => {
  let a = C.emptyProgress("b"), b = C.emptyProgress("b");
  a = C.setSession(a, "x", { st: "done" }, 10);
  b = C.setSession(b, "x", { st: "todo" }, 20);       // máy B bỏ đánh dấu sau
  a = C.setSession(a, "y", { st: "done" }, 5);         // chỉ máy A có
  b = C.setSession(b, "z", { st: "doing" }, 7);        // chỉ máy B có
  b = C.setSettings(b, { sessionsPerWeek: 5 }, 30);
  const m = C.mergeProgress(a, b);
  assert.equal(m.sessions.x.st, "todo");
  assert.equal(m.sessions.y.st, "done");
  assert.equal(m.sessions.z.st, "doing");
  assert.equal(m.settings.sessionsPerWeek, 5);
  assert.deepEqual(C.mergeProgress(a, b), C.mergeProgress(b, a));
});

test("đồng hồ tính theo mốc thời gian", () => {
  assert.equal(C.elapsedSec({ acc: 60 }, 1e6), 60);
  assert.equal(C.elapsedSec({ acc: 60, run: 1_000_000 }, 1_090_000), 150);
  assert.equal(C.fmtClock(4500), "75:00");
  assert.equal(C.fmtClock(-65), "-1:05");
});

test("dòng chữ dưới video: độ dài và người nói, không ghi bộ đọc / giọng (đợt 47)", () => {
  const l = { duration: 388.9, voices: ["Emma (teacher) — Kokoro af_heart", "Tom (student) — Kokoro am_michael"] };
  assert.equal(C.lessonMeta(l), "6:29 · Emma (teacher) · Tom (student)");
  assert.ok(!/Kokoro|af_heart|Flite/.test(C.lessonMeta({ duration: 61, voices: ["Yuki — Kokoro jf_alpha", "Emma — Flite cmu_us_slt"] })));
  assert.equal(C.lessonMeta({ duration: 61 }), "1:01");
});

test("tìm đoạn PDF chứa trang, ưu tiên đoạn chứa trọn khoảng trang của phiên", () => {
  const f = { kind: "pdf", path: "a.pdf", pages: 40, chunks: [
    { path: "web/a-p0001-0012.pdf", from: 1, to: 12 },
    { path: "web/a-p0012-0020.pdf", from: 12, to: 20 }] };
  assert.equal(C.chunkFor(f, 12, [12, 13]).path, "web/a-p0012-0020.pdf");
  assert.equal(C.chunkFor(f, 12, null).path, "web/a-p0001-0012.pdf");
  assert.equal(C.chunkFor(f, 30, null), null);
  assert.equal(C.chunkFor({ path: "b.pdf" }, 1, null), null);
});

test("ghép file chọn từ máy với file gốc và các đoạn", () => {
  const book = { files: {
    "course-book": { kind: "pdf", path: "Book.pdf", chunks: [{ path: "web/course-book-p0001-0010.pdf", from: 1, to: 10 }] },
    "U01-L1C": { kind: "audio", path: "audio/Unit1_listening_1c.mp3" } } };
  const { hit, miss } = C.matchFiles(book, ["Unit1_listening_1c.mp3", "course-book-p0001-0010.pdf", "other.mp3"]);
  assert.deepEqual(hit.map(h => h.path), ["audio/Unit1_listening_1c.mp3", "web/course-book-p0001-0010.pdf"]);
  assert.deepEqual(miss, ["other.mp3"]);
  assert.deepEqual(C.requiredPaths(book), ["web/course-book-p0001-0010.pdf", "audio/Unit1_listening_1c.mp3"]);
});

const BOOK = new URL("../../books/ielts_target_5_0/", import.meta.url);
test("gói IELTS Target 5.0: mọi phiên trỏ tới hoạt động có thật, mọi trang nằm trong một đoạn", { skip: !existsSync(new URL("book.json", BOOK)) }, () => {
  const book = JSON.parse(readFileSync(new URL("book.json", BOOK)));
  const p = JSON.parse(readFileSync(new URL("plan.json", BOOK)));
  const acts = C.activitiesOf(book);
  assert.equal(p.sessions.length, 120);
  p.sessions.forEach(s => s.activityIds.forEach(id => assert.ok(acts[id], s.id + " → " + id)));
  Object.values(acts).forEach(a => {
    for(const r of [a, a.answer, a.script, a.vocab, ...(a.alt || [])].filter(r => r && r.pdf && r.pages)){
      const f = book.files[r.pdf];
      if(f.chunks && f.chunks.length) assert.ok(C.chunkFor(f, r.pages[0], r.pages), a.id + " " + r.pages);
    }
  });
  assert.equal(C.nextSession(p, C.emptyProgress(book.id)).id, "S1-U01-1");
});

test("học unit tự chọn: phiên kế tiếp đi theo unit đó tới khi xong rồi quay về lộ trình", () => {
  const p2 = { startWeek: 6, sessionsPerWeek: 6, minutesPerSession: 75, sessions: [
    ...["U01", "U02"].flatMap(u => [1, 2].map(n => ({ id: "S1-" + u + "-" + n, seq: 0, item: u, core: false }))) ] };
  p2.sessions.forEach((s, i) => { s.seq = i + 1; });
  let p = C.emptyProgress("b");
  assert.equal(C.nextSession(p2, p).id, "S1-U01-1");
  p = C.setSettings(p, { focus: "U02" }, 1);
  assert.equal(C.focusOf(p2, p), "U02");
  assert.equal(C.nextSession(p2, p).id, "S1-U02-1");
  assert.equal(C.entrySession(p2, p, "U02").id, "S1-U02-1");
  p = C.setSession(p, "S1-U02-1", { st: "done" }, 2);
  p = C.setSession(p, "S1-U02-2", { st: "done" }, 3);
  assert.equal(C.focusOf(p2, p), null);                       // unit tự chọn đã xong
  assert.equal(C.nextSession(p2, p).id, "S1-U01-1");          // quay về thứ tự lộ trình
  assert.equal(C.entrySession(p2, p, "U02").id, "S1-U02-1");  // ôn lại: mở phiên đầu
  assert.deepEqual(C.itemCounts(p2, p, "U02"), { total: 2, done: 2 });
});

test("thời lượng sách theo nhịp học", () => {
  const p120 = { minutesPerSession: 75, sessions: Array.from({ length: 120 }, () => ({})) };
  assert.deepEqual(C.duration(p120, 6), { sessions: 120, minutes: 9000, hours: 150, weeks: 20, months: 4.6 });
  assert.equal(C.duration(p120, 7).weeks, 18);
  assert.equal(C.duration(p120, 5).weeks, 24);
});

test("đếm task trong checklist theo giai đoạn", () => {
  const md = "- [x] **P0-01** a\n  - [x] con, không tính\n- [ ] **P0-02** b\n- [X] **P1-01** c\n- [ ] ghi chú không phải task";
  assert.deepEqual(C.checklistStats(md), { 0: { done: 1, total: 2 }, 1: { done: 1, total: 1 } });
});

test("video bài giảng: lọc theo hoạt động / unit, tìm phiên chứa video, chương đang phát", () => {
  const entry = { lessons: [
    { id: "U01-speaking-1", activity: "U01-speaking-vocab", item: "U01", chapters: [{ t: 0, title: "a" }, { t: 30, title: "b" }, { t: 90, title: "c" }] },
    { id: "U02-x", activity: "U02-listening", item: "U02", chapters: [] },
  ] };
  assert.deepEqual(C.lessonsOf(entry, { activity: "U01-speaking-vocab" }).map(l => l.id), ["U01-speaking-1"]);
  assert.deepEqual(C.lessonsOf(entry, { item: "U02" }).map(l => l.id), ["U02-x"]);
  assert.deepEqual(C.lessonsOf({}, { item: "U01" }), []);
  const pl = { sessions: [{ id: "A", activityIds: ["U01-listening"] }, { id: "B", activityIds: ["U01-speaking-vocab"] }] };
  assert.equal(C.lessonSession(pl, entry.lessons[0]).id, "B");
  assert.equal(C.lessonSession(pl, entry.lessons[1]), null);
  const l = entry.lessons[0];
  assert.deepEqual([C.chapterAt(l, 0), C.chapterAt(l, 29.9), C.chapterAt(l, 30), C.chapterAt(l, 500)], [0, 0, 1, 2]);
  assert.equal(C.chapterAt(entry.lessons[1], 10), -1);
  const groups = C.groupLessons([{ id: "x", activity: "A" }, { id: "y", activity: "B" }, { id: "z", activity: "A" }]);
  assert.deepEqual(groups.map(g => [g.activity, g.lessons.map(l => l.id)]), [["A", ["x", "z"]], ["B", ["y"]]]);
  assert.deepEqual(C.groupLessons(undefined), []);
  const ordered = C.groupLessons([{ id: "x", activity: "A" }, { id: "y", activity: "B" }, { id: "w", activity: "Q" }, { id: "z", activity: "A" }], ["B", "A"]);
  assert.deepEqual(ordered.map(g => g.activity), ["B", "A", "Q"]);
});

test("lặp khi nghe / xem: bài tiếp theo, hẹn giờ dừng, thời gian nghe trong ngày, lặp chương", () => {
  // phát 1 lần: hết thì dừng; lặp bài này: phát lại chính nó; lặp cả danh sách: sang bài sau, hết bài cuối quay về đầu
  assert.deepEqual([C.nextOnEnd("off", 0, 3), C.nextOnEnd("one", 1, 3), C.nextOnEnd("all", 1, 3), C.nextOnEnd("all", 2, 3)], [-1, 1, 2, 0]);
  assert.equal(C.nextOnEnd("all", 0, 1), 0);
  assert.equal(C.nextOnEnd("all", 0, 0), -1);
  assert.equal(C.nextOnEnd("lạ", 0, 3), -1);
  // hẹn giờ: null là không hẹn; không bao giờ âm
  assert.equal(C.sleepLeft(0, 500), null);
  assert.equal(C.sleepLeft(30, 600), 1200);
  assert.equal(C.sleepLeft(15, 5000), 0);
  // cộng dồn trong ngày, sang ngày mới đếm lại
  let day = C.addListen(null, "2026-10-07", 12.34);
  day = C.addListen(day, "2026-10-07", 60);
  assert.deepEqual(day, { d: "2026-10-07", sec: 72.3 });
  assert.deepEqual(C.addListen(day, "2026-10-08", 5), { d: "2026-10-08", sec: 5 });
  assert.deepEqual(C.addListen(day, "2026-10-07", -9), day);
  // lặp chương: chương cuối kéo tới hết video; chương ngoài phạm vi hoặc video không có độ dài thì không lặp được
  const l = { duration: 120, chapters: [{ t: 0, title: "a" }, { t: 30, title: "b" }, { t: 90, title: "c" }] };
  assert.deepEqual([C.chapterRange(l, 0), C.chapterRange(l, 1), C.chapterRange(l, 2)], [[0, 30], [30, 90], [90, 120]]);
  assert.equal(C.chapterRange(l, -1), null);
  assert.equal(C.chapterRange({ chapters: [{ t: 0 }] }, 0), null);
  // giờ:phút:giây khi từ một giờ trở lên
  assert.deepEqual([C.fmtHms(65), C.fmtHms(3725), C.fmtHms(7200), C.fmtHms(-3)], ["1:05", "1:02:05", "2:00:00", "0:00"]);
});

test("video bài giảng của IELTS Target 5.0: mỗi video trỏ tới hoạt động có thật và có file", { skip: !existsSync(new URL("lessons/lessons.json", BOOK)) }, () => {
  const book = JSON.parse(readFileSync(new URL("book.json", BOOK), "utf8"));
  const pl = JSON.parse(readFileSync(new URL("plan.json", BOOK), "utf8"));
  const { lessons } = JSON.parse(readFileSync(new URL("lessons/lessons.json", BOOK), "utf8"));
  const acts = C.activitiesOf(book);
  assert.ok(lessons.length >= 2);
  for(const l of lessons){
    assert.ok(acts[l.activity], l.activity);
    assert.ok(C.lessonSession(pl, l), "không phiên nào chứa " + l.activity);
    assert.ok(existsSync(new URL(l.file, BOOK)), l.file);
    assert.ok(l.duration > 60 && l.chapters.length > 0 && l.chapters[0].t === 0);
  }
  assert.deepEqual(C.lessonsOf({ lessons }, { item: "U01" }).map(l => l.id).sort(), ["U01-consolidation", "U01-exam-listening", "U01-exam-reading",
    "U01-listening-1", "U01-listening-2", "U01-reading-1", "U01-reading-2",
    "U01-speaking-1", "U01-speaking-2", "U01-speaking-practice", "U01-speaking-practice-2", "U01-speaking-practice-3", "U01-speaking-practice-4",
    "U01-vocabulary", "U01-writing-1", "U01-writing-2", "U01-writing-3"]);
  // mục lục theo thứ tự trong sách, không theo thứ tự chữ cái của lessons.json
  assert.deepEqual(C.groupLessons(C.lessonsOf({ lessons }, { item: "U01" }), Object.keys(acts)).map(g => [g.activity, g.lessons.map(l => l.id)]),
    [["U01-speaking-vocab", ["U01-speaking-1", "U01-speaking-2", "U01-speaking-practice", "U01-speaking-practice-2", "U01-speaking-practice-3",
       "U01-speaking-practice-4", "U01-vocabulary"]], ["U01-listening", ["U01-listening-1", "U01-listening-2"]],
     ["U01-reading", ["U01-reading-1", "U01-reading-2"]], ["U01-writing", ["U01-writing-1", "U01-writing-2", "U01-writing-3"]],
     ["U01-consolidation", ["U01-consolidation"]], ["U01-exam-practice", ["U01-exam-listening", "U01-exam-reading"]]]);
  assert.deepEqual(C.lessonsOf({ lessons }, { activity: "U01-writing" }).map(l => l.id), ["U01-writing-1", "U01-writing-2", "U01-writing-3"]);
  // Unit 2: đủ sáu phần có trang sách, theo thứ tự trong sách; + 4 video luyện nói thêm sau Speaking 2 (đợt 24)
  assert.deepEqual(C.groupLessons(C.lessonsOf({ lessons }, { item: "U02" }), Object.keys(acts)).map(g => [g.activity, g.lessons.map(l => l.id)]),
    [["U02-speaking-vocab", ["U02-speaking-1", "U02-speaking-2", "U02-speaking-practice", "U02-speaking-practice-2",
       "U02-speaking-practice-3", "U02-speaking-practice-4"]], ["U02-listening", ["U02-listening-1", "U02-listening-2", "U02-listening-3"]],
     ["U02-reading", ["U02-reading-1", "U02-reading-2"]], ["U02-writing", ["U02-writing-1", "U02-writing-2"]],
     ["U02-consolidation", ["U02-consolidation"]], ["U02-exam-practice", ["U02-exam-reading", "U02-exam-writing"]]]);
  // Unit 3: 15 video, đủ sáu phần; + 4 video luyện nói thêm sau Speaking 2 (đợt 25)
  assert.deepEqual(C.groupLessons(C.lessonsOf({ lessons }, { item: "U03" }), Object.keys(acts)).map(g => [g.activity, g.lessons.length]),
    [["U03-speaking-vocab", 6], ["U03-listening", 2], ["U03-reading", 2], ["U03-writing", 2], ["U03-consolidation", 1], ["U03-exam-practice", 2]]);
  assert.deepEqual(C.lessonsOf({ lessons }, { activity: "U03-speaking-vocab" }).map(l => l.id), ["U03-speaking-1", "U03-speaking-2",
    "U03-speaking-practice", "U03-speaking-practice-2", "U03-speaking-practice-3", "U03-speaking-practice-4"]);
});

test("lộ trình: gom sách theo courses của catalog, trình độ JLPT, nhịp học theo plan", () => {
  const courses = [{ id: "ielts", title: "IELTS" }, { id: "ja-n5", title: "N5" }];
  const entries = [{ id: "a" }, { id: "g", course: "ja-n5" }, { id: "b" }, { id: "x" }];
  const books = { x: { book: { info: { course: "ja-n5" } } } };      // sách chỉ khai lộ trình trong book.json
  assert.deepEqual(C.groupCourses(entries, courses, books).map(g => [g.id, g.title, g.entries.map(e => e.id)]),
    [["ielts", "IELTS", ["a", "b"]], ["ja-n5", "N5", ["g", "x"]]]);
  assert.deepEqual(C.groupCourses([{ id: "z", course: "fr" }, { id: "a" }], courses, {}).map(g => g.id), ["ielts", "fr"]);
  assert.equal(C.courseOf(null, null), "ielts");
  assert.equal(C.levelText({ bandFrom: 3.5, bandTo: 5, cefr: "A2–B1" }), "Band 3.5 → 5.0 · CEFR A2–B1");
  assert.equal(C.levelText({ level: "JLPT N5", cefr: "A1" }), "JLPT N5 · CEFR A1");
  assert.deepEqual(C.paceOptions({ rules: {} }), [5, 6, 7]);
  assert.deepEqual(C.paceOptions({ rules: { paceOptions: [5, 3, 4] } }), [3, 4, 5]);
});

const GENKI = new URL("../../books/Genki/", import.meta.url);
test("lộ trình N5 (GENKI I): mỗi hoạt động một phiên, trang và track của sách, video trỏ tới phần có thật", { skip: !existsSync(new URL("book.json", GENKI)) }, () => {
  const book = JSON.parse(readFileSync(new URL("book.json", GENKI), "utf8"));
  const pl = JSON.parse(readFileSync(new URL("plan.json", GENKI), "utf8"));
  const acts = C.activitiesOf(book);
  assert.equal(book.info.course, "ja-n5");
  assert.equal(C.levelText(book.info), "JLPT N5 · CEFR A1");
  assert.deepEqual(pl.sessions.map(s => s.activityIds.length), pl.sessions.map(() => 1));
  assert.equal(new Set(pl.sessions.map(s => s.activityIds[0])).size, Object.keys(acts).length);
  assert.deepEqual(C.paceOptions(pl), [3, 4, 5]);
  assert.equal(C.duration(pl, 4).weeks, 20);
  // Textbook in = PDF − 8, Workbook in = PDF − 4; phiên mở đúng trang in và đúng track của phần đó
  const a = acts["U01-part-b"];
  assert.deepEqual([a.pdf, C.printedPage(book, a.pdf, a.pages[0]), C.printedPage(book, a.pdf, a.pages[1])], ["course-book", 46, 53]);
  assert.deepEqual([a.tracks[0], a.tracks.at(-1), a.tracks.length], ["K01-09", "K01-23", 15]);
  const wb = acts["U01-workbook"];
  assert.deepEqual([wb.pdf, C.printedPage(book, "workbook", wb.pages[0]), wb.tracks.join(" ")], ["workbook", 16, "W01-A W01-B W01-C W01-D"]);
  assert.deepEqual(acts["U01-read-write"].alt.map(r => r.label), ["Workbook tr. 121–127"]);
  // mỗi track thuộc đúng một hoạt động; mỗi trang của hoạt động nằm trọn trong một đoạn PDF
  const tracks = Object.keys(book.files).filter(k => book.files[k].kind === "audio");
  assert.equal(tracks.length, 286);
  assert.deepEqual(Object.values(acts).flatMap(x => x.tracks).sort(), [...tracks].sort());
  for(const x of Object.values(acts)){
    for(const r of [x, ...(x.alt || [])].filter(r => r.pdf)){
      const c = C.chunkFor(book.files[r.pdf], r.pages[0], r.pages);
      assert.ok(c && c.from <= r.pages[0] && r.pages[1] <= c.to, x.id + " " + r.pdf + " " + r.pages);
    }
  }
  const need = C.requiredPaths(book);
  assert.equal(need.length, book.files["course-book"].chunks.length + book.files.workbook.chunks.length + 286);
  for(const p of need) assert.ok(existsSync(new URL(p.split("/").map(encodeURIComponent).join("/"), GENKI)), p);
  const lj = new URL("lessons/lessons.json", GENKI);
  if(!existsSync(lj)) return;
  const { lessons } = JSON.parse(readFileSync(lj, "utf8"));
  for(const l of lessons){
    assert.ok(acts[l.activity], l.activity);
    assert.ok(C.lessonSession(pl, l), "không phiên nào chứa " + l.activity);
    assert.ok(existsSync(new URL(l.file, GENKI)), l.file);
  }
});

/* ---------- thẻ từ vựng kiểu Anki (đợt 45) ---------- */
const MIN = 60000, DAY = 86400000;
const T0 = Date.UTC(2026, 11, 1, 9, 0, 0);   // 1/12/2026 9:00 (giờ máy chạy test)

test("thẻ từ: lịch học như Anki — bước 1 rồi 10 phút, tốt nghiệp 1 ngày, Dễ 4 ngày", () => {
  assert.deepEqual(C.srsPreview(undefined, T0), ["1 ph", "6 ph", "10 ph", "4 ngày"]);
  const a = C.srsAnswer(undefined, 3, T0);                              // thẻ mới · Được → bước 2 (10 phút)
  assert.deepEqual([a.q, a.step, a.due - T0, a.reps, a.ease, a.f], ["learn", 1, 10 * MIN, 1, 2500, C.dayOf(T0)]);
  const again = C.srsAnswer(a, 1, T0 + MIN);                           // Lại → về bước 1
  assert.deepEqual([again.q, again.step, again.due - T0 - MIN, again.f], ["learn", 0, MIN, a.f]);
  const g = C.srsAnswer(a, 3, T0 + 10 * MIN);                          // Được ở bước cuối → thẻ ôn, 1 ngày
  assert.deepEqual([g.q, g.ivl, g.due - T0 - 10 * MIN, g.reps], ["review", 1, DAY, 2]);
  const easy = C.srsAnswer(undefined, 4, T0);                          // Dễ ngay từ đầu → 4 ngày
  assert.deepEqual([easy.q, easy.ivl], ["review", 4]);
  assert.equal(C.srsAnswer(undefined, 2, T0).due - T0, 5.5 * MIN);     // Khó ở bước đầu: trung bình 1 và 10 phút (nút ghi 6 ph)
  assert.equal(a.q, "learn");                                          // không sửa bản cũ
});

test("thẻ từ: thẻ ôn — Khó ×1,2 và −15 %, Được ×hệ số, Dễ ×1,3 và +15 %, quên thì học lại rồi 1 ngày", () => {
  const r = {q: "review", ivl: 10, ease: 2500, step: 0, reps: 3, lapses: 0, due: T0, f: "2026-11-20", t: 1};
  assert.deepEqual(C.srsPreview(r, T0), ["10 ph", "12 ngày", "25 ngày", "1,1 tháng"]);
  const hard = C.srsAnswer(r, 2, T0), good = C.srsAnswer(r, 3, T0), easy = C.srsAnswer(r, 4, T0);
  assert.deepEqual([hard.ivl, hard.ease, good.ivl, good.ease, easy.ivl, easy.ease], [12, 2350, 25, 2500, 33, 2650]);
  const lapse = C.srsAnswer(r, 1, T0);
  assert.deepEqual([lapse.q, lapse.lapses, lapse.ease, lapse.ivl, lapse.due - T0], ["relearn", 1, 2300, 1, 10 * MIN]);
  const back = C.srsAnswer(lapse, 3, T0 + 10 * MIN);
  assert.deepEqual([back.q, back.ivl], ["review", 1]);
  assert.equal(C.srsAnswer(Object.assign({}, r, {ease: 1300}), 1, T0).ease, 1300);     // hệ số không dưới 130 %
  assert.deepEqual([C.srsAnswer(Object.assign({}, r, {ivl: 1}), 2, T0).ivl, C.srsAnswer(Object.assign({}, r, {ivl: 1}), 3, T0).ivl,
                    C.srsAnswer(Object.assign({}, r, {ivl: 1}), 4, T0).ivl], [2, 3, 4]);  // luôn tăng ít nhất 1 ngày
});

test("thẻ từ: đến hạn theo ngày (thẻ ôn) hoặc theo phút (thẻ đang học); học trước hạn mà nhớ thì giữ lịch", () => {
  const rev = {q: "review", ivl: 3, ease: 2500, due: T0 + 3 * 3600 * 1000, t: 1};
  assert.ok(C.srsDue(rev, T0));                                        // tới hạn chiều nay → sáng nay đã ôn được
  assert.ok(!C.srsDue(Object.assign({}, rev, {due: T0 + DAY}), T0));
  assert.ok(!C.srsDue({q: "learn", due: T0 + MIN}, T0) && C.srsDue({q: "learn", due: T0}, T0) && !C.srsDue(undefined, T0));
  const later = Object.assign({}, rev, {due: T0 + 5 * DAY});
  assert.equal(C.srsEarly(later, 3, T0), later);
  assert.equal(C.srsEarly(later, 1, T0).q, "relearn");
  assert.equal(C.srsEarly(undefined, 3, T0).q, "learn");
  assert.deepEqual([C.srsStatus(undefined, T0).k, C.srsStatus({q: "learn", due: T0}, T0).k, C.srsStatus(rev, T0).k,
                    C.srsStatus(later, T0).text], ["new", "learn", "due", "ôn sau 5 ngày"]);
  assert.deepEqual([C.srsFmt(30e3), C.srsFmt(90 * MIN), C.srsFmt(45 * DAY), C.srsFmt(400 * DAY)], ["<1 ph", "2 giờ", "1,5 tháng", "1,1 năm"]);
});

const vocabEntry = {
  book: {sections: [{id: "M1", items: [{id: "U01", no: 1, title: "Numbers"}, {id: "T1"}, {id: "U02", no: 2, title: "Time"}]},
                    {id: "M2", items: [{id: "U03", no: 3, title: "Days"}]}]},
  vocab: {U01: [["one", "một", "One cat.", "", "b"], ["Two ", "hai", "", "n", "x"], ["one", "một", "", "", "b"]],
          U02: [["one", "một"], ["one", "duy nhất"], ["noon", "trưa", "At noon.", "", "b"]], U03: [["Monday", "thứ Hai"]]}
};

test("thẻ từ: mỗi unit một bộ thẻ (đợt 46), mã thẻ trùng thì giữ thẻ đầu; ôn tập gom mọi unit theo thứ tự sách", () => {
  const u1 = C.unitDeck(vocabEntry, "U01");
  assert.deepEqual(u1.map(c => c.id), ["U01:one", "U01:two"]);              // "one" lần hai bỏ
  assert.deepEqual([u1[1].en, u1[1].pos, u1[1].kind, u1[0].ex, u1[0].no, u1[0].unit, u1[0].kind],
                   ["Two ", "n", "x", "One cat.", 1, "Numbers", "b"]);
  const u2 = C.unitDeck(vocabEntry, "U02");                                 // unit khác: thẻ riêng, kể cả chữ đã có ở U01
  assert.deepEqual(u2.map(c => [c.id, c.vi]), [["U02:one", "một"], ["U02:noon", "trưa"]]);
  assert.deepEqual([C.unitDeck(vocabEntry, "T1"), C.unitDeck(vocabEntry, "nope"), C.unitDeck({book: vocabEntry.book}, "U01")], [[], [], []]);
  assert.deepEqual(C.bookDeck(vocabEntry).map(c => c.id), ["U01:one", "U01:two", "U02:one", "U02:noon", "U03:monday"]);
  assert.deepEqual([C.bookDeck({}), C.bookDeck(undefined)], [[], []]);
});

test("thẻ từ: lượt học — thẻ đến hạn và tối đa 20 từ mới mỗi ngày, trộn ngẫu nhiên; thẻ đang học theo giờ tới hạn", () => {
  const deck = Array.from({length: 30}, (_, i) => ({id: "U01:w" + i}));
  const today = C.dayOf(T0), states = {
    "U01:w0": {q: "review", ivl: 2, due: T0 - DAY, f: "2026-11-01"},           // đến hạn
    "U01:w1": {q: "review", ivl: 9, due: T0 + 5 * DAY, f: "2026-11-01"},       // chưa đến hạn
    "U01:w2": {q: "learn", step: 1, due: T0 + 5 * MIN, f: today},              // đang học, học lần đầu hôm nay
    "U01:w3": {q: "relearn", step: 0, due: T0 - MIN, f: "2026-11-01"}
  };
  const st = C.srsStats(deck, states, T0);
  assert.deepEqual([st.total, st.fresh, st.newToday, st.learn, st.dueRev, st.review, st.newAvail], [30, 26, 1, 2, 1, 2, 19]);
  let n = 0; const rand = () => ((n = (n * 9301 + 49297) % 233280) / 233280);
  const s = C.srsSession(deck, states, T0, {rand});
  assert.equal(s.queue.length, 1 + 19);
  assert.ok(s.queue.includes("U01:w0") && !s.queue.includes("U01:w1") && !s.queue.includes("U01:w2"));
  assert.deepEqual(s.learn.map(x => x.id), ["U01:w3", "U01:w2"]);
  assert.notDeepEqual(s.queue.filter(id => id !== "U01:w0"), deck.slice(4, 23).map(c => c.id));   // không theo thứ tự sách
  const more = C.srsSession(deck, states, T0, {newLimit: 10, ignoreToday: true, reviews: false, rand});
  assert.ok(more.queue.length === 10 && !more.queue.includes("U01:w0"));
  assert.equal(C.srsSession(deck, Object.fromEntries(deck.map(c => [c.id, {q: "learn", due: T0, f: today}])), T0).queue.length, 0);
});

test("thẻ từ: thẻ tiếp theo — thẻ đang học tới giờ, rồi hàng chờ, rồi học trước tối đa 20 phút", () => {
  const learn = [{id: "b", due: T0 + 15 * MIN}, {id: "a", due: T0 - MIN}];
  let r = C.srsNext(["q1"], learn, T0);
  assert.deepEqual([r.id, r.queue, r.learn.map(x => x.id)], ["a", ["q1"], ["b"]]);
  r = C.srsNext(r.queue, r.learn, T0);
  assert.equal(r.id, "q1");
  r = C.srsNext(r.queue, r.learn, T0);
  assert.equal(r.id, "b");                                               // hết hàng chờ: học trước thẻ còn 15 phút
  assert.equal(C.srsNext([], [{id: "c", due: T0 + 30 * MIN}], T0).id, null);
  assert.equal(learn.length, 2);                                         // không sửa mảng cũ
});

test("thẻ từ: ghi vào tiến độ sách và hợp nhất hai máy theo từng thẻ", () => {
  const p0 = C.emptyProgress("b");
  const p1 = C.setVocab(p0, "U01:one", {q: "learn", t: 5});
  assert.deepEqual([p0.vocab, p1.vocab["U01:one"].t, p1.sessions], [undefined, 5, {}]);
  let a = C.setVocab(C.setVocab(p0, "U01:one", {q: "learn", t: 5}), "U01:two", {q: "review", t: 9});
  let b = C.setVocab(C.setVocab(p0, "U01:one", {q: "review", t: 7}), "U01:three", {q: "learn", t: 1});
  const m = C.mergeProgress(a, b);
  assert.deepEqual(Object.fromEntries(Object.entries(m.vocab).map(([k, v]) => [k, v.t])), {"U01:one": 7, "U01:two": 9, "U01:three": 1});
  assert.deepEqual(C.mergeProgress(a, b), C.mergeProgress(b, a));
  assert.equal(C.mergeProgress(p0, C.emptyProgress("b")).vocab, undefined);
});

test("thẻ từ trên máy chủ: mỗi section một tài liệu, tiến độ sách không chứa thẻ, chỉ ghi khi khác", () => {
  const book = {sections: [{id: "M1", items: [{id: "U01"}, {id: "U02"}]}, {id: "M2", items: [{id: "U03"}]}]};
  const vocab = {"U01:one": {q: "learn", t: 1}, "U03:a.m.": {q: "review", t: 2}, "U02:it's": {q: "learn", t: 3},
                 "U99:gone": {q: "review", t: 4}};          // unit không còn trong sách: chỉ giữ trên máy này
  const parts = C.splitVocab(vocab, book);
  assert.deepEqual(Object.keys(parts).sort(), ["M1", "M2"]);
  assert.deepEqual(Object.keys(parts.M1).sort(), ["U01:one", "U02:it's"]);
  assert.deepEqual(Object.keys(parts.M2), ["U03:a.m."]);
  assert.deepEqual(C.splitVocab(undefined, book), {});
  assert.deepEqual(C.vocabDoc("b", "M2", parts.M2), {schema: "book-vocab/1", bookId: "b", sec: "M2", cards: parts.M2});
  const p = C.setVocab(C.setSession(C.emptyProgress("b"), "S1", {st: "done"}, 5), "U01:one", {q: "learn", t: 1});
  const s = C.serverProgress(p);
  assert.equal("vocab" in s, false);
  assert.equal(s.sessions.S1.st, "done");
  assert.ok(p.vocab["U01:one"]);                             // không đụng bản gốc
  // so bản trên máy chủ (khóa có thể khác thứ tự) với bản sắp ghi
  assert.equal(C.stableJSON({b: 1, a: {d: [2, {f: 1, e: 0}], c: null}}), C.stableJSON({a: {c: null, d: [2, {e: 0, f: 1}]}, b: 1}));
  assert.equal(C.stableJSON({a: 1, b: undefined}), '{"a":1}');
  assert.deepEqual(JSON.parse(C.stableJSON(p)), JSON.parse(JSON.stringify(p)));
  // hợp nhất từng thẻ: t lớn hơn thắng, bằng nhau giữ bản trên máy này, không sửa bản vào
  const mine = {"U01:one": {q: "learn", t: 5}, "U01:two": {q: "learn", t: 5}};
  const m = C.mergeVocab(mine, {"U01:one": {q: "review", t: 9}, "U01:two": {q: "review", t: 5}, "U02:x": {q: "learn", t: 1}});
  assert.deepEqual(Object.values(m).map(x => x.q), ["review", "learn", "learn"]);
  assert.deepEqual(Object.keys(mine), ["U01:one", "U01:two"]);
  assert.deepEqual(C.mergeVocab(undefined, undefined), {});
});

const OWS = new URL("../../books/book_oxford_word_skills_basic/", import.meta.url);
test("thẻ từ của Oxford Word Skills Basic: mỗi unit có video nghe – viết có bộ thẻ riêng", { skip: !existsSync(new URL("lessons/vocab.json", OWS)) }, () => {
  const book = JSON.parse(readFileSync(new URL("book.json", OWS), "utf8"));
  const { items } = JSON.parse(readFileSync(new URL("lessons/vocab.json", OWS), "utf8"));
  const entry = {book, vocab: items};
  const units = new Set(JSON.parse(readFileSync(new URL("lessons/lessons.json", OWS), "utf8")).lessons
    .filter(l => l.id.endsWith("-dictation")).map(l => l.item));
  assert.deepEqual(Object.keys(items).sort(), [...units].sort());       // mỗi unit có video nghe – viết đều có thẻ
  let total = 0;
  for(const sec of book.sections) for(const it of sec.items){
    const deck = C.unitDeck(entry, it.id);
    assert.equal(deck.length > 0, units.has(it.id), it.id);
    assert.equal(deck.length, (items[it.id] || []).length, it.id);           // vocab.py đã bỏ chữ trùng trong unit
    assert.equal(new Set(deck.map(c => c.id)).size, deck.length, it.id);
    for(const c of deck) assert.ok(c.en && c.vi && ["b", "x"].includes(c.kind) && c.item === it.id && c.no === it.no, c.id);
    total += deck.length;
  }
  assert.equal(C.bookDeck(entry).length, total);
});

test("thẻ từ: học hết mọi thẻ thì tài liệu của mỗi section trên máy chủ vẫn dưới trần 256 KiB của db", () => {
  const big = {q: "relearn", step: 1, ivl: 36500, ease: 13000, due: 4102444800000, reps: 9999, lapses: 999, f: "2026-12-01", t: 4102444800000};
  for(const dir of [OWS, new URL("../../books/book_english_unlimited_a2_elemetary/", import.meta.url)]){
    if(!existsSync(new URL("lessons/vocab.json", dir))) continue;
    const book = JSON.parse(readFileSync(new URL("book.json", dir), "utf8"));
    const entry = {book, vocab: JSON.parse(readFileSync(new URL("lessons/vocab.json", dir), "utf8")).items};
    const all = {};
    for(const c of C.bookDeck(entry)) all[c.id] = big;
    const parts = C.splitVocab(all, book);
    assert.equal(Object.values(parts).reduce((n, x) => n + Object.keys(x).length, 0), Object.keys(all).length);
    for(const [sec, cards] of Object.entries(parts)){
      const bytes = Buffer.byteLength(C.stableJSON(C.vocabDoc("book-id-dai-vua-phai", sec, cards)));
      assert.ok(bytes < 160 * 1024, `${sec}: ${bytes} byte`);   // module lớn nhất (People, 450 thẻ) khoảng 65 KB; cả bộ Oxford chung một tài liệu thì khoảng 440–475 KB
    }
  }
});
