# 06 — Video bài giảng: hồ sơ Unit 1–15, quy trình và kế hoạch unit sau

Gom lại toàn bộ việc làm video bài giảng cho **IELTS Target 5.0** — Unit 1 (đợt 3–9, 11, 14), Unit 2 (đợt 10, 24), Unit 3
(đợt 12, 25), Unit 4 (đợt 31), Unit 5 (đợt 35), Unit 6 (đợt 51, mục 8.2), Unit 7 (đợt 52, mục 8.3), Unit 8 (đợt 53, mục
8.4), Unit 9 (đợt 54, mục 8.5), Unit 10 (đợt 55, mục 8.6), Unit 11 (đợt 56, mục 8.7), Unit 12 (đợt 57, mục 8.8), Unit 13
(đợt 58, mục 8.9), Unit 14 (đợt 59, mục 8.10) và Unit 15 (đợt 60, mục 8.11): phần nào đã có video, phần nào chưa và vì
sao, cách làm một video từ đầu tới lúc gắn vào app, những lỗi đã gặp. Dùng file này làm căn cứ khi làm các unit sau.
**Video luyện nói thêm** (4 video mỗi unit, Unit 1–3 đã có, Unit 4–15 chưa làm) làm tiếp theo khuôn, hồ sơ nhân vật và
danh sách chủ đề ở **mục 9**.

**Đáp án hiện sau (từ Unit 5, đợt 35):** như Giai đoạn 0 (file 08 mục 6.9) — làm trước (tạm dừng video), nghe / đọc xong mới
hiện tất cả đáp án một lần, rồi đọc lại từng đáp án; không dán nhãn đáp án lên hình lúc đang đọc. Test kiểm (mục 8.1).

**Hình trong sách (từ Unit 4, đợt 31):** người học muốn mọi video có hình trang sách như sách Oxford Word Skills Basic.
Mỗi video Unit 4 có ít nhất một cảnh dùng hình (ảnh, bài đọc, Tapescript, Answer key cắt từ PDF), khung đỏ chỉ chỗ đang
giảng và nhãn đỏ là đáp án (cảnh `figure`, `bullets` / `blanks` có `image`, mục có `box` — mục 6; cách lấy toạ độ ở
[file 09](09-oxford-word-skills-basic.md) mục 5.3a). Test kiểm cả video Unit 4 của sách A2 (file 08).

**Đến lượt bạn không đếm ngược (Unit 2: đợt 24, Unit 3: đợt 25):** cảnh `practice` không dùng `wait` — Emma nhắc "Pause the video, and
answer these questions out loud", rồi đọc hết các câu hỏi; slide hiện cả danh sách câu hỏi kèm gợi ý (mục 6).

