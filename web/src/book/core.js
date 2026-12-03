/* =========================================================
   SÁCH — HÀM THUẦN (web/src/book/core.js)
   Không đụng DOM, chạy được cả trong trang lẫn trong Node (tests/web).
   Dữ liệu: book.json + plan.json do agents/book_ingest sinh ra;
   tiến độ: { schema:"book-progress/1", bookId, settings:{...,t}, sessions:{id:{st,min,d,t,...}} }.
   ========================================================= */
const BookCore = (() => {
  const DONE = new Set(["done", "skipped"]);

  function emptyProgress(bookId){
    return { schema: "book-progress/1", bookId, settings: {}, sessions: {} };
  }

  function settingsOf(plan, progress){
    const s = (progress && progress.settings) || {};
    return {
      startWeek: Number(s.startWeek) || plan.startWeek,
      sessionsPerWeek: Number(s.sessionsPerWeek) || plan.sessionsPerWeek
    };
  }

  function statusOf(progress, id){
    const r = progress && progress.sessions && progress.sessions[id];
    return (r && r.st) || "todo";
  }

  /* Unit đang học tự chọn (settings.focus) — chỉ còn hiệu lực khi unit đó còn phiên chưa xong. */
  function focusOf(plan, progress){
    const f = progress && progress.settings && progress.settings.focus;
    return f && plan.sessions.some(s => s.item === f && !DONE.has(statusOf(progress, s.id))) ? f : null;
  }

  /* Phiên kế tiếp: đang chọn học một unit thì lấy phiên chưa xong đầu tiên của unit đó,
     không thì theo thứ tự lộ trình. */
  function nextSession(plan, progress){
    const f = focusOf(plan, progress);
    const pool = f ? plan.sessions.filter(s => s.item === f) : plan.sessions;
    return pool.find(s => !DONE.has(statusOf(progress, s.id))) || null;
  }

  function itemSessions(plan, itemId){ return plan.sessions.filter(s => s.item === itemId); }

  function itemCounts(plan, progress, itemId){
    const ss = itemSessions(plan, itemId);
    return { total: ss.length, done: ss.filter(s => DONE.has(statusOf(progress, s.id))).length };
  }

  /* Phiên mở khi bấm "Học unit này": phiên chưa xong đầu tiên, hoặc phiên đầu nếu đã xong cả unit. */
  function entrySession(plan, progress, itemId){
    const ss = itemSessions(plan, itemId);
    return ss.find(s => !DONE.has(statusOf(progress, s.id))) || ss[0] || null;
  }

  /* Lộ trình của một sách trong danh sách: mục catalog → book.json › info.course → "ielts". */
  function courseOf(entry, book){
    return (entry && entry.course) || (book && book.info && book.info.course) || "ielts";
  }

  /* Gom mục catalog theo lộ trình, theo thứ tự `courses` trong catalog; lộ trình chưa khai đứng cuối. */
  function groupCourses(entries, courses, books){
    const list = courses || [];
    const out = [];
    (entries || []).forEach(e => {
      const id = courseOf(e, books && books[e.id] && books[e.id].book);
      let g = out.find(x => x.id === id);
      if(!g){ g = Object.assign({}, list.find(c => c.id === id) || {}, {id, entries: []}); out.push(g); }
      g.entries.push(e);
    });
    const rank = id => { const i = list.findIndex(c => c.id === id); return i < 0 ? list.length : i; };
    return out.map((g, i) => [g, i]).sort((x, y) => rank(x[0].id) - rank(y[0].id) || x[1] - y[1]).map(x => x[0]);
  }

  /* Trình độ: band IELTS nếu có, không thì `level` (ví dụ "JLPT N5"); kèm CEFR. */
  function levelText(info){
    if(!info) return "";
    const band = info.bandFrom != null && info.bandTo != null
      ? "Band " + Number(info.bandFrom).toFixed(1) + " → " + Number(info.bandTo).toFixed(1) : (info.level || "");
    return [band, info.cefr ? "CEFR " + info.cefr : ""].filter(Boolean).join(" · ");
  }

  /* Các nhịp học (phiên/tuần) để chọn: plan.rules.paceOptions, mặc định 5, 6, 7 như sách IELTS. */
  function paceOptions(plan){
    const p = plan && plan.rules && plan.rules.paceOptions;
    return Array.isArray(p) && p.length ? p.map(Number).sort((a, b) => a - b) : [5, 6, 7];
  }

  /* Thời lượng cả sách và số tuần/tháng cần ở một nhịp học. */
  function duration(plan, perWeek){
    const minutes = plan.sessions.reduce((a, s) => a + (Number(s.estMinutes) || plan.minutesPerSession || 75), 0);
    const weeks = Math.ceil(plan.sessions.length / perWeek);
    return { sessions: plan.sessions.length, minutes, hours: Math.round(minutes / 60), weeks,
             months: Math.round(weeks / 4.345 * 10) / 10 };
  }

  function counts(plan, progress){
    const c = { total: plan.sessions.length, done: 0, skipped: 0, doing: 0, todo: 0, minutes: 0 };
    plan.sessions.forEach(s => {
      const st = statusOf(progress, s.id);
      c[st in c ? st : "todo"]++;
      const r = progress && progress.sessions && progress.sessions[s.id];
      if(r && r.min) c.minutes += Number(r.min) || 0;
    });
    return c;
  }

  /* Tuần dự kiến của một phiên theo cài đặt hiện tại (không theo ngày đã học). */
  function plannedWeek(plan, progress, session){
    const st = settingsOf(plan, progress);
    return st.startWeek + Math.floor((session.seq - 1) / st.sessionsPerWeek);
  }

  /* Tuần dự kiến học xong: tính từ tuần hiện tại và số phiên còn lại. */
  function projectFinishWeek(plan, progress, currentWeek){
    const st = settingsOf(plan, progress);
    const left = plan.sessions.filter(s => !DONE.has(statusOf(progress, s.id))).length;
    if(!left) return null;
    const from = Math.max(currentWeek, st.startWeek);
    return from + Math.ceil(left / st.sessionsPerWeek) - 1;
  }

  /* Phiên lõi (Speaking, Writing, bài Test) không bao giờ được bỏ qua. */
  function canSkip(session){ return !session.core; }

  function setSession(progress, id, patch, now){
    const out = JSON.parse(JSON.stringify(progress));
    const prev = out.sessions[id] || {};
    out.sessions[id] = Object.assign({}, prev, patch, { t: now });
    return out;
  }

  function setSettings(progress, patch, now){
    const out = JSON.parse(JSON.stringify(progress));
    out.settings = Object.assign({}, out.settings, patch, { t: now });
    return out;
  }

  /* Hợp nhất hai bản tiến độ theo từng phiên: bản ghi nào có t lớn hơn thì thắng.
     Không xóa vật lý — bỏ đánh dấu là ghi st:"todo" với t mới. */
  function mergeProgress(a, b){
    if(!a) return b; if(!b) return a;
    const out = emptyProgress(a.bookId || b.bookId);
    out.settings = ((b.settings && b.settings.t) || 0) > ((a.settings && a.settings.t) || 0)
      ? Object.assign({}, b.settings) : Object.assign({}, a.settings);
    const ids = new Set([...Object.keys(a.sessions || {}), ...Object.keys(b.sessions || {})]);
    ids.forEach(id => {
      const x = (a.sessions || {})[id], y = (b.sessions || {})[id];
      out.sessions[id] = !x ? y : !y ? x : ((y.t || 0) > (x.t || 0) ? y : x);
    });
    // thẻ từ vựng (đợt 45): từng thẻ, bản ghi mới hơn thắng
    const vocab = mergeVocab(a.vocab, b.vocab);
    if(Object.keys(vocab).length) out.vocab = vocab;
    return out;
  }

  /* Đồng hồ phiên tính theo mốc thời gian, nên khóa màn hình hay đóng app vẫn đúng. */
  function elapsedSec(rec, now){
    if(!rec) return 0;
    const acc = Number(rec.acc) || 0;
    return rec.run ? acc + Math.max(0, Math.floor((now - rec.run) / 1000)) : acc;
  }

  function activitiesOf(book){
    const map = {};
    book.sections.forEach(sec => sec.items.forEach(item => item.activities.forEach(a => { map[a.id] = a; })));
    return map;
  }

  function itemsOf(book){
    const map = {};
    book.sections.forEach(sec => sec.items.forEach(item => { map[item.id] = Object.assign({ section: sec.id }, item); }));
    return map;
  }

  /* Trang PDF → số in trong sách (để hiện "trang 52 trong sách"). */
  function printedPage(book, fileId, pdfPage){
    const f = book.files[fileId];
    return f && f.kind === "pdf" ? pdfPage - (f.pageOffset || 0) : pdfPage;
  }

  function basename(p){ return String(p).split("/").pop(); }

  /* File cần có để học không cần máy chủ: PDF lớn thì là các đoạn (chunks), còn lại là file gốc. */
  function requiredPaths(book){
    const out = [];
    Object.values(book.files).forEach(f => {
      if(f.chunks && f.chunks.length) f.chunks.forEach(c => out.push(c.path));
      else out.push(f.path);
    });
    return out;
  }

  /* Ghép file người dùng chọn từ máy với file trong book.json theo tên file (file gốc hoặc đoạn). */
  function matchFiles(book, names){
    const byName = {};
    Object.entries(book.files).forEach(([id, f]) => {
      byName[basename(f.path)] = { id, path: f.path };
      (f.chunks || []).forEach(c => { byName[basename(c.path)] = { id, path: c.path, chunk: true }; });
    });
    const hit = [], miss = [];
    names.forEach(n => { (byName[basename(n)] ? hit : miss).push(n); });
    return { hit: hit.map(n => Object.assign({ name: n }, byName[basename(n)])), miss };
  }

  /* Đoạn PDF chứa trang (ưu tiên đoạn chứa trọn khoảng trang của phiên). */
  function chunkFor(file, page, range){
    if(!file || !file.chunks || !file.chunks.length) return null;
    if(range){
      const whole = file.chunks.find(c => c.from <= range[0] && range[1] <= c.to && c.from <= page && page <= c.to);
      if(whole) return whole;
    }
    return file.chunks.find(c => c.from <= page && page <= c.to) || null;
  }

  /* Đếm task trong checklist markdown (dòng "- [x] **P1-03** …") theo từng giai đoạn. */
  function checklistStats(md){
    const out = {};
    String(md || "").split("\n").forEach(line => {
      const m = /^- \[( |x|X)\] \*\*P(\d)-\d+\*\*/.exec(line);
      if(!m) return;
      const g = out[m[2]] || (out[m[2]] = { done: 0, total: 0 });
      g.total++;
      if(m[1] !== " ") g.done++;
    });
    return out;
  }

  /* Video bài giảng (books/<sách>/lessons/lessons.json do agents/lesson_video sinh, build.py nhúng vào BOOKS[id].lessons) */
  function lessonsOf(entry, filter){
    const f = filter || {};
    return ((entry && entry.lessons) || []).filter(l => (!f.activity || l.activity === f.activity) && (!f.item || l.item === f.item));
  }
  function lessonSession(plan, lesson){
    return plan.sessions.find(s => (s.activityIds || []).includes(lesson.activity)) || null;
  }
  // Gom video theo hoạt động để thẻ unit hiện thành mục lục: phần → các video.
  // `order` (mã hoạt động theo thứ tự trong sách) xếp các phần như sách; phần lạ đứng cuối, giữ thứ tự xuất hiện.
  function groupLessons(lessons, order){
    const out = [];
    (lessons || []).forEach(l => {
      let g = out.find(x => x.activity === l.activity);
      if(!g){ g = {activity: l.activity, lessons: []}; out.push(g); }
      g.lessons.push(l);
    });
    if(!order) return out;
    const rank = a => { const i = order.indexOf(a); return i < 0 ? order.length : i; };
    return out.map((g, i) => [g, i]).sort((x, y) => rank(x[0].activity) - rank(y[0].activity) || x[1] - y[1]).map(x => x[0]);
  }
  function chapterAt(lesson, t){
    let cur = -1;
    (lesson.chapters || []).forEach((c, i) => { if(t + 0.05 >= c.t) cur = i; });
    return cur;
  }

  /* Khoảng [đầu, cuối] của chương thứ i (chương cuối kéo tới hết video) — cho nút "Lặp chương này". */
  function chapterRange(lesson, i){
    const cs = (lesson && lesson.chapters) || [];
    if(!cs[i]) return null;
    const end = cs[i + 1] ? cs[i + 1].t : Number(lesson.duration) || null;
    return end != null && end > cs[i].t ? [cs[i].t, end] : null;
  }

  /* Lặp khi nghe / xem: bài thứ i (trong n bài) vừa hết thì phát bài nào tiếp, -1 là dừng.
     mode "off" phát 1 lần, "one" lặp bài này, "all" lặp cả danh sách (hết bài cuối quay về bài đầu). */
  function nextOnEnd(mode, i, n){
    if(mode === "one") return i;
    if(mode === "all" && n > 0) return (i + 1) % n;
    return -1;
  }

  /* Hẹn giờ dừng: số giây còn lại sau khi đã nghe heardSec giây (null = không hẹn giờ). */
  function sleepLeft(limitMin, heardSec){
    return limitMin > 0 ? Math.max(0, limitMin * 60 - (Number(heardSec) || 0)) : null;
  }

  /* Thời gian nghe trong ngày {d, sec}: cộng thêm sec giây cho ngày day; sang ngày mới thì đếm lại từ 0. */
  function addListen(rec, day, sec){
    const base = rec && rec.d === day ? Number(rec.sec) || 0 : 0;
    return { d: day, sec: Math.round((base + Math.max(0, Number(sec) || 0)) * 10) / 10 };
  }

  function fmtClock(sec){
    const s = Math.abs(Math.round(sec));
    return (sec < 0 ? "-" : "") + Math.floor(s / 60) + ":" + String(s % 60).padStart(2, "0");
  }

  /* Dòng chữ nhỏ dưới video: độ dài và người nói ("6:29 · Emma (teacher) · Tom (student)"). lessons.json ghi cả bộ đọc
     và giọng ("Emma (teacher) — Kokoro af_heart"); app bỏ phần sau " — " (đợt 47, người học: "bỏ những từ Kokoro
     af_heart ... trên video"). */
  function lessonMeta(l){
    const who = ((l && l.voices) || []).map(v => String(v).split(" — ")[0].trim()).filter(Boolean);
    return [fmtClock((l && l.duration) || 0)].concat(who).join(" · ");
  }

  /* Như fmtClock nhưng từ 1 giờ trở lên thì có giờ: 1:02:05. */
  function fmtHms(sec){
    const s = Math.max(0, Math.round(Number(sec) || 0));
    if(s < 3600) return fmtClock(s);
    return Math.floor(s / 3600) + ":" + String(Math.floor(s % 3600 / 60)).padStart(2, "0") + ":" + String(s % 60).padStart(2, "0");
  }

  /* ---------- Thẻ từ vựng kiểu Anki (đợt 45) ----------
     BOOKS[id].vocab = {U64: [[tiếng Anh, nghĩa, câu ví dụ, từ loại, loại "b"|"x"], …]} (lessons/vocab.json do
     `python -m lesson_video vocab` sinh từ video nghe – viết và cảnh words). Mỗi unit là một bộ thẻ (đợt 46).
     Trạng thái ôn nằm trong tiến độ sách: progress.vocab[mã thẻ] = {q, due, ivl, ease, step, reps, lapses, f, t}
       q "learn" | "review" | "relearn" (chưa có bản ghi = thẻ mới) · due mốc ms tới hạn · ivl khoảng ôn (ngày)
       ease hệ số ‰ (2500 = 250 %) · step bước học · f ngày học lần đầu (giới hạn từ mới mỗi ngày) · t mốc ghi.
     Lịch theo mặc định của Anki: bước học 1 rồi 10 phút, tốt nghiệp 1 ngày, Dễ 4 ngày, hệ số 250 %, Khó ×1,2 và −15 %,
     Dễ ×1,3 và +15 %, quên −20 % (tối thiểu 130 %), học lại 10 phút rồi 1 ngày; 20 từ mới mỗi ngày mỗi bộ (unit). */
  const SRS = {steps: [1, 10], relearn: [10], gradIvl: 1, easyIvl: 4, ease: 2500, minEase: 1300,
               easyBonus: 1.3, hardFactor: 1.2, maxIvl: 36500, newPerDay: 20, learnAhead: 20};
  const MIN = 60000, DAY = 86400000;

  function vocabKey(text){ return String(text).replace(/\s+/g, " ").trim().toLowerCase(); }
  function cardId(itemId, en){ return itemId + ":" + vocabKey(en); }

  /* Bộ thẻ của một unit (mục trong book.json), theo thứ tự trong video; mã thẻ trùng thì giữ thẻ đầu (đợt 46: thẻ chia
     theo unit, không gộp theo module). */
  function unitDeck(entry, itemId){
    const rows = ((entry && entry.vocab) || {})[itemId] || [];
    if(!rows.length) return [];
    let it = null;
    (((entry && entry.book) || {}).sections || []).some(sec => (it = (sec.items || []).find(x => x.id === itemId)));
    if(!it) return [];
    const out = [], seen = new Set();
    rows.forEach(r => {
      const en = r[0], vi = r[1];
      if(!en || !vi) return;
      const id = cardId(itemId, en);
      if(seen.has(id)) return;
      seen.add(id);
      out.push({id, item: itemId, no: it.no, unit: it.title || itemId, en, vi, ex: r[2] || "", pos: r[3] || "", kind: r[4] || "b"});
    });
    return out;
  }
  /* Mọi thẻ của sách theo thứ tự unit: lượt "Ôn từ vựng" gom thẻ đến hạn của mọi unit. */
  function bookDeck(entry){
    const out = [];
    (((entry && entry.book) || {}).sections || []).forEach(sec => (sec.items || []).forEach(it => out.push(...unitDeck(entry, it.id))));
    return out;
  }

  function dayOf(ms){
    const d = new Date(ms);
    return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0");
  }

  /* Trả lời một thẻ: grade 1 Lại, 2 Khó, 3 Được, 4 Dễ → trạng thái mới (không sửa bản cũ). */
  function srsAnswer(st, grade, now, cfg){
    const c = Object.assign({}, SRS, cfg || {});
    const prev = Object.assign({q: "new", ivl: 0, ease: c.ease, step: 0, reps: 0, lapses: 0}, st || {});
    const s = Object.assign({}, prev, {reps: prev.reps + 1, t: now, f: prev.f || dayOf(now)});
    const toStep = (i, minutes) => Object.assign(s, {step: i, due: now + Math.round(minutes * MIN)});
    const toReview = ivl => {
      const d = Math.min(c.maxIvl, Math.max(1, Math.round(ivl)));
      return Object.assign(s, {q: "review", step: 0, ivl: d, due: now + d * DAY});
    };
    if(prev.q !== "review"){                     // thẻ mới, đang học hoặc học lại sau khi quên
      const relearn = prev.q === "relearn";
      const steps = relearn ? c.relearn : c.steps;
      if(prev.q === "new") s.q = "learn";
      const i = prev.q === "new" ? 0 : Math.min(prev.step, steps.length - 1);
      if(grade <= 1) return toStep(0, steps[0]);
      if(grade === 2) return toStep(i, i === 0 ? (steps.length > 1 ? (steps[0] + steps[1]) / 2 : steps[0] * 1.5) : steps[i]);
      if(grade === 3) return i + 1 < steps.length ? toStep(i + 1, steps[i + 1]) : toReview(relearn ? prev.ivl : c.gradIvl);
      return toReview(relearn ? prev.ivl + 1 : c.easyIvl);
    }
    const ivl = Math.max(1, prev.ivl);
    if(grade <= 1){                              // quên: học lại, khoảng ôn về 1 ngày, hệ số −20 %
      Object.assign(s, {q: "relearn", lapses: prev.lapses + 1, ease: Math.max(c.minEase, prev.ease - 200), ivl: 1});
      return toStep(0, c.relearn[0]);
    }
    const hard = Math.max(ivl + 1, Math.round(ivl * c.hardFactor));
    const good = Math.max(hard + 1, Math.round(ivl * prev.ease / 1000));
    if(grade === 2){ s.ease = Math.max(c.minEase, prev.ease - 150); return toReview(hard); }
    if(grade === 3) return toReview(good);
    s.ease = prev.ease + 150;
    return toReview(Math.max(good + 1, Math.round(ivl * prev.ease / 1000 * c.easyBonus)));
  }

  /* Đến hạn: thẻ ôn tính theo ngày (đến hạn trong hôm nay là ôn được), thẻ đang học tính theo phút. */
  function srsDue(st, now){
    if(!st || !st.q || st.q === "new") return false;
    return st.q === "review" ? dayOf(st.due) <= dayOf(now) : st.due <= now;
  }

  /* "Học tất cả": thẻ ôn chưa tới hạn mà quên (Lại) thì tính như quên thật, nhớ thì giữ nguyên lịch cũ. */
  function srsEarly(st, grade, now, cfg){
    if(st && st.q === "review" && !srsDue(st, now) && grade > 1) return st;
    return srsAnswer(st, grade, now, cfg);
  }

  /* Khoảng thời gian ngắn gọn cho nút và danh sách: "<1 ph", "10 ph", "3 giờ", "4 ngày", "2,5 tháng", "1,2 năm". */
  function srsFmt(ms){
    const dec = x => String(Math.round(x * 10) / 10).replace(".", ",");
    const m = ms / MIN;
    if(m < 1) return "<1 ph";
    if(m < 60) return Math.round(m) + " ph";
    if(m < 1440) return Math.round(m / 60) + " giờ";
    const d = ms / DAY;
    if(d < 30) return Math.round(d) + " ngày";
    if(d < 365) return dec(d / 30) + " tháng";
    return dec(d / 365) + " năm";
  }

  /* Khoảng ôn kế tiếp nếu bấm từng nút (như Anki ghi trên nút). */
  function srsPreview(st, now, cfg){
    return [1, 2, 3, 4].map(g => srsFmt(srsAnswer(st, g, now, cfg).due - now));
  }

  /* Trạng thái một thẻ trong danh sách. */
  function srsStatus(st, now){
    if(!st || !st.q || st.q === "new") return {k: "new", text: "mới"};
    if(st.q !== "review") return {k: "learn", text: "đang học"};
    if(srsDue(st, now)) return {k: "due", text: "đến hạn"};
    return {k: "ok", text: "ôn sau " + srsFmt(st.due - now)};
  }

  /* Số liệu một bộ thẻ: còn bao nhiêu từ chưa học (fresh), được học mới hôm nay (newAvail, trừ số đã học lần đầu
     hôm nay), đang học (learn), thẻ ôn đến hạn (dueRev), đã thuộc (review, mature: khoảng ôn từ 21 ngày như Anki). */
  function srsStats(deck, states, now, newLimit){
    const today = dayOf(now), lim = newLimit == null ? SRS.newPerDay : newLimit;
    const r = {total: deck.length, fresh: 0, newToday: 0, learn: 0, dueRev: 0, review: 0, mature: 0, newAvail: 0};
    deck.forEach(c => {
      const s = states && states[c.id];
      if(!s || !s.q || s.q === "new"){ r.fresh++; return; }
      if(s.f === today) r.newToday++;
      if(s.q === "review"){ r.review++; if(s.ivl >= 21) r.mature++; if(srsDue(s, now)) r.dueRev++; }
      else r.learn++;
    });
    r.newAvail = Math.min(r.fresh, Math.max(0, lim - r.newToday));
    return r;
  }

  function shuffle(arr, rand){
    const a = arr.slice(), rnd = rand || Math.random;
    for(let i = a.length - 1; i > 0; i--){ const j = Math.floor(rnd() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; }
    return a;
  }

  /* Một lượt "Học ngẫu nhiên": hàng chờ = thẻ ôn đến hạn + thẻ mới (giới hạn mỗi ngày), trộn ngẫu nhiên; thẻ đang học
     nằm riêng theo giờ tới hạn. opts: newLimit, ignoreToday (học thêm từ mới quá giới hạn), reviews (false = chỉ từ mới),
     rand. */
  function srsSession(deck, states, now, opts){
    const o = Object.assign({newLimit: SRS.newPerDay, ignoreToday: false, reviews: true, rand: Math.random}, opts || {});
    const st = id => states && states[id];
    const stats = srsStats(deck, states, now, o.ignoreToday ? Infinity : o.newLimit);
    const fresh = shuffle(deck.filter(c => { const s = st(c.id); return !s || !s.q || s.q === "new"; }), o.rand)
      .slice(0, Math.min(o.newLimit, o.ignoreToday ? Infinity : stats.newAvail)).map(c => c.id);
    const rev = o.reviews ? deck.filter(c => { const s = st(c.id); return s && s.q === "review" && srsDue(s, now); }).map(c => c.id) : [];
    const learn = deck.map(c => ({id: c.id, s: st(c.id)})).filter(x => x.s && (x.s.q === "learn" || x.s.q === "relearn"))
      .map(x => ({id: x.id, due: x.s.due})).sort((a, b) => a.due - b.due);
    return {queue: shuffle(rev.concat(fresh), o.rand), learn};
  }

  /* Thẻ tiếp theo của lượt: thẻ đang học đã tới giờ → hàng chờ → thẻ đang học tới giờ trong `aheadMin` phút nữa
     (như "learn ahead" của Anki). Trả về {id, queue, learn} mới; id null là hết thẻ. */
  function srsNext(queue, learn, now, aheadMin){
    const L = (learn || []).slice().sort((a, b) => a.due - b.due), Q = (queue || []).slice();
    const ahead = (aheadMin == null ? SRS.learnAhead : aheadMin) * MIN;
    if(L.length && L[0].due <= now) return {id: L.shift().id, queue: Q, learn: L};
    if(Q.length) return {id: Q.shift(), queue: Q, learn: L};
    if(L.length && L[0].due <= now + ahead) return {id: L.shift().id, queue: Q, learn: L};
    return {id: null, queue: Q, learn: L};
  }

  /* Ghi trạng thái một thẻ vào tiến độ sách (không sửa bản cũ). */
  function setVocab(progress, id, state){
    return Object.assign({}, progress, {vocab: Object.assign({}, progress && progress.vocab, {[id]: state})});
  }

  /* Hợp nhất trạng thái thẻ của hai máy: từng thẻ, bản ghi có t lớn hơn thắng. */
  function mergeVocab(a, b){
    const out = Object.assign({}, a || {});
    Object.keys(b || {}).forEach(id => {
      const x = out[id], y = b[id];
      if(y && (!x || (y.t || 0) > (x.t || 0))) out[id] = y;
    });
    return out;
  }

  /* Trên máy chủ, thẻ từ không nằm trong tài liệu tiến độ sách mà mỗi section một tài liệu
     students/<slug>/books/<id>/vocab/<section>: mỗi tài liệu db tối đa 256 KiB, cả bộ Oxford (~3200 thẻ, ~470 KB khi
     học hết) để chung thì vượt trần và hỏng luôn đồng bộ phiên. Thẻ thuộc section chứa unit trong mã thẻ
     "<unit>:<chữ>"; thẻ của unit không còn trong sách thì chỉ giữ trên máy này. */
  function splitVocab(vocab, book){
    const secOf = {}, out = {};
    ((book && book.sections) || []).forEach(sec => (sec.items || []).forEach(it => { secOf[it.id] = sec.id; }));
    Object.keys(vocab || {}).forEach(id => {
      const sec = secOf[id.slice(0, id.indexOf(":"))];
      if(sec) (out[sec] = out[sec] || {})[id] = vocab[id];
    });
    return out;
  }
  function vocabDoc(bookId, sec, cards){
    return {schema: "book-vocab/1", bookId, sec, cards: cards || {}};
  }
  /* Tài liệu tiến độ sách gửi lên máy chủ: không có thẻ từ. */
  function serverProgress(progress){
    const out = Object.assign({}, progress);
    delete out.vocab;
    return out;
  }
  /* JSON với khóa xếp thứ tự, để so bản trên máy chủ với bản sắp ghi (chỉ ghi khi khác). */
  function stableJSON(x){
    if(Array.isArray(x)) return "[" + x.map(stableJSON).join(",") + "]";
    if(x && typeof x === "object")
      return "{" + Object.keys(x).sort().filter(k => x[k] !== undefined).map(k => JSON.stringify(k) + ":" + stableJSON(x[k])).join(",") + "}";
    return JSON.stringify(x === undefined ? null : x);
  }

  return {
    SRS, vocabKey, cardId, unitDeck, bookDeck, dayOf, srsAnswer, srsDue, srsEarly, srsFmt, srsPreview, srsStatus, srsStats, shuffle,
    srsSession, srsNext, setVocab, mergeVocab, splitVocab, vocabDoc, serverProgress, stableJSON,
    emptyProgress, settingsOf, statusOf, focusOf, nextSession, itemSessions, itemCounts, entrySession, duration, counts, plannedWeek, projectFinishWeek,
    courseOf, groupCourses, levelText, paceOptions,
    canSkip, setSession, setSettings, mergeProgress, elapsedSec, activitiesOf, itemsOf,
    printedPage, basename, matchFiles, requiredPaths, chunkFor, checklistStats, fmtClock,
    lessonsOf, lessonSession, chapterAt, groupLessons, chapterRange, nextOnEnd, sleepLeft, addListen, fmtHms, lessonMeta
  };
})();
if(typeof module !== "undefined" && module.exports) module.exports = BookCore;