**Unit 3 Speaking 1 làm lại (đợt 47):** người học thấy video không hiện khung cụm từ của bài 1B ("review lại unit 3 speaking 1
trong video ko show box này"). Video làm lại theo khuôn Unit 5: hình trong sách ở mọi bài, khung cụm từ hiện lúc giảng và lúc
"Đến lượt bạn", đáp án hiện sau, không đếm ngược (mục 3, 4). Cũng từ đợt 47, slide mở đầu chỉ ghi tên và vai người nói,
không ghi bộ đọc / giọng ("video bỏ những từ Kokoro af_heart ... trên video"); video dựng trước đó còn dòng này cho tới khi
dựng lại.

**Lời luôn hiện, cả khi phát audio của sách (đợt 48):** người học: "ko được ẩn transcript luôn show transcript của người nói
kể cả audio nói cũng phải show transcript ra luôn … (bỏ listen carefully)", "chỉ tạo lại video của unit 4 và về sau thôi".
- Bỏ hẳn trường cảnh `hide_text` (thanh phụ đề "Listen carefully…" giấu lời của bài nghe do các giọng đọc lại): kịch bản còn
  dòng này thì báo lỗi ngay lúc đọc. Chống lộ đáp án bằng khuôn đáp án hiện sau (làm trước, nghe xong mới mở đáp án), không
  giấu lời.
- Dòng `track` (phát file nghe của sách) có `sub` = phụ đề từng câu `[giây trong file, "lời"]`: thanh phụ đề hiện nhãn track
  và câu đang nói, đổi đúng giây câu đó bắt đầu (mục 6). Phụ đề đã soát của cả sách ở `work/subs.json`; ghi vào kịch bản
  bằng `python -m lesson_video subs <kịch bản> --write` (mục 5 bước 2, mục 7).
- Đã dựng lại 10 video Unit 4–5 của sách này: 6 video bỏ `hide_text` (`U04-speaking-1`, `U04-writing-1`, `U04-consolidation`,
  `U05-speaking-1`, `U05-speaking-2`, `U05-exam-listening`) và 4 video phát audio có phụ đề (`U04-listening-1`, `-2`,
  `U05-listening-1`, `-2`). Video Unit 1–3 chưa dựng lại: `U01-exam-listening`, `U02-speaking-2`, `U03-exam-listening` vẫn
  giấu lời (kịch bản đã bỏ `hide_text`, ghi ở đầu kịch bản), các video Unit 1–3 phát audio chưa có phụ đề.
- Test chặn tái phạm: `test_hidden_captions_are_gone`, `test_unit4_on_book_audio_always_shows_the_words` (mọi dòng `track`
  từ Unit 4 có `sub` khớp `work/subs.json`), `test_book_audio_shows_the_line_being_said`.

**Phạm vi:** chỉ **Course Book** (Student's Book, `IELTS_Target_5.0.pdf`) và các file nghe đi kèm. Bộ sách không có
Workbook nên **không làm video Workbook** — các chỗ sách ghi "go to Workbook page …" bỏ qua (người dùng chốt ở đợt 11).

Công cụ: `agents/lesson_video` (xem `agents/README.md`). Kịch bản và video: `books/ielts_target_5_0/lessons/`.
Video tiếng Nhật của lộ trình N5 (GENKI I, cảnh `jp`) ghi riêng ở [07-lo-trinh-n5-tieng-nhat.md](07-lo-trinh-n5-tieng-nhat.md) mục 4.
Video của Giai đoạn 0 (English Unlimited A2) ghi riêng ở [08-giai-doan-0-a1-a2.md](08-giai-doan-0-a1-a2.md) mục 6 (sổ tay từng unit, độ phủ).
Bảng độ phủ ở mục 1–3 in lại được bất cứ lúc nào:

```bash
cd agents && python -m lesson_video coverage ../books/ielts_target_5_0 --unit U01 --unit U02 --unit U03 --unit U04 --unit U05 --unit U06 --unit U07 --unit U08 --unit U09 --unit U10 --unit U11 --unit U12 --unit U13 --unit U14 --unit U15
```

---

## 1. Unit 1 · Life — độ phủ video

Bảng in bằng lệnh `coverage` sau đợt 14:

### U01 · Life — 6/7 phần có video, 17 video, 2:02:06

| Phần | Trang | Video | Dài | Chương |
|---|---|---|---|---|
| Speaking & Vocabulary | sách tr. 10–11 | `U01-speaking-1` — Speaking 1: talking about personal information | 7:14 | 8 |
| Speaking & Vocabulary | sách tr. 10–11 | `U01-speaking-2` — Speaking 2: exchanging personal information | 6:16 | 9 |
| Speaking & Vocabulary | sách tr. 10–11 | `U01-speaking-practice` — Speaking practice 1: family and home + mock test | 8:45 | 6 |
| Speaking & Vocabulary | sách tr. 10–11 | `U01-speaking-practice-2` — Speaking practice 2: childhood, free time, work + mock test | 9:21 | 7 |
| Speaking & Vocabulary | sách tr. 10–11 | `U01-speaking-practice-3` — Speaking practice 3: stages of life, celebrations + mock test | 9:49 | 8 |
| Speaking & Vocabulary | sách tr. 10–11 | `U01-speaking-practice-4` — Speaking practice 4: daily life, names, photos + mock test | 7:29 | 6 |
| Speaking & Vocabulary | sách tr. 10–11 | `U01-vocabulary` — Vocabulary 1–3: family, stages of life, key words | 8:24 | 12 |
| Listening | Listening tr. 12–13 | `U01-listening-1` — Listening 1: listening for specific information | 6:32 | 7 |
| Listening | Listening tr. 12–13 | `U01-listening-2` — Listening 2: practising listening for specific information | 6:36 | 8 |
| Reading | sách tr. 14–16 | `U01-reading-1` — Reading 1: skimming | 4:34 | 7 |
| Reading | sách tr. 14–16 | `U01-reading-2` — Reading 2: practise skimming | 3:52 | 7 |
| Writing | sách tr. 17–18 | `U01-writing-1` — Writing 1: organizing your writing | 7:08 | 12 |
| Writing | sách tr. 17–18 | `U01-writing-2` — Writing 2: types of letter / starting and ending letters | 7:58 | 10 |
| Writing | sách tr. 17–18 | `U01-writing-3` — Writing 3: organizing points in a personal letter | 8:30 | 10 |
| Consolidation | sách tr. 19 | `U01-consolidation` — Consolidation: Speaking, Vocabulary, Errors | 6:52 | 10 |
| Exam practice | sách tr. 20–21 | `U01-exam-listening` — Exam practice: Listening | 7:08 | 11 |
| Exam practice | sách tr. 20–21 | `U01-exam-reading` — Exam practice: Reading | 5:40 | 8 |
| Ôn unit + sổ lỗi | — | **chưa có video** | — | — |

**Kết luận:** Unit 1 có video cho **mọi phần có trang trong Course Book** (6/7 phần; phần còn lại "Ôn unit + sổ lỗi"
là phiên tự ôn, không có trang sách, không cần video). Listening và Reading làm ở đợt 11, sau khi công cụ phát được
file nghe của sách (đợt 10). Đợt 14 thêm **4 video luyện nói thêm** (`U01-speaking-practice`, `-2`, `-3`, `-4`) theo yêu
cầu người học, không theo trang sách. Nội dung là Tom và Emma hỏi đáp qua lại về các chủ đề của Unit 1 và 4 buổi thi
thử Speaking; Tom và Emma thay nhau làm giám khảo, nên cả hai giọng đều có câu trả lời mẫu. Các video gắn vào phần
Speaking & Vocabulary, ngay sau Speaking 2.

## 2. Unit 2 · Learning — độ phủ video

Bảng in bằng lệnh `coverage` sau đợt 24:

### U02 · Learning — 6/7 phần có video, 16 video, 1:47:37

| Phần | Trang | Video | Dài | Chương |
|---|---|---|---|---|
| Speaking & Vocabulary | sách tr. 22–23 | `U02-speaking-1` — Vocabulary 1 & Speaking 1: school subjects, looking back | 8:03 | 12 |
| Speaking & Vocabulary | sách tr. 22–23 | `U02-speaking-2` — Speaking 2 & Vocabulary 2: questions about the past, likes and preferences | 6:53 | 11 |
| Speaking & Vocabulary | sách tr. 22–23 | `U02-speaking-practice` — Speaking practice 1: school days, subjects, teachers + mock test | 8:43 | 6 |
| Speaking & Vocabulary | sách tr. 22–23 | `U02-speaking-practice-2` — Speaking practice 2: learning English, new skills + mock test | 8:19 | 6 |
| Speaking & Vocabulary | sách tr. 22–23 | `U02-speaking-practice-3` — Speaking practice 3: exams, studying, memory + mock test | 7:39 | 6 |
| Speaking & Vocabulary | sách tr. 22–23 | `U02-speaking-practice-4` — Speaking practice 4: university, courses, technology + mock test | 6:22 | 5 |
| Listening | Listening tr. 24–25 | `U02-listening-1` — Listening 1: numbers | 5:20 | 6 |
| Listening | Listening tr. 24–25 | `U02-listening-2` — Listening 1: months, ordinal numbers and dates | 7:54 | 8 |
| Listening | Listening tr. 24–25 | `U02-listening-3` — Listening 2: practise listening for numbers and dates | 7:12 | 8 |
| Reading | sách tr. 26–28 | `U02-reading-1` — Reading 1: scanning | 5:13 | 9 |
| Reading | sách tr. 26–28 | `U02-reading-2` — Reading 2: practise scanning | 5:33 | 8 |
| Writing | sách tr. 29–30 | `U02-writing-1` — Writing 1 & 2: structuring a letter, stating your purpose | 5:48 | 10 |
| Writing | sách tr. 29–30 | `U02-writing-2` — Writing 3 & 4: the main part of a letter, closing a letter | 6:08 | 9 |
| Consolidation | sách tr. 31 | `U02-consolidation` — Consolidation: Speaking, Vocabulary, Errors | 5:34 | 10 |
| Exam practice | sách tr. 32–33 | `U02-exam-reading` — Exam practice: Reading | 6:43 | 8 |
| Exam practice | sách tr. 32–33 | `U02-exam-writing` — Exam practice: Writing | 6:12 | 10 |
| Ôn unit + sổ lỗi | — | **chưa có video** | — | — |

**Kết luận:** Unit 2 có video cho **mọi phần có trang sách** (6/7 phần; phần còn lại là phiên tự ôn). Lần đầu
video **phát file nghe thật của sách** (Listening: Track 15–22) và có cảnh **bài đọc tô từ khóa** để dạy dò tìm.
Exercise C–D của Listening/Reading (tự đánh giá cách làm bài) chỉ hướng dẫn, không có đáp án.

**Đợt 24** (người học yêu cầu):
- Thêm **4 video luyện nói thêm** (`U02-speaking-practice`, `-2`, `-3`, `-4`) theo khuôn Unit 1, gắn vào phần Speaking
  & Vocabulary ngay sau Speaking 2. Nội dung: thời đi học, môn học, thầy cô, học ngoại ngữ, kỹ năng mới, thi cử, cách
  học, đại học, học với công nghệ, và 4 buổi thi thử (mục 9).
- **Bỏ đếm ngược** ở cả 7 cảnh "Đến lượt bạn" của Unit 2 (trước đây chờ 5–15 giây mỗi câu, tới 50 giây một cảnh).
  Đổi ở `U02-speaking-1`, `U02-speaking-2` (2 cảnh), `U02-consolidation`, `U02-reading-1`, `U02-listening-2` (1K, 1M), rồi
  dựng lại 5 video đó. Listening 1K, 1M vẫn để Tom đọc mẫu ngay sau mỗi câu.
- Lúc dựng lại, sửa luôn 8 câu có động từ "use" bị đọc thành /juːs/ (`say: yooz`).
- **Chưa đổi:** các khoảng chờ "Pause the video and …" một lần cho mỗi bài tập (6–15 giây). Ở Unit 1, cảnh "Đến lượt
  bạn" của Speaking 1, Speaking 2 và Consolidation vẫn đếm ngược 8–10 giây mỗi câu. Unit 3 đã đổi ở đợt 25 (mục 3).
  Muốn đổi Unit 1 thì làm như trên.

## 3. Unit 3 · Work — độ phủ video

Bảng in bằng lệnh `coverage` sau đợt 25:

### U03 · Work — 6/7 phần có video, 15 video, 1:41:05

| Phần | Trang | Video | Dài | Chương |
|---|---|---|---|---|
| Speaking & Vocabulary | sách tr. 34–35 | `U03-speaking-1` — Speaking 1 & Vocabulary 1: talking about work, jobs | 11:35 | 15 |
| Speaking & Vocabulary | sách tr. 34–35 | `U03-speaking-2` — Speaking 2: talking about jobs, part 2 of the Speaking Module | 5:35 | 12 |
| Speaking & Vocabulary | sách tr. 34–35 | `U03-speaking-practice` — Speaking practice 1: part-time jobs, dream jobs + mock test | 8:45 | 6 |
| Speaking & Vocabulary | sách tr. 34–35 | `U03-speaking-practice-2` — Speaking practice 2: colleagues, job interviews + mock test | 8:11 | 6 |
| Speaking & Vocabulary | sách tr. 34–35 | `U03-speaking-practice-3` — Speaking practice 3: working hours, working from home + mock test | 7:20 | 6 |
| Speaking & Vocabulary | sách tr. 34–35 | `U03-speaking-practice-4` — Speaking practice 4: skills, qualities, jobs in your country + mock test | 6:16 | 5 |
| Listening | Listening tr. 36–37 | `U03-listening-1` — Listening 1: listening for gist | 8:29 | 10 |
| Listening | Listening tr. 36–37 | `U03-listening-2` — Listening 2: practise listening for gist | 10:34 | 8 |
| Reading | sách tr. 38–40 | `U03-reading-1` — Reading 1: scanning for paraphrased language | 4:35 | 7 |
| Reading | sách tr. 38–40 | `U03-reading-2` — Reading 2: practise scanning for paraphrased language | 4:12 | 8 |
| Writing | sách tr. 41–42 | `U03-writing-1` — Writing 1: register | 4:10 | 7 |
| Writing | sách tr. 41–42 | `U03-writing-2` — Writing 2: a letter of application | 5:40 | 8 |
| Consolidation | sách tr. 43 | `U03-consolidation` — Consolidation: Speaking, Vocabulary, Errors | 4:43 | 7 |
| Exam practice | sách tr. 44–45 | `U03-exam-listening` — Exam practice: Listening | 6:46 | 9 |
| Exam practice | sách tr. 44–45 | `U03-exam-reading` — Exam practice: Reading | 4:13 | 8 |
| Ôn unit + sổ lỗi | — | **chưa có video** | — | — |

**Kết luận:** Unit 3 có video cho **mọi phần có trang trong Course Book** (6/7 phần). Track 31, 32, 33 có file nghe
nên phát thẳng trong video (Listening 2 phát lại từng đoạn cho câu 5–12); Track 28–30, 34, 36, 37 không có file nên các
giọng đọc lại Tapescript — bài luyện đề Listening dùng **bốn giọng** (Emma, Tom, Mai, Jerry `am_liam`). Answer key
chỉ có Listening 2A, Reading 2B, Writing 2D; các bài khác là đáp án suy ra, có câu bằng chứng.

**Đợt 25** (người học yêu cầu):
- Thêm **4 video luyện nói thêm** (`U03-speaking-practice`, `-2`, `-3`, `-4`) theo khuôn mục 9, gắn ngay sau Speaking 2.
  Nội dung: việc làm thêm, công việc mơ ước, đồng nghiệp và sếp, xin việc và phỏng vấn, giờ làm, làm việc ở nhà, kỹ
  năng và phẩm chất, nghề nghiệp ở Việt Nam và ở Anh, và 4 buổi thi thử.
- **Bỏ đếm ngược** ở 3 cảnh "Đến lượt bạn" của Unit 3. Đây là các lượt nói dài: Speaking 1B (2 × 30 giây), Speaking 2C
  (thẻ A, 2 × 60 giây), Consolidation E (60 giây). Emma nói rõ chuẩn bị, nói bao lâu rồi nhắc tạm dừng video. Đã dựng
  lại 3 video đó.
- Sửa câu trả lời của Tom trong `U03-speaking-2` bài A (nghề của bố, mẹ, chị) và `U03-speaking-1` bài 1D (nghề muốn làm)
  cho khớp hồ sơ nhân vật (mục 9.4).
- **Chưa đổi:** nghe – chép tên nghề (7 × 4 giây), nghe – viết trọng âm và các khoảng chờ "Pause the video and …" một
  lần cho mỗi bài tập.

**Đợt 47** (người học: "review lại unit 3 speaking 1 trong video ko show box này"): làm lại `U03-speaking-1` theo khuôn
Unit 5 (mục 8.1), dựng lại bằng Kokoro.
- **Khung cụm từ bài 1B** (trang PDF 35, vùng 79–425 × 389–443) hiện ở hai cảnh `figure`: lúc Emma giảng (khung đỏ theo lời
  dẫn bài B, từng cụm trong năm cụm, rồi cả khung) và lúc "Đến lượt bạn" (cùng bốn ảnh, để khi người học tạm dừng vẫn thấy
  ảnh và cụm từ). Cảnh `practice` không có hình nên "Đến lượt bạn" của bài B là cảnh `figure`.
- **Hình trong sách ở mọi bài**: bốn ảnh 1A, Vocabulary 1A–B (khung theo từng chỗ trống), 1C, bài 1D và Exam tip, sáu câu
  1E (trang PDF 36), khung Watch out. Toạ độ đo bằng hàng / cột điểm ảnh có mực (file 09 mục 5.3a).
- **Đáp án hiện sau**: nghe – chép tên nghề (Emma đọc mỗi từ hai lần, phụ đề hiện lời như mọi câu thoại), nghe lại đánh trọng âm, 1C, 1E, 1F đều
  làm trước rồi mới hiện tất cả đáp án và đọc lại.
- **Không đếm ngược**: bỏ 12 dòng `wait` (4–10 giây); câu cuối mỗi cảnh `pause` tối đa 1 giây. Đo bằng ffmpeg không còn
  khoảng lặng từ 3 giây.
- **Phần còn thiếu ở bản cũ**: câu dùng từ điển của Exam tip, câu 4 bài 1E đủ "Not everyone could do it.", "Đến lượt
  bạn" cho bài 1D. Tom khớp hồ sơ (mục 9.4): lớn lên ở Đà Lạt (bản cũ: "my village"), làm thêm ở quán cà phê, chị là y tá,
  chú là phi công (bản cũ: "My sister is a lawyer").
- Slide mở đầu bỏ dòng bộ đọc / giọng (xem phần đầu file).

## 3a. Unit 4 · Achievements — độ phủ video

Bảng in bằng lệnh `coverage` sau đợt 31:

### U04 · Achievements — 6/7 phần có video, 11 video, 1:16:50

| Phần | Trang | Video | Dài | Chương |
|---|---|---|---|---|
| Speaking & Vocabulary | sách tr. 46–47 | `U04-speaking-1` — Speaking 1 & Vocabulary 1: talking about achievements | 8:07 | 9 |
| Speaking & Vocabulary | sách tr. 46–47 | `U04-speaking-2` — Speaking 2: saying who you think is successful, part 3 discussion | 7:04 | 10 |
| Listening | Listening tr. 48–49 | `U04-listening-1` — Listening 1: predicting content, paraphrased language | 6:04 | 8 |
| Listening | Listening tr. 48–49 | `U04-listening-2` — Listening 2: practise predicting and paraphrasing | 9:36 | 8 |
| Reading | sách tr. 50–52 | `U04-reading-1` — Reading 1: true, false or not given | 6:08 | 10 |
| Reading | sách tr. 50–52 | `U04-reading-2` — Reading 2: practise finding the right information | 7:36 | 9 |
| Writing | sách tr. 53–54 | `U04-writing-1` — Writing 1: understanding the task | 7:49 | 8 |
| Writing | sách tr. 53–54 | `U04-writing-2` — Writing 2: a composition, organizing your points | 5:59 | 8 |
| Consolidation | sách tr. 55 | `U04-consolidation` — Consolidation: Speaking, Vocabulary, Errors | 6:25 | 9 |
| Exam practice | sách tr. 56–57 | `U04-exam-reading` — Exam practice: Reading | 6:39 | 9 |
| Exam practice | sách tr. 56–57 | `U04-exam-writing` — Exam practice: Writing | 5:23 | 9 |
| Ôn unit + sổ lỗi | — | **chưa có video** | — | — |

**Kết luận:** Unit 4 có video cho mọi phần có trang trong Course Book (6/7 phần), 11 video, mọi video có hình trong sách
(phần đầu file). Track 41 và 43 có file nên phát thẳng; Track 39, 40, 44, 46 các giọng đọc lại Tapescript. Chưa có 4
video luyện nói thêm (mục 9, P2-57). Đợt 48 dựng lại `U04-speaking-1`, `U04-writing-1`, `U04-consolidation` (lời luôn hiện)
và `U04-listening-1`, `-2` (phụ đề Track 41, 43); thời lượng và số chương như bảng.

## 3b. Unit 5 · Thoughts — độ phủ video

Bảng in bằng lệnh `coverage` sau đợt 35:

### U05 · Thoughts — 6/7 phần có video, 11 video, 1:16:34

| Phần | Trang | Video | Dài | Chương |
|---|---|---|---|---|
| Speaking & Vocabulary | sách tr. 58–59 | `U05-speaking-1` — Vocabulary 1: thought processes, state verbs | 5:10 | 10 |
| Speaking & Vocabulary | sách tr. 58–59 | `U05-speaking-2` — Speaking 1–2: how people think, expressing opinions | 7:18 | 11 |
| Listening | Listening tr. 60–61 | `U05-listening-1` — Listening 1: understanding diagrams | 9:26 | 8 |
| Listening | Listening tr. 60–61 | `U05-listening-2` — Listening 2: practice with diagrams | 8:57 | 9 |
| Reading | sách tr. 62–64 | `U05-reading-1` — Reading 1–2: guessing new words in context | 7:47 | 12 |
| Reading | sách tr. 62–64 | `U05-reading-2` — Reading 2: practise with unknown words, true / false / not given | 6:33 | 9 |
| Writing | sách tr. 65–66 | `U05-writing-1` — Writing 1: understanding instructions, planning both sides | 5:34 | 12 |
| Writing | sách tr. 65–66 | `U05-writing-2` — Writing 2: a balanced composition, examiner's comments | 6:55 | 9 |
| Consolidation | sách tr. 67 | `U05-consolidation` — Consolidation: Speaking, Vocabulary, Errors | 5:48 | 11 |
| Exam practice | sách tr. 68–69 | `U05-exam-listening` — Exam practice: Listening — a talk about mind-mapping | 7:38 | 8 |
| Exam practice | sách tr. 68–69 | `U05-exam-reading` — Exam practice: Reading — What is Mensa? | 5:27 | 10 |
| Ôn unit + sổ lỗi | — | **chưa có video** | — | — |

**Kết luận:** Unit 5 có video cho mọi phần có trang trong Course Book (6/7 phần), 11 video, mọi video có hình trong sách và
theo khuôn đáp án hiện sau (phần đầu file, mục 8.1). Track 52–54 có file nên phát thẳng; Track 48–51, 55, 56 không có file
nên các giọng đọc lại Tapescript. Chưa có 4 video luyện nói thêm Unit 4–5 (mục 9, P2-57). Đợt 48 dựng lại `U05-speaking-1`,
`U05-speaking-2`, `U05-exam-listening` (lời luôn hiện) và `U05-listening-1`, `-2` (phụ đề Track 52–54); thời lượng và số
chương như bảng.

## 3c. Unit 6 · Place — độ phủ video

Bảng in bằng lệnh `coverage` sau đợt 51:

### U06 · Place — 6/7 phần có video, 11 video, 1:42:36

| Phần | Trang | Video | Dài | Chương |
|---|---|---|---|---|
| Speaking & Vocabulary | sách tr. 74–75 | `U06-speaking-1` — Vocabulary 1: places, Speaking 1: describing where you live | 9:36 | 13 |
| Speaking & Vocabulary | sách tr. 74–75 | `U06-speaking-2` — Vocabulary 2: describing places, Speaking 2: a town or city | 9:49 | 18 |
| Listening | Listening tr. 76–77 | `U06-listening-1` — Listening 1–2: maps and plans, specific information | 11:42 | 11 |
| Listening | Listening tr. 76–77 | `U06-listening-2` — Listening 3: listening for specific information | 13:03 | 12 |
| Reading | sách tr. 78–80 | `U06-reading-1` — Reading 1–2: paragraphs and topic sentences | 10:35 | 14 |
| Reading | sách tr. 78–80 | `U06-reading-2` — Reading 3: practice with paragraphs and topic sentences | 7:24 | 10 |
| Writing | sách tr. 81–82 | `U06-writing-1` — Writing 1: preparing for the task | 5:36 | 8 |
| Writing | sách tr. 81–82 | `U06-writing-2` — Writing 2: paragraphs and topic sentences | 7:24 | 11 |
| Consolidation | sách tr. 83 | `U06-consolidation` — Consolidation: Speaking, Vocabulary, Errors | 9:35 | 14 |
| Exam practice | sách tr. 84–85 | `U06-exam-listening-1` — Exam practice: Listening — an estate agent shows a house (questions 1–12) | 9:52 | 11 |
| Exam practice | sách tr. 84–85 | `U06-exam-listening-2` — Exam practice: Listening — a lecture about what makes a good city (questions 13–20) | 7:58 | 6 |
| Ôn unit + sổ lỗi | — | **chưa có video** | — | — |

**Kết luận:** Unit 6 có video cho mọi phần có trang trong Course Book (6/7 phần), 11 video, mọi video có hình trong sách và
theo khuôn đáp án hiện sau (phần đầu file, mục 8.2). Track 61 và 66 có file nên phát thẳng, có phụ đề từng câu; Track 59, 60,
67–70 không có file nên các giọng đọc lại Tapescript. Video Unit 6 dài hơn Unit 5 vì bài nghe dài (Track 61: 4:13, Track 66:
5:21), bài đọc hai trang và Exam practice chỉ có phần Nghe (20 câu, chia hai video) — quy ước "đủ mọi bài tập, cần dài hơn
thì dài hơn" (CLAUDE.md, đợt 33). Chưa có 4 video luyện nói thêm Unit 4–6 (mục 9, P2-57).

## 3d. Unit 7 · Movement — độ phủ video

Bảng in bằng lệnh `coverage` sau đợt 52:

### U07 · Movement — 6/7 phần có video, 11 video, 1:43:31

| Phần | Trang | Video | Dài | Chương |
|---|---|---|---|---|
| Speaking & Vocabulary | sách tr. 86–87 | `U07-speaking-1` — Vocabulary 1: methods of transport, Speaking 1: how often you do something | 8:27 | 14 |
| Speaking & Vocabulary | sách tr. 86–87 | `U07-speaking-2` — Vocabulary 2: ways of travelling, Speaking 2–3: answering questions, expressing opinions | 14:01 | 17 |
| Listening | Listening tr. 88–89 | `U07-listening-1` — Listening 1–2: completing a summary, making sure answers fit | 11:43 | 12 |
| Listening | Listening tr. 88–89 | `U07-listening-2` — Listening 3: practise completing a summary | 13:06 | 10 |
| Reading | sách tr. 90–92 | `U07-reading-1` — Reading 1: recognizing facts and opinions | 8:35 | 10 |
| Reading | sách tr. 90–92 | `U07-reading-2` — Reading 2: practise identifying facts and opinions | 12:42 | 13 |
| Writing | sách tr. 93–94 | `U07-writing-1` — Writing 1: linking words | 7:12 | 8 |
| Writing | sách tr. 93–94 | `U07-writing-2` — Writing 2: practice with linking words | 5:28 | 8 |
| Consolidation | sách tr. 95 | `U07-consolidation` — Consolidation: Speaking, Vocabulary, Errors | 7:55 | 10 |
| Exam practice | sách tr. 96–97 | `U07-exam-reading-1` — Exam practice: Reading 1 — How to get around India | 8:14 | 7 |
| Exam practice | sách tr. 96–97 | `U07-exam-reading-2` — Exam practice: Reading 2 — True, false or not given · Summary | 6:08 | 6 |
| Ôn unit + sổ lỗi | — | **chưa có video** | — | — |

**Kết luận:** Unit 7 có video cho mọi phần có trang trong Course Book (6/7 phần), 11 video, mọi video có hình trong sách và
theo khuôn đáp án hiện sau (mục 8.3). Track 76 và 78 có file nên phát thẳng, có phụ đề từng câu (Track 77, 79 chỉ là lời dẫn);
Track 73–75 không có file nên các giọng đọc lại Tapescript. Exam practice chỉ có phần Đọc (15 câu) nên chia hai video.
Chưa có 4 video luyện nói thêm Unit 4–7 (mục 9, P2-57).

## 3e. Unit 8 · Time — độ phủ video

Bảng in bằng lệnh `coverage` sau đợt 53:

### U08 · Time — 6/7 phần có video, 11 video, 1:35:35

| Phần | Trang | Video | Dài | Chương |
|---|---|---|---|---|
| Speaking & Vocabulary | sách tr. 98–99 | `U08-speaking-1` — Speaking 1: time, Vocabulary 1–2: time expressions | 9:17 | 14 |
| Speaking & Vocabulary | sách tr. 98–99 | `U08-speaking-2` — Speaking 2–3: questions and answers, answering the question | 12:04 | 12 |
| Listening | Listening tr. 100–101 | `U08-listening-1` — Listening 1: completing a table | 10:13 | 7 |
| Listening | Listening tr. 100–101 | `U08-listening-2` — Listening 2: practise completing a table, Key vocabulary | 11:35 | 10 |
| Reading | sách tr. 102–104 | `U08-reading-1` — Reading 1–2: understanding the general idea, completing a summary | 11:10 | 12 |
| Reading | sách tr. 102–104 | `U08-reading-2` — Reading 3: practising completing a summary | 8:04 | 8 |
| Writing | sách tr. 105–106 | `U08-writing-1` — Writing: making a request (A–D) | 7:01 | 8 |
| Writing | sách tr. 105–106 | `U08-writing-2` — Writing: making a request (E–H) | 6:15 | 7 |
| Consolidation | sách tr. 107 | `U08-consolidation` — Consolidation: Speaking, Vocabulary, Errors | 8:27 | 13 |
| Exam practice | sách tr. 108–109 | `U08-exam-writing-1` — Exam practice: Writing 1 — understanding the task, ideas | 6:06 | 9 |
| Exam practice | sách tr. 108–109 | `U08-exam-writing-2` — Exam practice: Writing 2 — writing the letter | 5:22 | 7 |
| Ôn unit + sổ lỗi | — | **chưa có video** | — | — |

**Kết luận:** Unit 8 có video cho mọi phần có trang trong Course Book (6/7 phần), 11 video, mọi video có hình trong sách
và theo khuôn đáp án hiện sau (mục 8.4). Track 84, 85, 86 có file nên phát thẳng, có phụ đề từng câu; Track 81–83, 87–88
không có file nên các giọng đọc lại Tapescript. Exam practice chỉ có phần Viết (một đề thư) nên chia hai video: hiểu đề,
tìm ý; viết và soát thư. Chưa có 4 video luyện nói thêm Unit 4–8 (mục 9, P2-57).

## 3f. Unit 9 · Money — độ phủ video

Bảng in bằng lệnh `coverage` sau đợt 54:

### U09 · Money — 6/7 phần có video, 12 video, 1:50:19

| Phần | Trang | Video | Dài | Chương |
|---|---|---|---|---|
| Speaking & Vocabulary | sách tr. 110–111 | `U09-speaking-1` — Vocabulary 1, Speaking 1–2: time and money, shopping habits | 9:53 | 17 |
| Speaking & Vocabulary | sách tr. 110–111 | `U09-speaking-2` — Vocabulary 2, Speaking 3: opposites, expressing opinions | 8:44 | 15 |
| Listening | Listening tr. 112–113 | `U09-listening-1` — Listening 1: key words that you don't know | 10:39 | 13 |
| Listening | Listening tr. 112–113 | `U09-listening-2` — Listening 2A: a survey about spending habits | 6:59 | 9 |
| Listening | Listening tr. 112–113 | `U09-listening-3` — Listening 2B: the whole survey, Key vocabulary | 11:35 | 13 |
| Reading | sách tr. 114–116 | `U09-reading-1` — Reading 1: understanding references | 10:37 | 26 |
| Reading | sách tr. 114–116 | `U09-reading-2` — Reading 2: How to Save Money in the Workplace, Key vocabulary | 11:09 | 20 |
| Writing | sách tr. 117–118 | `U09-writing-1` — Writing 1: elements of a good composition | 7:35 | 15 |
| Writing | sách tr. 117–118 | `U09-writing-2` — Writing 2: introducing opinions | 6:42 | 16 |
| Consolidation | sách tr. 119 | `U09-consolidation` — Consolidation: Speaking, Vocabulary, Errors | 7:44 | 15 |
| Exam practice | sách tr. 120–121 | `U09-exam-listening-1` — Exam practice: Listening 1 — a talk about managing money (questions 1–13) | 11:00 | 12 |
| Exam practice | sách tr. 120–121 | `U09-exam-listening-2` — Exam practice: Listening 2 — a taxi firm and its accountant (questions 14–23) | 7:40 | 10 |
| Ôn unit + sổ lỗi | — | **chưa có video** | — | — |

**Kết luận:** Unit 9 có video cho mọi phần có trang trong Course Book (6/7 phần), 12 video, mọi video có hình trong sách
và theo khuôn đáp án hiện sau (mục 8.5). Track 92–96 có file nên phát thẳng, có phụ đề từng câu; Track 90, 91, 97–99 không
có file nên các giọng đọc lại Tapescript. Listening 2 chia hai video theo hai bài nghe. Chưa có 4 video luyện nói thêm
Unit 4–9 (mục 9, P2-57).

## 3g. Unit 10 · Feelings — độ phủ video

Bảng in bằng lệnh `coverage` sau đợt 55:

### U10 · Feelings — 6/7 phần có video, 13 video, 1:58:08

| Phần | Trang | Video | Dài | Chương |
|---|---|---|---|---|
| Speaking & Vocabulary | sách tr. 122–123 | `U10-speaking-1` — Speaking 1, Vocabulary 1: situations and feelings | 8:21 | 15 |
| Speaking & Vocabulary | sách tr. 122–123 | `U10-speaking-2` — Speaking 2, Vocabulary 2: how you feel, extreme adjectives | 8:30 | 16 |
| Speaking & Vocabulary | sách tr. 122–123 | `U10-speaking-3` — Speaking part 2: something exciting, a surprise | 6:31 | 12 |
| Listening | Listening tr. 124–125 | `U10-listening-1` — Listening 1: preparing to listen | 11:47 | 10 |
| Listening | Listening tr. 124–125 | `U10-listening-2` — Listening 2: classifying | 10:28 | 12 |
| Listening | Listening tr. 124–125 | `U10-listening-3` — Listening 3: practise classifying | 13:00 | 15 |
| Reading | sách tr. 126–128 | `U10-reading-1` — Reading 1–2: topic sentences, Life Can Be Stressful | 10:32 | 17 |
| Reading | sách tr. 126–128 | `U10-reading-2` — Reading 3: practise predicting, Happy People Do More Work! | 8:58 | 17 |
| Writing | sách tr. 129–130 | `U10-writing-1` — Writing 1: preparing to write, a difficult roommate | 8:20 | 18 |
| Writing | sách tr. 129–130 | `U10-writing-2` — Writing 2: the letter, linking words | 8:35 | 19 |
| Consolidation | sách tr. 131 | `U10-consolidation` — Consolidation: polite answers, spelling, word building, errors | 9:49 | 21 |
| Exam practice | sách tr. 132–133 | `U10-exam-reading-1` — Exam practice: Reading 1, An Angry Heart | 7:28 | 18 |
| Exam practice | sách tr. 132–133 | `U10-exam-reading-2` — Exam practice: Reading 2, complete the notes | 5:49 | 13 |
| Ôn unit + sổ lỗi | — | **chưa có video** | — | — |

**Kết luận:** Unit 10 có video cho mọi phần có trang trong Course Book (6/7 phần), 13 video, mọi video có hình trong sách
và theo khuôn đáp án hiện sau (mục 8.6). Track 106–110 có file nên phát thẳng, có phụ đề từng câu; Track 101–104 và
111–114 không có file nên các giọng đọc lại Tapescript. Đây là unit cuối của Section 2. Chưa có 4 video luyện nói thêm
Unit 4–10 (mục 9, P2-57).

## 3h. Unit 11 · Health — độ phủ video

Bảng in bằng lệnh `coverage` sau đợt 56:

### U11 · Health — 6/7 phần có video, 13 video, 1:42:04

| Phần | Trang | Video | Dài | Chương |
|---|---|---|---|---|
| Speaking & Vocabulary | sách tr. 138–139 | `U11-speaking-1` — Vocabulary 1, Speaking 1: healthy habits, your lifestyle | 7:22 | 14 |
| Speaking & Vocabulary | sách tr. 138–139 | `U11-speaking-2` — Vocabulary 2, Speaking 2: health problems and advice | 8:00 | 16 |
| Speaking & Vocabulary | sách tr. 138–139 | `U11-speaking-3` — Vocabulary 3, Speaking 3: accidents and stories | 7:41 | 18 |
| Listening | Listening tr. 140–141 | `U11-listening-1` — Listening 1: flow charts (Track 121) | 9:19 | 16 |
| Listening | Listening tr. 140–141 | `U11-listening-2` — Listening 2: practice with flow charts (Track 122) | 9:09 | 15 |
| Reading | sách tr. 142–144 | `U11-reading-1` — Reading 1–2: sentence completion, Fitness club | 7:51 | 14 |
| Reading | sách tr. 142–144 | `U11-reading-2` — Reading 3: sentence completion, FEELGOOD | 8:29 | 20 |
| Writing | sách tr. 145–146 | `U11-writing-1` — Writing 1: preparing to write about smoking | 6:28 | 14 |
| Writing | sách tr. 145–146 | `U11-writing-2` — Writing 2: nouns that help link a text | 6:48 | 14 |
| Consolidation | sách tr. 147 | `U11-consolidation-1` — Consolidation: tell a story in Speaking Part 2 | 8:49 | 16 |
| Consolidation | sách tr. 147 | `U11-consolidation-2` — Consolidation: vocabulary and errors | 6:42 | 14 |
| Exam practice | sách tr. 148–149 | `U11-exam-writing-1` — Exam Practice, Writing A–D: health care, plan | 8:10 | 17 |
| Exam practice | sách tr. 148–149 | `U11-exam-writing-2` — Exam Practice, Writing E–F: write the composition | 7:16 | 17 |
| Ôn unit + sổ lỗi | — | **chưa có video** | — | — |

**Kết luận:** Unit 11 có video cho mọi phần có trang trong Course Book (6/7 phần), 13 video, mọi video có hình trong sách
và theo khuôn đáp án hiện sau (mục 8.7). Track 121, 122 có file nên phát thẳng, có phụ đề từng câu; Track 120, 123, 124
không có file nên các giọng đọc lại Tapescript. Chưa có 4 video luyện nói thêm Unit 4–11 (mục 9, P2-57).

## 3i. Unit 12 · Nature — độ phủ video

Bảng in bằng lệnh `coverage` sau đợt 57:

### U12 · Nature — 6/7 phần có video, 18 video, 2:20:54

| Phần | Trang | Video | Dài | Chương |
|---|---|---|---|---|
| Speaking & Vocabulary | sách tr. 150–151 | `U12-speaking-1` — Vocabulary 1, 2: climate, seasons and weather | 7:29 | 15 |
| Speaking & Vocabulary | sách tr. 150–151 | `U12-speaking-2` — Grammar check, Speaking 1: it is or there is? | 6:33 | 14 |
| Speaking & Vocabulary | sách tr. 150–151 | `U12-speaking-3` — Speaking 2, 3: better answers, temperature | 7:57 | 14 |
| Listening | Listening tr. 152–153 | `U12-listening-1` — Listening 1, 2: a weather forecast, a conversation | 9:54 | 15 |
| Listening | Listening tr. 152–153 | `U12-listening-2` — Listening 3, 4A: formal or informal? | 11:36 | 17 |
| Listening | Listening tr. 152–153 | `U12-listening-3` — Listening 4B: sandstorms, a holiday in Egypt | 7:57 | 11 |
| Listening | Listening tr. 152–153 | `U12-listening-4` — Listening 4B: hurricanes and floods | 9:29 | 13 |
| Reading | sách tr. 154–156 | `U12-reading-1` — Reading 1, 2A: earthquakes, three types of text | 6:51 | 18 |
| Reading | sách tr. 154–156 | `U12-reading-2` — Reading 2B–C, 3A: recognize the type of text | 7:45 | 21 |
| Reading | sách tr. 154–156 | `U12-reading-3` — Reading 3B–E: summary, true – false – not given | 7:57 | 22 |
| Writing | sách tr. 157–158 | `U12-writing-1` — Writing 1, 2A: zoos, understanding the task | 6:48 | 15 |
| Writing | sách tr. 157–158 | `U12-writing-2` — Writing 2B–C: a discussion about zoos | 7:37 | 12 |
| Writing | sách tr. 157–158 | `U12-writing-3` — Writing 3: the two main paragraphs | 7:19 | 16 |
| Consolidation | sách tr. 159 | `U12-consolidation-1` — Consolidation: Speaking Part 3, the environment | 6:58 | 13 |
| Consolidation | sách tr. 159 | `U12-consolidation-2` — Consolidation: vocabulary and errors | 6:56 | 14 |
| Exam practice | sách tr. 160–161 | `U12-exam-listening-1` — Exam Practice, Listening A: safe in a storm | 7:34 | 16 |
| Exam practice | sách tr. 160–161 | `U12-exam-listening-2` — Exam Practice, Listening B: the family holiday | 7:12 | 13 |
| Exam practice | sách tr. 160–161 | `U12-exam-listening-3` — Exam Practice, Listening C: avalanches | 7:03 | 15 |
| Ôn unit + sổ lỗi | — | **chưa có video** | — | — |

**Kết luận:** Unit 12 có video cho mọi phần có trang trong Course Book (6/7 phần), 18 video, mọi video có hình trong sách
và theo khuôn đáp án hiện sau (mục 8.8). Track 128–133 có file nên phát thẳng, có phụ đề từng câu; Track 126, 127, 134–138
không có file nên các giọng đọc lại Tapescript. Chưa có 4 video luyện nói thêm Unit 4–12 (mục 9, P2-57).

## 3j. Unit 13 · Construction — độ phủ video

Bảng in bằng lệnh `coverage` sau đợt 58:

### U13 · Construction — 6/7 phần có video, 17 video, 1:57:50

| Phần | Trang | Video | Dài | Chương |
|---|---|---|---|---|
| Speaking & Vocabulary | sách tr. 162–163 | `U13-speaking-1` — Vocabulary 1: types of home, rooms and floors | 6:15 | 12 |
| Speaking & Vocabulary | sách tr. 162–163 | `U13-speaking-2` — Speaking 1: talk about your home | 5:28 | 13 |
| Speaking & Vocabulary | sách tr. 162–163 | `U13-speaking-3` — Vocabulary 2: your neighbourhood | 5:12 | 13 |
| Speaking & Vocabulary | sách tr. 162–163 | `U13-speaking-4` — Speaking 2: contrasting ideas | 7:03 | 16 |
| Listening | Listening tr. 164–165 | `U13-listening-1` — Listening 1: describe a building | 5:07 | 13 |
| Listening | Listening tr. 164–165 | `U13-listening-2` — Listening 2: the Taj Mahal, spelling | 8:40 | 14 |
| Listening | Listening tr. 164–165 | `U13-listening-3` — Listening 3: the Millennium Dome | 10:17 | 17 |
| Reading | sách tr. 166–168 | `U13-reading-1` — Reading 1, 2: a big dam, longer texts | 7:40 | 16 |
| Reading | sách tr. 166–168 | `U13-reading-2` — Reading 3: the Aswan High Dam, headings | 9:36 | 18 |
| Reading | sách tr. 166–168 | `U13-reading-3` — Reading 3: numbers, benefits and problems | 6:25 | 17 |
| Writing | sách tr. 169–170 | `U13-writing-1` — Writing 1: problems when you rent | 5:53 | 13 |
| Writing | sách tr. 169–170 | `U13-writing-2` — Writing 2: plan a letter of complaint | 6:35 | 14 |
| Writing | sách tr. 169–170 | `U13-writing-3` — Writing 3: correct the letter | 8:03 | 19 |
| Consolidation | sách tr. 171 | `U13-consolidation-1` — Consolidation: four cards for Speaking Part 2 | 6:00 | 16 |
| Consolidation | sách tr. 171 | `U13-consolidation-2` — Consolidation: vocabulary and errors | 5:16 | 13 |
| Exam practice | sách tr. 172–173 | `U13-exam-reading-1` — Exam practice: Reading 1, the oldest building | 7:52 | 19 |
| Exam practice | sách tr. 172–173 | `U13-exam-reading-2` — Exam practice: Reading 2, paragraphs and summary | 6:27 | 18 |
| Ôn unit + sổ lỗi | — | **chưa có video** | — | — |

**Kết luận:** Unit 13 có video cho mọi phần có trang trong Course Book (6/7 phần), 17 video, mọi video có hình trong sách
và theo khuôn đáp án hiện sau (mục 8.9). Track 143, 144 có file nên phát thẳng, có phụ đề từng câu; Track 140–142, 145
không có file nên các giọng đọc lại Tapescript. Chưa có 4 video luyện nói thêm Unit 4–13 (mục 9, P2-57).

## 3k. Unit 14 · Technology — độ phủ video

Bảng in bằng lệnh `coverage` sau đợt 59:

### U14 · Technology — 6/7 phần có video, 19 video, 2:01:03

| Phần | Trang | Video | Dài | Chương |
|---|---|---|---|---|
| Speaking & Vocabulary | sách tr. 174–175 | `U14-speaking-1` — Vocabulary 1: machines, appliances and gadgets | 6:05 | 12 |
| Speaking & Vocabulary | sách tr. 174–175 | `U14-speaking-2` — Speaking 1: what is it for? | 5:14 | 13 |
| Speaking & Vocabulary | sách tr. 174–175 | `U14-speaking-3` — Vocabulary 2: how technology affects you | 5:03 | 12 |
| Speaking & Vocabulary | sách tr. 174–175 | `U14-speaking-4` — Speaking 2: giving examples | 7:36 | 14 |
| Listening | Listening tr. 176–177 | `U14-listening-1` — Listening 1: accents and inventions | 5:18 | 11 |
| Listening | Listening tr. 176–177 | `U14-listening-2` — Listening 1: four speakers | 7:41 | 11 |
| Listening | Listening tr. 176–177 | `U14-listening-3` — Listening 2: boomerangs and television | 9:18 | 12 |
| Listening | Listening tr. 176–177 | `U14-listening-4` — Listening 2: the space shuttle and ovens | 8:33 | 15 |
| Reading | sách tr. 178–180 | `U14-reading-1` — Reading 1, 2: timing and speed | 6:31 | 15 |
| Reading | sách tr. 178–180 | `U14-reading-2` — Reading 3: dishwasher safety | 6:56 | 18 |
| Reading | sách tr. 178–180 | `U14-reading-3` — Reading 3: e-mail rules at work | 7:19 | 18 |
| Reading | sách tr. 178–180 | `U14-reading-4` — Reading 3: key vocabulary, prepositions | 5:25 | 14 |
| Writing | sách tr. 181–182 | `U14-writing-1` — Writing 1: having enough to say | 6:35 | 14 |
| Writing | sách tr. 181–182 | `U14-writing-2` — Writing 2: making sure you write enough | 6:17 | 14 |
| Writing | sách tr. 181–182 | `U14-writing-3` — Writing 2: add your own example | 5:28 | 13 |
| Consolidation | sách tr. 183 | `U14-consolidation-1` — Consolidation: speaking, two cards | 5:18 | 13 |
| Consolidation | sách tr. 183 | `U14-consolidation-2` — Consolidation: vocabulary and errors | 5:25 | 11 |
| Exam practice | sách tr. 184–185 | `U14-exam-writing-1` — Exam practice: Writing 1, children and TV | 5:37 | 13 |
| Exam practice | sách tr. 184–185 | `U14-exam-writing-2` — Exam practice: Writing 2, write and check | 5:22 | 13 |
| Ôn unit + sổ lỗi | — | **chưa có video** | — | — |

**Kết luận:** Unit 14 có video cho mọi phần có trang trong Course Book (6/7 phần), 19 video, mọi video có hình trong sách
và theo khuôn đáp án hiện sau (mục 8.10). Track 150–152 có file nên phát thẳng, có phụ đề từng câu; Track 147–149 không có
file nên các giọng đọc lại Tapescript. Chưa có 4 video luyện nói thêm Unit 4–14 (mục 9, P2-57).

## 3l. Unit 15 · Society — độ phủ video

Bảng in bằng lệnh `coverage` sau đợt 60:

### U15 · Society — 6/7 phần có video, 28 video, 2:45:51

| Phần | Trang | Video | Dài | Chương |
|---|---|---|---|---|
| Speaking & Vocabulary | sách tr. 186–187 | `U15-speaking-1` — Vocabulary 1: social issues | 6:26 | 16 |
| Speaking & Vocabulary | sách tr. 186–187 | `U15-speaking-2` — Speaking 1: discussing social issues | 5:26 | 11 |
| Speaking & Vocabulary | sách tr. 186–187 | `U15-speaking-3` — Vocabulary 2: eight crimes | 5:31 | 13 |
| Speaking & Vocabulary | sách tr. 186–187 | `U15-speaking-4` — Vocabulary 2, Speaking 2: crime and punishment | 5:41 | 13 |
| Speaking & Vocabulary | sách tr. 186–187 | `U15-speaking-5` — Speaking 3: when you can't remember a word | 6:26 | 14 |
| Listening | Listening tr. 188–189 | `U15-listening-1` — Listening 1: a talk about homelessness | 8:58 | 10 |
| Listening | Listening tr. 188–189 | `U15-listening-2` — Listening 2: transferring your answers | 5:24 | 12 |
| Listening | Listening tr. 188–189 | `U15-listening-3` — Listening 2: questions and an answer sheet | 6:45 | 12 |
| Listening | Listening tr. 188–189 | `U15-listening-4` — Listening 3: why people become homeless | 6:37 | 8 |
| Listening | Listening tr. 188–189 | `U15-listening-5` — Listening 3: transfer and check | 6:44 | 13 |
| Reading | sách tr. 190–192 | `U15-reading-1` — Reading 1: words for bullying | 5:20 | 12 |
| Reading | sách tr. 190–192 | `U15-reading-2` — Reading 2: checking your answers | 6:29 | 12 |
| Reading | sách tr. 190–192 | `U15-reading-3` — Reading 3: workplace bullies | 5:51 | 18 |
| Reading | sách tr. 190–192 | `U15-reading-4` — Reading 3: complete the summary | 5:13 | 15 |
| Reading | sách tr. 190–192 | `U15-reading-5` — Reading 3: key vocabulary, passive -ing | 5:14 | 17 |
| Writing | sách tr. 193–194 | `U15-writing-1` — Writing 1: problems in a town | 5:05 | 12 |
| Writing | sách tr. 193–194 | `U15-writing-2` — Writing 1, 2: a letter of advice | 5:37 | 12 |
| Writing | sách tr. 193–194 | `U15-writing-3` — Writing 3: choosing the best lines (1) | 5:32 | 14 |
| Writing | sách tr. 193–194 | `U15-writing-4` — Writing 3: choosing the best lines (2) | 5:51 | 14 |
| Consolidation | sách tr. 195 | `U15-consolidation-1` — Consolidation: explain eight words | 5:07 | 11 |
| Consolidation | sách tr. 195 | `U15-consolidation-2` — Consolidation: speaking, two cards | 5:05 | 11 |
| Consolidation | sách tr. 195 | `U15-consolidation-3` — Consolidation: vocabulary and errors | 5:16 | 13 |
| Exam practice | sách tr. 196–199 | `U15-exam-listening-1` — Exam practice: Listening 1, a call about graffiti | 5:58 | 11 |
| Exam practice | sách tr. 196–199 | `U15-exam-listening-2` — Exam practice: Listening 2, a call about rubbish | 6:11 | 12 |
| Exam practice | sách tr. 196–199 | `U15-exam-reading-1` — Exam practice: Reading 1, does prison work? | 7:02 | 13 |
| Exam practice | sách tr. 196–199 | `U15-exam-reading-2` — Exam practice: Reading 2, short answers | 5:10 | 14 |
| Exam practice | sách tr. 196–199 | `U15-exam-writing-1` — Exam practice: Writing 1, points for and against | 5:22 | 13 |
| Exam practice | sách tr. 196–199 | `U15-exam-writing-2` — Exam practice: Writing 2, a composition about prison | 6:30 | 15 |
| Ôn unit + sổ lỗi | — | **chưa có video** | — | — |

**Kết luận:** Unit 15 có video cho mọi phần có trang trong Course Book (6/7 phần), 28 video, mọi video có hình trong sách
và theo khuôn đáp án hiện sau (mục 8.11). Track 157–159 có file nên phát thẳng, có phụ đề từng câu (158, 159 chỉ có lời
đề, bài nói là Track 157); Track 155, 156, 160 không có file nên các giọng đọc lại Tapescript. Chưa có 4 video luyện nói
thêm Unit 4–15 (mục 9, P2-57).

## 4. Lịch sử từng video

| Đợt | Video | Nội dung chính | Kiểu cảnh | Nguồn đáp án |
|---|---|---|---|---|
| 3 → 4 | `U01-speaking-1` Speaking 1 | Từ mới, bài A nối tranh – câu hỏi, câu trả lời mẫu, Grammar check, "Đến lượt bạn" | title, bullets, vocab, match, qa, compare, practice | Answer key + gợi ý |
| 3 → 4 | `U01-speaking-2` Speaking 2 | Bài A nối câu hỏi – câu trả lời, phát âm, lỗi thường gặp, luyện hỏi – đáp | pairs, qa, errors, practice | Answer key + gợi ý |
| 5 | `U01-writing-1` Writing 1 | Sáu bước viết, chia 20 phút, thư thân mật mẫu 160 từ đọc thành tiếng | order, timing, letter | Gợi ý (thư mẫu tự viết) |
| 5 | `U01-writing-2` Writing 2 | Các loại thư, câu mở đầu / kết thư, thư trang trọng mẫu 154 từ | pairs, compare, letter | Answer key + gợi ý |
| 6 | `U01-writing-3` Writing 3 | Bài A, B (thư của Bruno), C; thư mẫu của Lan 156 từ; cách làm đề Workbook tr. 6 | order, letter, compare | Đọc từ thư trong sách |
| 7 | `U01-vocabulary` Vocabulary 1–3 | Nghe – chép 10 từ, /ʌ/, các giai đoạn cuộc đời, từ khóa để nói, thêm ví dụ | blanks, match, order, vocab, letter | Tapescript Track 3 + gợi ý |
| 9 | `U01-consolidation` Consolidation | Speaking A–C (Phần 1 bài thi Nói), Vocabulary A–C (từ gia đình, dạng từ, trọng âm), sửa 8 lỗi | qa, practice, blanks (câu điền từ), bullets, errors | Tapescript Track 8 (trọng âm); còn lại là đáp án gợi ý |
| 9 | `U01-exam-listening` Exam practice: Listening | Điền ghi chú 1–4, trắc nghiệm 5–7, bản đồ 8–9; Emma (lễ tân) và Tom (khách) **đọc lại Track 9** theo Tapescript, chia 3 đoạn; mẹo nghe từ đồng nghĩa, bẫy | blanks + mcq + match có `hide_text` (đợt 48: bỏ khỏi kịch bản, video chưa dựng lại), `roles` | Tapescript Track 9 |
| 9 | `U01-exam-reading` Exam practice: Reading | Đọc lướt chọn chủ đề, Emma đọc bài "Perspectives of work…", từ khóa, nối câu 1–5 với đoạn A–E, mẹo dạng bài | mcq (`keys` 1/2/3), letter, vocab, pairs | Suy ra từ bài đọc, có câu bằng chứng |
| 11 | `U01-listening-1` Listening 1 | Đoán loại thông tin còn thiếu (nối 10 câu với a–j), viết hoa hay viết số, **phát Track 5** một lần rồi **phát lại từng câu** (`start` / `end`) và chữa ngay | pairs, bullets, blanks + `track` | Tapescript Track 5 + suy ra |
| 11 | `U01-listening-2` Listening 2 | Phiếu nhân viên Esco Engineering của Peter và Jane, **phát Track 7**, đáp án kèm câu nghe được (đánh vần Austin, Moore, Cedar), tự đánh giá, address / age / marital status | bullets, blanks + `track` | Answer key Listening 2A |
| 11 | `U01-reading-1` Reading 1: skimming | Nối 6 văn bản (ảnh cắt từ trang sách) với nguồn, cách đọc lướt (hình, hình thức, từ khóa), mục đích văn bản, định nghĩa skimming | match (ảnh), bullets, pairs, blanks | Suy ra từ bài |
| 11 | `U01-reading-2` Reading 2: practise skimming | Sáu nguồn, nối văn bản A–C và D–F (hai ảnh cắt từ hai trang), tự đánh giá, 6 từ trong ngữ cảnh | bullets, match ×2, blanks (`hint` dài) | Answer key Reading 2A + suy ra |
| 14 | `U01-speaking-practice` Speaking practice 1 | Hỏi qua lại **gia đình** (8 cặp) và **nơi ở, quê nhà** (8); **thi thử 1** (Emma giám khảo, Tom thí sinh): Phần 1 (8 câu), thẻ đề Phần 2 "an older person in your family who you admire" + ghi chú + bài nói mẫu 123 từ, Phần 3 (4 câu) | title, qa + `ask` / `by` / `roles`, bullets, letter (nhãn vai) | Câu trả lời mẫu tự viết bằng từ vựng Unit 1 |
| 14 | `U01-speaking-practice-2` Speaking practice 2 | Hỏi qua lại **tuổi thơ** (8), **thời gian rảnh** (8), **việc học, công việc** (6); **thi thử 2 đổi vai** (Tom giám khảo, Emma thí sinh): Phần 1 (7 câu), Phần 2 "a happy memory from your childhood" (bài nói của Emma), Phần 3 (4 câu) | title, qa, bullets, letter | Tự viết |
| 14 | `U01-speaking-practice-3` Speaking practice 3 | Hỏi qua lại **các giai đoạn cuộc đời** (8), **sinh nhật, Tết, lễ hội** (8), **bạn bè** (6), **tương lai** (4); **thi thử 3**: cùng thẻ đề Phần 2 "a family celebration that you enjoyed" — Tom (Tết) và Emma (kỷ niệm 50 năm ngày cưới của ông bà), Phần 3 hỏi hai chiều | title, qa, bullets, letter | Tự viết |
| 14 | `U01-speaking-practice-4` Speaking practice 4 | Hỏi qua lại **sinh hoạt hằng ngày** (8), **tên gọi** (6), **ảnh** (6); **thi thử 4**: Phần 2 "a friend you have known for a long time" (Tom), Phần 3 hỏi hai chiều | title, qa, bullets, letter | Tự viết |
| 10 | `U02-speaking-1` Vocabulary 1 & Speaking 1 | Chính tả 8 môn học, đuôi -ics, nối tranh, kể về trường cũ, quá khứ đơn (có / bất quy tắc), *Watch out!*, đuôi -ed /t/ /d/ /ɪd/ | blanks, vocab, match, qa, errors, practice | Chắc chắn (chính tả, dạng quá khứ) + gợi ý (nối tranh); Track 12–13 |
| 10 | `U02-speaking-2` Speaking 2 & Vocabulary 2 | Track 14 đọc lại với **ba giọng** (Emma giám khảo, Tom, Mai `af_bella`), chọn câu trả lời hay hơn, trả lời + lý do + chi tiết, P/N 10 câu, cụm từ thích / không thích, bài nói mẫu của Mai | mcq + `hide_text` (đợt 48: bỏ khỏi kịch bản, video chưa dựng lại) + `roles`, compare, blanks, vocab, letter | Tapescript Track 14 + gợi ý |
| 10 | `U02-listening-1` Listening 1: numbers | -teen / -ty, số hàng trăm có *and*, số hàng nghìn; **phát Track 15–17 của sách** | compare, blanks (lưới), bullets + `track` | Tapescript Track 16 |
| 10 | `U02-listening-2` Listening 1: months, ordinals, dates | Sắp chữ thành tên tháng, trọng âm tháng, số thứ tự, hai cách đọc ngày, nghe – viết 4 ngày; **Track 18–21** | blanks, bullets, compare, practice + `track` | Tapescript Track 21 |
| 10 | `U02-listening-3` Listening 2 | 12 câu hỏi cuộc gọi đăng ký khóa nhiếp ảnh, **phát nguyên Track 22**, đáp án kèm câu nghe được, bẫy 96/69, course / class / lesson | blanks (12 dòng) + `track` | Answer key Listening 2A |
| 10 | `U02-reading-1` Reading 1: scanning | Đọc lướt 5 trích đoạn học lái xe, **dò tìm có tô vàng từ khóa**, đúng / sai, skimming ≠ scanning | `passage` + `mark`, blanks, mcq, compare | Suy ra từ bài, kèm câu bằng chứng |
| 10 | `U02-reading-2` Reading 2: practise scanning | Trang web "Swimming – safe and fun!" (đọc thành tiếng, 2 trang), nối tranh, 6 câu trả lời ngắn, từ vựng trong ngữ cảnh, collocations | letter (`words`), match, passage + `mark`, blanks, pairs | Answer key Reading 2B + gợi ý |
| 10 | `U02-writing-1` Writing 1 & 2 | Ba phần của thư, độ dài từng phần, quảng cáo và ghi chú của học viên, chọn câu mở đầu tốt nhất, viết câu mở đầu | order, qa, match (✗), mcq (`keys` 1–4) | Gợi ý |
| 10 | `U02-writing-2` Writing 3 & 4 | Câu chủ đề 4-1-2-3, lời hứa → thực tế, xóa 5 từ thừa, **thư phàn nàn hoàn chỉnh đọc thành tiếng (2 trang)**, cụm từ thư phàn nàn | order, compare, qa, errors, letter (`words`), vocab | Answer key Writing 3A, 4B |
| 10 | `U02-consolidation` Consolidation | Từ để hỏi, Track 23 đọc lại, đến lượt bạn, 8 môn học, have / fail / pass / apply / do, trọng âm Track 25, sửa 6 lỗi | blanks, qa, practice, errors, bullets | Tapescript Track 23 + gợi ý |
| 10 | `U02-exam-reading` Exam practice: Reading | Exam tip bài thi Đọc, cách làm, Emma đọc "Are A Levels Just Too Easy?" (2 trang), câu 1–7 chọn đoạn A–D, 8–12 trả lời ngắn, từ khóa | bullets, letter (`words`), pairs, blanks, vocab | Suy ra từ bài, kèm câu bằng chứng |
| 10 | `U02-exam-writing` Exam practice: Writing | Đúng / sai 8 câu về bài thi Viết phần 1, đề thư gửi Learn Fast Driving School, chia 20 phút, dàn ý, **thư mẫu Terry Black**, từ nối, bảng soát lỗi 3 phút | blanks, bullets, timing, letter (`words`), vocab | Answer key Exam Practice Writing B + gợi ý |
| 24 | `U02-speaking-practice` Speaking practice 1 | Hỏi qua lại **thời đi học** (8 cặp) và **môn học, thầy cô** (8); **thi thử 1** (Emma giám khảo, Tom thí sinh): Phần 1 (8 câu), thẻ đề Phần 2 "a teacher who helped you a lot" + ghi chú + bài nói mẫu 122 từ (thầy Nam dạy Hóa), Phần 3 (4 câu: thầy giỏi, lớp nhỏ hay lớp đông, đồng phục, nghề giáo xưa và nay) | title, qa + `ask` / `by` / `roles`, bullets, letter (nhãn vai) | Câu trả lời mẫu tự viết bằng ngữ pháp, từ vựng Unit 2 |
| 24 | `U02-speaking-practice-2` Speaking practice 2 | Hỏi qua lại **học ngoại ngữ** (8) và **kỹ năng mới** (8: lái xe, xe máy, bơi, nấu ăn, học qua video); **thi thử 2 đổi vai** (Tom giám khảo, Emma thí sinh): Phần 1 (7 câu), Phần 2 "a useful skill that you learned" (Emma học lái xe ở Anh — nối với Reading 1), Phần 3 (4 câu) | title, qa, bullets, letter | Tự viết |
| 24 | `U02-speaking-practice-3` Speaking practice 3 | Hỏi qua lại **thi cử** (8) và **cách học, trí nhớ** (8); **thi thử 3**: cùng thẻ đề Phần 2 "an important exam that you took" — Tom (thi đại học) và Emma (A level), Phần 3 hỏi hai chiều (2 + 2) | title, qa, bullets, letter | Tự viết |
| 24 | `U02-speaking-practice-4` Speaking practice 4 | Hỏi qua lại **đại học, khóa học** (8) và **học với công nghệ** (6); **thi thử 4**: Phần 2 "a course that you would like to take in the future" (Tom — khóa nấu ăn), Phần 3 hỏi hai chiều (2 + 2), lời kết: quay lại video 1, trả lời lại mà không nhìn câu mẫu | title, qa, bullets, letter | Tự viết |
| 24 | Dựng lại `U02-speaking-1`, `U02-speaking-2`, `U02-consolidation`, `U02-reading-1`, `U02-listening-2` | Bỏ đếm ngược ở 7 cảnh "Đến lượt bạn". Emma nói "Pause the video, and answer these questions out loud" rồi đọc hết câu hỏi, mỗi câu cách 0,5 giây, câu cuối giữ thêm 1,5 giây. Slide hiện cả danh sách câu kèm gợi ý, tô câu đang đọc. Sửa 8 câu "use" (động từ) | practice (không `wait`) | — |
| 12 | `U03-speaking-1` Speaking 1 & Vocabulary 1 | Bốn ảnh nghề (lưới 2×2), bài nói mẫu 1 phút về ảnh c, 8 tên nghề (Track 28 đọc lại) + trọng âm, work as / for / in / with, 6 tính từ P/N, *Watch out!* | match (`grid`), letter, practice, blanks, bullets, errors | Tapescript Track 28 + suy ra |
| 12 | `U03-speaking-2` Speaking 2 | Câu hỏi về nghề, would / could (tình huống không có thật), nối âm *would you* /wʊdʒuː/, Exam tip Phần 2, hai thẻ đề, chia 1 + 2 phút, ghi chú và **bài nói mẫu 2 phút** (thẻ B), đến lượt bạn (thẻ A, đếm ngược 60 giây ×2) | qa, compare, bullets, errors, match, timing, letter (`words`), practice | Gợi ý |
| 12 | `U03-listening-1` Listening 1: gist | Nhìn tranh (lưới 2×2), **phát Track 31**, nối 4 đoạn, gist là gì, Exam tip đoán trước, đoán từ 4 hình, **phát Track 32**, nối | match (`grid`) + `track`, bullets, blanks | Suy ra từ Tapescript |
| 12 | `U03-listening-2` Listening 2 | **Phát Track 33** cho câu 1–4, **phát lại từng đoạn** cho câu 5–12 (trắc nghiệm, phương án hai dòng), bẫy *garden / new kitchens*, design / staff / customer / product | match (`grid`), mcq + `track` (`start` / `end`), pairs | Answer key Listening 2A |
| 12 | `U03-reading-1` Reading 1 | Bốn nghề (farms, flights, pitch, tips), "The Best Job I Ever Had", **tô cụm diễn đạt lại** cho E (C B A D) và F (C A D B) | match (`grid`), passage + `mark` (thu gọn đoạn) | Suy ra từ bài |
| 12 | `U03-reading-2` Reading 2 | Ba quảng cáo tuyển dụng, nối với mô tả (d b a), câu 4–9 tô cụm từ (C A B C B A), Exam tip đoán và tìm bằng chứng, 5 từ vựng | vocab, passage + `mark`, pairs, bullets, blanks | Answer key Reading 2B |
| 12 | `U03-writing-1` Writing 1: register | Định nghĩa register, VF / QF / INF cho 7 loại thư, nối 8 cách nói trang trọng – thân mật, dấu hiệu văn phong, cùng một tin viết hai kiểu | mcq (`keys` 1–4), blanks, pairs, compare | Suy ra |
| 12 | `U03-writing-2` Writing 2: letter of application | Quảng cáo B cần người thế nào, **thư nháp của Ahmed** (Emma đọc), vị trí 5 mẹo, sửa 6 chỗ quá thân mật, **thư hoàn chỉnh theo Answer key** (Tom đọc, 2 trang), cụm từ thư xin việc | bullets, letter, order, errors, letter (`words`), vocab | Answer key Writing 2D |
| 12 | `U03-consolidation` Consolidation | Lời khuyên Phần 2 (B B A A A A), thẻ đề và **cách hỏi giám khảo** (Track 34 đọc lại), nói 1 phút, 6 cụm hai từ, trọng âm 10 từ (Track 36), sửa 8 lỗi | mcq (`keys` A/B), bullets, qa, practice, pairs, errors | Tapescript Track 34, 36 + gợi ý |
| 12 | `U03-exam-listening` Exam practice: Listening | Làm việc tại nhà — **Track 37 đọc lại bằng bốn giọng** (Mai, Tom = Simon, Jerry), câu 1–2 (b c), chọn 6 trong 10 (A C D E G I) và vì sao loại B F H J | bullets, mcq + `hide_text` (đợt 48: bỏ khỏi kịch bản, video chưa dựng lại) + `roles` | Suy ra từ Tapescript |
| 12 | `U03-exam-reading` Exam practice: Reading | "The Worst Job I Ever Had": câu 1–8 tô cụm diễn đạt lại (C A D A B D B C), câu 9–12 ≤ 2 từ (saved, home, became busier, was late), từ khóa | bullets, passage + `mark`, blanks, vocab | Suy ra từ bài |
| 25 | `U03-speaking-practice` Speaking practice 1 | Hỏi qua lại **việc làm thêm** (8 cặp) và **công việc mơ ước** (8, would / could); **thi thử 1** (Emma giám khảo, Tom thí sinh): Phần 1 (8 câu), thẻ đề Phần 2 "a part-time job you have or had" + ghi chú + bài nói 123 từ (Tom phục vụ quán cà phê), Phần 3 (4 câu: sinh viên làm thêm, học được gì, lương hay việc thú vị, làm thêm giờ) | title, qa + `ask` / `by` / `roles`, bullets, letter | Tự viết bằng ngữ pháp, từ vựng Unit 3 |
| 25 | `U03-speaking-practice-2` Speaking practice 2 | Hỏi qua lại **đồng nghiệp, sếp** (8) và **xin việc, phỏng vấn** (8: past experience, personal qualities); **thi thử 2 đổi vai** (Tom giám khảo, Emma thí sinh): Phần 1 (7 câu), Phần 2 "a person you know who has an interesting job" (anh trai Jack, kỹ sư âm thanh ở nhà hát), Phần 3 (4 câu) | title, qa, bullets, letter | Tự viết |
| 25 | `U03-speaking-practice-3` Speaking practice 3 | Hỏi qua lại **giờ làm, đi làm** (8) và **làm việc ở nhà** (8, nối với Exam practice Listening); **thi thử 3**: cùng thẻ đề Phần 2 "a job you would like to do in the future" — Tom (trưởng phòng marketing công ty cà phê) và Emma (trường ngoại ngữ có quán cà phê ở quê), Phần 3 hỏi hai chiều (2 + 2) | title, qa, bullets, letter | Tự viết |
| 25 | `U03-speaking-practice-4` Speaking practice 4 | Hỏi qua lại **kỹ năng, phẩm chất** (8: computer literate, past experience) và **nghề nghiệp ở Việt Nam và ở Anh** (6); **thi thử 4**: Phần 2 "a job interview that you had" (Tom phỏng vấn thực tập), Phần 3 hỏi hai chiều (2 + 2), lời kết | title, qa, bullets, letter | Tự viết |
| 25 | Dựng lại `U03-speaking-1`, `U03-speaking-2`, `U03-consolidation` | Bỏ đếm ngược ở 3 cảnh "Đến lượt bạn" (lượt nói 30–60 giây): Emma nói rõ chuẩn bị, nói bao lâu rồi nhắc tạm dừng video. Sửa câu trả lời của Tom cho khớp hồ sơ nhân vật (nghề của bố, mẹ, chị; nghề muốn làm) | practice (không `wait`), qa, letter | — |
| 31 | `U04-speaking-1` Speaking 1 & Vocabulary 1 | Sáu ảnh thành tựu (khung đỏ, nhãn tên), **Track 39 đọc lại bằng ba giọng** (Mai, Jerry, Tom; tên bị che bằng "beep"), nối đoạn – ảnh và manh mối, từ vựng 1A (nhãn là ảnh), Grammar check present perfect / past simple (Thatcher mất 2013, Sheikh Khalifa mất 2022), bài nói mẫu về ảnh b, đến lượt bạn | figure, match + `hide_text` (đợt 48: bỏ, dựng lại), letter, practice | Suy ra từ Tapescript Track 39 |
| 31 | `U04-speaking-2` Vocabulary 2 & Speaking 2–3 | Collocation have / achieve / overcome (nhãn là cụm sai), Pronunciation check (Track 40: Emma đọc), thẻ đề Phần 2 "someone who has achieved something special", ghi chú và bài nói mẫu của Tom (mẹ mở cửa hàng hoa ở Đà Lạt), Exam tip Phần 3, 4 câu thảo luận | figure, bullets, letter, qa, practice | Suy ra; Tapescript Track 40 |
| 31 | `U04-listening-1` Listening 1–2 | Đoán nội dung từ lời dẫn, dự đoán của Tom, câu hỏi thuộc chủ đề nào, paraphrase, **phát Track 41** rồi phát lại ba cụm (đáp án a, loại b, loại c) có khung đỏ trên hình Tapescript | figure, compare, mcq + `track` | Suy ra từ Tapescript Track 41 |
| 31 | `U04-listening-2` Listening 3 | Đọc trước câu hỏi, **phát Track 43** ba đoạn (câu 1–4, 5–9, 10), đáp án có nhãn trên hình, bẫy (business / athletes, married, ý trước "but"), tự đánh giá, 6 từ của bài nói | figure + `track`, vocab | Answer key Listening 3B |
| 31 | `U04-reading-1` Reading 1–2 | Ảnh Ainan, đoán T / F, bài báo "Prodigy Ready for University?" hai dải, T / F / NG có khung câu bằng chứng, lời bình của học viên 1D, câu đánh lừa | figure | Answer key Reading 1B–D |
| 31 | `U04-reading-2` Reading 3 | "Who Needs a Degree to Succeed in Business?" (mở đầu, bốn người chia hai dải), nối tiêu đề, 8 câu T / F / NG, câu bằng chứng, từ vựng L / W | figure | Answer key Reading 3B + suy ra |
| 31 | `U04-writing-1` Writing 1–2 | Bốn ảnh về thành công, đề bài luận đầu tiên, ghi chú từ khóa của học viên, Writing 2A và Exam tip, ý của Tom, **Track 44 đọc lại** (Mai, Jerry) và điền 7 ý | figure, compare, blanks + `hide_text` (đợt 48: bỏ, dựng lại) | Gợi ý; Tapescript Track 44 |
| 31 | `U04-writing-2` Writing 2D–F, 3 | Bài luận mẫu viết tay (Jerry đọc, hai dải), tìm ý của bài 2C trong bài, 2F, sáu bước bố cục, dàn bài bốn đoạn | figure, order, compare | Suy ra từ bài luận |
| 31 | `U04-consolidation` Consolidation | Tám câu về Phần 3 (nhãn T / F), **Track 46 đọc lại bằng bốn giọng**, người nói nào trả lời tốt, trả lời mẫu, tạo từ, collocation với have, sửa 4 lỗi | figure, bullets + `hide_text` (đợt 48: bỏ, dựng lại), qa | Suy ra; Tapescript Track 46 |
| 31 | `U04-exam-reading` Exam practice: Reading | Quảng cáo "London History Museum" ba dải, nối ảnh – mục, tìm mục chứa thông tin, 7 câu T / F / NG, câu bằng chứng, 6 từ | figure, vocab | Suy ra, kèm câu bằng chứng |
| 31 | `U04-exam-writing` Exam practice: Writing | Đề "talent alone" (nhãn là nghĩa từ khóa), ý của Tom, bài luận mẫu Michael Jordan (cắt từ Answer key, ba dải, nhãn vai trò từng đoạn), cụm từ hay, chia 40 phút | figure, compare, vocab, timing | Answer key Exam Practice Writing C |
| 35 | `U05-speaking-1` Vocabulary 1, Grammar check, Pronunciation check | Sáu ảnh (hai dải), điền động từ rồi **Track 48 đọc lại** (Jerry, Tom, Mai) mới hiện đáp án, have / make / use, động từ trạng thái, Watch out (sửa sau khi tạm dừng), /t/ của don't, can't (Track 49: Tom đọc), luyện nói theo | figure, blanks, errors, practice | Tapescript Track 48; suy ra |
| 35 | `U05-speaking-2` Speaking 1–2 | Bốn ảnh nghề, câu hỏi 1B, Exam tip Phần 1, **Track 50–51 đọc lại** (Emma giám khảo, Jerry Speaker A, Mai Speaker B), người trả lời tốt hơn, cụm nêu ý kiến, câu trả lời mẫu của Tom, đến lượt bạn | figure, qa, blanks, practice | Suy ra từ Tapescript |
| 35 | `U05-listening-1` Listening 1 | Năm sơ đồ (ba hình), đoán nội dung, **phát Track 52** rồi nối đoạn – sơ đồ, chỗ trống trên sơ đồ (Track 53 + bốn đoạn của Track 52), đúng / sai về cách điền sơ đồ, Exam tip | figure, match, blanks | Tapescript; 1D gợi ý |
| 35 | `U05-listening-2` Listening 2 | Sơ đồ bộ não, **Track 54 chia hai phần** (câu 1–6 nối, 7–14 một từ), đáp án kèm câu nghe được và paraphrase, tự đánh giá, Key vocabulary | figure, match, blanks | Answer key |
| 35 | `U05-reading-1` Reading 1–2 | Đoán nghĩa capacity, sieve (tranh a–d), tune in, alert, judgement, brainy … in two minds trong ngữ cảnh, câu của Tom và Mai | figure, mcq, blanks, qa | Suy ra |
| 35 | `U05-reading-2` Reading 3 | Câu hỏi trước, quảng cáo **Memory Enhancer** ba dải (Mai đọc), 6 câu T / F / NG, 6 câu ≤ 3 từ, nghĩa mười từ tô vàng, remember / recall / memorize | blanks, figure, bullets | Answer key |
| 35 | `U05-writing-1` Writing 1, 2A–B | Hai ảnh lớp học, đề bài viết, ghi chú trên đề, bảng bốn cột, xếp 8 ý rồi bảng đầy đủ, thêm ý của bạn | figure, qa, blanks, compare | Suy ra |
| 35 | `U05-writing-2` Writing 2C–D | Bài A (Mai đọc) và bài B ba dải (Tom đọc), chọn bài trước, **nhận xét của giám khảo** cắt từ Answer key, dàn bài năm đoạn, đến lượt bạn viết | figure, qa, compare, bullets, practice | Answer key |
| 35 | `U05-consolidation` Consolidation | Lời khuyên từ vựng, câu trả lời tốt hơn, câu trả lời của Tom, chính tả, trọng âm (Track 55: Emma đọc), họ từ, sửa 5 lỗi | mcq, figure, blanks, qa, practice | Suy ra |
| 35 | `U05-exam-listening` Exam practice: Listening | Bài nói về mind-mapping — **Track 56 đọc lại bằng giọng giảng viên** (`bf_isabella`), câu 1–6 ghi chú, 7–14 nhãn sơ đồ tư duy (không theo thứ tự số) | blanks, figure | Suy ra theo Tapescript |
| 35 | `U05-exam-reading` Exam practice: Reading | Trang **What is Mensa?** ba dải (Mai đọc), câu 1–2 a/b/c, 3–5 chọn ba trong sáu, 6–10 T / F / NG, câu bằng chứng | figure, mcq, blanks | Suy ra |
| 47 | Làm lại `U03-speaking-1` Speaking 1 & Vocabulary 1 | **Khung cụm từ bài 1B** khi giảng (khung đỏ từng cụm) và khi "Đến lượt bạn" (cùng bốn ảnh); hình trong sách ở mọi bài (ảnh 1A, chỗ trống 1A–B, 1C, bài 1D và Exam tip, sáu câu 1E, Watch out); nghe – chép đọc mỗi từ hai lần; đáp án hiện sau; bỏ 12 dòng `wait`; thêm "Đến lượt bạn" cho 1D | figure, letter, blanks, bullets, practice, errors | Tapescript Track 28 + suy ra |
| 48 | Dựng lại `U04-speaking-1`, `U04-writing-1`, `U04-consolidation`, `U05-speaking-1`, `U05-speaking-2`, `U05-exam-listening` | Bỏ `hide_text`: lời của bài nghe do các giọng đọc lại (Track 39, 44, 46, 48, 50–51, 56) hiện ở thanh phụ đề như mọi câu thoại, không còn "Listen carefully…"; nội dung, thời lượng như cũ | như cũ, không `hide_text` | như cũ |
| 48 | Dựng lại `U04-listening-1`, `U04-listening-2`, `U05-listening-1`, `U05-listening-2` | Phụ đề khi phát audio của sách: Track 41, 43, 52, 53, 54 hiện từng câu (chữ theo Tapescript, mốc theo lời chép), nhãn track ở trên; nội dung, thời lượng như cũ | `track` + `sub` | Tapescript tr. 284–288 |
| 51 | `U06-speaking-1` Vocabulary 1, Grammar check, Speaking 1 | Bản đồ và bốn ảnh 1A (khung đỏ theo người nói), **Track 59 đọc lại bằng bốn giọng** (Ubaid, Gulay, Cinzia, Mohammed — slide mở đầu bảy người nói), khung từ 1B, nối người nói – từ 1C, Grammar check present perfect (all / whole / always / since), nói theo, Exam tip và bài A Speaking 1, câu trả lời mẫu của Tom (TP. Hồ Chí Minh, Đà Lạt) và Mai (Huế), đến lượt bạn | figure, blanks, bullets, qa, practice | Suy ra từ Tapescript Track 59 |
| 51 | `U06-speaking-2` Vocabulary 2, Grammar check, Speaking 2 | Hai danh sách tính từ 2A, 2B (nối nghĩa, trái nghĩa), so sánh nhất (oldest, ugliest, most modern), very / too, much / many và Watch out, Pronunciation check /ɪst/ (Track 60: Tom đọc), hai thẻ đề Phần 2 — Tom nói về Đà Lạt (thẻ A), Emma nói về London (thẻ B), khung đỏ theo từng ý trên thẻ | figure, blanks, errors, letter, practice | Suy ra; Tapescript Track 60 |
| 51 | `U06-listening-1` Listening 1–2 | Ba bản đồ 1A, **phát Track 61 theo ba đoạn** (mỗi đoạn một lần cho bài A và bài B / C / D của nó, phụ đề từng câu), nối địa danh – chữ cái trên bản đồ miền nam nước Anh (cắt bản đồ và dải chữ cho đủ to), một từ cho Granada, đường đi của Leo tới nhà C (khung đỏ từng chặng), Exam tip: người nói nhắc lại thông tin (Tapescript tr. 289) | figure, blanks, match + `track` | Suy ra từ Tapescript Track 61 và bản đồ |
| 51 | `U06-listening-2` Listening 3, Key vocabulary | Đề 3A, tám câu về khách sạn, **Track 66 chia hai phần** (câu 1–4, rồi lời dẫn câu 5–10 ở cuối file phát trước phần nói về thị trấn), đáp án đúng / sai kèm câu nghe được, nối địa điểm – chữ cái trên bản đồ rồi đi lại theo lời chỉ đường (B, E, G không dùng), tự đánh giá 3B–C, giới từ chỉ vị trí (in, on, off, to, at), Watch out: opposite | figure, blanks, match + `track`, practice | Answer key Listening 3A; Key vocabulary suy ra |
| 51 | `U06-reading-1` Reading 1–2 | Đề 1A–D (Tom và Mai trả lời mẫu), bài **Barcelona** (Mai đọc, khung đỏ từng đoạn), 1E bốn đoạn, 1F chọn đáp án đúng về đoạn văn, 1G, bài **Venice – Queen of the Adriatic** cắt theo cột (khung đỏ ở chỗ trống đầu đoạn), 2A điền câu chủ đề cho năm đoạn, 2B và Exam tip | figure, blanks, bullets | Suy ra từ bài |
| 51 | `U06-reading-2` Reading 3 | Exam tip, 3A chỉ đọc năm câu chủ đề (khung đỏ), 3B đoán đoạn, bài **Dubai** (Mai đọc, khung đỏ theo đoạn), câu 1–5 tìm đoạn, câu 6–11 điền tối đa ba từ hoặc một số (đáp án kèm câu bằng chứng), tự đánh giá 3D–E | figure, blanks, bullets | Answer key Reading 3C (câu 11: Answer key in "custom duties", bài viết "customs duties" — video dùng chữ trong bài) |
| 51 | `U06-writing-1` Writing 1 | Hai ảnh 1A (thành phố, nông thôn), tám lời bình 1B–C (CL / CO, P / N, đáp án hiện sau), 1D lời bình nào đúng với bạn (Tom, Mai), đề bài viết 1E và hai câu hỏi, đến lượt bạn nói về thành phố và nông thôn | figure, blanks, practice | Suy ra (khớp bài luận mẫu 2B) |
| 51 | `U06-writing-2` Writing 2 | Sáu ý 2A xếp thứ tự, **bài luận của học viên 2B** (Tom đọc, hai dải, khung đỏ ở chỗ trống), sáu câu chủ đề 2C điền vào đoạn, đoạn 2–6 với câu chủ đề, Exam tip câu chủ đề và câu bổ trợ, 2D câu bổ trợ giải thích hay nêu ví dụ, đến lượt bạn lập dàn ý | figure, blanks, practice | Suy ra từ bài luận |
| 51 | `U06-consolidation` Consolidation | Speaking A–B (nhớ lại thẻ đề Speaking 2, câu hỏi tiếp theo dễ hay khó), **Track 67 đọc lại bằng bốn giọng học viên** (Emma làm giám khảo), Speaking D nghe lại điền bảy cụm từ (Track 68 = Track 67), câu trả lời mẫu của Tom (Barcelona) và Mai (Huế), đến lượt bạn, Vocabulary A (từ chỉ nơi chốn) và B (tạo từ: history → historic), sửa sáu lỗi | figure, blanks, qa, practice, bullets | Suy ra; Tapescript Track 67 |
| 51 | `U06-exam-listening-1` Exam practice: Listening, câu 1–12 | **Track 69 đọc lại bằng ba giọng** (người môi giới nhà đất, hai vợ chồng), câu 1–5 điền ghi chú (tên đánh vần, giờ, số nhà), câu 6–8 chọn nhà trên bản đồ (khung đỏ theo ngôi nhà, nhãn ở cảnh đáp án), câu 9–12 tên phòng trên bản vẽ ngôi nhà (khung đỏ theo phòng) | figure, blanks, match | Suy ra theo Tapescript |
| 51 | `U06-exam-listening-2` Exam practice: Listening, câu 13–20 | Đọc trước tám câu a / b / c (bốn hình, mỗi hình hai câu), **Track 70 đọc lại bằng giọng giảng viên** (`bf_isabella`) theo bốn đoạn, đáp án hiện sau kèm câu trong bài giảng, Exam tip: đáp án là cách nói khác (paraphrase) | figure, blanks, bullets | Suy ra theo Tapescript |
| 52 | `U07-speaking-1` Vocabulary 1, Speaking 1, Grammar check, Pronunciation check | Khung cụm từ và bảy ảnh 1A (khung đỏ theo ảnh), nối cụm chỉ tần suất 1A–1B (sách ghi có hơn một đáp án đúng — video nói rõ), vị trí trạng từ tần suất, **Track 73 đọc lại** (usually, occasionally), Tom và Mai kể đi lại bằng gì, bao lâu một lần, đến lượt bạn | figure, blanks, qa, bullets, practice | Suy ra |
| 52 | `U07-speaking-2` Vocabulary 2, Speaking 2–3 | Bảy từ đi lại (journey, take off, economical …) với bảy ảnh, **Track 74–75 đọc lại bằng năm giọng A–E** (hình tròn ghi chữ A–E nhờ `badge`), nối người nói – câu hỏi, Watch out (enjoy + V-ing), trả lời Phần 1, Exam tip nêu ý kiến Phần 3 bằng câu đơn giản (Tapescript Track 75 có khung đỏ), Tom và Mai trả lời mẫu, đến lượt bạn | figure, blanks, errors, qa, bullets, practice | Suy ra theo Tapescript |
| 52 | `U07-listening-1` Listening 1–2 | Đề 1A–B và ảnh xe car club, **phát Track 76 có phụ đề** (lời dẫn và bài nói hai dòng `track` để không có 3 giây lặng), ba câu hỏi 1C, Question-type tip, điền tóm tắt 1D, Exam tip: chữ điền phải hợp ngữ pháp, 2B đổi trật tự / từ loại (Tapescript tr. 293 có khung đỏ) | figure, blanks, bullets + `track` | Answer key Listening 1D; 1C, 2B theo Tapescript |
| 52 | `U07-listening-2` Listening 3 | Ba câu hỏi về car club, **phát Track 78 có phụ đề**, đoán từ loại 10 chỗ trống, nghe lại theo hai đoạn khớp hai phần bản tóm tắt, đáp án hiện sau; Answer key in sai câu 3 ("allowed to" → not allowed) — video hiện trang key và nói rõ; Exam tip: luôn điền gì đó | figure, blanks, bullets + `track` | Answer key Listening 3C (sửa câu 3) |
| 52 | `U07-reading-1` Reading 1 | Hỏi đáp đi tàu ở Việt Nam, đoán chuyện qua ảnh, **bài báo "AGV Is the Future of Trains"** (Mai đọc, hai dải, khung đỏ theo đoạn), sự thật hay ý kiến 1D (says / believes), Question-type tip nối người – ý kiến (FP, ACE, E, SAF), khung đỏ ở câu trả lời trong bài | figure, blanks, bullets | Suy ra từ bài |
| 52 | `U07-reading-2` Reading 2, Key vocabulary | Heathrow, ba tiêu đề, đọc lướt câu chủ đề năm đoạn (chọn Heathrow to Grow), **bài "Heathrow to Grow"** (Mai đọc, hai dải có chú thích), câu 1–6 ai nói (TS, BAAE, STS, SAG), 7–10 T / F / NG, câu bằng chứng theo dải, 2E–F, sáu từ trong ngữ cảnh | figure, mcq, blanks, bullets | Answer key Reading 2D; 2C và Key vocabulary suy ra |
| 52 | `U07-writing-1` Writing 1 | Ảnh 1A (Tom và Mai kể chuyến đi bị trễ), tám dòng ghi chú 1B, khung từ nối và ví dụ, **bức thư phàn nàn 1C** cắt hai dải (khung đỏ ở từng cặp từ nối, không nhãn), đáp án 1–12 hiện sau theo hai nhóm, Mai đọc lại cả thư, câu dùng trong thư phàn nàn, Dear Sir or Madam / Yours faithfully; ghi chú ghi 21.45 mà thư ghi 21.52 — đọc đúng chữ in ở mỗi chỗ | figure, blanks, bullets | Suy ra theo ngữ pháp (Answer key không có) |
| 52 | `U07-writing-2` Writing 1D, Grammar check, Writing 2 | Bài 1D, khung Grammar check ba dải (which / who / when, that, dấu phẩy khi thêm thông tin, so và such; dòng "NOT" của sách in thiếu ", which was delayed" — video nói rõ), so / such bốn câu, Writing 2A nối sáu cặp câu (because, so, although, who, which, when), đến lượt bạn viết về một chuyến đi, câu mẫu của Tom và Mai | figure, blanks, practice, qa, bullets | Suy ra |
| 52 | `U07-consolidation` Consolidation | Speaking A mười câu tần suất (câu mẫu của Tom và Mai), hai thẻ Phần 2 — Tom nói về xe máy (thẻ A), Mai về đi máy bay (thẻ B), khung đỏ theo từng ý trên thẻ, đến lượt bạn, Vocabulary A dạng từ (economical, insurance, expansion …), Errors A sửa chính tả (đánh vần từng chữ), Errors B sửa tám câu | figure, blanks, practice, bullets | Suy ra |
| 52 | `U07-exam-reading-1` Exam practice: Reading, bài A và câu 1–5 | Exam tip (danh sách bảy việc), **trang web "How to get around India"** (Mai đọc, năm dải theo đoạn, có ảnh 1–5), nối đoạn – ảnh (sách thiếu ảnh máy bay — ảnh 1 và 3 đều là ga tàu, video nói rõ), Question-type tip, câu 1–5 nối phương tiện với câu A–G (hai câu thừa), mỗi câu một dải bằng chứng | figure, blanks, bullets | Suy ra từ bài đọc |
| 52 | `U07-exam-reading-2` Exam practice: Reading, câu 6–15 | Câu 6–10 T / F / NG (từ khóa → đoạn văn), câu 11–15 điền tóm tắt tối đa hai từ (soát từ loại trước khi điền), đáp án hiện sau theo nhóm, mỗi câu một dải bằng chứng có khung đỏ theo câu (vì sao không điền "the real India", "go") | figure, blanks, bullets | Suy ra từ bài đọc |
| 53 | `U08-speaking-1` Speaking 1, Vocabulary 1–2, Grammar check, Pronunciation check | Hai ảnh tr. 98 (người đàn ông gọi điện trên tàu điện, hai ông bà ngồi ghế công viên), năm cụm plenty of time / short of time / in a hurry / take time / waste time, sáu động từ đi với time, năm cặp cụm cùng nghĩa (for ages, straightaway …) và câu dùng cả cặp (ago → quá khứ đơn, for → hiện tại hoàn thành), time đếm được và không đếm được, Watch out (How many times, How long), **Track 81 đọc lại** (waste time, take care: hai âm giống nhau nhập làm một) | figure, blanks, errors, practice, bullets | Suy ra |
| 53 | `U08-speaking-2` Speaking 2–3 | Bốn câu How long … (để ý thì của động từ), bốn câu về thời gian rảnh, Exam tip trả lời đúng câu được hỏi và cách hỏi lại giám khảo, **Track 82 đọc lại bằng giọng giám khảo và bốn học viên** (giữ nguyên lỗi ngữ pháp của học viên), 3B Y / N kèm lý do (đáp án gợi ý), nghe lại với Tapescript có khung đỏ, sửa bốn lỗi nhỏ, Tom và Mai trả lời Phần 3, đến lượt bạn | figure, qa, practice, bullets, blanks, errors | Suy ra theo Exam tip |
| 53 | `U08-listening-1` Listening 1 | Năm ảnh đoán chủ đề, Question-type tip và ba câu hỏi về cái bảng, Exam tip "follow the squares", từ trong bảng, **phát Track 84 có phụ đề, cắt theo bốn hàng của bảng** (khung đỏ đi theo bài nói), tám đáp án hiện sau rồi nghe lại từng câu (5,000 years ago hay 3,000 BC; of temples: tối đa hai từ) | figure, bullets, blanks + `track` | Suy ra theo Tapescript |
| 53 | `U08-listening-2` Listening 2, Key vocabulary, Pronunciation check | Đoán loại từ cho 12 chỗ trống (bảng chia hai hình), **phát Track 85 có phụ đề**, trang Answer key tr. 269, nghe lại từng câu (câu 11: key in incident, bài nói "every event" → event cũng đúng), tự soát bài 2C, century / generation / tradition / historian, **Track 86** (eighteenth century …) | figure, blanks, practice, bullets + `track` | Answer key Listening 2A; Key vocabulary suy ra |
| 53 | `U08-reading-1` Reading 1–2 | Ảnh phim Back to the Future, **bài "Time Travel – Fantasy or Reality?"** (Mai và Tom đọc, bốn dải, khung đỏ theo câu), bốn từ khóa, tóm tắt 2A (mười từ, sáu chỗ) với ý tương ứng trong bài, 2B–2C về dạng bài (T / F, lý do ở Exam tip), tóm tắt 2D (để ý từ loại), 2E so hai dạng bài | figure, blanks, bullets | Suy ra từ bài và Exam tip |
| 53 | `U08-reading-2` Reading 3 | retire / retirement, **trang web "Retirement Opportunities"** (hai dải), nối tiêu đề a–e với bốn đoạn (thừa Travel the world), tóm tắt câu 5–12 (mười hai từ, tám chỗ; bẫy stop / work), trang Answer key, ý giống nhau bằng từ khác (khung đỏ trong bài), tự soát bài 3D | figure, blanks, bullets | Answer key Reading 3B |
| 53 | `U08-writing-1` Writing A–D | Ba câu hỏi và lịch ngày thứ Hai (in nhầm 13.00 AM — Mai nhắc), gạch từ khóa của đề, thư trang trọng hay thân mật, chín cặp câu (ba hình), đáp án kèm lý do, đổi câu thân mật thành trang trọng | figure, blanks, bullets | Suy ra từ thư mẫu bài E |
| 53 | `U08-writing-2` Writing E–H | **Thư mẫu của Brian Howard** ba dải (khung đỏ theo câu), việc của từng đoạn, Yours sincerely / faithfully, Exam tip, sáu nhóm cụm từ cho thư yêu cầu, bảy lỗi chính tả (đánh vần), dùng cụm từ cho bốn tình huống khác | figure, bullets, errors, qa | Suy ra từ thư mẫu |
| 53 | `U08-consolidation` Consolidation | Speaking A (câu mẫu của Tom và Mai), Grammar check spend time + V-ing, **Track 87 đọc lại** (giám khảo, bốn học viên): bốn câu nói để có thời gian suy nghĩ, điền chỗ trống, câu hỏi khó với Tom và Mai, đến lượt bạn, tám từ khóa của unit, tám lỗi về time / how long / spend / at first | figure, bullets, blanks, qa, practice, errors | Suy ra |
| 53 | `U08-exam-writing-1` Exam practice: Writing, bài A–C | Gạch từ khóa của đề xin nghỉ học hai tuần, Exam tip tự nghĩ thông tin, ba tranh (lý do nào tốt), bảy câu hỏi để lập ý — Tom đóng vai Martin (tranh b, ý lấy từ thư mẫu), ghi chú của Mai (tranh c), dàn ý bốn đoạn | figure, qa, bullets | Suy ra |
| 53 | `U08-exam-writing-2` Exam practice: Writing, bài D | Chia 20 phút (5 – 12 – 3), cụm từ cho từng đoạn, **thư mẫu của Answer key** (Martin Wood, ba dải; mở Dear Sir mà kết Yours sincerely — video nhắc quy tắc), **thư thứ hai của Mai** (155 từ), so hai thư, bảng tự soát | figure, timing, bullets, letter, compare | Thư mẫu Answer key |
| 54 | `U09-speaking-1` Vocabulary 1, Speaking 1–2, Grammar check, Pronunciation check | Câu "Time is money" (tiếng Việt: thời gian là vàng bạc), bảy cụm thử thay time bằng money (take your time, pass the time thì không), bốn câu hỏi về tiền, bốn ảnh mua sắm (siêu thị, cửa hàng quần áo, chợ, trên mạng), năm câu chọn mức độ (hate / don't mind / quite like / love + V-ing), năm từ về cách trả tiền (in cash, debit card, credit card, bills, by cheque), Grammar check pay / pay for / pay by và ba lỗi hay gặp, **Track 90 đọc lại** (of, for đọc nhẹ) | figure, blanks, qa, bullets, errors, practice | Suy ra |
| 54 | `U09-speaking-2` Vocabulary 2, Speaking 3 | Bốn cặp trái nghĩa wealth / poverty, cheap / expensive, overpaid / underpaid, borrow / lend trong bốn câu, **Track 91 đọc lại**, lend hay borrow, cách nêu ý kiến có sẵn trong bài (Personally, I think …; I think it's wrong that …; in my opinion), hai thẻ đề Phần 2 (thẻ A in nhầm underpaid — Tom nhắc), ghi chú và bài nói mẫu của Tom (cầu thủ nổi tiếng, 149 từ) và Mai (người quét rác ở Huế, 150 từ), đến lượt bạn | figure, blanks, compare, bullets, letter, practice | Suy ra; bài nói mẫu |
| 54 | `U09-listening-1` Listening 1 | Bốn tranh (cảnh sát, quần jean giảm giá, quầy đổi tiền, quyên góp), **phát Track 92 có phụ đề** từng đoạn, nối tranh, Exam tip đoán nghĩa từ khóa theo ngữ cảnh, đúng / sai (Track 93 và nghe lại), từ khóa mỗi đoạn, Exam tip đoán chính tả, viết bargain / currency / raise / purse (Track 94, nghe lại từng câu), đánh vần, Tom và Mai dùng từ mới | figure, match, blanks, practice, qa, bullets + `track` | Suy ra theo Tapescript |
| 54 | `U09-listening-2` Listening 2A | Tờ khảo sát thói quen tiêu tiền (tám câu hỏi, income band, afford, spender / saver), **phát Track 95 có phụ đề**, nối bốn đoạn với câu hỏi, bốn từ khóa trong bài nghe (debit card, credit card, second-hand, insurance), Tom và Mai trả lời khảo sát, luyện nói theo | figure, match, blanks, qa, practice, bullets + `track` | Suy ra theo Tapescript |
| 54 | `U09-listening-3` Listening 2B–D, Key vocabulary | Đọc câu hỏi, đoán loại từ, **phát Track 96 có phụ đề** (chia hai nửa: câu 1–4 và câu 5–9), trang Answer key tr. 269–270, nghe lại từng câu để tìm đáp án (a good deal chứ không phải value), tự soát bài 2D, Key vocabulary năm câu, Tom và Mai trả lời ba câu khảo sát | figure, blanks, qa, bullets + `track` | Answer key Listening 2B; Key vocabulary suy ra |
| 54 | `U09-reading-1` Reading 1 | Ảnh ngân hàng, bốn câu hỏi về tài khoản (thẻ ghi nợ và thẻ tín dụng), **bốn đoạn ngắn A–D** (Tom và Mai đọc), nối đoạn với nguồn (e-mail cho bạn, trang web, dịch vụ tư vấn, thư trang trọng cho ngân hàng), mười một từ thay thế (one, him, that, it, This, his or her, there, they …) chỉ vào cái gì (khung đỏ ở từ và ở chỗ nó thay), Exam tip, xóa từ sai trong từng cặp (these / their, it / one, then / that …), khung Watch out | figure, match, blanks, errors, bullets | Suy ra |
| 54 | `U09-reading-2` Reading 2, Key vocabulary | **Trang web "How to Save Money in the Workplace"** (Mai và Tom đọc, ba dải, khung đỏ theo câu), câu tóm tắt đúng, từ thay thế trong bài, T / F / NG câu 1–5 (NG khác F thế nào), tóm tắt câu 6–11 (tối đa ba từ), trang Answer key tr. 270, tự soát bài 2E, Key vocabulary năm câu | figure, blanks, bullets | Answer key Reading 2C; Key vocabulary suy ra |
| 54 | `U09-writing-1` Writing 1 | Đề bài luận (sao phim, ca sĩ, cầu thủ được trả quá nhiều), hai ảnh, **bài viết thứ nhất** (165 từ, dở: giọng gay gắt, dạng rút gọn, không có mở bài), mười nhận xét Y / N, ví dụ trong bài cho từng nhận xét đúng, đổi từ quá mạnh thành từ nhẹ hơn, Tom và Mai nêu ý kiến | figure, compare, blanks, errors, qa, bullets | Suy ra |
| 54 | `U09-writing-2` Writing 2 | **Bài viết thứ hai** (252 từ, năm đoạn, khung đỏ theo câu), so với bài thứ nhất, việc của từng đoạn, sáu cụm nêu ý kiến gạch chân nối với cụm cùng nghĩa (To my mind, Clearly, I think it is wrong that, In conclusion, I wonder if), Exam tip nêu ý kiến nhẹ nhàng, nói lại bốn câu gay gắt cho nhẹ hơn | figure, compare, bullets, blanks, qa, practice | Suy ra |
| 54 | `U09-consolidation` Consolidation | Speaking A nối năm câu với câu nói thêm, **Track 97 đọc lại** (năm người nói về mua sắm), shopping in / shopping for, nói theo, câu đúng về mình (Tom và Mai), Vocabulary: bảng từ về tiền theo loại từ và từ thêm trong unit, Errors tám lỗi | figure, match, compare, practice, qa, blanks, errors, bullets | Suy ra theo Tapescript |
| 54 | `U09-exam-listening-1` Exam practice: Listening A | Đọc đề câu 1–13, **Track 98 đọc lại** (bài nói về quản lý tiền, phần đầu cho câu 1–6, phần cuối cho câu 7–13), nghe lại câu có đáp án và vì sao phương án khác sai ("You might think …" không phải ý người nói), bốn từ expenses, surplus money, asset, retire | figure, blanks, bullets | Suy ra theo Tapescript |
| 54 | `U09-exam-listening-2` Exam practice: Listening B | Ảnh bến taxi, bảng câu 14–19, ghi chú câu 20–23, **Track 99 đọc lại** (kế toán James và chủ hãng taxi Mehmet), nghe lại câu có đáp án (câu 15 phải tính 16 − 2), Tom và Mai góp ý cho Mehmet | figure, blanks, qa, bullets | Suy ra theo Tapescript |
| 55 | `U10-speaking-1` Speaking 1, Vocabulary 1, Grammar check, Pronunciation check | Hai câu hỏi về cảm xúc (Mai và Tom trả lời), 16 tính từ chỉ cảm xúc, mười một tranh vẽ người (họ cảm thấy thế nào, vì sao), **Track 101 đọc lại** với nhãn tên cảm xúc trên từng tranh, trọng âm và đuôi -ed, Grammar check (be / get / make + tính từ, bored hay boring), năm lỗi hay gặp, Pronunciation check âm mũi trong frightened, certainly, important (**Track 102 đọc lại**), nói theo | figure, qa, blanks, bullets, errors, practice | Suy ra theo Tapescript |
| 55 | `U10-speaking-2` Speaking 2, Vocabulary 2 | Sáu câu hỏi về cảm xúc, **Track 103 đọc lại** (giám khảo và hai sinh viên), ghi chú, Tom và Mai trả lời, bốn câu hỏi thêm, sáu cặp tính từ thường – tính từ mạnh (good – fantastic, angry – furious …), **Track 104 đọc lại** và ba câu điền từ, khung Watch out, very hay absolutely, năm câu nói theo | figure, blanks, qa, compare, errors, practice, bullets | Suy ra theo Tapescript |
| 55 | `U10-speaking-3` Speaking 2D–E, Exam tip | Exam tip Phần 2, hai thẻ đề (một việc thú vị, một điều bất ngờ), ghi chú và bài nói mẫu của Tom (trận chung kết bóng rổ, 142 từ) và Mai (học sinh cũ tới thăm, 146 từ), từ ngữ kể chuyện (quá khứ đơn, suddenly, at first …), câu hỏi nối của giám khảo, đổi thẻ với bạn (2E), đến lượt bạn | figure, bullets, letter, qa, practice | Suy ra; bài nói mẫu |
| 55 | `U10-listening-1` Listening 1 | Bốn câu hỏi về phobia, **phát Track 106 có phụ đề** (khung đỏ ở câu hỏi đang được trả lời), nghe lại câu có đáp án, năm ảnh (máy bay, thang máy, diễn giả, nhện, đám đông), **phát trọn Track 107 có phụ đề** và xếp thứ tự năm nỗi sợ, đọc tên năm nỗi sợ, nói về nỗi sợ của mình | figure, blanks, practice, bullets + `track` | Suy ra theo Tapescript |
| 55 | `U10-listening-2` Listening 2, Question-type tip | Dạng bài classify: bốn chữ cái P, H, T, C, sáu từ cần biết, **nghe lại Track 107** theo từng nỗi sợ, đáp án kèm nghe lại câu có ý đó, năm nhận xét T / F về bài vừa làm, Question-type tip, bốn bước làm bài, đố vui năm người – năm nỗi sợ, tả một nỗi sợ | figure, bullets, blanks, practice + `track` | Suy ra theo Tapescript |
| 55 | `U10-listening-3` Listening 3, Key vocabulary | Năm ảnh, sáu từ cần biết, **phát Track 109 có phụ đề** (ba đoạn), nối ảnh, Question-type tip, đọc sáu câu và đoán cách nói khác, nghe lại Track 109 (lời dẫn Track 110), đáp án theo Answer key kèm nghe lại từng câu, tự soát bài 3D, Key vocabulary bốn câu, Tom và Mai nói về nỗi sợ hồi nhỏ | figure, bullets, blanks, qa, practice + `track` | Answer key Listening 3B; còn lại suy ra |
| 55 | `U10-reading-1` Reading 1–2, Exam tip | Ba định nghĩa về stress, nguyên nhân gây stress (Tom và Mai), câu chủ đề là gì, bảy câu chủ đề, ba câu hỏi đoán nội dung, bố cục bài đọc, bảy ý thuộc đoạn nào, sáu từ cần biết, đọc bài "Life Can Be Stressful" với khung đỏ ở câu đang đọc, đáp án kèm vị trí trong bài, Exam tip, nói về stress của mình | figure, qa, blanks, bullets, practice | Suy ra từ bài đọc |
| 55 | `U10-reading-2` Reading 3, Key vocabulary | Sáu câu chủ đề A–F, bố cục bài đọc, đoán câu 1–6 ở đoạn nào, đọc bài "Happy People Do More Work!", đáp án 1–6, đọc và đoán loại từ của tóm tắt 7–14, đáp án kèm lý do không chọn friends / decide, bài D–E, bốn động từ (appreciate, trust, respect, deal with), điều làm Tom và Mai vui khi đi làm | figure, bullets, blanks, qa, practice | Answer key Reading 3C; Key vocabulary suy ra |
| 55 | `U10-writing-1` Writing 1, Writing 2A–B | Ba câu hỏi về sống cùng người khác, bốn từ tô vàng, năm câu về điều làm mình khó chịu (annoys me – annoying – annoyed), Tom và Mai viết câu mẫu rồi so ý kiến, chuyện ở chung phòng, phân tích đề thư (ai viết, viết cho ai, ba ý phải có), bốn câu hỏi chuẩn bị ý, thư trang trọng và thân mật, lập dàn ý | figure, bullets, qa, blanks, compare, practice | Câu hỏi mở: câu mẫu; 2B câu 4 suy ra |
| 55 | `U10-writing-2` Writing 2C–E, Exam tip | Đọc lá thư mẫu gửi người quản lý (hai dải, khung đỏ theo độ nghiêng của chữ in), sáu cụm từ hay, viết ba câu, bảy từ nối vào bảy chỗ trống, nghe lại cả lá thư đã điền, mỗi từ nối dùng để làm gì, Exam tip, bốn lỗi hay gặp, tự viết thư theo đề | figure, bullets, practice, pairs, blanks, letter, errors | Suy ra |
| 55 | `U10-consolidation` Consolidation: Speaking, Vocabulary, Errors | **Track 111 và 112 đọc lại** (cùng bốn câu hỏi: câu trả lời cụt và câu trả lời lịch sự), hay hơn ở đâu, Exam tip, nghe lại và tô cụm từ hay (Track 113), đóng vai bốn đoạn, Tom và Mai trả lời, sửa mười từ sai chính tả, **Track 114 đọc lại** và trọng âm, sáu từ tạo thêm, họ từ, sáu câu sai và lý do, đến lượt bạn | figure, bullets, compare, passage, qa, blanks, errors, practice | Theo Tapescript; còn lại suy ra |
| 55 | `U10-exam-reading-1` Exam practice: Reading A, câu 1–6 | Năm câu chủ đề và năm tranh (tả tranh trước rồi nối), sáu cụm từ cần biết, đọc trọn bài "An Angry Heart" với khung đỏ ở câu đang đọc, cách phân biệt T / F / NG, đáp án 1–6 kèm lý do trong bài | figure, bullets, pairs, blanks | Suy ra từ bài đọc |
| 55 | `U10-exam-reading-2` Exam practice: Reading, câu 7–12 | Đọc sáu ghi chú, đoán loại từ cần điền, đọc lại đoạn 4 và 5, đáp án, chỉ đúng chỗ có đáp án trong bài, sáu cụm từ hay, điều làm Tom, Mai và Emma giận, đến lượt bạn, ôn lại cả Unit 10 | figure, bullets, blanks, qa, practice | Suy ra từ bài đọc |
| 56 | `U11-speaking-1` Vocabulary 1, Speaking 1 | Mười câu về thói quen (H lành mạnh / U không lành mạnh), các từ tô vàng, đáp án kèm lý do, cụm đi kèm (do exercise, plenty of, a bit), Speaking 1A: Mai và Tom đổi mười câu thành câu hỏi, bốn khung câu nói về thói quen tốt và xấu, bốn câu hỏi Phần 1 về sức khỏe, bốn lỗi hay gặp | figure, vocab, blanks, bullets, qa, practice, errors | Suy ra |
| 56 | `U11-speaking-2` Vocabulary 2, Pronunciation check, Speaking 2 | Sáu vấn đề sức khỏe vào sáu câu, bốn cách nói mình bị gì, sáu từ thêm (backache, toothache …), bốn từ -ough (**Track 120 đọc lại**) và thêm tough, although, through, Speaking 2A thành sáu câu hỏi, Speaking 2B: lời khuyên với should | figure, blanks, bullets, vocab, qa, practice | Track 120 theo Tapescript; còn lại suy ra |
| 56 | `U11-speaking-3` Vocabulary 3, Speaking 3, Grammar check | Nối sáu tai nạn với sáu tranh, ba dạng của sáu động từ, sáu câu Have you ever …?, Grammar check câu bị động (hai câu của sách và bốn câu thêm), What were you doing? / What did you do?, chuyện gãy cổ tay của Tom và bỏng tay của Mai, bốn lỗi hay gặp | figure, match, blanks, bullets, qa, errors, practice | Suy ra |
| 56 | `U11-listening-1` Listening 1, Grammar check, Question-type tip | Flow chart là gì, symptoms – diagnosis – treatment, đi theo sơ đồ Cold and flu với Tom và Mai, sáu từ mới, If … you may / you should …, đoán loại từ rồi **phát Track 121 có phụ đề** (khung đỏ ở ô đang nghe), đáp án kèm nghe lại câu có đáp án, Question-type tip, bốn bước làm bài sơ đồ | figure, blanks, vocab, bullets, practice + `track` | Theo Tapescript |
| 56 | `U11-listening-2` Listening 2, Key vocabulary | Sơ đồ Headaches cắt ba dải, đoán loại từ cho tám chỗ trống, **phát Track 122 có phụ đề**, đáp án theo Answer key kèm nghe lại câu có đáp án, tự đánh giá (2C), treat / relieve / cure, Key vocabulary (a runny nose, a stiff neck …), hai tình huống đi theo sơ đồ | figure, blanks, compare, qa, practice + `track` | Answer key Listening 2A; còn lại suy ra |
| 56 | `U11-reading-1` Reading 1–2, Task-type tip, Exam tip | Nói về cách giảm cân, sáu từ trước khi đọc, trang web "Fitness club" đọc trọn (khung đỏ ở câu đang đọc), nối bốn đầu câu với bảy đuôi câu, câu làm chứng trong bài cho từng câu, ba cặp nhận xét A / B, hai mẹo | figure, qa, vocab, blanks, practice | Suy ra từ bài đọc |
| 56 | `U11-reading-2` Reading 3, Exam tip, Key vocabulary | Quảng cáo FEELGOOD (trang in nghiêng, xoay thẳng bằng `rotate`): đọc lướt cả tờ, bốn câu hỏi 3A, đọc lướt hai nửa rồi kể lại điều nhớ được, đọc kỹ ba phần, nối tám đầu câu với mười đuôi câu, bài đọc và đuôi câu cùng ý khác từ, tự đánh giá, mẹo gạch bớt đuôi câu, bốn từ của Key vocabulary | figure, blanks, qa, pairs, compare, practice | Answer key Reading 3C; còn lại suy ra |
| 56 | `U11-writing-1` Writing 1 | Bốn câu hỏi về hút thuốc xưa và nay, hai ảnh (trên tàu, quán cà phê), sáu từ cho chủ đề, đọc đề 250 từ và gạch từ khóa, ba câu hỏi 1C, nêu ý kiến mạnh hay trình bày hai phía, ý ủng hộ và phản đối, nói dàn ý thành lời | figure, qa, vocab, compare, practice | Câu hỏi mở: gợi ý |
| 56 | `U11-writing-2` Writing 2, Exam tip | Bài luận mẫu về cấm hút thuốc (một giọng khác đọc, khung đỏ từng câu), mục đích từng đoạn, năm danh từ tô vàng idea, problem, decision, activity, habit thay cho điều gì, Exam tip, sáu cặp danh từ (incident / event, issue / situation, matter / case), bốn câu tự nối ý | figure, blanks, compare | Suy ra từ bài luận |
| 56 | `U11-consolidation-1` Consolidation: Speaking A–E, Exam tip | Thẻ đề Phần 2 "a time that you hurt yourself" (in nghiêng, xoay thẳng), mỗi ý trên thẻ cần thì nào, **Track 123 đọc lại** và bốn câu hỏi, bạn ấy nói tốt chưa, **Track 124 đọc lại**: lần hai hay hơn ở đâu, Exam tip, năm cụm mở ý, bài nói mẫu của Tom (gãy cổ tay) và Mai (bỏng tay), đến lượt bạn | figure, bullets, blanks, compare, letter, practice | Theo Tapescript; câu hỏi mở: gợi ý |
| 56 | `U11-consolidation-2` Consolidation: Vocabulary A–C, Errors | Bốn giới từ (in shape, plenty of, allergic to, suffer from), sáu từ kiểm tra chính tả (hai từ sách in đã đúng sẵn), năm từ tạo từ weigh, fit, allergy, treat, act, năm từ cùng họ, sáu câu sai và lý do, nhìn câu sai nói câu đúng, bốn câu hỏi nói | figure, blanks, pairs, qa, practice | Suy ra |
| 56 | `U11-exam-writing-1` Exam practice: Writing A–D, Exam tip | Đề luận về chăm sóc sức khỏe: hai ảnh, ba câu hỏi về việc sống lâu, sáu từ của đề, đọc đề và tám cụm từ khóa, ý kiến mạnh hay cân bằng, tám ý chia hai phía, ý của Tom và Mai, Exam tip về mở bài, dàn ý bốn đoạn | figure, qa, vocab, compare, bullets, practice | Câu hỏi mở: gợi ý |
| 56 | `U11-exam-writing-2` Exam practice: Writing E–F | Xếp bốn câu mở bài, vì sao xếp vậy, chia 40 phút, cụm cho từng đoạn, tự viết bài, bài mẫu ở Answer key (ba dải, khung đỏ từng câu), mỗi đoạn làm gì, sáu chỗ trống lấy từ bài mẫu, thêm ví dụ và ý kiến cho đủ 250 từ, năm điều cần soát, bốn câu hỏi Phần 3, ôn cả Unit 11 | figure, order, qa, timing, bullets, pairs, blanks, letter, practice | Writing F theo Answer key; E suy ra từ bài mẫu |
| 57 | `U12-speaking-1` Vocabulary 1, 2A | Ba mẩu từ điển weather / climate / season, bốn mùa từ chữ xáo trộn, năm câu về khí hậu nước mình và các từ tô vàng, Emma, Tom, Mai so câu trả lời, nối mười câu thời tiết với năm ảnh, bốn cụm đi kèm (heavy rain, a strong wind, thick fog, deep snow), năm câu hỏi nói | figure, blanks, compare, vocab, qa, match, pairs, practice, bullets | Suy ra |
| 57 | `U12-speaking-2` Grammar check, Watch out!, Vocabulary 2B, Speaking 1 | It is + tính từ và there is + danh từ, hai câu sai của Watch out!, tám danh từ thành tính từ, sáu tính từ khen – chê thời tiết, tả năm ảnh theo câu mẫu trong sách, kể thời tiết ở nơi đã đến (chuyển sang quá khứ) | figure, errors, blanks, compare, qa, practice, bullets | Suy ra |
| 57 | `U12-speaking-3` Speaking 2, 3, Exam tip, Pronunciation check | Bốn câu hỏi Phần 1, mỗi câu hai người trả lời (**Track 126 đọc lại**): ai trả lời hay hơn và vì sao, Exam tip, câu trả lời mẫu của Tom và Mai, nói về nhiệt độ (above / below zero), đuôi -ture (**Track 127 đọc lại**) | figure, blanks, bullets, qa, practice | Track 126, 127 theo Tapescript; còn lại suy ra |
| 57 | `U12-listening-1` Listening 1, 2 | Đoán theo tranh, **phát Track 128 có phụ đề** (bản tin dự báo thời tiết), điền năm câu không quá hai từ, will / likely / should / may từ chắc tới có thể, **phát Track 130** (hai đồng nghiệp nói chuyện ngày mưa), điền ba câu, sáu cụm từ đời thường | figure, qa, blanks, bullets, vocab, practice + `track` | Suy ra từ lời nghe |
| 57 | `U12-listening-2` Listening 3, 4A, Exam tip | Trang trọng hay thân mật: đọc lại hai Tapescript và tìm dấu hiệu, Exam tip về văn phong (register), **phát trọn bốn đoạn của Track 132 có phụ đề**, nối bốn đoạn với bốn mô tả, năm cặp trang trọng – đời thường, đổi văn phong | figure, compare, pairs, blanks, practice, bullets + `track` | Suy ra từ lời nghe |
| 57 | `U12-listening-3` Listening 4B: Extract 1–2 | Đọc đề trước khi nghe, **phát lại Extract 1 và 2 của Track 132**, điền ba câu về bão cát, chọn a, b, c về chuyến đi Ai Cập, vì sao phương án kia sai, bảy từ mới, bài nói ngắn về thời tiết khắc nghiệt | figure, blanks, mcq, vocab, compare, practice, bullets + `track` | Answer key |
| 57 | `U12-listening-4` Listening 4B: Extract 3–4, 4C, 4D, Key vocabulary | Sơ đồ cơn bão (eye, eyewall, rain bands) và ghi chú về lũ, **phát lại Extract 3 và 4 của Track 132**, hurricane – typhoon – cyclone, bảy từ mới, tự đánh giá, sáu câu trang trọng hay thân mật | figure, blanks, vocab, practice, bullets + `track` | Answer key 4B; còn lại suy ra |
| 57 | `U12-reading-1` Reading 1, 2A | Ảnh động đất và ba câu hỏi, nối ba đề mục với ba tranh, chín từ xếp theo ba bài đọc, đọc trọn ba đoạn trích (kể chuyện, khoa học, hướng dẫn) và nối với đề mục | figure, qa, match, pairs, vocab, blanks, practice, bullets | Suy ra |
| 57 | `U12-reading-2` Reading 2B–C, 3A, Exam tip | Đọc trọn ba đoạn trích tiếp, nối với phần đầu, sáu câu hỏi nhận ra kiểu văn bản, Exam tip (sách in sót chữ used), chọn ba câu đúng về động đất và vì sao ba câu kia sai, bảy từ mới | figure, blanks, vocab, pairs, practice, bullets | Answer key 3A; còn lại suy ra |
| 57 | `U12-reading-3` Reading 3B–E, Key vocabulary | Bài tóm tắt với từ trong khung (loại từ nào cho mỗi chỗ trống), bốn câu true / false / not given và câu làm chứng trong bài, phân biệt false với not given, tám động từ mới, tự đánh giá | figure, blanks, pairs, practice, bullets | Answer key; Key vocabulary suy ra |
| 57 | `U12-writing-1` Writing 1, 2A | Hai ảnh sư tử (đồng cỏ và chuồng) và ba câu hỏi, tám từ về sở thú, nói về sở thú gần nhà, đọc đề 250 từ và tìm từ khóa, bảng ý bốn cột (sở thú và môi trường tự nhiên, + / –) | figure, bullets, qa, vocab, compare, practice | Câu hỏi mở: gợi ý |
| 57 | `U12-writing-2` Writing 2B–C | Chín câu ý kiến với cặp từ in đậm: đoán trước, **Track 134 đọc lại** bằng năm giọng (cô giáo và bốn sinh viên), mười một đáp án kèm nghe lại câu của từng bạn, bảy từ mới, bảy câu đồng ý – phản đối lịch sự | figure, blanks, vocab, bullets, practice | Theo Tapescript |
| 57 | `U12-writing-3` Writing 3 | Mở bài và kết bài có sẵn: ý kiến của người viết, hai đoạn thân bài cần làm gì, xếp chín ý của bài 2B vào hai đoạn, câu mở đoạn, tự viết 25 phút, bài mẫu ở Answer key (khung đỏ từng câu), so bài với bạn bằng danh sách câu hỏi | figure, qa, compare, bullets, blanks, practice | Writing 3D theo Answer key; còn lại suy ra |
| 57 | `U12-consolidation-1` Consolidation: Speaking, Exam tip | Năm câu hỏi Phần 3 về môi trường, năm người trả lời (**Track 135 đọc lại**): ai trả lời câu nào, cụm từ hay, Exam tip, câu trả lời của Tom và Mai | figure, vocab, qa, pairs, bullets, practice | Theo Tapescript; câu hỏi mở: gợi ý |
| 57 | `U12-consolidation-2` Consolidation: Vocabulary A–C, Errors | Sáu câu hỏi trả lời bằng một từ (mùa, sấm, chớp, sương mù), năm câu có sẵn chữ cái đầu, nghe đọc rồi viết lại chín từ sai chính tả, sáu câu sai và lý do, nhìn câu sai nói câu đúng, bốn câu hỏi nói | figure, blanks, qa, practice, bullets | Suy ra |
| 57 | `U12-exam-listening-1` Exam practice: Listening A (câu 1–10) | Đọc đề và đoán loại từ cho mười chỗ trống, **Track 136 đọc lại** (an toàn khi có sấm sét), mười đáp án kèm nghe lại câu có đáp án, ghi chú và lời nói (cùng ý, khác từ), chín từ mới, khuyên bạn trong năm tình huống | figure, blanks, compare, vocab, practice, bullets | Theo Tapescript (Answer key không có phần này) |
| 57 | `U12-exam-listening-2` Exam practice: Listening B (câu 11–16) | Đoán cách nói khác của sáu ý, **Track 137 đọc lại** bằng bốn giọng (gia đình bàn chuyện nghỉ hè), nối sáu câu với mẹ, bố, Justin, Ellie, câu làm chứng và một câu bẫy, tám từ mới, mẫu gợi ý và phản đối lịch sự | figure, compare, pairs, vocab, bullets, qa, practice | Theo Tapescript (Answer key không có phần này) |
| 57 | `U12-exam-listening-3` Exam practice: Listening C (câu 17–24), Exam tip | Bài giảng về tuyết lở (**Track 138 đọc lại**): điền ba ghi chú, gắn nhãn sơ đồ bằng tám từ A–H, đọc sơ đồ từ trên xuống, tám từ mới, Exam tip: văn phong của ba bài nghe, ôn cả Unit 12 | figure, match, blanks, vocab, compare, practice, bullets | Theo Tapescript (Answer key không có phần này) |
| 58 | `U13-speaking-1` Vocabulary 1 | Nối sáu kiểu nhà với sáu ảnh, ai ở kiểu nhà nào, mười hai câu hỏi về nhà ở và các từ tô vàng (block of flats, ground floor, own, rent, study, spare bedroom, roof terrace), tầng nhà Anh – Mỹ – Việt Nam, sáu câu đố "phòng nào?" | figure, match, vocab, compare, pairs, practice, bullets | Suy ra từ ảnh |
| 58 | `U13-speaking-2` Speaking 1, Grammar check, Exam tip | There are six bedrooms / My house has six bedrooms, năm lỗi hay gặp, sáu câu điền, Tom và Mai trả lời đủ mười hai câu hỏi về căn hộ của mình, câu trả lời ngắn → thêm một chi tiết, Exam tip Phần 1 | figure, compare, errors, blanks, qa, practice, bullets | Câu hỏi mở: gợi ý |
| 58 | `U13-speaking-3` Vocabulary 2 | Sơ đồ con phố và tòa chung cư: ai ở next door, opposite, just down the road, just round the corner, upstairs, downstairs, on the same floor; tám cụm trong câu mới, sáu câu điền, Emma, Tom, Mai kể về hàng xóm | figure, blanks, bullets, vocab, qa, practice | Suy ra từ tranh |
| 58 | `U13-speaking-4` Speaking 2, Pronunciation check | Bốn bạn vừa thích vừa không thích nhà mình (**Track 140, 141 đọc lại**), bốn cụm nối ý trái ngược (On the other hand, but I guess, However, On the plus side), ngắt sau từ nối (**Track 142 đọc lại**), nối năm cặp câu, câu trả lời mẫu | figure, mcq, compare, blanks, bullets, pairs, qa, practice | Suy ra từ lời nghe |
| 58 | `U13-listening-1` Listening 1 | Hai thẻ đề Phần 2 (công trình đẹp, công trình xấu), ghi chú một phút, bài nói mẫu của Mai (chùa Thiên Mụ) và Tom (bãi giữ xe), was built / used as / used for, đoán về Taj Mahal trước khi nghe | figure, bullets, blanks, qa, practice | Câu hỏi mở: gợi ý |
| 58 | `U13-listening-2` Listening 2, Exam tip | Đọc ghi chú và đoán loại từ, **phát trọn Track 143 có phụ đề** (hướng dẫn viên ở Taj Mahal), tám đáp án kèm nghe lại câu, tự đánh giá chính tả A–D, Exam tip, sáu quy tắc chính tả, sáu từ mới, kể lại câu chuyện | figure, blanks, bullets, vocab, practice + `track` | Suy ra từ lời nghe |
| 58 | `U13-listening-3` Listening 3, Key vocabulary | Đoán vì sao người ta chê mái vòm Thiên niên kỷ, đọc bài tóm tắt, **phát trọn Track 144 có phụ đề** (bài giảng của kiến trúc sư), tám đáp án kèm nghe lại câu, năm câu tự hỏi về chính tả, tám từ mới, năm động từ đặt nhầm chỗ | figure, qa, blanks, vocab, practice, bullets + `track` | Answer key 3B; còn lại suy ra |
| 58 | `U13-reading-1` Reading 1, 2, hai Exam tip | Bản đồ và ảnh đập Aswan với sáu câu hỏi, sáu từ về chủ đề, sáu câu về việc đọc bài dài, Exam tip phần 3, năm lời khuyên điền từ, Exam tip không sợ bài dài | figure, qa, vocab, blanks, bullets, practice | Suy ra |
| 58 | `U13-reading-2` Reading 3A, 3B câu 1–7, Question-type tip | Đọc lướt câu đầu mỗi đoạn, đọc trọn bài The Aswan High Dam (bảy đoạn A–G), nối đoạn với đề mục, vì sao ba đề mục thừa sai, mẹo làm bài nối đề mục | figure, bullets, pairs, practice | Answer key |
| 58 | `U13-reading-3` Reading 3B câu 8–17, 3C, 3D | Năm con số trên bản đồ (dài, rộng, sâu, cao), chọn năm ý được nhắc tới trong tám ý kèm câu làm chứng, từ đồng nghĩa giữa đề và bài, tự đánh giá, tám từ mới | figure, blanks, compare, pairs, vocab, practice, bullets | Answer key; còn lại suy ra |
| 58 | `U13-writing-1` Writing 1 | Nhà thuê hay nhà mua, tenant, letting agency, landlord, deposit, các vấn đề khi thuê nhà, **Track 145 đọc lại** bằng năm giọng, mẫu câu than phiền | figure, qa, vocab, bullets, blanks, practice | Theo Tapescript; câu hỏi mở: gợi ý |
| 58 | `U13-writing-2` Writing 2 | Đề viết thư 150 từ cho công ty cho thuê nhà: từ khóa, bốn câu hỏi trước khi viết, đọc thư của một bạn (nội dung và bố cục), chọn nhận xét đúng của giáo viên | figure, qa, bullets, mcq, compare, blanks, practice | Suy ra |
| 58 | `U13-writing-3` Writing 3 | Sửa bốn đoạn thư: dấu chấm, phẩy, chữ hoa, dấu nháy và mười ba từ sai chính tả, đáp án từng đoạn theo Answer key, đọc lại cả thư đã sửa, danh sách tự soát | figure, bullets, letter, blanks | Answer key |
| 58 | `U13-consolidation-1` Consolidation: Speaking | Bốn thẻ đề Phần 2 (khu phố, nhà của người thân, thành phố có nhà cổ, thành phố có nhà hiện đại), ghi chú một phút, bốn bài nói mẫu, cách nói đủ hai phút | figure, bullets, blanks, practice | Câu hỏi mở: gợi ý |
| 58 | `U13-consolidation-2` Consolidation: Vocabulary A–C, Errors | Sáu cụm từ ghép, chọn đuôi đúng (building, construction, reflection, neighbourhood, celebration), chính tả tám từ, sáu câu sai về nhà ở và lý do, nhìn câu sai nói câu đúng | figure, pairs, blanks, compare, errors, qa, practice, bullets | Suy ra |
| 58 | `U13-exam-reading-1` Exam practice: Reading, câu 1–4 | Nhắc lại cách đọc bài dài, đọc trọn bài The Oldest Building in the World? (bảy đoạn A–G, trang in nghiêng xoay thẳng), mười từ mới, bốn câu trả lời không quá hai từ kèm câu làm chứng | figure, blanks, bullets, vocab, practice | Suy ra từ bài đọc (Answer key không có phần này) |
| 58 | `U13-exam-reading-2` Exam practice: Reading, câu 5–16, Exam tip | Thông tin nằm ở đoạn nào (năm câu), bài tóm tắt với khung mười hai từ (bảy chỗ trống), từ đồng nghĩa giữa đề và bài, Exam tip về bài tóm tắt, ôn cả Unit 13 | figure, bullets, pairs, compare, blanks, practice | Suy ra từ bài đọc (Answer key không có phần này) |
| 59 | `U14-speaking-1` Vocabulary 1, Speaking 1A–B | Nối mười ba đồ vật với tranh, machine / appliance / device / gadget, đồ nào đổi việc nhà, đồ nào đổi việc làm, necessity và luxury, ba người bàn để chọn hai món có thể bỏ | figure, match, vocab, compare, qa, bullets, practice | Suy ra từ tranh; câu hỏi mở: gợi ý |
| 59 | `U14-speaking-2` Speaking 1: Grammar check, Watch out!, Pronunciation check | Ba cách nói công dụng (that, for + -ing, use … to), hai lỗi trong sách và ba lỗi hay gặp, sáu câu điền, trò đoán đồ vật, trọng âm photograph / photography / photographic (**Track 147 đọc lại**), bốn cặp từ đổi trọng âm | figure, pairs, compare, errors, blanks, qa, bullets, practice | Suy ra từ khung quy tắc |
| 59 | `U14-speaking-3` Vocabulary 2 | Năm động từ makes, does, saves, allows, means và mẫu câu, nối hai nửa câu, năm lỗi hay gặp, một ngày của Mai, affect / effect, hội thoại mẫu | figure, blanks, vocab, pairs, errors, compare, qa, practice, bullets | Suy ra |
| 59 | `U14-speaking-4` Speaking 2 | Bốn câu hỏi Phần 3 và thì của câu trả lời, bốn người trả lời (**Track 148, 149 đọc lại**), for example / like / such as / especially, bốn lỗi hay gặp, câu trả lời mẫu | figure, compare, pairs, blanks, bullets, errors, qa, practice | Suy ra từ Tapescript |
| 59 | `U14-listening-1` Listening 1A–C | Nước nào nói tiếng Anh là tiếng mẹ đẻ, sáu câu hỏi về giọng (accent), sáu cặp từ Anh – Mỹ, nối bốn phát minh với bốn nước, giọng nào hay gặp trong bài thi | figure, bullets, qa, pairs, match, compare, practice | Suy ra từ Tapescript; câu hỏi mở: gợi ý |
| 59 | `U14-listening-2` Listening 1D–E | **Phát trọn Track 150 có phụ đề**: bốn người từ bốn nước nói về bốn phát minh, câu nào mách nước của người nói, ai có giọng nặng nhất (Track 151), tám từ mới, năm câu đúng / sai | figure, vocab, blanks, bullets, practice + `track` | Suy ra từ Tapescript |
| 59 | `U14-listening-3` Listening 2A câu 1–11 | **Phát Track 152 có phụ đề**: chọn năm ý về boomerang kèm nghe lại câu làm chứng và ba cái bẫy, điền sơ đồ về chiếc TV đầu tiên, kể lại câu chuyện theo sơ đồ | figure, bullets, match, compare, vocab, blanks, practice + `track` | Answer key (câu 10 sách ghi hai từ dù đề bảo một từ) |
| 59 | `U14-listening-4` Listening 2A câu 12–20, 2B–C | **Phát tiếp Track 152 có phụ đề**: đoán loại thông tin rồi điền ghi chú về tàu con thoi, điền tóm tắt về lò nướng, chọn hình chiếc lò cổ và vì sao, tự chấm điểm trên 20, bốn cách tăng điểm | vocab, figure, blanks, bullets, practice + `track` | Answer key |
| 59 | `U14-reading-1` Reading 1, 2, Exam tip | Ba phần của bài thi Đọc General Training, nối phần với loại bài đọc, Exam tip về thời gian, chia mười phút cho sáu bước làm một bài đọc | figure, blanks, pairs, qa, timing, bullets, practice | Suy ra từ Exam tip; chia giờ: gợi ý |
| 59 | `U14-reading-2` Reading 3A | Đọc trọn bài hướng dẫn an toàn máy rửa bát (năm mục A–E), từ mới, nối bốn tranh với mục, bốn câu trả lời không quá ba từ kèm câu làm chứng | figure, bullets, vocab, match, blanks, practice | Answer key |
| 59 | `U14-reading-3` Reading 3B | Đọc trọn bài quy định viết e-mail cho nhân viên, bảy câu True / False / Not Given kèm câu làm chứng, vì sao Not Given khác False | figure, bullets, compare, vocab, blanks, practice | Answer key |
| 59 | `U14-reading-4` Reading 3C–D, Key vocabulary | Tự chấm điểm hai bài đọc, ba câu tự đánh giá, sáu cụm từ có giới từ (result in, dispose of, communication with, in contact with, respond to, in print), thêm cụm khác và bài điền | figure, compare, blanks, pairs, errors, practice, bullets | Suy ra từ bài đọc |
| 59 | `U14-writing-1` Writing 1 | Số từ của hai bài viết, từ khóa của đề (trẻ em và máy tính), ý đồng ý và không đồng ý, ba câu tự hỏi, đọc bài viết của một học viên và tìm vấn đề (quá ngắn) | figure, qa, bullets, compare, mcq, practice | Suy ra; câu hỏi mở: gợi ý |
| 59 | `U14-writing-2` Writing 2A–C, Exam tip | Thêm ví dụ, thêm ý, thêm trải nghiệm: sáu câu đặt vào sáu chỗ trống của bài viết, đọc lại cả bài đã đủ, đếm từ trước và sau | figure, pairs, compare, blanks, practice, bullets | Answer key Writing 2C |
| 59 | `U14-writing-3` Writing 2D–E | Viết thêm một câu ví dụ của mình vào đoạn văn về công nghệ và việc nhà, ba câu mẫu, bốn cách làm bài viết dài hơn mà không lạc đề | figure, bullets, compare, blanks, vocab, errors, mcq, practice | Câu hỏi mở: gợi ý |
| 59 | `U14-consolidation-1` Consolidation: Speaking | Bốn câu nói tiếp về công nghệ, hai thẻ đề Phần 2 (đồ vừa mua, đồ bị hỏng), ghi chú một phút, hai bài nói mẫu | figure, bullets, compare, vocab, practice | Câu hỏi mở: gợi ý |
| 59 | `U14-consolidation-2` Consolidation: Vocabulary, Errors | Sáu từ sai chính tả, tám câu hỏi về đồ dùng, sáu câu sai và lý do, nhìn câu sai nói câu đúng | figure, blanks, vocab, errors, practice, bullets | Suy ra |
| 59 | `U14-exam-writing-1` Exam practice: Writing A–E | Bốn câu hỏi về xem TV, ba ảnh, từ khóa của đề, chọn đồng ý / không đồng ý / cân bằng, gom ý của Tom, Mai và Emma | figure, qa, bullets, compare, blanks, practice | Câu hỏi mở: gợi ý |
| 59 | `U14-exam-writing-2` Exam practice: Writing F | Chọn ý, dàn bài bốn đoạn, bài mẫu trong Answer key đọc từng đoạn, cụm từ nên học, chia bốn mươi phút, danh sách tự soát | figure, bullets, timing, pairs, vocab, practice | Bài mẫu trong Answer key |
| 60 | `U15-speaking-1` Vocabulary 1 | Social issue là gì, danh sách của Tom và Mai, nối sáu vấn đề với sáu đoạn báo và tìm từ khóa, danh từ – tính từ (homelessness – homeless), sáu câu điền | figure, vocab, bullets, pairs, compare, blanks, practice | Suy ra từ đoạn báo; câu hỏi mở: gợi ý |
| 60 | `U15-speaking-2` Speaking 1 | Bốn câu hỏi về vấn đề xã hội, sáu mẫu câu, nói cho khéo (some, quite, not very), câu trả lời mẫu của ba người, phản hồi trong nhóm, because / because of / so / affect | figure, bullets, compare, qa, blanks, practice | Câu hỏi mở: gợi ý |
| 60 | `U15-speaking-3` Vocabulary 2A–B | Nối tám tội danh với định nghĩa, bốn từ về lấy cắp, tội – người phạm tội, nghe – viết tám từ, rob hay steal, động từ ở quá khứ, sáu tin báo | figure, pairs, compare, blanks, errors, practice, bullets | Suy ra từ định nghĩa |
| 60 | `U15-speaking-4` Vocabulary 2C, Grammar check, Speaking 2 | Sáu từ về hình phạt, nối câu 1–3 với a–c, bị động ở tương lai (will + be + quá khứ phân từ), hình phạt nào hợp với tội nào | figure, vocab, pairs, compare, blanks, bullets, qa, practice | Suy ra; câu hỏi mở: gợi ý |
| 60 | `U15-speaking-5` Pronunciation check, Speaking 3 | Nối phụ âm cuối với nguyên âm đầu (**Track 155 đọc lại**), hai thí sinh quên từ (**Track 156 đọc lại**), năm cách giải thích một từ, sáu từ mới, câu trả lời mẫu | figure, bullets, practice, qa, pairs | Suy ra từ Tapescript |
| 60 | `U15-listening-1` Listening 1A–B | Ảnh người vô gia cư, ý đoán trước của Tom và Mai, sáu từ cần biết, **phát trọn Track 157 có phụ đề** (năm phút), so với ý của mình, sáu câu điền | figure, qa, vocab, blanks, practice, bullets + `track` | Câu hỏi mở; tóm tắt từ Tapescript |
| 60 | `U15-listening-2` Listening 2A, Exam tip | Sáu câu hỏi về phiếu trả lời, viết chữ cái hay viết từ, thi trên giấy và trên máy tính, Exam tip, chia mười phút, sáu lỗi khi chép, nghe – viết sáu từ khó | figure, compare, blanks, qa, timing, pairs, practice, bullets | Suy ra từ Exam tip |
| 60 | `U15-listening-3` Listening 2B–C | **Phát lại phần 1 của Track 157**: câu 1–2 trắc nghiệm, câu 3–7 ghi chú; chấm phiếu của một học viên (thừa từ, sai từ, sai chính tả), nghe lại câu làm chứng | figure, mcq, blanks, errors, bullets, practice + `track` | Suy ra từ Tapescript và phiếu 2C |
| 60 | `U15-listening-4` Listening 3A câu 1–8 | Đoán loại từ, **phát lại phần 2 của Track 157** rồi điền đoạn tóm tắt, nghe lại câu làm chứng, nối lời người nói với đoạn tóm tắt | figure, blanks, pairs, practice, bullets + `track` | Answer key |
| 60 | `U15-listening-5` Listening 3A câu 9–10, 3B–D | Chọn hai trong bốn ý kèm nghe lại, vì sao B và D sai, nguyên nhân – hậu quả, chép vào phiếu, phiếu mẫu, tự chấm điểm trên 10 | figure, bullets, match, compare, blanks, qa, practice + `track` | Answer key; câu hỏi mở: gợi ý |
| 60 | `U15-reading-1` Reading 1 | Tả ảnh hai người ở văn phòng, bully / bullying / be bullied, bảy từ về bắt nạt và định nghĩa, bảy câu điền, đuôi -ate → -ation, sáu tình huống có phải bắt nạt không | figure, qa, vocab, pairs, compare, blanks, practice, bullets | Suy ra từ ảnh; định nghĩa |
| 60 | `U15-reading-2` Reading 2, Exam tip | Sáu câu hỏi về phiếu trả lời bài Đọc, đọc đoạn trích, năm câu hỏi, chấm phiếu của một học viên, vì sao F và NG, Exam tip, so bài Nghe với bài Đọc | figure, qa, blanks, compare, practice, bullets | Suy ra từ đoạn trích và Exam tip |
| 60 | `U15-reading-3` Reading 3A câu 1–6 | Đọc câu hỏi trước, **đọc trọn trang thông tin** về bắt nạt nơi làm việc (tám dải), nối sáu nửa câu với A–H, câu làm chứng cho từng đáp án | figure, pairs, practice, bullets | Answer key |
| 60 | `U15-reading-4` Reading 3A câu 7–12, 3B–C | Đoán loại từ, tìm theo thứ tự bài đọc, điền đoạn tóm tắt, câu làm chứng, nối bài đọc với đoạn tóm tắt, phiếu mẫu 1–12, tự chấm điểm | figure, blanks, bullets, pairs, qa, practice | Answer key |
| 60 | `U15-reading-5` Key vocabulary in context, Grammar check | Tom và Mai mỗi người chọn năm cụm từ trong bài, tám từ nữa, đố nhau, bị động với being (if you are being bullied), sáu câu điền, bốn lỗi hay gặp | figure, bullets, vocab, pairs, compare, blanks, errors, practice | Câu hỏi mở: gợi ý |
| 60 | `U15-writing-1` Writing 1A–B | Nối bốn ảnh với antisocial behaviour, vandalism, begging, graffiti, họ từ, vì sao có những vấn đề này, there's nowhere for them to go, nối vấn đề với cách giải quyết | figure, match, vocab, blanks, qa, bullets, pairs, practice | Suy ra từ ảnh; câu hỏi mở: gợi ý |
| 60 | `U15-writing-2` Writing 1C–D, Writing 2 | Từ khóa của đề viết thư, giọng thư ở giữa trang trọng và thân mật, bốn ý khuyên, mở bài và kết bài, thư 156 từ của Tom và Mai, tự soát | figure, compare, bullets, letter, practice | Câu hỏi mở: gợi ý |
| 60 | `U15-writing-3` Writing 3A–B câu 1–4 | Bốn điều cần xem ở mỗi câu, chọn bốn câu đầu của lá thư, sửa sáu câu không dùng, đoạn đầu thư mẫu, nói cho nhẹ, năm câu thiếu một từ | figure, bullets, blanks, errors, compare, practice | Answer key (thư mẫu) |
| 60 | `U15-writing-4` Writing 3B câu 5–10, 3C–D | Chọn sáu câu còn lại, vì sao sáu câu kia không dùng, đọc trọn phần sau của thư mẫu, so với thư của mình, bốn cụm nối | figure, blanks, errors, qa, bullets, practice | Answer key (thư mẫu) |
| 60 | `U15-consolidation-1` Consolidation: Speaking A | Giải thích tám từ (hijack, arson, discrimination, petition, cell, inmates, protest, ethnic minority) mà không nói chính từ đó, sáu mẫu giải thích, họ từ và trọng âm (protest), sáu câu điền, đoán tám từ khác của unit | figure, bullets, qa, vocab, compare, blanks, pairs, practice | Định nghĩa; câu hỏi mở |
| 60 | `U15-consolidation-2` Consolidation: Speaking B–C | Hai thẻ đề Phần 2 (một vấn đề xã hội ở nơi bạn sống, hành vi làm phiền khiến bạn khó chịu nhất), ghi chú một phút, hai bài nói mẫu, câu hỏi thêm sau bài nói, bốn lỗi hay gặp | figure, bullets, qa, errors, vocab, practice | Câu hỏi mở: gợi ý |
| 60 | `U15-consolidation-3` Consolidation: Vocabulary, Errors | Ô chữ mười từ về tội phạm (khung đỏ từng từ), dùng sáu từ điền câu, tám từ sai chính tả, sáu câu sai và lý do, tính từ hay trạng từ, tự sửa năm câu | figure, compare, blanks, errors, practice, bullets | Suy ra |
| 60 | `U15-exam-listening-1` Exam practice: Listening câu 1–5 | Người phụ nữ gọi cho hội đồng thành phố về graffiti (**Track 160 đọc lại**), năm câu trắc nghiệm kèm câu làm chứng và bẫy, cách than phiền lịch sự | vocab, figure, mcq, bullets, practice | Suy ra từ Tapescript |
| 60 | `U15-exam-listening-2` Exam practice: Listening câu 6–10, B | Người đàn ông gọi về rác (**Track 160 đọc lại**), chọn năm trong chín ý kèm câu làm chứng, vì sao bốn ý kia sai, chép vào phiếu, `be supposed to` | vocab, figure, match, compare, blanks, bullets, practice | Suy ra từ Tapescript |
| 60 | `U15-exam-reading-1` Exam practice: Reading câu 1–6 | Đọc trọn bài về nhà tù (sáu đoạn A–F), tám từ đọc trước, nối sáu đoạn với mười tiêu đề i–x, câu làm chứng của từng đoạn, vì sao bốn tiêu đề thừa | figure, vocab, pairs, compare, practice, bullets | Suy ra từ bài đọc |
| 60 | `U15-exam-reading-2` Exam practice: Reading câu 7–10 | Bốn câu trả lời không quá hai từ: bốn bước tìm, câu làm chứng, bốn cách mất điểm; phiếu trả lời mẫu 1–10, nối tám từ của bài đọc, tóm tắt cả bài bằng sáu câu điền | figure, bullets, pairs, blanks, errors, practice | Suy ra từ bài đọc |
| 60 | `U15-exam-writing-1` Exam practice: Writing A–C | Từ khóa của đề (nhà tù), ba cách trả lời "to what extent", tả ảnh, tám ý của bài đọc (ủng hộ hay phản đối), ý kiến của Tom, Mai và Emma, sáu cụm, chọn quan điểm | figure, compare, pairs, qa, bullets, vocab, practice | Câu hỏi mở: gợi ý |
| 60 | `U15-exam-writing-2` Exam practice: Writing D | Tom chọn ý và dàn bài, chia bốn mươi phút, bài mẫu 314 từ trong Answer key đọc từng đoạn, nối đoạn với việc của nó, sáu cụm nên học, danh sách tự soát, ôn cả Unit 15, việc nên làm sau 15 unit | figure, bullets, timing, pairs, vocab, practice | Bài mẫu trong Answer key |

Đợt 4 dựng lại hai video Speaking bằng Kokoro (trước đó là Flite). Mọi video hiện tại: Kokoro q8, Emma `af_heart`,
Tom `am_michael` (thêm Mai `af_bella` trong `U02-speaking-2`, `U03-exam-listening`, `U04-speaking-1`, `U04-writing-1`,
`U04-consolidation` và Jerry `am_liam` trong `U03-exam-listening`, `U04-speaking-1`, `U04-writing-1`, `U04-writing-2`,
`U04-consolidation`, giảng viên `bf_isabella` trong `U05-exam-listening`), tốc độ 0,9. Đợt 24 cài lại Kokoro trên máy mới từ npm (`kokoro-q8-shards@1.0.0`, sha256 khớp
bản Hugging Face; `kokoro-onnx` 0.6.1), giọng và tốc độ như cũ.
Unit 6 (đợt 51): Mai có trong mọi video trừ hai video Exam practice; bốn người nói của Track 59 trong `U06-speaking-1` là
Ubaid `am_liam`, Gulay `af_sarah`, Cinzia `bf_emma`, Mohammed `bm_george`; bốn học viên của Track 67 (`U06-consolidation`)
dùng lại bốn giọng đó (Student 1 `af_sarah`, 2 `am_liam`, 3 `bf_emma`, 4 `bm_george`); Track 69: người môi giới `bm_george`,
người chồng `am_liam`, người vợ `af_sarah` (nhãn Man / Woman như Tapescript, để lời dẫn không lộ đáp án câu 1); Track 70:
giảng viên `bf_isabella` như Unit 5.
Unit 7 (đợt 52): Mai có trong mọi video; Emma đọc lại Track 73 (`U07-speaking-1`); năm người nói của Track 74 và 75
(`U07-speaking-2`) là A `af_sarah`, B `am_puck`, C `bm_george`, D `bf_emma`, E `am_fenrir`, hình tròn ghi chữ A–E (`badge`,
mục 7).

Unit 8 (đợt 53): Mai có trong mọi video; Emma đọc lại Track 81 (`U08-speaking-1`); giám khảo và bốn học viên của Track 82
(`U08-speaking-2`) và Track 87 (`U08-consolidation`) cùng một bộ giọng: giám khảo `bm_george`, học viên 1 `af_sarah`, 2
`am_puck`, 3 `am_fenrir`, 4 `bf_emma`, hình tròn ghi Ex, 1–4 (`badge`).

Unit 9 (đợt 54): Mai có trong mọi video và đọc lại Track 90 (`U09-speaking-1`), cùng Tom đọc Track 91 (`U09-speaking-2`);
Track 97 (`U09-consolidation`) có năm người nói, hình tròn ghi M1, W1, M2, W2, M3 (`badge`): `am_liam`, `af_sarah`,
`am_puck`, `bf_emma`, `bm_george`; Track 98 (`U09-exam-listening-1`): Brian Sinclair `bm_george`; Track 99
(`U09-exam-listening-2`): James `am_liam`, Mehmet `am_fenrir`.

Unit 10 (đợt 55): Mai có trong mọi video; Tom và Mai đọc lại Track 101, Mai đọc Track 102 (`U10-speaking-1`); Track 103,
104 (`U10-speaking-2`) có giám khảo `bm_george`, hai sinh viên `af_sarah`, `am_puck`, hình tròn ghi Ex, 1, 2 (`badge`);
Track 111–113 (`U10-consolidation`) dùng lại giám khảo `bm_george` và hai sinh viên `af_sarah`, `am_puck`; Mai đọc Track
114.

Unit 11 (đợt 56): Mai có trong mọi video; Track 120 (`U11-speaking-2`) do giọng Anh – Anh `bm_george` đọc, tên trên thẻ là
Recording (`badge: R`); bài luận mẫu (`U11-writing-2`) do giọng Student `am_puck` đọc (`badge: S`); Track 123, 124
(`U11-consolidation-1`) có giám khảo `bm_george` và sinh viên `am_puck`, hình tròn ghi Ex, S (`badge`).

Unit 12 (đợt 57): Mai có trong mọi video; Track 126, 127 (`U12-speaking-3`) do `bm_george` (Examiner, hình tròn ghi Ex),
`am_liam` (Speaker 1, hình tròn ghi 1), `af_sarah` (Speaker 2, hình tròn ghi 2), `bf_emma` (Recording, hình tròn ghi R)
đọc; Track 134 (`U12-writing-2`) do `bf_isabella` (Teacher, hình tròn ghi TE), `af_sarah` (Student 1, hình tròn ghi 1),
`am_liam` (Student 2, hình tròn ghi 2), `bf_emma` (Student 3, hình tròn ghi 3), `am_puck` (Student 4, hình tròn ghi 4)
đọc; Track 135 (`U12-consolidation-1`) do `am_puck` (Speaker 1, hình tròn ghi 1), `af_sarah` (Speaker 2, hình tròn ghi 2),
`bf_emma` (Speaker 3, hình tròn ghi 3), `am_liam` (Speaker 4, hình tròn ghi 4), `bf_isabella` (Speaker 5, hình tròn ghi 5)
đọc; Track 136 (`U12-exam-listening-1`) do `am_fenrir` (Speaker, hình tròn ghi S) đọc; Track 137 (`U12-exam-listening-2`)
do `bf_emma` (Mother, hình tròn ghi M), `bm_lewis` (Father, hình tròn ghi F), `bm_daniel` (Justin, hình tròn ghi J),
`bf_alice` (Ellie, hình tròn ghi E) đọc; Track 138 (`U12-exam-listening-3`) do `am_liam` (Lecturer, hình tròn ghi L) đọc.

Unit 13 (đợt 58): Mai có trong mọi video; Track 140–142 (`U13-speaking-4`) do `am_puck` (Speaker 1, hình tròn ghi 1),
`af_sarah` (Speaker 2, hình tròn ghi 2), `bf_emma` (Speaker 3, hình tròn ghi 3), `am_liam` (Speaker 4, hình tròn ghi 4)
đọc; Track 145 (`U13-writing-1`) do `am_liam` (Speaker 1, hình tròn ghi 1), `af_sarah` (Speaker 2, hình tròn ghi 2),
`bf_emma` (Speaker 3, hình tròn ghi 3), `am_puck` (Speaker 4, hình tròn ghi 4), `bf_isabella` (Speaker 5, hình tròn ghi 5)
đọc.

Unit 14 (đợt 59): Mai có trong mọi video; Track 148, 149 (`U14-speaking-4`) do `bm_george` (Speaker 1, hình tròn ghi 1),
`af_sarah` (Speaker 2, hình tròn ghi 2), `am_puck` (Speaker 3, hình tròn ghi 3), `bf_emma` (Speaker 4, hình tròn ghi 4)
đọc.

Unit 15 (đợt 60): Mai có trong mọi video; Track 156 (`U15-speaking-5`) do `bm_george` (Examiner, hình tròn ghi E),
`af_sarah` (Student 1, hình tròn ghi 1), `am_puck` (Student 2, hình tròn ghi 2) đọc; Track 160, cuộc gọi thứ nhất
(`U15-exam-listening-1`) do `bm_george` (Telephonist, hình tròn ghi T), `bf_emma` (Woman, hình tròn ghi W) đọc; Track 160,
cuộc gọi thứ hai (`U15-exam-listening-2`) do `bf_isabella` (Telephonist, hình tròn ghi T), `bm_lewis` (Man, hình tròn ghi
M) đọc.

## 5. Quy trình làm một video (đã dùng cho cả 70 video)

1. **Đọc trang sách**: mở trang trong app (tab Sách → phiên học) hoặc kết xuất ảnh trang bằng PyMuPDF; ghi lại số
   trang PDF (`page` trong kịch bản là trang PDF, không phải số in). PDF là bản quét — không có lớp chữ, chép tay
   hoặc OCR bằng `rapidocr_onnxruntime` để lấy chữ.
2. **Tìm đáp án**: Answer key và Tapescript ở cuối sách (số trang PDF ở `answer`, `script` của từng hoạt động trong
   `book.json`). Answer key không có đa số bài của Unit 1 — khi đó ghi rõ "đáp án gợi ý" ở đầu kịch bản và nói
   trong video. Bài nghe **có file MP3** trong `book.json › files` (mã `U02-L1B`…) thì phát thẳng bằng dòng
   `{track: U02-L2A, note: "Track 22 · Listening 2A"}` **kèm phụ đề `sub`** (đợt 48): chép lời (`transcribe`), soát từng câu
   với Tapescript rồi ghi vào `work/subs.json` (`{mã track: [[giây, "lời"], …]}`, giây tính từ đầu file), sau đó
   `python -m lesson_video subs <kịch bản> --write` thêm `sub` cho mọi dòng `track` (bản nháp từ lời chép nếu track chưa có
   trong `work/subs.json` — chỉ để soát, đừng dựng với bản nháp). **Không có file** (ví dụ Track 9, Track 14) thì cho các
   giọng **đọc lại Tapescript**; lời hiện ở thanh phụ đề như mọi câu thoại (không còn `hide_text`).
3. **Viết kịch bản** `books/<sách>/lessons/<id>.yaml` — chép phần đầu từ một kịch bản cùng dạng (bảng ở mục 4).
   Mỗi video 6–9 phút; một phần sách dài thì tách nhiều video cùng `activity` (ví dụ `U01-exam-listening` +
   `U01-exam-reading` cùng gắn `U01-exam-practice`).
4. `python -m lesson_video check <kịch bản>` — kiểu cảnh, khóa bắt buộc, `focus` / `reveal`, hoạt động có trong
   `book.json`, ảnh cắt có trong PDF.
5. **Soát cách đọc**: câu có chữ cái đứng riêng, số, tên riêng → thêm `say` (bảng ở mục 5). Kiểm bằng
   `k.tokenizer.phonemize(text, "en-us")` của Kokoro.
6. **Xem trước không tiếng**: `python -m lesson_video build <kịch bản> --engine silent --out /tmp/x --work /tmp/x/w`
   rồi mở vài khung hình mỗi cảnh (`/tmp/x/w/<id>/f*.png`): chữ tràn, ô quá to, chữ quá nhỏ.
7. **Dựng thật**: `python -m lesson_video build <kịch bản> --engine kokoro` (≈ 10–20 phút một video trên 4 lõi;
   tiếng từng câu được nhớ ở `~/.cache/lesson_video/tts`, sửa slide rồi dựng lại chỉ mất ~1 phút). Lệnh ghi
   `<id>.mp4` và cập nhật `lessons.json`. Dựng nhiều video: đưa cả danh sách vào một lệnh và thêm `--jobs 4` — đọc trước mọi
   câu bằng bốn tiến trình một luồng, nhanh gấp đôi hai bản dựng chạy song song (đợt 53).
8. `python3 web/build.py` — nhúng `lessons.json` vào app; thẻ unit hiện mục lục video theo thứ tự phần trong sách.
9. Kiểm tra (mục 7), cập nhật `04-checklist.md`, `05-lich-su-thay-doi.md` và bảng ở mục 1 của file này.

## 6. Kiểu cảnh và khi nào dùng

| Kiểu | Khóa mỗi mục | Dùng cho | Ví dụ |
|---|---|---|---|
| `title` | — | Mở đầu, giới thiệu hai người | mọi video |
| `bullets` | `en`, `vi` (+ `box`) | Kế hoạch, mẹo, tổng kết. Có `image` (đợt 29) thì hình trong sách bên trái, danh sách bên phải; mục có `box` đóng khung đỏ vùng đó trên hình khi đang nói | mọi video; Oxford Word Skills Basic Unit 12, 14, 15 (đoạn văn, Spotlight) |
| `vocab` | `w`, `vi`, `ex` (+ `pos`) | Từ mới kèm câu ví dụ | Speaking 1, Exam reading |
| `match` | `n`, `q`, `answer` + `image` (+ `grid`) | Nối với tranh / bản đồ cắt từ trang sách; `grid: 4` xếp dải tranh thành lưới 2×2 | Speaking 1, Exam listening (bản đồ), Unit 3 |
| `figure` | (+ `box`, `label`) + `image` | **Hình lớn cắt từ trang sách** (đợt 29): tranh, bảng, đoạn văn. Mục có `box` [x0, y0, x1, y1] (điểm PDF, cùng hệ với `clip`) thì dòng thoại `focus` vào mục đó đóng khung đỏ đúng vùng ấy, kèm nhãn `label` | Oxford Word Skills Basic Unit 1–16 (sơ đồ gia đình, tranh động từ, phiếu mẫu, bảng tính từ, tranh cảm xúc); IELTS Target 5.0 Unit 4 (sáu ảnh thành tựu, bài đọc, Tapescript, bài luận mẫu, nhãn là đáp án); cách lấy toạ độ ở file 09 mục 5.3a |
| `pairs` | `n`, `q`, `answer` + `options` | Nối hai cột | Speaking 2, Exam reading |
| `qa` | `q`, `a` (+ `ask`, `by`, `phrases`) | Câu hỏi – câu trả lời mẫu | Speaking, Consolidation |
| `compare` | `title`, `lines` | So sánh hai cách viết / nói | Writing |
| `errors` | `wrong`, `right` (+ `note`) | Sửa lỗi | Speaking 2, Consolidation |
| `practice` | `q` (+ `hint`) | "Đến lượt bạn". **Không có `wait` / `echo` (mặc định từ đợt 24):** người học tự tạm dừng — slide hiện dải "Pause the video and answer out loud", cả danh sách câu kèm gợi ý, câu đang đọc được tô; dòng đầu là lời nhắc tạm dừng, rồi đọc từng câu (`focus`, `pause: 0.5`, câu cuối `pause: 1.5`). Có `wait` thì từng câu một kèm vòng đếm ngược (còn ở Unit 1). Lượt nói dài (Phần 2): Emma nói rõ "chuẩn bị 1 phút, nói 2 phút" rồi để người học tự tạm dừng | Unit 2 Speaking 1–2, Consolidation, Reading 1B, Listening 1K, 1M; Unit 3 Speaking 1B, 2C, Consolidation E |
| `order` | `k`, `text`, `pos` (+ `label`, `short`) | Sắp xếp thứ tự | Writing 1, 3, Vocabulary |
| `timing` | `label`, `minutes` | Chia thời gian làm bài | Writing 1 |
| `letter` | `text` (+ `note`, `say`, `body`) | Đọc nguyên một lá thư / bài đọc, ghi chú lề | Writing, Exam reading |
| `blanks` | `n`, `answer` (+ `tip`) | Ô nghe – chép; có `q` chứa `___` (+ `hint`) thì là câu điền từ. **Mỗi câu chỉ một `___`** (chỉ chỗ trống đầu được vẽ): câu hai chỗ trống thì tách thành hai mục `8a`, `8b`. Câu điền từ có `image` thì hình bên trái | Vocabulary, Consolidation, Exam listening |
| `mcq` | `n`, `q`, `options`, `answer` (+ `keys`) | Trắc nghiệm a/b/c hoặc 1/2/3 | Exam listening, Exam reading |
| `passage` | `text` (+ `label`, `note`) | Bài đọc trên màn hình **kèm phụ đề**; dòng thoại `mark` tô vàng cụm từ trong đoạn `focus` — dạy dò tìm | Unit 2 Reading 1, 2 |
| `words` | `w`, `vi` (+ `pos`) | **Bảng từ cuối video** (đợt 32): lưới tối đa 18 ô (3 cột × 6 hàng; ít từ thì 1–2 cột), mỗi ô một từ (đậm), từ loại viết tắt (nghiêng), nghĩa tiếng Việt; dòng thoại `focus` vào từ đang đọc thì ô có nền hồng, viền đỏ. Lấy từ bằng lệnh `lesson_video wordlist` (bảng từ English Profile của sách) | Giai đoạn 0 từ Unit 5 — file 08 mục 6.9 |
| `shadow` | `text` (+ `by`, `vi`, `tip`) | **Nghe – nhắc lại (shadowing)**: câu mẫu chữ to theo màu người nói (`by`), nghĩa, mẹo nối âm / trọng âm; dòng thoại `echo: true` chừa khoảng lặng đếm ngược "Now you!" | Chưa video nào dùng (đợt 14 thử, người học muốn tự tạm dừng) |

Trường của cảnh: `chapter` (tên chương — nút nhảy trong app), `heading`, `heading_vi`, `roles` (vai trong cảnh, ví dụ
`{emma: receptionist, tom: guest}`), `words` (thư / bài đọc chia hai trang `letter`: số từ của cả bài).
Trường của dòng thoại: `say`, `vi`, `focus`, `reveal`, `wait` + `note` (đếm ngược), `pause`, `read` (chỉ trong
`letter`), `mark` (chỉ trong `passage`), `track` + `start` / `end` + `note` (phát file nghe của sách, thanh phụ đề
hiện nút ▶ và nhãn) + `sub` (đợt 48: phụ đề `[[giây trong file, "lời"], …]` — câu đầu hiện từ đầu đoạn, mỗi câu sau đổi
đúng giây của nó; giây tăng dần, nằm trong `start`…`end`; cảnh `jp` không dùng vì câu đã hiện ở thẻ), `echo: true` (sau câu là khoảng lặng đếm ngược dài ⌈1,3 × độ dài câu + 1⌉ giây, ít nhất 3 giây,
để người học nhắc lại; `note` thay câu nhắc mặc định "Your turn — repeat after …"; không dùng trong `letter`). Có thể dùng neo YAML (`items: &notes` … `items: *notes`) để cảnh nghe và cảnh đáp án dùng
chung một danh sách câu. Thêm người nói thứ ba chỉ cần khai trong `speakers` (ví dụ Mai `af_bella`). Trường cảnh
`hide_text` đã bỏ ở đợt 48 (kịch bản còn dòng này thì báo lỗi): lời người nói và lời audio luôn hiện.

Mẹo bố cục: thư / bài đọc trên ~170 từ thì chia hai cảnh `letter` (chữ to hơn) và đặt `words`; câu điền từ quá dài
tự thu nhỏ cho vừa một dòng; đáp án `✓` / `✗` trong cảnh `match` dùng phông có ký hiệu; cụm `mark` được tô cả khi
bị ngắt sang dòng sau (đợt 12). Đợt 12 thêm: `image: {…, grid: 4}` — dải 4 tranh nằm ngang trong sách được xếp lại
thành lưới 2×2 (tranh to gấp đôi); đợt 56: `image: {…, rotate: 3}` xoay cả trang quanh tâm trang 3 độ theo chiều kim
đồng hồ cho chữ in nghiêng (thẻ đề, quảng cáo) nằm ngang — `clip` và `box` khi đó tính trên trang đã xoay;
phương án `mcq` dài tự xuống hai dòng; cảnh `passage` có bài dài thì giữ cỡ chữ
≥ 19 bằng cách thu gọn các đoạn không đang giảng còn 2 dòng ("…"), đoạn đang giảng hiện đủ. Đợt 14: cảnh `letter`
có `roles` (ví dụ `{tom: candidate}`) thì nhãn góc trang là "Tom · candidate — đang nói" thay cho "Tom is reading",
dùng cho bài nói mẫu trong thi thử. Đợt 56: câu không phải chữ trong thư (lời dẫn, lời nhận xét) hiện ở khung lời như mọi cảnh
khác, trang thư thu lại trong lúc đó — không cần khai gì trong kịch bản.

## 7. Cách đọc (`say`) và những lỗi đã gặp

| Chữ trên màn hình | `say` | Vì sao |
|---|---|---|
| A (chữ cái: "from A to F", "Part A says", "Exercise A") | `eigh` | Đứng trước một từ khác, Kokoro đọc "A" thành mạo từ /ɐ/; viết `eigh` ở mọi chỗ cho chắc |
| IELTS | `eye-elts` | Đọc từng chữ cái |
| Hue, Hanoi, Da Nang, Ho Chi Minh | `Whey`, `Ha Noi`, `Dah Nahng`, `Ho Chee Min` | Tên riêng tiếng Việt |
| Nguyen Thi Anh Vien | `Win Tee Ahn Vee-en` | Tên người Việt |
| Riyadh, Lan | `Ree-yahd`, `Lahn` | Tên riêng |
| Sir/Madam | `Sir or Madam` | Dấu `/` bị bỏ qua |
| 150, 2004, 104 (số phòng) | `a hundred and fifty`, `two thousand and four`, `one oh four` | Số đọc theo cách người bản xứ nói trong ngữ cảnh |
| H-U-N-T (đánh vần) | `aitch, you, en, tee` | Chữ cái rời đọc sai |
| M-E-R-T-O-N, P-H, I-C-S (đánh vần, cụm chữ) | `em, ee, ar, tee, oh, en` · `P, H` · `I, C, S` | Tách từng chữ bằng dấu phẩy; trên màn hình viết `ph`, `-ics` cho dễ đọc |
| A levels, an A grade | `eigh levels`, `an eigh grade` | Tên kỳ thi / điểm, không phải mạo từ |
| would you, could you (nối âm) | `woodjoo`, `could-joo` | Dạy nối âm /wʊdʒuː/ — chữ trên màn hình giữ nguyên |
| a.s.a.p., ABC | `eigh, ess, eigh, pee`, `eigh, B, C` | Viết tắt đọc từng chữ cái |
| Khatani | `Kah-tah-nee` | Tên riêng |
| 1970s, 9.00 a.m. | `nineteen seventies`, `nine in the morning` | Năm, giờ đọc theo kiểu nói |
| Picture a / b / c | `Picture eigh`, `Picture B` | "Picture a" đọc thành mạo từ |
| dấu gạch dài `–` giữa câu | thay bằng dấu chấm / phẩy | Kokoro không ngắt hơi ở `–` |
| lives, live, record, use (động từ) | `livz`, `liv`, `re-cord`, `Yooz` | Từ đồng tự: Kokoro đọc "My family lives" /laɪvz/ (cuộc đời), "often live" /laɪv/ (trực tiếp), "record yourself" và "Use the …" theo danh từ |
| Tran Minh Tuan, Tuan, Khoa, Nguyen, Anh, Linh | `Chan Min Twan`, `Twan`, `Kwah`, `Win`, `Ahn`, `Lin` | Tên người Việt (Tr- đọc như ch-) |
| I'm used to it (đã quen), close my eyes | `yoost`, `cloze` | Kokoro đọc /juːzd/ và /kloʊs/ (tính từ) |
| 1960s | `nineteen sixties` | Thập niên đọc theo kiểu nói |
| use (động từ: "use the past simple", "use did") | `yooz`, `yoozes` | Kokoro đọc /juːs/ như danh từ — lệnh `phonemes` đánh ⚠ (đợt 24 sửa 8 câu Unit 2) |
| read (quá khứ: "the teacher just read from the book") | `red` | Kokoro đọc /riːd/; lệnh `phonemes` không bắt được chiều này — soát bằng mắt mọi câu có "read" |
| read (hiện tại: "We have to read long articles") | `reed` | Kokoro đọc /rɛd/ — lệnh `phonemes` đánh ⚠ |
| Mr Nam | `Mister Nahm` | Tên thầy giáo người Việt |
| A levels, two A grades, two As | `eigh levels`, `two eigh grades`, `two eighs` | Tên kỳ thi / điểm (như dòng A levels ở trên) |
| band 5.5, six a.m. | `band five point five`, `six in the morning` | Số và giờ đọc theo kiểu nói |
| "I read everything on the website" (quá khứ) | `red` | Như dòng "read (quá khứ)" ở trên (đợt 25) |
| lives (danh từ: "so much of our lives") | **không** viết `say` | Kokoro đọc đúng /laɪvz/; lệnh `phonemes` vẫn đánh ⚠ vì không phân biệt danh từ với động từ — ghi chú trong kịch bản để người sau không "sửa" thành `livz` |
| close (động từ: "they had to close one of the offices") | `cloze` | Kokoro đọc /kloʊs/ như tính từ. Từ đợt 26 lệnh `phonemes` đánh ⚠ (bảng KNOWN); đã sửa `U03-exam-listening` (Track 37) và dựng lại. Tính từ ("close friends") đọc đúng, bỏ qua ⚠ |
| Sheikh Khalifa bin Zayed Al Nahyan, Abu Dhabi | `Shake Kha-lee-fa bin Zay-ed al Nah-yahn`, `Abu Dah-bee` | Tên riêng Unit 4 (đợt 31) |
| Tanni Grey-Thompson, Ainan Celeste Cawley, Roald Amundsen | `Tanny Grey-Tomson`, `Eye-nan Seh-lest Caw-lee`, `Roo-al Ah-mun-sen` | Tên riêng Unit 4 |
| Coco Chanel, Chanel No. 5, Muhammad Ali, Pelé | `Coco Shah-nel`, `Shah-nel Number Five`, `Mohammed Ali`, `Pelay` | Kokoro đọc Chanel /ʃeɪnəl/ khi đứng sau Coco |
| O level, A level (kỳ thi) | `oh level`, `eigh level` | Như dòng A levels ở trên |
| £6.50, 9 a.m. to 6 p.m. | `six pounds fifty`, `nine eigh em to six pee em` | Giá tiền, giờ mở cửa |
| IQ, Tariq, Da Lat | `eye cue`, `Tah-rik`, `Dah Lot` | Kokoro đọc IQ là /ɪk/ (đợt 35) |
| don't think, can't concentrate (âm /t/ bị nuốt) | không viết `say` | Viết `don'` thì Kokoro đọc /dɑːn/, `can'` thành /kæn/ (nghĩa ngược lại). Để nguyên, Emma giải thích (đợt 35) |
| the uses of intelligence, their lives (danh từ) | không viết `say` | `phonemes` đánh ⚠ nhưng Kokoro đọc đúng; ghi chú ở đầu kịch bản |
| Ubaid, Gulay, Cinzia, Fethiye, Bodrum, Savoca, Benghazi | `Oo-bide`, `Goo-lie`, `Chin-tsee-ah`, `Fet-hee-yeh`, `Bod-room`, `Sah-voh-kah`, `Ben-gah-zee` | Tên người và nơi chốn của Track 59 (đợt 51) |
| Thames, Sagrada Familia, Liceu, Eixample, Burano, Murano | `Temz`, `Sah-grah-dah Fah-mee-lee-ah`, `Lee-say-oo`, `Ay-shahm-pla`, `Boo-rah-no`, `Moo-rah-no` | Tên riêng Unit 6 (London, Barcelona, Venice) |
| Bedouin, dhow, oases, Juman, Ghurair | `Bed-oo-in`, `dow`, `oh-ay-seez`, `Joo-mahn`, `Ghoo-rair` | Bài đọc Dubai (đợt 51) |
| produce (danh từ: "local people and produce"), 100 sq km | `prod-yoos`, `a hundred square kilometres` | Từ đồng tự; đơn vị viết tắt |
| H, I (chữ cái trên bản đồ: "H is the restaurant", "On the other side of the road means I") | `aitch`, `eye` | Chữ cái đứng một mình, nhất là I — Kokoro đọc như đại từ |
| Havelock Road, St Anne's School, C-L-A-R-K-E (đánh vần), with an E | `Havlock`, `Saint Anne's`, `See. Ell. Eigh. Ar. Kay. Ee.`, `with an ee` | Track 69 (đợt 51): Kokoro đọc Havelock /heɪvlɑːk/; chữ cái đánh vần tách bằng dấu chấm để đọc rời từng chữ |
| A G V, B A A, S A G, Speaker A, Card A, Airbus A380, O-C-C-A-S-I-O-N-A-L-L-Y (đánh vần) | `Eigh G V`, `B Eigh Eigh`, `S Eigh G`, `Speaker eigh`, `Card eigh`, `Airbus Eigh three eighty`, `O, double C, Eigh, …` | Chữ cái A đứng riêng giữa câu đọc /ɐ/ như mạo từ — từ đợt 52 lệnh `phonemes` đánh ⚠ (mục dưới) |
| 12.45 a.m. / p.m., NoTRAG (No Third Runway Action Group) | `twelve forty-five AM / PM`, `Nohtrag` | "A M" bị đọc /ɐ ɛm/; "No Trag" bị đọc /trædʒ/ (đợt 52) |
| £10 billion, FK254, 100cc, page 269 | `ten billion pounds`, `F K two five four`, `a hundred C C`, `page two sixty-nine` | Tiền, mã chuyến bay, dung tích xe, số trang đọc theo kiểu nói (đợt 52) |
| Da Lat, Phu Quoc, Hai Van, Alstom | `Dah Lot`, `Foo Kwok`, `High Van`, `Al-stom` | Tên riêng (đợt 52) |
| read (hiện tại / quá khứ), live (động từ), put into use (danh từ), DVDs | `reed` / `red`, `liv`, `yooss`, `D V Ds` | Từ đồng tự và chữ viết tắt (đợt 53) |
| Mm, … (tiếng ậm ừ), "how people record history" (động từ) | `Hmm, …`, `we record`, `can record` hoặc `re-cord` | "Mm" bị đánh vần /ɛm ɛm/; record sau danh từ số nhiều đọc như danh từ /ˈrekərd/ — `phonemes` đánh ⚠ từ đợt 53 |
| 1605, 1839, 1985, 13.00 AM, page 99, page 106 | `sixteen oh five`, `eighteen thirty-nine`, `nineteen eighty-five`, `thirteen hundred AM`, `page ninety-nine`, `page a hundred and six` | Năm, giờ, số trang (đợt 53) |
| p-o-s-s-i-b-l-e, a-p-o-l-o-g-i-z-e (đánh vần) | `P, O, S, S, I, B, L, E`, `Eigh, P, O, L, O, G, I, Z, E` | Chữ in hoa cách nhau bằng dấu phẩy; chữ A viết `Eigh` (đợt 53) |
| bureau de change, Topshop, £2,000, B-A-R-G-A-I-N (đánh vần) | `byoo-roh duh shonj` hoặc `byoo-roh duh shonzh`, để nguyên, `two thousand pounds`, `B, Eigh, R, G, Eigh, I, N` | Từ mượn tiếng Pháp; số tiền viết bằng chữ (đợt 54) |
| Mehmet | `Memmet` | Để nguyên thì đọc /ˈmeɪmɪt/ (đợt 54) |
| H, T, F (chữ cái phải viết: "Write H", "The order was H, P, C, P, T", "T or F") | `aitch`, `tee`, `eff` | Chữ cái đứng một mình (đợt 55) |
| FEELGOOD (tên in hoa cả chữ) | `Feelgood` | Viết hoa cả chữ dễ bị đọc từng chữ cái (đợt 56) |

Những lỗi đã gặp và cách tránh:

- **Mạng**: Hugging Face bị chặn; model Kokoro lấy từ npm (`kokoro-q8-shards`, `kokoro-js`), xem `agents/README.md`.
  Thiếu model thì công cụ dùng Flite — **không commit video Flite đè video Kokoro** (test kiểm nhãn `engine`).
- **Chữ tràn / quá nhỏ**: câu đáp án dài trong cảnh `errors` bị thu nhỏ tới khó đọc → rút gọn (`I am writing to apply
  for the job …`) và để câu đầy đủ trong lời thoại.
- **Ô to vô ích**: ô mẹo của `blanks` và thẻ `mcq` từng kéo tới đáy khung → nay cao vừa nội dung (đợt 9).
- **Lộ đáp án trong bài nghe**: phụ đề hiện lời thoại. Trước đợt 48 cách sửa là `hide_text: true` (giấu lời); nay **không
  giấu lời** (mục dưới) — cảnh bài tập hỏi "Pause the video and try" trước khi nghe, nghe xong mới mở tất cả đáp án một lần,
  không dán nhãn đáp án lên hình lúc đang nghe; cảnh đáp án tách riêng.
- **Giấu lời khi nghe — "Listen carefully…" (đợt 48)**: người học không theo kịp bài nghe khi thanh phụ đề chỉ có tên người
  nói ("ko được ẩn transcript luôn show transcript của người nói … bỏ listen carefully"). Đã bỏ `hide_text` khỏi công cụ và
  mọi kịch bản; viết lại `hide_text` thì `check` / `build` báo lỗi. Video Unit 1–3 dựng trước đợt 48 còn giấu lời (người
  học chỉ muốn dựng lại từ Unit 4).
- **Phát audio của sách mà thanh phụ đề chỉ có nhãn track (đợt 48)**: người học không thấy lời của audio ("kể cả audio nói
  cũng phải show transcript ra luôn"). Mọi dòng `track` có `sub`: soát lời ở `work/subs.json` rồi
  `python -m lesson_video subs <kịch bản> --write` (sửa phụ đề đã soát thì thêm `--refresh` để viết lại `sub` trong kịch
  bản). `check` in ⚠ cho đoạn nghe chưa có `sub`; test chặn từ Unit 4. Lệnh
  `subs` báo ⚠ khi đoạn nghe cắt giữa một câu phụ đề — chữ hiện mà không có tiếng (đợt 70) — hoặc hết giữa từ cuối (đợt 72): kéo dài đoạn hoặc tách câu. Soát phụ đề:
  - chữ theo Tapescript / trang sách, mốc giây theo lời chép tự động (`work/transcripts/<track>.json`, mốc từng từ); lời chép
    hay sai tên riêng, số, chữ hoa đầu đoạn (đã sửa ví dụ: Kafé Kontakt, Cesária Évora, hypothalamus, 1956);
  - mỗi câu ≤ khoảng 110 ký tự (thanh phụ đề 3 dòng); câu dài chia ở dấu phẩy, câu rất ngắn sát nhau gộp một;
  - hội thoại ghi tên người nói đầu câu ("Mick: Here's your ticket."), bài giảng một người thì không;
  - xem trước khung hình lúc phát audio (`build --engine silent --work …`): đúng câu, không tràn.
- **Khung trong sách mà bài tập dùng không hiện (đợt 47, `U03-speaking-1`)**: bài 1B dựa vào khung cụm từ ở trang sách nhưng
  video chỉ có ảnh và lời giảng. Trước khi viết kịch bản, với mỗi bài tập ghi lại khung nó dùng (khung cụm từ, Useful
  language, khung từ để điền, gợi ý, Exam tip, thẻ đề) và cho khung đó lên hình: cảnh `figure` cắt đúng vùng (khung đỏ
  theo từng cụm khi giảng), hoặc chữ của khung ở `heading_vi` / thẻ khi khung chỉ là danh sách từ; cả ở cảnh "Đến lượt bạn"
  nếu người học cần khung để nói. Soát Unit 4–5 ở đợt 48: các khung đều đã có.
- **Câu dài bị cắt "…" ở khung lời dưới video (đợt 51)**: khung lời chỉ có 3 dòng chữ (2 dòng nếu câu có `vi`, cỡ nhỏ nhất
  19), dòng `vi` 1 dòng — câu dài hơn bị cắt bằng "…" mà không báo. Nay `check` in ⚠ "… dài quá khung lời, bị cắt" (hàm
  `slides.caption_cut`, đo bằng đúng phông và bề rộng của khung) cho câu thoại, dòng `read` và từng câu phụ đề `sub`; test
  Unit 6 chặn. Cách sửa: tách thành hai dòng thoại (thêm `focus` / `say` nếu cần), hoặc rút `vi`. Kịch bản cũ còn ⚠, video
  không dựng lại (người học: "ko sửa cái cũ"): sách này `U01-writing-3` (1 câu), `U02-exam-reading` (3), `U03-exam-listening`
  (2); English Unlimited A2 `U05-explore` (1); Oxford Word Skills Basic `U35-my-town` (1).
- **Slide mở đầu nhiều người nói (đợt 51)**: từ 5 người nói, mỗi thẻ hẹp dưới 240 px và tên bị cắt ("En", "To") → thẻ dọc gọn
  (hình tròn ở trên, tên và vai ở dưới, căn giữa); từ 4 người nói trở xuống giữ như cũ, tên hay vai dài thì
  thu chữ cho vừa thẻ (đợt 54, "Brian Sinclair" ở `U09-exam-listening-1`; test `test_title_slide_shrinks_a_long_name`).
  `U06-speaking-1` có bảy người nói (test `test_title_slide_fits_many_speakers`).
- **Chữ cái A đọc như mạo từ (đợt 52)**: "A G V", "B A A", "Speaker A", "A M" — Kokoro đọc chữ A đứng riêng giữa câu thành
  /ɐ/ (bảng trên đã ghi `eigh`, nhưng lệnh `phonemes` chưa bắt nên lọt vào bản dựng đầu `U07-reading-1`, phải dừng, sửa `say`,
  dựng lại; `U07-speaking-2` dựng lại vì "Speaker A"). Nay bảng KNOWN của `phonemes` có luật: chữ A đứng riêng sau chữ, số hay
  dấu phẩy và một khoảng trắng mà phiên âm có /ɐ/ thì ⚠; chữ A đầu câu là mạo từ thật, không đánh. Test Unit 7 soát mọi kịch
  bản của unit không còn ⚠.
- **Người nói chỉ khác nhau một chữ cái (đợt 52)**: năm người nói "Speaker A" … "Speaker E" của Track 74–75 đều có hình tròn
  chữ S → người nói có trường `badge` (tối đa 2 ký tự) là chữ trong hình tròn; không khai thì vẫn là chữ cái đầu của tên
  (test `test_speaker_badge_is_the_avatar_letter`).
- **Khung đỏ theo câu đo bằng OCR (đợt 52)**: bài đọc, Tapescript và câu bằng chứng cần khung đúng từng cụm từ, có khi gãy
  dòng. `phrasebox.py` trong scratchpad dựng vùng bằng `pymupdf`, OCR bằng tesseract lấy toạ độ từng từ, tìm cụm từ và in `box`
  (cụm gãy dòng → khung nhiều đoạn, file 09 mục 5.11). Dòng chữ trên nền xám hay hồng tesseract hay bỏ sót: tìm các hàng có mực
  mà chưa dòng OCR nào phủ, gom thành dải, cắt riêng từng dải OCR lại. Khung của lần OCR lại có thể lệch — vẽ thử trên trang
  (`drawbox.py`) rồi xem trước khung hình trước khi dựng.
- **Nhãn trên hình chữ dày (đợt 52)**: nhãn đỏ của mục `figure` nằm trên khung, che dòng chữ phía trên — bài báo, bài đọc dày
  chữ không dán nhãn; đáp án để ở cảnh `blanks`, câu bằng chứng là dải riêng có khung đỏ theo câu.
- **Ký tự thiếu phông hiện thành ô vuông (đợt 53)**: ✓ ✗ viết trong cảnh `bullets` của `U08-listening-1` hiện thành hai ô
  vuông (Liberation Sans không có; chỉ cảnh `errors` tự vẽ hai dấu này bằng phông riêng). Nay `check` in ⚠ "phông chữ của
  slide không có ký tự …" cho mọi chữ trên hình (hàm `slides.scene_missing_glyphs`, vẽ thử rồi so với ô vuông thay thế),
  test Unit 7–8 chặn. Cách sửa: viết bằng chữ. Bảy cảnh cũ còn ⚠, video không dựng lại (người học: "ko sửa cái cũ";
  P2-89): sách này `U01-consolidation`, `U02-writing-1`; English Unlimited A2 `U03-lesson-1` (đã sửa ở đợt 74); Oxford Word Skills Basic
  `U09-form-dictation`, `U24-meat-fish`, `U30-trains`, `U79-have-have-got`.
- **"Mm" đọc thành em-em, record đọc nhầm danh từ (đợt 53)**: Tapescript Track 82, 87 có "Mm, I think both" — Kokoro đánh
  vần thành /ɛm ɛm/; "how people record history" đọc record như danh từ. Hai luật mới trong bảng KNOWN của `phonemes`; sửa
  bằng `say: Hmm, …`, hoặc đổi câu cho động từ rõ hơn (we record, can record). `U08-speaking-2`, `U08-listening-1`, `-2`
  dựng lại. Sáu câu ở năm video cũ còn lỗi này (P2-89), không dựng lại.
- **Nghe lại video bằng ASR (đợt 53)**: đọc cả video bằng Parakeet (như lệnh `transcribe`), so từng từ với lời của kịch
  bản — chỗ khác nhau là từ đọc sai hoặc nối câu sai. Bắt được những lỗi mà soát phiên âm bỏ sót; tên Việt (Whey, Kwah) và
  chữ số thì ASR viết khác, bỏ qua.
- **`say` đổi cả lời, phụ đề lệch giọng đọc (đợt 53)**: `U08-writing-2` hiện "with two s's" nhưng `say` ghi "with double S"
  — người học đọc phụ đề thấy khác tiếng. `say` chỉ viết lại **cách đọc** của đúng những từ trên màn hình; muốn nói khác thì
  sửa cả dòng chữ. Nghe lại bằng ASR bắt được lỗi này: ASR ra một cụm từ khác hẳn, không phải tên riêng hay số.
- **Gợi ý, ghi chú mất khi nhiều dòng (đợt 53)**: cảnh `practice` chỉ hiện `hint` khi có tối đa 5 câu, cảnh `errors` chỉ
  hiện `note` khi có tối đa 4 dòng (dòng thấp hơn thì chương trình bỏ chữ nhỏ) — nhiều hơn thì chia hai cảnh.
- **Khoảng lặng ở câu cuối cảnh luyện nói theo (đợt 53)**: cụm ngắn như "time machine" có đuôi lặng dài, `pause: 1.5`
  thành 3,02 giây → câu cuối dùng `pause: 1.0`.
- **Câu trả lời mẫu không hiện (đợt 55)**: cảnh `qa` chỉ hiện câu trả lời sau dòng có `reveal`; quên thì slide vẫn ghi
  "Think: how would you answer?" trong lúc người nói đang trả lời. Mỗi dòng trả lời có `reveal: <số mục>`, mỗi mục có
  `ask` / `by`; `check` báo ⚠ "câu trả lời … chưa mở", test chặn ở video sách IELTS từ Unit 7.
- **Bảo "tạm dừng video" mà hình thiếu bài (đợt 55)**: câu "Pause the video and answer / complete / match …" đứng ở cảnh
  giảng (`bullets`) hay cảnh `qa` chỉ hiện một câu thì người học tạm dừng xong không thấy bài để làm. Chuyển câu đó sang
  một cảnh hiện đủ bài: `figure` khung đỏ cả nhóm câu, `practice` liệt kê câu hỏi kèm gợi ý, hoặc `pairs` câu có chỗ trống
  và từ để chọn (không `reveal`; đáp án ở cảnh sau). "Tạm dừng sau mỗi câu" trong cảnh `qa` thì được, vì câu hỏi vẫn ở
  trên hình.
- **Mục lục sai thứ tự**: `lessons.json` xếp theo chữ cái (Consolidation trước Speaking) → app xếp nhóm theo thứ tự
  phần trong `book.json` (đợt 9).
- **Hình trong sách chữ nhỏ (đợt 31)**: trang sách nhiều chữ thu vào khung 1160 × 386 px thì chữ chỉ còn 9–12 px → cắt
  thành dải, mỗi dải một cảnh (quảng cáo Exam practice Reading: A–B, C–D, E và giá vé; bài luận mẫu: ba dải). Một dải
  cao khoảng 120–160 điểm PDF thì chữ in thường to khoảng 20 px.
- **Khung đỏ lệch (đợt 31)**: đọc toạ độ từng từ trên lưới 25 điểm dễ lệch một từ → vẽ lưới 10 điểm ở độ phóng 3–4, hoặc
  đo cột điểm ảnh có mực của dòng chữ (PyMuPDF + numpy) để lấy x0, x1 của từng từ.
- **File nghe thiếu** (Track 9, 14, 23…): đọc lại Tapescript bằng các giọng Kokoro, ghi rõ trong kịch bản; không đoán đề.
- **Phát lại từng câu của một track**: lấy mốc bằng `ffmpeg -i <file> -af silencedetect=noise=-35dB:d=0.8 -f null -`
  — khoảng lặng dài ngăn cách các câu, mỗi đoạn `start` / `end` lấy từ trước số thứ tự tới sau câu (U01-listening-1).
- **Cây git phải sạch** khi kết thúc lượt: dựng video lâu thì commit từng phần.
- **Dựng nhiều video**: Kokoro dùng hết CPU — xếp hàng từng video một (một khóa `flock`), không chạy song song;
  12 video Unit 2 mất khoảng 2 giờ (06:29 → 08:32). Sửa slide sau khi đã dựng chỉ tốn ~1 phút mỗi video nhờ bộ nhớ tiếng.
  Đợt 53 dùng hai hàng đợi (một hàng ghim hai lõi bằng `taskset`), đọc nhanh hơn khoảng 1,4 lần trên máy 4 lõi.
- **Bài đọc dài trên một trang**: chữ nhỏ khó đọc → chia hai trang (đợt 10); với `passage` (bốn đoạn dài) thì thu
  gọn đoạn không đang giảng (đợt 12).
- **Tranh trong sách quá nhỏ**: dải 4 ảnh nằm ngang chỉ cao ~100 px trong video → `grid: 4` (đợt 12).
- **Thẻ đề, quảng cáo in nghiêng (đợt 56)**: khung đỏ thẳng cắt qua chữ nghiêng → `rotate: <độ>` ở `image` (mục 6). Đo
  góc: lấy hai đầu của một dòng chữ dài trên trang (điểm PDF), góc = atan(độ lệch cao / chiều dài); chữ dốc lên về bên
  phải thì số dương.
- **Tên người nói một từ mà dài (đợt 56)**: "Recording" tràn qua viền thẻ ở slide mở đầu, vì `fit` chỉ đếm số dòng → nay
  thu chữ cả khi một từ dài hơn bề ngang. Xem khung hình đầu tiên của video có người nói mới.
- **Lời dẫn, lời nhận xét trong cảnh `letter` không có chữ (đợt 56)**: cảnh này không vẽ khung lời (đoạn đang đọc tô màu
  ngay trong thư), nên câu của Emma trước và sau khi đọc thư không hiện ở đâu cả, góc trang còn ghi sai "Emma is reading".
  Nay câu nào không có trong thư thì hiện ở khung lời (`slides.beside_letter`, test
  `test_letter_scene_shows_the_words_spoken_beside_the_letter`). Video cũ còn thiếu: danh sách ở file 04 P2-93.
- **Câu hỏi hai dòng của cảnh `qa` chạm viền ô (đợt 56)**: đuôi chữ p, y ở dòng hai đè lên viền dưới → câu hai dòng nay
  nằm giữa ô.
- **Tách đoạn trong một track dài** (Track 33, 4 đoạn hội thoại): khoảng lặng ≥ 1,2 giây giữa các đoạn
  (`silencedetect=noise=-35dB:d=1.2`); kiểm lại bằng Tapescript trước khi dùng mốc.
- **Từ đồng tự đọc sai** (đợt 14): bộ soát chữ cái / số không bắt được lỗi này. Phiên âm mọi câu có lives, live, record,
  use, used, close, minute, read… bằng `k.tokenizer.phonemize`, xem trọng âm và nguyên âm, sai thì viết lại trong `say`
  (bảng trên). Cùng một từ có khi đúng, có khi sai tùy câu: "they live quite far" đúng, "young couples live on their own"
  sai. Vì vậy phải phiên âm cả câu, không chỉ từng từ.
- **Video luyện nói thêm** (đợt 14): người học tự tạm dừng video để trả lời. Vì vậy video chỉ gồm câu hỏi và câu trả lời
  mẫu, không có khoảng lặng chờ (`wait`, `echo`). Cảnh `qa` vốn hiện câu hỏi trước ("Think: how would you answer?") rồi
  mới mở câu trả lời, đúng chỗ để người học tạm dừng.
- **Đếm ngược ở "Đến lượt bạn"** (đợt 24): người học thấy phải chờ lâu (5–15 giây mỗi câu, tới 50 giây một cảnh).
  Cách sửa: bỏ `wait`, slide tự đổi sang danh sách câu hỏi kèm dải nhắc tạm dừng (mục 6). Từ Unit 4 trở đi, viết cảnh
  `practice` không có `wait`. Test chặn đếm ngược trong cảnh `practice` của Unit 2.
- **Máy mới chưa có Kokoro** (đợt 24): cài theo các bước dưới, rồi thử `tts.get('auto')`: phải ra `kokoro`. Khi chưa
  có bộ nhớ tiếng, dựng lại mất khoảng 9 phút một video.
  1. `uv pip install --system --break-system-packages -e '.[video,kokoro,dev]'`.
  2. Tải model và giọng từ npm: `npm pack kokoro-q8-shards@1.0.0 kokoro-js@1.2.1`.
  3. Ghép 6 mảnh `kokoro-q8.part0.bin` … `part5.bin` thành `~/.cache/lesson_video/kokoro/model_quantized.onnx`
     (sha256 `fbae9257…`).
  4. Chép `voices/*.bin` của `kokoro-js` vào `~/.cache/lesson_video/kokoro/voices/`.
- **Thẻ trả lời ghi sai người** (đợt 14): cảnh `qa` mặc định người nói đầu trong `speakers` hỏi, người cuối trả lời.
  Đổi vai (Tom làm giám khảo) mà quên `ask` / `by` thì thẻ ghi "Tom:" cho câu Emma trả lời. Nay kịch bản bị chặn ngay
  lúc đọc nếu dòng `reveal` do một người đọc mà thẻ ghi người khác.
- **Mẹo phát âm khớp giọng đọc**: Emma, Tom là giọng Mỹ (`af_heart`, `am_michael`), nên phiên âm trong `tip` của cảnh
  `shadow` theo kiểu Mỹ (/ˈoʊldər/, /lɑːts/), lấy từ chính phiên âm của Kokoro. Phông Liberation Sans có đủ ký tự IPA
  nhưng không có dấu nối "‿" hay mũi tên chéo "↘" (hiện thành ô vuông), nên nối âm viết bằng phiên âm liền
  (born in → /bɔːrnɪn/) và ngữ điệu viết bằng chữ ("giọng đi xuống"). Trước khi dựng, dò mọi ký tự ngoài ASCII của
  kịch bản xem phông có glyph không (vẽ thử bằng Pillow, so với ký tự chắc chắn thiếu).

## 8. Unit 4 · Achievements (sách in tr. 46–57): kế hoạch và cách đã làm (đợt 31)

Kế hoạch dưới đây đã làm xong ở đợt 31: 11 video (bảng độ phủ ở mục 3a, lịch sử ở mục 4). Unit 5 làm theo mục 8.1.

| Phần (`activity`) | Trang in | Mục trong sách | Video đề xuất (mẫu) | Đáp án / nghe |
|---|---|---|---|---|
| Speaking & Vocabulary (`U04-speaking-vocab`) | 46–47 | Speaking 1: talking about achievements; Vocabulary 1: achievement and success (Grammar check); Vocabulary 2: words that go together (Pronunciation check); Speaking 2: saying who you think is successful; Speaking 3: having a two-way discussion (Phần 3 bài thi Nói) | `U04-speaking-1` (Speaking 1 + Vocabulary 1–2), `U04-speaking-2` (Speaking 2–3, bài nói mẫu Phần 3) | Track 39 (nhân vật nổi tiếng, có tiếng bíp) không có file → đọc lại |
| Listening (`U04-listening`) | 48–49 | Listening 1: predicting content; Listening 2: listening for paraphrased language; Listening 3: practise predicting and paraphrasing | `U04-listening-1`, `U04-listening-2` (`track` + `start` / `end`) | Có MP3: U04-L2B, U04-L2C, U04-L3B (5:46 — cần tách đoạn); Answer key Listening 3B |
| Reading (`U04-reading`) | 50–52 | Reading 1: making sure that information is given in the text (T / F / NG); Reading 2: recognizing distracters; Reading 3: practise finding the right information | `U04-reading-1` (T/F/NG), `U04-reading-2` (`passage` + `mark`) | Answer key Reading 1B–D, 3B |
| Writing (`U04-writing`) | 53–54 | Writing 1: understanding the task; Writing 2: deciding what to say; Writing 3: organizing your points (bài luận — Writing Task 2) | `U04-writing-1`, `U04-writing-2` | Gợi ý; bài luận mẫu ở Exam Practice Writing C |
| Consolidation (`U04-consolidation`) | 55 | Speaking, Vocabulary, Errors | `U04-consolidation` | Gợi ý |
| Exam practice (`U04-exam-practice`) | 56–57 | Reading; Writing (bài luận về tài năng và thành công) | `U04-exam-reading`, `U04-exam-writing` (bài luận mẫu Michael Jordan theo Answer key) | Answer key Exam Practice Writing C |
| Ôn unit + sổ lỗi | — | — | Không cần | — |

Cách đã làm ở đợt 31:
- **Bài nghe có file** (U04-L2B = Track 41, U04-L3B = Track 43): chép lời bằng `python -m lesson_video transcribe
  ../books/ielts_target_5_0 U04-L2B U04-L3B` (kết quả ở `work/transcripts/`) để lấy mốc `start` / `end` theo từng câu.
  U04-L2C chỉ có lời dẫn, không có đoạn nghe, nên không phát.
- **Bài nghe không có file** (Track 39, 40, 44, 46): các giọng đọc lại đúng Tapescript (Mai `af_bella`, Jerry `am_liam` là
  người nói thứ ba, thứ tư), lỗi ngữ pháp của người nói giữ nguyên khi bài tập cần. Đợt 31 đặt cảnh nghe `hide_text`; đợt 48
  bỏ, lời hiện như mọi câu thoại, và dựng lại ba video đó.
- **Answer key** chỉ có Listening 3B, Reading 1B–D, Reading 3B và bài luận mẫu Exam Practice Writing C; đáp án khác suy
  ra, ghi ở đầu kịch bản, có câu bằng chứng (khung đỏ trên hình).
- **Hình trong sách** ở mọi video (xem phần đầu file). Nhãn đỏ thường là đáp án, nên cảnh hình đặt sau lời nhắc "Pause the
  video and try".

### 8.1 Unit 5 · Thoughts (sách in tr. 58–69, trang PDF 59–70): cách đã làm (đợt 35)

Người học: "ielts làm tiếp unit 5". 11 video theo khuôn Unit 4 (bảng độ phủ ở mục 3b, lịch sử ở mục 4):

| Phần (`activity`) | Trang in | Video | Đáp án / nghe |
|---|---|---|---|
| Speaking & Vocabulary (`U05-speaking-vocab`) | 58–59 | `U05-speaking-1` (Vocabulary 1, Grammar check, Pronunciation check), `U05-speaking-2` (Speaking 1–2) | Track 48–51 không có file → đọc lại; Answer key không có, suy ra từ Tapescript |
| Listening (`U05-listening`) | 60–61 | `U05-listening-1` (sơ đồ, Track 52–53), `U05-listening-2` (bài giảng về bộ não, Track 54) | Answer key Listening 2A; 1B–C theo Tapescript, 1D gợi ý |
| Reading (`U05-reading`) | 62–64 | `U05-reading-1` (Reading 1–2: đoán nghĩa từ), `U05-reading-2` (Reading 3: Memory Enhancer) | Answer key Reading 3B; còn lại suy ra |
| Writing (`U05-writing`) | 65–66 | `U05-writing-1` (Writing 1, 2A–B), `U05-writing-2` (2C–D, nhận xét của giám khảo) | Answer key Writing 2D (bài luận Workbook không dùng) |
| Consolidation (`U05-consolidation`) | 67 | `U05-consolidation` | Track 55 đọc lại; suy ra |
| Exam practice (`U05-exam-practice`) | 68–69 | `U05-exam-listening` (mind-mapping, Track 56 đọc lại), `U05-exam-reading` (Mensa) | Suy ra theo Tapescript và bài đọc |

Cách đã làm ở đợt 35:
- **Đáp án hiện sau** (khuôn của Giai đoạn 0, file 08 mục 6.9): cảnh bài tập hỏi "Pause the video and try", nghe / đọc xong
  mới hiện tất cả đáp án một lần ("Here are all the answers."), rồi Emma, Tom, Mai đọc lại từng đáp án kèm câu bằng chứng.
  Bài đọc: câu hỏi trước (neo `items: &q`), cảnh hình đọc bài (khung đỏ theo câu, không nhãn), cảnh đáp án (`items: *q`).
  Bài nghe do các giọng đọc lại: lời hiện ở thanh phụ đề (đợt 35 giấu bằng `hide_text`, đợt 48 bỏ), cảnh đáp án tách riêng. Test
  `test_ielts_unit5_videos_book_pictures_and_answers_after` kiểm (dùng chung `_check_answers_after` với test của sách A2).
- **Bài nghe có file** (U05-L1B = Track 52, U05-L1C = Track 53 chỉ là lời dẫn, U05-L2A = Track 54): chép lời bằng
  `python -m lesson_video transcribe ../books/ielts_target_5_0 U05-L1B U05-L2A` (khoảng mã, gồm cả L1C) để có mốc từng từ;
  đầu / cuối mỗi đoạn cắt ở khoảng lặng. Track 54 chia hai phần cho hai nhóm câu (1–6, 7–14) thay vì phát hai lần cả bài;
  bài 1C phát lại bốn đoạn của Track 52 có chỗ trống. Đợt 48 thêm phụ đề `sub` theo Tapescript (`work/subs.json`: Track 41,
  43, 52, 53, 54) và dựng lại hai video Listening của mỗi unit.
- **Bài nghe không có file** (Track 48–51, 55, 56): đọc lại đúng Tapescript — Jerry `am_liam`, Mai `af_bella` cho người nói,
  Emma cho giám khảo; bài nói Exam practice dùng giọng giảng viên `bf_isabella` để không lẫn với Emma.
- **Hình trong sách** ở mọi video: ảnh, sơ đồ (Listening 1 chia ba hình cho chữ đủ to), bài đọc và bài luận viết tay cắt dải
  120–150 điểm PDF, nhận xét của giám khảo cắt từ Answer key, sơ đồ tư duy Exam practice. Toạ độ dòng chữ đo bằng hàng điểm
  ảnh có mực; chữ màu đỏ (trang Mensa) đo theo kênh màu.
- **Độ dài**: video dưới 5 phút thì thêm phần luyện gắn với bài (Writing 1: thêm một ý cho mỗi cột).
- **Lỗi đã gặp**: cảnh `blanks` có `image` mà hình là dải rộng (bốn tranh sieve, khung Vocabulary C, Errors, Key vocabulary
  của Reading 3) thì hình bên trái chỉ cao ~60 px, không đọc được, còn chữ của danh sách nhỏ đi — dùng cảnh `figure` cả bề
  ngang để làm bài, cảnh đáp án thì không đặt hình. Cảnh `mcq` năm câu xếp năm cột làm cụt phương án — dùng `blanks` với
  phương án trong ngoặc. Khung cắt sơ đồ sát mép làm cụt nhãn (PARIETAL LOBES): đo lại mép bằng lưới phóng to rồi nới
  khung. Chép câu đề đúng nguyên văn: soát lại bằng ảnh trang phóng to trước khi dựng.

### 8.2 Unit 6 · Place (sách in tr. 74–85, trang PDF 75–86): cách đã làm (đợt 51)

Người học: "tiếp tục video cho ielts 5 book unit tiếp theo, xong rồi push main luôn". 11 video theo khuôn Unit 5 (mục 8.1),
đưa lên `main` từng phần (bảng độ phủ ở mục 3c, lịch sử ở mục 4):

| Phần (`activity`) | Trang in | Video | Đáp án / nghe | Trạng thái |
|---|---|---|---|---|
| Speaking & Vocabulary (`U06-speaking-vocab`) | 74–75 | `U06-speaking-1` (Vocabulary 1, Grammar check, Speaking 1), `U06-speaking-2` (Vocabulary 2, Grammar check, Pronunciation check, Speaking 2) | Track 59, 60 không có file → đọc lại; suy ra từ Tapescript | đã lên `main` |
| Listening (`U06-listening`) | 76–77 | `U06-listening-1` (Listening 1–2, Track 61–65), `U06-listening-2` (Listening 3, Track 66; Key vocabulary) | Answer key Listening 3A; Listening 1–2 theo Tapescript và bản đồ | đã lên `main` |
| Reading (`U06-reading`) | 78–80 | `U06-reading-1` (Reading 1–2: Barcelona, Venice), `U06-reading-2` (Reading 3: Dubai) | Answer key Reading 3C (câu 1–11); Reading 1–2 suy ra từ bài | đã lên `main` |
| Writing (`U06-writing`) | 81–82 | `U06-writing-1` (Writing 1), `U06-writing-2` (Writing 2: bố cục bài luận) | Answer key không có — suy ra; 2A, 2C theo bài luận 2B | đã lên `main` |
| Consolidation (`U06-consolidation`) | 83 | `U06-consolidation` | Track 67–68 không có file → đọc lại; suy ra | đã lên `main` |
| Exam practice (`U06-exam-practice`) | 84–85 | `U06-exam-listening-1` (câu 1–12, Track 69), `U06-exam-listening-2` (câu 13–20, Track 70) | Track 69–70 không có file → đọc lại; suy ra theo Tapescript | đã lên `main` |

Cách đã làm ở đợt 51:
- **Bài nghe có file** (U06-L1A = Track 61, ba đoạn trích 4:13; L1B, L1C, L1D, L2A = Track 62–65 chỉ là lời dẫn "[Play track
  61 again]"; U06-L3A = Track 66, 5:21): chép lời bằng `transcribe ../books/ielts_target_5_0 U06-L1A U06-L3A`, soát từng
  câu với Tapescript vào `work/subs.json`, ghi `sub` bằng `subs <kịch bản> --write`. Track 61 phát theo đoạn, mỗi đoạn một
  lần cho bài A và bài B / C / D của nó (thay vì phát cả track bốn lần); bài 2A phát lại phần Leo chỉ đường. Track 66 chia
  hai phần cho hai nhóm câu; lời dẫn câu 5–10 nằm ở cuối file nên phát trước phần hai, như trong phòng thi.
- **Bài nghe không có file** (Track 59, 60, 67–70): các giọng đọc lại đúng Tapescript, lời luôn hiện. Track 59 có bốn người
  nói (giọng ở mục 4) — slide mở đầu bảy người nói dùng thẻ dọc gọn (mục 7).
- **Bản đồ và hình nhiều chữ**: bản đồ cắt riêng khỏi câu hỏi để chữ cái trên bản đồ đủ to (Listening 1B, 3A câu 5–10), câu
  hỏi để ở cảnh `blanks` / `match` bên cạnh; dải chữ dưới ảnh (Tunbridge Wells, Ronda) cắt thành hình riêng. Nhãn trên bản đồ
  chỉ hiện ở cảnh đáp án.
- **Khung lời dưới video**: ba câu dài ở hai video Speaking bị cắt "…" (phát hiện khi xem khung hình bản dựng) → `check` nay
  báo ⚠ (mục 7), các câu đã tách đôi, dựng lại.
- **Sách không khớp, video nói rõ**: bản đồ 1A vẽ mũi tên của Gulay chỉ Bodrum, còn trong Track 59 Gulay nói quê ở Fethiye;
  bài nghe Listening 1 chỉ nói Eastbourne và Hastings ở phía đông Brighton (Eastbourne gần hơn → f, Hastings → a).
- **Bài đọc dài**: bài đọc cắt thành dải theo đoạn (Barcelona, Dubai) hoặc theo cột (Venice), Mai đọc, khung đỏ đi theo đoạn
  đang đọc; bài 3A (chỉ đọc câu chủ đề) khung đỏ từng câu chủ đề, rồi đọc cả bài ở 3C. Đáp án câu 1–5 và câu 6–11 hiện cùng
  lúc theo nhóm, đọc lại kèm câu bằng chứng trong bài.
- **Bài luận mẫu 2B** (Writing 2): Tom đọc, chỗ trống hiện "___" và giọng đọc bỏ qua; đáp án 2C hiện sau rồi đọc lại từng
  đoạn với câu chủ đề đã điền.
- **Answer key in sai một chữ**: câu 11 Reading 3C in "low custom duties", bài đọc viết "Low customs duties" — video dùng chữ
  trong bài và nói rõ (chép đúng chữ trong bài).
- **Consolidation và Exam practice không có trong Answer key**: đáp án suy ra theo Tapescript (tr. 290–292), ghi ở đầu kịch
  bản. Ba dòng Tapescript của Track 69 và hai dòng của Track 70 OCR bỏ sót — chép lại từ ảnh trang trước khi viết lời đọc.
- **Bài nghe có chỗ không khớp, video giữ nguyên lời và nói rõ**: Track 67 học viên nói thủ đô Thổ Nhĩ Kỳ là Istanbul (là
  Ankara); Track 69 có câu "the kitchen is to the right of the back of the house" không khớp bản vẽ — đáp án câu 12 dựa vào
  manh mối rõ ("out of the dining room and to the left").
- **Bài thi Nghe hai phần**: câu 1–12 (Track 69) và 13–20 (Track 70) mỗi phần một video; bản đồ và bản vẽ ngôi nhà cắt riêng
  khỏi câu hỏi cho chữ đủ to, câu 9–12 dùng cảnh `blanks` có `image` với khung theo phòng (`items: &rooms` / `*rooms`).
- **Hồ sơ nhân vật**: chi tiết mới ở mục 9.4 (Emma thăm Jack ở London, Mai ở Huế, Tom muốn về Đà Lạt).

### 8.3 Unit 7 · Movement (sách in tr. 86–97, trang PDF 87–98): cách đã làm (đợt 52)

Người học: "tiếp tục xong rồi push luôn" (làm tiếp video Unit 7 sau Unit 6). 11 video theo khuôn Unit 6 (mục 8.2), đưa lên
`main` từng phần (bảng độ phủ ở mục 3d, lịch sử ở mục 4):

| Phần (`activity`) | Trang in | Video | Đáp án / nghe | Trạng thái |
|---|---|---|---|---|
| Speaking & Vocabulary (`U07-speaking-vocab`) | 86–87 | `U07-speaking-1` (Vocabulary 1, Speaking 1, Grammar check, Pronunciation check), `U07-speaking-2` (Vocabulary 2, Speaking 2–3) | Track 73–75 không có file → đọc lại; suy ra theo Tapescript | đã lên `main` |
| Listening (`U07-listening`) | 88–89 | `U07-listening-1` (Listening 1–2, Track 76–77), `U07-listening-2` (Listening 3, Track 78–79) | Answer key Listening 1D, 3C (câu 3 in sai) | đã lên `main` |
| Reading (`U07-reading`) | 90–92 | `U07-reading-1` (Reading 1: bài báo AGV), `U07-reading-2` (Reading 2: Heathrow; Key vocabulary) | Answer key Reading 2D; còn lại suy ra từ bài | đã lên `main` |
| Writing (`U07-writing`) | 93–94 | `U07-writing-1` (Writing 1: thư phàn nàn, từ nối), `U07-writing-2` (Grammar check: which / who, so / such; Writing 2: nối câu) | Suy ra | đã lên `main` |
| Consolidation (`U07-consolidation`) | 95 | `U07-consolidation` | Suy ra | đã lên `main` |
| Exam practice (`U07-exam-practice`) | 96–97 | `U07-exam-reading-1` (bài A, câu 1–5), `U07-exam-reading-2` (câu 6–15) | Suy ra từ bài đọc | đã lên `main` |

Cách đã làm ở đợt 52:
- **Bài nghe có file** (U07-L1C = Track 76: lời dẫn, 3 giây lặng, bài nói về car club; U07-L1D = Track 77 chỉ là lời dẫn
  "[Play track 76 again]"; U07-L3A = Track 78; U07-L3C = Track 79 chỉ là lời dẫn): chép lời bằng `transcribe
  ../books/ielts_target_5_0 U07-L1C U07-L1D U07-L3A U07-L3C`, soát với Tapescript (tr. 293) vào `work/subs.json`, ghi `sub`
  bằng `subs <kịch bản> --write`. Lời dẫn và bài nói phát thành hai dòng `track` (`start` / `end`) để bỏ khoảng lặng 3 giây giữa
  hai phần. Listening 3C nghe lại theo hai đoạn khớp hai phần bản tóm tắt, mỗi đoạn một hình.
- **Bài nghe không có file** (Track 73–75): Emma đọc Track 73; năm người nói A–E đọc Track 74 và 75 (giọng ở mục 4), hình
  tròn ghi chữ A–E (`badge`, mục 7). Speaking 3C hiện Tapescript Track 75 (khung đỏ theo các câu đơn giản của Exam tip).
- **Sách không khớp, video nói rõ**: Answer key in câu 3 Listening 3C "allowed to", nhưng bản tóm tắt "which other drivers are
  ___ to use" và bài nói "which no other driver is allowed to use" → "not allowed" (video hiện trang Answer key có khung đỏ).
  Speaking 1B và Vocabulary 2A có hơn một đáp án đúng (sách ghi rõ ở 1B) — video nêu các đáp án hợp lý.
- **Bài báo dày chữ** (AGV, Heathrow): cắt hai dải theo đoạn, Mai đọc, khung đỏ theo đoạn, không dán nhãn (mục 7); đáp án hiện
  ở cảnh `blanks`, rồi từng nhóm câu bằng chứng ở dải riêng có khung đỏ theo câu. Reading 2C đọc lướt: khung đỏ ở câu đầu từng
  đoạn; chú thích transport secretary / shadow transport secretary đọc cùng đoạn cuối.
- **Khung đỏ theo câu** đo bằng OCR thay vì đọc lưới (mục 7).
- **Bức thư mẫu Writing 1C** cắt hai dải theo nhóm câu (1–7, 8–12), khung đỏ ở từng cặp từ nối, Mai đọc lại cả thư với từ đã
  chọn. Ghi chú 1B ghi "left 21.45" mà thư ghi "21.52" — video đọc đúng chữ in ở mỗi chỗ; dòng "NOT" của Grammar check in
  thiếu ", which was delayed" — video nói rõ câu sai là "a flight, which was delayed" (có dấu phẩy).
- **Exam practice chỉ có phần Đọc** (15 câu): video 1 đọc cả trang web theo năm dải (mỗi dải một đoạn và bức ảnh bên cạnh), bài
  A và câu 1–5; video 2 câu 6–15 (người học mở sách tr. 96–97 để đọc lại). Mỗi câu một dải bằng chứng (một đoạn) có khung đỏ
  theo câu. Bài A sách thiếu ảnh máy bay — ảnh 1 và 3 đều là ga tàu: video nói rõ B là ảnh 1 hoặc 3, đoạn A lấy ảnh còn lại.
- **Answer key không có** Writing, Consolidation, Exam practice: đáp án suy ra (theo Grammar check, bài đọc), ghi ở đầu kịch bản.
- **Chữ cái A** đọc như mạo từ: phát hiện ở bản dựng đầu `U07-reading-1` ("A G V") — sửa `say`, thêm luật cho `phonemes`
  (mục 7), soát lại cả 11 kịch bản.
- **Hồ sơ nhân vật**: soát chéo các video trước khi dựng (Tom đi xe máy tới trường, Mai đạp xe đi dạy — hai câu trái hồ sơ ở
  kịch bản Writing 2 và Consolidation đã sửa trước khi dựng); chi tiết mới ở mục 9.4.

### 8.4 Unit 8 · Time (sách in tr. 98–109, trang PDF 99–110): cách đã làm (đợt 53)

Người học: "tiếp tục unit 8". 11 video theo khuôn Unit 7 (mục 8.3), đưa lên `main` từng phần (bảng độ phủ ở mục 3e, lịch sử ở
mục 4):

| Phần (`activity`) | Trang in | Video | Đáp án / nghe | Trạng thái |
|---|---|---|---|---|
| Speaking & Vocabulary (`U08-speaking-vocab`) | 98–99 | `U08-speaking-1` (Speaking 1, Vocabulary 1–2, Grammar check, Watch out, Pronunciation check), `U08-speaking-2` (Speaking 2–3) | Track 81–83 không có file → đọc lại; suy ra | đã lên `main` |
| Listening (`U08-listening`) | 100–101 | `U08-listening-1` (Listening 1, Track 84), `U08-listening-2` (Listening 2, Key vocabulary, Track 85–86) | Answer key Listening 2A; 1C theo Tapescript | đã lên `main` |
| Reading (`U08-reading`) | 102–104 | `U08-reading-1` (Reading 1–2: Time Travel, hai bản tóm tắt), `U08-reading-2` (Reading 3: Retirement Opportunities) | Answer key Reading 3B; còn lại suy ra | đã lên `main` |
| Writing (`U08-writing`) | 105–106 | `U08-writing-1` (A–D: đề, câu trang trọng), `U08-writing-2` (E–H: thư mẫu, cụm từ, chính tả) | Suy ra từ thư mẫu | đã lên `main` |
| Consolidation (`U08-consolidation`) | 107 | `U08-consolidation` (Track 87–88 đọc lại) | Suy ra | đã lên `main` |
| Exam practice (`U08-exam-practice`) | 108–109 | `U08-exam-writing-1` (A–C: đề, ý), `U08-exam-writing-2` (D: viết thư) | Thư mẫu ở Answer key tr. 269 | đã lên `main` |

Cách đã làm ở đợt 53:
- **Bài nghe có file**: U08-L1C (Track 84), U08-L2A (Track 85), U08-L2pro (Track 86) — chép lời bằng `transcribe
  ../books/ielts_target_5_0 U08-L1C U08-L2pro` (lệnh nhận track đầu và track cuối), soát với Tapescript (tr. 294–295) vào
  `work/subs.json`, ghi `sub` bằng `subs --write`. Lời dẫn và bài nói cách nhau 3,1–3,3 giây nên phát thành hai dòng
  `track`. Listening 1C cắt bài nói ở chỗ nghỉ giữa bốn hàng của bảng, khung đỏ đi theo hàng đang nói — đúng Exam tip
  "follow the squares on the table"; Listening 2A luyện như thi nên không có khung chỉ hàng. Track 86 để hơn 3 giây lặng
  sau mỗi cụm cho người học nhắc lại → phát từng cụm, rồi cảnh luyện nói theo.
- **Bài nghe không có file**: Track 81 (Emma đọc), Track 82–83 (Speaking 3B–C) và Track 87–88 (Consolidation C–D): giám
  khảo và bốn học viên đọc lại đúng Tapescript, giữ nguyên lỗi ngữ pháp của học viên vì bài 3C nói câu trả lời tốt không
  cần đúng ngữ pháp hoàn toàn; sau đó mới sửa bốn lỗi (cảnh `errors`). Track 87 nhỏ dần rồi tắt: đọc tới chỗ Tapescript
  dừng.
- **Speaking 3B không có đáp án** (học viên nào trả lời đúng câu hỏi): suy ra Y, N, N, Y theo Exam tip ngay trên bài —
  người 2 nói lạc sang giải trí bằng công nghệ (chưa hiểu câu hỏi), người 3 nói như bài học sẵn; video nói rõ là đáp án
  gợi ý, kèm lý do.
- **Sách không khớp, video nói rõ**: Listening 2A câu 11 Answer key ghi incident, bài nói "every event in the world is
  recorded" → event cũng đúng; đề Reading 2A ghi tóm tắt "the first two paragraphs" mà câu cuối lấy ý ở đoạn cuối; lịch ở
  Writing A in "13.00 AM"; Writing E bảo kiểm tra "Exercise C" mà thư có đủ câu của bài D; thư mẫu Exam practice mở "Dear
  Sir" mà kết "Yours sincerely".
- **Bức thư**: cắt ba dải theo đoạn, khung đỏ theo câu (câu gãy dòng → khung nhiều đoạn), Tom đọc, sau mỗi đoạn Emma nói
  đoạn đó làm việc gì.
- **Exam practice chỉ có phần Viết**: video 1 đọc đề, chọn lý do theo tranh, trả lời bảy câu hỏi (Tom đóng vai Martin của
  thư mẫu, Mai làm sinh viên trong tranh c); video 2 người học tự viết rồi xem thư mẫu của sách và thư viết từ ghi chú của
  Mai (155 từ), so hai thư, tự soát. Đây là vai đóng theo Exam tip "invent information", không phải hồ sơ nhân vật.
- **Dựng**: hai hàng đợi song song (mục 7); test Unit 7–8 dùng chung một hàm soát (`_check_ielts_unit_videos`).

### 8.5 Unit 9 · Money (sách in tr. 110–121, trang PDF 111–122): cách đã làm (đợt 54)

Người học: "tiếp tục unit 9, xong tới đâu push main tới đó". 12 video theo khuôn Unit 8 (mục 8.4), đưa lên `main` từng phần
(bảng độ phủ ở mục 3f, lịch sử ở mục 4):

| Phần (`activity`) | Trang in | Video | Đáp án / nghe | Trạng thái |
|---|---|---|---|---|
| Speaking & Vocabulary (`U09-speaking-vocab`) | 110–111 | `U09-speaking-1` (Vocabulary 1, Speaking 1–2, Grammar check, Pronunciation check), `U09-speaking-2` (Vocabulary 2, Speaking 3) | Track 90, 91 không có file → đọc lại; suy ra | đã lên `main` |
| Listening (`U09-listening`) | 112–113 | `U09-listening-1` (Listening 1, Track 92–94), `U09-listening-2` (2A, Track 95), `U09-listening-3` (2B–D, Track 96, Key vocabulary) | Answer key Listening 2B; còn lại theo Tapescript | đã lên `main` |
| Reading (`U09-reading`) | 114–116 | `U09-reading-1` (Reading 1: từ thay thế), `U09-reading-2` (Reading 2: How to Save Money, Key vocabulary) | Answer key Reading 2C; còn lại suy ra | đã lên `main` |
| Writing (`U09-writing`) | 117–118 | `U09-writing-1` (đề, bài viết dở, mười nhận xét), `U09-writing-2` (bài viết tốt, cụm nêu ý kiến) | Suy ra | đã lên `main` |
| Consolidation (`U09-consolidation`) | 119 | `U09-consolidation` (Track 97 đọc lại) | Suy ra | đã lên `main` |
| Exam practice (`U09-exam-practice`) | 120–121 | `U09-exam-listening-1` (A, Track 98), `U09-exam-listening-2` (B, Track 99) | Không có trong Answer key: suy ra theo Tapescript | đã lên `main` |

Cách đã làm ở đợt 54:
- **Thẻ đề in nghiêng (tr. 111)**: khung đỏ thẳng ôm cả dòng chữ nghiêng thì đè lên dòng trên và dòng dưới → chỉ khoanh
  cụm từ đầu dòng ("why you", "what a fairer"), xem lại bằng khung hình cỡ thật trước khi dựng.
- **Bài nghe có file**: U09-L1B (Track 92), L1C và L1E (Track 93, 94 — chỉ có lời dẫn, sách ghi "[Play track 92 again]"
  nên video phát lại Track 92), L2A (Track 95), L2B (Track 96); phụ đề soát với Tapescript (tr. 295–296) vào
  `work/subs.json`. Bốn đoạn của Track 92, 95 cách nhau 3,0–3,4 giây lặng nên mỗi đoạn một dòng `track`.
- **Listening 2 chia hai video**: gộp lại dài hơn 16 phút (video dài nhất từ trước là 14 phút) → `U09-listening-2` là bài
  2A (Track 95), `U09-listening-3` là bài 2B–D và Key vocabulary (Track 96). Cuộc khảo sát phát thành hai nửa để bảng câu
  hỏi 1–4 và 5–9 đủ lớn; lời dẫn câu 5–9 nằm ở cuối băng, video phát trước nửa sau.
- **Sách không khớp, video nói rõ**: thẻ A Speaking 3 ghi "why you think it is underpaid" (phải là overpaid); Listening 2D
  câu 4 in thừa chữ ("I already I knew").
- **Từ thay thế (Reading 1)**: mỗi từ tô vàng một cảnh khung đỏ hai chỗ — từ đó và cụm từ nó thay — sau khi người học tự
  làm.
- **Hai bài viết mẫu** (165 và 252 từ, đếm bằng script): bài thứ nhất dở có chủ ý (giọng gay gắt, dạng rút gọn, lỗi "films
  stars", "If there wasn't any teachers") — giọng đọc giữ nguyên lỗi, sau đó mới tìm ví dụ cho từng nhận xét; bài thứ hai
  đọc theo đoạn, khung đỏ theo câu. Ảnh cầu thủ ở tr. 117 chỉ tả chung, không nêu tên người trong ảnh.
- **Exam practice: Listening không có file và không có Answer key**: các giọng đọc lại Track 98, 99 đúng Tapescript. Sách
  phát mỗi track hai lần; video chia hai phần theo nhóm câu, sau đó người nói đọc lại từng câu có đáp án rồi mới giải
  thích.

### 8.6 Unit 10 · Feelings (sách in tr. 122–133, trang PDF 123–134): cách đã làm (đợt 55)

Người học: "tiếp tục" (sau báo cáo Unit 9) — làm sang Unit 10, unit cuối của Section 2. 13 video theo khuôn Unit 9 (mục 8.5), đưa lên
`main` từng phần (bảng độ phủ ở mục 3g, lịch sử ở mục 4):

| Phần (`activity`) | Trang in | Video | Đáp án / nghe | Trạng thái |
|---|---|---|---|---|
| Speaking & Vocabulary (`U10-speaking-vocab`) | 122–123 | `U10-speaking-1` (Speaking 1, Vocabulary 1, Grammar check, Pronunciation check), `U10-speaking-2` (Speaking 2A–C, Vocabulary 2, Watch out), `U10-speaking-3` (Phần 2: Speaking 2D–E, Exam tip) | Track 101–104 không có file → đọc lại; suy ra | đã lên `main` |
| Listening (`U10-listening`) | 124–125 | `U10-listening-1` (Listening 1, Track 106–107), `U10-listening-2` (Listening 2, Track 107 nghe lại), `U10-listening-3` (Listening 3, Track 109–110, Key vocabulary) | Answer key Listening 3B; còn lại theo Tapescript | đã lên `main` |
| Reading (`U10-reading`) | 126–128 | `U10-reading-1` (Reading 1–2: Life Can Be Stressful), `U10-reading-2` (Reading 3: Happy People Do More Work!, Key vocabulary) | Answer key Reading 3C; còn lại suy ra | đã lên `main` |
| Writing (`U10-writing`) | 129–130 | `U10-writing-1` (Writing 1, đề và ý của Writing 2), `U10-writing-2` (lá thư mẫu, từ nối) | Suy ra | đã lên `main` |
| Consolidation (`U10-consolidation`) | 131 | `U10-consolidation` (Track 111–114 đọc lại) | Theo Tapescript; còn lại suy ra | đã lên `main` |
| Exam practice (`U10-exam-practice`) | 132–133 | `U10-exam-reading-1` (A, câu 1–6), `U10-exam-reading-2` (câu 7–12) | Không có trong Answer key: suy ra từ bài đọc | đã lên `main` |

Cách đã làm ở đợt 55:
- **Mười một tranh nhỏ (tr. 122)**: bản nháp đầu đặt dải tranh cạnh đáp án thì tranh quá bé → một cảnh `blanks` hiện đủ 11
  đáp án, rồi cảnh `figure` cả chiều rộng, mỗi tranh có `label` tên cảm xúc lúc Tom và Mai đọc Track 101. Nhãn che số thứ
  tự của tranh nên ghi luôn số trong nhãn ("3 · disappointed").
- **Bài nghe có file**: U10-L1B (Track 106), L1D (Track 107), L2A và L3B (Track 108, 110 — chỉ có lời dẫn, sách ghi "Play
  track … again" nên video phát lại Track 107, 109), L3A (Track 109); phụ đề soát với Tapescript (tr. 300–302) vào
  `work/subs.json`. Lời dẫn và nội dung cách nhau 2,8–3,4 giây lặng nên tách dòng `track`.
- **Track 107 dài gần 5 phút, nghe hai lần**: lần đầu phát trọn chương trình (Listening 1D), lần hai (Listening 2A) phát
  theo từng nỗi sợ và bỏ câu xã giao của người dẫn; khung đỏ chỉ ở câu hỏi đang nghe, không để lộ đáp án.
- **Đáp án có hai cách hiểu, video nói rõ**: Listening 3B câu 2 key cho A (đoạn 1: tránh lên đỉnh tòa nhà cao), nhưng đoạn
  3 cũng có "stay away from museums" (bảo tàng là nơi công cộng) — Emma giải thích vì sao viết C cũng hiểu được.
- **Sách in thiếu chữ (tr. 126)**: câu chủ đề đoạn 4 in "There is lot of stress in people's personal relationships" —
  video đọc câu đúng ("a lot of") và Emma nói rõ sách in thiếu.
- **Dùng câu chủ đề trước khi đọc**: hai video Reading đọc riêng các câu chủ đề, vẽ bố cục bài rồi mới đọc bài; đáp án nào
  cũng nói rõ nằm ở đoạn mấy. Đoạn chữ nhỏ cắt theo từng nhóm đoạn cho chữ đủ to.
- **Lá thư in nghiêng (tr. 130)**: khung đỏ đo theo độ dốc của từng dòng (dòng chữ cao dần về bên phải khoảng 2 điểm); cắt
  hai dải để chữ đủ to; đáp án chỉ hiện ở cảnh `blanks`, sau đó cảnh `letter` đọc lại cả thư đã điền.
- **Từ sai chính tả (Vocabulary A)**: màn hình giữ chữ sai như sách, giọng đọc phát âm từ đúng (`say`) để người học nghe
  rồi sửa; đáp án hiện cả mười từ một lần.
- **Exam practice không có Answer key (tr. 132–133)**: đáp án suy ra từ bài đọc, video nói rõ. Câu 2 và 5 (T) bài không
  viết đúng chữ đó — dòng tiếng Việt ghi rõ suy ra từ đâu; câu 11 nhận cả "think clearly".
- **Mép khung đỏ**: xem khung hình nhỏ dễ bỏ sót khung lệch vài chữ cái. Từ hai video Writing, trước khi dựng vẽ mọi khung
  của kịch bản lên vùng cắt của trang (phóng to) để soát mép chữ; hai khung lệch đã sửa và dựng lại: `U10-reading-2` (dính
  chữ "So" của câu sau) và `U10-speaking-3` (Exam tip).
- **Câu trả lời của Tom và Mai phải mở**: cảnh `qa` ở `U10-listening-3`, `U10-reading-1`, `U10-reading-2` thiếu `reveal`
  nên hình vẫn ghi "Think: how would you answer?" lúc hai bạn trả lời (lời có ở khung dưới, câu trả lời trên hình thì
  không). Đã sửa, dựng lại cùng phần Writing; `check` và test nay chặn lỗi này (mục 7).

### 8.7 Unit 11 · Health (sách in tr. 138–149, trang PDF 139–150): cách đã làm (đợt 56)

Người học: "Làm Unit 11". 13 video theo khuôn Unit 10 (mục 8.6), đưa lên `main` từng phần (bảng độ phủ ở mục 3h, lịch sử ở mục 4):

| Phần (`activity`) | Trang in | Video | Đáp án / nghe | Trạng thái |
|---|---|---|---|---|
| Speaking & Vocabulary (`U11-speaking-vocab`) | 138–139 | `U11-speaking-1` (Vocabulary 1, Speaking 1), `U11-speaking-2` (Vocabulary 2, Pronunciation check, Speaking 2), `U11-speaking-3` (Vocabulary 3, Speaking 3, Grammar check) | Track 120 không có file → đọc lại; suy ra | đã lên `main` |
| Listening (`U11-listening`) | 140–141 | `U11-listening-1` (Listening 1, Track 121, Question-type tip), `U11-listening-2` (Listening 2, Track 122, Key vocabulary) | Answer key Listening 2A; còn lại theo Tapescript | đã lên `main` |
| Reading (`U11-reading`) | 142–144 | `U11-reading-1` (Reading 1–2: Fitness club), `U11-reading-2` (Reading 3: FEELGOOD, Key vocabulary) | Answer key Reading 3C; còn lại suy ra | đã lên `main` |
| Writing (`U11-writing`) | 145–146 | `U11-writing-1` (Writing 1), `U11-writing-2` (Writing 2, Exam tip) | Suy ra | đã lên `main` |
| Consolidation (`U11-consolidation`) | 147 | `U11-consolidation-1` (Speaking, Track 123–124 đọc lại), `U11-consolidation-2` (Vocabulary, Errors) | Theo Tapescript; còn lại suy ra | đã lên `main` |
| Exam practice (`U11-exam-practice`) | 148–149 | `U11-exam-writing-1` (A–D: đề, ý, dàn ý), `U11-exam-writing-2` (E–F: mở bài, viết bài, bài mẫu) | Answer key Writing F (tr. 271); còn lại suy ra | đã lên `main` |

Cách đã làm ở đợt 56:
- **Câu "không hẳn" thì nói rõ (tr. 138)**: frozen food xếp U theo ý của sách, video thêm rằng rau đông lạnh vẫn tốt.
- **Tên một từ dài tràn thẻ người nói**: "Recording" (Track 120) là tên một từ nên trước đây không được thu chữ;
  `slides.fit` nay thu cả từ đơn dài hơn bề ngang, test `test_title_slide_shrinks_a_long_name` có thêm ca này.
- **Sơ đồ (flow chart) có mũi tên**: cắt từng dải vừa đủ một câu hỏi và hai cột bên cạnh, khung đỏ theo mũi tên YES / NO;
  bài nghe tách dòng `track` theo từng ô của sơ đồ nên khung đỏ luôn ở ô đang nghe, đáp án chỉ hiện ở cảnh sau. Nội dung y
  khoa chỉ lấy từ sách.
- **Track 122 dừng giữa câu** ("you must ask yourself if you feel …") — đúng như Tapescript, vì sách chỉ in phần đầu của
  sơ đồ; video nói rõ.
- **Quảng cáo in nghiêng 3 độ (tr. 143)**: thêm tùy chọn `image.rotate` (độ, theo chiều kim đồng hồ): xoay cả trang quanh
  tâm trang cho dòng chữ nằm ngang, `clip` và `box` tính trên trang đã xoay, nên khung đỏ là hình chữ nhật thẳng (trước
  đây phải nới khung theo độ dốc: lá thư Unit 10). Đo góc bằng độ lệch của hai đầu một dòng chữ dài. Thẻ đề tr. 147
  nghiêng 2 độ, làm giống vậy.
- **Sách hỏi "Who is the woman in the picture?" nhưng tranh vẽ một người đàn ông** đứng trên cân — video nói rõ và trả lời
  theo tranh.
- **Bài luận dài**: đọc theo hai dải cho chữ đủ to, khung đỏ từng câu; cảnh cả bài chỉ dùng để chỉ bốn đoạn và năm danh từ
  tô vàng.
- **Đối chiếu hồ sơ nhân vật trước khi dựng**: gom mọi câu Tom, Mai, Emma nói về mình (câu trả lời của cảnh `qa`, câu có
  my, I have, I usually …) rồi so với mục 9.4. Đợt này bắt được Tom "I walk to university" trong khi Tom đi xe máy tới
  trường (`U07-speaking-1`), chỉ đi bộ tới quán cà phê → "I walk to work"; `U11-speaking-1` dựng lại.
- **Câu nói trong cảnh `letter` mà không phải chữ trong thư nay có phụ đề**: xem trước `U11-consolidation-1` mới thấy Emma
  dẫn "Now listen to Tom's talk …" mà trên hình chỉ có bài nói, góc trang còn ghi "Emma is reading" — sửa công cụ trước
  khi dựng các video có cảnh này (mục 7).
- **Track 123–124 không có file**: giám khảo và một sinh viên đọc lại đúng Tapescript, kể cả "um", "err", trong lúc câu
  hỏi vẫn trên hình; hai lần nói đặt cạnh nhau ở cảnh `compare` để thấy các cụm mở ý.
- **Vocabulary B in sẵn hai từ đúng** (headache, attitude) dù đề bảo sửa cả sáu — Tom phát hiện, Emma xác nhận chỉ bốn từ
  sai.
- **Luyện "nhìn câu sai, nói câu đúng"**: một dòng vừa đọc đáp án câu 1 vừa gọi "Number two" thì khung đỏ nhảy sang câu 2
  khi đáp án câu 1 còn đang đọc → tách hai dòng: đáp án giữ khung ở câu đang nói, Emma gọi số thì khung mới sang câu sau
  (kèm `pause` cho người học nói).
- **Bài mẫu của sách chỉ 205 từ, không có ví dụ và ý kiến cuối bài** dù đề yêu cầu — video nói rõ, thêm đoạn của Mai cho
  đủ 250 từ. Số từ đếm bằng máy; Exam tip ghi mở bài phần Writing "70 words", đếm được 67.

### 8.8 Unit 12 · Nature (sách in tr. 150–161, trang PDF 151–162): cách đã làm (đợt 57)

Người học: "Làm Unit 12". 18 video theo khuôn Unit 11 (mục 8.7), đưa lên `main` từng phần (bảng độ phủ ở mục 3i, lịch sử ở mục 4):

| Phần (`activity`) | Trang in | Video | Đáp án / nghe | Trạng thái |
|---|---|---|---|---|
| Speaking & Vocabulary (`U12-speaking-vocab`) | 150–151 | `U12-speaking-1` (Vocabulary 1, 2A), `U12-speaking-2` (Grammar check, Watch out!, Vocabulary 2B, Speaking 1), `U12-speaking-3` (Speaking 2–3, Exam tip, Pronunciation check) | Track 126, 127 không có file → đọc lại; suy ra | đã lên `main` |
| Listening (`U12-listening`) | 152–153 | `U12-listening-1` (Listening 1–2, Track 128–131), `U12-listening-2` (Listening 3, 4A, Track 132, Exam tip), `U12-listening-3` (4B Extract 1–2), `U12-listening-4` (4B Extract 3–4, 4C–D, Key vocabulary) | Answer key 4B; còn lại suy ra từ lời nghe | đã lên `main` |
| Reading (`U12-reading`) | 154–156 | `U12-reading-1` (Reading 1, 2A), `U12-reading-2` (2B–C, 3A, Exam tip), `U12-reading-3` (3B–E, Key vocabulary) | Answer key Reading 3; còn lại suy ra | đã lên `main` |
| Writing (`U12-writing`) | 157–158 | `U12-writing-1` (Writing 1, 2A), `U12-writing-2` (2B–C, Track 134 đọc lại), `U12-writing-3` (Writing 3, bài mẫu) | Answer key bài mẫu 3D; còn lại suy ra | đã lên `main` |
| Consolidation (`U12-consolidation`) | 159 | `U12-consolidation-1` (Speaking, Track 135 đọc lại), `U12-consolidation-2` (Vocabulary, Errors) | Theo Tapescript; còn lại suy ra | đã lên `main` |
| Exam practice (`U12-exam-practice`) | 160–161 | `U12-exam-listening-1` (câu 1–10, Track 136), `-2` (câu 11–16, Track 137), `-3` (câu 17–24, Track 138, Exam tip) | Ba track không có file → đọc lại; Answer key không có → theo Tapescript | đã lên `main` |

Cách đã làm ở đợt 57:
- **Danh sách nối có số 10**: ở cảnh `match`, "10." đè lên chữ của mục → `slides.match_col` tính bề ngang của số dài nhất
  rồi mới đặt chữ, test `test_match_leaves_room_for_two_digit_numbers`.
- **Một bài dùng cả câu lẫn ảnh thì tách hai cảnh**: mười câu của bài 2A phóng to trước, rồi mới tới cả bài kèm dòng
  "Pause the video"; đáp án ghép ảnh nằm trong hình tròn đỏ cạnh dải ảnh (`match`).
- **Sách in thiếu chữ thì đọc đủ**: Tapescript Track 126 thiếu "do" ("so you different things in the winter?"), Exam tip
  tr. 155 thiếu "used" — video đọc câu đủ và ghi ở đầu kịch bản.
- **Track chỉ có lời hướng dẫn**: Track 129, 131 (bài 1C, 2C) chỉ đọc lại đề, nên video phát lời hướng dẫn rồi nghe lại
  Track 128, 130.
- **Phụ đề không được dài hơn đoạn phát lại**: một dòng gộp hai câu mà video chỉ phát lại câu đầu thì chữ hiện ra không có
  tiếng (ba dòng ở `U12-listening-1`, `-4`) → tách dòng trong `work/subs.json` ở chỗ nghỉ rồi `subs --write --refresh` mọi
  kịch bản dùng track đó; test so số từ với bản chép lời.
- **Track 132 dài năm phút, bốn đoạn**: phát trọn ở `U12-listening-2`, rồi `U12-listening-3` và `-4` mỗi video nghe lại
  hai đoạn để làm bài 4B; khoảng lặng gần 3 giây giữa các đoạn được cắt ra.
- **Phụ đề của tiêu đề (`heading_vi`) không được lộ đáp án**: bản nháp ghi "bản tin dự báo — trang trọng" ngay trên cảnh
  làm bài → chỉ ghi câu hỏi.
- **`mcq` phải khai `options` là danh sách**: khai kiểu `{a: …}` thì trên hình chỉ còn chữ a, b, c.
- **Ba bài đọc đan xen (tr. 154–155)**: mỗi đoạn trích là một dải riêng, khung đỏ theo từng câu đang đọc; câu nối hai dòng
  thì hai khung.
- **Hai ảnh cỡ lớn trước, câu hỏi sau**: mỗi ảnh sư tử một cảnh `figure`, rồi `bullets` có ảnh nhỏ bên trái và ba câu hỏi
  bên phải.
- **Track 134 có năm giọng**: cô giáo và bốn sinh viên, hình tròn ghi TE, 1, 2, 3, 4 (`badge`); hai cảnh nghe giữ nguyên
  chín câu trên hình, khung đỏ chỉ vùng câu đang nghe, không chỉ đúng câu vì khi đó là lộ đáp án.
- **Khung đỏ phải bật từ câu đầu của cảnh**: hình hiện cả chín câu mà phần đang nghe chỉ là câu 6–9 thì dòng đầu cảnh cần
  `focus: 0`; thiếu dòng này khung chỉ hiện ở câu cuối (thấy khi xem khung hình, đã dựng lại). Khung vùng lớn chừa lề trái
  để không đè số câu.
- **Cụm chữ lặp lại trên trang**: Exam tip tr. 152 có hai câu cùng mở đầu "The speaker(s) will sometimes use"; khung đỏ
  tìm theo chữ lấy câu đầu tiên nên khoanh lẫn hai câu → ghi tọa độ tay, rồi soát các khung chồng nhau trong từng cảnh.
- **Khoảng lặng trước `track`**: đoạn băng có sẵn một quãng lặng ở đầu, cộng `pause: 1.5` của câu "Pause the video" thành
  3,06 giây → câu cuối trước một `track` như vậy để `pause: 1.1`.
- **Nhãn 11–16 ở cảnh `pairs`** cũng dính vào chữ → `slides.pairs_col`, kiểm cùng test với `match_col`. Bốn người trong
  gia đình dùng bốn giọng Anh có cao độ khác nhau để nghe ra ai đang nói.
- **Gắn nhãn sơ đồ**: cảnh `match` đặt sơ đồ bên trái, tám từ A–H bên phải (đáp án là số trên sơ đồ, gạch ngang là từ
  thừa) để nhìn cả bài trên một hình. Khi đọc lại thì khoanh cả phần núi: khung đỏ quanh riêng con số chìm vào vòng tròn
  đỏ của sách.

### 8.9 Unit 13 · Construction (sách in tr. 162–173, trang PDF 163–174): cách đã làm (đợt 58)

Người học: "tiếp tục" (trả lời câu hỏi "Bạn muốn tôi làm tiếp Unit 13 · Construction không?"). 17 video theo khuôn Unit 12 (mục 8.8),
đưa lên `main` từng phần (bảng độ phủ ở mục 3j, lịch sử ở mục 4):

| Phần (`activity`) | Trang in | Video | Đáp án / nghe | Trạng thái |
|---|---|---|---|---|
| Speaking & Vocabulary (`U13-speaking-vocab`) | 162–163 | `U13-speaking-1` (Vocabulary 1), `U13-speaking-2` (Speaking 1, Grammar check, Exam tip), `U13-speaking-3` (Vocabulary 2), `U13-speaking-4` (Speaking 2, Pronunciation check) | Track 140–142 không có file → đọc lại; suy ra | đã lên `main` |
| Listening (`U13-listening`) | 164–165 | `U13-listening-1` (Listening 1, hai thẻ đề), `U13-listening-2` (Listening 2, Track 143, Exam tip), `U13-listening-3` (Listening 3, Track 144, Key vocabulary) | Answer key 3B; còn lại suy ra từ lời nghe | đã lên `main` |
| Reading (`U13-reading`) | 166–168 | `U13-reading-1` (Reading 1–2, hai Exam tip), `U13-reading-2` (3A, 3B câu 1–7), `U13-reading-3` (3B câu 8–17, 3C–D) | Answer key Reading 3B; còn lại suy ra | đã lên `main` |
| Writing (`U13-writing`) | 169–170 | `U13-writing-1` (Writing 1, Track 145 đọc lại), `U13-writing-2` (Writing 2), `U13-writing-3` (Writing 3, sửa thư) | Answer key Writing 3; còn lại suy ra | đã lên `main` |
| Consolidation (`U13-consolidation`) | 171 | `U13-consolidation-1` (Speaking, bốn thẻ đề), `U13-consolidation-2` (Vocabulary, Errors) | Suy ra | đã lên `main` |
| Exam practice (`U13-exam-practice`) | 172–173 | `U13-exam-reading-1` (bài đọc, câu 1–4), `U13-exam-reading-2` (câu 5–16, Exam tip) | Answer key không có → suy ra từ bài đọc | đã lên `main` |

Cách đã làm ở đợt 58:
- **Khung đỏ trên hình thu nhỏ**: hình cao (cả bài 1A, mười hai câu hỏi) bị thu lại nên nét khung dày hơn chữ và đè lên
  chữ → nới khung 3–4 điểm, hoặc cắt riêng phần câu hỏi cho to (`U13-speaking-1`, `-3`).
- **Đáp án chỉ thẳng vào tranh**: cảnh `blanks` có `image`, mỗi mục một `box`: đọc tới tên ai thì khung đỏ hiện quanh nhà
  của người đó.
- **"Tập đọc ba câu" thì ba câu phải có trên hình**: khung Pronunciation check chỉ ghi "sentences 1, 3 and 4" → thêm cảnh
  `bullets` hiện đủ ba câu, dấu | là chỗ ngắt; mỗi câu tách hai dòng thoại, nghỉ 0,25 giây sau từ nối.
- **Thẻ đề nghiêng hai hướng**: thẻ A `rotate: 3`, thẻ B `rotate: -2`; góc đo bằng cách xoay thử từng 0,1 độ, góc nào các
  hàng chữ tách rõ nhất thì lấy. Bài nói mẫu dùng `bullets` có thẻ đề bên trái và ghi chú bên phải, khung đỏ chạy theo
  từng ý của thẻ.
- **Khung theo câu trên trang ghi chú viết tay**: một dòng có hai câu thì cắt khung ở chỗ chuyển câu, câu qua dòng thì hai
  khung; phụ đề "dome … and the four towers" tách đôi để câu 3 phát lại đúng nửa đầu.
- **Bài đọc một trang, bảy đoạn**: cảnh đọc lướt dùng `bullets` (cả bài thu nhỏ bên trái, vài chữ đầu mỗi đoạn bên phải,
  khung đỏ theo đoạn), rồi mỗi đoạn một dải `figure` lớn, khung đỏ theo từng câu; dòng OCR bỏ sót thì đo lại đoạn mực của
  dòng đó thay vì ước lượng.
- **Câu "Pause the video" ở đúng hình**: bài chọn năm ý cần cả bài đọc lẫn tám ý mà hai trang không vừa một hình → một
  cảnh hiện lại đoạn E, F để đọc, cảnh sau hiện tám ý để chọn, mỗi cảnh một lần tạm dừng.
- **Track đọc lại nghe trên khung ghi chú**: hình bài 1D chỉ có một câu đề nên năm giọng của Track 145 đọc trên cảnh
  `blanks` (mỗi người một chỗ trống), nghe đủ năm người mới hiện đáp án.
- **Sửa thư bằng chính Answer key**: mỗi đoạn ba cảnh — việc cần làm, đoạn còn lỗi (tr. 170), đoạn đã sửa (tr. 272) với
  khung đỏ ở mọi chỗ sửa rồi tới từng loại lỗi (chấm, phẩy, chữ hoa, chính tả); chữ viết tay nên tọa độ đo trên ảnh có
  lưới.
- **Bốn thẻ đề nghiêng bốn góc** (3, −4, −1, 2 độ): hình toàn trang để chọn thẻ, mỗi thẻ một cảnh xoay riêng.
- **Bài thi in nghiêng 2 độ**: mọi dải của bài đọc dùng `rotate: 2`, khung đỏ tính trên trang đã xoay; tên Nhật (Chichibu,
  Kamitakamori) giọng đọc sẵn đúng, viết cách đọc thành từng âm lại nghe rời rạc.
- **Khung từ và bài tóm tắt trên cùng một hình** khi làm câu 10–16; từ đứng đầu câu có đáp án viết hoa (Tools) như đề yêu
  cầu.

### 8.10 Unit 14 · Technology (sách in tr. 174–185, trang PDF 175–186): cách đã làm (đợt 59)

Người học: "Làm Unit 14". 19 video theo khuôn Unit 13 (mục 8.9), đưa lên `main` từng phần (bảng độ phủ ở mục 3k, lịch sử ở mục 4).
Trang 185 chỉ có dòng kẻ để viết bài thi:

| Phần (`activity`) | Trang in | Video | Đáp án / nghe | Trạng thái |
|---|---|---|---|---|
| Speaking & Vocabulary (`U14-speaking-vocab`) | 174–175 | `U14-speaking-1` (Vocabulary 1, Speaking 1A–B), `U14-speaking-2` (Grammar check, Watch out!, Pronunciation check), `U14-speaking-3` (Vocabulary 2), `U14-speaking-4` (Speaking 2) | Track 147–149 không có file → đọc lại; suy ra | đã lên `main` |
| Listening (`U14-listening`) | 176–177 | `U14-listening-1` (1A–C), `U14-listening-2` (1D–E, Track 150–151), `U14-listening-3` (2A câu 1–11, Track 152), `U14-listening-4` (câu 12–20, 2B–C) | Answer key 2A; còn lại suy ra từ Tapescript | đã lên `main` |
| Reading (`U14-reading`) | 178–180 | `U14-reading-1` (Reading 1–2, Exam tip), `U14-reading-2` (3A), `U14-reading-3` (3B), `U14-reading-4` (3C–D, Key vocabulary) | Answer key 3A, 3B; còn lại suy ra | đã lên `main` |
| Writing (`U14-writing`) | 181–182 | `U14-writing-1` (Writing 1), `U14-writing-2` (2A–C, Exam tip), `U14-writing-3` (2D–E) | Answer key 2C; còn lại suy ra | đã lên `main` |
| Consolidation (`U14-consolidation`) | 183 | `U14-consolidation-1` (Speaking, hai thẻ đề), `U14-consolidation-2` (Vocabulary, Errors) | Suy ra | đã lên `main` |
| Exam practice (`U14-exam-practice`) | 184–185 | `U14-exam-writing-1` (A–E), `U14-exam-writing-2` (F, bài mẫu) | Bài mẫu trong Answer key tr. 273 | đã lên `main` |

Cách đã làm ở đợt 59:
- **Cảnh `match` nhiều mục**: mười ba đồ vật thì mỗi hàng chỉ cao 30 điểm ảnh, hình tròn cũ (36) đè lên hàng dưới →
  `match_fit` thu hình tròn và chữ theo hàng khi có hơn mười mục; tới mười mục giữ cỡ cũ. Số tranh có hai chữ số vẫn vừa
  hình tròn.
- **Dưới 5 phút thì thêm bài, không kéo dài lời**: bản đầu của Vocabulary 2 chỉ 4:20 → thêm sáu câu "một ngày của Mai"
  dùng lại năm động từ và cặp affect – effect.
- **Người nói không nói "I'm from …"**: đáp án 1D suy ra từ manh mối (a man from my country, it was here, ourselves) →
  phát lại đúng bốn câu đó sau khi hiện đáp án. Sách ghi "Play track 150 again" cho bài 1E nên phát lại mỗi người một câu
  khác, để ý giọng.
- **Đáp án in trái với đề**: câu 10 yêu cầu "one word only" mà Answer key ghi "projected image" → video hiện đúng đáp án
  của sách, nói rõ chỗ lệch và khuyên thi thật chỉ viết image. Bài chọn năm trong tám ý dùng cảnh `match` với dấu tích /
  dấu chéo (`check` không còn báo thiếu phông cho đáp án của `match`).
- **Đoạn phát lại phải trọn câu**: test so phụ đề với giờ từng từ bắt được một đoạn dừng giữa câu trong khi phụ đề hiện cả
  câu → kéo tới hết câu rồi dựng lại; từ nay chạy bước soát này ngay lúc soát kịch bản, trước khi dựng.
- **Đề và hình chọn trên cùng một hình** (tóm tắt câu 17–19 và ba ảnh câu 20); ảnh đúng được giải thích ở cảnh riêng với
  khung đỏ quanh từng ảnh.
- **Bài thông tin theo mục**: làm đúng sáu bước đã chia ở `U14-reading-1`; mỗi mục A–E một dải, mục C nằm cuối cột trái và
  đầu cột phải nên ở cảnh đọc lướt `box` có hai khung; dòng OCR bỏ sót thì đo lại đoạn mực của dòng đó.
- **Bài hai cột thì mỗi cột một dải**: hiện cả trang thì chữ quá nhỏ, khung "từ … tới …" tràn sang cột bên cạnh. Câu vắt
  qua hai cột tách thành hai dòng thoại ở hai cảnh; câu làm chứng cũng cắt riêng từng đoạn.
- **Từ vựng "in context" không có đáp án trong sách** → sau khi hiện đáp án, chỉ lại đúng chỗ sáu cụm từ nằm trong hai bài
  đọc.
- **Đếm từ bằng chương trình, không ước lượng**: bài viết trong sách có 198 từ (cần 250), bài đủ 285 từ, bài mẫu phần
  luyện thi 269 từ — con số ghi thẳng vào kịch bản.
- **Bài viết trước và sau khi thêm**: Tom đọc câu cũ, Mai đọc câu mới, khung đỏ trên bản đủ ở Answer key tr. 272–273.
  Trang có sáu chỗ trống thu nhỏ quá khó đọc nên phần làm bài dùng cảnh `pairs` ghi mấy chữ đứng ngay trước từng chỗ
  trống.
- **Hai thẻ đề nghiêng hai hướng** (3 và −2 độ), làm như Unit 13; món đồ trong bài nói mẫu nối tiếp chuyện cái quạt ồn ở
  `U14-speaking-1`.
- **Cảnh `errors` từ năm câu trở lên không còn chỗ cho dòng lý do** (`note` chỉ hiện khi có tới bốn câu) → người nói đọc
  luôn lý do từng câu.
- **Bài mẫu chỉ hiện sau khi viết**: cảnh "Pause the video, start your clock, and write" có đủ đề bài, đứng trước mọi cảnh
  trích bài mẫu; mỗi đoạn của bài mẫu một dải Answer key và một câu nói đoạn đó làm việc gì.

### 8.11 Unit 15 · Society (sách in tr. 186–199, trang PDF 187–200): cách đã làm (đợt 60)

Người học: "tiếp tục" (sau Unit 14). Unit cuối của phần General Training, dài mười bốn trang vì phần luyện thi có cả Nghe, Đọc, Viết: 28 video
theo khuôn Unit 14 (mục 8.10), đưa lên `main` từng phần (bảng độ phủ ở mục 3l, lịch sử ở mục 4). Trang 199 chỉ có dòng kẻ để viết bài thi:

| Phần (`activity`) | Trang in | Video | Đáp án / nghe | Trạng thái |
|---|---|---|---|---|
| Speaking & Vocabulary (`U15-speaking-vocab`) | 186–187 | `U15-speaking-1` (Vocabulary 1), `U15-speaking-2` (Speaking 1), `U15-speaking-3` (Vocabulary 2A–B), `U15-speaking-4` (2C, Grammar check, Speaking 2), `U15-speaking-5` (Pronunciation check, Speaking 3) | Track 155, 156 không có file → đọc lại; suy ra | đã lên `main` |
| Listening (`U15-listening`) | 188–189 | `U15-listening-1` (1A–B, trọn Track 157), `U15-listening-2` (2A, Exam tip), `U15-listening-3` (2B–C), `U15-listening-4` (3A câu 1–8), `U15-listening-5` (câu 9–10, 3B–D) | Answer key 3A; còn lại suy ra từ Tapescript | đã lên `main` |
| Reading (`U15-reading`) | 190–192 | `U15-reading-1` (Reading 1), `U15-reading-2` (Reading 2, Exam tip), `U15-reading-3` (3A câu 1–6), `U15-reading-4` (câu 7–12, 3B–C), `U15-reading-5` (Key vocabulary, Grammar check) | Answer key 3A; còn lại suy ra | đã lên `main` |
| Writing (`U15-writing`) | 193–194 | `U15-writing-1` (1A–B), `U15-writing-2` (1C–D, Writing 2), `U15-writing-3` (3A–B câu 1–4), `U15-writing-4` (câu 5–10, 3C–D) | Thư mẫu trong Answer key tr. 273; còn lại suy ra | đã lên `main` |
| Consolidation (`U15-consolidation`) | 195 | `U15-consolidation-1` (Speaking A), `U15-consolidation-2` (Speaking B–C, hai thẻ đề), `U15-consolidation-3` (Vocabulary, Errors) | Suy ra | đã lên `main` |
| Exam practice (`U15-exam-practice`) | 196–199 | `U15-exam-listening-1` (câu 1–5), `U15-exam-listening-2` (câu 6–10), `U15-exam-reading-1` (câu 1–6), `U15-exam-reading-2` (câu 7–10), `U15-exam-writing-1` (A–C), `U15-exam-writing-2` (D, bài mẫu) | Track 160 không có file → đọc lại; bài mẫu trong Answer key tr. 273–274; Nghe, Đọc suy ra | đã lên `main` |

Cách đã làm ở đợt 60:
- **Thử phiên âm trước khi viết `say`**: "abuse" (danh từ) Kokoro đã đọc đúng /əˈbjuːs/, viết `abyooss` lại thành sai; chữ
  cái F viết `F` (viết `Eff` thì bị đánh vần E-F-F).
- **Chủ đề nặng thì nói vừa phải**: tội phạm, ma túy, án tử hình là nội dung của sách — giảng từ và ngữ pháp, ý kiến của
  nhân vật ngắn và có "it depends", ví dụ đời thường nhẹ (đỗ xe, áo phông).
- **Quên từ thì giải thích**: hai thí sinh ở Track 156 do ba giọng khác đọc lại nguyên lời (cả "erm … you know"); sau đó
  người xem đoán sáu từ qua lời giải thích, rồi mới tự nói.
- **Track 158, 159 chỉ có lời đề**: Tapescript ghi "Play part 1 / part 2 of track 157 again" → phát lời đề từ file của nó
  rồi phát lại đúng đoạn của Track 157; mỗi video chỉ phát phần cần cho câu hỏi của mình.
- **Sách in trước khi có bài thi trên máy tính**: mười phút chép đáp án chỉ có ở bài thi trên giấy; video nói thêm thi
  trên máy gõ thẳng và có hai phút để soát.
- **Bài "chấm phiếu của một học viên" đứng trước cảnh đáp án**: người xem tự so và tìm lỗi trước, sau đó mới hiện đáp án
  đúng, nghe / đọc lại câu làm chứng rồi gọi tên từng lỗi.
- **Trang thông tin hai cột cắt thành tám dải** (mỗi mục một dải, mục dài thì hai) để chữ đủ to trên điện thoại; câu làm
  chứng dùng lại đúng dải đó. Dòng chữ đậm OCR cắt vụn thì đo lại khoảng cách từ bằng ngưỡng riêng.
- **"Chọn năm từ muốn nhớ" không có đáp án** → Tom và Mai mỗi người chọn năm cụm, khung đỏ đúng chỗ trong bài và một câu
  về đời mình; thêm tám từ nữa để người xem chọn.
- **Đề nói một đằng, sách in một nẻo**: bài 3A bảo có câu sai chính tả nhưng hai mươi hai câu in trong sách không sai chữ
  nào → Emma nói rõ, không bịa lỗi.
- **Chọn mười trong hai mươi hai câu**: chia bốn nhóm theo đoạn thư, chọn trước, rồi đáp án theo thư mẫu, rồi vì sao từng
  câu còn lại không dùng (lạc đề, sai giọng, sai ngữ pháp) kèm cách viết tốt hơn.
- **Hai thẻ đề nghiêng hai hướng** xoay thẳng bằng `image.rotate` như Unit 13, 14.
- **Ô chữ**: mười từ, mỗi từ một khung đỏ theo ô (sáu từ hàng ngang, bốn từ hàng dọc); làm trước rồi hiện từng từ.
- **Track 160 không có file**: bốn giọng khác (mỗi cuộc gọi hai giọng) đọc lại hai cuộc gọi theo Tapescript tr. 312–313;
  câu hỏi đứng trên hình trong lúc nghe.
- **Bài đọc sáu đoạn, mười tiêu đề**: đọc tiêu đề trước, hai đoạn một cảnh, đọc trọn rồi mới nối; sau đáp án chỉ lại câu
  làm chứng và nói vì sao bốn tiêu đề kia thừa.
- **Bài mẫu dài (314 từ) nằm ở hai trang** (273 cột phải, 274 cột trái): năm đoạn, mỗi đoạn một dải và một câu nói đoạn đó
  làm việc gì; chỉ hiện sau cảnh "Pause the video and write".

## 9. Video luyện nói thêm — khuôn 4 video mỗi unit (Unit 1: đợt 14, Unit 2: đợt 24, Unit 3: đợt 25)

Người học yêu cầu mỗi unit có thêm video luyện nói, không theo trang sách: Tom và Emma hỏi đáp qua lại về chủ đề của
unit, rồi thi thử Speaking đủ ba phần. Unit 1–3 đã có. **Unit 4 trở đi làm tiếp theo mục này.**

### 9.1 Bộ video và chỗ trong app

- 4 video `<unit>-speaking-practice`, `-2`, `-3`, `-4`, gắn `activity: <unit>-speaking-vocab`. `lessons.json` xếp theo id
  nên thẻ unit hiện chúng ngay sau Speaking 1–2. Bấm vào thì mở phiên Speaking & Vocabulary.
- Mỗi video 6–10 phút, 6–8 chương. Đặt `subtitle: "Speaking practice n: <chủ đề> + mock test"` và
  `title_vi: "Luyện nói n/4 — …"`.
- **Không có `wait` / `echo`** (test chặn): người học tự tạm dừng. Cảnh `qa` hiện câu hỏi trước ("Think: how would you
  answer?") rồi mới mở câu trả lời — đó là chỗ để tạm dừng.

### 9.2 Khuôn từng video

| Video | Hỏi qua lại (`qa`, `ask` / `by` xen kẽ Tom – Emma) | Thi thử | Giám khảo |
|---|---|---|---|
| 1 | 2 chủ đề × 8 câu | Phần 1 (8 câu, mở bằng hỏi tên và giấy tờ), Phần 2 (thẻ đề `bullets` → ghi chú `bullets` → bài nói `letter`), Phần 3 (4 câu) | Emma hỏi, Tom thi |
| 2 | 2–3 chủ đề × 6–8 câu | Phần 1 (7 câu), Phần 2, Phần 3 (4 câu) | Đổi vai: Tom hỏi, Emma thi |
| 3 | 2–4 chủ đề | Phần 2 cùng một thẻ đề, hai bài nói (Tom rồi Emma); Phần 3 hỏi hai chiều (2 + 2 câu) | Cả hai |
| 4 | 2–3 chủ đề | Phần 2 (một người), Phần 3 hỏi hai chiều (2 + 2 câu), lời kết "quay lại video 1, trả lời lại mà không nhìn câu mẫu" | Cả hai |

Cảnh mở đầu (`title`) có 2–4 câu: đây là video thứ mấy trong 4, cách học (tạm dừng sau mỗi câu hỏi, tự trả lời, rồi
nghe và nói theo), hôm nay học gì, ai làm giám khảo. Video 1 thêm một câu nhắc trọng tâm ngữ pháp của unit. Chép phần
đầu (`speakers`, các cảnh thi thử, `letter` có `roles: {tom: candidate}`) từ `U02-speaking-practice*.yaml`.

### 9.3 Quy ước viết

- **Câu trả lời mẫu:** 2–3 câu, 25–40 từ (≤ 200 ký tự cho vừa thẻ). Theo công thức của Unit 2: trả lời + lý do + chi
  tiết. Dùng ngữ pháp, từ vựng của chính unit đó, ví dụ Unit 2: quá khứ đơn, had to, really enjoyed / keen on /
  preferred… to… / boring.
- **`phrases`:** 2–3 cụm đáng học, mỗi cụm ≤ 30 ký tự. **`vi`:** một dòng tóm nghĩa, khoảng ≤ 90 ký tự.
- **Phần 2:**
  - thẻ đề 4 dòng "You should say: …";
  - ghi chú 4 dòng từ khóa, mỗi ý một dòng, kèm dòng tiếng Việt;
  - bài nói 4 đoạn, mỗi ý của thẻ một đoạn, `note` ở lề, 120–140 từ (vừa một trang).
- **Phần 3:** câu hỏi chung hơn về chủ đề của Phần 2. Câu trả lời gồm ý kiến + lý do + ví dụ, dùng các cụm "It
  depends…", "In some ways…", "I don't think so, but…".
- **Lời giám khảo:** chép từ video có sẵn.
  - Phần 1: "Good morning. My name is … Can you tell me your full name, please?" → "Can I see your identification,
    please?" → "Now, in this first part, I'd like to ask you some questions about yourself."
  - Phần 2: "…talk about it for one to two minutes… one minute to think… make some notes if you wish".
  - Phần 3: "We've been talking about … Now I'd like to ask you some more general questions about this".
- **Đổi vai:** mỗi mục `qa` khai `ask` / `by` (kịch bản bị chặn nếu thẻ ghi sai người trả lời); cảnh thi thử khai `roles`.

### 9.4 Hồ sơ nhân vật — giữ khớp ở mọi video

Người học xem liền nhiều video, nên Tom và Emma phải nói khớp nhau. Hồ sơ chi tiết nằm ở đầu ba kịch bản:
`U01-speaking-practice.yaml` (gia đình, nơi ở, sở thích), `U02-speaking-practice.yaml` (thời đi học, việc học) và
`U03-speaking-practice.yaml` (công việc).

**Tom** — Trần Minh Tuấn, `say: Chan Min Twan`.
- Gia đình, nơi ở: sinh ở Hà Nội, lớn lên ở Đà Lạt. Đang học năm hai ngành kinh doanh ở TP. Hồ Chí Minh, thích môn
  Marketing; ở chung căn hộ nhỏ gần trường với hai bạn. Bố làm cho công ty cà phê, mẹ có cửa hàng hoa; chị gái là y tá ở
  Hà Nội, em trai 15 tuổi. Ông nội là thầy giáo Toán đã nghỉ hưu, sống cùng nhà.
- Bạn bè, sở thích: bạn thân Khoa quen từ tiểu học; chơi bóng rổ, xem phim khoa học viễn tưởng.
- Thời đi học: trường công lớn gần hồ ở Đà Lạt, đạp xe đi học, đồng phục sơ mi trắng quần xanh. Thích Hóa (thầy Nam),
  thấy Sử chán, Lý khó, cô dạy Toán nghiêm. Thi đại học năm 18 tuổi, ông kèm Toán.
- Học tập: học tiếng Anh từ 8 tuổi, khó nhất là nghe. Thi IELTS tháng 12, cần 5.5 để đi trao đổi ở Úc.
- Kỹ năng: đi xe máy (bố dạy), bơi kém, chỉ biết nấu mì và trứng, muốn học nấu ăn.
- Công việc (Unit 3):
  - từ tháng 9 làm thêm phục vụ ở quán cà phê gần trường, tối thứ Ba và thứ Năm 6–10 giờ, đi bộ 10 phút; quản lý (nữ)
    nghiêm nhưng công bằng;
  - hè vừa rồi thực tập 2 tháng ở bộ phận marketing một công ty cà phê ở Đà Lạt (phỏng vấn tháng 5, ba người phỏng vấn,
    có người hướng dẫn);
  - muốn làm trưởng phòng marketing cho công ty cà phê quốc tế, một ngày có thương hiệu cà phê Đà Lạt riêng;
  - hồi bé mơ làm kiến trúc sư vì thích vẽ; chú là phi công; điểm mạnh: chăm chỉ, giỏi giải quyết vấn đề, biết lắng nghe.

**Emma** — Emma Louise Clarke, người Anh.
- Gia đình, nơi ở: lớn lên ở thị trấn nhỏ ven biển; dạy tiếng Anh cho người lớn ở TP. Hồ Chí Minh đã ba năm. Có một
  anh trai (chơi guitar) và nhiều anh chị em họ. Ông đã mất (ông dạy Emma bơi năm 10 tuổi), bà còn; bố mẹ sắp nghỉ hưu.
- Sở thích: nấu ăn, đi bộ đường dài, đọc truyện trinh thám; muốn học guitar và tiếng Nhật.
- Thời đi học: trường nhỏ khoảng 400 học sinh, bạn thân Lucy (hàng xóm). Thích Anh văn và Mỹ thuật, kém Toán (phải thi
  lại năm 15 tuổi). Cô Green dạy Anh văn là lý do Emma đi dạy. Học tiếng Pháp 5 năm.
- Thi cử, đại học: A level Anh văn – Pháp – Sử (A, A, B), học Văn học Anh ở đại học.
- Kỹ năng: học lái xe năm 17 tuổi (thầy Hughes, trượt lần đầu); học tiếng Việt tuần hai buổi; đã học một lớp nấu món
  Việt.
- Công việc (Unit 3):
  - hồi đại học làm ở hiệu sách sáng thứ Bảy; việc tệ nhất là rửa bát trong bếp khách sạn một mùa hè (bỏ sau ba tuần);
    lương đầu tiên dùng để đi Tây Ban Nha với Lucy;
  - hồi bé mơ làm phi hành gia; ra trường làm văn phòng một năm (chán, lặp lại) rồi học khóa đào tạo giáo viên;
  - phỏng vấn trường hiện tại qua mạng khi còn ở Anh; trường có 12 giáo viên từ 5 nước; dạy khoảng 25 giờ một tuần;
  - anh trai Jack là kỹ sư âm thanh ở một nhà hát lớn tại London; một ngày muốn mở trường ngoại ngữ nhỏ có quán cà phê
    ở quê ven biển.

Đợt 25 sửa hai chỗ trong video Unit 3 cũ (làm trước khi có hồ sơ) cho khớp: `U03-speaking-2` bài A (bố làm cho công ty
cà phê, mẹ có cửa hàng hoa, chị là y tá ở Hà Nội — trước là kỹ sư, y tá, nhân viên ngân hàng) và `U03-speaking-1` bài
1D (sinh viên kinh doanh, muốn làm marketing — trước là kỹ sư).

Đợt 31 (video sách Unit 4) thêm: mẹ của Tom bỏ học năm 16 tuổi; hơn hai mươi năm trước bắt đầu bán hoa ở một sạp nhỏ
ngoài chợ Đà Lạt, nay cửa hàng có ba nhân viên và gửi hoa vào TP. Hồ Chí Minh (bài nói mẫu `U04-speaking-2`); Tom chuyển
vào TP. Hồ Chí Minh học đại học khoảng hai năm trước, tháng 8 (video A2 `U04-target`).

Đợt 51 (video sách Unit 6) thêm:
- Tom sống ở TP. Hồ Chí Minh khoảng hai năm, thích vì lúc nào cũng có việc để làm (quán cà phê, chợ, cửa hàng); một ngày muốn
  về lại Đà Lạt vì yên tĩnh, không khí trong lành (`U06-speaking-1`); bài nói Phần 2 về Đà Lạt — về quê dịp Tết và mùa hè
  (`U06-speaking-2`); chưa từng đến Barcelona, London, Venice (`U06-reading-1`); thấy đi lại bằng phương tiện công cộng ở
  TP. Hồ Chí Minh rất mệt, nhất là trời mưa, muốn ở lại thành phố sau khi tốt nghiệp vì nhiều việc, lương cao hơn
  (`U06-writing-1`); thành phố muốn đến nhất là Barcelona vì hồi bé mơ làm kiến trúc sư (`U06-consolidation`).
- Emma: hè năm ngoái sang London thăm anh trai Jack một tuần; thấy London quá đông, quá nhiều xe và rất đắt (`U06-speaking-2`).
- Mai (người học Việt Nam, giáo viên tiếng Anh ở Huế — file 08 mục 6.2): sống ở Huế cả đời; mùa thu mưa nhiều, sông có khi
  ngập; yêu những công trình cổ (`U06-speaking-1`); thích nơi yên tĩnh hơn thành phố lớn (`U06-consolidation`).

Đợt 52 (video sách Unit 7) thêm:
- Tom: ngày nào cũng đi xe máy (bố dạy), tới trường khoảng mười lăm phút, không có ô tô, thỉnh thoảng đi xe ôm; về Đà Lạt bằng
  xe khách dịp Tết và mùa hè (`U07-speaking-1`); từng đi thuyền ra đảo Phú Quốc với gia đình (ba tiếng, em trai say sóng);
  thấy xe buýt ở TP. Hồ Chí Minh đông, nhất là khi mưa (`U07-speaking-2`); tàu từ TP. Hồ Chí Minh ra Hà Nội mất hơn ba mươi
  tiếng (`U07-reading-1`).
- Mai: ngày nào cũng đạp xe đi dạy (trường gần), một hai lần một năm đi thuyền rồng trên sông Hương với khách (`U07-speaking-1`);
  hồi hộp lúc máy bay cất cánh nhưng vẫn đi máy bay khi đi nghỉ, đôi khi đi tàu hỏa thay máy bay (`U07-speaking-2`); hai ba lần
  một năm đi tàu từ Huế vào Đà Nẵng, đường ven biển gần đèo Hải Vân rất đẹp (`U07-reading-1`).
- Emma: học lái xe ở Anh nhưng không có ô tô ở Việt Nam (`U07-listening-1`); chuyến thăm Jack ở London bay đến sân bay
  Heathrow (`U07-reading-2`).
- Có lần xe khách về Đà Lạt của Tom trễ bốn tiếng, Tom ngủ gật ở bến xe; năm ngoái chuyến bay ra Hà Nội của Mai bị hoãn năm
  tiếng (`U07-writing-1`). Mai cuối tuần thường đi chợ, đôi khi đi xem phim, hiếm khi xem TV, đọc tiếng Anh ba bốn lần một tuần;
  Tom tối nào cũng xem điện thoại trước khi ngủ, mỗi tháng xem một phim khoa học viễn tưởng; ngày nào cũng đi xe máy (đi học,
  siêu thị, gặp bạn, rạp phim), luôn đeo khẩu trang vì khói bụi; Mai không thích đi máy bay (hồi hộp lúc cất cánh, hạ cánh),
  đi ngắn thì thích tàu hỏa
  (`U07-consolidation`). Xe máy của Tom là xe cũ, rẻ hơn nhiều (`U07-exam-reading-2`).

Đợt 53 (video sách Unit 8) thêm:
- Tom: học đại học được hai năm; buổi sáng chuẩn bị chỉ mười lăm phút rồi ăn sáng ở trường; xe khách TP. Hồ Chí Minh – Đà
  Lạt khoảng bảy tiếng, nghe nhạc, xem phim trên điện thoại cho hết giờ (`U08-speaking-2`); hồi đi học thấy Sử chán, nghe
  xong bài nói thì bắt đầu thích (`U08-listening-1`, `-2`); mê phim Back to the Future (`U08-reading-1`); ông nội làm vườn
  rau, tối chơi cờ như `U01-speaking-practice` (`U08-reading-2`); có lúc hoãn làm bài tập vì tối đi làm ở quán cà phê
  (`U08-writing-1`); dậy muộn thì vội, xem điện thoại quá nhiều (`U08-consolidation`).
- Mai: học bốn năm đại học ngành tiếng Anh ở Huế; dậy sớm, ăn sáng từ từ rồi đạp xe đi dạy; có lúc xem điện thoại cả
  tiếng, thấy phí thời gian nên chuyển sang đọc sách; Huế – Hà Nội một tiếng bay, khoảng mười ba tiếng tàu
  (`U08-speaking-2`); tàu vào Đà Nẵng khoảng ba tiếng, ngắm biển (`U08-speaking-1`); muốn thấy Huế hai trăm năm trước, hồi
  còn là kinh đô (`U08-reading-1`); trước kỳ thi chấm hơn một trăm bài một tuần (`U08-writing-1`); thích từ từ uống cà phê
  buổi sáng (`U08-consolidation`).
- Martin (Tom đóng) và sinh viên Sư phạm (Mai đóng) ở `U08-exam-writing-1`, `-2` là vai trong đề thi, không phải hồ sơ.

Đợt 54 (video sách Unit 9) thêm:
- Tom: quán cà phê trả lương theo giờ; thấy mua điện thoại mới mỗi năm là phí tiền, điện thoại cũ vẫn dùng tốt; nghe nhạc
  trên điện thoại; không thích đi mua quần áo; chưa bao giờ trả bằng séc; cuối tháng hay thiếu tiền như bạn bè
  (`U09-speaking-1`); tháng trước mua đôi giày bóng rổ giảm nửa giá (`U09-listening-1`); tiền thuê nhà là khoản chi lớn
  nhất (nhà gần trường nên khá đắt), sau đó là đồ ăn (`U09-listening-2`); trưa ăn ở căng tin trường 30.000 đồng; từng mua
  tai nghe đắt rồi ăn mì hai tuần (`U09-listening-3`); mở tài khoản ngân hàng đầu tiên hồi năm nhất đại học (quán cà phê
  trả lương vào đó) (`U09-reading-1`); ra khỏi phòng là tắt đèn, tắt quạt (ba bạn chung tiền điện) (`U09-reading-2`); hiếm
  khi mua DVD, xem phim trên mạng (`U09-consolidation`); ông nội (giáo viên toán) nghỉ hưu năm sáu mươi tuổi
  (`U09-exam-listening-1`).
- Mai: có người bạn cũ mở khách sạn ở Đà Nẵng; thích để dành hơn tiêu, nhưng sẵn lòng chi cho sách và cà phê ngon; trả mọi
  hóa đơn qua mạng; tuần nào cũng đi chợ, khá thích mua quần áo, rất thích mua sách (`U09-speaking-1`); học sinh làm bánh
  bán ở trường, gây quỹ mua sách cho một trường nhỏ trên núi (`U09-listening-1`); trả tiền bằng điện thoại, ở chợ dùng
  tiền mặt cho nhanh; mang bình nước đi làm nên không mua nước đóng chai (`U09-listening-2`); gửi tiết kiệm mỗi tháng
  phòng lúc khó khăn; chủ nhật tự thưởng một ly cà phê thật ngon (`U09-listening-3`); có hai tài khoản: một để dùng hằng
  ngày, một để tiết kiệm (`U09-reading-1`); trường in hai mặt giấy, gửi phần lớn thông báo cho phụ huynh qua e-mail
  (`U09-reading-2`); đi mua quần áo mà hay về nhà với một cuốn sách mới; thích trò chuyện với người bán ở chợ
  (`U09-consolidation`); không có ô tô, có chiếc xe đạp tốt; cuối tháng gửi tiền dư vào tài khoản tiết kiệm
  (`U09-exam-listening-1`).

Đợt 55 (video sách Unit 10) thêm:
- Tom: hay giấu cảm xúc nhưng chị gái luôn nhận ra; hôm sau có bài kiểm tra (`U10-speaking-1`); háo hức nhất dịp Tết về Đà
  Lạt; chán khi phải xếp hàng dài; cuối tuần trước hụt vé phim mới; lo thi cử và tiền cuối tháng (`U10-speaking-2`); tháng
  trước đội bóng rổ thắng trận chung kết giải các trường đại học (lần đầu dự giải, ghi điểm lúc còn mười giây, khoảng 300
  người xem) (`U10-speaking-3`); không sợ độ cao; bạn thân (Khoa) thì tránh nhà cao tầng (`U10-listening-3`); tuần sau có
  hai bài thi; hàng xóm ồn, hay mở tiệc đúng lúc ôn thi (`U10-reading-1`); pha được mười loại cà phê; sếp tin tưởng giao
  chìa khóa quán (`U10-reading-2`); hồi ở Đà Lạt ở chung phòng với em trai Bảo, em nghe nhạc suốt ngày; hay bất đồng với
  hai bạn cùng căn hộ về chuyện bếp; tức khi có người chạy xe máy trên vỉa hè (`U10-writing-1`); thấy thành phố ồn nhưng
  lúc nào cũng có việc để làm, nhớ sự yên tĩnh của Đà Lạt (`U10-consolidation`); bực khi kẹt xe dưới mưa; hít sâu và nghĩ
  tới món canh cá của mẹ (`U10-exam-reading-2`).
- Mai: khóc khi xem phim buồn và hay cười; thứ bảy không có lớp (`U10-speaking-1`); vui khi học sinh nói tiếng Anh ngoài
  giờ học, tự hào khi các em thi đỗ, giận khi có người vứt rác xuống sông; tháng trước bay ra Hà Nội, hồi hộp lúc cất cánh
  (`U10-speaking-2`); hai tuần trước một học sinh của lớp đầu tiên (năm năm trước) mang hoa tới thăm, nay học đại học và
  muốn làm giáo viên tiếng Anh (`U10-speaking-3`); hồi nhỏ rất sợ sấm, trốn dưới gầm giường; giờ khá thích nghe tiếng bão
  (`U10-listening-3`); có cả trăm bài kiểm tra phải chấm; đạp xe dọc sông để thư giãn (`U10-reading-1`); học sinh viết
  thiệp cảm ơn; quý đồng nghiệp (`U10-reading-2`); hồi bé ở chung phòng với chị gái, chị để đèn đọc sách trên giường;
  thích ngày chủ nhật một mình với cuốn sách (`U10-writing-1`); tuần trước kỳ thi rất vất vả nhưng vẫn yêu nghề
  (`U10-consolidation`); không hay giận; lớp ồn thì đếm tới mười, thường các em im trước khi đếm tới năm
  (`U10-exam-reading-2`).
- Emma: rất sợ nhện (`U10-consolidation`); giận khi người khác tới muộn mà không nhắn tin; đi bộ cho nguôi
  (`U10-exam-reading-2`).

Đợt 56 (video sách Unit 11) thêm:
- Tom: ăn nhiều đồ chiên với bạn bè; hồi nhỏ ngày nào cũng đạp xe trên các con dốc ở Đà Lạt (`U11-speaking-1`); bị ong đốt
  trong vườn của ông, bị điện giật nhẹ vì cái quạt cũ; gãy cổ tay năm 12 tuổi khi phóng xe đạp xuống dốc, kêu cứu rồi bố
  đưa đi bệnh viện (`U11-speaking-3`); gần nhà có phòng tập nhưng chơi bóng rổ với bạn ở công viên vì miễn phí; tối nào
  các cô trong phố cũng tập nhảy (`U11-reading-1`); huấn luyện viên bóng rổ rất biết động viên (`U11-reading-2`); quán cà
  phê nơi làm thêm cấm hút thuốc trong nhà mà tối nào cũng kín bàn (`U11-writing-1`); hôm gãy cổ tay đi cùng một người
  bạn, một con chó chạy ngang đường; giờ xuống dốc luôn đi chậm (`U11-consolidation-1`); muốn thử yoga cho đỡ đau lưng
  (`U11-consolidation-2`).
- Mai: thích một miếng bánh nhỏ với cà phê sau ngày dài; có người chú hút thuốc nhưng muốn bỏ (`U11-speaking-1`); dị ứng
  nhẹ với mèo (đau mắt khi cho mèo của chị ăn); mẹ bị huyết áp cao, tối nào cũng đi bộ và ăn bớt muối; đau đầu khi chấm
  quá nhiều bài (`U11-speaking-2`); khâu bốn mũi ở đầu gối năm 8 tuổi; tuần trước bỏng tay vì chảo nóng khi vừa nấu ăn vừa
  nói chuyện điện thoại (`U11-speaking-3`); từng đi lớp yoga một tháng rồi bỏ, giờ thích đạp xe (`U11-reading-1`); chú
  luôn ra ngoài hút thuốc (`U11-writing-1`); lúc bỏng tay đang nghe chị kể chuyện vui qua điện thoại
  (`U11-consolidation-1`); bà 85 tuổi sống cùng gia đình (`U11-exam-writing-1`); bà cần thuốc mỗi tháng
  (`U11-exam-writing-2`).
- Emma: dị ứng phấn hoa (hay fever) mỗi mùa xuân ở Anh, ở Việt Nam thì không; hay đau họng vì nói cả ngày
  (`U11-speaking-2`); bố mẹ có một con chó già "chỉ cắn giày" (`U11-speaking-3`); mẹ thăm một người bạn già ở viện dưỡng
  lão mỗi cuối tuần (`U11-exam-writing-1`).

Đợt 57 (video sách Unit 12) thêm:
- Tom: nhớ khí hậu mát của Đà Lạt khi thành phố nóng; mùa mưa (tháng 5 – 11) lúc nào cũng mang áo mưa (`U12-speaking-1`);
  chưa đi nước ngoài; một lần ra Hà Nội thăm chị vào tháng Một, trời lạnh và xám, phải mặc hai áo khoác
  (`U12-speaking-2`); nóng nhất từng gặp 38 độ ở TP. Hồ Chí Minh, lạnh nhất 10 độ ở Hà Nội; mùa mưa ít chơi bóng rổ hơn,
  nghỉ hè giúp mẹ ở tiệm hoa (`U12-speaking-3`); tháng trước quên áo mưa, ngồi học trong quần áo ướt (`U12-listening-1`);
  nếu đi Ai Cập thì đi mùa xuân, không thích 40 độ (`U12-listening-3`); thấy bài đọc khoa học khó, định mỗi tuần đọc một
  bài ngắn (`U12-reading-3`); năm ngoái đi sở thú cũ ở trung tâm TP. Hồ Chí Minh cùng một người bạn và con gái nhỏ của
  bạn, thấy thương mấy con hổ (`U12-writing-1`); hồi nhỏ không sợ sấm, còn chị gái thì luôn đóng cửa sổ
  (`U12-consolidation-2`); đi nghỉ thích lên núi vì thành phố nóng, không thích chỗ quá đông (`U12-exam-listening-2`).
- Mai: thích nhất mùa xuân ở Huế (hoa nở, có Tết); mưa mùa thu có khi kéo dài bốn, năm ngày (`U12-speaking-1`); Huế có
  ngày hè tới 39 độ, đêm mùa đông 12 độ, tháng Một hơi lạnh (`U12-speaking-3`); có lần đi Hội An mùa thu gặp lũ, đi ăn tối
  bằng thuyền (`U12-listening-3`); Huế không có sở thú, mới chỉ xem voi trên TV; không thích chuồng, thích vườn thú hoang
  dã hơn (`U12-writing-1`); bà kể hồi bà còn trẻ, mùa hè ở Huế mát hơn (`U12-consolidation-1`); sáng mùa đông ở Huế nhiều
  sương, gần như không thấy sông; năm ngoái một cơn bão lớn làm gãy nhiều cây trên phố (`U12-consolidation-2`); đi nghỉ
  lúc nào cũng thích biển (`U12-exam-listening-2`); Huế không có tuyết, mới thấy tuyết lở trong phim
  (`U12-exam-listening-3`).
- Emma: quê ven biển mùa đông ôn hòa, ít tuyết, thời tiết thay đổi luôn (`U12-speaking-1`); chuyến đi Tây Ban Nha nắng gần
  như mỗi ngày, có một tối bão, mất điện (`U12-speaking-2`); ở quê có đêm mùa đông xuống âm 5 độ (`U12-speaking-3`); hồi
  nhỏ đi xe qua một vườn thú hoang dã, mấy con khỉ ngồi lên xe (`U12-writing-3`).

Đợt 58 (video sách Unit 13) thêm:
- Tom: bố mẹ có nhà riêng một tầng (bungalow), vườn rộng ở Đà Lạt (`U13-speaking-1`); căn hộ thuê ở tầng bốn một chung cư
  nhỏ xây thập niên 1980, không có thang máy; ba phòng: phòng ngủ, bếp, phòng tắm, không có phòng khách
  (`U13-speaking-2`); hai sinh viên ở tầng trên, ngay trên phòng ngủ, tuần nào cũng mở tiệc; đối diện nhà có quán cà phê
  rẻ, trường ở ngay cuối đường (`U13-speaking-3`); gửi xe tuần hai lần ở một bãi giữ xe bê tông cũ gần chợ, xấu nhưng tiện
  (`U13-listening-1`); lúc dọn vào căn hộ thì tủ lạnh hỏng, chủ nhà sửa rất chậm (`U13-writing-1`); ông nội cùng hai người
  em xây ngôi nhà ở Đà Lạt năm 1985 (ba phòng ngủ, phòng khách, bếp, phòng tắm); thích tòa Bitexco nhất ở TP. Hồ Chí Minh
  (`U13-consolidation-1`).
- Mai: căn hộ nhỏ, phòng khách có hai cửa sổ lớn và ban công nhiều cây (đọc sách ở đó buổi tối), không có phòng ăn; chấm
  bài ở bàn bếp; chung cư có sân thượng nhìn ra sông Hương (`U13-speaking-2`); bà chủ nhà ở tầng dưới; bố mẹ và bà ở ngay
  góc phố; chợ bên kia đường, cách năm phút (`U13-speaking-3`); buổi chiều hay đạp xe tới chùa Thiên Mụ ngắm mặt trời lặn
  (`U13-listening-1`); từng đưa học sinh đi xem đập Hòa Bình (`U13-reading-1`); muốn khu phố có một công viên nhỏ cho trẻ
  con (`U13-consolidation-1`).
- Emma: bố mẹ ở nhà liền kề (terraced house) gần biển; bà ở một cottage trong làng nhỏ (`U13-speaking-1`); thuê căn hộ
  tầng tám, tòa nhà xây năm 2016 (`U13-speaking-2`); đi làm mất bốn mươi phút xe buýt, đọc sách trên xe
  (`U13-speaking-4`); từng xem hòa nhạc ở The O2 (mái vòm Thiên niên kỷ) với anh trai Jack (`U13-listening-3`); ở Anh từng
  thuê một phòng trong nhà ở chung ba năm; thuê căn hộ hiện tại qua một công ty cho thuê (`U13-writing-1`); hồi nhỏ đi
  York với bố mẹ, thích nhất nhà thờ York Minster (`U13-consolidation-1`).

Đợt 59 (video sách Unit 14) thêm:
- Tom: nhà không có điều hòa, chỉ có quạt rất ồn; dùng laptop mỗi ngày ở trường; ông nội vẫn nghe đĩa CD; quán cà phê nơi
  làm có máy rửa bát; chưa từng có ô tô; xem mọi thứ trên laptop (`U14-speaking-1`); hay quên từ "hole punch"; có chú
  thích chụp ảnh (`U14-speaking-2`); làm bài tập trên laptop ở quán cà phê lúc vắng; sếp quán hay nhắn tin lúc nửa đêm
  (`U14-speaking-3`); năm năm trước chưa có smartphone, giờ trả tiền bằng điện thoại (`U14-speaking-4`); một giáo viên ở
  trường đại học là người Úc (`U14-listening-1`); lần đầu làm thử bài đọc mất bốn mươi phút cho phần 1 (`U14-reading-1`);
  sếp quán cà phê từng tự sửa máy rửa bát, nước ngập khắp bếp (`U14-reading-2`); được 11 trên 15 điểm vì đọc từng chữ bài
  đầu (`U14-reading-4`); hồi mười tuổi chơi game máy tính cả buổi chiều, chị giấu con chuột (`U14-writing-1`); mẹ ngày
  trước giặt tay cho cả nhà, giờ có máy giặt nên có thêm giờ cho tiệm; chú là thợ chụp ảnh (`U14-writing-3`); vừa mua cái
  quạt mới có điều khiển từ xa, 600.000 đồng, êm hơn cái cũ (`U14-consolidation-1`); xem bóng đá trên laptop khoảng năm
  tiếng một tuần; bắt đầu chơi bóng rổ sau khi xem một trận lớn trên TV (`U14-exam-writing-1`).
- Mai: có tủ lạnh, máy giặt, điều hòa trong phòng ngủ, không có lò vi sóng; bà tối nào cũng xem TV, Mai thì gần như không
  (`U14-speaking-1`); có nồi cơm điện; ở lớp dùng máy chiếu cho xem phim tiếng Anh; đọc tin trên điện thoại lúc ăn sáng
  (`U14-speaking-3`); giao bài qua mạng, chat nhóm với phụ huynh (`U14-speaking-4`); bạn ở miền Nam không hiểu bà khi bà
  nói nhanh; xem phim Scotland phải bật phụ đề (`U14-listening-1`); được 15 trên 20 điểm bài nghe (`U14-listening-4`); mỗi
  sáng đọc một bài báo tiếng Anh có bấm giờ, từ mười phút còn bảy phút (`U14-reading-1`); từng gửi nhầm một e-mail đùa cho
  hiệu trưởng (`U14-reading-3`); được 12 trên 15 điểm, sai hai câu Not Given; vẫn viết thư mỗi năm cho giáo viên tiếng Anh
  cũ (`U14-reading-4`); học sinh làm dự án về cá heo bằng Internet (`U14-writing-1`); hồi nhỏ mẹ nấu cơm tối mất hai
  tiếng, giờ ba mươi phút (`U14-writing-3`); năm ngoái mua máy sấy tóc rẻ ở chợ, hai tuần sau bốc khói, mang trả và được
  đổi cái mới (`U14-consolidation-1`); chỉ xem TV khoảng một tiếng mỗi tuần, khi tới nhà bà (`U14-exam-writing-1`).
- Emma: có lò vi sóng; bố mẹ ở Anh có hệ thống sưởi trung tâm (`U14-speaking-1`); bà ngày xưa giặt tay, mất cả ngày mỗi
  tuần; gọi video cho bố mẹ mỗi Chủ nhật (`U14-speaking-3`); năm ngoái đi Đà Nẵng, điện thoại hết pin nên bị lạc
  (`U14-speaking-4`); nhà bà ngày xưa cứ thứ Hai là ngày giặt đồ (`U14-writing-3`); hồi nhỏ chỉ được xem TV nửa tiếng mỗi
  tối (`U14-exam-writing-1`).

Đợt 60 (video sách Unit 15) thêm:
- Tom: tháng trước có người gọi điện lừa lấy mật khẩu ngân hàng của ông nội, ông hỏi nhiều tới mức họ cúp máy
  (`U15-speaking-1`); hàng xóm tốt nghiệp năm ngoái vẫn đang tìm việc; còn hai năm nữa thì ra trường; một nửa bạn học cũ
  đã rời Đà Lạt (`U15-speaking-2`); ông nội có lần quên khóa cổng, mất hai dụng cụ làm vườn (`U15-speaking-3`); từng bị
  phạt tiền vì để xe máy trên vỉa hè (`U15-speaking-4`); cốp đựng túi luôn khóa vì sợ giật túi (`U15-speaking-5`); từng
  chép lệch một dòng trên phiếu nên sai liền năm câu (`U15-listening-2`); được 7 trên 10 điểm Listening 3
  (`U15-listening-5`); quản lý quán cà phê nghiêm nhưng không bao giờ quát (`U15-reading-1`); được 10 trên 12 điểm Reading
  3 (thiếu to, thiếu the) (`U15-reading-4`); giữ lại mọi tin nhắn của chủ nhà về cái tủ lạnh hỏng (`U15-reading-5`); gần
  căn hộ người ta sơn số điện thoại rao vặt lên tường (`U15-writing-1`); có bạn cùng lớp là người Cơ Ho ở vùng Đà Lạt
  (`U15-consolidation-1`); hàng xóm ở chung một phòng với ba người bạn vì không đủ tiền thuê riêng
  (`U15-consolidation-2`); phố của Tom gom rác mỗi tối, có con mèo hay xé túi rác (`U15-exam-listening-2`); một cậu bé ở
  phố của Tom từng lấy trộm xe đạp, phải dọn công viên cuối tuần ba tháng, nay làm ở tiệm sửa xe (`U15-exam-writing-1`).
- Mai: trường của Mai lo chuyện học sinh bắt nạt nhau (`U15-speaking-1`); đi chợ luôn đeo túi phía trước
  (`U15-speaking-2`); ở trường, học sinh bị phạt thì ở lại dọn lớp (`U15-speaking-4`); có bạn đi London về kể thành phố
  khá an toàn (`U15-speaking-5`); được 9 trên 10 điểm Listening 3 (chọn nhầm D) (`U15-listening-5`); có người bạn nghỉ
  việc vì sếp ngày nào cũng quát (`U15-reading-1`); từng viết hai đáp án cho một câu nên không được điểm
  (`U15-reading-2`); được 11 trên 12 điểm Reading 3 (chọn nhầm G) (`U15-reading-4`); tháng đầu đi dạy mất hết tự tin, giờ
  thì ổn (`U15-reading-5`); năm ngoái có người đập ghế dài bên bờ sông ở Huế (`U15-writing-1`); năm ngoái ký đơn kiến nghị
  xin thêm sách cho thư viện (`U15-consolidation-1`); cuối tuần có nhóm hát karaoke gần nhà tới mười một giờ đêm, bà không
  ngủ được; Mai nhắc thì họ đưa micro (`U15-consolidation-2`); bố của Mai cho rằng kẻ trộm chỉ dừng khi sợ tù
  (`U15-exam-writing-1`).
- Emma: sang London thấy người ngủ ở lối cửa hiệu; trong làng của bà nhiều người già sống một mình (`U15-speaking-2`); mê
  truyện trinh thám (đã có trong hồ sơ) (`U15-speaking-3`); hồi đại học cùng bạn phát súp nóng cho người vô gia cư
  (`U15-listening-1`).

Thêm chi tiết mới thì ghi vào đầu kịch bản video 1 của unit đó và cập nhật danh sách này.

Tom và Emma cũng dẫn các video *Oxford Word Skills Basic* (đợt 26). Chi tiết mới trong các video đó (số yêu thích,
sinh nhật, túi xách, cách học từ, đồng nghiệp của Emma…) ghi ở [file 09](09-oxford-word-skills-basic.md) mục 5.7; làm video
mới ở cả hai sách thì soát cả hai danh sách.

### 9.5 Chủ đề và thẻ đề đã dùng (tránh lặp)

| Unit | Hỏi qua lại | Thẻ đề Phần 2 | Phần 3 |
|---|---|---|---|
| 1 · Life | gia đình; nơi ở, quê nhà; tuổi thơ; thời gian rảnh; việc học, công việc; các giai đoạn cuộc đời; sinh nhật, lễ Tết; bạn bè; tương lai; sinh hoạt hằng ngày; tên gọi; ảnh | an older person in your family who you admire (Tom); a happy memory from your childhood (Emma); a family celebration that you enjoyed (Tom, Emma); a friend you have known for a long time (Tom) | sống cùng ông bà, người già; tuổi thơ xưa và nay; lễ hội; tình bạn |
| 2 · Learning | thời đi học; môn học, thầy cô; học ngoại ngữ; kỹ năng mới; thi cử; cách học, trí nhớ; đại học, khóa học; học với công nghệ | a teacher who helped you a lot (Tom); a useful skill that you learned (Emma); an important exam that you took (Tom, Emma); a course that you would like to take in the future (Tom) | thầy giỏi, lớp nhỏ, đồng phục; kỹ năng nên dạy ở trường; áp lực thi cử; học khi đã lớn, học online, học phí đại học |
| 3 · Work | việc làm thêm; công việc mơ ước; đồng nghiệp, sếp; xin việc, phỏng vấn; giờ làm, đi làm; làm việc ở nhà; kỹ năng, phẩm chất; nghề nghiệp ở Việt Nam và ở Anh | a part-time job you have or had (Tom); a person you know who has an interesting job (Emma); a job you would like to do in the future (Tom, Emma); a job interview that you had (Tom) | sinh viên làm thêm, lương hay đam mê, làm thêm giờ; điều làm nên việc thú vị, robot, đổi việc; công ty lớn hay nhỏ, tự kinh doanh, người trẻ đổi việc, nghề tương lai; giúp người mới, yêu nghề, làm ở nước ngoài, bạn bè làm chung |

### 9.6 Gợi ý cho unit sau

| Unit | Hỏi qua lại | Thẻ đề Phần 2 | Phần 3 |
|---|---|---|---|
| 4 · Achievements | mục tiêu, thành công; điều tự hào; người nổi tiếng; thi đấu, giải thưởng | an achievement you are proud of; a successful person you know; a goal you want to achieve | thành công là gì; tài năng hay chăm chỉ; nổi tiếng có tốt không |

Unit 4: đọc trang Speaking & Vocabulary (sách in tr. 46–47, mục 8) để lấy từ vựng, ngữ pháp của unit trước khi viết.
Chi tiết có sẵn để dùng: thực tập của Tom, IELTS 5.5 của Tom, trường ngoại ngữ Emma muốn mở. Unit 5 (Thoughts) trở đi
chưa có gợi ý: đọc trang sách của unit rồi chọn 6–8 chủ đề Phần 1 và 4 thẻ đề Phần 2 không trùng bảng 9.5.

### 9.7 Các bước

Đợt 24 mất khoảng 1 giờ 30 phút để dựng 4 video mới và dựng lại 5 video.

1. Viết 4 kịch bản theo 9.2–9.5 (chép từ `U02-speaking-practice*.yaml`).
2. Chạy `python -m lesson_video check …` rồi `python -m lesson_video phonemes …`; sửa ⚠ bằng `say`.
3. Tự soát thêm những gì lệnh không bắt được: mọi câu có "read" (mục 7), tên riêng, số, chữ cái.
4. Xem trước không tiếng vài khung hình (mục 5 bước 6): thẻ ghi chú, bài nói, câu trả lời dài nhất.
5. Dựng bằng Kokoro, mỗi lần một video (hàng đợi `flock`). Khi chưa có bộ nhớ tiếng, mỗi video mất khoảng 9–10 phút trên
   4 lõi.
6. Chạy `coverage` và `python3 web/build.py`, rồi chạy test (mục 10). Sửa e2e: số video của thẻ unit, thứ tự các nút
   Speaking practice.
7. Cập nhật bảng mục 1–3, mục 4, mục 9.4–9.6, checklist và lịch sử.

## 10. Kiểm tra trước khi commit

```bash
cd agents && python -m lesson_video check ../books/ielts_target_5_0/lessons/*.yaml
python -m pytest -q                       # kịch bản đã commit khớp lessons.json, video có thật, độ phủ Unit 1–4, Unit 2–4 không đếm ngược, luyện nói thêm Unit 1–3, Unit 4 có hình trong sách, từ Unit 4 mọi đoạn nghe có phụ đề
cd .. && python3 web/build.py && git diff --stat
node --test "tests/web/*.test.mjs"        # mục lục video đúng thứ tự phần trong sách
node tests/web/book.e2e.mjs               # nút video trên thẻ unit mở đúng phiên
```

Soát tay mỗi video: nghe đoạn đầu, một đoạn có tên riêng / số, đoạn đọc thư hoặc bài nghe và một đoạn phát file
nghe của sách (âm lượng ngang giọng đọc; thanh phụ đề hiện đúng câu đang nói); xem khung hình cảnh mới; khung trong sách mà
bài tập dùng có trên hình; thời lượng và số chương trong `lessons.json` hợp lý; không có khoảng lặng từ 3 giây
(`ffmpeg -i <video>.mp4 -vn -af silencedetect=noise=-45dB:d=3 -f null -`; `-vn` = chỉ giải mã tiếng, nhanh gấp 9 — đợt 53).
