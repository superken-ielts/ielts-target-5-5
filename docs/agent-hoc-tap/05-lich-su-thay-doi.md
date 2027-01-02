# 05 — Lịch sử thay đổi

Ghi lại từng đợt triển khai: thêm, sửa, xóa file nào và vì sao. Trạng thái từng task ở
[04-checklist.md](04-checklist.md).

---

## Đợt 75 — 02/01/2027: GENKI bài 4 · The First Date — 6 video đủ mọi bài tập, hình trong sách ở thẻ tiếng Nhật

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 74 (đã lên `main`). Checklist P2-113; chi tiết ở
[07-lo-trinh-n5-tieng-nhat.md](07-lo-trinh-n5-tieng-nhat.md) mục 4.1, 4.5, 4.7.

### Yêu cầu

Người học: "làm lại luôn rồi tiếp tục unit khác" — sau khi English Unlimited A2 đã theo một khuôn (đợt 71–74), làm tiếp unit còn thiếu
video. Trong các sách chỉ còn GENKI bài 4–12 chưa có video đầy đủ; bài 4 mới có ba tập ngắn 1:55.

### Đã làm

| Video | Phiên | Dài | Chương |
|---|---|---|---|
| `U04-listening` | Hội thoại & từ vựng (tr. 102–106) | 11:15 | 19 |
| `U04-speaking-1` | Part B: I, II (tr. 115–118) | 11:48 | 15 |
| `U04-speaking-2` | Part B: III, IV (tr. 118–121) | 12:27 | 12 |
| `U04-speaking-3` | Part B: V, VI (tr. 122–124) | 8:36 | 12 |
| `U04-writing` | Part C: VII, ngày tháng, viết (tr. 124–127) | 7:51 | 14 |
| `U04-reading` | Đọc – viết (tr. 308–311) | 6:27 | 13 |

- **Đủ bài tập**: kế hoạch cũ của bài 4–12 là bốn video 5–10 phút, người học tự làm 練習 với audio. Bài 4 làm theo ý người học ở đợt 33
  ("không đủ cover bài trong sách thì tăng thêm cho đủ"): mọi bài I-A … VII-C, cả bài theo cặp (Yuki và Takeshi làm mẫu rồi hỏi người
  học). Part B chia ba video.
- **Hình trong sách** ở cảnh `jp`: tranh khu phố, lịch tuần, bản đồ A / B, căn phòng, bảng giá, món ăn, tuần của Mary, chín tranh も, hai
  lịch hẹn cầu lông, bảng ngày tháng, bảng chữ Hán có thứ tự nét; khung đỏ ở chỗ đang nói tới.
- **Audio gốc**: 19 track của bài; câu luyện tập cắt theo câu hỏi, tiếng "bíp", đáp án. Chép lời bằng ASR tiếng Nhật để lấy mốc giây và
  đối chiếu với trang sách.
- **Nghe lại bằng ASR và so âm vị** từng câu của sáu video: bắt được ba lỗi mà `check` không thấy (ハツカ đọc "hakka", しちじかんはん đọc "wa n", từ
  đọc riêng có 。 nghe như thêm trợ từ). `check` nay so cả âm vị sẽ gửi cho giọng đọc.
- **Lời dịch từng câu**: câu nào của Emma cũng có tiếng Việt, câu tiếng Nhật có tiếng Anh và tiếng Việt (như Unit 0).
- **Bộ sinh kịch bản** `books/Genki/work/scripts/gen_jp.py`: viết gọn một dòng một câu, romaji và cách đọc tự ghép, tự kiểm.
- Bỏ `EP_04_01`, `EP_04_02`, `EP_04_03` (lệnh `prune`); ghi chú các phiên của bài 4 trong `book.yaml` nói video có gì.

### File

| File | Thay đổi |
|---|---|
| `books/Genki/lessons/` `U04-listening`, `U04-speaking-1`, `-2`, `-3`, `U04-writing`, `U04-reading` (`.yaml`, `.mp4`), `lessons.json` | 6 video mới |
| `books/Genki/lessons/EP_04_0*.yaml`, `.mp4` | Xóa |
| `books/Genki/work/scripts/` | Mới: `gen_jp.py`, `asr_ja.py`, sáu bản nguồn `.txt`, `spans/` (mốc giây 20 track) |
| `books/Genki/book.yaml`, `book.json` | Ghi chú các phiên của bài 4 |
| `agents/lesson_video/script.py`, `slides.py`, `jpcard.py`, `cli.py` | Cảnh `jp` có `image`, thẻ có `box`, `clip`; gạch đầu dòng không đứng một mình; `check` báo thẻ tràn chữ |
| `agents/lesson_video/ja.py` | So âm vị gửi cho Kokoro với cách đọc (`phoneme_romaji`); từ đọc riêng không thêm 。 |
| `agents/tests/test_japanese_video.py`, `test_lesson_video.py`, `tests/web/book.e2e.mjs` | Test cho các phần trên |
| `docs/agent-hoc-tap/` `07-lo-trinh-n5-tieng-nhat.md`, `04-checklist.md`, `README.md`; `CLAUDE.md`, `agents/README.md` | Đợt 75 |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn |
| `cd agents && python -m pytest -q` | 217 passed, 0 skipped (chạy sáu phần song song) |
| `node --test "tests/web/*.test.mjs"` | 27 pass |
| `node tests/web/book.e2e.mjs` | E2E OK |
| `python -m lesson_video check` (6 kịch bản) | Hợp lệ, không có ⚠ |

## Đợt 74 — 02/01/2027: Giai đoạn 0 (English Unlimited A2) Unit 3 — làm lại video theo khuôn mới; sửa khoảng lặng ở Unit 4–5, phụ đề lệch ở bốn video IELTS

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 73 (đã lên `main`). Checklist P2-112; chi tiết ở
[08-giai-doan-0-a1-a2.md](08-giai-doan-0-a1-a2.md) mục 6.8.

### Yêu cầu

Người học: "làm lại luôn rồi tiếp tục unit khác" — dựng lại Intro và Unit 1–3 của English Unlimited A2 Elementary cho giống các unit sau, xong phần nào đẩy
`main` phần đó. Đợt này: Unit 3 (sách in tr. 26–32, 123).

### Đã làm

- **`U03-lesson-1`** (10:57 → 10:55): tranh A–D và trang web "Happiness is …" (đọc tám bài đăng rồi mới nối tranh), ba điều bạn thích, bảng Pronouns; mười hai cụm từ (1.31: điền, nghe kiểm tra, nhắc lại), năm cụm nữa, đố nhau; sáu câu "Happiness is …" (đề trước, câu của Mai sau); don't / doesn't (1.32), năm câu của người học rồi câu của Tom; bảng Moira – Sam (1.33 không có file, Tom và Mai kể lại), việc bạn làm và không làm.
- **`U03-lesson-2`** (11:42 → 11:15): ảnh Min và Paul (1.34: họ có thích năm mới không, sáu chỗ chọn từ), 's và s'; thang tần suất; bảng trọng âm (1.35), Tết của Mai; câu hỏi do / does lấy từ 1.34 (thay 1.36), sắp xếp tám câu hỏi (1.37), một ngày bạn thích.
- **`U03-target`** (5:47 → 5:48): ảnh Rocio – Blake, Léon – Roberto (1.38: mời đi đâu, có đi được không), sáu câu hỏi – mời – trả lời, thích và không thích, ba thứ muốn mời, hội thoại mẫu của Mai và Tom, người học trả lời lời mời.
- **`U03-explore`** (14:57 → 14:47): từ go (sáu câu, bốn cách dùng, hỏi và trả lời), tám tranh chủ đề A–H, Ruth (1.39 không có file, Emma kể lại) và Amina (1.40), ở Việt Nam thì sao; Rocio gọi tìm Blake (1.41), lời thoại tr. 32, sáu câu điện thoại (1.42), ba hội thoại và hai thẻ vai (tr. 32, 123).
- **Khác bản cũ**: bản đợt 34 đã đủ bài, có hình và đáp án hiện sau, nhưng không có phụ đề audio; năm file nghe có khoảng lặng 3–5 giây phát liền; câu mẫu hiện trước khi người học viết (Writing 6a, Grammar 2b); khung đỏ bảng đại từ lệch hàng, bảng Moira – Sam bị cắt dòng cuối; dấu ✓ ✗ hiện thành ô vuông.
- **Phụ đề audio**: soát 1.31–1.42 (156 câu) vào `work/subs.json`; **từ A2**: 11 từ ở cảnh `words` (4, 2, 3, 2), cũng là thẻ từ của tab Sách.
- **Khoảng lặng trong file nghe**: 1.31, 1.32, 1.35, 1.37, 1.42, 1.45, 1.47, 1.52, 2.1–2.3, 2.5, 2.6, 2.10 đọc từng mục cách nhau 3–5 giây: tách thành nhiều dòng `track` phát liền (nghỉ 0,4 giây). Ngoài Unit 3 còn năm video Unit 4–5
  dựng lại: `U04-lesson-1` 13:18 → 12:44, `U04-lesson-2` 13:56 → 13:26, `U05-lesson-1` 9:35 → 9:09, `U05-lesson-2` 16:33 → 15:45,
  `U05-explore` 11:59 → 11:46.
- **Đáp án bị lộ**: `U03-explore` bài 5a hiện thẻ vai (tên, số điện thoại, lời nhắn) ngay lúc người học phải nghe và tự ghi: bỏ hình
  thẻ vai, câu dẫn của hội thoại 2 không nói tên người được gọi.
- **IELTS (P2-108)**: `U04-listening-1`, `U12-listening-2`, `U12-listening-3`, `U12-listening-4` có một đoạn nghe cắt giữa câu phụ đề; đổi mốc đầu hoặc cuối đoạn, dựng lại.
- Lệnh `check` nay cũng báo ⚠ đoạn nghe cắt giữa câu hoặc hết giữa từ cuối (`subs.cut_lines`), cho mọi sách.
- Không làm được hoặc làm khác sách: lời bài nghe tr. 149 (Speaking 3b của bài 3.1), track 1.33, 1.36, 1.39 không có trong bộ CD.
- Mỗi video dựng xong được đo khoảng lặng, xem khung hình và nghe lại bằng ASR để so với kịch bản.

### File

| File | Thay đổi |
|---|---|
| `books/book_english_unlimited_a2_elemetary/lessons/` `U03-lesson-1`, `U03-lesson-2`, `U03-target`, `U03-explore` (`.yaml`, `.mp4`), `lessons.json`, `vocab.json` | 4 video dựng lại, thẻ từ |
| `books/book_english_unlimited_a2_elemetary/lessons/` `U04-lesson-1`, `U04-lesson-2`, `U05-lesson-1`, `U05-lesson-2`, `U05-explore` | Tách đoạn nghe có khoảng lặng dài, dựng lại |
| `books/ielts_target_5_0/lessons/` `U04-listening-1`, `U12-listening-2`, `U12-listening-3`, `U12-listening-4`, `lessons.json` | Mốc đoạn nghe khớp câu phụ đề, dựng lại |
| `books/book_english_unlimited_a2_elemetary/work/subs.json` | Phụ đề 1.31–1.42; 2.1 tách sáu câu |
| `agents/lesson_video/cli.py`, `agents/README.md` | `check` in cảnh báo của `subs.cut_lines` |
| `agents/tests/test_lesson_video.py` | bỏ `A2_NOT_REDONE`: mọi unit của A2 phải qua `check` không ⚠ và không có khoảng lặng từ 3 giây; `subs.cut_lines` kiểm mọi sách từ Unit 4; `check` báo đoạn nghe cắt giữa câu |
| `docs/agent-hoc-tap/` `06-video-bai-giang.md`, `08-giai-doan-0-a1-a2.md`, `04-checklist.md`, `README.md`; `CLAUDE.md` | Đợt 74 |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn |
| `cd agents && python -m pytest -q` | 208 passed, 0 skipped (chạy sáu phần song song) |
| `node --test "tests/web/*.test.mjs"` | 27 pass |
| `node tests/web/book.e2e.mjs` | E2E OK |
| `python -m lesson_video check`, `subs` (13 kịch bản) | Hợp lệ, không có ⚠ |

## Đợt 73 — 02/01/2027: Giai đoạn 0 (English Unlimited A2) Unit 2 — làm lại video theo khuôn mới

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 72 (đã lên `main`). Checklist P2-111; chi tiết ở
[08-giai-doan-0-a1-a2.md](08-giai-doan-0-a1-a2.md) mục 6.8.

### Yêu cầu

Người học: "làm lại luôn rồi tiếp tục unit khác" — dựng lại Intro và Unit 1–3 của English Unlimited A2 Elementary cho giống các unit sau, xong phần nào đẩy
`main` phần đó. Đợt này: Unit 2 (sách in tr. 18–24).

### Đã làm

- **`U02-lesson-1`** (8:17 → 15:40): bốn ảnh A–D, bốn người kể nhớ gì khi xa nhà (1.21: đoán, nghe kiểm tra, rồi vừa nghe vừa đọc từng người), bạn nhớ gì; email của Scott; cuộc gọi của Carly và Scott (1.22: họ nói về gì, Scott vui lòng mang gì, đọc trọn lời thoại theo audio), heavy – light, full – empty, old – new; khung lời mời, lời nhờ và câu trả lời, tám lời mời, lời nhờ nữa; a / an / some (1.23) và ba quy tắc; âm tiết, trọng âm (1.24); hai tình huống đóng vai.
- **`U02-lesson-2`** (6:50 → 10:46): bạn ngủ ở đâu khi đi xa; lời giới thiệu Sofasurfing.com và hai hồ sơ của Melek, Fiona đọc trọn (khung đỏ theo câu), điểm chung của hai người; hiện tại đơn khẳng định (1.25), email của Fiona (tám động từ, rồi đọc cả thư); năm câu đúng – sai về Tom; interested in / would like to / want to; tính từ trái nghĩa; viết hồ sơ, hồ sơ mẫu của Tom và Mai, kể về hai người.
- **`U02-target`** (6:06 → 7:21): ảnh Istanbul, email của Akira (đọc theo câu) và hai câu hỏi; Koji tới nhà Erkan (1.26): Erkan hỏi về gì, năm câu hỏi – câu trả lời; đổi câu nói về mình thành câu hỏi khách; chuẩn bị và hai hội thoại (Mai tiếp Emma ở Huế, Tom tiếp Mai ở Đà Lạt), người học làm chủ nhà.
- **`U02-explore`** (6:37 → 10:56): in với nơi chốn, thời gian, ngôn ngữ (bảy câu, sáu cụm từ, tám câu thiếu in, câu của người học); câu đố tìm trang trong sách; năm từ loại trong đoạn văn của Fiona, chữ viết tắt trong từ điển; ba email của Ju-Yung và Erkan đọc theo câu, lời chào và lời kết, ba câu hỏi cho chủ nhà, chữ viết hoa; email của Tom và thư trả lời của chủ nhà.
- **Khác bản cũ**: bản đợt 21 mở đáp án theo từng câu, không có phụ đề audio, bảng từ A2, không có hình trong sách; bỏ Listening 4c (tr. 18), Grammar 6 và Writing 3 (tr. 21), câu đố Independent learning 1 (tr. 23).
- **Phụ đề audio**: soát 1.21–1.26 (95 câu) vào `work/subs.json`; **từ A2**: 31 từ ở cảnh `words` (15, 7, 5, 4), cũng là thẻ từ của tab Sách.
- Không làm được hoặc làm khác sách: lời ghi tr. 149 (bài Listening 4c đọc theo lời chép từ audio), track 1.27 (bài 3b nghe lại đúng năm đoạn đó của 1.26), các trang 131–160 mà câu đố tr. 23 hỏi tới, Grammar reference tr. 133–134.
- Mỗi video dựng xong được đo khoảng lặng, xem khung hình và nghe lại bằng ASR để so với kịch bản.

### File

| File | Thay đổi |
|---|---|
| `books/book_english_unlimited_a2_elemetary/lessons/` `U02-lesson-1`, `U02-lesson-2`, `U02-target`, `U02-explore` (`.yaml`, `.mp4`), `lessons.json`, `vocab.json` | 4 video dựng lại, thẻ từ |
| `books/book_english_unlimited_a2_elemetary/work/subs.json` | Phụ đề 1.21–1.26 |
| `agents/tests/test_lesson_video.py` | `U02` vào `A2_ANSWERS_AFTER` (6 track, 31 từ A2), bỏ khỏi `A2_NOT_REDONE` |
| `docs/agent-hoc-tap/` `08-giai-doan-0-a1-a2.md`, `04-checklist.md`, `README.md`; `CLAUDE.md` | Đợt 73 |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn |
| `cd agents && python -m pytest -q` | 203 passed, 5 skipped (chạy sáu phần song song) |
| `node --test "tests/web/*.test.mjs"` | 27 pass |
| `node tests/web/book.e2e.mjs` | E2E OK |
| `python -m lesson_video check`, `subs` (4 kịch bản) | Hợp lệ, không có ⚠ |

## Đợt 72 — 02/01/2027: Giai đoạn 0 (English Unlimited A2) Unit 1 — làm lại video theo khuôn mới

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 71 (đã lên `main`). Checklist P2-110; chi tiết ở
[08-giai-doan-0-a1-a2.md](08-giai-doan-0-a1-a2.md) mục 6.8.

### Yêu cầu

Người học: "làm lại luôn rồi tiếp tục unit khác" — dựng lại Intro và Unit 1–3 của English Unlimited A2 Elementary cho giống các unit sau, xong phần nào đẩy
`main` phần đó. Đợt này: Unit 1 (sách in tr. 10–16).

### Đã làm

- **`U01-lesson-1`** (6:59 → 11:34): hai ảnh bữa tiệc của Rob (từng người), 15 từ chỉ người, đoán họ là ai rồi nghe kiểm tra (1.7); từ một và hai âm tiết (1.8: làm, kiểm tra, nhắc lại); sở hữu 's; kể lại những người ở bữa tiệc; hội thoại của James, Isobel và Maite (1.9) với năm cụm từ; làm quen ở bữa tiệc; am / is / are (1.10), câu hỏi với Are, Is (1.11), sơ đồ năm người quen và năm câu hỏi.
- **`U01-lesson-2`** (6:12 → 10:41): bốn ảnh nghề; đoán việc đầu tiên, tốt nhất, tệ nhất của Rob rồi đọc trọn bài phỏng vấn "Life's work" (khung đỏ theo câu), xếp năm việc theo thứ tự; năm cặp từ trái nghĩa nói về công việc (1.12), ý kiến về việc của Rob và bảy nghề khác; was / were (1.13), Sally kể việc đầu tiên (1.14); hỏi đáp về việc làm, việc làm cả đời có tốt không.
- **`U01-target`** (5:56 → 9:03): ảnh và lời của Michel, Donna (1.15): quen nhau thế nào, hai hồ sơ Roberto và Adam; năm câu nói cách quen nhau và thay từ (1.16); ghi ý, bài nói mẫu của Mai (bạn Lan) và Tom (anh Minh ở quán cà phê), hỏi đáp, bài nói của người học; viết hồ sơ ngắn (Look again 1b, tr. 17).
- **`U01-explore`** (7:26 → 13:51): từ OK: bốn ảnh, bốn hội thoại, bốn nghĩa, luyện và trả lời sáu câu; sáu cách chào, Hàn Quốc (1.17) và nước Anh (1.18), năm tình huống ở Việt Nam, các nền văn hóa khác; Maite và Krishnan (1.19: nghe, đọc lời theo audio), câu xin nhắc lại và câu kiểm tra, Sorry, which …?, who / where / when, hai hội thoại, năm câu của người học và hỏi lại.
- **Khác bản cũ**: bản đợt 20 mở đáp án theo từng câu, không có phụ đề audio, bảng từ A2, gần như không có hình trong sách; bỏ Speaking 4 và Vocabulary 6 (tr. 10–11), Vocabulary 5–6 (tr. 13), Keyword 2, Across cultures 4 và Explore Speaking 5 (tr. 15–16).
- **Phụ đề audio**: soát 1.7–1.19 (153 câu) vào `work/subs.json`; **từ A2**: 27 từ ở cảnh `words` (4, 13, 5, 5), cũng là thẻ từ của tab Sách.
- **Đoạn nghe không được hết giữa từ cuối**: bản dựng đầu cắt mất "say hello" ở cuối 1.17, "kiss" ở cuối 1.18, "do?" ở cuối 1.19 (nghe lại bằng ASR mới thấy). Lệnh `subs` nay báo ⚠ cả khi mất đúng từ cuối câu, và khi `end` rơi vào giữa từ cuối mà file nghe còn to (`clipped_word`, `still_loud` đo mức âm thanh). Quét lại Intro và Unit 4–14: không có chỗ nào như vậy.
- Không làm được hoặc làm khác sách: bảng nghề tr. 145 (Vocabulary 6: bảy nghề tự chọn, có ba nghề trong bảng từ A2), Grammar reference tr. 132–133.
- Mỗi video dựng xong được đo khoảng lặng, xem khung hình và nghe lại bằng ASR để so với kịch bản.

### File

| File | Thay đổi |
|---|---|
| `books/book_english_unlimited_a2_elemetary/lessons/` `U01-lesson-1`, `U01-lesson-2`, `U01-target`, `U01-explore` (`.yaml`, `.mp4`), `lessons.json`, `vocab.json` | 4 video dựng lại, thẻ từ |
| `books/book_english_unlimited_a2_elemetary/work/subs.json` | Phụ đề 1.7–1.19 |
| `agents/lesson_video/subs.py`, `agents/README.md` | `clipped_word`, `still_loud`; `cut_lines` báo cả đoạn nghe hết giữa từ cuối |
| `agents/tests/test_lesson_video.py` | `U01` vào `A2_ANSWERS_AFTER` (13 track, 27 từ A2), bỏ khỏi `A2_NOT_REDONE`; `subs.clipped_word`, `subs.still_loud` và từ cuối câu bị mất |
| `docs/agent-hoc-tap/` `08-giai-doan-0-a1-a2.md`, `06-video-bai-giang.md`, `04-checklist.md`, `README.md`; `CLAUDE.md` | Đợt 72 |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn |
| `cd agents && python -m pytest -q` | 202 passed, 5 skipped (chạy sáu phần song song) |
| `node --test "tests/web/*.test.mjs"` | 27 pass |
| `node tests/web/book.e2e.mjs` | E2E OK |
| `python -m lesson_video check`, `subs` (4 kịch bản) | Hợp lệ, không có ⚠ |

## Đợt 71 — 02/01/2027: Giai đoạn 0 (English Unlimited A2) Intro — làm lại video theo khuôn mới

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 70 (đã lên `main`). Checklist P2-109; chi tiết ở
[08-giai-doan-0-a1-a2.md](08-giai-doan-0-a1-a2.md) mục 6.8.

### Yêu cầu

Người học: "làm lại luôn rồi tiếp tục unit khác" — dựng lại Intro và Unit 1–3 của English Unlimited A2 Elementary cho giống các unit sau, xong phần nào đẩy
`main` phần đó. Đợt này: Intro (sách in tr. 7–9, 122).

### Đã làm

- **`U00-introductions`** (5:51 → 6:59): sáu người tr. 7 (ảnh, rồi vừa nghe vừa đọc từng lời giới thiệu, 1.1), đánh số theo thứ tự nghe; sáu nước và tám ngôn ngữ (1.2: nghe kiểm tra, nhắc từng từ), năm nước nữa; sáu câu tự giới thiệu với câu mẫu của Mai; làm quen trong nhóm.
- **`U00-letters-numbers`** (7:14 → 10:43): hai ảnh và phiếu đăng ký khóa yoga (giải thích từng dòng), cuộc gọi của Agata (1.3: nghe cả bài để điền, rồi nghe lại từng ô); bảng chữ cái; chín địa chỉ, mã bưu chính, số điện thoại (1.4) và năm địa chỉ email, trang web (1.5: cách đọc, nước nào); đọc và ghi lại thông tin của một người bạn.
- **`U00-personal-info`** (6:19 → 7:08): bảy câu hỏi và câu trả lời của Agata (nối, rồi nhìn câu trả lời nói câu hỏi); bảng I – my … they – their và ba câu điền; phiếu tr. 122: Mai hỏi Tom, người học ghi rồi kiểm tra; can / can't (1.6), tám câu Can you …?, bảng tự đánh giá.
- **Khác bản cũ**: bản đợt 19 mở đáp án theo từng câu lúc nghe, không có hình trong sách, phụ đề audio và bảng từ A2, còn dòng tên giọng đọc ở slide mở đầu; bỏ các bài 1d, 2b (tr. 7), 5a–c (tr. 8) và 8b (tr. 9).
- **Phụ đề audio**: soát 1.1–1.6 (95 câu) vào `work/subs.json`; **từ A2**: 7 từ ở cảnh `words` (2, 3, 2), cũng là thẻ từ của tab Sách.
- Không làm được hoặc làm khác sách: lời ghi tr. 148 (bài Listening 1b nghe lại từng ô thay cho đọc lời ghi), Grammar reference tr. 131 (cách dùng can tự soạn).
- Mỗi video dựng xong được đo khoảng lặng, xem khung hình và nghe lại bằng ASR để so với kịch bản.

### File

| File | Thay đổi |
|---|---|
| `books/book_english_unlimited_a2_elemetary/lessons/` `U00-introductions`, `U00-letters-numbers`, `U00-personal-info` (`.yaml`, `.mp4`), `lessons.json`, `vocab.json` | 3 video dựng lại, thẻ từ |
| `books/book_english_unlimited_a2_elemetary/work/subs.json` | Phụ đề 1.1–1.6 |
| `agents/tests/test_lesson_video.py` | thêm `U00` vào `A2_ANSWERS_AFTER` (ba video, `A2_PARTS`); phụ đề audio, `check`, `subs` và khoảng lặng kiểm cả Intro (`A2_NOT_REDONE` giữ các unit chưa làm lại) |
| `docs/agent-hoc-tap/` `08-giai-doan-0-a1-a2.md`, `04-checklist.md`, `README.md`; `CLAUDE.md` | Đợt 71 |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn |
| `cd agents && python -m pytest -q` | 200 passed, 5 skipped (chạy sáu phần song song) |
| `node --test "tests/web/*.test.mjs"` | 27 pass |
| `node tests/web/book.e2e.mjs` | E2E OK |
| `python -m lesson_video check`, `subs` (3 kịch bản) | Hợp lệ, không có ⚠ |

## Đợt 70 — 02/01/2027: Phụ đề khớp tiếng ở mọi đoạn nghe của English Unlimited A2, thêm một bài còn sót

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 69 (đã lên `main`). Checklist P2-107; chi tiết ở
[08-giai-doan-0-a1-a2.md](08-giai-doan-0-a1-a2.md) mục 6.10.

### Yêu cầu

Việc dọn sau khi xong cuốn sách. Người học (đợt 48): "ko được ẩn transcript luôn show transcript của người nói kể cả audio nói
cũng phải show transcript ra luôn". Nghe lại `U14-explore` bằng ASR thấy một đoạn nhắc lại cắt mất câu "So they're made simpler."
mà phụ đề vẫn hiện (đã sửa trong đợt 69). Quét cả sách: 812 đoạn nghe có phụ đề, còn 10 đoạn ở 8 video bị cùng lỗi.

### Đã làm

- **Phụ đề**: tách câu ở chỗ đoạn nghe bị cắt (2.5, 2.17, 2.26, 2.30, 2.36, 2.40, 3.6, 3.40) và tách số thứ tự khỏi câu ở 2.6;
  `subs --write --refresh` tám kịch bản — chỉ các dòng `sub` đổi.
- **Dựng lại 8 video**: `U05-lesson-2` (16:33), `U06-lesson-1` (18:18), `U07-explore` (13:46), `U07-lesson-2` (13:09), `U08-lesson-1` (14:21), `U08-target` (10:28), `U10-target` (7:08), `U13-lesson-2` (15:22). Tiếng giữ nguyên; hai video Unit 5 và 6 đọc lại
  lời bằng model Kokoro đầy đủ (như từ đợt 62).
- **Bài còn sót**: đối chiếu số bài trên trang với video của Unit 7–14 thấy `U13-explore` thiếu Explore Speaking 4b (nói câu 1–10 và trả
  lời); đã thêm cảnh hỏi – đáp, video dài 16:01.
- **Công cụ**: `subs.unheard` so phụ đề của đoạn với mốc từng từ của lời chép, `subs.cut_lines` quét cả kịch bản; lệnh `subs`
  in ⚠ cho từng đoạn. Một từ lẻ ở mép đoạn ("Anyway,", "One.") thì bỏ qua.
- **File 08**: dòng tiêu đề bảng độ phủ của Unit 7–14 thiếu tổng thời lượng, đã ghi lại.
- **Còn lại**: ba đoạn ở IELTS Target 5.0 (P2-108), chưa sửa vì ngoài cuốn sách này.

### File

| File | Thay đổi |
|---|---|
| `books/book_english_unlimited_a2_elemetary/work/subs.json` | Tách câu ở 9 track |
| `books/book_english_unlimited_a2_elemetary/lessons/` 9 kịch bản và video, `lessons.json` | Dựng lại |
| `agents/lesson_video/subs.py`, `agents/README.md` | `unheard`, `cut_lines`, ⚠ ở lệnh `subs` |
| `agents/tests/test_lesson_video.py` | Kiểm `unheard`; A2 từ Unit 4 không còn đoạn nào thừa chữ |
| `docs/agent-hoc-tap/` `04-checklist.md`, `06-video-bai-giang.md`, `08-giai-doan-0-a1-a2.md`; `CLAUDE.md` | Đợt 70 |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn |
| `cd agents && python -m pytest -q` | 199 passed, 5 skipped (chạy sáu phần song song) |
| `node --test "tests/web/*.test.mjs"` | 27 pass |
| `node tests/web/book.e2e.mjs` | E2E OK |
| `python -m lesson_video subs` (44 kịch bản Unit 4–14) | Không còn ⚠ |

## Đợt 69 — 02/01/2027: Giai đoạn 0 (English Unlimited A2) Unit 14 · Choices — video bài giảng

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 68 (đã lên `main`). Checklist P2-106 (và P2-53); chi tiết ở
[08-giai-doan-0-a1-a2.md](08-giai-doan-0-a1-a2.md) mục 5, 6.6–6.10.

### Yêu cầu

Người học: "tiếp tục cho đến hết cuốn sách" — làm tiếp các unit còn lại của English Unlimited A2 Elementary, xong unit nào đẩy `main` unit đó. Đợt này:
Unit 14 (sách in tr. 114–120), unit cuối: cuốn sách có đủ 59 video (10 giờ 50 phút), đóng P2-53.

### Đã làm

- **`U14-lesson-1`** (9:50): bài "Keep your brain in top condition" đọc trọn mười hai ý (khung đỏ theo ý), tám lý do; too much / enough / not enough; Sue và Dan nói về giấc ngủ (3.50: nghe hiểu, điền); ôn trọng âm, dạng yếu, nối âm (3.51); bảy thói quen của người học.
- **`U14-lesson-2`** (15:18): Barry Cox từ nhân viên siêu thị thành ca sĩ ở Trung Quốc (3.52: lựa chọn, năm chi tiết, thứ tự sáu việc), cụm từ chỉ thay đổi trong đời; dự định của Barry (3.53); be going to, be hoping to, would like to (3.54); trò chơi tr. 117: bảy câu hỏi, Mai và Tom chơi thử.
- **`U14-target`** (10:27): trang web La Mauricie đọc trọn tám mục, nối bốn ảnh; Dan và Millie lên kế hoạch (3.55); nêu chuyện, nêu ý kiến, đồng ý – không đồng ý (3.56); Mai, Tom và Emma chọn chỗ ở, việc làm thứ Bảy – Chủ nhật, rồi người học lên kế hoạch.
- **`U14-explore`** (15:15): Keyword really (= very, = thật ra); Greg và Paula nói về cách học ngôn ngữ (3.57: chín cách, cách nào hiệu quả); email của Tom và của Marek đọc trọn (khung đỏ theo câu), quá khứ – hiện tại – tương lai, cụm chỉ thời gian; hai email mẫu gửi bạn cũ của Mai và Tom.
- **Phụ đề audio**: soát 3.50–3.57 (131 câu) vào `work/subs.json`, ghi `sub` bằng `subs --write`; **từ A2**: 13 từ của unit ở cảnh `words`
  của bốn video (4, 4, 3, 2), cũng là thẻ từ của unit trong tab Sách.
- Không làm được hoặc làm khác sách: trang web bản đầy đủ tr. 130 cho bài 4–6 của Target activity (dùng tám mục ngắn ở tr. 118); Grammar reference tr. 142, lời ghi tr. 159; Teacher's Book không in đáp án trọng âm – nối âm của Pronunciation 4 (đánh dấu theo audio 3.51); câu 2 của 3.51 không có "No," như sách in.
- Mỗi video dựng xong được đo khoảng lặng bằng ffmpeg, xem khung hình và nghe lại bằng ASR để so với kịch bản.

### File

| File | Thay đổi |
|---|---|
| `books/book_english_unlimited_a2_elemetary/lessons/` `U14-lesson-1`, `U14-lesson-2`, `U14-target`, `U14-explore` (`.yaml`, `.mp4`), `lessons.json`, `vocab.json` | 4 video Unit 14, thẻ từ của unit |
| `books/book_english_unlimited_a2_elemetary/work/subs.json` | Phụ đề và lời chép |
| `agents/tests/test_lesson_video.py`, `tests/web/book.e2e.mjs` | `U14` trong `A2_ANSWERS_AFTER`; thẻ A2 59 video, Unit 14 bốn nút |
| `docs/agent-hoc-tap/` `08-giai-doan-0-a1-a2.md`, `04-checklist.md`, `README.md`; `CLAUDE.md` | Đợt 69 |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn |
| `cd agents && python -m pytest -q` | 199 passed, 5 skipped (chạy sáu phần song song) |
| `node --test "tests/web/*.test.mjs"` | 27 pass |
| `node tests/web/book.e2e.mjs` | E2E OK |
| `python -m lesson_video check` (4 kịch bản) | Hợp lệ, không có ⚠ |

## Đợt 68 — 02/01/2027: Giai đoạn 0 (English Unlimited A2) Unit 13 · Experiences — video bài giảng

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 67 (đã lên `main`). Checklist P2-105 (và P2-53); chi tiết ở
[08-giai-doan-0-a1-a2.md](08-giai-doan-0-a1-a2.md) mục 5, 6.6–6.10.

### Yêu cầu

Người học: "tiếp tục cho đến hết cuốn sách" — làm tiếp các unit còn lại của English Unlimited A2 Elementary, xong unit nào đẩy `main` unit đó. Đợt này:
Unit 13 (sách in tr. 106–112, 123).

### Đã làm

- **`U13-lesson-1`** (12:10): tám câu "lần gần nhất", chín ý kiến trên trang "Happy to say, I've never …" đọc trọn (khung đỏ theo câu); hiện tại hoàn thành với never (3.38: điền, nhắc theo), phân từ có và không có quy tắc, đặt câu; sáu câu thật – giả của Mai và Tom; Andrei và Anne kể điều luôn muốn làm (3.39).
- **`U13-lesson-2`** (15:22): mười ba thắng cảnh với trọng âm, ba nơi nổi tiếng; hai bài "The people behind the places" (Salto Angel, Güell Park) đọc trọn, tìm nghĩa các con số; Monica và Prema (3.40: ai đã tới đâu, đúng / sai); Have you ever …? (3.41), năm hội thoại; nối âm (3.42); ba danh sách nơi đã tới.
- **`U13-target`** (8:46): cách chọn nhà hàng; Kieran hỏi ba đồng nghiệp (3.43: nghe hiểu, nối câu hỏi với câu trả lời, nhắc theo); năm tình huống xin gợi ý: Mai hỏi về sách, Tom hỏi về thể thao, chọn và giải thích.
- **`U13-explore`** (15:27): Keyword thing (đồ vật, hoạt động, sáu cụm); Jessica, David và Hyun kể trải nghiệm ở nước khác (3.44), bảy câu nối; ba hội thoại mở đầu – kết thúc cuộc trò chuyện (3.45, lời in sẵn có khung đỏ), mười hai cụm (3.46), mười câu tự đặt, hai tình huống đóng vai.
- **Phụ đề audio**: soát 3.38–3.46 (199 câu) vào `work/subs.json`, ghi `sub` bằng `subs --write`; **từ A2**: 20 từ của unit ở cảnh `words`
  của bốn video (6, 6, 3, 5), cũng là thẻ từ của unit trong tab Sách.
- Không làm được hoặc làm khác sách: bài về Taj Mahal tr. 127 (Mai kể ngắn hai con số 1631 và 20,000; bỏ "25 million" vì không rõ sách nói về gì); Vocabulary reference tr. 147, Grammar reference tr. 141, bảng động từ tr. 160 (nghĩa từ và phân từ tự soạn); lời ghi tr. 157–158.
- Mỗi video dựng xong được đo khoảng lặng bằng ffmpeg, xem khung hình và nghe lại bằng ASR để so với kịch bản.

### File

| File | Thay đổi |
|---|---|
| `books/book_english_unlimited_a2_elemetary/lessons/` `U13-lesson-1`, `U13-lesson-2`, `U13-target`, `U13-explore` (`.yaml`, `.mp4`), `lessons.json`, `vocab.json` | 4 video Unit 13, thẻ từ của unit |
| `books/book_english_unlimited_a2_elemetary/work/subs.json` | Phụ đề và lời chép |
| `agents/tests/test_lesson_video.py`, `tests/web/book.e2e.mjs` | `U13` trong `A2_ANSWERS_AFTER`; thẻ A2 55 video, Unit 13 bốn nút |
| `docs/agent-hoc-tap/` `08-giai-doan-0-a1-a2.md`, `04-checklist.md`, `README.md`; `CLAUDE.md` | Đợt 68 |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn |
| `cd agents && python -m pytest -q` | 198 passed, 5 skipped (chạy sáu phần song song) |
| `node --test "tests/web/*.test.mjs"` | 27 pass |
| `node tests/web/book.e2e.mjs` | E2E OK |
| `python -m lesson_video check` (4 kịch bản) | Hợp lệ, không có ⚠ |

## Đợt 67 — 02/01/2027: Giai đoạn 0 (English Unlimited A2) Unit 12 · Are you OK? — video bài giảng

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 66 (đã lên `main`). Checklist P2-104 (và P2-53); chi tiết ở
[08-giai-doan-0-a1-a2.md](08-giai-doan-0-a1-a2.md) mục 5, 6.6–6.10.

### Yêu cầu

Người học: "tiếp tục cho đến hết cuốn sách" — làm tiếp các unit còn lại của English Unlimited A2 Elementary, xong unit nào đẩy `main` unit đó. Đợt này:
Unit 12 (sách in tr. 98–104).

### Đã làm

- **`U12-lesson-1`** (12:30): từ về cơ thể, mười câu đố Body sense (3.27), tám vấn đề sức khỏe với tranh A–H (3.28), hỏi thăm nhau; Marc ở hiệu thuốc (3.29–3.30), đọc trọn hai hộp thuốc Hotlem và paracetamol, đúng / sai; nối âm (3.31); hai hội thoại mua thuốc, rồi người học mua thuốc.
- **`U12-lesson-2`** (11:25): bạn làm gì khi ốm; bốn mẹo chữa bệnh trên trang Knowledge.com đọc trọn (mỗi bài một cảnh); should và câu mệnh lệnh (3.32), đoán bệnh từ lời khuyên; câu if (3.33), sáu vấn đề với sáu lời khuyên; bốn người kể cách chữa cảm (3.34).
- **`U12-target`** (6:01): bài "Stay healthy in the workplace" đọc trọn, chủ đề chính, bảy việc nên và hai việc không nên; năm câu nêu lý do; xin và cho lời khuyên: bài nói của Tom, bữa tiệc của Mai (trang không có bài nghe).
- **`U12-explore`** (13:51): Keyword take (danh từ, thời gian), câu đúng với bạn; Yukio nói về collocation (3.35), cách ghi từ, ba đoạn A–C tìm cụm take / spend / have; ba thư xin lỗi của Abby đọc trọn, nối câu, lý do, câu mở đầu; hai email mẫu của Mai và Tom.
- **Phụ đề audio**: soát 3.27–3.35 (90 câu) vào `work/subs.json`, ghi `sub` bằng `subs --write`; **từ A2**: 33 từ của unit ở cảnh `words`
  của bốn video (14, 12, 5, 2), cũng là thẻ từ của unit trong tab Sách.
- Không làm được hoặc làm khác sách: Vocabulary reference tr. 147 và Grammar reference tr. 140 (bảng từ cơ thể tự soạn); lời ghi tr. 157 (ba đoạn 3.34 ghi Speaker 1–4 vì không biết tên ứng với giọng nào); câu đố 5 theo audio là "more than half a kilo" (Teacher's Book ghi "half a kilo").
- Mỗi video dựng xong được đo khoảng lặng bằng ffmpeg, xem khung hình và nghe lại bằng ASR để so với kịch bản.

### File

| File | Thay đổi |
|---|---|
| `books/book_english_unlimited_a2_elemetary/lessons/` `U12-lesson-1`, `U12-lesson-2`, `U12-target`, `U12-explore` (`.yaml`, `.mp4`), `lessons.json`, `vocab.json` | 4 video Unit 12, thẻ từ của unit |
| `books/book_english_unlimited_a2_elemetary/work/subs.json` | Phụ đề và lời chép |
| `agents/tests/test_lesson_video.py`, `tests/web/book.e2e.mjs` | `U12` trong `A2_ANSWERS_AFTER`; thẻ A2 51 video, Unit 12 bốn nút |
| `docs/agent-hoc-tap/` `08-giai-doan-0-a1-a2.md`, `04-checklist.md`, `README.md`; `CLAUDE.md` | Đợt 67 |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn |
| `cd agents && python -m pytest -q` | 197 passed, 5 skipped (chạy sáu phần song song) |
| `node --test "tests/web/*.test.mjs"` | 27 pass |
| `node tests/web/book.e2e.mjs` | E2E OK |
| `python -m lesson_video check` (4 kịch bản) | Hợp lệ, không có ⚠ |

## Đợt 66 — 02/01/2027: Giai đoạn 0 (English Unlimited A2) Unit 11 · Journeys — video bài giảng

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 65 (đã lên `main`). Checklist P2-103 (và P2-53); chi tiết ở
[08-giai-doan-0-a1-a2.md](08-giai-doan-0-a1-a2.md) mục 5, 6.6–6.10.

### Yêu cầu

Người học: "tiếp tục cho đến hết cuốn sách" — làm tiếp các unit còn lại của English Unlimited A2 Elementary, xong unit nào đẩy `main` unit đó. Đợt này:
Unit 11 (sách in tr. 90–96, 123).

### Đã làm

- **`U11-lesson-1`** (13:50): sáu nơi ở sân bay (tranh A–F, trọng âm, thứ tự), thẻ lên máy bay và bảng giờ bay của Belinda; quầy làm thủ tục (3.14: điền, nối câu trả lời; 3.15: người học trả lời), quầy an ninh (3.16: ba lượt, đếm từ, điền hội thoại); ngữ điệu lịch sự (3.17); đóng vai ở hai quầy.
- **`U11-lesson-2`** (13:29): sáu con vật, câu chuyện "Help!" của Belinda ở Nhật đọc trọn (khung đỏ theo câu), ai làm gì, từ dễ nhầm; mạo từ a / an / the, cụm cố định có the, tám câu hỏi (3.18); chín cụm mở đầu – nối – kết thúc câu chuyện (3.19), truyện của Holly theo năm tranh và truyện của Jack (3.20).
- **`U11-target`** (9:01): đoán theo bốn tranh, Sam kể chuyến đi tới Dublin (3.21, khung đỏ theo tranh), mười câu chọn từ (3.22: nghe, nhắc theo); Mai kể chuyến xe khách Huế – Hà Nội, Tom kể chuyến về Đà Lạt, rồi người học kể.
- **`U11-explore`** (10:11): Keyword at (thời gian, nơi chốn, sự kiện, good at), tám câu thiếu at; năm cách dùng sorry với tranh A–E, bốn ý kiến về xin lỗi ở các nước; Nina và Ben (3.23), cụm bắt đầu – phát triển – đổi chủ đề, hoàn thành và luyện hội thoại.
- **Phụ đề audio**: soát 3.14–3.23 (174 câu) vào `work/subs.json`, ghi `sub` bằng `subs --write`; **từ A2**: 20 từ của unit ở cảnh `words`
  của bốn video (7, 6, 5, 2), cũng là thẻ từ của unit trong tab Sách.
- Không làm được hoặc làm khác sách: thẻ vai B, C tr. 128, 130 (thay bằng hội thoại giữa Mai, Emma và Tom); truyện của Jack tr. 128 (nghe audio 3.20); Grammar reference tr. 140; câu 5 bài nghe 1b theo audio là 11.55 (Teacher's Book ghi 12.15).
- Mỗi video dựng xong được đo khoảng lặng bằng ffmpeg, xem khung hình và nghe lại bằng ASR để so với kịch bản.

### File

| File | Thay đổi |
|---|---|
| `books/book_english_unlimited_a2_elemetary/lessons/` `U11-lesson-1`, `U11-lesson-2`, `U11-target`, `U11-explore` (`.yaml`, `.mp4`), `lessons.json`, `vocab.json` | 4 video Unit 11, thẻ từ của unit |
| `books/book_english_unlimited_a2_elemetary/work/subs.json` | Phụ đề và lời chép |
| `agents/tests/test_lesson_video.py`, `tests/web/book.e2e.mjs` | `U11` trong `A2_ANSWERS_AFTER`; thẻ A2 47 video, Unit 11 bốn nút |
| `docs/agent-hoc-tap/` `08-giai-doan-0-a1-a2.md`, `04-checklist.md`, `README.md`; `CLAUDE.md` | Đợt 66 |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn |
| `cd agents && python -m pytest -q` | 196 passed, 5 skipped (chạy sáu phần song song) |
| `node --test "tests/web/*.test.mjs"` | 27 pass |
| `node tests/web/book.e2e.mjs` | E2E OK |
| `python -m lesson_video check` (4 kịch bản) | Hợp lệ, không có ⚠ |

## Đợt 65 — 02/01/2027: Giai đoạn 0 (English Unlimited A2) Unit 10 · Getting together — video bài giảng

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 64 (đã lên `main`). Checklist P2-102 (và P2-53); chi tiết ở
[08-giai-doan-0-a1-a2.md](08-giai-doan-0-a1-a2.md) mục 5, 6.6–6.10.

### Yêu cầu

Người học: "tiếp tục cho đến hết cuốn sách" — làm tiếp các unit còn lại của English Unlimited A2 Elementary, xong unit nào đẩy `main` unit đó. Đợt này:
Unit 10 (sách in tr. 82–88, 123).

### Đã làm

- **`U10-lesson-1`** (13:24): tám đoạn phim (3.1), trọng âm tám loại phim, phim bạn thích; chương trình The Picture House đọc trọn (mỗi phim một cảnh, khung đỏ theo câu), phim của từng ngày, phim nào cho bạn; Jon và Mia rủ nhau đi xem phim (3.2), ba nhóm câu rủ – đồng ý – từ chối, cùng chọn phim, bốn câu hỏi về phim.
- **`U10-lesson-2`** (11:20): email và sáu tin nhắn của Jon và Kimiko (xếp thứ tự), ai làm gì; cuộc gọi sau phim (3.3, hai lượt, rồi bốn đoạn có đáp án); hiện tại tiếp diễn nói về việc đã hẹn, at / on / in / this / next, ghi chú của Jon và sổ hẹn của Kimiko (tr. 123); danh từ ghép (3.4–3.5); hẹn nhau đi uống cà phê.
- **`U10-target`** (7:08): xem phim ở nhà; Reeta, Jane và Matthew hẹn một buổi xem phim (3.6), bốn cặp câu hỏi – trả lời về phim; Mai, Tom và Emma chọn ngày, chỗ, phim; người học tự hẹn.
- **`U10-explore`** (15:00): Keyword about với chủ đề và con số (3.7, tám câu đố 3.8); 12 ký hiệu nguyên âm (3.9), đọc phiên âm (3.10), từ cùng nguyên âm; ba email và năm tin nhắn xếp thứ tự, lời mời – trả lời – cảm ơn, viết ngắn trong tin nhắn, ba thư mẫu của Mai và Tom.
- **Phụ đề audio**: soát 3.1–3.10 (152 câu) vào `work/subs.json`, ghi `sub` bằng `subs --write`; **từ A2**: 14 từ của unit ở cảnh `words`
  của bốn video (3, 4, 3, 4), cũng là thẻ từ của unit trong tab Sách.
- Không làm được hoặc làm khác sách: lời ghi tr. 155 (nghe lại để kiểm tra); đáp án bài từ cùng nguyên âm tr. 127 (suy ra từ phiên âm từ điển); Grammar reference tr. 139; một câu nói nhanh trong đoạn phim hài của 3.1 nghe không rõ (phụ đề ghi dấu …).
- Mỗi video dựng xong được đo khoảng lặng bằng ffmpeg, xem khung hình và nghe lại bằng ASR để so với kịch bản.

### File

| File | Thay đổi |
|---|---|
| `books/book_english_unlimited_a2_elemetary/lessons/` `U10-lesson-1`, `U10-lesson-2`, `U10-target`, `U10-explore` (`.yaml`, `.mp4`), `lessons.json`, `vocab.json` | 4 video Unit 10, thẻ từ của unit |
| `books/book_english_unlimited_a2_elemetary/work/subs.json` | Phụ đề và lời chép |
| `agents/tests/test_lesson_video.py`, `tests/web/book.e2e.mjs` | `U10` trong `A2_ANSWERS_AFTER`; thẻ A2 43 video, Unit 10 bốn nút |
| `docs/agent-hoc-tap/` `08-giai-doan-0-a1-a2.md`, `04-checklist.md`, `README.md`; `CLAUDE.md` | Đợt 65 |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn |
| `cd agents && python -m pytest -q` | 195 passed, 5 skipped (chạy sáu phần song song) |
| `node --test "tests/web/*.test.mjs"` | 27 pass |
| `node tests/web/book.e2e.mjs` | E2E OK |
| `python -m lesson_video check` (4 kịch bản) | Hợp lệ, không có ⚠ |

## Đợt 64 — 02/01/2027: Giai đoạn 0 (English Unlimited A2) Unit 9 · Getting around — video bài giảng

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 63 (đã lên `main`). Checklist P2-101 (và P2-53); chi tiết ở
[08-giai-doan-0-a1-a2.md](08-giai-doan-0-a1-a2.md) mục 5, 6.6–6.10.

### Yêu cầu

Người học: "tiếp tục cho đến hết cuốn sách" — làm tiếp các unit còn lại của English Unlimited A2 Elementary, xong unit nào đẩy `main` unit đó. Đợt này:
Unit 9 (sách in tr. 74–80).

### Đã làm

- **`U09-lesson-1`** (16:06): năm câu trả lời của Vijay về đi lại, tám phương tiện (2.47), bạn đi bằng gì; Vijay và Meera ở Lucknow (2.48: hai lượt, đúng / sai, nghe lại năm đoạn); câu hỏi khi cần thông tin chia bốn nhóm, ba hội thoại (2.49), trọng âm câu và /ə/; hỏi đường ở thành phố lạ.
- **`U09-lesson-2`** (11:28): bài "One-wheeled wonder" đọc trọn (khung đỏ theo câu): vì sao Joe Marshall đi xe một bánh, ai nghĩ gì; so sánh hơn và so sánh nhất (bảng, 2.50, bảy tính từ, năm hội thoại đổi tính từ); bài của Jaynie, tám giới từ chỉ hướng với tranh A–H, tả một quãng đường bạn thích.
- **`U09-target`** (8:45): vé xe của Vijay, Vijay mua vé (2.51: chọn từ đúng, nối sáu câu hỏi với câu trả lời, nhắc theo), năm câu hỏi mới; hai hội thoại mua vé tàu và vé xe ở Việt Nam, rồi người học mua vé.
- **`U09-explore`** (17:34): Keyword get (nhận, mua; đến, đi bằng); giao thông ở Amsterdam và Dubai (2.52: thành phố nào, nói gì về sáu thứ, nối câu), nơi bạn sống; Vijay và Sara hẹn gặp (2.53–2.54), cụm để kiểm tra, tự sửa, sửa người khác, tóm tắt; từ được nhấn (2.55), tập sửa và kiểm tra thông tin.
- **Phụ đề audio**: soát 2.47–2.55 (160 câu) vào `work/subs.json`, ghi `sub` bằng `subs --write`; **từ A2**: 32 từ của unit ở cảnh `words`
  của bốn video (10, 12, 3, 7), cũng là thẻ từ của unit trong tab Sách.
- Không làm được hoặc làm khác sách: lời ghi tr. 154–155 (trọng âm và /ə/ của hội thoại 1, hai từ nhấn mạnh trong 2.55 suy ra từ audio); thẻ đóng vai tr. 127, 129 (thay bằng hội thoại mới giữa Mai và Tom); Grammar reference tr. 138; bài nghe 2a tr. 74 in nhầm số audio 2.49, đúng là 2.48.
- Mỗi video dựng xong được đo khoảng lặng bằng ffmpeg, xem khung hình và nghe lại bằng ASR để so với kịch bản.

### File

| File | Thay đổi |
|---|---|
| `books/book_english_unlimited_a2_elemetary/lessons/` `U09-lesson-1`, `U09-lesson-2`, `U09-target`, `U09-explore` (`.yaml`, `.mp4`), `lessons.json`, `vocab.json` | 4 video Unit 9, thẻ từ của unit |
| `books/book_english_unlimited_a2_elemetary/work/subs.json` | Phụ đề và lời chép |
| `agents/tests/test_lesson_video.py`, `tests/web/book.e2e.mjs` | `U09` trong `A2_ANSWERS_AFTER`; thẻ A2 39 video, Unit 9 bốn nút |
| `docs/agent-hoc-tap/` `08-giai-doan-0-a1-a2.md`, `04-checklist.md`, `README.md`; `CLAUDE.md` | Đợt 64 |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn |
| `cd agents && python -m pytest -q` | 194 passed, 5 skipped (chạy sáu phần song song) |
| `node --test "tests/web/*.test.mjs"` | 27 pass |
| `node tests/web/book.e2e.mjs` | E2E OK |
| `python -m lesson_video check` (4 kịch bản) | Hợp lệ, không có ⚠ |

## Đợt 63 — 02/01/2027: Giai đoạn 0 (English Unlimited A2) Unit 8 · What's she like? — video bài giảng

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 62 (đã lên `main`). Checklist P2-100 (và P2-53); chi tiết ở
[08-giai-doan-0-a1-a2.md](08-giai-doan-0-a1-a2.md) mục 5, 6.6–6.10.

### Yêu cầu

Người học: "tiếp tục cho đến hết cuốn sách" — làm tiếp các unit còn lại của English Unlimited A2 Elementary, xong unit nào đẩy `main` unit đó. Đợt này:
Unit 8 (sách in tr. 66–72).

### Đã làm

- **`U08-lesson-1`** (14:21): từ về gia đình chia ba nhóm nam, nữ, cả hai (2.35), Onyinye kể về gia đình (2.36: nối câu hỏi, điền bảy câu), kể về nhà bạn; âm /ə/ trong bốn cụm từ (2.37); bài "How we met" của Vikram Seth đọc trọn (khung đỏ theo câu), phần của Ed Smith (Mai kể lại); tính từ tính cách (2.38), năm người trong đời bạn.
- **`U08-lesson-2`** (11:12): ba ảnh A–C (tóc giả, đá quý, nốt ruồi trang điểm …), bài "Changing image" đọc trọn, thời trang và bạn; từ tả ngoại hình, tả một người nổi tiếng; have got (2.39: nghe, điền, nhắc theo), đoán người trong ảnh ở đâu, thời nào.
- **`U08-target`** (10:28): năm người trong ảnh tr. 70; Lesley kể về bà Sybil (2.40, hai lượt, rồi sáu đoạn có đáp án); chín câu về quan hệ chia ba nhóm (2.41); Tom kể về ông, Mai kể về bà, rồi người học kể về người mình ngưỡng mộ.
- **`U08-explore`** (11:55): Keyword like (bốn nghĩa); ký hiệu phiên âm phụ âm (2.42–2.44), viết và đọc phiên âm; bài "First borns are more ambitious" và bốn ý kiến trên trang web đọc trọn; so, cụm nêu ý kiến, hai bài đăng mẫu, bạn có đồng ý không.
- **Phụ đề audio**: soát 2.35–2.44 (108 câu) vào `work/subs.json`, ghi `sub` bằng `subs --write`; **từ A2**: 18 từ của unit ở cảnh `words`
  của bốn video (6, 5, 4, 3), cũng là thẻ từ của unit trong tab Sách.
- Không làm được hoặc làm khác sách: bài của Ed Smith ở tr. 126 (Mai kể lại theo Teacher's Book); lời ghi tr. 153–154 (nghe lại từng đoạn để kiểm tra); bảng âm tr. 160 và từ điển tr. 146 (dùng từ điển của người học); câu b của bài 3a tr. 70 xếp nhóm 2 theo audio 2.41, Teacher's Book in nhóm 3.
- Mỗi video dựng xong được đo khoảng lặng bằng ffmpeg, xem khung hình và nghe lại bằng ASR để so với kịch bản.

### File

| File | Thay đổi |
|---|---|
| `books/book_english_unlimited_a2_elemetary/lessons/` `U08-lesson-1`, `U08-lesson-2`, `U08-target`, `U08-explore` (`.yaml`, `.mp4`), `lessons.json`, `vocab.json` | 4 video Unit 8, thẻ từ của unit |
| `books/book_english_unlimited_a2_elemetary/work/subs.json` | Phụ đề và lời chép |
| `agents/tests/test_lesson_video.py`, `tests/web/book.e2e.mjs` | `U08` trong `A2_ANSWERS_AFTER`; thẻ A2 35 video, Unit 8 bốn nút |
| `docs/agent-hoc-tap/` `08-giai-doan-0-a1-a2.md`, `04-checklist.md`, `README.md`; `CLAUDE.md` | Đợt 63 |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn |
| `cd agents && python -m pytest -q` | 193 passed, 5 skipped (chạy sáu phần song song) |
| `node --test "tests/web/*.test.mjs"` | 27 pass |
| `node tests/web/book.e2e.mjs` | E2E OK |
| `python -m lesson_video check` (4 kịch bản) | Hợp lệ, không có ⚠ |

## Đợt 62 — 02/01/2027: Giai đoạn 0 (English Unlimited A2) Unit 7 · Work-life balance — video bài giảng

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 61 (đã lên `main`). Checklist P2-99 (và P2-53); chi tiết ở
[08-giai-doan-0-a1-a2.md](08-giai-doan-0-a1-a2.md) mục 5, 6.6–6.10.

### Yêu cầu

Người học: "tiếp tục cho đến hết cuốn sách" — làm tiếp các unit còn lại của English Unlimited A2 Elementary, xong unit nào đẩy `main` unit đó. Đợt này:
Unit 7 (sách in tr. 58–64).

### Đã làm

- **`U07-lesson-1`** (15:28): năm ảnh nghề và môn học, hợp nghề gì, full-time / part-time, thay từ (2.23), năm câu về việc làm và việc học; tiếng động trong đời Pete và Dagmara (2.24), bài báo "So what do you do all day?" đọc trọn (khung đỏ theo câu), ai cân bằng tốt hơn; spend + thời gian; tuần của Dorien (2.25) và tuần của bạn.
- **`U07-lesson-2`** (13:09): điện thoại của bạn; năm cuộc gọi của Dean (2.26: xếp thứ tự, nói với ai); ba cách nói mình đang bận; âm /ə/ trong hội thoại (2.27); bốn cuộc gọi phải từ chối; hiện tại tiếp diễn (2.28), tả hai ảnh Dean, dạo này bạn làm gì, kể về bạn mình.
- **`U07-target`** (8:50): tìm trong ba ảnh, Dmitri và Liam ở bữa tiệc (2.29, hai lượt, rồi năm câu có đáp án), hiện tại đơn hay tiếp diễn, cụm từ design / work on / have meetings with / go to / read, write; bài mẫu của Tom và Mai, đổi việc với ai.
- **`U07-explore`** (13:46): Keyword of (số lượng, nơi chốn, thời gian); hai kiểu nơi làm việc (2.30: ai nói câu nào), nơi bạn làm việc; nói khi không chắc (2.31, lời thoại tr. 64, 2.32): I don't know exactly, maybe, about, probably; hỏi – đáp với con số.
- **Phụ đề audio**: soát 2.23–2.32 (120 câu) vào `work/subs.json`, ghi `sub` bằng `subs --write`; **từ A2**: 32 từ của unit ở cảnh `words`
  của bốn video (14, 5, 3, 10), cũng là thẻ từ của unit trong tab Sách.
- **Chép lời** các track còn lại của CD2 (2.23–2.57) và CD3 (3.1–3.62) bằng `transcribe` cho các unit sau.
- **Dựng nhanh hơn**: đổi sang model Kokoro bản đầy đủ, đọc nhanh hơn bản q8 2,3 lần (file 08 mục 6.7).
- Không làm được hoặc làm khác sách: bài báo về Dagmara ở tr. 125 (Mai kể lại theo Teacher's Book và mục Notice so tr. 65); tranh bài Grammar 3 ở tr. 125, 129 (thay bằng hai ảnh Dean tr. 60); người gọi thứ tư trong 2.26 là "his daughter" theo trang sách, Teacher's Book ghi "his son".
- Mỗi video dựng xong được đo khoảng lặng bằng ffmpeg, xem khung hình và nghe lại bằng ASR để so với kịch bản.

### File

| File | Thay đổi |
|---|---|
| `books/book_english_unlimited_a2_elemetary/lessons/` `U07-lesson-1`, `U07-lesson-2`, `U07-target`, `U07-explore` (`.yaml`, `.mp4`), `lessons.json`, `vocab.json` | 4 video Unit 7, thẻ từ của unit |
| `books/book_english_unlimited_a2_elemetary/work/subs.json`, `work/transcripts/` 2.23–2.57, 3.1–3.62 | Phụ đề và lời chép |
| `agents/tests/test_lesson_video.py`, `tests/web/book.e2e.mjs` | `U07` trong `A2_ANSWERS_AFTER`; thẻ A2 31 video, Unit 7 bốn nút |
| `docs/agent-hoc-tap/` `08-giai-doan-0-a1-a2.md`, `04-checklist.md`, `README.md`; `CLAUDE.md` | Đợt 62; model Kokoro bản đầy đủ |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn |
| `cd agents && python -m pytest -q` | 192 passed, 5 skipped (chạy sáu phần song song) |
| `node --test "tests/web/*.test.mjs"` | 27 pass |
| `node tests/web/book.e2e.mjs` | E2E OK |
| `python -m lesson_video check` (4 kịch bản) | Hợp lệ, không có ⚠ |

## Đợt 61 — 02/01/2027: Giai đoạn 0 (English Unlimited A2) Unit 6 · What would you like? — video bài giảng

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 60 (đã lên `main`). Checklist P2-98 (và P2-53); chi tiết ở
[08-giai-doan-0-a1-a2.md](08-giai-doan-0-a1-a2.md) mục 5, 6.6–6.10.

### Yêu cầu

Người học: "làm video tiếp theo sách unlimited" — cuốn English Unlimited A2 Elementary đã có video Intro và Unit 1–5, nên làm Unit 6
(sách in tr. 50–56). Vẫn theo các yêu cầu cũ: xong unit nào đẩy `main` unit đó, đủ mọi bài tập trên trang, đáp án hiện tất cả một lần
sau khi làm, cuối mỗi video hiện hết từ A2, lời luôn hiện cả khi phát audio của sách, không khoảng lặng từ 3 giây.

### Đã làm

- **`U06-lesson-1`** (tr. 50–51, 18:18): Andrew và Dorien nói về mua sắm (2.15), sơ đồ trung tâm mua sắm (2.16), đi đâu để mua gì, Jon đi ba
  cửa hàng (2.17), bảy câu hỏi khi mua đồ, how much / how many, trọng âm câu hỏi (2.18), đóng vai khách và người bán, đoán cửa hàng.
- **`U06-lesson-2`** (tr. 52–53, 12:50): danh sách mua sắm, nói về món ăn, bài báo "Weird fruit and veg" đọc trọn, prefer / I'd rather / because /
  I think, danh từ đếm được và không đếm được, some / a lot of / much / many (2.19), năm câu về đồ ăn của mình.
- **`U06-target`** (tr. 54, 8:38): thực đơn ở quán ăn sân bay, Indra gọi món (2.20), ba cách gọi món, năm vai của bài 4a, đóng vai khách rồi người bán,
  đoán vai.
- **`U06-explore`** (tr. 55–56, 12:18): this / that / these / those và cụm từ với that, dùng từ điển (mục từ live), năm lời nhắn của gia đình Tim,
  lời nhờ và lời nhắc, and / but, viết ba lời nhắn.
- **Phụ đề audio**: chép lời 2.15–2.22 bằng `transcribe` (`work/transcripts/`), nghe lại từng đoạn để soát (bản quét không có phần Scripts),
  ghi 2.15–2.20 (104 câu) vào `work/subs.json`. Chỗ đoạn phát lại bắt đầu giữa câu thì tách câu, để phụ đề chỉ hiện lời đang nói.
- **Từ A2**: 44 từ của Unit 6 theo bảng từ English Profile của sách chia cho bốn video (9, 19, 8, 8), `wordlist --unit U06` báo `chưa hiện: 0`;
  các từ này cũng thành thẻ từ của unit trong tab Sách.
- **Lỗi gặp khi dựng**: máy mới, hai file giọng tải từ Hugging Face bị hỏng (giới hạn lượt tải) nên lần dựng đầu đọc bằng Flite. Đã xóa
  bản đó, lấy lại giọng từ gói npm `kokoro-js@1.2.1`, dựng bằng `--engine kokoro`. Ghi vào file 08 mục 6.7 và CLAUDE.md.
- Trang trong sách nhưng thiếu ở bản quét: lời bài nghe tr. 152–153 (thay bằng nghe lại từng cặp câu), mục từ match tr. 146, Grammar
  reference tr. 137 — ghi ở đầu từng kịch bản.
- Mỗi video dựng xong được đo khoảng lặng bằng ffmpeg, xem khung hình và nghe lại bằng ASR để so với kịch bản.

### File

| File | Thay đổi |
|---|---|
| `books/book_english_unlimited_a2_elemetary/lessons/` `U06-lesson-1`, `U06-lesson-2`, `U06-target`, `U06-explore` (`.yaml`, `.mp4`), `lessons.json`, `vocab.json` | 4 video Unit 6, thẻ từ của unit |
| `books/book_english_unlimited_a2_elemetary/work/subs.json`, `work/transcripts/2.15`–`2.22` (`.json`, `.txt`) | Phụ đề và lời chép |
| `agents/tests/test_lesson_video.py` | `U06` trong bảng `A2_ANSWERS_AFTER`; video trong bảng phải là giọng Kokoro; từ Unit 6 lệnh `check` không được báo ⚠ và không có khoảng lặng từ 3 giây |
| `tests/web/book.e2e.mjs` | Thẻ A2 27 video; Unit 6 bốn nút (Listening, Reading, Speaking, Explore) |
| `docs/agent-hoc-tap/08-giai-doan-0-a1-a2.md` | Mục 5, 6.6 (cách đọc), 6.7 (lỗi đã gặp), 6.8 (độ phủ), 6.9, 6.10 |
| `docs/agent-hoc-tap/04-checklist.md` | P2-98; đợt 61 ở P2-53 |
| `docs/agent-hoc-tap/README.md`, `agents/README.md`, `CLAUDE.md` | Đợt 61; dựng bằng `--engine kokoro` |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn |
| `cd agents && python -m pytest -q` | 191 passed, 5 skipped (chạy sáu phần cùng lúc) |
| `node --test "tests/web/*.test.mjs"` | 27 passed |
| `node tests/web/book.e2e.mjs` | E2E OK (thẻ A2 27 video; Unit 6 bốn nút; phiên Unit 6 mở đúng trang in 50 và track 2.15–2.18) |
| `python -m lesson_video check` / `phonemes` (4 kịch bản) | Hợp lệ, không câu nào cần sửa cách đọc |

### Còn lại

- Giai đoạn 0: Unit 7–14 chưa có video (Unit 7 · Work-life balance là unit kế tiếp); Intro và Unit 1–2 còn theo khuôn cũ.

## Đợt 60 — 31/12/2026: IELTS Target 5.0 Unit 15 · Society — video bài giảng

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 59 (đã lên `main`). Xong phần nào thì đưa lên `main`. Đã lên: Speaking & Vocabulary, Listening, Reading, Writing, Consolidation, Exam practice: Listening, Exam practice: Reading, Exam practice: Writing — đủ 28 video.
Checklist P2-97 (và P2-33); chi tiết ở [06-video-bai-giang.md](06-video-bai-giang.md) mục 3l, 4, 8.11.

### Yêu cầu

Người học: "tiếp tục" (sau báo cáo cuối của Unit 14 — làm tiếp Unit 15 · Society, sách in tr. 186–199). Vẫn theo các yêu cầu cũ: xong tới
đâu đẩy `main` tới đó, không sửa video cũ, không khoảng lặng từ 3 giây, lời luôn hiện (cả khi phát audio của sách), hình trong sách ở
mọi video, đáp án hiện sau.

### Đã làm

- **`U15-speaking-1`** (tr. 186, 6:26): social issue, sáu vấn đề và sáu đoạn báo, từ khóa, danh từ – tính từ.
- **`U15-speaking-2`** (tr. 186, 5:26): bốn câu hỏi thảo luận, nói về vấn đề mà không quá lời, phản hồi trong nhóm, nêu lý
  do.
- **`U15-speaking-3`** (tr. 186–187, 5:31): tám tội danh, bốn kiểu lấy cắp, nghe – viết tám từ, rob hay steal.
- **`U15-speaking-4`** (tr. 187, 5:41): hình phạt, bị động ở tương lai, hình phạt nào hợp với tội nào.
- **`U15-speaking-5`** (tr. 187, 6:26): nối âm, giải thích khi quên từ (Track 155–156 không có file: các giọng đọc lại).
- **`U15-listening-1`** (tr. 188, 8:58): ảnh, đoán trước, sáu từ, Track 157 phát trọn có phụ đề, so với ý của mình.
- **`U15-listening-2`** (tr. 188–189, 5:24): sáu câu hỏi về phiếu trả lời, Exam tip, thi trên giấy và trên máy, sáu lỗi
  khi chép.
- **`U15-listening-3`** (tr. 188, 6:45): phần 1 của Track 157 phát lại, câu 1–7, chấm phiếu của một học viên.
- **`U15-listening-4`** (tr. 189, 6:37): phần 2 của Track 157 phát lại, đoạn tóm tắt câu 1–8 theo Answer key kèm nghe lại.
- **`U15-listening-5`** (tr. 189, 6:44): câu 9–10 theo Answer key kèm nghe lại, chép vào phiếu, tự chấm điểm.
- **`U15-reading-1`** (tr. 190, 5:20): ảnh ở văn phòng, bảy từ về bắt nạt, sáu tình huống có phải bắt nạt không.
- **`U15-reading-2`** (tr. 190–191, 6:29): phiếu trả lời bài Đọc, đoạn trích và năm câu hỏi, chấm phiếu của một học viên,
  Exam tip.
- **`U15-reading-3`** (tr. 191–192, 5:51): đọc trọn trang thông tin về bắt nạt nơi làm việc, câu 1–6 theo Answer key kèm
  câu làm chứng.
- **`U15-reading-4`** (tr. 192, 5:13): đoạn tóm tắt câu 7–12 theo Answer key kèm câu làm chứng, tự chấm điểm trên 12.
- **`U15-reading-5`** (tr. 192, 5:14): mỗi người chọn năm cụm từ rồi đố nhau, bị động với being.
- **`U15-writing-1`** (tr. 193, 5:05): bốn ảnh và bốn vấn đề của thị trấn, lý do, cách giải quyết.
- **`U15-writing-2`** (tr. 193, 5:37): đề viết thư khuyên, giọng thư, mở bài, kết bài, thân bài.
- **`U15-writing-3`** (tr. 194 và Answer key tr. 273, 5:32): câu 1–4 của lá thư, vì sao các câu kia không dùng, nói cho
  nhẹ.
- **`U15-writing-4`** (tr. 194 và Answer key tr. 273, 5:51): câu 5–10 của lá thư, trọn thư mẫu, từ nối.
- **`U15-consolidation-1`** (tr. 195, 5:07): giải thích tám từ mà không nói chính từ đó.
- **`U15-consolidation-2`** (tr. 195, 5:05): hai thẻ đề Phần 2 về vấn đề xã hội, hai bài nói mẫu.
- **`U15-consolidation-3`** (tr. 195, 5:16): ô chữ mười từ, chính tả tám từ, sáu câu sai và lý do.
- **`U15-exam-listening-1`** (tr. 196, 5:58): cuộc gọi về graffiti, câu 1–5 (Track 160 không có file: hai giọng đọc lại).
- **`U15-exam-listening-2`** (tr. 196, 6:11): cuộc gọi về rác (Track 160 đọc lại), câu 6–10, chép vào phiếu trả lời.
- **`U15-exam-reading-1`** (tr. 197, 7:02): đọc trọn bài về nhà tù, nối sáu đoạn với tiêu đề, câu làm chứng.
- **`U15-exam-reading-2`** (tr. 197–198, 5:10): câu 7–10, bốn cách mất điểm, phiếu trả lời, tám từ và tóm tắt bài đọc.
- **`U15-exam-writing-1`** (tr. 198, 5:22): từ khóa của đề 250 từ, ảnh, ý từ bài đọc và ý kiến của ba người.
- **`U15-exam-writing-2`** (tr. 198–199 và bài mẫu ở Answer key tr. 273–274, 6:30): dàn bài, bài mẫu từng đoạn, danh sách
  tự soát, ôn Unit 15.
- **Công cụ** (`agents/lesson_video/slides.py`): nhãn số La Mã "viii." dính vào chữ ở cột đáp án của cảnh `pairs` (gặp khi
  xem trước `U15-exam-reading-1`, mười tiêu đề i–x) → thêm `option_dx`: có nhãn dài hơn một ký tự thì cả cột chữ lùi theo
  nhãn dài nhất; nhãn một chữ cái giữ nguyên chỗ cũ nên video đã dựng không đổi. Thêm test
  `test_roman_numeral_option_labels_do_not_touch_the_text`.
- **Phụ đề audio**: chép lời U15-L1B, U15-L2B, U15-L3A bằng `transcribe` (`work/transcripts/`), soát với Tapescript (tr.
  311–312) vào `work/subs.json`, ghi `sub` bằng `subs --write`.
- **Answer key** của unit này có Listening 3A, Reading 3A, Writing 3B và bài mẫu Exam practice Writing; phần còn lại (kể
  cả Exam practice Listening, Reading) suy ra, ghi ở đầu từng kịch bản.
- Mỗi video dựng xong được đo khoảng lặng bằng ffmpeg, xem khung hình và nghe lại bằng ASR để so với kịch bản.

### File

| File | Thay đổi |
|---|---|
| `books/ielts_target_5_0/lessons/` `U15-speaking-1`, `U15-speaking-2`, `U15-speaking-3`, `U15-speaking-4`, `U15-speaking-5`, `U15-listening-1`, `U15-listening-2`, `U15-listening-3`, `U15-listening-4`, `U15-listening-5`, `U15-reading-1`, `U15-reading-2`, `U15-reading-3`, `U15-reading-4`, `U15-reading-5`, `U15-writing-1`, `U15-writing-2`, `U15-writing-3`, `U15-writing-4`, `U15-consolidation-1`, `U15-consolidation-2`, `U15-consolidation-3`, `U15-exam-listening-1`, `U15-exam-listening-2`, `U15-exam-reading-1`, `U15-exam-reading-2`, `U15-exam-writing-1`, `U15-exam-writing-2` (`.yaml`, `.mp4`), `lessons.json` | 28 video Unit 15 |
| `books/ielts_target_5_0/work/subs.json`, `work/transcripts/U15-L1B`, `U15-L2B`, `U15-L3A` (`.json`, `.txt`) | Phụ đề Track 157–159 |
| `agents/lesson_video/slides.py` | `option_dx`: cột đáp án của cảnh `pairs` lùi theo nhãn dài (số La Mã) |
| `agents/tests/test_lesson_video.py` | Test video Unit 15 (hàm soát chung của Unit 7–14, khoảng lặng đo bằng ffmpeg, phụ đề so với bản chép lời); test nhãn số La Mã |
| `tests/web/book.e2e.mjs` | Thẻ Unit 15: số nút video, các nhóm, từ 5 phút, nút video mở đúng phiên |
| `docs/agent-hoc-tap/06-video-bai-giang.md` | Mục 3l mới, mục 4, mục 8.11, mục 9.4 |
| `docs/agent-hoc-tap/04-checklist.md` | P2-97; đợt 60 ở P2-33 |
| `docs/agent-hoc-tap/README.md`, `CLAUDE.md` | Đợt 60 |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn |
| `cd agents && python -m pytest -q` | 190 passed, 5 skipped (chạy sáu phần cùng lúc) |
| `node --test "tests/web/*.test.mjs"` | 27 passed |
| `node tests/web/book.e2e.mjs` | E2E OK (thẻ Unit 15: 28 nút video, nút video mở đúng phiên) |
| `python -m lesson_video check` / `phonemes` (28 kịch bản) | Hợp lệ, không câu nào cần sửa cách đọc |

## Đợt 59 — 26/12/2026: IELTS Target 5.0 Unit 14 · Technology — video bài giảng

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 58 (đã lên `main`). Xong phần nào thì đưa lên `main`. Đã lên: Speaking & Vocabulary, Listening, Reading, Writing, Consolidation, Exam practice: Writing — đủ 19 video.
Checklist P2-96 (và P2-33); chi tiết ở [06-video-bai-giang.md](06-video-bai-giang.md) mục 3k, 4, 8.10.

### Yêu cầu

Người học: "Làm Unit 14" (Unit 14 · Technology, sách in tr. 174–185). Vẫn theo các yêu cầu cũ: xong tới đâu đẩy `main` tới đó,
không sửa video cũ, không khoảng lặng từ 3 giây, lời luôn hiện (cả khi phát audio của sách), hình trong sách ở mọi video, đáp án
hiện sau.

### Đã làm

- **`U14-speaking-1`** (tr. 174, 6:05): mười ba đồ vật và tranh, bốn từ chỉ máy móc, necessity – luxury, ba người bàn chọn
  hai món có thể bỏ.
- **`U14-speaking-2`** (tr. 175, 5:14): that / for + -ing / use … to, năm lỗi, trò đoán đồ vật, trọng âm đổi theo dạng từ
  (Track 147 không có file: đọc lại).
- **`U14-speaking-3`** (tr. 175, 5:03): năm động từ và mẫu câu, một ngày của Mai, affect – effect, hội thoại mẫu.
- **`U14-speaking-4`** (tr. 175, 7:36): bốn câu hỏi Phần 3, bốn người trả lời (Track 148–149 không có file: bốn giọng đọc
  lại), bốn cách đưa ví dụ.
- **`U14-listening-1`** (tr. 176, 5:18): tiếng mẹ đẻ, giọng nói, từ Anh – Mỹ, bốn phát minh và bốn nước.
- **`U14-listening-2`** (tr. 176, 7:41): Track 150 phát trọn có phụ đề, manh mối cho biết người nói từ đâu, giọng nào nặng
  nhất (Track 151), năm câu đúng / sai.
- **`U14-listening-3`** (tr. 176–177, 9:18): Track 152 phần đầu có phụ đề, câu 1–11 theo Answer key kèm nghe lại câu làm
  chứng; câu 10 đáp án in hai từ dù đề bảo một từ.
- **`U14-listening-4`** (tr. 177, 8:33): Track 152 phần sau có phụ đề, câu 12–20 theo Answer key kèm nghe lại, tự chấm
  điểm và bốn cách tăng điểm.
- **`U14-reading-1`** (tr. 178–179, 6:31): cấu trúc bài thi Đọc, Exam tip về thời gian, chia mười phút cho sáu bước.
- **`U14-reading-2`** (tr. 179, 6:56): đọc trọn hướng dẫn an toàn máy rửa bát, tám câu theo Answer key kèm câu làm chứng.
- **`U14-reading-3`** (tr. 180, 7:19): đọc trọn quy định viết e-mail, bảy câu True / False / Not Given theo Answer key.
- **`U14-reading-4`** (tr. 180, 5:25): tự đánh giá hai bài đọc, sáu cụm từ có giới từ của Key vocabulary in context.
- **`U14-writing-1`** (tr. 181, 6:35): hai đề viết và số từ, từ khóa, ý đồng ý và không đồng ý, bài viết quá ngắn.
- **`U14-writing-2`** (tr. 182 và Answer key tr. 272–273, 6:17): sáu câu thêm vào bài viết, đọc lại cả bài, Exam tip.
- **`U14-writing-3`** (tr. 182, 5:28): thêm một câu ví dụ của mình, bốn cách viết dài hơn mà không lạc đề.
- **`U14-consolidation-1`** (tr. 183, 5:18): bốn câu nói tiếp, hai thẻ đề Phần 2 về máy móc, hai bài nói mẫu.
- **`U14-consolidation-2`** (tr. 183, 5:25): chính tả sáu từ, tám câu hỏi về đồ dùng, sáu câu sai và lý do.
- **`U14-exam-writing-1`** (tr. 184, 5:37): câu hỏi về xem TV, ba ảnh, từ khóa của đề 250 từ, gom ý.
- **`U14-exam-writing-2`** (tr. 184–185 và bài mẫu ở Answer key tr. 273, 5:22): dàn bài, bài mẫu từng đoạn, danh sách tự
  soát.
- **Cảnh `match` nhiều hơn mười mục** (`slides.py › match_fit`): hình tròn và chữ thu theo chiều cao hàng, có test; video
  cũ (tới mười mục) không đổi.
- **`phonemes`** không còn báo ⚠ nhầm cho danh từ "working lives", "daily lives", "the use of", "during use" và tính từ
  "very close"; động từ vẫn báo, có test.
- **`check`** không báo thiếu phông cho đáp án ✓ / ✗ của cảnh `match` (vẽ bằng phông có ký hiệu); ✓ ở chỗ khác vẫn báo, có
  test.
- **Phụ đề audio**: chép lời U14-L1D, U14-L1E, U14-L2A bằng `transcribe` (`work/transcripts/`), soát với Tapescript (tr.
  309–311) vào `work/subs.json`, ghi `sub` bằng `subs --write`.
- **Phần đọc nguyên văn** (hai bài đọc, bài viết trong sách, bài đủ và bài mẫu ở Answer key: 1.384 từ) được so từng chữ
  với trang sách, khớp hết; chỗ lệch chỉ là lỗi nhận dạng của OCR.
- **Answer key** của unit này có Listening 2A, Reading 3A–B, Writing 2C và bài mẫu Exam practice; phần còn lại suy ra, ghi
  ở đầu từng kịch bản.
- Mỗi video dựng xong được đo khoảng lặng bằng ffmpeg, xem khung hình và nghe lại bằng ASR để so với kịch bản.

### File

| File | Thay đổi |
|---|---|
| `books/ielts_target_5_0/lessons/` `U14-speaking-1`, `U14-speaking-2`, `U14-speaking-3`, `U14-speaking-4`, `U14-listening-1`, `U14-listening-2`, `U14-listening-3`, `U14-listening-4`, `U14-reading-1`, `U14-reading-2`, `U14-reading-3`, `U14-reading-4`, `U14-writing-1`, `U14-writing-2`, `U14-writing-3`, `U14-consolidation-1`, `U14-consolidation-2`, `U14-exam-writing-1`, `U14-exam-writing-2` (`.yaml`, `.mp4`), `lessons.json` | 19 video Unit 14 |
| `books/ielts_target_5_0/work/subs.json`, `work/transcripts/U14-L1D`, `U14-L1E`, `U14-L2A` (`.json`, `.txt`) | Phụ đề Track 150–152 |
| `agents/lesson_video/slides.py` | `match_fit`: cảnh `match` hơn mười mục; `scene_missing_glyphs` bỏ qua ✓ / ✗ của cảnh `match` |
| `agents/lesson_video/phonemes.py` | Luật live / lives bỏ qua "working lives", "daily lives"; luật close bỏ qua "very close"; luật use bỏ qua "the use of", "during use" |
| `agents/tests/test_lesson_video.py` | Test video Unit 14 (hàm soát chung của Unit 7–13, khoảng lặng đo bằng ffmpeg, phụ đề so với bản chép lời), test `match_fit`, phông ✓ / ✗, cách đọc lives / close |
| `tests/web/book.e2e.mjs` | Thẻ Unit 14: số nút video, các nhóm, từ 5 phút, nút video mở đúng phiên |
| `docs/agent-hoc-tap/06-video-bai-giang.md` | Mục 3k mới, mục 4, mục 8.10, mục 9.4 |
| `docs/agent-hoc-tap/04-checklist.md` | P2-96; đợt 59 ở P2-33 |
| `docs/agent-hoc-tap/README.md`, `CLAUDE.md` | Đợt 59 |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn |
| `cd agents && python -m pytest -q` | 188 passed, 5 skipped (chạy năm phần cùng lúc) |
| `node --test "tests/web/*.test.mjs"` | 27 passed |
| `node tests/web/book.e2e.mjs` | E2E OK (thẻ Unit 14: 19 nút video, nút video mở đúng phiên) |
| `python -m lesson_video check` / `phonemes` (19 kịch bản) | Hợp lệ, không câu nào cần sửa cách đọc |

## Đợt 58 — 25–26/12/2026: IELTS Target 5.0 Unit 13 · Construction — video bài giảng

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 57 (đã lên `main`). Xong phần nào thì đưa lên `main`. Đã lên: Speaking & Vocabulary, Listening, Reading, Writing, Consolidation, Exam practice: Reading — đủ 17 video.
Checklist P2-95 (và P2-33); chi tiết ở [06-video-bai-giang.md](06-video-bai-giang.md) mục 3j, 4, 8.9.

### Yêu cầu

Người học: "tiếp tục", trả lời câu hỏi có làm tiếp Unit 13 · Construction (sách in tr. 162–173) không. Vẫn theo các yêu cầu cũ: xong
tới đâu đẩy `main` tới đó, không sửa video cũ, không khoảng lặng từ 3 giây, lời luôn hiện (cả khi phát audio của sách), hình trong
sách ở mọi video, đáp án hiện sau.

### Đã làm

- **`U13-speaking-1`** (tr. 162, 6:15): sáu kiểu nhà và sáu ảnh, các từ tô vàng về nhà ở, tầng nhà Anh – Mỹ – Việt Nam,
  sáu câu đố phòng nào.
- **`U13-speaking-2`** (tr. 162–163, 5:28): there is / are và have / has, năm lỗi hay gặp, Tom và Mai trả lời mười hai câu
  hỏi về căn hộ của mình, Exam tip.
- **`U13-speaking-3`** (tr. 163, 5:12): sơ đồ con phố và tòa chung cư, tám cụm chỉ chỗ, sáu câu điền, ba người kể về hàng
  xóm.
- **`U13-speaking-4`** (tr. 163, 7:03): bốn bạn tả nhà (Track 140–142 không có file: bốn giọng đọc lại), bốn cụm nối ý
  trái ngược, ngắt sau từ nối.
- **`U13-listening-1`** (tr. 164, 5:07): hai thẻ đề Phần 2 về công trình đẹp và xấu, ghi chú một phút, hai bài nói mẫu,
  đoán về Taj Mahal.
- **`U13-listening-2`** (tr. 164–165, 8:40): Track 143 phát trọn có phụ đề, tám đáp án kèm nghe lại câu, chính tả: tự đánh
  giá, Exam tip, sáu quy tắc.
- **`U13-listening-3`** (tr. 165, 10:17): Track 144 phát trọn có phụ đề, tám đáp án theo Answer key kèm nghe lại câu, tám
  từ mới, năm động từ của Key vocabulary.
- **`U13-reading-1`** (tr. 166–167, 7:40): bản đồ và ảnh đập Aswan, sáu từ theo chủ đề, đọc bài dài thế nào, hai Exam tip.
- **`U13-reading-2`** (tr. 167–168, 9:36): đọc trọn bài The Aswan High Dam, bảy đề mục theo Answer key và vì sao ba đề mục
  kia thừa, Question-type tip.
- **`U13-reading-3`** (tr. 168, 6:25): năm con số trên bản đồ, năm ý lợi – hại theo Answer key kèm câu làm chứng, tự đánh
  giá, tám từ mới.
- **`U13-writing-1`** (tr. 169, 5:53): thuê nhà, bốn từ tô vàng, các vấn đề của người thuê, Track 145 không có file (năm
  giọng đọc lại).
- **`U13-writing-2`** (tr. 169–170, 6:35): đề thư khiếu nại 150 từ, từ khóa, bốn câu hỏi, thư của một bạn và nhận xét đúng
  của giáo viên.
- **`U13-writing-3`** (tr. 170 và Answer key tr. 272, 8:03): sửa dấu câu, chữ hoa, chính tả của bốn đoạn thư, đọc lại cả
  thư đã sửa.
- **`U13-consolidation-1`** (tr. 171, 6:00): bốn thẻ đề Phần 2 về khu phố, nhà cửa, thành phố, bốn bài nói mẫu.
- **`U13-consolidation-2`** (tr. 171, 5:16): sáu cụm từ, năm đuôi từ, chính tả tám từ, sáu câu sai và lý do.
- **`U13-exam-reading-1`** (tr. 172–173, 7:52): đọc trọn bài The Oldest Building in the World?, mười từ mới, câu 1–4 kèm
  câu làm chứng.
- **`U13-exam-reading-2`** (tr. 172–173, 6:27): câu 5–9 (thông tin ở đoạn nào), câu 10–16 (bài tóm tắt), Exam tip, ôn lại
  Unit 13.
- **`phonemes` nhận ra danh từ "lives of"**: "the lives of people" đọc /laɪvz/ là đúng nên không còn ⚠; "He lives alone"
  vẫn báo, có test.
- **Phụ đề audio**: chép lời U13-L2B, U13-L3B bằng `transcribe` (`work/transcripts/`), soát với Tapescript (tr. 308–309)
  vào `work/subs.json`, ghi `sub` bằng `subs --write`.
- **Answer key** của unit này chỉ có Listening 3B, Reading 3B và Writing 3A–C; phần còn lại suy ra, ghi ở đầu từng kịch
  bản.
- Mỗi video dựng xong được đo khoảng lặng bằng ffmpeg, xem khung hình và nghe lại bằng ASR để so với kịch bản.

### File

| File | Thay đổi |
|---|---|
| `books/ielts_target_5_0/lessons/` `U13-speaking-1`, `U13-speaking-2`, `U13-speaking-3`, `U13-speaking-4`, `U13-listening-1`, `U13-listening-2`, `U13-listening-3`, `U13-reading-1`, `U13-reading-2`, `U13-reading-3`, `U13-writing-1`, `U13-writing-2`, `U13-writing-3`, `U13-consolidation-1`, `U13-consolidation-2`, `U13-exam-reading-1`, `U13-exam-reading-2` (`.yaml`, `.mp4`), `lessons.json` | 17 video Unit 13 |
| `books/ielts_target_5_0/work/subs.json`, `work/transcripts/U13-L2B`, `U13-L3B` (`.json`, `.txt`) | Phụ đề Track 143, 144 |
| `agents/lesson_video/phonemes.py` | Luật live / lives bỏ qua danh từ trong "the lives of …" |
| `agents/tests/test_lesson_video.py` | Test video Unit 13 (hàm soát chung của Unit 7–12, khoảng lặng đo bằng ffmpeg, phụ đề so với bản chép lời) |
| `tests/web/book.e2e.mjs` | Thẻ Unit 13: số nút video, các nhóm, từ 5 phút, nút video mở đúng phiên |
| `docs/agent-hoc-tap/06-video-bai-giang.md` | Mục 3j mới, mục 4, mục 8.9, mục 9.4 |
| `docs/agent-hoc-tap/04-checklist.md` | P2-95; đợt 58 ở P2-33 |
| `docs/agent-hoc-tap/README.md`, `CLAUDE.md` | Đợt 58 |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn |
| `cd agents && python -m pytest -q` | 186 passed, 5 skipped (chạy năm phần cùng lúc) |
| `node --test "tests/web/*.test.mjs"` | 27 passed |
| `node tests/web/book.e2e.mjs` | E2E OK (thẻ Unit 13: 17 nút video, nút video mở đúng phiên) |
| `python -m lesson_video check` / `phonemes` (17 kịch bản) | Hợp lệ, không câu nào cần sửa cách đọc |

## Đợt 57 — 25/12/2026: IELTS Target 5.0 Unit 12 · Nature — video bài giảng

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 56 (đã lên `main`). Xong phần nào thì đưa lên `main`. Đã lên: Speaking & Vocabulary, Listening, Reading, Writing, Consolidation, Exam practice: Listening — đủ 18 video.
Checklist P2-94 (và P2-33); chi tiết ở [06-video-bai-giang.md](06-video-bai-giang.md) mục 3i, 4, 8.8.

### Yêu cầu

Người học: "Làm Unit 12" — Unit 12 · Nature (sách in tr. 150–161), unit thứ hai của Section 3. Vẫn theo các yêu cầu cũ: xong tới
đâu đẩy `main` tới đó, không sửa video cũ, không khoảng lặng từ 3 giây, lời luôn hiện (cả khi phát audio của sách), hình trong
sách ở mọi video, đáp án hiện sau.

### Đã làm

- **`U12-speaking-1`** (tr. 150, 7:29): weather – climate – season, bốn mùa, năm câu về khí hậu, mười câu thời tiết và năm
  ảnh, tính từ đi với danh từ thời tiết, năm câu hỏi nói.
- **`U12-speaking-2`** (tr. 151, 6:33): it is hay there is, Watch out!, tính từ khen – chê thời tiết, tả năm ảnh, kể thời
  tiết của một chuyến đi.
- **`U12-speaking-3`** (tr. 151, 7:57): bốn câu hỏi Phần 1, mỗi câu hai người trả lời (Track 126 không có file: các giọng
  đọc lại), Exam tip, nhiệt độ, đuôi -ture (Track 127 đọc lại).
- **`U12-listening-1`** (tr. 152, 9:54): đoán theo tranh, Track 128 và 130 phát có phụ đề, tám đáp án kèm nghe lại câu,
  will / likely / should / may, sáu cụm từ đời thường.
- **`U12-listening-2`** (tr. 152–153, 11:35): văn phong trang trọng – thân mật trên hai Tapescript, Exam tip, bốn đoạn của
  Track 132 phát trọn, nối đoạn với mô tả, năm cặp trang trọng – đời thường.
- **`U12-listening-3`** (tr. 153, 7:57): Extract 1 (bão cát) và Extract 2 (kỳ nghỉ ở Ai Cập): đọc đề, nghe lại, sáu đáp án
  theo Answer key kèm câu làm chứng, bảy từ mới.
- **`U12-listening-4`** (tr. 153, 9:29): Extract 3 (sơ đồ cơn bão) và Extract 4 (lũ), sáu đáp án theo Answer key,
  hurricane – typhoon – cyclone, tự đánh giá, Key vocabulary.
- **`U12-reading-1`** (tr. 154–155, 6:51): nói về động đất, ba đề mục và ba tranh, chín từ, đọc trọn ba đoạn trích đầu và
  nối với đề mục.
- **`U12-reading-2`** (tr. 154–155, 7:45): đọc trọn ba đoạn trích tiếp, nhận ra kiểu văn bản, Exam tip, chọn ba câu đúng
  về động đất (Answer key) và vì sao ba câu kia sai.
- **`U12-reading-3`** (tr. 156, 7:57): bài tóm tắt với khung từ, true / false / not given kèm câu làm chứng, false khác
  not given, tám động từ của Key vocabulary.
- **`U12-writing-1`** (tr. 157, 6:48): hai ảnh sư tử, tám từ về sở thú, phân tích đề 250 từ, bảng ý bốn cột.
- **`U12-writing-2`** (tr. 158, 7:37): đoán rồi nghe cuộc bàn luận về sở thú (Track 134 không có file: năm giọng đọc lại),
  mười một đáp án, câu để đồng ý và phản đối lịch sự.
- **`U12-writing-3`** (tr. 158 và Answer key tr. 271, 7:19): mở bài và kết bài có sẵn, xếp ý vào hai đoạn thân bài, tự
  viết, bài mẫu của sách, danh sách câu hỏi để so bài.
- **`U12-consolidation-1`** (tr. 159, 6:58): năm câu hỏi Phần 3 về môi trường, Track 135 không có file (năm giọng đọc
  lại), Exam tip, câu trả lời mẫu.
- **`U12-consolidation-2`** (tr. 159, 6:56): sáu câu hỏi từ vựng, năm câu có chữ gợi ý, chính tả chín từ, sáu câu sai và
  lý do, bốn câu hỏi nói.
- **`U12-exam-listening-1`** (tr. 160, 7:34): an toàn khi có sấm sét, Track 136 không có file (một giọng đọc lại), đoán
  loại từ, mười đáp án kèm nghe lại câu, chín từ mới.
- **`U12-exam-listening-2`** (tr. 160–161, 7:12): gia đình bàn chuyện nghỉ hè, Track 137 không có file (bốn giọng đọc
  lại), nối sáu câu với người nói, một câu bẫy, mẫu câu bàn kế hoạch.
- **`U12-exam-listening-3`** (tr. 161, 7:03): bài giảng về tuyết lở, Track 138 không có file (một giọng đọc lại), ba ghi
  chú, sơ đồ tuyết lở, Exam tip về văn phong, ôn lại Unit 12.
- **`slides.match_col`, `pairs_col`**: cảnh `match` và `pairs` chừa đủ chỗ cho số hai chữ số ("10." trước đây dính vào chữ
  của mục), có test.
- **`phonemes` nhận ra tính từ "close"**: "The storm is close", "close enough" đọc /kloʊs/ là đúng nên không còn ⚠ (trước
  đây chỉ miễn "close friend", "close to"); "close the lid" vẫn báo, có test.
- **Phụ đề audio**: chép lời U12-L1B, L1C, L2B, L2C, L4A, L4B bằng `transcribe` (`work/transcripts/`), soát với Tapescript
  (tr. 304–306) vào `work/subs.json`, ghi `sub` bằng `subs --write`.
- **Answer key** của unit này chỉ có Listening 4B, Reading 3 và bài mẫu Writing 3D; phần còn lại suy ra, ghi ở đầu từng
  kịch bản.
- Mỗi video dựng xong được đo khoảng lặng bằng ffmpeg, xem khung hình và nghe lại bằng ASR để so với kịch bản.

### File

| File | Thay đổi |
|---|---|
| `books/ielts_target_5_0/lessons/` `U12-speaking-1`, `U12-speaking-2`, `U12-speaking-3`, `U12-listening-1`, `U12-listening-2`, `U12-listening-3`, `U12-listening-4`, `U12-reading-1`, `U12-reading-2`, `U12-reading-3`, `U12-writing-1`, `U12-writing-2`, `U12-writing-3`, `U12-consolidation-1`, `U12-consolidation-2`, `U12-exam-listening-1`, `U12-exam-listening-2`, `U12-exam-listening-3` (`.yaml`, `.mp4`), `lessons.json` | 18 video Unit 12 |
| `books/ielts_target_5_0/work/subs.json`, `work/transcripts/U12-L1B`, `U12-L1C`, `U12-L2B`, `U12-L2C`, `U12-L4A`, `U12-L4B` (`.json`, `.txt`) | Phụ đề Track 128–133 |
| `agents/lesson_video/slides.py` | `match_col`, `pairs_col`: cảnh `match`, `pairs` chừa chỗ cho số hai chữ số |
| `agents/lesson_video/phonemes.py` | Luật close bỏ qua tính từ trong "is close", "close enough" |
| `agents/tests/test_lesson_video.py` | Test video Unit 12 (hàm soát chung của Unit 7–11, khoảng lặng đo bằng ffmpeg); test `match_col` |
| `tests/web/book.e2e.mjs` | Thẻ Unit 12: số nút video, các nhóm, từ 5 phút, nút video mở đúng phiên |
| `docs/agent-hoc-tap/06-video-bai-giang.md` | Mục 3i mới, mục 4, mục 8.8, mục 9.4 |
| `docs/agent-hoc-tap/04-checklist.md` | P2-94; đợt 57 ở P2-33 |
| `docs/agent-hoc-tap/README.md`, `CLAUDE.md` | Đợt 57 |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn |
| `cd agents && python -m pytest -q` | 185 passed, 5 skipped (chạy năm phần cùng lúc) |
| `node --test "tests/web/*.test.mjs"` | 27 passed |
| `node tests/web/book.e2e.mjs` | E2E OK (thẻ Unit 12: 18 nút video, nút video mở đúng phiên) |
| `python -m lesson_video check` / `phonemes` (18 kịch bản) | Hợp lệ, không câu nào cần sửa cách đọc |

## Đợt 56 — 24/12/2026: IELTS Target 5.0 Unit 11 · Health — video bài giảng

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 55 (đã lên `main`). Xong phần nào thì đưa lên `main`. Đã lên: Speaking & Vocabulary, Listening, Reading, Writing, Consolidation, Exam practice: Writing — đủ 13 video.
Checklist P2-92 (và P2-33); chi tiết ở [06-video-bai-giang.md](06-video-bai-giang.md) mục 3h, 4, 8.7.

### Yêu cầu

Người học: "Làm Unit 11" — Unit 11 · Health (sách in tr. 138–149), unit đầu của Section 3. Vẫn theo các yêu cầu cũ: xong tới đâu
đẩy `main` tới đó, không sửa video cũ, không khoảng lặng từ 3 giây, lời luôn hiện (cả khi phát audio của sách), hình trong sách
ở mọi video, đáp án hiện sau.

### Đã làm

- **`U11-speaking-1`** (tr. 138, 7:22): mười thói quen lành mạnh / không lành mạnh, các từ tô vàng, cụm đi kèm, nói về lối
  sống của mình, bốn câu hỏi Phần 1, bốn lỗi hay gặp.
- **`U11-speaking-2`** (tr. 138–139, 8:00): sáu vấn đề sức khỏe, sáu từ thêm, bốn từ -ough (Track 120 không có file: một
  giọng Anh – Anh đọc lại), hỏi về sức khỏe và cho lời khuyên với should.
- **`U11-speaking-3`** (tr. 139, 7:41): sáu tai nạn và sáu tranh, Have you ever …?, câu bị động với by, What were you
  doing? / What did you do?, chuyện của Tom và Mai.
- **`U11-listening-1`** (tr. 140–141, 9:19): cách đọc flow chart, đi theo sơ đồ Cold and flu, If … you may / should …,
  Track 121 phát theo từng ô có phụ đề, đáp án kèm nghe lại câu, bốn bước làm bài.
- **`U11-listening-2`** (tr. 141, 9:09): sơ đồ Headaches, Track 122 phát theo từng phần có phụ đề, tám đáp án theo Answer
  key kèm nghe lại câu, treat / relieve / cure, Key vocabulary.
- **`U11-reading-1`** (tr. 142–143, 7:51): cách giảm cân, đọc trọn trang web "Fitness club", nối đầu câu với đuôi câu kèm
  câu làm chứng, ba cặp nhận xét, Task-type tip và Exam tip.
- **`U11-reading-2`** (tr. 143–144, 8:29): quảng cáo FEELGOOD xoay thẳng, đọc lướt rồi đọc kỹ, tám đầu câu – mười đuôi câu
  theo Answer key, tự đánh giá, Exam tip, Key vocabulary.
- **`U11-writing-1`** (tr. 145, 6:28): hai ảnh xưa – nay về hút thuốc, phân tích đề 250 từ, hai cách trình bày ý kiến, ý
  hai phía.
- **`U11-writing-2`** (tr. 146, 6:48): bài luận mẫu, mục đích từng đoạn, danh từ chung nối ý, Exam tip, sáu cặp danh từ dễ
  nhầm.
- **`U11-consolidation-1`** (tr. 147, 8:49): thẻ đề Phần 2, Track 123–124 không có file (giám khảo và một sinh viên đọc
  lại) — nói lần một, lần hai và vì sao lần hai hay hơn, Exam tip, hai bài nói mẫu.
- **`U11-consolidation-2`** (tr. 147, 6:42): giới từ, chính tả, tạo từ, sáu câu sai và lý do, bốn câu hỏi nói.
- **`U11-exam-writing-1`** (tr. 148, 8:10): đề luận "Should health care be free for everyone?", hai ảnh, ba câu hỏi, từ
  khóa của đề, tám ý hai phía, Exam tip, dàn ý bốn đoạn.
- **`U11-exam-writing-2`** (tr. 149 và Answer key tr. 271, 7:16): xếp mở bài, viết bài, bài mẫu của sách (205 từ), thêm ví
  dụ và ý kiến cho đủ 250 từ, soát bài, ôn lại Unit 11.
- **Phụ đề audio**: chép lời U11-L1B, U11-L2A bằng `transcribe` (`work/transcripts/`), soát với Tapescript (tr. 303–304)
  vào `work/subs.json`, ghi `sub` bằng `subs --write`.
- **`image.rotate`**: tùy chọn mới của kịch bản cho trang in nghiêng (quảng cáo FEELGOOD 3 độ, thẻ đề tr. 147 2 độ), có
  test; kịch bản cũ không ghi thì hình vẽ như trước.
- **Slide mở đầu**: tên người nói chỉ một từ mà dài ("Recording") nay thu chữ cho vừa thẻ; dựng lại `U11-speaking-2` trước
  khi đưa lên.
- **`U11-speaking-1` dựng lại** (đã lên `main` cùng phần đầu): Tom nói "I walk to university" trái hồ sơ nhân vật (Tom đi
  xe máy tới trường) → "I walk to work", quán cà phê cách 10 phút đi bộ.
- **Cảnh `letter`: lời dẫn, lời nhận xét hiện ở khung lời** (trước đây chỉ có đoạn thư đang đọc là có chữ, trái với "ko
  được ẩn transcript"): trang thư thu lại trong lúc đó, đọc thư thì to như cũ; có test. 64 video cũ có câu như vậy giữ
  nguyên ("ko sửa cái cũ"), danh sách ở P2-93.
- **Câu hỏi hai dòng của cảnh `qa`** nằm giữa ô (trước đây đuôi chữ p, y của dòng hai chạm viền dưới); dựng lại
  `U11-writing-1` trước khi đưa lên.
- **Đo khoảng lặng nhanh hơn**: `transcribe.silences` ghim ffmpeg vào một lõi (`taskset`), một video 10 phút 0,9 giây thay
  vì 3,5 giây, vì các luồng của ffmpeg không còn nhảy qua lại giữa các lõi. Kết quả giống hệt cách cũ (13 file, 1226
  khoảng lặng ở ngưỡng 0,45 giây); test 80 video nghe – viết từ 80 giây còn 37 giây.
- **Answer key** của unit này chỉ có Listening 2A, Reading 3C và bài mẫu Writing F; phần còn lại suy ra, ghi ở đầu từng
  kịch bản.
- Mỗi video dựng xong được đo khoảng lặng bằng ffmpeg, xem khung hình và nghe lại bằng ASR để so với kịch bản.

### File

| File | Thay đổi |
|---|---|
| `books/ielts_target_5_0/lessons/` `U11-speaking-1`, `U11-speaking-2`, `U11-speaking-3`, `U11-listening-1`, `U11-listening-2`, `U11-reading-1`, `U11-reading-2`, `U11-writing-1`, `U11-writing-2`, `U11-consolidation-1`, `U11-consolidation-2`, `U11-exam-writing-1`, `U11-exam-writing-2` (`.yaml`, `.mp4`), `lessons.json` | 13 video Unit 11 |
| `books/ielts_target_5_0/work/subs.json`, `work/transcripts/U11-L1B`, `U11-L2A` (`.json`, `.txt`) | Phụ đề Track 121, 122 |
| `agents/lesson_video/script.py`, `slides.py`, `agents/README.md` | `image.rotate`; `fit` thu chữ cả khi một từ dài hơn bề ngang; cảnh `letter` hiện lời dẫn, nhận xét ở khung lời; câu hỏi hai dòng của `qa` nằm giữa ô |
| `agents/lesson_video/transcribe.py` | `silences` ghim ffmpeg vào một lõi cho nhanh |
| `agents/tests/test_lesson_video.py` | Test video Unit 11 (hàm soát chung của Unit 7–10, khoảng lặng đo bằng ffmpeg); test `rotate`; test phụ đề cảnh `letter`; ca "Recording" của test tên dài |
| `tests/web/book.e2e.mjs` | Thẻ Unit 11: số nút video, các nhóm, từ 5 phút, nút video mở đúng phiên |
| `docs/agent-hoc-tap/06-video-bai-giang.md` | Mục 3h mới, mục 4, mục 6 (`rotate`), mục 7, mục 8.7, mục 9.4 |
| `docs/agent-hoc-tap/04-checklist.md` | P2-92, P2-93; đợt 56 ở P2-33 |
| `docs/agent-hoc-tap/README.md`, `CLAUDE.md` | Đợt 56 |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn |
| `cd agents && python -m pytest -q` | 183 passed, 5 skipped (chạy năm phần cùng lúc) |
| `node --test "tests/web/*.test.mjs"` | 27 passed |
| `node tests/web/book.e2e.mjs` | E2E OK (thẻ Unit 11: 13 nút video, nút video mở đúng phiên) |
| `python -m lesson_video check` / `phonemes` (13 kịch bản) | Hợp lệ, không câu nào cần sửa cách đọc |

## Đợt 55 — 23–24/12/2026: IELTS Target 5.0 Unit 10 · Feelings — video bài giảng

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 54 (đã lên `main`). Xong phần nào thì đưa lên `main`. Đã lên: Speaking & Vocabulary, Listening, Reading, Writing, Consolidation, Exam practice: Reading — đủ 13 video, hết các unit của Section 2.
Checklist P2-91 (và P2-33); chi tiết ở [06-video-bai-giang.md](06-video-bai-giang.md) mục 3g, 4, 8.6.

### Yêu cầu

Người học: "tiếp tục" (sau báo cáo Unit 9) — làm sang Unit 10 · Feelings (sách in tr. 122–133), unit cuối của Section 2. Vẫn theo các
yêu cầu cũ: xong tới đâu đẩy `main` tới đó, không sửa video cũ, không khoảng lặng từ 3 giây, lời luôn hiện (cả khi phát audio của
sách), hình trong sách ở mọi video, đáp án hiện sau.

### Đã làm

- **`U10-speaking-1`** (tr. 122–123, 8:21): hai câu hỏi về cảm xúc, 16 tính từ, mười một tranh (Track 101 không có file:
  Tom và Mai đọc), trọng âm và đuôi -ed, Grammar check be / get / make + tính từ, bored / boring, năm lỗi hay gặp,
  Pronunciation check âm mũi (Track 102: Mai đọc).
- **`U10-speaking-2`** (tr. 123, 8:30): sáu câu hỏi về cảm xúc (Track 103 không có file: giám khảo và hai sinh viên đọc
  lại), ghi chú, câu trả lời của Tom và Mai, sáu tính từ mạnh, ba câu điền từ (Track 104 đọc lại), Watch out, very hay
  absolutely.
- **`U10-speaking-3`** (tr. 123, 6:31): Exam tip, hai thẻ đề Phần 2 với ghi chú và bài nói mẫu của Tom và Mai, từ ngữ kể
  chuyện, câu hỏi nối, đến lượt bạn.
- **`U10-listening-1`** (tr. 124, 11:47): bốn câu hỏi về phobia, Track 106 phát theo từng câu hỏi có phụ đề, năm ảnh,
  Track 107 phát trọn có phụ đề, thứ tự và tên năm nỗi sợ.
- **`U10-listening-2`** (tr. 124–125, 10:28): dạng bài classify, nghe lại Track 107 theo từng nỗi sợ, đáp án P / H / T / C
  kèm nghe lại câu có ý đó, bài 2B, Question-type tip, bốn bước làm bài, đố vui.
- **`U10-listening-3`** (tr. 125, 13:00): năm ảnh, Track 109 phát theo từng đoạn có phụ đề (hai lần), câu 1–6 theo Answer
  key kèm nghe lại từng câu, tự soát bài, Key vocabulary.
- **`U10-reading-1`** (tr. 126–127, 10:32): định nghĩa stress, câu chủ đề là gì, đoán nội dung từ bảy câu chủ đề, bố cục,
  bảy ý ở đoạn nào, đọc bài "Life Can Be Stressful", Exam tip, nói về stress của mình.
- **`U10-reading-2`** (tr. 127–128, 8:58): sáu câu chủ đề, đoán rồi tìm câu 1–6 trong bài "Happy People Do More Work!",
  tóm tắt câu 7–14 theo Answer key kèm lý do, bốn động từ của Key vocabulary.
- **`U10-writing-1`** (tr. 129, 8:20): từ tả tính hòa đồng, điều làm mình khó chịu, chuyện ở chung phòng, phân tích đề thư
  về người bạn cùng phòng, thư trang trọng và thân mật, dàn ý.
- **`U10-writing-2`** (tr. 130, 8:35): lá thư mẫu gửi người quản lý, ba câu của mình, bảy từ nối và công dụng, Exam tip,
  bốn lỗi hay gặp.
- **`U10-consolidation`** (tr. 131, 9:49): Track 111–114 không có file nên giám khảo, hai sinh viên và Mai đọc lại; câu
  trả lời cụt và câu trả lời lịch sự, mười từ sai chính tả, trọng âm, tạo từ, họ từ, sáu lỗi hay gặp.
- **`U10-exam-reading-1`** (tr. 132–133, 7:28): nối năm câu chủ đề với năm tranh, đọc bài "An Angry Heart", câu 1–6 T / F
  / NG kèm lý do trong bài.
- **`U10-exam-reading-2`** (tr. 133, 5:49): câu 7–12 điền ghi chú, đoán loại từ, chỉ chỗ có đáp án trong bài, sáu cụm từ
  hay, nói về cơn giận, ôn lại Unit 10.
- **Phụ đề audio**: chép lời U10-L1B, L1D, L2A, L3A, L3B bằng `transcribe` (`work/transcripts/`), soát với Tapescript vào
  `work/subs.json`, ghi `sub` bằng `subs --write`.
- **Bài đọc**: "Life Can Be Stressful" và "Happy People Do More Work!" đọc trọn, khung đỏ theo từng câu; đáp án Reading 3C
  đúng theo Answer key (tr. 270), phần còn lại suy ra từ bài đọc.
- **Exam practice**: Answer key không có trang này, đáp án câu 1–12 suy ra từ bài đọc và ghi rõ trong video.
- **Cách đọc**: `phonemes` không còn báo nhầm tính từ close ("a close friend", "close to the station" đọc /kloʊs/ là
  đúng); động từ close vẫn báo ⚠.
- **Câu trả lời mẫu không hiện**: ở cảnh `qa` của `U10-listening-3`, `U10-reading-1`, `U10-reading-2` (đã lên `main`) và
  ba kịch bản lúc đó chưa đưa lên (`U10-writing-1`, `U10-consolidation`, `U10-exam-reading-2`), dòng trả lời thiếu
  `reveal` nên slide vẫn ghi "Think: how would you answer?" trong lúc Tom và Mai trả lời. Đã thêm `reveal`, tên người hỏi
  / đáp (`ask` / `by`) và dựng lại; `check` nay báo ⚠ câu trả lời chưa mở, test chặn ở các unit mới.
- **Bảo "tạm dừng video" thì hình có đủ bài**: `U10-writing-1` (ba câu hỏi, năm câu cần viết), `U10-speaking-2` (bốn câu
  hỏi thêm) dựng lại; `U10-writing-2` (bảy chỗ trống và bảy từ nối), `U10-exam-reading-1` (câu với tranh; câu 1–6),
  `U10-exam-reading-2` (câu 7–12) sửa trước khi đưa lên. Luật ghi ở file 06 mục 7.
- **Đọc kịch bản nhanh hơn**: `script.load`, `coverage`, `wordlist` đọc YAML bằng bản C của PyYAML (nhanh gấp 10; so cả
  349 file .yaml của các sách: kết quả y hệt bản Python), nên `check`, `build` nhanh hơn, cả bộ test (chạy năm phần cùng
  lúc) từ 105–130 giây còn khoảng 75 giây.
- Mỗi video dựng xong được đo khoảng lặng bằng ffmpeg, xem khung hình và nghe lại bằng ASR để so với kịch bản.

### File

| File | Thay đổi |
|---|---|
| `books/ielts_target_5_0/lessons/` `U10-speaking-1`, `U10-speaking-2`, `U10-speaking-3`, `U10-listening-1`, `U10-listening-2`, `U10-listening-3`, `U10-reading-1`, `U10-reading-2`, `U10-writing-1`, `U10-writing-2`, `U10-consolidation`, `U10-exam-reading-1`, `U10-exam-reading-2` (`.yaml`, `.mp4`), `lessons.json` | 13 video Unit 10 |
| `books/ielts_target_5_0/work/subs.json`, `work/transcripts/U10-L1B…L3B.json`, `.txt` | Phụ đề Track 106–110 |
| `agents/lesson_video/phonemes.py` | Luật close bỏ qua tính từ (a close friend, close to) |
| `agents/lesson_video/script.py`, `cli.py`, `agents/README.md` | `check` báo ⚠ câu trả lời của cảnh `qa` chưa có dòng nào `reveal` |
| `agents/lesson_video/script.py`, `coverage.py`, `wordlist.py`, `vocab.py` | Đọc YAML bằng bản C (`LOADER`) |
| `agents/tests/test_lesson_video.py` | Test video Unit 10 (hàm soát chung của Unit 7–9, khoảng lặng đo bằng ffmpeg; mọi câu trả lời của cảnh `qa` đều mở); test `phonemes` thêm tính từ close |
| `tests/web/book.e2e.mjs` | Thẻ Unit 10: số nút video, các nhóm, từ 5 phút, nút video mở đúng phiên |
| `docs/agent-hoc-tap/06-video-bai-giang.md` | Mục 3g mới, mục 4, mục 7 (bảng `say`), mục 8.6, mục 9.4 |
| `docs/agent-hoc-tap/04-checklist.md` | P2-91; đợt 55 ở P2-33 |
| `docs/agent-hoc-tap/README.md`, `CLAUDE.md` | Đợt 55 |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn |
| `cd agents && python -m pytest -q` | 179 passed, 5 skipped (chạy năm phần cùng lúc) |
| `node --test "tests/web/*.test.mjs"` | 27 passed |
| `node tests/web/book.e2e.mjs` | E2E OK (thẻ Unit 10: 13 nút video, nút video mở đúng phiên) |
| `python -m lesson_video check` / `phonemes` (13 kịch bản) | Hợp lệ, không câu nào cần sửa cách đọc |

## Đợt 54 — 23/12/2026: IELTS Target 5.0 Unit 9 · Money — video bài giảng

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 53 (đã lên `main`). Xong phần nào thì đưa lên `main`. Đã lên: Speaking & Vocabulary, Listening, Reading, Writing, Consolidation, Exam practice: Listening — đủ 12 video.
Checklist P2-90 (và P2-33); chi tiết ở [06-video-bai-giang.md](06-video-bai-giang.md) mục 3f, 4, 8.5.

### Yêu cầu

Người học: "tiếp tục unit 9, xong tới đâu push main tới đó" — Unit 9 · Money (sách in tr. 110–121). Vẫn theo các yêu cầu cũ: không
sửa video cũ, không khoảng lặng từ 3 giây, lời luôn hiện (cả khi phát audio của sách), hình trong sách ở mọi video, đáp án hiện sau.

### Đã làm

- **`U09-speaking-1`** (tr. 110–111, 9:53): câu "Time is money", bảy cụm thay time bằng money, bốn câu hỏi và bốn ảnh về
  mua sắm, năm cách trả tiền, Grammar check pay / pay for / pay by, Pronunciation check of, for đọc nhẹ (Track 90 không có
  file: Mai đọc), luyện nói theo.
- **`U09-speaking-2`** (tr. 111, 8:44): bốn cặp trái nghĩa (Track 91 không có file: Mai và Tom đọc), lend / borrow, cách
  nêu ý kiến, hai thẻ đề Phần 2 với ghi chú và bài nói mẫu của Tom và Mai, đến lượt bạn.
- **`U09-listening-1`** (tr. 112, 10:39): bốn tranh, Track 92 phát từng đoạn có phụ đề, nối tranh, đúng / sai (Track 93),
  hai Exam tip, viết bốn từ khóa bargain, currency, raise, purse (Track 94) và đánh vần.
- **`U09-listening-2`** (tr. 112–113, 6:59): tờ khảo sát tám câu hỏi, Track 95 phát từng đoạn có phụ đề, nối đoạn với câu
  hỏi, bốn từ khóa về thẻ, xe cũ, bảo hiểm, Tom và Mai trả lời khảo sát.
- **`U09-listening-3`** (tr. 113, 11:35): Track 96 phát hai nửa có phụ đề, câu 1–9 theo Answer key kèm nghe lại từng câu,
  tự soát bài, Key vocabulary.
- **`U09-reading-1`** (tr. 114–115, 10:37): bốn câu hỏi về tài khoản ngân hàng, bốn đoạn ngắn và nguồn của chúng, mười một
  từ thay thế chỉ vào cái gì, Exam tip, chín cặp từ thay thế, Watch out.
- **`U09-reading-2`** (tr. 115–116, 11:09): trang web How to Save Money in the Workplace, câu tóm tắt, T / F / NG câu 1–5,
  tóm tắt câu 6–11 theo Answer key, tự soát bài, Key vocabulary.
- **`U09-writing-1`** (tr. 117, 7:35): đề bài luận về lương của người nổi tiếng, bài viết thứ nhất, mười nhận xét Y / N
  kèm ví dụ, đổi bốn cụm quá mạnh thành cụm nhẹ.
- **`U09-writing-2`** (tr. 118, 6:42): bài viết thứ hai tốt hơn, việc của từng đoạn, sáu cụm nêu ý kiến cùng nghĩa, Exam
  tip nêu ý kiến nhẹ nhàng, nói lại câu cho nhẹ hơn.
- **`U09-consolidation`** (tr. 119, 7:44): Speaking A–D (Track 97 đọc lại, năm giọng), shopping in / shopping for,
  Vocabulary A–B, Errors A tám câu.
- **`U09-exam-listening-1`** (tr. 120, 11:00): bài nói về quản lý tiền (Track 98 đọc lại), câu 1–13, vì sao đúng / sai,
  bốn từ về tiền.
- **`U09-exam-listening-2`** (tr. 121, 7:40): cuộc nói chuyện của James và Mehmet (Track 99 đọc lại), câu 14–23, góp ý cho
  Mehmet.
- **Phụ đề audio**: chép lời U09-L1B, L1C, L1E, L2A, L2B bằng `transcribe` (`work/transcripts/`), soát với Tapescript vào
  `work/subs.json`, ghi `sub` bằng `subs --write`.
- **Listening 2 chia hai video**: bản gộp ước 16:07, dài hơn mọi video trước đây → tách theo hai bài nghe, không bỏ bài
  tập nào.
- **Khung đỏ trên thẻ in nghiêng** (`U09-speaking-2`): khung ôm cả dòng đè lên chữ của dòng bên cạnh → chỉ khoanh cụm từ
  đầu dòng, dựng lại hình.
- **Cách đọc**: `phonemes` không còn báo nhầm danh từ lives (save lives, their lives đọc /laɪvz/ là đúng); động từ lives
  vẫn báo ⚠.
- Mỗi video dựng xong được đo khoảng lặng bằng ffmpeg, xem khung hình và nghe lại bằng ASR để so với kịch bản.
- **Tên dài tràn khỏi thẻ ở slide mở đầu** (bản dựng đầu `U09-exam-listening-1`, bốn người nói, "Brian Sinclair"): video
  ghi tên gọi Brian; công cụ thu chữ tên và vai cho vừa thẻ (trước đây chỉ làm từ năm người nói), có test. Không kịch bản
  cũ nào bị tràn tên.

### File

| File | Thay đổi |
|---|---|
| `books/ielts_target_5_0/lessons/` `U09-speaking-1`, `U09-speaking-2`, `U09-listening-1`, `U09-listening-2`, `U09-listening-3`, `U09-reading-1`, `U09-reading-2`, `U09-writing-1`, `U09-writing-2`, `U09-consolidation`, `U09-exam-listening-1`, `U09-exam-listening-2` (`.yaml`, `.mp4`), `lessons.json` | 12 video Unit 9 |
| `books/ielts_target_5_0/work/subs.json`, `work/transcripts/U09-L1B…L2B.json`, `.txt` | Phụ đề Track 92–96 |
| `agents/lesson_video/phonemes.py` | Luật live / lives bỏ qua danh từ (save lives, their lives) |
| `agents/lesson_video/slides.py` | Slide mở đầu tới bốn người nói: tên, vai dài thu chữ cho vừa thẻ |
| `agents/tests/test_lesson_video.py` | Test video Unit 9 (hàm soát chung của Unit 7–8, khoảng lặng đo bằng ffmpeg); test `phonemes` thêm danh từ lives; test thẻ có tên dài |
| `tests/web/book.e2e.mjs` | Thẻ Unit 9: số nút video, các nhóm, từ 5 phút, nút video mở đúng phiên |
| `docs/agent-hoc-tap/06-video-bai-giang.md` | Mục 3f mới, mục 4, mục 7 (bảng `say`), mục 8.5, mục 9.4 |
| `docs/agent-hoc-tap/04-checklist.md` | P2-90; đợt 54 ở P2-33 |
| `docs/agent-hoc-tap/README.md`, `CLAUDE.md` | Đợt 54 |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn |
| `cd agents && python -m pytest -q` | 177 passed, 5 skipped |
| `node --test "tests/web/*.test.mjs"` | 27 passed |
| `node tests/web/book.e2e.mjs` | E2E OK (thẻ Unit 9: 12 nút video, nút video mở đúng phiên) |
| `python -m lesson_video check` / `phonemes` (12 kịch bản) | Hợp lệ, không câu nào cần sửa cách đọc |

## Đợt 53 — 23/12/2026: IELTS Target 5.0 Unit 8 · Time — video bài giảng

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 52 (đã lên `main`). Xong phần nào thì đưa lên `main`. Đã lên: Speaking & Vocabulary, Listening, Reading, Writing, Consolidation, Exam practice: Writing — đủ 11 video.
Checklist P2-88 (và P2-33, P2-89); chi tiết ở [06-video-bai-giang.md](06-video-bai-giang.md) mục 3e, 4, 8.4.

### Yêu cầu

Người học: "tiếp tục unit 8" — Unit 8 · Time (sách in tr. 98–109). Vẫn theo các yêu cầu cũ: xong tới đâu đưa lên `main` tới đó,
không sửa video cũ, không khoảng lặng từ 3 giây, lời luôn hiện (cả khi phát audio của sách), hình trong sách ở mọi video, đáp án
hiện sau.

### Đã làm

- **`U08-speaking-1`** (tr. 98–99, 9:17): hai ảnh Speaking 1A, năm cụm Vocabulary 1A, sáu động từ với time (2A), năm cặp
  cụm cùng nghĩa (2B–C), Grammar check time đếm được / không đếm được, Watch out, Pronunciation check nối âm (Track 81
  không có file: Emma đọc), luyện nói theo.
- **`U08-speaking-2`** (tr. 99, 12:04): bốn câu How long … và bốn câu về thời gian (Tom và Mai trả lời mẫu, đến lượt bạn),
  Exam tip trả lời đúng câu hỏi, Track 82 (giám khảo và bốn học viên đọc lại Tapescript), Y / N kèm lý do, nghe lại với
  Tapescript, sửa lỗi nhỏ, Phần 3 của Tom và Mai.
- **`U08-listening-1`** (tr. 100, 10:13): năm ảnh đoán chủ đề, cái bảng giúp gì, Exam tip, Track 84 phát có phụ đề theo
  bốn hàng của bảng, tám đáp án suy ra từ Tapescript kèm nghe lại từng câu.
- **`U08-listening-2`** (tr. 101, 11:35): đoán loại từ, Track 85 phát có phụ đề, 12 đáp án theo Answer key kèm nghe lại,
  tự soát bài, Key vocabulary, Track 86 (century).
- **`U08-reading-1`** (tr. 102–103, 11:10): phim Back to the Future, bài Time Travel (bốn dải), bốn từ khóa, hai bản tóm
  tắt (toàn danh từ; nhiều từ loại), hai Exam tip.
- **`U08-reading-2`** (tr. 103–104, 8:04): trang web Retirement Opportunities, nối tiêu đề 1–4, tóm tắt 5–12 theo Answer
  key, tự soát bài.
- **`U08-writing-1`** (tr. 105–106, 7:01): câu hỏi và lịch ngày thứ Hai, gạch từ khóa, chín cặp câu trang trọng / thân
  mật, đổi câu thân mật thành trang trọng.
- **`U08-writing-2`** (tr. 106, 6:15): thư mẫu của Brian Howard ba dải, cụm từ cho thư yêu cầu, bảy lỗi chính tả, bốn tình
  huống khác.
- **`U08-consolidation`** (tr. 107, 8:27): Speaking A–E (Track 87 đọc lại, câu nói để có thời gian suy nghĩ), Vocabulary A
  tám từ, Errors A tám câu.
- **`U08-exam-writing-1`** (tr. 108, 6:06): đề thư xin nghỉ học hai tuần, Exam tip, ba tranh, bảy câu hỏi lập ý, dàn ý bốn
  đoạn.
- **`U08-exam-writing-2`** (tr. 109, 5:22): chia thời gian, thư mẫu của Answer key, thư thứ hai từ ghi chú của Mai, so hai
  thư, bảng tự soát.
- **Phụ đề audio**: chép lời U08-L1C, L2A, L2pro bằng `transcribe` (`work/transcripts/`), soát với Tapescript vào
  `work/subs.json`, ghi `sub` bằng `subs --write`.
- **Ký tự thiếu phông**: ✓ ✗ ở phần tổng kết `U08-listening-1` hiện thành ô vuông → đổi thành chữ, dựng lại; `check` nay
  đánh ⚠ ký tự mà phông của slide không có. Quét cả ba bộ sách: bảy cảnh cũ còn ⚠ (P2-89), không dựng lại theo lời dặn "ko
  sửa cái cũ".
- **Cách đọc**: "Mm" bị đọc thành em-em, động từ record đọc như danh từ → thêm hai luật vào `phonemes`, sửa `say`, dựng
  lại `U08-speaking-2`, `U08-listening-1`, `-2`. Mỗi video dựng xong được nghe lại bằng ASR và so với kịch bản.
- **Phụ đề lệch lời**: nghe lại thấy hai câu của `U08-writing-2` hiện "two s's", "two r's" mà giọng đọc "double S", "double
  R" → sửa chữ cho khớp lời, dựng lại. Quét `say` của mọi video Unit 4–8: không còn chỗ nào khác.
- **Test chạy nhanh hơn**: đo khoảng lặng nay chỉ giải mã phần tiếng (`-vn`: video 12 phút đo 4 giây thay vì 37 giây) và
  đo nhiều video cùng lúc (`_long_silences`); test video Unit 8 cũng đo bằng ffmpeg.
- **Dựng nhanh hơn**: thêm `build --jobs N` — đọc trước lời của mọi kịch bản bằng N tiến trình, mỗi tiến trình một luồng,
  ghi vào cùng bộ nhớ tiếng; mặc định vẫn đọc lần lượt như cũ. Đo trên máy 4 lõi: hai bản dựng song song đọc 0,6 giây
  tiếng mỗi giây, bốn tiến trình một luồng đọc 1–1,35 giây.
- **Khoảng lặng**: bản dựng đầu `U08-speaking-1` có một chỗ 3,02 giây (câu cuối cảnh luyện nói theo) → `pause: 1.0`, dựng
  lại.

### File

| File | Thay đổi |
|---|---|
| `agents/lesson_video/slides.py`, `cli.py` | `check` đánh ⚠ ký tự thiếu phông (`missing_glyphs`, `scene_missing_glyphs`) |
| `agents/lesson_video/prefill.py` (mới), `cli.py`, `tts.py`, `timeline.py` | `build --jobs N`: đọc trước lời bằng N tiến trình một luồng; `timeline.cache_path` dùng chung |
| `agents/lesson_video/transcribe.py` | `silences` chỉ giải mã phần tiếng (`-vn`) |
| `agents/lesson_video/phonemes.py` | Luật KNOWN: Mm đọc thành em-em; động từ record đọc như danh từ |
| `books/ielts_target_5_0/lessons/` `U08-speaking-1`, `U08-speaking-2`, `U08-listening-1`, `U08-listening-2`, `U08-reading-1`, `U08-reading-2`, `U08-writing-1`, `U08-writing-2`, `U08-consolidation`, `U08-exam-writing-1`, `U08-exam-writing-2` (`.yaml`, `.mp4`), `lessons.json` | 11 video Unit 8 |
| `books/ielts_target_5_0/work/subs.json`, `work/transcripts/U08-L1C…L2pro.json`, `.txt` | Phụ đề Track 84–86 |
| `agents/tests/test_lesson_video.py` | Hàm soát chung cho video Unit 7–8; test video Unit 8; test ký tự thiếu phông; test `phonemes` thêm Mm, record; đo khoảng lặng song song; test `prefill` |
| `tests/web/book.e2e.mjs` | Thẻ Unit 8: số nút video, các nhóm, từ 5 phút, nút video mở đúng phiên |
| `docs/agent-hoc-tap/06-video-bai-giang.md` | Mục 3e mới, mục 4, mục 7 (bảng `say`, ba lỗi mới), mục 8.4, mục 9.4 |
| `docs/agent-hoc-tap/04-checklist.md` | P2-88, P2-89; đợt 53 ở P2-33 |
| `docs/agent-hoc-tap/README.md`, `CLAUDE.md`, `agents/README.md` | Đợt 53 |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn |
| `cd agents && python -m pytest -q` | 175 passed, 5 skipped (thêm test video Unit 8, test ký tự thiếu phông, test `prefill`; test `phonemes` thêm Mm, record; 5 test bỏ qua là video tiếng Nhật, cần `misaki[ja]`) |
| `node --test "tests/web/*.test.mjs"` | 27 passed |
| `node tests/web/book.e2e.mjs` | E2E OK (thẻ Unit 8: 11 nút video, nút video mở đúng phiên) |
| `python -m lesson_video check` / `phonemes` (11 kịch bản) | Hợp lệ, không câu nào có ⚠ |

## Đợt 52 — 19/12/2026: IELTS Target 5.0 Unit 7 · Movement — video bài giảng

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 51 (đã lên `main`). Xong phần nào thì đưa lên `main` (đã lên: Speaking &
Vocabulary, Listening, Reading; Writing, Consolidation, Exam practice — commit này, đủ 11 video). Checklist P2-87 (và P2-33);
chi tiết ở
[06-video-bai-giang.md](06-video-bai-giang.md) mục 3d, 4, 8.3.

### Yêu cầu

Người học: "tiếp tục xong rồi push luôn" (trả lời câu hỏi có làm tiếp video Unit 7 không) — Unit 7 · Movement (sách in
tr. 86–97). Vẫn theo các yêu cầu cũ: xong tới đâu đưa lên `main` tới đó, không sửa video cũ, không khoảng lặng từ 3 giây, lời
luôn hiện (cả khi phát audio của sách), hình trong sách ở mọi video, đáp án hiện sau.

### Đã làm

- **`U07-speaking-1`** (tr. 86–87, 8:27): khung cụm từ và bảy ảnh Vocabulary 1A (ride / drive / fly / travel by / take),
  Speaking 1A nối cụm chỉ tần suất với lời giải thích, 1B (sách ghi có hơn một đáp án đúng — video nêu các đáp án hợp lý),
  Grammar check vị trí trạng từ tần suất, Pronunciation check (Track 73 không có file: Emma đọc), Tom và Mai trả lời 1C–D, đến
  lượt bạn.
- **`U07-speaking-2`** (tr. 86–87, 14:01): bảy từ Vocabulary 2A với bảy ảnh, Speaking 2B và 3B (Track 74–75 không có file: năm
  người nói A–E đọc lại Tapescript, hình tròn ghi chữ A–E), Watch out (enjoy + V-ing), Exam tip nêu ý kiến bằng câu đơn giản
  (Tapescript Track 75 tr. 292 có khung đỏ), Tom và Mai trả lời mẫu 2C, 3D, đến lượt bạn.
- **`U07-listening-1`** (tr. 88–89, 11:43): đề 1A–B, Track 76 phát có phụ đề (lời dẫn và bài nói về car club hai dòng `track`),
  ba câu hỏi 1C, Question-type tip, điền tóm tắt 1D (Answer key), Exam tip, 2B: chữ điền phải hợp ngữ pháp (Tapescript tr. 293
  có khung đỏ ở chỗ đổi từ).
- **`U07-listening-2`** (tr. 89, 13:06): Track 78 (phần còn lại của bài nói), đoán từ loại 3B, nghe lại 3C theo hai đoạn, đáp
  án theo Answer key — câu 3 key in "allowed to" mà đáp án đúng là "not allowed": video hiện trang key và nói rõ; 3D–E, Exam tip.
- **`U07-reading-1`** (tr. 90–91, 8:35): bài báo AGV (Mai đọc, hai dải), sự thật hay ý kiến 1D, Question-type tip nối người –
  ý kiến 1E, khung đỏ ở câu trả lời 1F. Answer key không có Reading 1: đáp án suy ra từ bài, ghi ở đầu kịch bản.
- **`U07-reading-2`** (tr. 91–92, 12:42): 2A–B, đọc lướt câu chủ đề 2C, bài Heathrow (Mai đọc, hai dải có chú thích), câu 1–6
  ai nói, 7–10 T / F / NG (Answer key Reading 2D) kèm câu bằng chứng, 2E–F, Key vocabulary (suy ra).
- **`U07-writing-1`** (tr. 93, 7:12): ảnh 1A, ghi chú 1B, khung từ nối, bức thư phàn nàn 1C (hai dải, khung đỏ ở từng cặp từ
  nối), đáp án 1–12 hiện sau, Mai đọc lại cả thư, câu dùng trong thư phàn nàn. Ghi chú ghi 21.45 mà thư ghi 21.52 — đọc đúng
  chữ in ở mỗi chỗ. Answer key không có Writing: đáp án suy ra theo ngữ pháp.
- **`U07-writing-2`** (tr. 94, 5:28): bài 1D, Grammar check ba dải (dòng "NOT" in thiếu ", which was delayed" — video nói rõ),
  so / such, Writing 2A nối sáu cặp câu, đến lượt bạn viết về một chuyến đi, câu mẫu của Tom và Mai.
- **`U07-consolidation`** (tr. 95, 7:55): Speaking A (câu mẫu của Tom và Mai), hai thẻ Phần 2 (Tom: xe máy; Mai: đi máy bay),
  đến lượt bạn, Vocabulary A dạng từ, Errors A chính tả (đánh vần từng chữ), Errors B tám câu.
- **`U07-exam-reading-1`** (tr. 96–97, 8:14): Exam tip, trang web "How to get around India" (Mai đọc, năm dải), bài A nối đoạn
  – ảnh (sách thiếu ảnh máy bay — video nói rõ), Question-type tip, câu 1–5 (hai câu thừa) kèm dải bằng chứng.
- **`U07-exam-reading-2`** (tr. 97, 6:08): câu 6–10 T / F / NG (từ khóa → đoạn văn), câu 11–15 điền tóm tắt tối đa hai từ,
  mỗi câu một dải bằng chứng. Answer key không có Exam practice: đáp án suy ra từ bài đọc, ghi ở đầu kịch bản.
- **Phụ đề audio** (đợt 48): chép lời U07-L1C, L1D, L3A, L3C bằng `transcribe` (`work/transcripts/`), soát với Tapescript vào
  `work/subs.json`, ghi `sub` bằng `subs --write`.
- **Chữ cái A đọc như mạo từ**: bản dựng đầu `U07-reading-1` đọc "A G V" thành /ɐ dʒiː viː/ → dừng, sửa `say` (`Eigh G V`,
  `Airbus Eigh three eighty`), dựng lại; `U07-speaking-2` dựng lại vì "Speaker A". Thêm luật vào bảng KNOWN của `phonemes`
  (chữ A đứng riêng giữa câu, phiên âm /ɐ/ → ⚠), soát lại cả 11 kịch bản Unit 7.
- **`badge`** của người nói: chữ trong hình tròn (Speaker A–E đều là chữ S trước đó).
- **Soát chéo hồ sơ nhân vật**: hai câu trong kịch bản chưa dựng trái với video đã dựng (Tom đi bộ tới lớp, đi xe buýt; Mai đi
  xe buýt hằng ngày) — sửa trước khi dựng: Tom đi xe máy tới trường, Mai đạp xe đi dạy (file 06 mục 9.4).

### File

| File | Thay đổi |
|---|---|
| `agents/lesson_video/script.py`, `slides.py` | Người nói có `badge` (chữ trong hình tròn) |
| `agents/lesson_video/phonemes.py` | Luật KNOWN: chữ cái A đứng riêng giữa câu đọc /ɐ/ |
| `books/ielts_target_5_0/lessons/U07-speaking-1.yaml`, `U07-speaking-2.yaml`, `U07-listening-1.yaml`, `U07-listening-2.yaml`, `U07-reading-1.yaml`, `U07-reading-2.yaml` (+ `.mp4`), `lessons.json` | Sáu video Unit 7 (Speaking & Vocabulary, Listening, Reading) |
| `books/ielts_target_5_0/lessons/U07-writing-1.yaml`, `U07-writing-2.yaml`, `U07-consolidation.yaml`, `U07-exam-reading-1.yaml`, `U07-exam-reading-2.yaml` (+ `.mp4`) | Năm video Unit 7 (Writing, Consolidation, Exam practice) |
| `books/ielts_target_5_0/work/subs.json`, `work/transcripts/U07-L1C…L3C.json`, `.txt` | Phụ đề Track 76–79 |
| `agents/tests/test_lesson_video.py` | Test `badge`; `phonemes` bắt chữ cái A; test video Unit 7 |
| `tests/web/book.e2e.mjs` | Thẻ Unit 7: 11 nút video, sáu nhóm, từ 5 phút; nút Reading 2 mở phiên Reading, nút Exam practice: Reading 2 mở phiên Consolidation & Exam practice |
| `docs/agent-hoc-tap/06-video-bai-giang.md` | Mục 3d mới, mục 4, mục 7 (bảng `say`, bốn lỗi mới), mục 8.3, mục 9.4 |
| `docs/agent-hoc-tap/04-checklist.md` | P2-87; đợt 52 ở P2-33 |
| `docs/agent-hoc-tap/README.md`, `CLAUDE.md`, `agents/README.md` | Đợt 52 |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn |
| `cd agents && python -m pytest -q` | 172 passed, 5 skipped (thêm 2 test: chữ trong hình tròn theo `badge`; video Unit 7 — khung đỏ, đáp án hiện sau, `sub` ở mọi `track`, không câu bị cắt "…", không câu còn ⚠ ở `phonemes`, lặng dưới 3 giây, từ 5 phút, Kokoro, năm người nói `badge` A–E; test `phonemes` thêm hai câu chữ cái A; 5 test bỏ qua là video tiếng Nhật, cần `misaki[ja]`) |
| `node --test "tests/web/*.test.mjs"` | 27 passed |
| `node tests/web/book.e2e.mjs` | E2E OK (thẻ Unit 7: 11 nút video, hai nút mở đúng phiên) |
| `python -m lesson_video check` / `phonemes` (11 kịch bản) | Hợp lệ, không câu nào có ⚠ |
| `ffmpeg -i <video>.mp4 -af silencedetect=noise=-45dB:d=3 -f null -` | Không có khoảng lặng từ 3 giây |
| Xem trước khung hình (`scenepick.py`) và khung hình bản dựng | Khung đỏ đúng chỗ, chữ đủ to, không câu nào bị cắt |

### Còn treo

- 4 video luyện nói thêm mỗi unit cho Unit 4–7 (file 06 mục 9, P2-57).
- Video cũ còn khoảng lặng từ 3 giây (P2-71) và câu bị cắt "…" (file 06 mục 7) — người học không muốn sửa video cũ.

---

## Đợt 51 — 18/12/2026: IELTS Target 5.0 Unit 6 · Place — video bài giảng

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 50 (đã lên `main`). Xong phần nào thì đưa lên `main` (đã lên: Speaking &
Vocabulary, Listening; Reading, Writing; Consolidation, Exam practice — commit này, đủ 11 video). Checklist
P2-86 (và P2-33); chi tiết ở [06-video-bai-giang.md](06-video-bai-giang.md) mục 3c, 4, 8.2.

### Yêu cầu

Người học: "tiếp tục video cho ielts 5 book unit tiếp theo, xong rồi push main luôn" — Unit 6 · Place (sách in tr. 74–85),
theo kế hoạch file 06 mục 8.2. Vẫn theo các yêu cầu cũ: xong tới đâu đưa lên `main` tới đó, không sửa video cũ, không khoảng
lặng từ 3 giây, lời luôn hiện (cả khi phát audio của sách), hình trong sách ở mọi video, đáp án hiện sau.

### Đã làm

- **`U06-speaking-1`** (tr. 74, 9:36): bản đồ và bốn ảnh 1A, Track 59 đọc lại bằng bốn giọng (Ubaid `am_liam`, Gulay
  `af_sarah`, Cinzia `bf_emma`, Mohammed `bm_george`), khung từ 1B, nối người nói – từ 1C, Grammar check present perfect
  (all / whole / always / since) và nói theo, Exam tip, câu trả lời mẫu của Tom và Mai, đến lượt bạn. Bản đồ của sách chỉ
  Bodrum mà Gulay nói Fethiye — video nói rõ.
- **`U06-speaking-2`** (tr. 75, 9:49): tính từ 2A, 2B, so sánh nhất, very / too, much / many, Watch out, Pronunciation check
  (Track 60: Tom đọc), hai thẻ đề Phần 2 — Tom nói về Đà Lạt, Emma về London (khung đỏ theo từng ý trên thẻ).
- **`U06-listening-1`** (tr. 76, 11:42): Track 61 phát theo ba đoạn (mỗi đoạn một lần cho bài A và bài B / C / D), phụ đề từng
  câu; bản đồ miền nam nước Anh cắt riêng cho chữ cái đủ to, dải chữ Tunbridge Wells, Ronda; đường đi của Leo (khung đỏ từng
  chặng); Exam tip và Tapescript tr. 289 (chỗ người nói nhắc lại).
- **`U06-listening-2`** (tr. 77, 13:03): Track 66 chia hai phần (lời dẫn câu 5–10 ở cuối file phát trước phần hai), câu 1–4
  đúng / sai kèm câu nghe được, bản đồ khu khách sạn, đi lại theo lời chỉ đường, tự đánh giá, giới từ chỉ vị trí, Watch out.
- **`U06-reading-1`** (tr. 78–79, 10:35): đề 1A–D, bài Barcelona (Mai đọc, khung đỏ từng đoạn), 1E–G chức năng của đoạn
  văn, bài Venice cắt theo cột, 2A điền câu chủ đề cho năm đoạn, 2B và Exam tip. Answer key không có Reading 1–2: đáp án suy
  ra từ bài, ghi ở đầu kịch bản.
- **`U06-reading-2`** (tr. 79–80, 7:24): Exam tip, 3A chỉ đọc câu chủ đề, 3B đoán đoạn, bài Dubai, câu 1–5 tìm đoạn, câu
  6–11 điền tối đa ba từ (đáp án theo Answer key Reading 3C, kèm câu bằng chứng), tự đánh giá 3D–E. Answer key in "low
  custom duties" mà bài viết "Low customs duties" — video dùng chữ trong bài.
- **`U06-writing-1`** (tr. 81, 5:36): hai ảnh 1A, tám lời bình 1B–C (thành phố / nông thôn, tích cực / tiêu cực), 1D, đề
  bài viết 1E, đến lượt bạn.
- **`U06-writing-2`** (tr. 82, 7:24): sáu ý 2A, bài luận của học viên 2B (Tom đọc, hai dải), sáu câu chủ đề 2C, Exam
  tip câu chủ đề và câu bổ trợ, 2D, đến lượt bạn lập dàn ý. Answer key không có Writing 1–2: đáp án suy ra từ bài luận.
- **`U06-consolidation`** (tr. 83, 9:35): Speaking A–B, Track 67 đọc lại bằng bốn giọng học viên (slide mở đầu bảy người
  nói), Speaking D điền bảy cụm từ, câu trả lời mẫu của Tom và Mai, đến lượt bạn, Vocabulary A–B, sửa sáu lỗi. Học viên 3 nói
  thủ đô Thổ Nhĩ Kỳ là Istanbul — Emma nói rõ là Ankara.
- **`U06-exam-listening-1`** (tr. 84–85, 9:52): câu 1–12, Track 69 đọc lại bằng ba giọng (người môi giới nhà đất dẫn hai vợ
  chồng xem nhà): ghi chú câu 1–5, bản đồ câu 6–8, bản vẽ ngôi nhà câu 9–12. Tapescript có câu "the kitchen is to the
  right of the back of the house" không khớp bản vẽ — đáp án câu 12 theo manh mối rõ, video nói rõ.
- **`U06-exam-listening-2`** (tr. 85, 7:58): câu 13–20, Track 70 (bài giảng về điều làm nên một thành phố tốt) đọc lại bằng
  giọng giảng viên, đáp án a / b / c và Exam tip về cách nói khác (paraphrase). Answer key không có Consolidation và Exam
  practice: đáp án suy ra theo Tapescript.
- **Phụ đề audio** (đợt 48): chép lời U06-L1A, L3A bằng `transcribe` (`work/transcripts/`), soát từng câu với Tapescript vào
  `work/subs.json` (U06-L1A, L1B, L1C, L1D, L2A, L3A), ghi `sub` bằng `subs --write`.
- **Khung lời dưới video cắt "…"**: xem khung hình bản dựng thấy ba câu dài ở hai video Speaking bị cắt mà không báo. Thêm
  `slides.caption_cut` (đo bằng phông và bề rộng thật của khung lời) và ⚠ trong `check` cho câu thoại, dòng `read`, câu phụ
  đề; tách đôi các câu, dựng lại. Kịch bản cũ còn 8 câu bị cắt (file 06 mục 7) — không sửa video cũ.
- **Slide mở đầu bảy người nói**: thẻ hẹp làm tên bị cắt ("En", "To") → từ 5 người nói dùng thẻ dọc gọn (hình tròn ở trên,
  tên và vai ở dưới); 4 người trở xuống như cũ.
- Hồ sơ nhân vật thêm chi tiết (file 06 mục 9.4); bảng `say` thêm tên riêng Unit 6 (file 06 mục 7).

### File

| File | Thay đổi |
|---|---|
| `agents/lesson_video/slides.py` | Slide mở đầu từ 5 người nói: thẻ dọc gọn; `CAPTION_W`, `caption_cut` |
| `agents/lesson_video/cli.py` | `check` báo câu bị cắt "…" ở khung lời |
| `books/ielts_target_5_0/lessons/U06-speaking-1.yaml`, `U06-speaking-2.yaml`, `U06-listening-1.yaml`, `U06-listening-2.yaml` (+ `.mp4`), `lessons.json` | Bốn video Unit 6 (Speaking & Vocabulary, Listening) |
| `books/ielts_target_5_0/lessons/U06-reading-1.yaml`, `U06-reading-2.yaml`, `U06-writing-1.yaml`, `U06-writing-2.yaml` (+ `.mp4`) | Bốn video Unit 6 (Reading, Writing) |
| `books/ielts_target_5_0/lessons/U06-consolidation.yaml`, `U06-exam-listening-1.yaml`, `U06-exam-listening-2.yaml` (+ `.mp4`) | Ba video Unit 6 (Consolidation, Exam practice) |
| `books/ielts_target_5_0/work/subs.json`, `work/transcripts/U06-L1A…L3A.json`, `.txt` | Phụ đề Track 61–66 |
| `agents/tests/test_lesson_video.py` | Test slide bảy người nói; test video Unit 6 (đủ 11 video, sáu track của sách) |
| `tests/web/book.e2e.mjs` | Thẻ Unit 6: 11 nút video, sáu nhóm, từ 5 phút; nút Exam practice: Listening mở phiên Consolidation & Exam practice |
| `docs/agent-hoc-tap/06-video-bai-giang.md` | Mục 3c mới, mục 4, mục 7 (bảng `say`, hai lỗi mới), mục 8.2 (cách đã làm), mục 9.4 |
| `docs/agent-hoc-tap/04-checklist.md` | P2-86; đợt 51 ở P2-33 |
| `docs/agent-hoc-tap/README.md`, `CLAUDE.md` | Đợt 51 |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn |
| `cd agents && python -m pytest -q` | 170 passed, 5 skipped (thêm 2 test: slide mở đầu bảy người nói; video Unit 6 — khung đỏ, đáp án hiện sau, `sub` ở mọi `track`, không câu bị cắt "…", lặng dưới 3 giây, từ 5 phút; 5 test bỏ qua là video tiếng Nhật, cần `misaki[ja]`) |
| `node --test "tests/web/*.test.mjs"` | 27 passed |
| `node tests/web/book.e2e.mjs` | E2E OK (thẻ Unit 6: 11 nút video, nút Exam practice: Listening mở đúng phiên) |
| `python -m lesson_video check` / `phonemes` (11 kịch bản) | Hợp lệ; ⚠ còn lại là "close" (tính từ) và "working lives" (danh từ), ghi ở đầu kịch bản |
| `ffmpeg -i <video>.mp4 -af silencedetect=noise=-45dB:d=3 -f null -` | Không có khoảng lặng từ 3 giây |
| Xem trước khung hình (`scenepick.py`) và khung hình bản dựng | Khung đỏ đúng chỗ, chữ đủ to, không câu nào bị cắt |

### Còn treo

- 4 video luyện nói thêm mỗi unit cho Unit 4–6 (file 06 mục 9, P2-57).
- Video cũ còn khoảng lặng từ 3 giây (P2-71) và câu bị cắt "…" (file 06 mục 7) — người học không muốn sửa video cũ.

---

## Đợt 50 — 05/12/2026: Oxford Word Skills Basic — video cho các phiên Review

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 49 (đã lên `main`). Xong phiên nào thì đưa lên `main` (đã lên: T1–T7;
T8–T10; T11: commit này — đủ 11 phiên). Checklist P2-85 (và P2-59); chi tiết ở [09-oxford-word-skills-basic.md](09-oxford-word-skills-basic.md) mục 5.11.

### Yêu cầu

Người học: "làm luôn video của các phiên review, xong rồi commit push luôn" — 11 phiên Review cuối mỗi module (P2-59 trước đây
ghi "làm nếu người học cần"). Vẫn theo các yêu cầu cũ: xong tới đâu đưa lên `main` tới đó, không sửa video cũ, không khoảng
lặng từ 3 giây.

### Đã làm

- **Khuôn video Review** (file 09 mục 5.11): đủ mọi bài trên các trang Review, đáp án theo Answer key to review units; Emma đọc
  đề và ví dụ, người học tạm dừng làm, Tom đọc đáp án theo nhóm (đáp án ngắn thì đọc lại cả câu); mẹo tiếng Việt ở dòng phụ.
  Cuối video: Tom ↔ Emma hỏi đáp bằng từ của cả module (khớp hồ sơ nhân vật), "Đến lượt bạn", tổng kết. Video ngắn thêm "Nghe
  và viết" 6–8 câu ngoài sách.
- **T1 Basic English** (tr. 23–25, 8:15): Unit 1–7, 9 bài; đồng hồ Unit 2 (nhãn là giờ sau 15 phút), ô chữ Unit 6 (khung
  theo từ), chảo và tem Unit 7; Nghe và viết 6 câu.
- **T2 People** (tr. 42–45, 11:10): Unit 8–16, 16 bài; thẻ ghi chú của Helena bên trái hội thoại Unit 8, hai ô chữ Unit 9, 10
  (date of birth, e-mail address rẽ góc — khung nhiều đoạn), bốn chân dung Unit 13 (đáp án gợi ý).
- **T3 Everyday life** (tr. 61–64, 9:22): Unit 17–23, 13 bài; ô màu Unit 18, câu đố theo mũi tên Unit 19 (từ chạy hình rắn —
  khung từng đoạn), ô chữ thời tiết Unit 21 và bệnh Unit 22.
- **T4 Food and drink** (tr. 75–77, 7:17): Unit 24–28, 8 bài; năm cột màu Unit 25 (đáp án gợi ý) và ô chữ 9 × 9 (14 từ);
  Nghe và viết 6 câu.
- **T5 Getting around** (tr. 87–89, 7:05): Unit 29–33, 8 bài; ô chữ Unit 30 (ô xám ra passenger), hội thoại mua vé kèm ghi chú
  vàng trong sách; Nghe và viết 8 câu.
- **T6 Places** (tr. 105–108, 11:37): Unit 34–41, 14 bài — phiên nhiều bài nhất; ba ô chữ Unit 36, 37, khung chữ Unit 40 (12
  từ, khung nhiều đoạn cho mỗi nhóm), hai tranh phòng khách Unit 41 (mười điểm khác nhau — khung đôi ở hai tranh).
- **T7 Study and work** (tr. 122–125, 8:54): Unit 42–47, 12 bài; bảng People / Subjects / Phrases Unit 43 (khung từng ô), ô chữ
  FOLDER kèm tranh Unit 46, vòng tròn chữ (khung hai mảnh của từ ghép) và ô chữ EMAIL ADDRESS Unit 47; Nghe và viết 6 câu.
- **T8 Hobbies and interests** (tr. 138–140, 9:50): Unit 48–53, 12 bài; bảng năm mặt cười Unit 48 (khung đôi: cột và câu),
  bảng kết quả của Chelsea Unit 49 (khung đôi: chỗ trống và cột), vòng tròn chữ Unit 51 (hai nhóm — khung nhiều đoạn), đoạn
  văn thiếu từ và sáu tranh a–f Unit 53. Tên người, ban nhạc ở Unit 51 là đáp án gợi ý của sách in năm 2008 (Emma đọc, nói rõ).
- **T9 Holidays** (tr. 150–152, 8:11): Unit 54–59, 9 bài; đoạn văn Unit 54 (khung đôi: dòng nghĩa và từ trong đoạn văn), đoạn
  văn và khung từ Unit 57 (khung ba đoạn). Answer key tr. 231 in "2 suite" ở Unit 55 bài 2 — đúng là en suite (video nói rõ).
- **T10 Social English** (tr. 168–171, 9:21): Unit 60–69, 14 bài; lưới cụm từ Unit 60 (khung từng ô, cụm rẽ góc), khung câu
  đáp Unit 63, hội thoại điện thoại Unit 69 (khung đôi: dòng trả lời và câu). Dòng cuối hội thoại Unit 65 sách in A — người
  nói là B (video nói rõ). Hai lỗi in mới ghi ở file 09 mục 3.3.
- **T11 Language — hai video** (sáu trang, 21 bài; gộp một video thì khoảng 19 phút, quá 15): `T11-review-language-1` (Unit
  70–75, tr. 193–196, 10:00, 10 bài: sáu tranh và ô chữ NECESSARY Unit 70, ô chữ động từ bất quy tắc Unit 72 chia hai cảnh ngang /
  dọc, bảng in / at / on Unit 74 — nhãn In / At / On nằm trên hàng tiêu đề, Emma đọc đoạn văn Unit 75 rồi chữa câu, trục thời
  gian) và `T11-review-language-2` (Unit 76–80, tr. 196–198, 8:44, 11 bài: bảng in / at / on Unit 76, If / When / While Unit 78
  — khung ba đoạn, nghĩa của get Unit 80; phần hỏi đáp là bài ABOUT YOU của Unit 80: Tom, Emma trả lời bốn câu, người học năm
  câu còn lại). Ba lỗi in mới, video nói rõ: Answer key tr. 233 ghi "Across 1 been" (been là ví dụ 3 ngang), đảo số bài 1 và 2
  của Unit 75; tr. 234 câu trả lời mẫu 1–8 của Unit 80 ứng với câu hỏi 2–9 (file 09 mục 3.3).
- **Mỗi phiên một video:** Places và Study and work có bốn trang nhưng chia hai thì mỗi phần chưa tới 7 phút (thời lượng thật
  bằng khoảng 1,04–1,08 lần ước tính), nên gộp một video 7–15 phút. Riêng Language chia hai video (trên).
- **Cách đọc** (lệnh `phonemes`): động từ "use" trong lời dẫn đọc như danh từ → `say: yooz`; câu nhiều chỗ trống viết "…" trong
  câu, đáp án gộp ở "→ ___" cuối câu (`blanks` chỉ điền chỗ trống đầu); lời dẫn dài tách hai dòng để phụ đề không bị cắt.
- **Công cụ** (`lesson_video`): `box` của mục hình nhận danh sách khung `[[x0, y0, x1, y1], …]` (`script.box_rects`); mọi đoạn
  có khung đỏ, nhãn ở đoạn đầu; khung sai bị `check` từ chối.
- Kịch bản sinh từ dữ liệu gọn bằng bộ sinh trong thư mục nháp (ngoài repo); dựng bằng Kokoro, hai luồng song song. Video
  Review không có cảnh `dictation` / `words` nên thẻ từ không đổi (3739).

### File

| File | Thay đổi |
|---|---|
| `agents/lesson_video/script.py`, `agents/lesson_video/slides.py` | `box` nhiều đoạn (`box_rects`) |
| `books/book_oxford_word_skills_basic/lessons/T01-review-basic-english.yaml` (+ `.mp4`) | Video Review Basic English |
| `books/book_oxford_word_skills_basic/lessons/T02-review-people.yaml` (+ `.mp4`) | Video Review People |
| `books/book_oxford_word_skills_basic/lessons/T03-review-everyday-life.yaml` (+ `.mp4`) | Video Review Everyday life |
| `books/book_oxford_word_skills_basic/lessons/T04-review-food-and-drink.yaml` (+ `.mp4`) | Video Review Food and drink |
| `books/book_oxford_word_skills_basic/lessons/T05-review-getting-around.yaml` (+ `.mp4`) | Video Review Getting around |
| `books/book_oxford_word_skills_basic/lessons/T06-review-places.yaml` (+ `.mp4`) | Video Review Places |
| `books/book_oxford_word_skills_basic/lessons/T07-review-study-and-work.yaml` (+ `.mp4`) | Video Review Study and work |
| `books/book_oxford_word_skills_basic/lessons/T08-review-hobbies-and-interests.yaml` (+ `.mp4`) | Video Review Hobbies and interests |
| `books/book_oxford_word_skills_basic/lessons/T09-review-holidays.yaml` (+ `.mp4`) | Video Review Holidays |
| `books/book_oxford_word_skills_basic/lessons/T10-review-social-english.yaml` (+ `.mp4`) | Video Review Social English |
| `books/book_oxford_word_skills_basic/lessons/T11-review-language-1.yaml`, `T11-review-language-2.yaml` (+ `.mp4`), `lessons.json` | Hai video Review Language |
| `agents/tests/test_lesson_video.py` | Test `box` nhiều đoạn; test video Review (một phiên có thể nhiều video) |
| `tests/web/book.e2e.mjs` | Thẻ sách 172 video; nút video trên 11 thẻ Review (Language hai nút) |
| `docs/agent-hoc-tap/09-oxford-word-skills-basic.md` | Mục 3.3 (lỗi in Unit 55, 65, 72, 75, 80), mục 5.3a (khung nhiều đoạn), mục 5.11 mới, mục 6 |
| `docs/agent-hoc-tap/04-checklist.md` | P2-85; đợt 50 ở P2-59 |
| `docs/agent-hoc-tap/README.md`, `CLAUDE.md` | Đợt 50 |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn: Oxford Word Skills Basic 172 video |
| `cd agents && python -m pytest -q` | 168 passed, 5 skipped (test video Review: id, 7–15 phút, không khoảng lặng từ 3 giây, chương khớp trang, đủ unit của module) |
| `node --test "tests/web/*.test.mjs"` | 27 passed |
| `node tests/web/book.e2e.mjs` | E2E OK (thẻ sách 172 video; nút video trên 11 thẻ Review) |
| `python -m lesson_video check` / `phonemes` (12 kịch bản) | Hợp lệ, không còn ⚠ |
| `ffmpeg -i <video>.mp4 -af silencedetect=noise=-45dB:d=3 -f null -` | Không có khoảng lặng từ 3 giây |
| Xem trước khung hình (`scenepick.py`) và khung hình bản dựng | Khung đỏ đúng ô từng từ, đúng tranh; chữ đủ to |

### Còn treo

- Video cũ còn khoảng lặng từ 3 giây (P2-71) — người học không muốn sửa.

---

## Đợt 49 — 04/12/2026: Oxford Word Skills Basic — module Language (Unit 70–80), 22 video

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 48 (đã lên `main`). Xong unit nào thì đưa lên `main` một commit (đã lên:
Unit 70 `14ee42c`, Unit 71 `7bea6a1`, Unit 72 `3117f21`, Unit 73 `d1d8d7a`, Unit 74 `910f58a`, Unit 75 `b543ef1`, Unit 76 `ab38dc8`, Unit 77 `27f9bef`, Unit 78 `5a3a5a5`, Unit 79 `0124f22`, Unit 80: commit này). Checklist P2-84 (và P2-59); chi tiết ở [09-oxford-word-skills-basic.md](09-oxford-word-skills-basic.md) mục
5.7, 5.9.

### Yêu cầu

Người học: "complete module cuối của sách oxford basic xong rồi commit push main luôn" — module Language (Unit 70–80), module
cuối của sách. Như đợt 42–44: mỗi unit hai video (bài giảng, nghe – viết), xong unit nào đưa lên `main` unit đó ("tiếp tục xong
tới đâu commit push main tới đó"); không sửa video cũ ("ko sửa cái cũ"); không khoảng lặng từ 3 giây.

### Đã làm

- **Word list Unit 70–80** (166 mục, 85 từ chưa có ở Unit 1–69) thêm vào `work/wordlist.json` ngay từ đầu đợt, hết Word list
  cuối sách (nay 2250 mục). Hai lần OCR như đợt 37–44, soát từng dòng bằng tờ ảnh cắt dòng: không sót mục nào. Mục nhiều nghĩa
  giữ chú thích ở `def` (*get* sáu nghĩa, *at* / *in* / *on* =time và =place, *take off* hai nghĩa); dòng *last night, last
  week, last year* và *this evening, this weekend* tách từng khóa.
- **Unit 70 Common adjectives** (unit thường, tr. 172–173, Answer key tr. 221): cặp tính từ trái nghĩa phần A (hai hàng tranh,
  khung theo tranh), Spotlight Position of adjectives (alive, awake, asleep không đứng trước danh từ), thói quen trong lớp phần B
  (tám bong bóng, bốn cảnh) và Glossary (hai cảnh). Đủ bài 1–5; bài 3 Test yourself dùng tám tranh, nhãn hiện khi Tom trả lời.
  Thêm tạo từ trái nghĩa un- / im- / -less, Nghe và viết, Nói 1 (học từ mới thế nào), Nói 2.
- **Unit 71 Common adverbs** (unit khó, tr. 174–175, Answer key tr. 221): trạng từ nhấn mạnh only, even, still, especially =
  particularly (bảng phần A, hai cảnh, khung theo hàng) và mức độ a bit / a little → absolutely (thang mức độ khung theo từ, bảng
  phần B hai cảnh), Spotlight Gradable and ungradable adjectives. Đủ bài 1–5 (bài 4 có câu cả hai đáp án đều đúng; bài 5 đáp án
  gợi ý). Thêm vị trí của only / even / still, Nghe và viết, Nói 1, Nói 2, ôn tập 6 lỗi hay gặp (very delicious, a bit good, I very
  like…) và Part 2 "a day when you were extremely busy" (bài mẫu của Tom: ngày trước Tết ở cửa hàng hoa của mẹ; của Emma: ngày
  đầu ở TP. Hồ Chí Minh).
- **Unit 72 Irregular verbs** (unit khó, tr. 176–177, Answer key tr. 222): 35 động từ bất quy tắc với quá khứ (bảng A) và quá
  khứ phân từ (bảng B), khung theo cột; Spotlight ever. Đủ bài 1–9 (bài 2: chuỗi chữ, khung theo từ; bài 5: khung động từ, nhãn là
  đáp án; bài 4 và 9 Test yourself; bài 8 ABOUT YOU là Nói 1: Tom và Emma trả lời tám câu Have you ever…?). Thêm nhóm dễ nhớ,
  Nghe và viết, Nói 2, ôn tập 6 lỗi hay gặp (buyed, has went…) và Part 2 "a journey you remember well" (Tom: ngày rời Đà Lạt
  xuống TP. Hồ Chí Minh nhập học; Emma: chuyến đi Sa Pa).
- **Unit 73 Phrasal verbs** (unit khó, tr. 178–179, Answer key tr. 222): 20 cụm động từ, nghĩa dễ hiểu và nghĩa mới (bốn tranh,
  bảng A khung theo hàng, Spotlight), vị trí tân ngữ (bảng B, ba tranh và quy tắc đại từ: Take it off, không nói Take off it).
  Đủ bài 1–6 (bài 3 Test yourself; bài 6 ABOUT YOU là Nói 1). Thêm ghi nhớ go out for a meal / a drink, Nghe và viết, Nói 2,
  ôn tập 6 lỗi hay gặp và Part 2 "a person you get on well with" (Tom: ông nội; Emma: bà).
- **Unit 74 Prepositions of time** (unit thường, tr. 180, Answer key tr. 222): bảng at / on / in (ba cảnh, khung theo ô) và
  Spotlight at (at the weekend, at night, at Christmas). Đủ bài 1–3 (bài 1 gạch cụm sai; bài 2 đoạn văn về Brighton; bài 3
  ABOUT YOU: Tom và Emma trả lời mười câu — Nói 1, rồi người học — Nói 2). Thêm không dùng giới từ trước this / next / last /
  every, đọc ngày tháng, 6 lỗi hay gặp, Nghe và viết, IELTS Part 1 về giờ giấc và ngày lễ.
- **Unit 75 Time words and phrases** (unit khó, tr. 181–182, Answer key tr. 222–223): cuốn lịch phần A (ba cảnh: quá khứ, tương
  lai, bài 3 — khung theo dòng, nhãn là cụm thời gian / đáp án), Glossary, bảng B (before / after, at the moment / in a minute,
  soon / later, until, for / since) và Spotlight for and since. Đủ bài 1–6 (bài 6: dịch từ in đậm sang tiếng Việt). Thêm Nghe
  và viết, Nói 1 (for, since, ago), Nói 2, ôn tập 6 lỗi hay gặp và Part 2 "a plan you have for the near future" (Tom: thi IELTS,
  Tết về Đà Lạt, năm sau đi Úc; Emma: Giáng sinh về London).
- **Unit 76 Prepositions of place and movement** (unit khó, tr. 183–185, Answer key tr. 223): in, at, on chỉ nơi chốn (phần A
  hai cảnh, khung theo ô), giới từ vị trí (tranh phố phần B, nhãn bài 7) và chuyển động (tranh phần C hai hàng). Đủ bài 1–10 (bài
  3 ABOUT YOU là Nói 1; bài 6 ABOUT YOU người học tự nói; bài 7, 10 Test yourself). Thêm Nghe và viết kiểu bản đồ IELTS Listening,
  chỉ đường từ căn hộ của Tom ra chợ (khớp Unit 31) rồi đến lượt bạn, ôn tập 6 lỗi hay gặp (at Ho Chi Minh City, in the bus
  stop…) và Part 2 "the place where you live" (Tom: căn hộ tầng ba trên hiệu thuốc; Emma: căn hộ tầng tám).
- **Unit 77 Link words (1)** (unit thường, tr. 186–187, Answer key tr. 223): and, also, too, as well (bảng A, khung theo hàng) và
  lý do – kết quả: because, because of, (in order) to, so (tranh quán cà phê, khung theo bóng thoại, cửa sổ mưa, người; bảng B).
  Đủ bài 1–5 (bài 3 ABOUT YOU là Nói 1). Thêm but và however (Word list), 6 lỗi hay gặp (Because it was raining, so I…),
  Nghe và viết, IELTS Part 1 câu hỏi Why?, Nói 2.
- **Unit 78 Link words (2)** (unit khó, tr. 188–189, Answer key tr. 223–224): when / if nói về tương lai (bảng A), when / while
  (bảng B hai cảnh có trục thời gian), trình tự firstly / first of all → then / after that / afterwards → finally (hai đoạn văn
  và Glossary phần C). Đủ bài 1–6 (bài 5: đáp án gợi ý; bài 6 ABOUT YOU là Nói 1). Thêm at first ≠ first of all, after ≠ after
  that, IELTS Part 1 với when / if / while, Nghe và viết, ôn tập 6 lỗi hay gặp, Part 2 "a meal you cooked" (Tom: canh cá của
  mẹ; Emma: gỏi cuốn) và thảo luận kiểu Part 3.
- **Unit 79 'have' and 'have got'** (unit khó, tr. 190–191, Answer key tr. 224): have / have got (bảng A khung theo hàng,
  Spotlight: have là động từ thường, have got hay gặp hơn trong câu hỏi, phủ định, không dùng trong câu trả lời ngắn) và have +
  danh từ (bảng B hai cảnh: have breakfast, have a shower, have a swim, have a great time, have a break…). Đủ bài 1–7 (bài 4
  ABOUT YOU là Nói 1; bài 6: bưu thiếp, nhãn hiện khi Tom trả lời). Thêm chú ý had / have got, IELTS Part 1 (gia đình, ngoại
  hình, bữa sáng), Nghe và viết, ôn tập 6 lỗi hay gặp, Part 2 "a holiday you enjoyed" (Tom: Nha Trang; Emma: Phan Thiết) và
  thảo luận kiểu Part 3.
- **Unit 80 'get'** (unit thường, tr. 192, Answer key tr. 224 — unit cuối của sách): sáu nghĩa của get (sơ đồ, khung theo ô:
  arrive, buy, receive, obtain, become, travel by) và Spotlight get (văn nói). Đủ bài 1–3. Thêm get + nơi chốn (get to + nơi;
  get home / here / there / back không có to), get + tính từ, cụm get hằng ngày, get nghĩa là gì (thêm 6 câu), một ngày thứ Hai
  của Tom (thư, ghi chú nghĩa của get bên lề), 6 lỗi hay gặp (got to home, get the station…), Nghe và viết, IELTS Part 1 với get,
  Nói 2; cuối video ôn nhanh cả module Language (mỗi unit một câu) và kết sách: hẹn ôn tập tr. 193–198.

| Unit | Video | Dài | Cảnh có hình | Bài trong sách |
|---|---|---|---|---|
| 70 Common adjectives | `U70-common-adjectives` | 9:09 | 10 | 1–5 (bài 3: Test yourself) |
| **71 Common adverbs** | `U71-common-adverbs` | 12:04 | 6 | 1–5 |
| **72 Irregular verbs** | `U72-irregular-verbs` | 11:50 | 5 | 1–9 (bài 4, 9: Test yourself) |
| **73 Phrasal verbs** | `U73-phrasal-verbs` | 10:42 | 5 | 1–6 (bài 3: Test yourself) |
| 74 Prepositions of time | `U74-prepositions-of-time` | 8:28 | 4 | 1–3 |
| **75 Time words and phrases** | `U75-time-words` | 11:24 | 8 | 1–6 |
| **76 Prepositions of place and movement** | `U76-prepositions-of-place` | 10:48 | 9 | 1–10 (bài 7, 10: Test yourself) |
| 77 Link words (1) | `U77-link-words-1` | 8:19 | 3 | 1–5 |
| **78 Link words (2)** | `U78-link-words-2` | 11:29 | 4 | 1–6 |
| **79 'have' and 'have got'** | `U79-have-have-got` | 10:56 | 5 | 1–7 |
| 80 'get' | `U80-get` | 8:20 | 2 | 1–3 |

- **11 video nghe – viết** (10:13, 10:11, 9:57, 9:31, 10:09, 9:53, 9:41, 10:10, 9:55, 9:39, 9:34), sinh từ `work/dictation/units_70_80.py` (mới): đủ mọi mục Word list của unit, từ thêm theo
  chủ đề, câu giao tiếp khớp hồ sơ nhân vật; không `pause`.

| Unit | Video | Dài | Từ trong sách (dòng · mục Word list) | Từ thêm | Câu giao tiếp |
|---|---|---|---|---|---|
| 70 · Common adjectives | `U70-common-adjectives-dictation` | 10:13 | 30 · 31 | 14 | 34 |
| 71 · Common adverbs | `U71-common-adverbs-dictation` | 10:11 | 25 · 10 | 18 | 32 |
| 72 · Irregular verbs | `U72-irregular-verbs-dictation` | 9:57 | 29 · 2 | 18 | 24 |
| 73 · Phrasal verbs | `U73-phrasal-verbs-dictation` | 9:31 | 25 · 20 | 18 | 30 |
| 74 · Prepositions of time | `U74-prepositions-of-time-dictation` | 10:09 | 27 · 5 | 18 | 30 |
| 75 · Time words and phrases | `U75-time-words-dictation` | 9:53 | 26 · 26 | 18 | 32 |
| 76 · Prepositions of place and movement | `U76-prepositions-of-place-dictation` | 9:41 | 27 · 22 | 18 | 32 |
| 77 · Link words (1) | `U77-link-words-1-dictation` | 10:10 | 25 · 13 | 18 | 28 |
| 78 · Link words (2) | `U78-link-words-2-dictation` | 9:55 | 25 · 11 | 18 | 34 |
| 79 · 'have' and 'have got' | `U79-have-have-got-dictation` | 9:39 | 26 · 19 | 18 | 26 |
| 80 · 'get' | `U80-get-dictation` | 9:34 | 26 · 7 | 18 | 34 |

- Thẻ từ: Unit 70 có 44 thẻ (30 từ trong sách, 14 từ thêm), Unit 71 có 43 (25 + 18), Unit 72 có 47
  (29 + 18), Unit 73 có 43 (25 + 18), Unit 74 có 45 (27 + 18), Unit 75 có 44 (26 + 18), Unit 76 có 45 (27 + 18), Unit 77 có 43 (25 + 18), Unit 78 có 43 (25 + 18), Unit 79 có 44 (26 + 18), Unit 80 có 44 (26 + 18); `vocab.json` nay 3739 thẻ, 80 unit. Word list Unit 71 chỉ có 10 mục, Unit 72 có 2 (ever, give), nên phần 1 thêm cụm
  và câu trên trang (Unit 71: only five minutes, even taller, gradable…; Unit 72: 26 động từ của hai bảng, đọc đủ ba dạng;
  Unit 74 có 5 mục: at six o'clock, on Tuesdays, in the 21st century, at the weekend…).

Thử và sửa trong lúc làm:
- **Dài hơn ước lượng** (Unit 70): bài giảng ước 8:30, dựng thật 9:09 (+7,6 %); nghe – viết ước 9:40, dựng thật 10:13 (+5,7 %).
  Unit thường nhắm ước dưới 9:15 (file 09 mục 5.6).
- **use (động từ)**: hai câu Kokoro đọc /juːs/ → `say` "yooz" (bảng `say` file 09 mục 5.5). Unit 71 có tám câu như vậy (Use
  extremely before…), sửa cả loạt bằng một đoạn mã rồi soát lại `phonemes`.
- **São Paulo** (Unit 71, bài 1; sách in São Paolo): chữ ã làm `phonemes` báo ⚠ như chữ Việt có dấu → `say` "Sao Paulo"; màn
  hình viết đúng tên và ghi chú lỗi in ở dòng tiếng Việt.
- **✓ ✗ không hiện** (Unit 71, bản nháp): chữ trên màn hình không có glyph (file 09 mục 5.3) → viết bằng chữ.
- **Nghe – viết Unit 71 ước ngắn**: bản đầu ước 9:00 (Word list chỉ 10 mục) → thêm cụm trên trang, từ thêm và câu giao tiếp; lần
  sau ước 10:02 thì bớt lại còn 9:40, dựng thật 10:11. Unit 72 bản đầu ước 8:44 → thêm năm động từ và câu giao tiếp; Unit 73 ước 7:58 → thêm từ và câu giao tiếp.
- **Unit khó ước dưới 10 phút** (Unit 73): bản đầu ước 9:59 → thêm cảnh bài 3 theo chiều ngược lại (nghĩa → cụm động từ), ước
  10:30, dựng thật 10:42.
- **Tháng Emma sang Việt Nam** (Unit 74, 75 bản nháp): câu "In September, three years ago" trái Unit 3 (Emma đến Việt Nam
  ngày 4/8/2023) → sửa thành August trong dữ liệu nghe – viết và bài giảng Unit 75, dựng lại nghe – viết Unit 74. Trước khi dựng,
  soát chi tiết nhân vật mới với mục 5.7 (cả hồ sơ các module trước).
- **Emma bơi lúc nào** (Unit 76, bản dựng đầu): "I go there at six every morning" trái Unit 49 (bơi hai ba lần một tuần) →
  "I often go there at six in the morning" (khớp cả Unit 49 và Unit 73), dựng lại trước khi đưa lên `main`.
- **Thán từ Mmm** (nghe – viết Unit 78, bản dựng đầu): Kokoro đọc từng chữ cái "em em em" → đổi câu thành "Wow, this smells
  great!", dựng lại (bảng `say` file 09 mục 5.5). Soát thêm mọi tên riêng của Unit 76–80 bằng bộ tách âm.
- **Kyoto, Parati** (bài giảng Unit 79): Kokoro đọc Kyoto thành "kai-oh-to", nhấn sai Parati — `phonemes` không báo ⚠ vì không
  phải lỗi đã biết; thấy khi soát tên riêng lúc video đang dựng → dừng, `say` "Keyoto", "Parra-tee", dựng lại.
- **Nghe – viết Unit 79 ước dài**: bản đầu ước 10:32 (34 câu giao tiếp, câu dài) → bớt bốn cặp câu, rút gọn ba câu: ước 9:31,
  dựng thật 9:39.
- **Bài giảng Unit 80 ước ngắn**: một trang, ba bài — bản đầu ước 5:26 → thêm get + nơi chốn / tính từ, cụm get hằng ngày, get
  nghĩa là gì, một ngày của Tom, lỗi hay gặp và ôn nhanh cả module: ước 8:01, dựng thật 8:20. Nghe – viết ước 8:43 → thêm ba
  cặp câu: ước 9:19, dựng thật 9:34.
- **Chi tiết nhân vật Unit 80**: bản dựng đầu cho Emma nói "I get a plane home to London!" — nhưng Emma lớn lên ở thị
  trấn nhỏ ven biển (file 06 mục 9.4), London là nơi anh Jack ở và là sân bay chị bay về (Unit 75) → sửa thành "home to
  England", dựng lại trước khi đưa lên `main`.
- **read quá khứ** (Unit 72): Kokoro đọc /riːd/ cả khi là quá khứ / phân từ → `say` "red"; khi đọc cả ba dạng thì `reed, red,
  red` (viết "read" ở `say` thì `phonemes` báo ⚠ nhầm). **was/were**: dấu / đọc thành "slash" → `say` "was or were".
- **Hình bài 2, bài 5** (Unit 72): khung cắt dính nửa số thứ tự của bài bên cạnh → dịch mép trái; vết chữ viết tay dưới khung
  động từ bài 5 → hạ mép dưới khung cắt.
- **Dựng song song**: máy 4 nhân, một lần dựng dùng khoảng 2 nhân, nên dựng hai video cùng lúc. Unit sau dựng trong thư mục nháp
  ngoài repo (liên kết tới sách), xong thì chép kịch bản, video và mục `lessons.json` vào sách, để mỗi commit chỉ có unit đã xong.

### File

| File | Thay đổi |
|---|---|
| `books/book_oxford_word_skills_basic/lessons/U70-common-adjectives.yaml` (+ `.mp4`) | Video bài giảng Unit 70 |
| `books/book_oxford_word_skills_basic/lessons/U70-common-adjectives-dictation.yaml` (+ `.mp4`), `lessons.json` | Video nghe – viết Unit 70 |
| `books/book_oxford_word_skills_basic/lessons/U71-common-adverbs.yaml`, `U71-common-adverbs-dictation.yaml` (+ `.mp4`) | Hai video Unit 71 |
| `books/book_oxford_word_skills_basic/lessons/U72-irregular-verbs.yaml`, `U72-irregular-verbs-dictation.yaml` (+ `.mp4`) | Hai video Unit 72 |
| `books/book_oxford_word_skills_basic/lessons/U73-phrasal-verbs.yaml`, `U73-phrasal-verbs-dictation.yaml` (+ `.mp4`) | Hai video Unit 73 |
| `books/book_oxford_word_skills_basic/lessons/U74-prepositions-of-time.yaml`, `U74-prepositions-of-time-dictation.yaml` (+ `.mp4`) | Hai video Unit 74 |
| `books/book_oxford_word_skills_basic/lessons/U75-time-words.yaml`, `U75-time-words-dictation.yaml` (+ `.mp4`) | Hai video Unit 75 |
| `books/book_oxford_word_skills_basic/lessons/U76-prepositions-of-place.yaml`, `U76-prepositions-of-place-dictation.yaml` (+ `.mp4`) | Hai video Unit 76 |
| `books/book_oxford_word_skills_basic/lessons/U77-link-words-1.yaml`, `U77-link-words-1-dictation.yaml` (+ `.mp4`) | Hai video Unit 77 |
| `books/book_oxford_word_skills_basic/lessons/U78-link-words-2.yaml`, `U78-link-words-2-dictation.yaml` (+ `.mp4`) | Hai video Unit 78 |
| `books/book_oxford_word_skills_basic/lessons/U79-have-have-got.yaml`, `U79-have-have-got-dictation.yaml` (+ `.mp4`) | Hai video Unit 79 |
| `books/book_oxford_word_skills_basic/lessons/U80-get.yaml`, `U80-get-dictation.yaml` (+ `.mp4`) | Hai video Unit 80 |
| `books/book_oxford_word_skills_basic/lessons/vocab.json` | Thẻ từ Unit 70 (44 thẻ), Unit 71 (43), Unit 72 (47), Unit 73 (43), Unit 74 (45), Unit 75 (44), Unit 76 (45), Unit 77 (43), Unit 78 (43), Unit 79 (44), Unit 80 (44) |
| `books/book_oxford_word_skills_basic/work/dictation/units_70_80.py` | Mới: dữ liệu nghe – viết Unit 70–80 |
| `books/book_oxford_word_skills_basic/work/wordlist.json` | Word list Unit 70–80 (166 mục) |
| `agents/tests/test_lesson_video.py` | Đợt 49 trong mô tả test; unit khó 71–73, 75, 76, 78, 79 |
| `tests/web/book.e2e.mjs` | Thẻ sách 160 video; Unit 1–80 mỗi unit hai nút, unit khó 71–73, 75, 76, 78, 79; 80 thanh từ vựng, 3739 từ |
| `docs/agent-hoc-tap/09-oxford-word-skills-basic.md` | Đầu file, mục 5.1, 5.5 (bảng `say`), 5.6, 5.7, 5.8, 5.9, 5.10, 6 |
| `docs/agent-hoc-tap/04-checklist.md` | P2-84; đợt 49 ở P2-59 |
| `docs/agent-hoc-tap/README.md`, `CLAUDE.md` | Đợt 49 |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn: Oxford Word Skills Basic có 92 phiên, 160 video (80 bài giảng, 80 nghe – viết) |
| `cd agents && python -m pytest -q` | 167 passed, 5 skipped (5 test video tiếng Nhật cần `misaki[ja]`) |
| `node --test "tests/web/*.test.mjs"` | 27 passed |
| `node tests/web/book.e2e.mjs` | E2E OK, mọi bước; thẻ Oxford 160 video, Unit 1–80 mỗi unit hai nút (bài giảng 7–10 phút, unit khó 10–15; nghe – viết 9–10 phút), 80 thanh từ vựng, 3739 từ |
| `python -m lesson_video check` / `phonemes` (22 kịch bản) | Hợp lệ, không còn ⚠ |
| `python -m lesson_video wordlist ../books/book_oxford_word_skills_basic --unit U70` (… `U80`) `--level all` | "chưa hiện: 0" |
| `ffmpeg -i <video>.mp4 -af silencedetect=noise=-45dB:d=3 -f null -` (22 video) | Không có khoảng lặng từ 3 giây. Bài giảng: dài nhất 2,36–2,46 giây (cuối cảnh tự trả lời); nghe – viết: dài nhất 2,01–2,09 giây |
| Xem trước khung hình (`scenepick.py`, thư mục xem thử ngoài repo) và khung hình bản dựng | Khung đỏ đúng tranh, đúng bong bóng; nhãn bài 3 hiện đúng lúc; chữ trên hình đủ to |

### Còn treo

- Mười một phiên Review (ôn tập cuối mỗi module) chưa có video: làm nếu người học cần (P2-59 đã xong phần video từng unit).
- Video cũ còn khoảng lặng từ 3 giây (P2-71) — người học không muốn sửa.

---

## Đợt 48 — 03/12/2026: Lời luôn hiện trên video, phụ đề khi phát audio của sách (dựng lại Unit 4–5)

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 47 (đã lên `main`). Checklist P2-83; chi tiết ở
[06-video-bai-giang.md](06-video-bai-giang.md) (đầu file, mục 5–7) và [08-giai-doan-0-a1-a2.md](08-giai-doan-0-a1-a2.md) mục 6.10.

### Yêu cầu

Người học: "các video có phần listen carefully ẩn transcript thì fix lại ko được ẩn transcript luôn show transcript của người
nói kể cả audio nói cũng phải show transcript ra luôn (lỗi này cập nhật từ video của unit 4 trở đi nếu có thấy lỗi) cập
nhật lại các lỗi vừa nói nhớ cập nhật lỗi troubleshoot để các video từ unit 4 ko bị lỗi lại như unit 3 kể cả phần ko show
transcript của video (bỏ listen carefully)", rồi thêm: "phần này chỉ tạo lại video của unit 4 và về sau thôi". Bốn việc:
- bỏ chế độ giấu lời "Listen carefully…": lời người nói luôn hiện;
- lúc phát audio của sách cũng hiện lời đang nói;
- chỉ dựng lại video từ Unit 4;
- ghi vào phần xử lý lỗi để video từ Unit 4 không lặp hai lỗi của Unit 3: lời bị giấu, khung trong sách mà bài tập dùng
  không hiện (đợt 47).

### Đã làm

- **Bỏ `hide_text`.** Trước đây cảnh nghe có `hide_text: true` thì thanh phụ đề chỉ hiện người nói và "Listen carefully…".
  - `slides.py` bỏ nhánh này; `script.py` bỏ trường, kịch bản còn dòng `hide_text` thì báo lỗi rõ ("`hide_text` đã bỏ từ
    đợt 48 … xóa dòng `hide_text`") thay vì âm thầm bỏ qua.
  - Xóa `hide_text` ở 9 kịch bản IELTS, ghi lý do ở đầu kịch bản. Dựng lại 6 video từ Unit 4: `U04-speaking-1` (Track 39),
    `U04-writing-1` (Track 44), `U04-consolidation` (Track 46), `U05-speaking-1` (Track 48), `U05-speaking-2` (Track 50–51),
    `U05-exam-listening` (Track 56). `U01-exam-listening`, `U02-speaking-2`, `U03-exam-listening` không dựng lại theo lời
    người học, nên video còn giấu lời (đầu kịch bản ghi rõ).
  - `U04-consolidation`: Mai đọc cả người nói 2 và 3 nhưng vai ghi "speaker 2" (lộ ra khi lời hiện) → "speakers 2 & 3".
- **Phụ đề khi phát audio của sách.** Trước đây dòng `track` chỉ hiện nút ▶ và nhãn track.
  - Dòng `track` có `sub` = `[[giây trong file, "lời"], …]` (`script.py`). Kiểm: giây tăng dần, nằm trong `start`…`end`, lời
    không trống, chỉ dùng cho dòng `track`, không dùng ở cảnh `jp` (câu đã hiện ở thẻ).
  - `timeline.py` chia đoạn nghe thành từng khung theo câu: câu đầu hiện từ đầu đoạn, mỗi câu sau đổi đúng giây của nó, câu
    cuối kéo tới hết đoạn và chỗ nghỉ. Âm thanh không đổi, nên thời lượng video như cũ.
  - `slides.py`: thanh phụ đề có vạch đỏ bên trái, nút ▶, nhãn track (chữ đỏ nhỏ) và câu đang nói (tối đa ba dòng, thu nhỏ
    nếu dài), dòng `vi` nếu có. Dòng `track` chưa có `sub` (video cũ) vẫn vẽ như trước.
  - Lệnh mới `python -m lesson_video subs <kịch bản> [--write] [--refresh]` (`subs.py`): lấy câu của `work/subs.json` (phụ đề
    đã soát của cả file nghe) nằm trong đoạn của từng dòng `track`, cộng câu đang nói dở lúc đoạn bắt đầu, bỏ câu chỉ còn
    dưới 0,4 giây ở cuối đoạn; track chưa soát thì in bản nháp từ lời chép `work/transcripts/` (chia câu theo dấu câu và chỗ
    nghỉ, câu dài chia ở dấu phẩy, mẩu ngắn gộp, sửa chữ hoa đầu đoạn và số dính chữ). `check` in ⚠ cho đoạn nghe chưa có
    phụ đề.
- **Phụ đề đã soát.**
  - IELTS Target 5.0 (`work/subs.json`): Track 41, 43, 52, 53, 54 — 137 câu; chữ theo Tapescript (sách in tr. 284–288, OCR
    sẵn trong `work/ocr-cache.json`), mốc theo lời chép.
  - English Unlimited A2 (`work/subs.json`): 18 track (1.45–1.50, 1.52, 1.53, 2.1–2.10) — 236 câu; chữ theo lời chép đã soát
    với trang sách, hội thoại ghi tên người nói (Sang-mi, Mick, Mr Donovan, Tom, Carole, Estrella, Alicja, Owner, Mike). Đã
    sửa: Kafé Kontakt, Cesária Évora, năm viết bằng số, CD, MP3, driving licence, yoghurts.
  - Ghi vào 11 kịch bản bằng `subs --write`: IELTS `U04-listening-1`, `-2`, `U05-listening-1`, `-2`; A2 `U04-lesson-1`,
    `U04-lesson-2`, `U04-target`, `U05-explore`, `U05-lesson-1`, `U05-lesson-2`, `U05-target` (74 dòng `track`).
- **Dựng lại 17 video** bằng Kokoro (6 bỏ `hide_text`, 11 có phụ đề audio), mỗi video đo `silencedetect`: kết quả ở bảng
  Kiểm thử.
- **Soát lỗi kiểu Unit 3 ở Unit 4–5 (IELTS).** Kết xuất trang Speaking & Vocabulary và Writing (sách in tr. 46–47, 53–54,
  58–59, 65–66) và đối chiếu với cảnh của kịch bản: ảnh, thẻ đề, khung từ, Grammar check, Watch out, Pronunciation check,
  đề bài, ghi chú của học viên, bài luận, Exam tip đều có trên hình (khung từ Vocabulary 1C Unit 5 hiện ở dòng phụ dưới tiêu
  đề; Exam tip Writing 3 Unit 4 ở lời Emma và phần tổng kết). Không phải làm lại video nào vì lỗi này.
- **Quy tắc và mục xử lý lỗi** cho video từ Unit 4:
  - file 06: đầu file, quy trình (mục 5 bước 2), trường của cảnh và dòng (mục 6), ba mục lỗi mới ở mục 7 ("Giấu lời khi
    nghe", "Phát audio mà thanh phụ đề chỉ có nhãn track", "Khung trong sách mà bài tập dùng không hiện"), mục 8, 8.1,
    kế hoạch Unit 6 (mục 8.2), soát tay trước khi commit (mục 10), lịch sử từng video (mục 4);
  - file 08: mục 6.4 (bước phụ đề), 6.7, mục mới 6.10;
  - `CLAUDE.md`, `agents/README.md` (lệnh `subs`).
- **Test**:
  - `test_hidden_captions_are_gone`: kịch bản có `hide_text` bị từ chối.
  - `test_book_audio_shows_the_line_being_said`: khung theo câu, đúng thời lượng, thanh phụ đề vẽ câu.
  - `test_bad_subtitles_are_rejected`: giây không tăng, ngoài đoạn, lời trống, `sub` ở câu thoại; cảnh `jp` có `sub`
    (test tiếng Nhật).
  - `test_subs_tool_drafts_selects_and_fills`: bản nháp, chọn câu theo đoạn, ghi và viết lại kịch bản.
  - `test_unit4_on_book_audio_always_shows_the_words`: mọi dòng `track` (trừ cảnh `jp`) của kịch bản từ Unit 4 ở mọi sách
    có `sub` khớp `work/subs.json`.
  - Bỏ `hide_text` khỏi kịch bản mẫu của test Exam.

Thử và sửa trong lúc làm:
- **Xem trước bằng bộ đọc `silent`** các khung lúc phát audio (U04-lesson-2, U05-listening-2) trước khi dựng thật: nhãn
  track, câu đang nói, câu dài xuống dòng vừa khung.
- **Câu chỉ lóe lên ở cuối đoạn**: một câu bắt đầu 0,03 giây trước `end` vẫn được chọn → bỏ câu còn dưới 0,4 giây ở cuối đoạn,
  viết lại bằng `--refresh`.
- **Bản nháp từ lời chép**: lời chép viết hoa từ đầu mỗi đoạn ("Of course, You must…"), dính số vào chữ ("until1956"), tách
  mẩu quá ngắn ("Irregular." "Seven.") → hạ chữ thường từ chức năng, tách số, gộp mẩu ngắn sát nhau.
- **Máy khởi động lại** khi còn một video (`U05-target`): video trước đó (`U05-lesson-2`) đã dựng xong (giải mã hết, khớp
  `lessons.json`); dựng nốt `U05-target`. Hai hàng dựng chạy song song (file 06 mục 7 khuyên chạy từng video một): không lỗi,
  nhưng mỗi video lâu hơn.

### File thêm, sửa

| File | Thay đổi |
|---|---|
| `agents/lesson_video/subs.py` | Mới: lệnh `subs` (chọn câu theo đoạn, bản nháp từ lời chép, ghi vào kịch bản) |
| `agents/lesson_video/script.py` | Trường `sub` của dòng và kiểm tra; bỏ `hide_text` (báo lỗi rõ) |
| `agents/lesson_video/timeline.py` | Đoạn nghe có `sub` chia khung theo câu |
| `agents/lesson_video/slides.py` | Thanh phụ đề lúc phát audio có lời; bỏ nhánh "Listen carefully…" |
| `agents/lesson_video/cli.py` | Lệnh `subs`; `check` nhắc đoạn nghe chưa có phụ đề |
| `agents/tests/test_lesson_video.py`, `agents/tests/test_japanese_video.py` | Test ở trên |
| `books/ielts_target_5_0/work/subs.json`, `books/book_english_unlimited_a2_elemetary/work/subs.json` | Mới: phụ đề đã soát |
| `books/ielts_target_5_0/lessons/*.yaml` (13 kịch bản) | Bỏ `hide_text` (9); thêm `sub` (4); vai "speakers 2 & 3" |
| `books/book_english_unlimited_a2_elemetary/lessons/*.yaml` (7 kịch bản) | Thêm `sub` |
| `books/*/lessons/*.mp4` (17 video), `lessons.json` | Dựng lại |
| `docs/agent-hoc-tap/06-video-bai-giang.md`, `08-giai-doan-0-a1-a2.md` | Quy tắc, mục xử lý lỗi, lịch sử |
| `docs/agent-hoc-tap/04-checklist.md`, `README.md`, `CLAUDE.md`, `agents/README.md` | Đợt 48, P2-83, lệnh `subs` |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python -m lesson_video check` (20 kịch bản đã đổi) | OK; ⚠ "đoạn nghe chưa có phụ đề" chỉ còn ở kịch bản Unit 0–3 |
| Dựng lại 17 video bằng Kokoro | Thời lượng và chương như bản cũ (chỉ khác số byte). IELTS: `U04-speaking-1` 8:07, `U04-writing-1` 7:49, `U04-consolidation` 6:25, `U04-listening-1` 6:01, `U04-listening-2` 9:36, `U05-speaking-1` 5:10, `U05-speaking-2` 7:18, `U05-exam-listening` 7:38, `U05-listening-1` 9:26, `U05-listening-2` 8:57. A2: `U04-lesson-1` 13:18, `U04-lesson-2` 13:57, `U04-target` 6:32, `U05-lesson-1` 9:35, `U05-lesson-2` 16:35, `U05-target` 7:33, `U05-explore` 11:59 |
| `ffmpeg … silencedetect=noise=-45dB:d=3` (17 video, so với bản cũ lấy từ git) | 10 video không có khoảng lặng từ 3 giây; 7 video còn khoảng lặng giống hệt bản cũ từng giá trị (âm thanh không đổi): IELTS `U05-speaking-1` 1, `U05-listening-1` 3; A2 `U04-lesson-1` 12, `U04-lesson-2` 9, `U05-explore` 4, `U05-lesson-1` 9, `U05-lesson-2` 18 (3,0–5,4 giây) — P2-71 |
| Xem khung hình của video mới | Đoạn trước đây giấu lời (Track 39, 46) hiện lời và tên người nói; lúc phát Track 41, 2.1, 2.2, 2.7 thanh phụ đề có nhãn track và đúng câu đang nói |
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn (dựng hai lần không đổi) |
| `cd agents && python -m pytest -q -rs` | 167 passed, 5 skipped (5 test tiếng Nhật cần `misaki[ja]`) |
| `node --test "tests/web/*.test.mjs"` | 27 passed |
| `node tests/web/book.e2e.mjs` | E2E OK, mọi bước |

### Còn treo

- Video Unit 1–3 không dựng lại (người học: "chỉ tạo lại video của unit 4 và về sau thôi"): `U01-exam-listening`,
  `U02-speaking-2`, `U03-exam-listening` còn giấu lời; 21 video Unit 0–3 phát audio (IELTS 7, A2 14) chưa có phụ đề audio.
- Video nghe – viết của Oxford Word Skills Basic (cảnh `dictation`) vẫn hiện "Listen and write…" lúc đọc từ: đây là bài chép
  chính tả, lời hiện ngay sau khi đọc xong (mở đáp án), không phải giấu hẳn.
- Video tiếng Nhật (cảnh `jp`) hiện câu của file nghe ở thẻ và dòng `en` / `vi`, không dùng `sub`.

## Đợt 47 — 03/12/2026: Làm lại video IELTS Unit 3 · Speaking 1 (khung cụm từ 1B), bỏ tên bộ đọc / giọng trên video

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 46 (đã lên `main`). Checklist P2-82; chi tiết ở
[06-video-bai-giang.md](06-video-bai-giang.md) mục 3, 4.

### Yêu cầu

- Người học gửi ảnh bài Speaking 1B (sách tr. 34) và nhắn: "review lại unit 3 speaking 1 trong video ko show box này". Khung
  cụm từ của bài ("This picture shows people ... ing. / These people work in / on / for ... / This is a good job because ... /
  I would / wouldn't like to do this job because ... / This job is easy / difficult / interesting / boring because ...")
  không có trong video.
- Sau đó: "video bỏ những từ Kokoro af_heart..... trên video đi nữa".
- Trong lúc dựng, người học thêm: không ẩn lời thoại ("ko được ẩn transcript"). Video này vì thế cũng hiện lời ở đoạn Emma đọc
  tên nghề; phần còn lại của yêu cầu đó (bỏ hẳn chế độ ẩn lời, audio của sách có phụ đề) là đợt 48.

### Đã làm

- **Soát video cũ** (dựng đợt 12, sửa đợt 25):
  - không có hình nào trong sách: bốn ảnh 1A là lưới chữ 2×2;
  - "Đến lượt bạn" của bài B chỉ ghi câu hỏi, năm cụm từ của khung không hiện ở đâu;
  - còn 12 dòng `wait` (4–10 giây), đáp án lướt qua theo từng câu;
  - thiếu câu dùng từ điển của Exam tip; câu 4 bài 1E thiếu "Not everyone could do it.";
  - Tom "grew up in my village" và "My sister is a lawyer", trong khi hồ sơ nhân vật ghi Đà Lạt và chị là y tá.
- **Làm lại `U03-speaking-1`** theo khuôn Unit 5 (đáp án hiện sau, hình trong sách ở mọi bài): 22 cảnh, 142 câu, 11:35, 15 chương (bản cũ 6:29, 11 chương).
  - **Khung cụm từ 1B** ở hai cảnh `figure`. Cảnh `practice` không có hình, nên "Đến lượt bạn" của bài B là cảnh `figure`.
    - Lúc giảng: khung đỏ theo lời dẫn bài B, rồi từng cụm trong năm cụm (Emma giải thích cách dùng), rồi cả khung.
    - Lúc "Đến lượt bạn": bốn ảnh và khung cụm từ cùng lúc. Emma gợi ý từng ảnh rồi nhắc tạm dừng video, nói một phút,
      ghi âm lại.
  - **Hình trong sách**: bốn ảnh 1A, Vocabulary 1A–B (khung theo từng chỗ trống), 1C, bài 1D và Exam tip, sáu câu 1E
    (trang PDF 36), khung Watch out.
  - **Đáp án hiện sau**:
    - nghe – chép tên nghề: Emma đọc mỗi từ hai lần, phụ đề hiện lời, rồi hiện tất cả đáp án kèm mẹo chính tả;
    - nghe lại các từ rồi mới hiện trọng âm;
    - 1C, 1E, 1F làm trước rồi hiện tất cả đáp án.
  - **Không `wait`**; câu cuối mỗi cảnh `pause` tối đa 1 giây.
  - **Thêm phần còn thiếu**: câu dùng từ điển của Exam tip, câu 4 bài 1E đủ, "Đến lượt bạn" cho bài 1D (4 câu hỏi), thư
    mẫu của Tom về nghề muốn làm.
  - **Tom khớp hồ sơ** (file 06 mục 9.4): lớn lên ở Đà Lạt, làm thêm ở quán cà phê, chị là y tá, chú là phi công.
- **Bỏ tên bộ đọc / giọng trên video.**
  - Slide mở đầu: thẻ người nói chỉ còn tên và vai. `Slides(lesson, bdir)` bỏ tham số `voices` và dòng chữ dưới tên.
  - Dòng chữ dưới video trong app: `BookCore.lessonMeta` chỉ ghi độ dài và người nói, ví dụ "6:29 · Emma (teacher) · Tom
    (student)". Trước đây dòng này là "… · Emma (teacher) — Kokoro af_heart · …".
  - `lessons.json` vẫn ghi `engine` và `voices`, để biết video dựng bằng bộ đọc nào.
  - Chữ ở slide mở đầu đã in vào hình, nên 255 video cũ còn dòng này cho tới khi dựng lại. Không dựng lại vì người học dặn
    "ko sửa cái cũ" (đợt 37).
- **Ô "Spelling tip" của cảnh `blanks`** (ô trống không có câu) cao vừa một dòng chữ, tối đa 70 điểm ảnh. Trước đây ô kéo
  tới đáy khung khi chỉ có một hàng ô (thấy ở bài 1F).

Thử và sửa trong lúc làm:
- **Container mới không có Kokoro**: cài `kokoro-onnx`, tải model q8 và hai giọng như `agents/README.md`.
- **Xem trước bằng bộ đọc `silent`** (dựng hình không đọc) để chỉnh khung đỏ trước khi đọc thật:
  - toạ độ đo bằng hàng / cột điểm ảnh có mực;
  - năm cụm của khung 1B nằm trên ba dòng in, nên khung đỏ từng cụm dùng nửa dòng;
  - câu 4 bài 1E dài hơn sau khi thêm câu thiếu, chữ tự thu nhỏ cho vừa khung.

### File thêm, sửa

| File | Thay đổi |
|---|---|
| `books/ielts_target_5_0/lessons/U03-speaking-1.yaml` | Viết lại: 22 cảnh, hình trong sách, khung cụm từ 1B ở hai cảnh |
| `books/ielts_target_5_0/lessons/U03-speaking-1.mp4`, `lessons.json` | Dựng lại bằng Kokoro |
| `agents/lesson_video/slides.py` | Bỏ dòng bộ đọc / giọng ở slide mở đầu; ô mẹo của `blanks` cao vừa |
| `agents/lesson_video/cli.py` | `Slides(lesson, bdir)` |
| `agents/tests/test_lesson_video.py` | `test_ielts_u03_speaking_1_shows_the_phrase_box`, `test_title_slide_names_speakers_without_engine_or_voice`; gọi `Slides` hai tham số |
| `web/src/book/core.js`, `web/src/book/ui.js` | `BookCore.lessonMeta` cho dòng chữ dưới video |
| `tests/web/book-core.test.mjs` | Test `lessonMeta` |
| `docs/agent-hoc-tap/06-video-bai-giang.md` | Đầu file, mục 3 (đợt 47, bảng độ phủ Unit 3), mục 4 |
| `docs/agent-hoc-tap/04-checklist.md` | P2-82; đợt 47 ở P2-71 |
| `docs/agent-hoc-tap/README.md`, `CLAUDE.md` | Đợt 47 |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python -m lesson_video check` / `phonemes` (U03-speaking-1) | OK — 22 cảnh, 142 câu; 0 ⚠ |
| `ffmpeg … silencedetect=noise=-45dB:d=3` (U03-speaking-1.mp4) | Không có khoảng lặng từ 3 giây |
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn; IELTS 70 video, U03 tổng 1:41:05 |
| `cd agents && python -m pytest -q -rs` | 157 passed, 5 skipped (5 test tiếng Nhật cần `misaki[ja]`); test Kokoro chạy được sau khi tải giọng `bf_emma` |
| `node --test "tests/web/*.test.mjs"` | 27 passed |
| `node tests/web/book.e2e.mjs` | E2E OK, mọi bước |
| Xem khung hình của video (slide mở đầu, khung 1B, Đến lượt bạn, Vocabulary, 1E, Watch out) | Slide mở đầu không còn dòng bộ đọc / giọng; khung đỏ theo từng cụm trong khung 1B; "Đến lượt bạn" có bốn ảnh và khung cụm từ; nghe – chép hiện lời; đáp án hiện cùng lúc |

### Còn treo

- 255 video dựng trước đợt 47 còn dòng "Kokoro af_heart" ở slide mở đầu cho tới khi dựng lại.
- Các video IELTS Unit 1–3 khác dựng trước đợt 31 nên chưa có hình trong sách; còn 35 video có đếm ngược (P2-71).

## Đợt 46 — 01/12/2026: Thẻ từ chia theo unit, không gộp theo module

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 45 (`e3d7001`, đã lên `main`). Checklist P2-81; chi tiết ở
[09-oxford-word-skills-basic.md](09-oxford-word-skills-basic.md) mục 5.10.

### Yêu cầu

Người học: "từ vựng cần chia theo unit đang group lại theo module". Đợt 45 đặt thanh "Từ vựng" dưới tiêu đề mỗi module: một
bộ thẻ 227–445 từ, trộn lẫn nhiều unit.

### Đã làm

- **Mỗi unit một bộ thẻ.**
  - `BookCore.unitDeck(entry, unit)` thay `vocabDeck(entry, section)`: đúng các từ của video nghe – viết unit đó (Oxford 40–56
    từ, Unit 60 có 46; English Unlimited A2: Unit 3–5).
  - Cùng một chữ ở hai unit là hai thẻ, như hai bộ trong Anki.
  - Thanh "Từ vựng · N từ · đã học R" (mới / đang học / đến hạn, Học ngẫu nhiên, Xem tất cả) nằm trong thẻ unit, dưới hàng
    video; nút thường, không phải nút chính, để trang 69 unit không ngập nút xanh. Bỏ thanh gộp theo module.
  - Giới hạn 20 từ mới mỗi ngày tính riêng cho từng unit, như mỗi bộ thẻ của Anki.
- **Xem tất cả của một unit**: hai nhóm "Từ trong sách" và "Từ thêm theo chủ đề" thay cho nhóm theo unit. Nút "← Danh sách
  unit" quay về trang sách và cuộn tới đúng thẻ unit vừa học (trước đây về đầu trang, mà Unit 60 ở rất xa).
- **Thẻ "Ôn từ vựng"** dưới "Phiên kế tiếp".
  - Chưa học thì ghi số từ, số unit và chỗ học từ mới.
  - Đã học thì có nút **Ôn thẻ đến hạn**: một lượt gồm thẻ ôn đến hạn và thẻ đang học của mọi unit (`BookCore.bookDeck`),
    trộn ngẫu nhiên, không có từ mới — như bộ thẻ cha trong Anki.
  - Hết thẻ thì ghi thẻ kế tiếp đến hạn sau bao lâu.
  - Lý do: chia theo unit thì thẻ đến hạn nằm rải rác ở 69 unit, không có lượt ôn chung thì phải mở từng unit.
- **Giữ nguyên dữ liệu.** Mã thẻ `<unit>:<chữ>` như đợt 45, nên thẻ đã học giữ lịch ôn. Trên máy chủ vẫn mỗi section một tài
  liệu, nên mở tab Sách chỉ đọc 10 tài liệu chứ không phải 69.

### File thêm, sửa

| File | Thay đổi |
|---|---|
| `web/src/book/core.js` | `unitDeck`, `bookDeck` thay `vocabDeck` |
| `web/src/book/ui.js` | Thanh Từ vựng trong thẻ unit, thẻ Ôn từ vựng, lượt ôn mọi unit (`view.item = "*"`), Xem tất cả chia nhóm từ trong sách / từ thêm, quay về đúng thẻ unit (`go(…, {at})`); bỏ thanh theo module |
| `web/src/book/book.css` | Thanh Từ vựng trong thẻ unit |
| `tests/web/book-core.test.mjs` | Bộ thẻ unit, ôn tập gom mọi unit; mọi unit Oxford có video nghe – viết có bộ thẻ đúng số từ của `vocab.json` |
| `tests/web/book.e2e.mjs` | Bước thẻ từ theo unit (69 thanh, Unit 60, quay về đúng unit, Ôn thẻ đến hạn); bước đồng bộ chọn thanh Unit 60 |
| `docs/agent-hoc-tap/09-oxford-word-skills-basic.md` | Đầu file, mục 5.10, mục 6 |
| `docs/agent-hoc-tap/02-kien-truc-va-hop-dong-du-lieu.md`, `08-giai-doan-0-a1-a2.md` | Thẻ chia theo unit |
| `docs/agent-hoc-tap/04-checklist.md` | P2-81; đợt 46 ở P3-04 |
| `docs/agent-hoc-tap/README.md`, `web/README.md`, `CLAUDE.md` | Đợt 46 |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn; thẻ từ như đợt 45 (Oxford 3254, English Unlimited A2 101) |
| `cd agents && python -m pytest -q -rs` | 154 passed, 6 skipped (5 test video tiếng Nhật cần `misaki[ja]`; 1 test cần model Kokoro) |
| `node --test "tests/web/*.test.mjs"` | 26 passed |
| `node tests/web/book.e2e.mjs` | E2E OK, mọi bước; bước thẻ từ theo unit và bước đồng bộ với `db` giả |
| Xem bằng Playwright (màn hình 390 px, chế độ sáng và tối) | Thanh Từ vựng trong thẻ Unit 60, danh sách hai nhóm, quay về đúng unit, thẻ Ôn từ vựng trước và sau khi học; English Unlimited A2 có thanh ở Unit 3, 4, 5; không lỗi JS |

### Còn treo

- Như đợt 45: module Language chưa có thẻ; P3-04 còn FSRS, từ tự đặt, hàng ôn trong tab Hôm nay, xuất CSV; ghi chú phiên
  Oxford còn "chép 5–8 từ vào Anki"; "Xóa hẳn học viên" chưa xóa tiến độ sách và thẻ từ.

## Đợt 45 — 01/12/2026: Thẻ từ vựng kiểu Anki cho mỗi module trong tab Sách

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 44 (Unit 69 `d97fee6`, đã lên `main`). Checklist P2-80; chi tiết ở
[09-oxford-word-skills-basic.md](09-oxford-word-skills-basic.md) mục 5.10.

### Yêu cầu

Người học: "cập nhật UI mỗi module có nút show random từng vựng để học or show all luôn, cơ chế hoạt động sẽ giống như
anki, xong rồi commit push main luôn".

### Đã làm

- **Nguồn thẻ: lệnh mới `python -m lesson_video vocab <sách>`** (`agents/lesson_video/vocab.py`).
  - Gom thẻ từ kịch bản video vào `lessons/vocab.json`:
    - cảnh `dictation`: phần 1 "Từ trong sách" là loại `b`, phần 2 "Từ thêm theo chủ đề" là loại `x`; phần 3 "Câu giao
      tiếp" là câu nên không lấy;
    - cảnh `words` cuối video Giai đoạn 0: loại `b`, nghĩa "sức khỏe — health problems" tách thành nghĩa và ví dụ.
  - Mỗi thẻ gồm chữ tiếng Anh, nghĩa, câu ví dụ, từ loại, loại; gắn với unit của video. Trong một unit, chữ trùng thì giữ
    thẻ đầu.
  - `build` và `prune` tự ghi lại. `web/build.py` nhúng file vào trang (`BOOKS[id].vocab`).
  - Kết quả: Oxford Word Skills Basic 3254 thẻ, 69 unit (1903 từ trong sách, 1351 từ thêm); English Unlimited A2 101 thẻ
    (Unit 3–5).
- **Lịch ôn như Anki mặc định** (`web/src/book/core.js`, hàm thuần có test node):
  - Thẻ mới / đang học: bước 1 và 10 phút; Khó ở bước đầu 5,5 phút; tốt nghiệp 1 ngày, Dễ 4 ngày.
  - Thẻ ôn: hệ số ban đầu 250 %. Khó: khoảng × 1,2, hệ số −15 điểm %. Được: khoảng × hệ số. Dễ: khoảng × hệ số × 1,3, hệ số
    +15 điểm %.
  - Quên: học lại 10 phút, hệ số −20 điểm % (thấp nhất 130 %), khoảng ôn về 1 ngày.
  - Thẻ ôn đến hạn tính theo ngày, thẻ đang học theo phút; tối đa 20 từ mới mỗi ngày mỗi module; học trước tối đa 20 phút.
  - Bộ thẻ module: gom theo section của `book.json`, trùng cả chữ lẫn nghĩa thì giữ một thẻ. Mã thẻ `<unit>:<chữ>`.
  - Oxford: 227–445 từ một module, cả sách 3203 thẻ sau khi bỏ trùng.
- **Giao diện tab Sách** (`web/src/book/ui.js`, `book.css`). Dưới tiêu đề mỗi module có thẻ là thanh "Từ vựng · N từ · đã
  học R", kèm số mới / đang học / đến hạn:
  - **Học ngẫu nhiên**:
    - lật thẻ (phím cách / Enter), chấm Lại / Khó / Được / Dễ (phím 1–4); mỗi nút ghi khoảng ôn kế tiếp;
    - thẻ đang học quay lại khi tới giờ;
    - hết lượt có các nút Học tiếp ngay, Học thêm 10 từ mới, Học tất cả (trộn ngẫu nhiên), Xem tất cả từ.
  - **Xem tất cả**:
    - danh sách theo unit: trạng thái từng thẻ ("ôn sau 4 ngày"…), nghĩa, câu ví dụ, nhãn "từ thêm";
    - ô ẩn nghĩa để tự kiểm tra (chạm vào từ thì hiện);
    - nút Học ngẫu nhiên và Học tất cả.
  - 🔊 đọc từ và câu ví dụ bằng giọng của trình duyệt (en-GB).
  - Dữ liệu sách chỉ hiện bằng `textContent`.
- **Lưu và đồng bộ.**
  - Trạng thái thẻ nằm trong tiến độ sách trên máy này (`vocab`, localStorage).
  - Trên máy chủ, mỗi section một tài liệu `students/<slug>/books/<id>/vocab/<section>`; tiến độ sách gửi lên không có
    `vocab`.
  - Hợp nhất hai máy theo `t` từng thẻ.
  - Chỉ ghi tài liệu khác bản trên máy chủ, mỗi tài liệu một lần ghi một lúc.
  - Mở tab Sách thì đọc thẻ, mỗi sách tối đa một lần trong 5 phút.

Thử và sửa trong lúc làm:
- **Đọc kịch bản chậm**: đọc 138 kịch bản Oxford bằng PyYAML mất 17 giây mỗi lần `build`. Lọc trước bằng biểu thức tìm `kind:
  dictation|words` và dùng `CSafeLoader` thì còn 0,6 giây.
- **Trần 256 KiB của `db`** (soát trước khi đưa lên `main`): bản đầu để trạng thái thẻ trong tài liệu tiến độ sách. Học hết
  bộ Oxford thì khoảng 440 KB, vượt trần một tài liệu `db`. Khi đó lần ghi bị từ chối và hỏng luôn đồng bộ tiến độ phiên. Đã
  tách mỗi module một tài liệu (lớn nhất khoảng 65 KB), có test node đo cỡ và bước e2e với `db` giả.
- **Đếm "đến hạn" khi học tất cả**: hàng chờ "Học tất cả" có cả thẻ ôn chưa tới hạn nhưng bị đếm là "đến hạn". Đã tách thành
  bốn nhóm: mới, đang học, đến hạn, chưa đến hạn.
- **Khó ở bước đầu**: Anki lấy trung bình hai bước đầu, (1 + 10) / 2 = 5,5 phút (nhãn "6 ph"), không phải 6 phút. Test sửa
  theo.

### File thêm, sửa

| File | Thay đổi |
|---|---|
| `agents/lesson_video/vocab.py` | Mới: gom thẻ từ cảnh `dictation` / `words` → `lessons/vocab.json` |
| `agents/lesson_video/cli.py` | Lệnh `vocab`; `build`, `prune` tự ghi lại `vocab.json` |
| `books/book_oxford_word_skills_basic/lessons/vocab.json` | Mới: 3254 thẻ, 69 unit |
| `books/book_english_unlimited_a2_elemetary/lessons/vocab.json` | Mới: 101 thẻ, Unit 3–5 |
| `web/build.py` | Nhúng `lessons/vocab.json` (`BOOKS[id].vocab`), in số thẻ |
| `web/src/book/core.js` | Lịch ôn kiểu Anki (`SRS`, `srsAnswer`, `srsDue`, `srsEarly`, `srsPreview`, `srsStatus`, `srsStats`, `srsSession`, `srsNext`), bộ thẻ module (`vocabDeck`, `cardId`), lưu và đồng bộ (`setVocab`, `mergeVocab`, `splitVocab`, `vocabDoc`, `serverProgress`, `stableJSON`); `mergeProgress` hợp nhất thẻ |
| `web/src/book/ui.js` | Thanh Từ vựng mỗi module, màn hình Học ngẫu nhiên / Học tất cả / Xem tất cả, phím tắt, 🔊; đồng bộ thẻ mỗi module một tài liệu, chỉ ghi khi khác |
| `web/src/book/book.css` | Kiểu thẻ lật, nút chấm, danh sách từ, ẩn nghĩa |
| `agents/tests/test_lesson_video.py` | `test_vocab_cards_from_dictation_and_words`, `test_committed_vocab_matches_scripts` |
| `tests/web/book-core.test.mjs` | Lịch ôn, đến hạn, bộ thẻ, lượt học, hợp nhất, tách tài liệu theo module, cỡ tài liệu với sách thật |
| `tests/web/book.e2e.mjs` | Thẻ từ Oxford (10 thanh, chấm thẻ, xem tất cả, ẩn nghĩa); đồng bộ với `db` giả |
| `docs/agent-hoc-tap/09-oxford-word-skills-basic.md` | Đầu file, mục 5.10 mới, mục 6 |
| `docs/agent-hoc-tap/02-kien-truc-va-hop-dong-du-lieu.md` | Mục 3.8: tài liệu thẻ từ trên máy chủ |
| `docs/agent-hoc-tap/08-giai-doan-0-a1-a2.md` | Mục 6.9: từ ở cảnh `words` cũng thành thẻ |
| `docs/agent-hoc-tap/04-checklist.md` | P2-80; đợt 45 ở P3-04 |
| `docs/agent-hoc-tap/README.md`, `web/README.md`, `agents/README.md`, `CLAUDE.md` | Đợt 45, lệnh `vocab`, thẻ từ trong tab Sách |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn: Oxford Word Skills Basic 92 phiên, 138 video, 3254 thẻ từ; English Unlimited A2 101 thẻ từ |
| `cd agents && python -m pytest -q -rs` | 154 passed, 6 skipped (5 test video tiếng Nhật cần `misaki[ja]`; 1 test cần model Kokoro, máy dựng mới chưa tải) |
| `node --test "tests/web/*.test.mjs"` | 26 passed (thêm 10 test thẻ từ) |
| `node tests/web/book.e2e.mjs` | E2E OK, mọi bước; thêm bước thẻ từ Oxford và bước đồng bộ với `db` giả |
| `python -m lesson_video vocab ../books/book_oxford_word_skills_basic` | 3254 thẻ, 69 unit, 0,7 giây; chạy lại không đổi file |
| Xem bằng Playwright (màn hình 390 px và màn hình rộng, chế độ tối) | Thẻ lật, nút chấm, danh sách, ẩn nghĩa hiện đúng; tải lại trang vẫn còn trạng thái thẻ; học hết 20 từ mới thì thanh ghi "0 mới"; không lỗi JS |

### Còn treo

- Module Language (Unit 70–80) chưa có thẻ: thẻ tự có khi làm video nghe – viết (P2-59).
- P3-04 còn: FSRS, thêm từ tự đặt, hàng ôn trong tab Hôm nay, xuất CSV cho Anki.
- Ghi chú phiên Oxford vẫn ghi "chép 5–8 từ vào Anki" (`book.yaml`). Nay có thể ôn thẻ của module ngay trong app; đổi ghi
  chú nếu người học muốn.
- "Xóa hẳn học viên" chưa xóa tiến độ sách và thẻ từ (`students/<slug>/books/…`, localStorage `…:book:<id>`); việc này có từ
  trước đợt 45.

## Đợt 44 — 29/11/2026: Oxford Word Skills Basic — module Social English (Unit 60–69), 20 video

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 43 (`6e959a9`, đã lên `main`). Xong unit nào thì đưa lên `main` một commit; đã
lên: Unit 60 (`472ec94`), Unit 61 (`e29ac67`), Unit 62 (`54ff031`), Unit 63 (`9ed3cb3`), Unit 64 (`60e89a1`), Unit 65 (`0a1da6c`),
Unit 66 (`99365a1`), Unit 67 (`0afaae1`), Unit 68 (`a389e4e`), Unit 69 (`d97fee6`).

### Yêu cầu

Người học: "tiếp tục xong tới đâu commit push main tới đó". Module tiếp theo là Social English (Unit 60–69, tr. 153–167). Như đợt
43, mỗi unit có hai video: bài giảng (file 09 mục 5) và nghe – viết (mục 5.9); xong unit nào thì đưa lên `main` unit đó (chạy đủ
bốn bước kiểm thử trước mỗi lần).

### Đã làm

- **Word list Unit 60–69** (225 mục, 116 từ chưa có ở Unit 1–59) thêm vào `work/wordlist.json` (nay 2084 mục) ngay từ đầu đợt.
  Soát từng dòng bằng ảnh cắt dòng và khoảng hở giữa các dòng OCR: OCR sót *disagree* (68), thêm tay. Bốn mục in số bản thảo cũ:
  *many* 61, *could* (= suggestion) 64, *line* 68 xếp theo trang thật (Unit 62, 65, 69); *camera* (as in speed camera) 69 để Unit
  69 như sách in vì video Unit 32 đã có (file 09 mục 3.3, 5.9).
- **Unit 60 Meeting people** (unit khó, hai trang, tr. 153–154, Answer key tr. 219): giới thiệu (*this is…*, *nice / good to meet
  you*, *How do you do?*, *shake hands*), hỏi thăm bạn (*How are you? – fine / very well / not bad*, *I've got to go*, *see you
  then / later / soon / again*) và bảng chào theo giờ trong ngày. Unit khó: 41 mục Word list toàn cụm cố định, người Việt hay dùng
  sai (*very fine*, *good night* lúc gặp). Bảng phần C in chữ goodbye trên cột "after 6 p.m.", nhưng Answer key bài 5 coi *good
  evening* là lời chào khi gặp: video nói rõ. Ngoài sách: *meet* hay *see*, chào hỏi ở Việt Nam và ở Anh, đóng vai gặp bạn (rồi
  đến lượt người học), ôn lỗi hay gặp, phút đầu bài thi Nói (chào giám khảo, nói họ tên) và Part 1 "Meeting people", Part 2 "a
  time when you met someone for the first time" (Tom: hai bạn cùng phòng, Emma: ngày đầu ở trường). Nghe – viết: phần 1 thêm ba
  cụm trên trang sách.
- **Unit 61 Special greetings** (unit thường, một trang, tr. 155, Answer key tr. 219): bảng lời chúc và câu đáp (*have a nice day
  – thanks, you too*, *happy / merry Christmas – the same to you*, *well done*, *congratulations*, *good luck*, *welcome home*,
  *cheers*) và Spotlight *cheers*. Bảng cắt ba cảnh theo hàng; bài 3 (Test yourself) dùng cột một của bảng, ba cảnh. Trang sách
  chỉ có ba bài nên thêm lời chúc khi viết thiệp (kiểu thư General Training Task 1), nói gì trong bốn tình huống mới, Nói 1 (Tết,
  sinh nhật, Giáng sinh), đến lượt bạn đáp lời chúc, ôn lỗi hay gặp, Part 1 "Celebrations". Nghe – viết: phần 1 thêm sáu cụm trên
  trang sách.
- **Unit 62 Asking for information** (unit khó, hai trang, tr. 156–157, Answer key tr. 219): câu hỏi về người (*who, whose, why,
  how long / often, what kind of, what … like?, what's wrong with…?, how about you?*) và về nơi chốn (*what do you recommend?, how
  far, how many, is it worth seeing?, the nearest, which / what, open / close / shut*). Unit khó: sáu bài, người Việt hay nhầm
  *how long time*, *whose … belong to*, *which / what*, *what does he like* và *what's he like*; câu hỏi là phần 1 bài nghe
  General Training và cả bài thi Nói. Ngoài sách: từ để hỏi và loại câu trả lời (đoán trước đáp án bài nghe), đặt câu hỏi từ thông
  tin cần biết, Tom hỏi Emma để làm quen (rồi đến lượt người học), ôn lỗi hay gặp, Part 2 "a place in your city that you would
  recommend to visitors" (Tom: Bưu điện Thành phố và Đường sách, Emma: Bảo tàng Mỹ thuật), ba câu thảo luận. Nghe – viết: phần 1
  thêm năm cụm trên trang sách.
- **Unit 63 Asking for things** (unit khó, hai trang, tr. 158–159, Answer key tr. 220): nhờ (*Can / Could you…, please?*, *Could
  you possibly…?*) và xin phép (*Can / Could I…?*, *Is it OK / all right if I…?*, *Do you mind if I…?*), đồng ý và từ chối lịch sự
  (*Sure*, *No problem*, *Of course*, *Go ahead*, *That's fine*, *I'm afraid I can't*), *lend / borrow*, *bring / take*. Unit khó:
  năm bài, người Việt hay nhầm *lend / borrow* (cùng là "mượn"), trả lời *Yes* cho *Do you mind if…?*, nói *I'm afraid but…*.
  Ngoài sách: bảng nhờ hay xin phép, câu nhờ giám khảo nhắc lại trong bài thi Nói, năm tình huống, đóng vai trong lớp (rồi đến
  lượt người học), ôn lỗi hay gặp, Part 1 "Borrowing and lending", Part 2 "a time when you borrowed something from someone" (Tom:
  máy tính của Khoa trước kỳ thi, Emma: áo mưa của bà chủ cửa hàng). Nghe – viết: phần 1 thêm sáu từ / cụm trên trang sách.
- **Unit 64 Invitations** (unit thường, một trang, tr. 160, Answer key tr. 220): mời (*Would you like to…?*, *Do you want to…?*,
  *go out for a meal / a drink*, *come round*, *come to a party*), nhận lời (*Yes, great!*, *I'd love to!*, *That sounds lovely*,
  *That would be nice*) và từ chối lịch sự (*I'm afraid I can't*, *I'm sorry, but I'm busy*, *I'd love to, but…*). Trang sách chỉ
  có hai bài nên thêm nhận lời, từ chối và hỏi thêm chi tiết, thư mời kiểu General Training Task 1, đóng vai (Tom mời Emma ăn tối
  sinh nhật, Emma mời Tom dự tiệc cuối khóa), lời mời ở Việt Nam và ở Anh, đến lượt bạn, ôn lỗi hay gặp, Part 1 "Going out". Bản
  đầu ước 7:07 nên thêm cảnh lời mời ở Việt Nam và ở Anh. Nghe – viết: phần 1 thêm mười từ / cụm trên trang sách.
- **Unit 65 Suggestions** (unit thường, một trang, tr. 161, Answer key tr. 220): hỏi ý kiến (*What shall we do…?*), gợi ý (*Shall
  we…?*, *Maybe we could…*, *What about going…?*, *Let's…*), đồng ý và từ chối khéo (*I'm not sure (about that)*, *Well, I'd
  prefer to…*, *Perhaps we could…*). Ngoài sách: ngữ pháp của lời gợi ý (*shall we / let's* + động từ nguyên mẫu, *what about* +
  *-ing*), đóng vai lên kế hoạch chuyến đi của lớp, vấn đề và gợi ý, đến lượt bạn, ôn lỗi hay gặp, Part 1 "Weekends", gợi ý trong
  Part 3. Bản đầu ước 6:40 nên thêm cảnh vấn đề và gợi ý. Nghe – viết: phần 1 thêm mười hai từ / cụm trên trang sách.
- **Unit 66 Offers** (unit khó, hai trang, tr. 162–163, Answer key tr. 220): mời đồ ăn, thức uống (*Would you like…?*, *Do you
  want…?*), đề nghị giúp (*Can I give you a hand?*, *Do you need some help?*), đề nghị làm giúp (*Would you like me to…?*, *Shall
  I…?*, *Let me…*), nhận lời và từ chối (*Yes, please*, *That's very kind of you*, *No, thanks*, *No, don't worry*). Unit khó: sáu
  bài, người Việt hay nói *Do you want that I…?*, *Let me to…*, *kind for you*, và hay từ chối lần đầu cho lịch sự. Ngoài sách:
  bảng mẫu câu, mời ở Việt Nam và ở Anh, đóng vai ở bữa tối sinh nhật của Tom (rồi đến lượt người học), ôn lỗi hay gặp, Part 1
  "Helping people", Part 2 "a time when you helped someone" (Tom: giúp du khách mang va li ở bến xe, Emma: kèm học viên luyện
  nói), hai câu thảo luận. Nghe – viết: phần 1 thêm mười cụm trên trang sách.
- **Unit 67 Saying sorry** (unit thường, một trang, tr. 164, Answer key tr. 220): xin lỗi (*Sorry…*, *I'm really sorry, I've
  broken / lost…*, *Sorry I'm late*) và đáp lời (*That's all right*, *Don't worry*, *It doesn't matter*, *Never mind*),
  *apologize*, *rude / polite*, *break – broke – broken*, *lose – lost*, *forget – forgot – forgotten*. Ngoài sách: ngữ pháp
  (*sorry I'm late*, *apologize to someone*), ba nghĩa của *sorry* (xin lỗi, nhờ nhắc lại, *I'm sorry to hear that*), xin lỗi ở
  Việt Nam và ở Anh, đóng vai trong lớp, đến lượt bạn, ôn lỗi hay gặp (*I forgot my book at home*), Part 1 "Being on time". Nghe –
  viết: phần 1 thêm tám cụm trên trang sách.
- **Unit 68 Opinions** (unit thường, một trang, tr. 165, Answer key tr. 220): hỏi và nêu ý kiến (*What do you think of…?*, *I
  think…*, *I don't think…*, *Personally,…*, *I prefer…*), đồng ý và không đồng ý (*I agree (with you)*, *I disagree*, *I'm not
  sure*), *excellent*, *a waste of money*. Ngoài sách: ngữ pháp (*I don't think…*, không nói *I'm agree*, *prefer A to B*), câu
  nêu ý kiến cho Writing Task 2 và Part 3 (ý kiến + lý do + ví dụ), đóng vai bàn về một bộ phim, Tom và Emma hỏi ý kiến nhau, ôn
  lỗi hay gặp, Part 3 "Cities and transport". Bản đầu ước 7:06 nên thêm cảnh hỏi ý kiến nhau. Nghe – viết: phần 1 thêm mười từ /
  cụm trên trang sách.
- **Unit 69 Using the phone** (unit khó, hai trang, tr. 166–167, Answer key tr. 220–221): số điện thoại (đọc từng số, *double*,
  *oh / zero*, *area code*), động từ (*call / ring – rang*, *text*, *take / leave a message*), sự cố (*engaged / busy*, *out*,
  *wrong number*, *the battery's flat*) và hội thoại (*Is that…?*, *Speaking*, *This is…*, *Just a moment*, *Who's calling?*,
  *ring someone back*). Unit khó: năm bài; phần 1 bài nghe IELTS thường là một cuộc gọi có số và tên đánh vần; người Việt hay nói
  *Are you Brenda?*, *I am Laura* và đọc số theo cặp. Ngoài sách: Nghe và viết kiểu bài nghe phần 1 (ghi lời nhắn), các bước một
  cuộc gọi, điện thoại ở Việt Nam và ở Anh, đóng vai gọi điện (đến lượt người học), ôn lỗi hay gặp, Part 2 "an important phone
  call" (Tom: cuộc gọi báo đỗ đại học, Emma: phỏng vấn xin việc qua điện thoại); tổng kết module, nhắc làm Review tr. 168–171. Số
  điện thoại trong video thuộc dải 07700 900 xxx dành cho phim, như sách. Nghe – viết: phần 1 thêm năm cụm trên trang sách;
  *camera* đọc trong *speed camera* (mục 3.3).

| Unit | Video | Dài | Cảnh có hình | Bài trong sách |
|---|---|---|---|---|
| **60 Meeting people** | `U60-meeting-people` | 11:10 | 7 | 1–5 (bài 5: Test yourself, che bảng) |
| 61 Special greetings | `U61-special-greetings` | 7:33 | 8 | 1–3 (bài 3: Test yourself) |
| **62 Asking for information** | `U62-asking-information` | 10:41 | 6 | 1–6 (bài 6: About your town) |
| **63 Asking for things** | `U63-asking-for-things` | 12:37 | 8 | 1–5 (bài 5: Test yourself) |
| 64 Invitations | `U64-invitations` | 7:45 | 5 | 1–2 |
| 65 Suggestions | `U65-suggestions` | 7:14 | 4 | 1–3 |
| **66 Offers** | `U66-offers` | 11:12 | 6 | 1–6 |
| 67 Saying sorry | `U67-saying-sorry` | 7:38 | 6 | 1–3 (bài 3: Test yourself) |
| 68 Opinions | `U68-opinions` | 7:27 | 3 | 1–3 (bài 3: About you) |
| **69 Using the phone** | `U69-using-the-phone` | 12:10 | 8 | 1–5 (bài 3: About you) |

- **10 video nghe – viết** (1:36:14), sinh từ `work/dictation/units_60_69.py`: đủ mọi mục Word list của unit, từ thêm theo chủ đề,
  câu giao tiếp khớp hồ sơ nhân vật; không `pause`.

| Unit | Video | Dài | Từ trong sách (dòng · mục Word list) | Từ thêm | Câu giao tiếp |
|---|---|---|---|---|---|
| 60 · Meeting people | `U60-meeting-people-dictation` | 9:18 | 30 · 41 | 16 | 39 |
| 61 · Special greetings | `U61-special-greetings-dictation` | 9:21 | 28 · 30 | 16 | 34 |
| 62 · Asking for information | `U62-asking-information-dictation` | 9:13 | 25 · 25 | 18 | 36 |
| 63 · Asking for things | `U63-asking-for-things-dictation` | 9:40 | 26 · 25 | 18 | 34 |
| 64 · Invitations | `U64-invitations-dictation` | 9:28 | 22 · 14 | 18 | 36 |
| 65 · Suggestions | `U65-suggestions-dictation` | 9:27 | 24 · 12 | 18 | 36 |
| 66 · Offers | `U66-offers-dictation` | 9:41 | 27 · 20 | 18 | 38 |
| 67 · Saying sorry | `U67-saying-sorry-dictation` | 10:11 | 21 · 14 | 21 | 38 |
| 68 · Opinions | `U68-opinions-dictation` | 10:07 | 20 · 10 | 21 | 38 |
| 69 · Using the phone | `U69-using-the-phone-dictation` | 9:48 | 31 · 34 | 14 | 34 |

Thử và sửa trong lúc làm:
- **Đọc tọa độ trên lưới** (đợt 44, Unit 60): đọc nhầm số pixel trên ảnh lưới (Z = 2) thành điểm PDF, khung cắt hội thoại phần B
  dính sang cột Glossary bên phải; xem trước bằng `scenepick.py` mới thấy. Đổi pixel ra điểm: gốc + pixel / Z, rồi đo lại bằng
  `textlines.py` trong đúng cột.
- **Cột hẹp và cao** (đợt 44, Unit 61): cột một của bảng (rộng 173 điểm, cao 168 điểm) để chung một cảnh thì hình bị giới hạn theo
  chiều cao, chữ nhỏ; tách cảnh sao cho mỗi khung cắt cao khoảng nửa chiều rộng thì chữ to gần gấp đôi. Bản đầu ước 6:35 (một
  trang, ba bài) nên thêm tình huống mới và Part 1 mẫu — còn ước 7:31.
- **Tranh rộng cả trang** (đợt 44, Unit 62): tranh quầy thông tin du lịch phần B cắt đôi theo chiều dọc thì nửa phải vẫn cao hơn
  rộng, chữ trong bong bóng nhỏ; cắt theo chiều ngang thành hai cảnh rộng hết trang (mỗi cảnh cao khoảng một phần tư chiều rộng)
  thì chữ to và rõ. Bản đầu ước 8:40 (unit khó) nên thêm cảnh đặt câu hỏi, bài nói của Emma và phần thảo luận.
- **Nghe – viết sát ngưỡng 9 phút** (đợt 44, Unit 66): bản ước 9:20 dựng ra 9:02 (ngắn hơn ước tính, thường dài hơn 2–7 %), chỉ
  hơn ngưỡng 9 phút của test 2 giây; thêm hai từ và bốn câu giao tiếp (ước 10:01), dựng lại 9:41. Nên ước từ 9:30 trở lên.
- **Hội thoại nhiều chỗ trống** (đợt 44, từ Unit 63): cảnh `blanks` chỉ nhận một `___` mỗi dòng; câu có ba, bốn chỗ trống tách
  thành 1a / 1b…, chỗ trống khác ghi "…" để không lộ đáp án của dòng khác; chín dòng một cảnh vẫn đọc rõ.

### File thêm, sửa

| File | Thay đổi |
|---|---|
| `books/book_oxford_word_skills_basic/lessons/U60-meeting-people.yaml` (+ `.mp4`) | Video bài giảng Unit 60 |
| `books/book_oxford_word_skills_basic/lessons/U61-special-greetings.yaml` (+ `.mp4`) | Video bài giảng Unit 61 |
| `books/book_oxford_word_skills_basic/lessons/U62-asking-information.yaml` (+ `.mp4`) | Video bài giảng Unit 62 |
| `books/book_oxford_word_skills_basic/lessons/U63-asking-for-things.yaml` (+ `.mp4`) | Video bài giảng Unit 63 |
| `books/book_oxford_word_skills_basic/lessons/U64-invitations.yaml` (+ `.mp4`) | Video bài giảng Unit 64 |
| `books/book_oxford_word_skills_basic/lessons/U65-suggestions.yaml` (+ `.mp4`) | Video bài giảng Unit 65 |
| `books/book_oxford_word_skills_basic/lessons/U66-offers.yaml` (+ `.mp4`) | Video bài giảng Unit 66 |
| `books/book_oxford_word_skills_basic/lessons/U67-saying-sorry.yaml` (+ `.mp4`) | Video bài giảng Unit 67 |
| `books/book_oxford_word_skills_basic/lessons/U68-opinions.yaml` (+ `.mp4`) | Video bài giảng Unit 68 |
| `books/book_oxford_word_skills_basic/lessons/U69-using-the-phone.yaml` (+ `.mp4`) | Video bài giảng Unit 69 |
| `books/book_oxford_word_skills_basic/lessons/U60-meeting-people-dictation.yaml` (+ `.mp4`), `lessons.json` | Video nghe – viết Unit 60 |
| `books/book_oxford_word_skills_basic/lessons/U61-special-greetings-dictation.yaml` (+ `.mp4`), `lessons.json` | Video nghe – viết Unit 61 |
| `books/book_oxford_word_skills_basic/lessons/U62-asking-information-dictation.yaml` (+ `.mp4`), `lessons.json` | Video nghe – viết Unit 62 |
| `books/book_oxford_word_skills_basic/lessons/U63-asking-for-things-dictation.yaml` (+ `.mp4`), `lessons.json` | Video nghe – viết Unit 63 |
| `books/book_oxford_word_skills_basic/lessons/U64-invitations-dictation.yaml` (+ `.mp4`), `lessons.json` | Video nghe – viết Unit 64 |
| `books/book_oxford_word_skills_basic/lessons/U65-suggestions-dictation.yaml` (+ `.mp4`), `lessons.json` | Video nghe – viết Unit 65 |
| `books/book_oxford_word_skills_basic/lessons/U66-offers-dictation.yaml` (+ `.mp4`), `lessons.json` | Video nghe – viết Unit 66 |
| `books/book_oxford_word_skills_basic/lessons/U67-saying-sorry-dictation.yaml` (+ `.mp4`), `lessons.json` | Video nghe – viết Unit 67 |
| `books/book_oxford_word_skills_basic/lessons/U68-opinions-dictation.yaml` (+ `.mp4`), `lessons.json` | Video nghe – viết Unit 68 |
| `books/book_oxford_word_skills_basic/lessons/U69-using-the-phone-dictation.yaml` (+ `.mp4`), `lessons.json` | Video nghe – viết Unit 69 |
| `books/book_oxford_word_skills_basic/work/dictation/units_60_69.py` | Dữ liệu nghe – viết Unit 60–69 |
| `books/book_oxford_word_skills_basic/work/wordlist.json` | Word list Unit 60–69 (225 mục) |
| `agents/tests/test_lesson_video.py` | Đợt 44 trong mô tả test; unit khó U60, U62, U63, U66, U69 |
| `tests/web/book.e2e.mjs` | Thẻ sách 138 video; Unit 1–69 mỗi unit hai nút; unit khó 60, 62, 63, 66, 69 |
| `docs/agent-hoc-tap/09-oxford-word-skills-basic.md` | Đầu file, mục 3.3, 5.1, 5.6, 5.7, 5.8, 5.9, 6 |
| `docs/agent-hoc-tap/04-checklist.md` | P2-79; đợt 44 ở P2-59 |
| `docs/agent-hoc-tap/README.md`, `CLAUDE.md` | Đợt 44 |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn: Oxford Word Skills Basic có 92 phiên, 138 video (69 bài giảng, 69 nghe – viết) |
| `cd agents && python -m pytest -q` | 150 passed, 5 skipped (5 test video tiếng Nhật cần `misaki[ja]`) |
| `node --test "tests/web/*.test.mjs"` | 16 passed |
| `node tests/web/book.e2e.mjs` | E2E OK, mọi bước; thẻ Oxford 138 video, Unit 1–69 mỗi unit hai nút (bài giảng 7–10 phút, unit khó từ 10 phút; nghe – viết 9–10 phút) |
| `python -m lesson_video check` / `phonemes` (20 kịch bản) | Hợp lệ; ⚠ còn lại là báo nhầm (*lives* danh từ số nhiều, *close* tính từ trong *close friends*) |
| `python -m lesson_video wordlist ../books/book_oxford_word_skills_basic --unit U60…U69 --level all` | Cả 10 unit "chưa hiện: 0" |
| `ffmpeg -i <video>.mp4 -af silencedetect=noise=-45dB:d=3 -f null -` (20 video) | Không có khoảng lặng từ 3 giây. Bài giảng: dài nhất 2,36–2,48 giây (cuối cảnh tự trả lời); nghe – viết: dài nhất 2,02–2,08 giây (cuối video) |
| Xem trước khung hình (`scenepick.py`, thư mục xem thử ngoài repo) và khung hình bản dựng | Khung đỏ đúng dòng, đúng ô; chữ trên hình đủ to; đáp án hiện đúng lúc; mỗi câu một chỗ trống |

### Còn treo

- Unit 70 trở đi chưa có video (P2-59): module Language ở cuối file 09 mục 5.8.
- Video cũ còn khoảng lặng từ 3 giây (P2-71) — người học không muốn sửa.

## Đợt 43 — 29/11/2026: Oxford Word Skills Basic — module Holidays (Unit 54–59), 12 video

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 42 (`7986d4d`, đã lên `main`). Xong unit nào thì đưa lên `main` một commit; đã
lên: Unit 54 (`1015498`), Unit 55 (`9c2d23e`), Unit 56 (`641e3f2`), Unit 57 (`69724df`), Unit 58 (`bc77701`).

### Yêu cầu

Người học: "tiếp tục, xong tới đâu push tới đó". Module tiếp theo là Holidays (Unit 54–59, tr. 141–149). Như đợt 42, mỗi unit có
hai video: bài giảng (file 09 mục 5) và nghe – viết (mục 5.9); xong unit nào thì đưa lên `main` unit đó (chạy đủ bốn bước kiểm thử
trước mỗi lần).

### Đã làm

- **Word list Unit 54–59** (172 mục, 124 từ chưa có ở Unit 1–53) thêm vào `work/wordlist.json` (nay 1859 mục) ngay từ đầu đợt.
  Soát khoảng hở giữa các dòng OCR (`gap_ocr.py`) và ảnh cắt các dòng khó đọc: không sót mục nào.
- **Unit 54 Arranging a holiday** (unit thường, một trang, tr. 141, Answer key tr. 218): tám việc cần làm trước khi đi nước ngoài
  (*book the flight / the accommodation*, *get a visa / travel insurance / foreign currency*, *pack*, *hire*) và *might* + động
  từ. Bài 3 (Test yourself): Emma đọc nghĩa tiếng Việt, Tom nói cụm từ; phần tự viết danh sách thành cảnh Nói 1 (Tom: chuyến trao
  đổi ở Úc, Emma: về Anh dịp Giáng sinh). Trang sách chỉ có ba bài nên thêm *might* hay *will*, *travel / trip / journey /
  holiday*, đóng vai ở đại lý du lịch, ôn lỗi hay gặp, Nghe và viết, Part 1 "Travel and holidays". Nghe – viết: Word list có 19
  mục nên phần 1 thêm năm cụm từ trên trang sách.
- **Unit 55 Booking a hotel room** (unit khó, hai trang, tr. 142–143, Answer key tr. 218): bài đánh giá khách sạn trên
  travelog.com (*facilities*, *staff*, *guests*, *recommend*) và hội thoại đặt phòng qua điện thoại (*I'd like to book…*, *en
  suite*, *included*, *I'm afraid not*, *what a shame*, *never mind*). Unit khó: 40 mục Word list, nhiều cụm cố định; đặt phòng là
  tình huống General Training (Listening phần 1, thư Task 1). Ngoài sách: câu hỏi khi gọi khách sạn, đóng vai gọi đặt phòng (Emma
  là lễ tân, Tom đánh vần họ Trần; rồi đến lượt người học làm khách), ôn lỗi hay gặp, Part 2 "a hotel you stayed in" (Tom, Emma,
  đến lượt bạn), ba câu thảo luận. Nghe – viết: cụm từ phủ từ lẻ (*air conditioning* phủ *conditioning*, *never mind* phủ
  *mind*…).
- **Unit 56 At the airport** (unit khó, hai trang, tr. 144–145, Answer key tr. 218): làm thủ tục (*passenger*, *luggage*,
  *check-in desk*, *boarding card*, *window / aisle seat*), bảng giờ bay và thông báo ở sân bay (*departed*, *flight closed*,
  *last call*, *gate*, *boarding*, *delayed*), các bước từ lúc lên máy bay đến khi ra khỏi nhà ga. Unit khó: 41 mục Word list, tám
  bài; thông báo ở sân bay là kiểu bài nghe General Training. Tranh quầy làm thủ tục tách hai nửa cho to; bài 3, 4 hiện kèm bảng
  giờ bay (bài 4: câu rút gọn trên màn hình, Emma đọc nguyên thông báo); bài 8 dùng tranh cắt bỏ chú thích. Ngoài sách: *luggage /
  baggage* không đếm được, đóng vai ở quầy làm thủ tục (Emma bay về London dịp Giáng sinh), đến lượt người học làm hành khách, ôn
  lỗi hay gặp, Part 2 "a time when you travelled by plane" (Tom: chuyến bay đầu tiên Đà Lạt – TP. Hồ Chí Minh; Emma: London – TP.
  Hồ Chí Minh).
- **Unit 57 Beach holidays** (unit thường, một trang, tr. 146, Answer key tr. 219): đoạn văn kể kỳ nghỉ ở Hyères (*resort*,
  *flew*, *got a bus*, *rented an apartment*, *lie / lay*, *sunbathe*, *relax for an hour or so*, *go for a walk*, *perfect*) và
  tranh bãi biển. Trang sách chỉ có ba bài nên thêm như Unit 54: tả tranh bằng hiện tại tiếp diễn, quá khứ của các động từ đi
  nghỉ, *go for a walk* ≠ *go swimming*, *rent* ≠ *hire*, Nói 1 (Tom: Nha Trang, Emma: Mũi Né), ôn lỗi hay gặp, thư thân mật kiểu
  General Training Task 1 (Emma viết cho Lucy từ Mũi Né), Part 2 "a holiday by the sea that you enjoyed" (Emma: Vũng Tàu). Nghe –
  viết: Word list có 17 mục nên phần 1 thêm cụm từ trên trang sách.
- **Unit 58 Sightseeing holidays** (unit thường, một trang, tr. 147, Answer key tr. 219): bảng Word – Example – Meaning (*map*,
  *guide*, *guidebook*, *typical*, *go sightseeing*, *art gallery*, *visit museums*, *look round*, *go on a (guided) tour*, *get
  lost*, *take photos*) và Spotlight *should*. Trang sách chỉ có ba bài nên thêm: *should* để khuyên khách du lịch (Hà Nội, TP. Hồ
  Chí Minh, Đà Lạt), đóng vai ở quầy thông tin du lịch Đà Lạt (Emma đánh vần họ Clarke), Nghe và viết kiểu bài nghe phần 2 (hướng
  dẫn viên tour xe đạp; đáp án hiện sau khi nghe), ôn lỗi hay gặp, Part 2 "a city or town you visited as a tourist" (Tom: Hội An,
  Emma: Hà Nội). Nghe – viết: Word list có 17 mục nên phần 1 thêm cụm từ trên trang sách.
- **Unit 59 The bank and post office** (unit khó, hai trang, tr. 148–149, Answer key tr. 219): ở ngân hàng (*cash machine / ATM*,
  *change … into*, *bureau de change*, *currency*, *exchange rate*, *sign*, *commission*, *charge*, *per cent*) và ở bưu điện
  (*send a letter / a parcel*, *envelope*, *address*, *postcode*, *stamp*, *post*, *postbox*, *the postman delivers*, *scales*).
  Unit khó: 38 mục Word list, sáu bài, hai tình huống General Training. Ngoài sách: từ về tiền (*cash*, *PIN*, *receipt*), hỏi
  lịch sự (*Can I have…? / Can you…?*), đóng vai đổi tiền (Emma đổi bảng Anh), Nghe và viết kiểu bài nghe phần 1 (Emma gọi ngân
  hàng báo mất thẻ, điền phiếu), đến lượt người học ở bưu điện, ôn lỗi hay gặp, câu hỏi Part 1 về tiền và thư từ, Part 2 "a letter
  or card that you received" (Emma: thiệp sinh nhật của bà từ Anh), ba câu thảo luận; tổng kết module nhắc làm Review tr. 150–152.
  Nghe – viết hẹn gặp ở module tiếp theo.

| Unit | Video | Dài | Cảnh có hình | Bài trong sách |
|---|---|---|---|---|
| 54 Arranging a holiday | `U54-arranging-holiday` | 8:12 | 6 | 1–3 (bài 3: nói lại tám cụm từ, tự viết danh sách) |
| **55 Booking a hotel room** | `U55-hotel-room` | 12:23 | 11 | 1–5 (bài 3: Tom và Emma trả lời các câu hỏi ở bài 2) |
| **56 At the airport** | `U56-airport` | 12:02 | 13 | 1–8 (bài 2, 8: Test yourself theo tranh; bài 7: Tom và Emma trả lời) |
| 57 Beach holidays | `U57-beach-holiday` | 7:57 | 7 | 1–3 (bài 3: tranh 1–4) |
| 58 Sightseeing holidays | `U58-sightseeing` | 8:11 | 4 | 1–3 (bài 3: Tom và Emma trả lời) |
| **59 The bank and post office** | `U59-bank-post-office` | 12:40 | 9 | 1–6 (bài 6: Test yourself theo tranh) |

- **6 video nghe – viết** (58:04), sinh từ `work/dictation/units_54_59.py`: đủ mọi mục Word list của unit, từ thêm theo chủ đề,
  câu giao tiếp khớp hồ sơ nhân vật; không `pause`.

| Unit | Video | Dài | Từ trong sách (dòng · mục Word list) | Từ thêm | Câu giao tiếp |
|---|---|---|---|---|---|
| 54 · Arranging a holiday | `U54-arranging-holiday-dictation` | 9:31 | 24 · 19 | 18 | 36 |
| 55 · Booking a hotel room | `U55-hotel-room-dictation` | 9:43 | 34 · 40 | 12 | 33 |
| 56 · At the airport | `U56-airport-dictation` | 9:52 | 33 · 41 | 13 | 28 |
| 57 · Beach holidays | `U57-beach-holiday-dictation` | 9:31 | 25 · 17 | 18 | 36 |
| 58 · Sightseeing holidays | `U58-sightseeing-dictation` | 9:47 | 24 · 17 | 18 | 36 |
| 59 · The bank and post office | `U59-bank-post-office-dictation` | 9:40 | 31 · 38 | 16 | 32 |

Thử và sửa trong lúc làm:
- **Unit một trang quá ngắn** (đợt 43, Unit 54): trang sách chỉ có danh sách, Spotlight, Glossary và ba bài; bản đầu ước 6:19.
  Thêm ba cảnh có ích thay vì kéo dài lời giảng: phân biệt từ hay dùng lẫn (travel / trip / journey / holiday), đóng vai tình
  huống General Training (đại lý du lịch), ôn lỗi hay gặp — còn ước 7:58. Glossary có tranh để chung một cảnh thì chữ nhỏ: tách
  theo tranh.
- **Tranh nhiều số, khổ gần vuông** (đợt 43, Unit 56): tranh quầy làm thủ tục 12 số để nguyên một cảnh thì bị giới hạn theo chiều
  cao, số nhỏ; tách hai nửa trên / dưới (mỗi nửa rộng gấp đôi cao) thì to gấp đôi. Bài có câu dài kèm hình (thông báo ở sân bay,
  kèm bảng giờ bay) thì chữ thu nhỏ: rút gọn câu trên màn hình, đọc nguyên câu.
- **Unit một trang: thêm thư, Part 2, tả tranh** (đợt 43, Unit 57): bản đầu ước 6:00 dù đã thêm Nói 1, quá khứ của động từ, cụm từ
  hay dùng và ôn lỗi; thêm thư thân mật kiểu General Training Task 1, Part 2 với bài mẫu của Emma và tả tranh bằng hiện tại tiếp
  diễn (dùng lại tranh của bài 3) — còn ước 7:50.
- **Bảng rộng chia theo hàng** (đợt 43, Unit 58, 59): bảng ba cột rộng cả trang (Word – Example – Meaning, Questions – Answers –
  Meaning) cắt thành ba cảnh theo nhóm hàng, khung đỏ theo hàng; chữ bị giới hạn theo chiều ngang nên không cắt nhỏ hơn. Unit 58
  một trang, bản đầu ước 6:32: thêm bài nghe kiểu phần 2 (hướng dẫn viên) và bài nói mẫu thứ hai — còn ước 7:58.
- **Unit khó ước dưới 10 phút** (đợt 43, Unit 59): bản đầu ước 9:22, dưới mức 10 phút của unit khó; thêm hỏi lịch sự (Can I have…?
  / Can you…?), bài nghe kiểu phần 1 (gọi ngân hàng báo mất thẻ, điền phiếu) và ba câu thảo luận — còn ước 11:17. Dựng xong
  (11:36) thì test báo thiếu Part 2 mẫu: unit khó phải có cảnh `letter` (bài nói Part 2 mẫu); thêm Part 2 của Emma và đến lượt bạn
  rồi dựng lại bài giảng. Bài nối a–f thì đặt cột a–f của sách làm hình bên cạnh, chữ to hơn ghi a–f vào dòng phụ.
- **Worker khởi động lại** (Unit 55): tiến trình dựng video nghe – viết bị dừng giữa chừng, không để lại file nào; dựng lại từ
  đầu, bộ nhớ tiếng đã đọc còn nên xong sau 4 phút.

### File thêm, sửa

| File | Thay đổi |
|---|---|
| `books/book_oxford_word_skills_basic/lessons/U54-arranging-holiday.yaml` (+ `.mp4`) | Video bài giảng Unit 54 |
| `books/book_oxford_word_skills_basic/lessons/U55-hotel-room.yaml` (+ `.mp4`) | Video bài giảng Unit 55 |
| `books/book_oxford_word_skills_basic/lessons/U56-airport.yaml` (+ `.mp4`) | Video bài giảng Unit 56 |
| `books/book_oxford_word_skills_basic/lessons/U57-beach-holiday.yaml` (+ `.mp4`) | Video bài giảng Unit 57 |
| `books/book_oxford_word_skills_basic/lessons/U58-sightseeing.yaml` (+ `.mp4`) | Video bài giảng Unit 58 |
| `books/book_oxford_word_skills_basic/lessons/U59-bank-post-office.yaml` (+ `.mp4`) | Video bài giảng Unit 59 |
| `books/book_oxford_word_skills_basic/lessons/U54-arranging-holiday-dictation.yaml` (+ `.mp4`), `lessons.json` | Video nghe – viết Unit 54 |
| `books/book_oxford_word_skills_basic/lessons/U55-hotel-room-dictation.yaml` (+ `.mp4`), `lessons.json` | Video nghe – viết Unit 55 |
| `books/book_oxford_word_skills_basic/lessons/U56-airport-dictation.yaml` (+ `.mp4`), `lessons.json` | Video nghe – viết Unit 56 |
| `books/book_oxford_word_skills_basic/lessons/U57-beach-holiday-dictation.yaml` (+ `.mp4`), `lessons.json` | Video nghe – viết Unit 57 |
| `books/book_oxford_word_skills_basic/lessons/U58-sightseeing-dictation.yaml` (+ `.mp4`), `lessons.json` | Video nghe – viết Unit 58 |
| `books/book_oxford_word_skills_basic/lessons/U59-bank-post-office-dictation.yaml` (+ `.mp4`), `lessons.json` | Video nghe – viết Unit 59 |
| `books/book_oxford_word_skills_basic/work/dictation/units_54_59.py` | Dữ liệu nghe – viết Unit 54–59 |
| `books/book_oxford_word_skills_basic/work/wordlist.json` | Word list Unit 54–59 (172 mục) |
| `agents/tests/test_lesson_video.py` | Đợt 43 trong mô tả test; unit khó U55, U56, U59 |
| `tests/web/book.e2e.mjs` | Thẻ sách 118 video; Unit 1–59 mỗi unit hai nút; unit khó 55, 56, 59 |
| `docs/agent-hoc-tap/09-oxford-word-skills-basic.md` | Đầu file, mục 5.1, 5.6, 5.7, 5.8, 5.9, 6 |
| `docs/agent-hoc-tap/04-checklist.md` | P2-78; đợt 43 ở P2-59 |
| `docs/agent-hoc-tap/README.md`, `CLAUDE.md` | Đợt 43 |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn: Oxford Word Skills Basic có 92 phiên, 118 video (59 bài giảng, 59 nghe – viết) |
| `cd agents && python -m pytest -q` | 150 passed, 5 skipped (5 test video tiếng Nhật cần `misaki[ja]`) |
| `node --test "tests/web/*.test.mjs"` | 16 passed |
| `node tests/web/book.e2e.mjs` | E2E OK, mọi bước; thẻ Oxford 118 video, Unit 1–59 mỗi unit hai nút (bài giảng 7–10 phút, unit khó từ 10 phút; nghe – viết 9–10 phút) |
| `python -m lesson_video check` / `phonemes` (12 kịch bản) | Hợp lệ, không còn ⚠ |
| `python -m lesson_video wordlist ../books/book_oxford_word_skills_basic --unit U54…U59 --level all` | Cả 6 unit "chưa hiện: 0" |
| `ffmpeg -i <video>.mp4 -af silencedetect=noise=-45dB:d=3 -f null -` (12 video) | Không có khoảng lặng từ 3 giây. Bài giảng: dài nhất 2,39–2,50 giây (cuối cảnh tự trả lời); nghe – viết: dài nhất 2,03–2,08 giây (cuối video) |
| Xem trước khung hình (`scenepick.py`, thư mục xem thử ngoài repo) và khung hình bản dựng | Khung đỏ đúng dòng, đúng ô; chữ trên hình đủ to; đáp án hiện đúng lúc; mỗi câu một chỗ trống |

### Còn treo

- Unit 60 trở đi chưa có video (P2-59): module Social English ở cuối file 09 mục 5.8.
- Video cũ còn khoảng lặng từ 3 giây (P2-71) — người học không muốn sửa.

## Đợt 42 — 25–26/11/2026: Oxford Word Skills Basic — module Hobbies and interests (Unit 48–53), 12 video

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 41 (`3c69de9`, đã lên `main`). Xong unit nào thì đưa lên `main` một commit; đã
lên: Unit 48 (`c8c6a2c`), Unit 49 (`d330923`), Unit 50 (`1439cce`), Unit 51 (`a2e2278`), Unit 52 (`7441744`).

### Yêu cầu

Người học: "tiếp tục module tiếp theo xong tới đâu commit push main tới đó". Module tiếp theo là Hobbies and interests (Unit
48–53, tr. 126–137). Như đợt 37–41, mỗi unit có hai video: bài giảng (file 09 mục 5) và nghe – viết (mục 5.9); khác các đợt trước,
xong unit nào thì đưa lên `main` unit đó (chạy đủ bốn bước kiểm thử trước mỗi lần).

### Đã làm

- **Word list Unit 48–53** (191 mục, 141 từ chưa có ở Unit 1–47) thêm vào `work/wordlist.json` (nay 1687 mục) ngay từ đầu đợt.
  Soát từng dòng có số unit 48–53 bằng tờ ảnh cắt dòng và khoảng hở giữa các dòng OCR (`gap_ocr.py`): không sót mục nào.
- **Unit 48 Likes and dislikes** (unit khó, tr. 126–127, Answer key tr. 216): tám mức thích từ *love* đến *hate* với trật tự
  *really / quite / very much*, *like / love / hate / enjoy* + -ing, *prefer … to …*, *keen on*, *interesting ≠ interested* — lỗi
  người Việt rất hay mắc, và "Do you like…?" là câu hỏi Part 1 hay gặp nhất. Bài 3 và 6 (ABOUT YOU) thành hai cảnh Tom – Emma hỏi
  đáp; thêm câu nói thích / không thích kiểu IELTS (*a big fan of*, *don't mind*, *can't stand*, luôn kèm lý do), ôn tập lỗi hay
  gặp, Part 2 "something you enjoy doing in your free time" (Tom: nấu ăn, Emma: đi bộ đường dài), thảo luận kiểu Part 3. Nghe –
  viết: Word list chỉ có 18 mục nên phần 1 thêm cụm từ trên trang sách (good fun, be interested in…).
- **Unit 49 Sport** (unit khó, tr. 128–129, Answer key tr. 217): 40 mục Word list, nhiều nhất module — môn, sân, dụng cụ, cách
  tính điểm (*pitch / court / rink*, *goals ≠ points*, *nil*, *set*), bốn động từ bất quy tắc dễ nhầm (*win a match ≠ beat a
  team*, *draw with*, *lose to*), bảng xếp hạng và bài báo bóng đá (hai cột, khung theo dòng). Bài 3 và 5 có câu hai chỗ trống
  tách a / b; bài 6 (tỉ số bóng đá trong nước bằng tiếng Anh) thành câu mẫu, Tom kể trận bóng rổ của đội trường. Thêm Part 1
  "Sport", ôn tập lỗi hay gặp (*won them*, *made a goal*, *three-zero*…), Part 2 "a sport you like" (Tom: bóng rổ, Emma: bơi),
  thảo luận kiểu Part 3.
- **Unit 50 Free time** (unit khó, tr. 130–131, Answer key tr. 217): bảng 18 hoạt động theo động từ đi kèm (*go camping*, *go to
  the gym*, *play cards / the guitar*, *do some cooking*, *do a lot of travelling*, *collect*, *spend time*, *make*) — lỗi người
  Việt rất hay mắc (*play camping*, *go to fishing*, *listen music*); bài đọc Favourite hobbies in Russia. Bài 4 (Test yourself)
  là bốn hàng tranh cắt bỏ dải tên, mỗi nửa hàng một cảnh cho tranh đủ to; bài 3 và 6 (ABOUT YOU) thành hai cảnh Tom – Emma hỏi
  đáp. Thêm quy tắc go / play / do, ôn tập lỗi hay gặp, Part 2 "a hobby you had as a child" (Tom: vẽ, Emma: sưu tầm vỏ sò), thảo
  luận kiểu Part 3.
- **Unit 51 Music** (unit thường, tr. 132–133, Answer key tr. 217): bài đọc về ban nhạc Arctic Monkeys (*band*, *lead singer*,
  *drummer*, *single*, *album*, *singles chart*, *well known*, *download*) và nhạc cổ điển qua sáu ảnh có chú thích (*orchestra*,
  *conductor*, *pianist*, *violinist*, *cellist*, *opera singer*, *composer*, *perform*), Spotlight *a song by*. Bài 3 (ABOUT
  YOU): Tom nói về Coldplay, Emma về The Beatles — dữ kiện thật như câu trả lời mẫu của Answer key. Bài 6 (Test yourself): hai
  hàng ảnh cắt bỏ chú thích. Thêm các loại nhạc, Nghe và viết, Part 1 "Music".
- **Unit 52 Films** (unit khó, tr. 134–135, Answer key tr. 217–218): bảy loại phim với tính từ đi kèm, hỏi về phim (*What's on?*,
  *What kind of…?*, *Who's in it?*, *Where's it on?*, *It's about…*), *see a film at the cinema ≠ watch a film at home*. Bài 3:
  đáp án hiện thành nhãn trên tranh; bài 4 (Test yourself): hai hàng tranh cắt bỏ chú thích; bài 6 (ABOUT YOU): Tom nói về
  Interstellar (dữ kiện thật). Thêm tính từ -ing / -ed (nối Unit 48), câu mua vé ở rạp (tình huống General Training), năm câu
  khung tả phim, ôn tập lỗi hay gặp, Part 2 "a film you enjoyed" (Tom: Spirited Away, Emma: Knives Out), thảo luận kiểu Part 3.
- **Unit 53 The media** (unit khó, unit cuối module, tr. 136–137, Answer key tr. 218): bảng Word – Example – Meaning (*media*,
  *opinion*, *event*, *disaster*, *celebrity*, *advert*…), bảng hỏi Media questionnaire, *watch / see / listen / hear*, *in the
  paper ≠ on TV / on the radio*, *all / most / some / none of it*, *the news is*. Bài 1: nhãn S / D trên từng hàng của bảng; bài 3
  (Test yourself): cột Meaning; bài 6: Tom và Emma trả lời bảng hỏi. Thêm câu nói về tin tức kiểu IELTS, ôn tập lỗi hay gặp, Part
  2 "a TV programme you enjoy" (Tom: Planet Earth, Emma: Sherlock), thảo luận kiểu Part 3, tổng kết module và nhắc làm Review tr.
  138–140.

| Unit | Video | Dài | Cảnh có hình | Bài trong sách |
|---|---|---|---|---|
| **48 Likes and dislikes** | `U48-likes-dislikes` | 11:58 | 10 | 1–6 (bài 4: bảng ba cột, đáp án có hình bảng) |
| **49 Sport** | `U49-sport` | 11:49 | 9 | 1–6 (bài 3, 5: câu hai chỗ trống tách a / b) |
| **50 Free time** | `U50-free-time` | 12:13 | 16 | 1–6 (bài 4: tám cảnh nửa hàng tranh không chữ) |
| 51 Music | `U51-music` | 7:52 | 9 | 1–6 (bài 6: hai hàng ảnh không chú thích) |
| **52 Films** | `U52-films` | 10:46 | 10 | 1–6 (bài 3: đáp án thành nhãn trên tranh; bài 4: hai hàng tranh không chữ) |
| **53 The media** | `U53-media` | 12:14 | 13 | 1–6 (bài 1: nhãn S / D trên bảng; bài 3: cột Meaning của bảng) |

- **6 video nghe – viết** (57:49), sinh từ `work/dictation/units_48_53.py`: đủ mọi mục Word list của unit, từ thêm theo chủ đề,
  câu giao tiếp khớp hồ sơ nhân vật; không `pause`.

| Unit | Video | Dài | Từ trong sách (dòng · mục Word list) | Từ thêm | Câu giao tiếp |
|---|---|---|---|---|---|
| 48 · Likes and dislikes | `U48-likes-dislikes-dictation` | 9:37 | 24 · 18 | 20 | 36 |
| 49 · Sport | `U49-sport-dictation` | 9:31 | 31 · 40 | 18 | 33 |
| 50 · Free time | `U50-free-time-dictation` | 9:46 | 32 · 35 | 15 | 33 |
| 51 · Music | `U51-music-dictation` | 9:41 | 25 · 31 | 18 | 33 |
| 52 · Films | `U52-films-dictation` | 9:31 | 24 · 28 | 21 | 37 |
| 53 · The media | `U53-media-dictation` | 9:43 | 29 · 39 | 14 | 32 |

Thử và sửa trong lúc làm:
- **Hồ sơ, Glossary nhiều chữ** (đợt 42, Unit 48): hồ sơ của Mirko (sáu hàng, có ảnh) để chung một cảnh thì chữ chỉ cao khoảng 16
  điểm ảnh; tách theo hàng thành hai cảnh, Glossary cũng tách hai cảnh. Mép cắt đặt vào khoảng trắng giữa hai dòng (đo bằng
  `textlines.py`), không để lộ chân hay đầu chữ của dòng bên cạnh.
- **Đo dòng chữ cạnh ảnh** (đợt 42, Unit 48): vùng đo của `textlines.py` hẹp hơn dòng chữ thì mép phải của vùng thành mép chữ
  (dòng dưới ảnh Mirko dài tới 243 điểm, vùng đo dừng ở 210), khung đỏ cắt ngang chữ. Đo lại với vùng rộng hơn, chừa viền khung.
- **Bài ghép cột** (đợt 42, Unit 48 bài 4): cảnh `figure` giảng ví dụ trên bảng (khung đỏ lần lượt ba ô It's / a wonderful / city
  rồi ô đáp án), rồi cảnh `blanks` có hình bảng bên trái: `q` là chữ ở cột 1 (`I ___`), khung đỏ theo hàng đang chữa.
- **Bài giảng dài hơn ước lượng tới 6 %** (đợt 42, Unit 48): ước 11:18, dựng thật 11:58 (các đợt trước 0–4 %). Unit khó nhắm ước
  lượng dưới 14 phút vẫn an toàn; unit thường nhắm dưới 9:20 để không chạm 10 phút.
- **Bài báo in nghiêng** (đợt 42, Unit 49): mẩu báo bóng đá in lệch vài độ, dòng chữ thấp dần sang phải; khung theo dòng đo ở cả
  hai mép cột (`textlines.py` với vùng hẹp ở mép trái và mép phải), đặt ranh giới vào khoảng trắng chung. Bảng xếp hạng cũng lệch:
  mép dưới cắt thấp hơn vài điểm để không mất hàng cuối.
- **Tranh tự kiểm tra một hàng dài** (đợt 42, Unit 50): hàng bốn – năm tranh của bảng Common activities rộng 456 điểm mà chỉ cao
  43–53 điểm (đã cắt bỏ dải tên) nên trong khung hình tranh chỉ cao khoảng 120 điểm ảnh. Tách mỗi hàng làm hai nửa (mỗi cảnh hai –
  ba tranh) thì tranh cao gấp đôi. Mép dưới lấy theo dải tên thấp nhất của hàng (tranh dài hơn bị cắt vài điểm, vẫn nhận ra).
- **Unit khó phải trên 10 phút** (đợt 42, Unit 52): test đòi bài giảng unit khó dài hơn 10 phút (có ôn tập và Part 2). Bản đầu ước
  9:56: thêm cảnh mua vé ở rạp (tình huống General Training) và hai câu hỏi Part 1, còn ước 10:25, dựng thật 10:46. Nhắm ước lượng
  unit khó từ 10:20 tới 14:00.
- **Xem trước kịch bản nháp ngoài repo** (đợt 42): khi đưa lên `main` từng unit, kịch bản của unit sau chưa được nằm trong
  `lessons/` (test đòi mỗi kịch bản có video trong `lessons.json`). Xem trước hình trong một thư mục tạm có `lessons/` và liên kết
  tới `book.json`, PDF, `work/wordlist.json` (`script.book_dir` lấy cha của `lessons/`); sinh thử video nghe – viết bằng bản sao
  `gen_dictation.py` đặt trong `work/dictation/` của thư mục tạm.
- **Bảng hỏi nhiều phương án** (đợt 42, Unit 53): bảng hỏi bốn câu (mỗi câu a–d) để hai câu một cảnh thì chữ nhỏ; mỗi câu một
  cảnh, khung theo câu hỏi rồi từng phương án, Tom và Emma đọc xen kẽ. Glossary bảy mục cũng tách hai cảnh. Bài ghép nghĩa S / D
  (bài 1) chỉ cần ô ví dụ và các ô có nhãn: Tom đọc đáp án, nhãn hiện trên đúng hàng.
- **Máy chạy khởi động lại hai lần** (đợt 42): khi đang dựng video nghe – viết Unit 48 (video bài giảng đã xong nên commit ngay,
  dựng lại phần nghe – viết 7 phút), rồi khi đang dựng bài giảng Unit 50 (dựng lại cả hai video trong một hàng đợi).

### File thêm, sửa

| File | Thay đổi |
|---|---|
| `books/book_oxford_word_skills_basic/lessons/U48-likes-dislikes.yaml` (+ `.mp4`) | Video bài giảng Unit 48 |
| `books/book_oxford_word_skills_basic/lessons/U49-sport.yaml` (+ `.mp4`) | Video bài giảng Unit 49 |
| `books/book_oxford_word_skills_basic/lessons/U50-free-time.yaml` (+ `.mp4`) | Video bài giảng Unit 50 |
| `books/book_oxford_word_skills_basic/lessons/U51-music.yaml` (+ `.mp4`) | Video bài giảng Unit 51 |
| `books/book_oxford_word_skills_basic/lessons/U52-films.yaml` (+ `.mp4`) | Video bài giảng Unit 52 |
| `books/book_oxford_word_skills_basic/lessons/U53-media.yaml` (+ `.mp4`) | Video bài giảng Unit 53 |
| `books/book_oxford_word_skills_basic/lessons/U48-likes-dislikes-dictation.yaml` (+ `.mp4`), `lessons.json` | Video nghe – viết Unit 48 |
| `books/book_oxford_word_skills_basic/lessons/U49-sport-dictation.yaml` (+ `.mp4`), `lessons.json` | Video nghe – viết Unit 49 |
| `books/book_oxford_word_skills_basic/lessons/U50-free-time-dictation.yaml` (+ `.mp4`), `lessons.json` | Video nghe – viết Unit 50 |
| `books/book_oxford_word_skills_basic/lessons/U51-music-dictation.yaml` (+ `.mp4`), `lessons.json` | Video nghe – viết Unit 51 |
| `books/book_oxford_word_skills_basic/lessons/U52-films-dictation.yaml` (+ `.mp4`), `lessons.json` | Video nghe – viết Unit 52 |
| `books/book_oxford_word_skills_basic/lessons/U53-media-dictation.yaml` (+ `.mp4`), `lessons.json` | Video nghe – viết Unit 53 |
| `books/book_oxford_word_skills_basic/work/dictation/units_48_53.py` | Dữ liệu nghe – viết Unit 48–53 |
| `books/book_oxford_word_skills_basic/work/wordlist.json` | Word list Unit 48–53 (191 mục) |
| `agents/tests/test_lesson_video.py` | Unit khó U48, U49, U50, U52, U53 |
| `tests/web/book.e2e.mjs` | Thẻ sách 106 video; Unit 1–53 mỗi unit hai nút; unit khó 48, 49, 50, 52, 53 |
| `docs/agent-hoc-tap/09-oxford-word-skills-basic.md` | Đầu file, mục 5.1, 5.6, 5.7, 5.8, 5.9, 6 |
| `docs/agent-hoc-tap/04-checklist.md` | P2-77; đợt 42 ở P2-59 |
| `docs/agent-hoc-tap/README.md`, `CLAUDE.md` | Đợt 42 |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn: Oxford Word Skills Basic có 92 phiên, 106 video (53 bài giảng, 53 nghe – viết) |
| `cd agents && python -m pytest -q` | 150 passed, 5 skipped (5 test video tiếng Nhật cần `misaki[ja]`) |
| `node --test "tests/web/*.test.mjs"` | 16 passed |
| `node tests/web/book.e2e.mjs` | E2E OK, mọi bước; thẻ Oxford 106 video, Unit 1–53 mỗi unit hai nút (bài giảng 7–10 phút, unit khó từ 10 phút; nghe – viết 9–10 phút) |
| `python -m lesson_video check` / `phonemes` (12 kịch bản) | Hợp lệ; các ⚠ còn lại là báo nhầm, đã soát phiên âm: *live* tính từ (a live concert, live music — Unit 51), *read* quá khứ phân từ (nghe – viết Unit 52), *lives* danh từ số nhiều (Unit 53) |
| `python -m lesson_video wordlist ../books/book_oxford_word_skills_basic --unit U48…U53 --level all` | Cả 6 unit "chưa hiện: 0" |
| `ffmpeg -i <video>.mp4 -af silencedetect=noise=-45dB:d=3 -f null -` (12 video) | Không có khoảng lặng từ 3 giây. Bài giảng: dài nhất 2,39–2,43 giây (cuối cảnh tự trả lời); nghe – viết: dài nhất 2,03–2,08 giây (cuối video) |
| Xem trước khung hình (`kindsheet.py`, `scenepick.py`) và khung hình bản dựng | Khung đỏ đúng dòng, đúng ô; chữ trên hình đủ to; đáp án hiện đúng lúc; mỗi câu một chỗ trống |

### Còn treo

- Unit 54 trở đi chưa có video (P2-59): module Holidays ở cuối file 09 mục 5.8.
- Video cũ còn khoảng lặng từ 3 giây (P2-71) — người học không muốn sửa.

## Đợt 41 — 25/11/2026: Oxford Word Skills Basic — module Study and work (Unit 42–47), 12 video

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 40 (`96987ce`, đã lên `main`).

### Yêu cầu

Người học hỏi đã học được bao nhiêu từ và luyện nói trên vốn từ đó đạt mức nào (trả lời trong trò chuyện: khoảng 1.800 từ, A2+,
IELTS Speaking 4.0–4.5), rồi: "tiếp tục module tiếp theo của sách oxford basic", sau đó "xong rồi commit push main". Module tiếp
theo là Study and work (Unit 42–47, tr. 109–121). Như đợt 37–40, mỗi unit có hai video: bài giảng (file 09 mục 5) và nghe – viết
(mục 5.9).

### Đã làm

- **Rà trang sách và Answer key** (tr. 109–121, Answer key tr. 214–216): ghi đề và đáp án từng bài. Không gặp lỗi in mới.
- **Word list Unit 42–47** (235 mục, 189 từ chưa có ở Unit 1–41) thêm vào `work/wordlist.json` (nay 1496 mục). Soát từng dòng có số
  unit 42–47 bằng tờ ảnh cắt dòng và khoảng hở giữa các dòng OCR: sót năm mục (*computer science*, *get a grade*, *ICT*, *PE*, *print
  something out*), thêm tay.
- **6 video bài giảng** (1:03:57): đủ mọi bài tập trong sách, hình trong sách ở mọi video, không đếm ngược.
  - Unit khó (10–15 phút): 42 My school (ba trang, 10 bài), 43 University, 45 Describing a job. Có ôn tập (lỗi hay gặp), Part 2 với
    bài mẫu của Tom và Emma (a subject you enjoyed at school, a course you have taken or are taking, a job you would like to do in the
    future), thảo luận kiểu Part 3. Unit 43 thêm họ từ -ist / -er / -ian và trọng âm; Unit 45 thêm năm câu khung tả công việc.
  - Unit thường: Unit 44 thêm nghề hay gặp ở Việt Nam, Nghe và viết, Part 1 "Work"; Unit 46 thêm máy tính ngày nay và phím tắt, Part 1
    "Computers"; Unit 47 (cuối module) thêm câu viết email cho GT Writing Task 1, internet ngày nay, Nghe và viết, Part 1 "The internet",
    tổng kết module, nhắc làm Review tr. 122–125.
  - Unit 42 bài 5 (sắp xếp câu chuyện) dùng cảnh `order`.

| Unit | Video | Dài | Cảnh có hình | Bài trong sách |
|---|---|---|---|---|
| **42 My school** | `U42-school` | 14:24 | 16 | 1–10 (bài 4: ba hàng tranh không chữ; bài 5: cảnh order) |
| **43 University** | `U43-university` | 11:50 | 9 | 1–6 (bài 6: tự kiểm tra tranh 1–10) |
| 44 Jobs | `U44-jobs` | 8:11 | 11 | 1–5 (bài 5: năm hàng tranh và cột Meaning) |
| **45 Describing a job** | `U45-describing-job` | 11:27 | 10 | 1–5 (bài 1: khung từ hiện trước) |
| 46 Using a computer | `U46-computer` | 8:16 | 11 | 1–7 (bài 4: tranh 1–13; bài 7: biểu tượng) |
| 47 Email and the internet | `U47-email-internet` | 9:49 | 8 | 1–6 (bài 6 thành Nói 2) |

- **6 video nghe – viết** (1:00:01), sinh từ `work/dictation/units_42_47.py`: đủ mọi mục Word list của unit, từ thêm theo chủ
  đề, câu giao tiếp khớp hồ sơ nhân vật; không `pause`.

| Unit | Video | Dài | Từ trong sách (dòng · mục Word list) | Từ thêm | Câu giao tiếp |
|---|---|---|---|---|---|
| 42 · My school | `U42-school-dictation` | 10:07 | 43 · 58 | 10 | 18 |
| 43 · University | `U43-university-dictation` | 10:19 | 31 · 45 | 15 | 26 |
| 44 · Jobs | `U44-jobs-dictation` | 10:17 | 23 · 27 | 20 | 37 |
| 45 · Describing a job | `U45-describing-job-dictation` | 9:50 | 30 · 36 | 16 | 34 |
| 46 · Using a computer | `U46-computer-dictation` | 9:43 | 30 · 34 | 16 | 35 |
| 47 · Email and the internet | `U47-email-internet-dictation` | 9:44 | 28 · 35 | 18 | 33 |

Thử và sửa trong lúc làm:
- **Máy chạy khởi động lại hai lần** (khi đang dựng Unit 42 và Unit 45): mất hàng đợi. Commit kịch bản, rồi xếp dựng lại phần còn
  thiếu trong một hàng đợi; câu đã đọc lấy từ bộ nhớ đệm nên dựng lại Unit 42 chỉ mất 3,5 phút.
- **Khung hình:**
  - tranh tự kiểm tra (môn học, nghề, biểu tượng) in tên dưới hình: cắt bỏ dải tên, mỗi hàng một cảnh;
  - "pupils / at the age of" chung một cảnh thì chữ quá nhỏ: tách hai cảnh; lời kể của Rafael cắt lại theo dòng;
  - khung "She works for { a car company…" đè lên chữ bên trái dấu ngoặc: khung chỉ lấy phần sau ngoặc;
  - khung tranh nghề đè chữ đầu nhãn: nới mép trái 3 điểm.
- **Thời lượng:** Unit 42 ước 14:41 (có thể vượt 15 phút): bỏ cảnh ngoài sách, rút tổng kết, còn 13:48. Unit 44, 47 ước 7:05, 8:07:
  thêm Nghe và viết, internet ngày nay. Nghe – viết Unit 43–47 ước đầu 7:20–8:14: thêm từ và câu; Unit 43 thêm quá tay (10:11) nên
  bớt câu.
- **Chữ trên màn hình:** dấu ✓ trong đáp án `blanks` hiện ô vuông (phông không có ✓): ghi "correct (no mistake)"; `___-time` hiện
  "part -time": đưa cả từ vào đáp án; nghe – viết "from … to …" bị `trunc_check.py` báo: đổi thành "from nine to five".
- **Cách đọc:** chữ viết tắt môn học và bằng cấp (PE, ICT, RE, BA, MA…), địa chỉ email và web, phím tắt: thêm `say` (file 09 mục 5.5).
- **Nhân vật:** đầu kịch bản Unit 42, 46, 47 ghi vài chi tiết không có trong lời thoại (Emma thi mười môn năm 16 tuổi, webcam của Tom,
  máy in của Emma, đọc tin trên ứng dụng) — đã sửa cho khớp.

### File thêm, sửa

| File | Thay đổi |
|---|---|
| `books/book_oxford_word_skills_basic/lessons/U42-school.yaml` … `U47-email-internet.yaml` (+ `.mp4`) | 6 video bài giảng |
| `books/book_oxford_word_skills_basic/lessons/U42-school-dictation.yaml` … `U47-email-internet-dictation.yaml` (+ `.mp4`), `lessons.json` | 6 video nghe – viết |
| `books/book_oxford_word_skills_basic/work/dictation/units_42_47.py` | Dữ liệu nghe – viết Unit 42–47 |
| `books/book_oxford_word_skills_basic/work/wordlist.json` | Word list Unit 42–47 (235 mục) |
| `agents/tests/test_lesson_video.py` | Unit khó U42, U43, U45 |
| `tests/web/book.e2e.mjs` | Thẻ sách 94 video; Unit 1–47 mỗi unit hai nút; unit khó 42, 43, 45 |
| `docs/agent-hoc-tap/09-oxford-word-skills-basic.md` | Đầu file, mục 5.1, 5.5, 5.6, 5.7, 5.8, 5.9, 6 |
| `docs/agent-hoc-tap/04-checklist.md` | P2-76 (xong); đợt 41 ở P2-59 |
| `docs/agent-hoc-tap/README.md`, `CLAUDE.md` | Đợt 41 |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn: Oxford Word Skills Basic có 92 phiên, 94 video (47 bài giảng, 47 nghe – viết) |
| `cd agents && python -m pytest -q` | 150 passed, 5 skipped (5 test video tiếng Nhật cần `misaki[ja]`) |
| `node --test "tests/web/*.test.mjs"` | 16 passed |
| `node tests/web/book.e2e.mjs` | E2E OK, mọi bước; thẻ Oxford 94 video, Unit 1–47 mỗi unit hai nút (bài giảng 7–10 phút, unit khó 42, 43, 45 từ 10 phút; nghe – viết 9–10 phút) |
| `python -m lesson_video check` / `phonemes` (12 kịch bản) | Hợp lệ, không còn ⚠ |
| `python -m lesson_video wordlist ../books/book_oxford_word_skills_basic --unit U42…U47 --level all` | Cả 6 unit "chưa hiện: 0" |
| `ffmpeg -i <video>.mp4 -af silencedetect=noise=-45dB:d=3 -f null -` (12 video) | Không có khoảng lặng từ 3 giây. Bài giảng: dài nhất 2,38–2,42 giây (cuối cảnh tự trả lời); nghe – viết: dài nhất 2,00–2,08 giây (cuối video) |
| Xem trước khung hình (`kindsheet.py`, `scenepick.py`) và khung hình bản dựng (cả 6 bài giảng) | Khung đỏ đúng tranh, đúng dòng; tranh tự kiểm tra không lộ tên; đáp án hiện trên hình đúng lúc; mỗi câu một chỗ trống; chữ trên thẻ nghe – viết không bị cắt (`trunc_check.py`) |

### Còn treo

- Unit 48 trở đi chưa có video (P2-59): module Hobbies and interests ở cuối file 09 mục 5.8.
- Video cũ còn khoảng lặng từ 3 giây (P2-71) — người học không muốn sửa.

## Đợt 40 — 25/11/2026: Oxford Word Skills Basic — module Places (Unit 34–41), 16 video

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 39 (`cbd5d34`, đã lên `main`).

### Yêu cầu

Người học: "tiếp tục module tiếp theo của oxford". Module tiếp theo là Places (Unit 34–41, tr. 90–104). Như đợt 37–39, mỗi unit
có hai video: bài giảng (file 09 mục 5) và nghe – viết (mục 5.9).

### Đã làm

- **Rà trang sách và Answer key** (tr. 90–104, Answer key tr. 212–214): ghi đề và đáp án từng bài. Answer key in lệch Unit 36
  bài 1 câu 2 (*The farmer's in the boat* ghi T, tranh cho thấy F): video nói rõ, ghi ở file 09 mục 3.3.
- **Word list Unit 34–41** (271 mục, 219 từ chưa có ở Unit 1–33) thêm vào `work/wordlist.json` (nay 1261 mục). Lấy từ hai lần
  OCR của đợt 36, soát khoảng hở như đợt 37: OCR sót *enormous* (34), thêm tay theo ảnh trang.
- **8 video bài giảng** (1:17:38): đủ mọi bài tập trong sách, hình trong sách ở mọi video, không đếm ngược.
  - Unit khó (10–15 phút): 35 My town, 38 My home, 39 The kitchen. Có ôn tập (lỗi hay gặp, tự kiểm tra tranh), Part 2 với bài mẫu
    của Tom và Emma (your hometown, a home you like, a time when you cooked a meal for other people), thảo luận kiểu Part 3. Unit 38
    có thêm nhà ở Việt Nam và câu khi thuê nhà (thư GT Task 1); Unit 39 có thêm do hay make và bếp Việt Nam.
  - Unit thường thêm cảnh ngoài sách có ích cho IELTS:
    - Unit 34 (một trang): Việt Nam bằng tiếng Anh (thủ đô, sông, núi, bờ biển, biên giới, nơi nổi tiếng), famous for / popular with,
      high hay tall, câu đố vị trí, Nghe và viết, Part 1 "Your country";
    - Unit 36: nông thôn Việt Nam; Unit 37: noun + shop, mua sắm ở Việt Nam, Nghe và viết;
    - Unit 40: double bed, have a shower (Anh) / take a shower (Mỹ), sự cố trong phòng — câu cho thư phàn nàn GT Task 1;
    - Unit 41 (một trang, cuối module): furniture không đếm được, giới từ tả vị trí trên tranh sách, phòng khách Việt Nam, bài nói
      mẫu của Tom tả phòng khách nhà ở Đà Lạt; tổng kết module, nhắc làm Review tr. 105–108.
  - Bài tự kiểm tra nhìn tranh (Unit 34, 35, 36, 38, 39, 40, 41): khung đỏ ở chỗ được hỏi, đáp án hiện thành nhãn trên hình khi
    Tom trả lời.

| Unit | Video | Dài | Cảnh có hình | Bài trong sách |
|---|---|---|---|---|
| 34 My country | `U34-my-country` | 8:00 | 7 | 1–3 (bài 2: đáp án hiện trên bản đồ) |
| **35 My town** | `U35-my-town` | 13:50 | 12 | 1–9 (bài 6: đoạn văn mẫu của Tom về TP. HCM) |
| 36 The countryside | `U36-countryside` | 8:36 | 9 | 1–7 (bài 1 câu 2: Answer key in lệch) |
| 37 Shops | `U37-shops` | 8:29 | 6 | 1–6 (bài 6 thành Nói 1) |
| **38 My home** | `U38-my-home` | 11:02 | 10 | 1–6 (bài 3: tự kiểm tra tranh ở phần ôn tập) |
| **39 The kitchen** | `U39-kitchen` | 10:52 | 6 | 1–6 (bài 3: tự kiểm tra tranh) |
| 40 Bedroom and bathroom | `U40-bedroom-bathroom` | 8:58 | 6 | 1–7 (bài 4: tự kiểm tra tranh) |
| 41 The living room | `U41-living-room` | 7:51 | 8 | 1–4 (bài 4: tự kiểm tra hai nửa tranh) |

- **8 video nghe – viết** (1:17:29), sinh từ `work/dictation/units_34_41.py`: đủ mọi mục Word list của unit, từ thêm theo chủ
  đề, câu giao tiếp khớp hồ sơ nhân vật; không `pause`. Unit 35 có 54 mục Word list: phần 1 ghép dòng các mục đi cùng nhau.

| Unit | Video | Dài | Từ trong sách (dòng · mục Word list) | Từ thêm | Câu giao tiếp |
|---|---|---|---|---|---|
| 34 · My country | `U34-my-country-dictation` | 10:05 | 25 · 19 | 20 | 28 |
| 35 · My town | `U35-my-town-dictation` | 10:10 | 45 · 54 | 10 | 18 |
| 36 · The countryside | `U36-countryside-dictation` | 9:38 | 32 · 34 | 16 | 26 |
| 37 · Shops | `U37-shops-dictation` | 9:28 | 26 · 30 | 20 | 29 |
| 38 · My home | `U38-my-home-dictation` | 9:27 | 31 · 36 | 16 | 28 |
| 39 · The kitchen | `U39-kitchen-dictation` | 9:30 | 29 · 36 | 19 | 32 |
| 40 · Bedroom and bathroom | `U40-bedroom-bathroom-dictation` | 9:33 | 34 · 39 | 16 | 29 |
| 41 · The living room | `U41-living-room-dictation` | 9:37 | 21 · 23 | 24 | 31 |

Thử và sửa trong lúc làm:
- **Máy chạy khởi động lại** khi đang dựng Unit 37: hàng đợi dựng mất. Unit 35, 36 đã xong được commit làm mốc; Unit 37–39 xếp
  dựng lại.
- **Khung hình:**
  - Spotlight alone and lonely (Unit 36) cắt nhầm sang cột ABOUT YOU: đo lại riêng cột phải;
  - Glossary Unit 34 bỏ la bàn, Glossary Unit 35 tách ba cảnh, bảng cửa hàng Unit 37 cắt lại cho chữ đủ to;
  - tranh tự kiểm tra Unit 38 lẫn chữ của lời kể: dời mép trái;
  - tranh phòng khách Unit 41 gần vuông nên nhỏ (khoảng 450 điểm ảnh): tách nửa trên, nửa dưới cho phần giới thiệu và bài tự kiểm
    tra.
- **Video ngắn:** ước lượng đầu Unit 34 7:14, Unit 41 6:23, unit khó Unit 38 10:12, Unit 39 9:34 — thêm cảnh ngoài sách (liệt kê
  ở trên).
- **Cách đọc:**
  - bản nháp Unit 40 viết `ay` cho chữ cái A ("Write a, an or nothing", "Tick a or b") thì Kokoro đọc /aɪ/: đổi thành `eigh` như
    bảng file 09 mục 5.5. Sửa lúc video đang dựng nên video chưa nhận bản sửa — dựng lại Unit 40;
  - thêm `say` cho Hội An, Hạ Long, Cần Thơ, Sa Pa, Huế, Montpellier, DVD (file 09 mục 5.5);
  - lệnh `phonemes` bắt "close" (động từ), "use", "live" trong dữ liệu nghe – viết: sửa bằng `cloze`, `yooz`, `liv`.
- **Chỗ trống:** câu có hai `___` chỉ được điền chỗ đầu — Unit 36 bài 2 câu 4 hiện "f fields ds … → ___", Unit 39 bài 1 câu 1, 7
  và câu đố do / make còn thừa một chỗ trống: sửa mỗi câu một `___` (chữ gợi ý vào `hint`), dựng lại Unit 36, 39. Nhãn "10a." dính
  vào chữ đầu câu: `slides.py` lùi cột câu theo nhãn dài nhất (hàm `text_col`, có test). Unit 27 (đợt 38) cũng có câu hai chỗ
  trống — video cũ, không sửa.
- **Nghe – viết:** bản nháp Unit 37–41 ước 8:20–8:50 (bản dựng thật dài hơn ước lượng 5–9 %): thêm từ và câu. Unit 35 chỉ có 8 từ
  thêm (test cần 10): thêm 2 từ; ước lượng 10:02 có thể vượt 11 phút khi dựng (Unit 34 dài hơn ước lượng 9 %) nên bớt 6 câu, còn
  9:38.

### File thêm, sửa

| File | Thay đổi |
|---|---|
| `books/book_oxford_word_skills_basic/lessons/U34-my-country.yaml` … `U41-living-room.yaml` (+ `.mp4`) | 8 video bài giảng |
| `books/book_oxford_word_skills_basic/lessons/U34-my-country-dictation.yaml` … `U41-living-room-dictation.yaml` (+ `.mp4`), `lessons.json` | 8 video nghe – viết |
| `books/book_oxford_word_skills_basic/work/dictation/units_34_41.py` | Dữ liệu nghe – viết Unit 34–41 |
| `books/book_oxford_word_skills_basic/work/wordlist.json` | Word list Unit 34–41 (271 mục) |
| `agents/lesson_video/slides.py` | Cảnh `blanks`: cột câu lùi theo nhãn số dài (`text_col`) |
| `agents/tests/test_lesson_video.py` | Unit khó U35, U38, U39; nhãn số dài không dính vào câu |
| `tests/web/book.e2e.mjs` | Thẻ sách 82 video; Unit 1–41 mỗi unit hai nút; unit khó 35, 38, 39 |
| `docs/agent-hoc-tap/09-oxford-word-skills-basic.md` | Đầu file, mục 3.3, 5.1, 5.5, 5.6, 5.7, 5.8, 5.9, 6 |
| `docs/agent-hoc-tap/04-checklist.md` | P2-75 (xong); đợt 40 ở P2-59 |
| `docs/agent-hoc-tap/README.md`, `CLAUDE.md` | Đợt 40 |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn: Oxford Word Skills Basic có 92 phiên, 82 video (41 bài giảng, 41 nghe – viết) |
| `cd agents && python -m pytest -q` | 150 passed, 5 skipped (5 test video tiếng Nhật cần `misaki[ja]`) |
| `node --test "tests/web/*.test.mjs"` | 16 passed |
| `node tests/web/book.e2e.mjs` | E2E OK, mọi bước; thẻ Oxford 82 video, Unit 1–41 mỗi unit hai nút (bài giảng 7–10 phút, unit khó 35, 38, 39 từ 10 phút; nghe – viết 9–10 phút) |
| `python -m lesson_video check` / `phonemes` (16 kịch bản) | Hợp lệ, không còn ⚠ |
| `python -m lesson_video wordlist ../books/book_oxford_word_skills_basic --unit U34…U41 --level all` | Cả 8 unit "chưa hiện: 0" |
| `ffmpeg -i <video>.mp4 -af silencedetect=noise=-45dB:d=3 -f null -` (16 video) | Không có khoảng lặng từ 3 giây. Bài giảng: dài nhất 2,36–2,43 giây (cuối cảnh tự trả lời); nghe – viết: dài nhất 2,02–2,11 giây (cuối video) |
| Xem trước khung hình (`kindsheet.py`, `scenepick.py`) và khung hình bản dựng (cả 8 bài giảng, một bài nghe – viết) | Khung đỏ đúng tranh, đúng dòng; đáp án hiện trên hình đúng lúc; mỗi câu một chỗ trống; chữ trên thẻ nghe – viết không bị cắt (`trunc_check.py`) |

### Còn treo

- Unit 42 trở đi chưa có video (P2-59): module Study and work ở cuối file 09 mục 5.8.
- Video cũ còn khoảng lặng từ 3 giây (P2-71) — người học không muốn sửa.

## Đợt 39 — 24/11/2026: Oxford Word Skills Basic — module Getting around (Unit 29–33), 10 video

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 38 (`3470ce2`, đã lên `main`).

### Yêu cầu

Người học: "tiếp tục module tiếp theo", rồi "xong rồi commit push lên main". Module tiếp theo là Getting around (Unit 29–33,
tr. 78–86). Như đợt 37–38, mỗi unit có hai video: bài giảng (file 09 mục 5) và nghe – viết (mục 5.9).

### Đã làm

- **Rà trang sách và Answer key** (tr. 78–86, Answer key tr. 211–212): ghi đề và đáp án từng bài. Bài có nhiều đáp án (Unit 30
  bài 2 câu 5, 6; Unit 33 bài 2) đọc đủ các đáp án.
- **Word list Unit 29–33** (127 mục, 92 từ chưa có ở Unit 1–28) thêm vào `work/wordlist.json` (nay 990 mục). Lấy từ hai lần
  OCR của đợt 36, soát khoảng hở như đợt 37: không sót mục nào.
  - Sách in số của bản thảo cũ cho năm mục, xếp theo trang thật: *accident* (29) và *kilometres* (31) vào Unit 32; *out of
    order*, *queue here*, *ring* (29) vào Unit 33.
  - *long* (a metre long, 29) không có trên trang nào nên để Unit 29 như sách in.
- **5 video bài giảng** (48:26): đủ mọi bài tập trong sách, hình trong sách ở mọi video, không đếm ngược.
  - Unit khó (10–15 phút): 30 Trains, 32 Roads and traffic. Có ôn tập (lỗi hay gặp, tự kiểm tra tranh), Part 2 với bài mẫu của
    Tom và Emma, thảo luận kiểu Part 3. Unit 30 có thêm đóng vai mua vé, đường sắt Việt Nam và thông báo ở nhà ga; Unit 32 có
    thêm giao thông ở Việt Nam và How far? / How long?
  - Unit thường thêm cảnh ngoài sách có ích cho IELTS:
    - Unit 29: đi lại ở Việt Nam, nghe và viết thông tin xe buýt;
    - Unit 31: giới từ chỉ vị trí cho bài bản đồ IELTS Listening, câu khi bị lạc, chỉ đường ở thành phố Việt Nam, câu đố tình
      huống, đóng vai chỉ đường;
    - Unit 33: thêm biển báo, biển tiếng Việt → tiếng Anh, "Where would you see it?", thông báo thư viện với câu True / False
      kiểu General Training Reading.
  - Bài tự kiểm tra nhìn hình (Unit 29 bài 5, Unit 32 bài 3): khung đỏ ở chỗ được hỏi, đáp án hiện thành nhãn trên hình khi
    Tom trả lời — file 09 mục 5.3a.

| Unit | Video | Dài | Cảnh có hình | Bài trong sách |
|---|---|---|---|---|
| 29 Buses | `U29-buses` | 8:25 | 4 | 1–5 (bài 5: câu hỏi mới về bản đồ, đáp án hiện trên hình) |
| **30 Trains** | `U30-trains` | 11:32 | 6 | 1–5 (bài 4: bảng giờ tàu hiện riêng) |
| 31 Directions | `U31-directions` | 8:37 | 7 | 1–4 (bài 3: ba hội thoại, bản đồ nhỏ của sách) |
| **32 Roads and traffic** | `U32-roads-traffic` | 11:30 | 6 | 1–6 (bài 3: tự kiểm tra tranh ở phần ôn tập) |
| 33 Signs and notices | `U33-signs-notices` | 8:23 | 4 | 1–3 (bài 1: danh sách a–j của sách) |

- **5 video nghe – viết** (50:21), sinh từ `work/dictation/units_29_33.py`: đủ mọi mục Word list của unit, từ thêm theo chủ
  đề, câu giao tiếp khớp hồ sơ nhân vật; không `pause`.

| Unit | Video | Dài | Từ trong sách (dòng · mục Word list) | Từ thêm | Câu giao tiếp |
|---|---|---|---|---|---|
| 29 · Buses | `U29-buses-dictation` | 10:03 | 21 · 18 | 24 | 33 |
| 30 · Trains | `U30-trains-dictation` | 10:06 | 28 · 34 | 19 | 30 |
| 31 · Directions | `U31-directions-dictation` | 10:00 | 20 · 18 | 24 | 33 |
| 32 · Roads and traffic | `U32-roads-traffic-dictation` | 10:06 | 26 · 32 | 20 | 30 |
| 33 · Signs and notices | `U33-signs-notices-dictation` | 10:06 | 23 · 25 | 24 | 32 |

Thử và sửa trong lúc làm:
- **Khung hình:**
  - bản đồ xe buýt cạnh câu hỏi (Unit 29 bài 2, 5) quá nhỏ: bài 2 bỏ hình, bài 5 thành cảnh `figure`;
  - Glossary tr. 81 (Unit 30) quá nhỏ: tách Glossary và Spotlight;
  - tranh khu phố (Unit 32) lấn xuống bài 1 vì mép dưới đo nhầm: đo lại dải danh sách tên, tách tranh làm hai nửa.
- **Video ngắn:** ước lượng đầu Unit 31 6:44, Unit 33 6:34, unit khó Unit 30 10:35, Unit 32 10:15 — thêm cảnh ngoài sách (liệt kê
  ở trên).
- **Cách đọc:**
  - "Nha Trang" bị đọc thành từng chữ cái, `Nya Trang` thành /naɪə/: dùng `Nah Trang`;
  - "Cheltenham" sửa thành `Cheltnum`;
  - thêm `say` cho địa danh Việt và chữ trên biển báo (file 09 mục 5.5);
  - lệnh `phonemes` bắt "use" (động từ) và "live": sửa bằng `yooz`, `liv`.
- **Nhân vật:** bản nháp Unit 31 cho căn hộ của Tom nằm trong hẻm, trái với Unit 29 (trạm xe buýt ngay trước hiệu thuốc dưới căn
  hộ) — đổi thành "nhiều bạn của Tom sống trong hẻm". Đầu kịch bản Unit 29–31 có vài chi tiết không có trong lời thoại — đã sửa
  cho khớp.

### File thêm, sửa

| File | Thay đổi |
|---|---|
| `books/book_oxford_word_skills_basic/lessons/U29-buses.yaml` … `U33-signs-notices.yaml` (+ `.mp4`) | 5 video bài giảng |
| `books/book_oxford_word_skills_basic/lessons/U29-buses-dictation.yaml` … `U33-signs-notices-dictation.yaml` (+ `.mp4`), `lessons.json` | 5 video nghe – viết |
| `books/book_oxford_word_skills_basic/work/dictation/units_29_33.py` | Dữ liệu nghe – viết Unit 29–33 |
| `books/book_oxford_word_skills_basic/work/wordlist.json` | Word list Unit 29–33 (127 mục) |
| `agents/tests/test_lesson_video.py` | Unit khó U30, U32 |
| `tests/web/book.e2e.mjs` | Thẻ sách 66 video; Unit 1–33 mỗi unit hai nút; unit khó 30, 32 |
| `docs/agent-hoc-tap/09-oxford-word-skills-basic.md` | Đầu file, mục 5.1, 5.3a, 5.5, 5.6, 5.7, 5.8, 5.9, 6 |
| `docs/agent-hoc-tap/04-checklist.md` | P2-74 (xong); đợt 39 ở P2-59 |
| `docs/agent-hoc-tap/README.md`, `CLAUDE.md` | Đợt 39 |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn: Oxford Word Skills Basic có 92 phiên, 66 video (33 bài giảng, 33 nghe – viết) |
| `cd agents && python -m pytest -q` | 149 passed, 5 skipped (5 test video tiếng Nhật cần `misaki[ja]`) |
| `node --test "tests/web/*.test.mjs"` | 16 passed |
| `node tests/web/book.e2e.mjs` | E2E OK, mọi bước; thẻ Oxford 66 video, Unit 1–33 mỗi unit hai nút (bài giảng 7–10 phút, unit khó 30, 32 từ 10 phút; nghe – viết 9–10 phút) |
| `python -m lesson_video check` / `phonemes` (10 kịch bản) | Hợp lệ, không còn ⚠ |
| `python -m lesson_video wordlist ../books/book_oxford_word_skills_basic --unit U29…U33 --level all` | Cả 5 unit "chưa hiện: 0" |
| `ffmpeg -i <video>.mp4 -af silencedetect=noise=-45dB:d=3 -f null -` (10 video) | Không có khoảng lặng từ 3 giây. Bài giảng: dài nhất 2,39–2,45 giây (cuối cảnh tự trả lời); nghe – viết: chỗ lặng duy nhất trên 1,2 giây là 2,0–2,1 giây ở cuối video |
| Xem trước khung hình (`scenepick.py`) và khung hình bản dựng (cả 5 bài giảng, một bài nghe – viết) | Khung đỏ đúng tranh, đúng dòng; đáp án hiện trên hình đúng lúc; chữ trên thẻ nghe – viết không bị cắt (`trunc_check.py`) |

### Còn treo

- Unit 34 trở đi chưa có video (P2-59): module Places ở cuối file 09 mục 5.8.
- Video cũ còn khoảng lặng từ 3 giây (P2-71) — người học không muốn sửa.

## Đợt 38 — 24/11/2026: Oxford Word Skills Basic — module Food and drink (Unit 24–28), 10 video

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 37 (`e975d58`, đã lên `main`).

### Yêu cầu

Người học: "tạo các video của phần tiếp theo sách oxford xong rồi commit push main luôn". Phần tiếp theo là module Food and
drink (Unit 24–28, tr. 65–74). Theo khuôn đợt 37, mỗi unit hai video: bài giảng (file 09 mục 5) và nghe – viết (mục 5.9). Xong
thì commit và đưa lên `main`.

### Đã làm

- **Rà trang sách và Answer key** (tr. 65–74, Answer key tr. 210–211): ghi đề và đáp án từng bài.
  - Unit 25 bài 2 câu 2: Answer key ghi *lemons are bitter* (sách dùng bitter là trái nghĩa của sweet). Video nói thêm: tiếng Anh
    hằng ngày gọi vị chanh là *sour*.
  - Unit 27 bài 4 (Test yourself) in tên kèm tranh nên không che được. Video đổi thành nghe tiếng Việt, nói tên tiếng Anh.
- **Word list Unit 24–28** (184 mục, 157 từ chưa có ở Unit 1–23) thêm vào `work/wordlist.json` (nay 863 mục). Lấy từ hai lần OCR
  của đợt 36, soát khoảng hở như đợt 37: không sót mục nào. Mục có chú thích nghĩa (*can* =container, *pepper* =vegetable /
  =spice…) giữ chú thích.
- **5 video bài giảng** (48:22): đủ mọi bài tập trong sách, hình trong sách ở mọi video, không đếm ngược.
  - Unit khó (10–15 phút): 26 Buying food, 28 In a restaurant. Có đóng vai (mua thực phẩm ở chợ; gọi món, Emma là người phục vụ),
    ôn tập (lỗi hay gặp, tự kiểm tra tranh bàn ăn), Part 2 với bài mẫu của Tom và Emma, thảo luận kiểu Part 3. Unit 28 có thêm đặt
    bàn qua điện thoại (như IELTS Listening phần 1).
  - Unit thường thêm cảnh ngoài sách có ích cho IELTS General Training:
    - Unit 24: món Việt bằng tiếng Anh, tả một món ăn;
    - Unit 25: trái cây Việt Nam, câu đố vị;
    - Unit 27: đồ uống quán Việt, cỡ ly, câu hay dùng ở quán, đóng vai gọi đồ (Tom là phục vụ).
  - Khung đỏ theo tranh đo bằng máy (`blobs.py`: dải mực theo hàng rồi theo cột) — file 09 mục 5.3a.

| Unit | Video | Dài | Cảnh có hình | Bài trong sách |
|---|---|---|---|---|
| 24 Meat and fish | `U24-meat-fish` | 8:03 | 4 | 1–5 (bài 4 thành Nói 1) |
| 25 Fruit and vegetables | `U25-fruit-vegetables` | 8:14 | 9 | 1–7 |
| **26 Buying food** | `U26-buying-food` | 11:35 | 9 | 1–8 |
| 27 In a café | `U27-cafe` | 8:01 | 3 | 1–4 (bài 4 thành nghe tiếng Việt, nói tiếng Anh) |
| **28 In a restaurant** | `U28-restaurant` | 12:30 | 10 | 1–9 (bài 3, 7: tự kiểm tra ở phần ôn tập) |

- **5 video nghe – viết** (50:14), sinh từ `work/dictation/units_24_28.py`: đủ mọi mục Word list của unit, từ thêm theo chủ
  đề, câu giao tiếp khớp hồ sơ nhân vật; không `pause`.

| Unit | Video | Dài | Từ trong sách (dòng · mục Word list) | Từ thêm | Câu giao tiếp |
|---|---|---|---|---|---|
| 24 · Meat and fish | `U24-meat-fish-dictation` | 10:24 | 21 · 21 | 27 | 34 |
| 25 · Fruit and vegetables | `U25-fruit-vegetables-dictation` | 10:05 | 36 · 38 | 18 | 28 |
| 26 · Buying food | `U26-buying-food-dictation` | 9:48 | 35 · 47 | 18 | 30 |
| 27 · In a café | `U27-cafe-dictation` | 10:03 | 22 · 26 | 28 | 34 |
| 28 · In a restaurant | `U28-restaurant-dictation` | 9:55 | 35 · 52 | 17 | 28 |

Thử và sửa trong lúc làm:
- **Khung hình** (sửa sau khi xem khung hình mọi cảnh có hình bằng `scenepick.py`):
  - mép cắt mất dòng nhãn dưới hàng trái cây (Unit 25) và nhãn đồ vật trên bàn ăn (Unit 28), tiêu đề hàng cá (Unit 24) và đồ đựng
    (Unit 26);
  - thực đơn Unit 28 quá nhỏ, tách ba cảnh; Glossary Unit 28 tách hai cảnh;
  - câu hội thoại dài bên cạnh hình bị thu nhỏ, đã rút gọn.
- **Cách đọc:**
  - `Voong Tow` (Vũng Tàu) đọc "Tow" thành /toʊ/: sửa thành `Voong Tau` trước khi dựng Unit 28;
  - `why-fy` nhấn âm sau, trong khi "Wi-Fi" vốn đọc đúng: bỏ ở Unit 27 (dựng lại bài giảng) và ở dữ liệu nghe – viết;
  - soát cả 184 mục Word list bằng bộ tách âm của Kokoro: đều đúng.
- **Phiên làm việc khởi động lại** giữa lúc dựng Unit 25: commit phần đã xong, xếp dựng lại.
- **Đáp án "I'll have …"** (nghe – viết Unit 28) trông như chữ bị cắt: bỏ dấu ba chấm.
- **Nhân vật:** câu về bà của Tom (Unit 25) đổi thành mẹ, vì hồ sơ chỉ có ông sống cùng nhà.

### File thêm, sửa

| File | Thay đổi |
|---|---|
| `books/book_oxford_word_skills_basic/lessons/U24-meat-fish.yaml` … `U28-restaurant.yaml` (+ `.mp4`) | 5 video bài giảng |
| `books/book_oxford_word_skills_basic/lessons/U2[4-8]-*-dictation.yaml` (+ `.mp4`), `lessons.json` | 5 video nghe – viết |
| `books/book_oxford_word_skills_basic/work/dictation/units_24_28.py` | Dữ liệu nghe – viết Unit 24–28 |
| `books/book_oxford_word_skills_basic/work/wordlist.json` | Word list Unit 24–28 (184 mục) |
| `agents/tests/test_lesson_video.py` | Unit khó U26, U28 |
| `tests/web/book.e2e.mjs` | Thẻ sách 56 video; Unit 1–28 mỗi unit hai nút; unit khó 26, 28 |
| `docs/agent-hoc-tap/09-oxford-word-skills-basic.md` | Đầu file, mục 5.1, 5.3a, 5.4, 5.5, 5.6, 5.7, 5.8, 5.9, 6 |
| `docs/agent-hoc-tap/04-checklist.md` | P2-73 (xong); đợt 38 ở P2-59 |
| `docs/agent-hoc-tap/README.md`, `CLAUDE.md` | Đợt 38 |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn: Oxford Word Skills Basic có 92 phiên, 56 video (28 bài giảng, 28 nghe – viết) |
| `cd agents && python -m pytest -q` | 149 passed, 5 skipped (5 test video tiếng Nhật cần `misaki[ja]`) |
| `node --test "tests/web/*.test.mjs"` | 16 passed |
| `node tests/web/book.e2e.mjs` | E2E OK, mọi bước; thẻ Oxford 56 video, Unit 1–28 mỗi unit hai nút (bài giảng 7–10 phút, unit khó 26, 28 từ 10 phút; nghe – viết 9–10 phút) |
| `python -m lesson_video check` / `phonemes` (10 kịch bản) | Hợp lệ, không còn ⚠ |
| `python -m lesson_video wordlist ../books/book_oxford_word_skills_basic --unit U24…U28 --level all` | Cả 5 unit "chưa hiện: 0" |
| `ffmpeg -i <video>.mp4 -af silencedetect=noise=-45dB:d=3 -f null -` (10 video) | Không có khoảng lặng từ 3 giây. Bài giảng: dài nhất 2,35–2,48 giây (cuối cảnh tự trả lời); nghe – viết: chỗ lặng duy nhất trên 1,2 giây là 2,0–2,1 giây ở cuối video |
| Xem trước khung hình (bộ đọc im lặng, `scenepick.py`) và khung hình bản dựng | Khung đỏ đúng tranh, đúng dòng; không mất nhãn hay tiêu đề; chữ trên thẻ nghe – viết không bị cắt |

### Còn treo

- Unit 29 trở đi chưa có video (P2-59): module Getting around ở cuối file 09 mục 5.8.
- Video cũ còn khoảng lặng từ 3 giây (P2-71) — người học không muốn sửa.

## Đợt 37 — 23/11/2026: Oxford Word Skills Basic — module Everyday life (Unit 17–23), 14 video

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 36 (`c19864a`, đã lên `main`).

### Yêu cầu

Người học: "ko sửa cái cũ, tiếp tục làm video bài học unit 17-23 của oxford" — không sửa khoảng lặng của video cũ (P2-71 để
nguyên), làm video Unit 17–23. Theo khuôn đã có, mỗi unit hai video: bài giảng (file 09 mục 5) và nghe – viết (mục 5.9).

### Đã làm

- **Rà trang sách và Answer key** (tr. 46–60, Answer key tr. 208–210): ghi đề và đáp án từng bài. Hai chỗ in lệch: Unit 17
  bài 3 có 8 câu trả lời mẫu cho 6 câu hỏi; Unit 22 bài 1 câu 10 trùng câu 8 (file 09 mục 3.3). Video nói rõ cả hai.
- **Word list Unit 17–23** (246 mục) thêm vào `work/wordlist.json` (nay 679 mục):
  - lấy từ hai lần OCR của đợt 36; dò khoảng hở giữa các dòng OCR rồi xem ảnh trang: sót *get dressed* (17), bộ tách bỏ qua *red*
    (18);
  - ba mục in số unit của bản thảo cũ (*like* 23 → 21, *have got* 21 → 22, *what's the matter?* 21 → 22) xếp theo trang thật.
- **7 video bài giảng** (1:07:37): đủ mọi bài tập trong sách, hình trong sách ở mọi video, không đếm ngược.
  - Unit khó (10–15 phút): 17 My routine, 19 Buying clothes, 22 Illness — ôn tập (lỗi hay gặp, câu đố), Part 2 với bài mẫu của
    Tom và Emma, thảo luận kiểu Part 3; Unit 19 có đóng vai mua đồ, Unit 22 có email xin nghỉ ốm (thư GT Task 1).
  - Unit thường thêm cảnh ngoài sách có ích cho IELTS General Training: mặc gì khi…, đọc và nghe – viết giá tiền, câu hay dùng ở
    chợ, nhiệt độ và dự báo, đọc nhãn thuốc, đóng vai ở hiệu thuốc.
  - Khung đỏ theo dòng chữ đo bằng máy (đếm điểm ảnh tối từng hàng ở 300 dpi) — file 09 mục 5.3a.

| Unit | Video | Dài | Cảnh có hình | Bài trong sách |
|---|---|---|---|---|
| **17 My routine** | `U17-routine` | 13:22 | 6 | 1–9 (bài 3: Answer key in lệch) |
| 18 Clothes | `U18-clothes` | 8:06 | 6 | 1–8 |
| **19 Buying clothes** | `U19-buying-clothes` | 10:58 | 7 | 1–9 |
| 20 Money | `U20-money` | 8:15 | 4 | 1–6 |
| 21 The weather | `U21-weather` | 8:03 | 5 | 1–6 |
| **22 Illness** | `U22-illness` | 11:06 | 4 | 1–5 (bài 1: câu 10 trùng câu 8) |
| 23 At the chemist's | `U23-chemists` | 7:48 | 5 | 1–3 (bài 3 thành câu đố tranh) |

- **7 video nghe – viết** (1:06:58), sinh từ `work/dictation/units_17_23.py`: đủ mọi mục Word list của unit, từ thêm theo chủ
  đề, câu giao tiếp khớp hồ sơ nhân vật; không `pause`, đo bằng ffmpeg không có khoảng lặng từ 3 giây.

| Unit | Video | Dài | Từ trong sách (dòng · mục Word list) | Từ thêm | Câu giao tiếp |
|---|---|---|---|---|---|
| 17 · My routine | `U17-routine-dictation` | 10:22 | 31 · 46 | 17 | 28 |
| 18 · Clothes | `U18-clothes-dictation` | 9:41 | 31 · 47 | 21 | 28 |
| 19 · Buying clothes | `U19-buying-clothes-dictation` | 9:15 | 30 · 41 | 18 | 29 |
| 20 · Money | `U20-money-dictation` | 9:21 | 27 · 31 | 22 | 30 |
| 21 · The weather | `U21-weather-dictation` | 9:14 | 26 · 34 | 20 | 28 |
| 22 · Illness | `U22-illness-dictation` | 9:44 | 25 · 31 | 26 | 32 |
| 23 · At the chemist's | `U23-chemists-dictation` | 9:22 | 24 · 16 | 20 | 30 |

Thử và sửa trong lúc làm:
- **Khoảng lặng cuối cảnh "Đến lượt bạn":** bản dựng đầu của Unit 17 có chỗ lặng 2,96 giây (`pause` 1,5 + `gap` + `scene_gap`).
  Đổi câu cuối sang `pause: 1.0` ở mọi kịch bản mới (khoảng 2,4 giây), dựng lại Unit 17, 18 (giọng đọc đã có trong bộ nhớ đệm,
  mỗi video khoảng một phút). Test kiểm video từ Unit 17.
- **Video ngắn hơn mức tối thiểu:** ước lượng đầu Unit 18 6:54, Unit 20 6:06, Unit 21 7:12, Unit 23 6:02; Unit 19 9:30 và
  Unit 22 9:22 (unit khó phải trên 10 phút). Thêm cảnh ngoài sách (liệt kê ở trên).
- **Video nghe – viết dài quá / ngắn quá:** Unit 17 ước 11:19 (bớt 4 từ, 1 cặp câu); Unit 20, 22 ước 9:06 (thêm 2 từ, 2 câu).
  Đợt này bản dựng thật chỉ dài hơn ước lượng 0–4 % (đợt 36 khoảng 6 %): Unit 22 dựng thật 9:02, sát mốc 9 phút — thêm 4 từ,
  1 cặp câu, dựng lại.
- **Khung đỏ:** đoạn văn Unit 20 và Spotlight too / very Unit 19 lệch nửa dòng khi đọc lưới bằng mắt; mép cắt lộ nửa dòng chữ
  (bong bóng thoại Unit 17, tiêu đề Colours / Accessories Unit 18); đoạn văn Unit 21 và hội thoại Unit 23 cụt chữ bên phải. Sửa
  sau khi xem khung hình.
- **Câu hỏi – đáp:** một chỗ Tom tự hỏi tự trả lời (nghe – viết Unit 23) — đã đổi người hỏi.

### File thêm, sửa

| File | Thay đổi |
|---|---|
| `books/book_oxford_word_skills_basic/lessons/U17-routine.yaml` … `U23-chemists.yaml` (+ `.mp4`) | 7 video bài giảng |
| `books/book_oxford_word_skills_basic/lessons/U1[7-9]-*-dictation.yaml`, `U2[0-3]-*-dictation.yaml` (+ `.mp4`), `lessons.json` | 7 video nghe – viết |
| `books/book_oxford_word_skills_basic/work/dictation/units_17_23.py` | Dữ liệu nghe – viết Unit 17–23 |
| `books/book_oxford_word_skills_basic/work/wordlist.json` | Word list Unit 17–23 (246 mục) |
| `agents/tests/test_lesson_video.py` | Unit khó U17, U19, U22; video từ Unit 17 không có khoảng lặng từ 3 giây theo kịch bản |
| `tests/web/book.e2e.mjs` | Thẻ sách 46 video; Unit 1–23 mỗi unit hai nút |
| `docs/agent-hoc-tap/09-oxford-word-skills-basic.md` | Đầu file, mục 3.3, 5.2, 5.3a, 5.6, 5.7, 5.8, 5.9, 6 |
| `docs/agent-hoc-tap/04-checklist.md` | P2-72 (xong); đợt 37 ở P2-59, P2-71 |
| `docs/agent-hoc-tap/README.md`, `CLAUDE.md` | Đợt 37 |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn: Oxford Word Skills Basic có 92 phiên, 46 video (23 bài giảng, 23 nghe – viết) |
| `cd agents && python -m pytest -q` | 149 passed, 5 skipped (5 test video tiếng Nhật cần `misaki[ja]`) |
| `node --test "tests/web/*.test.mjs"` | 16 passed |
| `node tests/web/book.e2e.mjs` | E2E OK, mọi bước; thẻ Oxford 46 video, Unit 1–23 mỗi unit hai nút (bài giảng 7–10 phút, unit khó 17, 19, 22 từ 10 phút; nghe – viết 9–10 phút) |
| `python -m lesson_video check` / `phonemes` (14 kịch bản) | Hợp lệ, không còn ⚠ (Unit 21 báo nhầm ở "we use" sau "useful" — vẫn thêm `say`) |
| `python -m lesson_video wordlist ../books/book_oxford_word_skills_basic --unit U17…U23 --level all` | Cả 7 unit "chưa hiện: 0" |
| `ffmpeg -i <video>.mp4 -af silencedetect=noise=-45dB:d=3 -f null -` (14 video) | Không có khoảng lặng từ 3 giây. Bài giảng: dài nhất 2,3–2,5 giây (cuối cảnh tự trả lời); nghe – viết: khoảng 2 giây, chỉ ở cuối video |
| Xem trước khung hình (bộ đọc im lặng) và khung hình bản dựng | Khung đỏ đúng tranh, đúng dòng (đo dòng bằng máy); chữ trên thẻ nghe – viết không bị cắt |

### Còn treo

- Unit 24 trở đi chưa có video (P2-59): module Food and drink ở cuối file 09 mục 5.8.
- Video cũ còn khoảng lặng từ 3 giây (P2-71) — người học không muốn sửa.

## Đợt 36 — 22/11/2026: Oxford Word Skills Basic — mỗi unit thêm một video nghe – viết 10 phút

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 35 (`3b8fefd`, đã lên `main`). Đẩy lên nhánh và `main` thành một commit
như các đợt trước.

### Yêu cầu

Người học: "tiếp tục sách oxford mỗi chủ đề thêm 1 video luyện nghe 10 phút ko đứt quãng tôi tự pause lại để viết theo từ
vựng câu theo chủ đề phải bao gồm các từ vựng trong sách thuộc chủ đề trong sách rồi tìm thêm các từ vựng câu hay giao
tiếp", rồi "xong rồi commit push lên main". Giữa chừng người học nhắc: "nên nhớ video ko nên có pause quá 3 giây nếu có ko
có càng tốt".

### Đã làm

- **Word list cuối sách** (tr. 237–254 = PDF 236–253):
  - Bản quét không có lớp chữ, nên OCR bằng rapidocr hai lần. Lần đầu lề trên 30 điểm làm mất dòng đầu mỗi cột; lần hai
    lề 8 điểm thì đọc "11" thành "1l", mất break, run của Unit 11.
  - Lấy hợp của hai lần rồi soát tay theo ảnh trang: tách từ dính liền, bỏ dòng lạc unit ("United States of America" nằm
    nhầm ở Unit 3).
  - Kết quả `work/wordlist.json`: 433 mục của Unit 1–16 (Unit 4 có 79 mục, Unit 1 chỉ có 4).
  - Word list không có từ cơ bản trên trang (số ở Unit 1, thứ và tháng ở Unit 3), nên phần 1 của video thêm các từ đó.
- **Cảnh `dictation`** (`agents/lesson_video`):
  - tối đa 6 dòng có số; dòng chưa mở chỉ có vạch kẻ để viết;
  - mở ra thì hiện từ / câu (đậm), nghĩa tiếng Việt, câu ví dụ;
  - phụ đề luôn ghi "Listen and write…", không lộ lời đang đọc;
  - `w` = mục Word list mà dòng phủ.
- **Lệnh `wordlist`:** thêm `--level all` cho sách không chia cấp độ; tính cả mục `w` của cảnh `dictation`.
- **Bộ sinh kịch bản** `books/book_oxford_word_skills_basic/work/dictation/gen_dictation.py`:
  - dữ liệu từng unit ở `units_01_04.py`, `units_05_09.py`, `units_10_16.py`;
  - mỗi mục gồm từ, nghĩa, câu ví dụ, mục Word list và cách đọc;
  - kịch bản .yaml là bản sinh ra, không sửa tay.
- **16 video nghe – viết** (2:42:38), id `<id video unit>-dictation`, cùng phiên với video bài giảng:
  - phần 1 — từ trong sách (Emma): mỗi từ đọc hai lần rồi câu ví dụ hai lần;
  - phần 2 — từ thêm theo chủ đề (Tom);
  - phần 3 — câu giao tiếp (hai người đọc xen kẽ, mỗi câu hai lần);
  - đáp án hiện khi sang mục sau; không có `pause`: chỉ còn khoảng ngắt tự nhiên 0,45 giây giữa hai câu, 0,4 giây khi sang
    cảnh; đo bằng ffmpeg không có khoảng lặng từ 3 giây.

| Unit | Video | Dài | Từ trong sách (dòng · mục Word list) | Từ thêm | Câu giao tiếp |
|---|---|---|---|---|---|
| 1 · Numbers | `U01-numbers-dictation` | 10:00 | 29 · 4 | 20 | 34 |
| 2 · The time | `U02-time-dictation` | 10:25 | 27 · 20 | 23 | 36 |
| 3 · Days and dates | `U03-days-dates-dictation` | 10:32 | 29 · 14 | 19 | 28 |
| 4 · Countries and nationalities | `U04-countries-dictation` | 10:55 | 43 · 79 | 10 | 20 |
| 5 · Classroom vocabulary | `U05-classroom-dictation` | 10:01 | 24 · 22 | 26 | 34 |
| 6 · English language words | `U06-language-words-dictation` | 10:26 | 22 · 17 | 26 | 32 |
| 7 · Questions about language | `U07-questions-language-dictation` | 10:01 | 23 · 19 | 27 | 35 |
| 8 · Personal information | `U08-personal-info-dictation` | 9:58 | 21 · 16 | 28 | 40 |
| 9 · Filling in a form | `U09-form-dictation` | 10:20 | 21 · 19 | 27 | 35 |
| 10 · My family | `U10-family-dictation` | 10:06 | 24 · 36 | 22 | 31 |
| 11 · Physical actions | `U11-actions-dictation` | 9:49 | 25 · 25 | 27 | 37 |
| 12 · Parts of the body | `U12-body-dictation` | 9:42 | 28 · 30 | 24 | 34 |
| 13 · Describing people | `U13-describing-people-dictation` | 9:56 | 36 · 45 | 20 | 30 |
| 14 · Character | `U14-character-dictation` | 10:18 | 28 · 30 | 24 | 32 |
| 15 · Relationships | `U15-relationships-dictation` | 10:05 | 22 · 32 | 23 | 35 |
| 16 · Feelings | `U16-feelings-dictation` | 10:04 | 22 · 25 | 28 | 35 |

Thử và sửa trong lúc làm:
- **Thời lượng và khoảng nghỉ:**
  - Bản thử Unit 2 ước 8:29. Tăng khoảng nghỉ (1 → 1,5 giây, câu 1,4 → 2 giây), thêm từ và câu, thì ước 10:05, dựng thật
    10:15.
  - Unit 5–16 lần đầu ước 7:13–9:05, đều thêm từ và câu.
  - Đã dựng Unit 1–2 thì người học nhắc không để khoảng lặng quá 3 giây, tốt nhất không có. Đo bản Unit 2: trung vị 2,0 giây,
    dài nhất 3,5 giây ở chỗ chuyển cảnh.
  - Đã dừng hàng đợi dựng, bỏ mọi `pause`, `scene_gap` 0,8 → 0,4. Câu ví dụ đọc hai lần (người học viết được cả câu), thêm
    1–12 mục mỗi unit cho đủ khoảng 10 phút. Dựng lại cả 16 video.
- **Cách đọc:**
  - `use` (động từ) → `yooz`, `live` / `lives` → `liv` / `livz`, `close` → `cloze`;
  - chữ Việt (Tết, Đà Lạt, Hà Nội, Khoa, Hoa, cái ô, cà phê sữa đá) và Ho Chi Minh City sửa bằng `say`;
  - `a.m.` / `p.m.` Kokoro đọc đúng, bỏ `say` thử lúc đầu.
- **Cặp hỏi – đáp:** năm chỗ một người tự hỏi tự trả lời hoặc câu hỏi không có câu đáp (Unit 1, 8, 14, 15, 16). Đã sửa;
  Unit 1 dựng lại.
- **Chữ trên thẻ:** soát mọi mục, không có chữ bị cắt.
- **Cảnh gần trống:** soát khung hình bản dựng thì Unit 4 có cảnh chỉ một mục (mục 43). Chín unit có cảnh cuối của một phần
  chỉ 1–2 mục (Unit 1, 3, 4, 5, 6, 10, 11, 13, 14).
  - Generator giờ chia đều hai cảnh cuối (6 + 1 → 4 + 3, 6 + 2 → 4 + 4). Test kiểm mỗi cảnh ít nhất 3 mục.
  - Unit 10, 11, 13, 14 chưa dựng nên dựng luôn bản mới; Unit 1, 3, 4, 5, 6 dựng lại.

### File thêm, sửa

| File | Thay đổi |
|---|---|
| `agents/lesson_video/script.py` | Kiểu cảnh `dictation`, `DICT_MAX = 6`, từ chối trùng số, `reveal_keys` |
| `agents/lesson_video/slides.py` | `_k_dictation`; phụ đề cảnh `dictation` chỉ ghi "Listen and write…" |
| `agents/lesson_video/wordlist.py`, `cli.py` | `--level all`; đếm mục `w` của cảnh `dictation` |
| `books/book_oxford_word_skills_basic/work/wordlist.json` | Word list Unit 1–16 (433 mục) |
| `books/book_oxford_word_skills_basic/work/dictation/` | Bộ sinh kịch bản và dữ liệu 16 unit |
| `books/book_oxford_word_skills_basic/lessons/U*-dictation.yaml` (+ `.mp4`), `lessons.json` | 16 kịch bản và video mới |
| `agents/tests/test_lesson_video.py` | Test cảnh `dictation` và `wordlist --level all`; hồi quy 16 video nghe – viết; test 7–10 phút cũ bỏ qua video nghe – viết |
| `tests/web/book.e2e.mjs` | Thẻ sách 32 video; mỗi unit hai nút (bài giảng, nghe – viết 9–10 phút); phiên Unit 6 có hai video |
| `docs/agent-hoc-tap/09-oxford-word-skills-basic.md` | Mục 5.9 (khuôn, Word list, quy trình, bảng 16 video), đầu file, mục 6 |
| `docs/agent-hoc-tap/04-checklist.md` | P2-70 (xong); dòng đợt 36 ở P2-59 |
| `docs/agent-hoc-tap/README.md`, `CLAUDE.md` | Đợt 36; quy tắc video nghe – viết |
| `web/index.html`, `web/ielts-companion.html` | Dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn: Oxford Word Skills Basic có 92 phiên, 32 video (16 bài giảng, 16 nghe – viết) |
| `cd agents && python -m pytest -q` | 149 passed, 5 skipped (5 test video tiếng Nhật cần `misaki[ja]`) |
| `node --test "tests/web/*.test.mjs"` | 16 passed |
| `node tests/web/book.e2e.mjs` | E2E OK, mọi bước; thẻ Oxford có 32 video, mỗi unit hai nút (bài giảng; nghe – viết 9–10 phút), phiên Unit 6 có hai video |
| `python -m lesson_video check` / `phonemes` (16 kịch bản nghe – viết) | Hợp lệ; 2 ⚠ còn lại đọc đúng (Unit 9 "for office use only", Unit 15 "close friends"), ghi ở đầu kịch bản |
| `python -m lesson_video wordlist ../books/book_oxford_word_skills_basic --unit U01…U16 --level all` | Cả 16 unit "chưa hiện: 0" |
| `ffmpeg -i <video>.mp4 -af silencedetect=noise=-45dB:d=3 -f null -` (16 video) | Không có khoảng lặng từ 3 giây. Dài nhất khoảng 2 giây, chỉ ở cuối video; giữa hai câu khoảng 0,5 giây, chuyển cảnh khoảng 1 giây |
| Ảnh chụp khung hình bản dựng (Unit 4, 7, 8, 10, 11, 13, 14) | Đáp án ẩn tới khi sang mục sau, cuối cảnh hiện đủ; chữ vừa thẻ; sau khi chia lại, mỗi cảnh có 3–6 mục |

### Còn treo

- Unit 17 trở đi chưa có video (P2-59): mỗi unit hai video, bài giảng và nghe – viết.
- Sách không kèm CD-ROM nên video không có giọng phát âm gốc của sách.
- Video cũ của ba sách kia còn khoảng lặng từ 3 giây (P2-71, đo ở đợt 36): IELTS Target 5.0 39/70 video, English
  Unlimited A2 8/23, GENKI 25/25. Chưa sửa.

## Đợt 35 — 20/11/2026: IELTS Target 5.0 Unit 5 · Thoughts — 11 video, hình trong sách, đáp án hiện sau

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 34 (`3297a9d`, đã lên `main`). Đẩy lên nhánh và `main` thành một commit
như các đợt trước.

### Yêu cầu

Người học hỏi ba sách tiếng Anh đang làm tới đâu, rồi chọn: "ielts làm tiếp unit 5 xong rồi commit push lên main".

### Đã làm

Đọc trang PDF 59–70 (sách in tr. 58–69), Answer key (tr. 267–268) và Tapescript (tr. 286–288), lập danh sách mọi bài tập
của sáu phần, viết 11 kịch bản theo khuôn Unit 4 (đợt 31) và cách hiện đáp án của Giai đoạn 0 (đợt 32–34). 11 video dài
1:16:34:

| Video | Dài | Nội dung |
|---|---|---|
| `U05-speaking-1` | 5:10 | Vocabulary 1 (sáu ảnh, Track 48 đọc lại, have / make / use), Grammar check (động từ trạng thái, I don't think), Watch out, Pronunciation check (Track 49) |
| `U05-speaking-2` | 7:18 | Speaking 1 (bốn nghề, câu hỏi 1B), Speaking 2 (Exam tip Phần 1, Track 50–51 đọc lại, câu trả lời tốt hơn, cụm nêu ý kiến, câu trả lời của Tom, đến lượt bạn) |
| `U05-listening-1` | 9:26 | Năm sơ đồ, đoán nội dung, Track 52 (nối đoạn – sơ đồ), Track 53 + bốn đoạn của Track 52 (chỗ trống), đúng / sai về cách điền sơ đồ, Exam tip |
| `U05-listening-2` | 8:57 | Sơ đồ bộ não, Track 54 hai phần (câu 1–6, 7–14), tự đánh giá, Exam tip, Key vocabulary (process, function, control, balance) |
| `U05-reading-1` | 7:47 | Reading 1 (capacity, sieve, tune in, alert, judgement), Reading 2 (brainy … in two minds, câu của Tom và Mai) |
| `U05-reading-2` | 6:33 | Reading 3: quảng cáo Memory Enhancer ba dải, 12 câu, mười từ tô vàng, tự đánh giá, remember / recall / memorize |
| `U05-writing-1` | 5:34 | Writing 1 (hai ảnh, đề bài, ghi chú trên đề), Writing 2A–B (bảng bốn cột, xếp 8 ý, thêm ý của bạn) |
| `U05-writing-2` | 6:55 | Writing 2C–D: bài A và B, nhận xét của giám khảo (Answer key), dàn bài năm đoạn, đến lượt bạn viết |
| `U05-consolidation` | 5:48 | Speaking A–D, Vocabulary A–C (Track 55: Emma đọc), Errors |
| `U05-exam-listening` | 7:38 | Bài nói về mind-mapping (Track 56 đọc lại bằng giọng giảng viên `bf_isabella`), câu 1–6, sơ đồ tư duy 7–14 |
| `U05-exam-reading` | 5:27 | What is Mensa? ba dải, câu 1–2, 3–5 (chọn ba), 6–10 T / F / NG |

Cách hiện đáp án (từ Unit 5 của IELTS): làm trước (tạm dừng video), nghe / đọc xong mới hiện tất cả đáp án một lần, rồi đọc
lại từng đáp án kèm câu bằng chứng; cảnh đọc / nghe không có nhãn đáp án. Answer key chỉ có Listening 2A, Reading 3B và
Writing 2D; đáp án khác suy ra từ Tapescript và bài đọc, ghi ở đầu kịch bản (1D của Listening 1 là đáp án gợi ý).

Không làm: bài viết ở Workbook (bộ sách không có Workbook, như các unit trước); 4 video luyện nói thêm (P2-57).

### File thêm, sửa

| File | Thay đổi |
|---|---|
| `books/ielts_target_5_0/lessons/U05-*.yaml` (+ `.mp4`) | Thêm 11 kịch bản và video |
| `books/ielts_target_5_0/lessons/lessons.json` | 11 video mới |
| `books/ielts_target_5_0/work/transcripts/U05-L1B.*`, `U05-L1C.*`, `U05-L2A.*` | Lời chép tự động có mốc từng từ |
| `agents/tests/test_lesson_video.py` | Test video Unit 5 (hình, không đếm ngược, từ 5 phút, đáp án hiện sau, đủ ba file nghe); hàm dùng chung `_check_answers_after`; độ phủ Unit 1–5 |
| `tests/web/book.e2e.mjs` | Unit 5 có 11 nút video sáu nhóm, từ 5 phút, Exam practice: Listening mở đúng phiên |
| `docs/agent-hoc-tap/06-video-bai-giang.md` | Phần đầu, mục 3b (độ phủ Unit 5), 4, 7 (`say`), 8.1, 8.2 (kế hoạch Unit 6) |
| `docs/agent-hoc-tap/04-checklist.md` | P2-69 (xong); dòng đợt 31, 35 ở P2-33 |
| `CLAUDE.md`, `docs/agent-hoc-tap/README.md` | Khuôn đáp án hiện sau cho IELTS từ Unit 5; dòng trạng thái đợt 35 |
| `web/index.html`, `web/ielts-companion.html` | Bản dựng lại |

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn: IELTS Target 5.0 có 70 video, English Unlimited A2 có 23 video |
| `cd agents && python -m pytest -q` | 147 passed, 5 skipped (5 test video tiếng Nhật cần `misaki[ja]`) |
| `node --test "tests/web/*.test.mjs"` | 16 passed |
| `node tests/web/book.e2e.mjs` | E2E OK, mọi bước; Unit 5 có 11 nút video sáu nhóm, từ 5 phút, Exam practice: Listening mở đúng phiên |
| `python -m lesson_video check` / `phonemes` (11 kịch bản Unit 5) | Hợp lệ; 4 ⚠ còn lại là danh từ đọc đúng (the uses of intelligence, their lives), ghi ở đầu kịch bản |
| Mức âm ở hai đầu đoạn cắt (cửa sổ 50 ms, 8 đoạn của Track 52–54) | Mọi đoạn bắt đầu, kết thúc ở khoảng lặng |
| Đối chiếu chữ trong kịch bản với ảnh trang sách phóng to | Câu hỏi Speaking 1B, cụm 2C, Vocabulary 1C, Listening 1D, Reading 3B–D, Key vocabulary, Writing 1A, 2A–B khớp nguyên văn (đã sửa 1D câu 2, Writing 2B ý 7) |
| Ảnh chụp từng chương của 11 video đã dựng | Đúng thứ tự bài; đáp án hiện sau khi làm / nghe / đọc rồi được đọc lại; hình trong sách đọc được. Dựng lại `U05-listening-1` vì khung cắt sơ đồ làm cụt nhãn PARIETAL LOBES |

### Còn treo

- 4 video luyện nói thêm Unit 4–5 của IELTS Target 5.0 (P2-57); Unit 6 trở đi (file 06 mục 8.2).
- Giai đoạn 0: Intro và Unit 1–2 chưa làm theo khuôn mới; Unit 6–14 chưa có video.
- Oxford Word Skills Basic từ Unit 17 (P2-59).

---

## Đợt 34 — 10/11/2026: Giai đoạn 0 Unit 3–4 làm lại — đủ mọi bài, đáp án hiện sau, bảng từ A2

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 33 (`a2ebf8f`, đã lên `main`). Đẩy lên nhánh và `main` như sổ tay file 08
mục 6.

### Yêu cầu

Người học: "fix lại cho unit 3 và unit 4 luôn nhé ko bỏ bài và đáp án hiển thị ra sau nhé". Unit 3 (đợt 22) và Unit 4 (đợt 31)
làm trước khuôn của Unit 5. Hai unit này còn bỏ bài, mở đáp án từng câu hoặc hiện đáp án ngay trên hình lúc đang đọc, và chưa
có bảng từ A2.

### Đã làm

Soát từng bài tập trên các trang 26–32 và 34–40 với tám kịch bản. Viết lại sáu kịch bản, sửa hai (`U03-target`,
`U04-target`). Mọi bài: làm trước (tạm dừng video), đọc / nghe xong mới hiện tất cả đáp án một lần ("Here are all the
answers."). Cuối mỗi video là bảng từ A2 của bài. Tám video nay dài 1:26:13 (trước 1:00:29):

| Video | Dài (cũ → đợt 34) | Thay đổi |
|---|---|---|
| `U03-lesson-1` | 6:23 → 10:57 | Thêm Reading 1 (đọc tám bài đăng rồi mới nối tranh A–D), Reading 2, Pronouns 3 thành bài tập, Vocabulary 5a–b, Writing 6b, Grammar 2b. 1.31, 1.32 phát trọn rồi mới hiện đáp án. Moira – Sam (1.33 không có file): đánh dấu trên bảng của sách rồi mới hiện đáp án. 4 từ A2 |
| `U03-lesson-2` | 8:40 → 11:42 | Bài 4 điền thang tần suất 1–3 như sách. Pronunciation 5a xếp chín từ vào bảng trước khi nghe 1.35 (bản cũ hiện sẵn mẫu trọng âm). 1.34, 1.37 nghe xong mới hiện đáp án. Tom không còn nói "In the US" (Tom là người Việt). 2 từ A2 |
| `U03-target` | 5:06 → 5:47 | Bài 2 phát cả hai hội thoại 1.38 rồi mới hiện đáp án; bài 3b phát lại sáu câu liền nhau rồi mới hiện đáp án (bản cũ mở từng câu). 3 từ A2 |
| `U03-explore` | 7:35 → 14:57 | Thêm Keyword 1b (bài tập), 1c, 2b–c; Across cultures 1 (nối tám tranh A–H); Explore Speaking 1 (ảnh), 2b (đọc lời thoại trên trang sách), 4a–c (ba hội thoại), hội thoại 2 của bài 5a (thẻ B tr. 123). 1.42 nghe kiểm tra rồi mới nhắc theo từng câu. 2 từ A2 |
| `U04-lesson-1` | 9:59 → 13:18 | Bỏ nhãn inventor / year / name / price trên bài báo lúc đọc. Đoán đúng / sai (2a) trước khi đọc, đọc xong mới hiện đáp án. Bài 3, Grammar 2 làm trên hình rồi hiện tất cả đáp án. Grammar 1 (1.45), Vocabulary 3 (1.46) nghe xong mới hiện đáp án. Thêm Reading 4, Grammar 1b (nhắc theo từng động từ). 9 từ A2 |
| `U04-lesson-2` | 9:11 → 13:56 | Bỏ nhãn tên đồ vật trên tranh lúc phát 1.47. Bài nghe 1.48–1.50, 1.52 và Grammar 1–3 hiện đáp án một lần. Bài 5b nghe lại 1.48 như sách. Pronunciation 7b hỏi trước rồi mới nói đáp án, thêm 7c. Speaking 4a thêm ba câu hỏi. 9 từ A2 |
| `U04-target` | 6:22 → 6:32 | Bài 2 (1.53) nghe xong mới hiện đáp án. Task vocabulary 3 làm trên bảng của sách rồi hiện good / bad / both một lần (bản cũ dán nhãn từng cụm). 6 từ A2 |
| `U04-explore` | 7:13 → 9:04 | Independent learning 1 (mới), 2a nối trên tranh A–F (bản cũ ghi sẵn đáp án). Câu hỏi bài 1 đọc trước hai email; email không còn nhãn start / news / finish. Bài 1–3 hiện đáp án một lần; 2c, 3c thành câu hỏi. Bài 4a dấu câu làm trên hình rồi mới hiện câu đúng (bản cũ hiện sẵn). Thêm câu hỏi Keyword 2a, 3. 7 từ A2 |

Không làm được, vì bản quét thiếu trang: Speaking 3b của bài 3.1 (đọc lời bài nghe tr. 149). Track không có file trong bộ CD
(1.33, 1.36, 1.39, 1.51): làm như mục 6.7 của file 08. Look again (tr. 33, 41) vẫn không có video riêng.

Quy tắc kiểm (test và file 08 mục 6.9): dòng `reveal` đầu tiên của cảnh bài tập mở mọi đáp án. Mọi bài nghe để làm hay kiểm
tra đứng trước dòng đó. Sau đó audio chỉ phát lại từng câu để nhắc theo (`track` có `focus`), như 1.42, 1.45, 1.47.

Sửa thêm:
- Soát bản dựng thấy 11 cảnh đáp án chỉ có câu "Here are all the answers." rồi chuyển cảnh: đáp án hiện chưa tới 3 giây
  (bài 3 của `U04-lesson-1`: mười đáp án trong 2,7 giây). Nay Tom và Mai đọc lại từng đáp án, khung đỏ theo mục; bài đã nghe
  từng câu thì Emma nhắc tạm dừng để đối chiếu. Gồm cả bài Keyword 2a của `U05-explore` (đợt 32): dựng lại (11:43 → 11:59).
  Test kiểm: sau dòng `reveal` còn dòng thoại, hoặc cảnh ngay sau hiện lại đáp án.
- Kokoro đánh vần từng chữ cái khi câu tiếng Anh có chữ Việt có dấu mà không có `say`. Câu "In Vietnamese, we say tầng
  mười" của Mai ở `U05-lesson-1` (đợt 32–33) bị lỗi này: thêm `say: … tung moo-ee …`, dựng lại (9:40 → 9:35). Lệnh
  `phonemes` nay báo ⚠ mọi chữ riêng của tiếng Việt; quét lại mọi kịch bản của ba sách tiếng Anh, chỉ có câu này.
- Đo mức âm ở hai đầu mọi đoạn cắt audio của Unit 3–4: tám đoạn của 1.34 (`U03-lesson-2`) và 1.38 (`U03-target`) bắt đầu
  hoặc kết thúc giữa chữ, đã dời vào khoảng lặng.
- Tên Chin-Mae (bài đăng 3, `U03-lesson-1`): Kokoro đọc "Chin-mee", thêm `say: Chin-May`.
- Dòng E2E của đợt 21 ("thẻ A2 có 11 video") bị đẩy xuống cuối khối P2-53 của checklist, trông như dòng của đợt 33. Đã dời
  về đúng chỗ.

### File sửa

| File | Thay đổi |
|---|---|
| `books/book_english_unlimited_a2_elemetary/lessons/U03-*.yaml`, `U04-*.yaml` (+ `.mp4`) | Viết lại sáu, sửa hai; dựng lại tám video |
| `books/book_english_unlimited_a2_elemetary/lessons/U05-lesson-1.yaml` (+ `.mp4`) | `say` cho "tầng mười"; dựng lại |
| `books/book_english_unlimited_a2_elemetary/lessons/U05-explore.yaml` (+ `.mp4`) | Đọc lại đáp án bài Keyword 2a; dựng lại |
| `books/book_english_unlimited_a2_elemetary/lessons/lessons.json` | Thời lượng, chương mới |
| `agents/lesson_video/phonemes.py` | ⚠ chữ Việt có dấu trong câu tiếng Anh |
| `tests/web/book.e2e.mjs` | Chú thích đợt 34 ở Unit 3, Unit 4 (phần kiểm không đổi: thẻ A2 23 video, nhãn video từ 5 phút) |
| `agents/tests/test_lesson_video.py` | Hồi quy A2 thành test tham số cho Unit 3, 4, 5 (bảng `A2_ANSWERS_AFTER`: audio của bốn bài, số từ A2); sau `reveal` đầu tiên chỉ còn nghe lại từng câu (`track` có `focus`); đáp án không chỉ lướt qua; `phonemes` báo chữ Việt có dấu |
| `docs/agent-hoc-tap/08-giai-doan-0-a1-a2.md` | Mục 5, mở đầu mục 6, 6.2 (hồ sơ Mai, Tom), 6.6 (chữ Việt có dấu, tên Unit 3), 6.7, 6.8 (độ phủ Unit 3–4), 6.9 |
| `docs/agent-hoc-tap/04-checklist.md` | P2-68 (xong); dòng đợt 34 ở P2-53; dời dòng E2E của đợt 21 |
| `CLAUDE.md`, `docs/agent-hoc-tap/README.md` | Quy tắc đáp án hiện sau áp dụng từ Unit 3; dòng trạng thái đợt 34 |
| `web/index.html`, `web/ielts-companion.html` | Bản dựng lại |

Không thêm, không xóa file nào.

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn: English Unlimited A2 có 23 video, IELTS Target 5.0 có 59 video |
| `cd agents && python -m pytest -q` | 146 passed, 5 skipped (5 test video tiếng Nhật cần `misaki[ja]`) |
| `node --test "tests/web/*.test.mjs"` | 16 passed |
| `node tests/web/book.e2e.mjs` | E2E OK, mọi bước; Unit 3, Unit 4 mỗi unit bốn nút video, nhãn từ 5 phút trở lên |
| `python -m lesson_video check` / `phonemes` / `wordlist --unit U03`, `--unit U04` | 12 kịch bản Unit 3–5 hợp lệ; `phonemes` không còn ⚠ ở Unit 3–4 (⚠ còn lại là tính từ close ở Unit 5, đọc đúng); `chưa hiện: 0` cho cả hai unit |
| Mức âm ở hai đầu đoạn cắt (cửa sổ 50 ms, 103 đoạn của Unit 3–5) | Còn 4 đoạn 50–54 dB, đều ở hội thoại 1 của 1.38: đó là tiếng ồn nền quán cà phê, lời nói ~74 dB |
| Ảnh chụp từng chương của mười video đã dựng | Đúng thứ tự bài, đáp án hiện sau khi làm / nghe, không còn nhãn đáp án trên hình lúc đọc |

### Còn treo

- Intro và Unit 1–2 của Giai đoạn 0 (11 video): chưa soát bài nào bị bỏ, chưa có bảng từ A2, còn mở đáp án theo từng câu.
- Look again (tr. 33, 41, 49) chưa có video.
- 4 video luyện nói thêm Unit 4 của IELTS Target 5.0 (P2-57); video Oxford Word Skills Basic từ Unit 17 (P2-59).

---

## Đợt 33 — 10/11/2026: video đủ mọi bài trong sách, dài hơn 10 phút khi cần (Giai đoạn 0 Unit 5)

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 32 (`7ab97e9`, đã lên `main`). Đẩy lên nhánh và `main` như sổ tay file 08
mục 6.

### Yêu cầu

Đợt 32 bỏ bài nghe 2.6 và vài bài để giữ video bài 5.2 dưới 10 phút. Người học: "nếu video dưới 10 phút ko đủ cover bài
trong sách thì tăng thêm cho đủ".

### Đã làm

Soát từng bài tập trên các trang 42–48 với bốn kịch bản Unit 5, thêm mọi bài còn thiếu. Bốn video nay dài 45:30 (đợt 32:
33:05):

| Video | Dài (đợt 32 → 33) | Thêm |
|---|---|---|
| `U05-lesson-1` | 8:38 → 9:40 | Reading 5 (Do you know anyone like José Luis or Lawrence?), Writing 3 (sáu câu của Mai về nơi sống và làm việc, dùng in / on / near / next to / from) |
| `U05-lesson-2` | 9:31 → 16:35 | Vocabulary 2c (đố nhau trên tranh: What's this? / What are these?), Speaking 4, câu hỏi Listening 1, bài 3b nghe lại bốn đoạn 2.5 có đáp án, Pronunciation 6a–c (hình bài 6; tám câu bài 5; phát 2.6 cả bài, đáp án là từ viết HOA, rồi phát từng câu để luyện nói theo), Writing 7a (chín cụm với in, hai cụm với on), đóng vai 8 (Tom trông nhà cho Mai) và 8b–c (đến lượt bạn) |
| `U05-target` | 6:42 → 7:33 | Task 5c đổi vai: Tom hỏi phòng ở Hazelwood, Mai đóng vai Jess trả lời theo quảng cáo C |
| `U05-explore` | 8:15 → 11:43 | Keyword 2b (bốn câu hỏi mới với on), Across cultures 3 (thảo luận), Explore Speaking 1a (ảnh ngôi nhà), 2c (lời thoại tr. 48 cắt ba dải, khung đỏ ở các câu tô xanh của Mike), 5a (câu chuyện "a really bad day" của Mai, Tom tỏ ra quan tâm), 5b (đến lượt bạn) |

Không làm được, vì bản quét thiếu trang: Speaking 3b của bài 5.2 (đọc lời bài nghe tr. 151) và Across cultures 4 (câu đố
tr. 124). Đã ghi ở đầu kịch bản. Look again (tr. 49) vẫn không có video riêng (file 08 mục 6.1).

Trọng âm bài 6b: sách và Teacher's Book không in đáp án (lời bài nghe ở tr. 151). Video đánh dấu theo quy tắc của bài 6a (nhấn
từ mang thông tin) và câu trả lời ngắn (Yes / No, trợ động từ cuối câu), rồi để người học nghe 2.6 đối chiếu.

Sửa thêm:
- Kokoro đọc "Ho Chi Minh City" thành "Ho Kai Min City". Lệnh `phonemes` nay báo ⚠. Sửa `say: Ho Chee Min City` ở
  `U04-target` (A2), `U05-lesson-1`, `U05-explore` và IELTS `U04-speaking-2`. Dựng lại `U04-target` (6:22) và IELTS
  `U04-speaking-2` (7:04).
- Đoạn cắt từ bài nghe phải bắt đầu và kết thúc ở khoảng lặng. Đo mức âm ở hai đầu (cửa sổ 50 ms), dời đoạn 2.5 của bài 3b và
  đoạn 2.7 của bài 4 Target (đợt 32 bắt đầu giữa chữ "Sure") vào khoảng lặng gần nhất.
- Hai cảnh hội thoại (`letter`) của Explore khai `emma: teacher` để lời dẫn của Emma không hiện "Emma is reading".

Quy tắc mới (CLAUDE.md; file 08 mục 6.1, 6.4): video 5–10 phút là mức thường, không bỏ bài để giữ dưới 10 phút. Trước khi
dựng, lập danh sách bài tập của từng trang và đối chiếu với kịch bản.

### File sửa

| File | Thay đổi |
|---|---|
| `books/book_english_unlimited_a2_elemetary/lessons/U05-*.yaml` (+ `.mp4`) | Thêm các bài còn thiếu; dựng lại bốn video |
| `books/book_english_unlimited_a2_elemetary/lessons/U04-target.yaml` (+ `.mp4`) | `say: Ho Chee Min City`; dựng lại |
| `books/ielts_target_5_0/lessons/U04-speaking-2.yaml` (+ `.mp4`) | `say: Ho Chee Min City` ở bài nói mẫu; dựng lại |
| `books/*/lessons/lessons.json` | Thời lượng, chương mới |
| `agents/lesson_video/phonemes.py` | ⚠ "Ho Chi Minh" đọc Chi là /kaɪ/ |
| `agents/tests/test_lesson_video.py` | Hồi quy Unit 5: đủ audio 2.1–2.10, bài 5.2 dài hơn 10 phút, không giới hạn trên; `phonemes` báo Ho Chi Minh |
| `tests/web/book.e2e.mjs` | Nhãn video từ 10 phút trở lên; Unit 5 có video dài hơn 10 phút |
| `docs/agent-hoc-tap/08-giai-doan-0-a1-a2.md` | Mục 5, 6.1 (độ dài), 6.4 (đối chiếu bài tập), 6.6 (Ho Chi Minh), 6.7, 6.8 (độ phủ Unit 5) |
| `docs/agent-hoc-tap/04-checklist.md` | P2-67 (xong); dòng đợt 33 ở P2-53 |
| `CLAUDE.md`, `docs/agent-hoc-tap/README.md` | Quy tắc đủ bài trong sách; dòng trạng thái đợt 33 |
| `web/index.html`, `web/ielts-companion.html` | Bản dựng lại |

Không thêm, không xóa file nào.

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn: English Unlimited A2 có 23 video, IELTS Target 5.0 có 59 video |
| `cd agents && python -m pytest -q` | 144 passed, 5 skipped (5 test video tiếng Nhật cần `misaki[ja]`) |
| `node --test "tests/web/*.test.mjs"` | 16 passed |
| `node tests/web/book.e2e.mjs` | E2E OK, mọi bước; Unit 5 có video 16:35, nhãn từ 10 phút trở lên |
| `python -m lesson_video check` / `phonemes` / `wordlist --unit U05` | 6 kịch bản hợp lệ; hết ⚠ Ho Chi Minh, ⚠ còn lại là tính từ close (đọc đúng); `chưa hiện: 0` |
| Mức âm ở hai đầu đoạn cắt (cửa sổ 50 ms) | Mọi đoạn mới của 2.5, 2.6 và đoạn 2.7 đã sửa bắt đầu, kết thúc ở khoảng lặng (≤ 41 dB, lời nói ~71 dB) |

### Còn treo

- Intro và Unit 1–4 của Giai đoạn 0 (19 video): chưa soát bài nào bị bỏ để giữ dưới 10 phút, chưa có bảng từ A2, còn mở đáp
  án theo từng câu.
- Look again (tr. 49, audio 2.11–2.14) chưa có video.
- 4 video luyện nói thêm Unit 4 của IELTS Target 5.0 (P2-57); video Oxford Word Skills Basic từ Unit 17 (P2-59).

---

## Đợt 32 — 09/11/2026: Giai đoạn 0 Unit 5, đáp án hiện sau khi đọc xong, bảng từ A2 cuối mỗi video

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 31 (`d9abc9c`, đã lên `main`). Đẩy lên nhánh và `main` như sổ tay
file 08 mục 6 ("xong unit nào commit push lên main unit đó").

### Yêu cầu

Người học: "tiếp tục unit tiếp theo cho sách A2 nhưng cần improve hiển thị đáp án tất cả sau khi đọc xong bài nếu có,
hiện tại đa số hiển thị đáp án chung ngay lúc đọc" và "cuối mỗi video cần hiển thị hết từ vựng cho level A2 được sách sử
dụng nữa". Unit tiếp theo của Giai đoạn 0 (English Unlimited A2) là Unit 5 · Your space.

### Đã làm

**4 video mới, 33:05, 32 cảnh có hình trong sách, 59 từ A2 ở bảng từ cuối video** (file 08 mục 6.8, 6.9):

| Video | Dài | Hình | Từ A2 | Ghi chú |
|---|---|---|---|---|
| `U05-lesson-1` | 8:38 | 13 | 28 | tranh nơi chốn A–D (2.1); bài báo "I live here but I work 800 km away" cắt sáu khối theo cột; tính từ trái nghĩa (2.2); in / on / next to |
| `U05-lesson-2` | 9:31 | 7 | 16 | bốn phòng và đồ trong nhà (2.3); Carole và Estrella (2.4, 2.5); there is / there are; ghi chú cho người trông nhà của Mai |
| `U05-target` | 6:42 | 4 | 8 | ba quảng cáo phòng A–C (đọc câu hỏi trước, đáp án sau khi đọc); Alicja gọi hỏi phòng (2.7); đóng vai hỏi thuê phòng |
| `U05-explore` | 8:15 | 8 | 7 | Keyword on (tám câu, bảng bốn nhóm); bài báo Personal space (câu hỏi trước, đáp án sau); câu chuyện của Estrella (2.8, 2.9); tỏ ra quan tâm (2.10); hội thoại Simon – Ana |

Đáp án hiện một lần sau khi đọc / nghe xong:
- bài nghe: đọc câu hỏi → phát cả bài → "Here are all the answers." mở mọi đáp án → giảng vài câu khó;
- bài đọc: cảnh câu hỏi (neo `&q1`) → cảnh `figure` đọc bài, khung đỏ theo câu → cảnh đáp án (`*q1`) mở mọi đáp án;
- bài làm không cần nghe / đọc: "Pause the video and try." → mở mọi đáp án; bảng xếp nhóm (Keyword on) hiện đủ một lần.

Bảng từ A2 cuối video:
- Nguồn là bảng từ đi kèm sách, "Elementary Wordlist with English Profile" (file .xls trong
  `English Unlimited A2_Bilingual Wordlists/`): Unit 5 có 63 mục A2, 59 từ (on, quiet, rent nhiều nghĩa, gộp một ô).
- Lệnh mới `python -m lesson_video wordlist <sách> --unit U05 [--level A2]` in mỗi từ một dòng YAML cho cảnh `words` và báo
  từ chưa có trong video nào. Lần đầu đọc file .xls (cần xlrd, extra `wordlist` trong `pyproject.toml`) và ghi
  `work/wordlist.json`; về sau lệnh và test chỉ đọc file JSON.
- Cảnh mới `words`: lưới tối đa 18 ô (3 cột × 6 hàng), mỗi ô từ, từ loại, nghĩa tiếng Việt; Emma đọc từng từ, ô đang đọc
  nền hồng viền đỏ. Bài 5.1 có 28 từ nên hai cảnh.

Chép lời CD2 track 2.1–2.14 bằng `lesson_video transcribe` (mốc từng từ cho `start` / `end`).

Cách làm, để unit sau làm theo (file 08 mục 6.7, 6.9):
- Tính trước thời lượng: bảng từ thêm 30–60 giây mỗi video. Bài 5.2 ước lượng 10:58 nên bỏ bài nghe 2.6 (bài 5 vẫn hiện
  đủ đáp án) và vài câu giảng: 9:31.
- Cắt bài báo theo dải dòng đo bằng điểm ảnh có mực; chữ màu (cụm tô xanh, nhãn đỏ) đo riêng theo màu.
- Hình rộng hai cột đặt bên trái câu điền từ thì chữ quá nhỏ: bỏ hình ở cảnh đó.
- `close` trong bảng từ là động từ (đóng cửa): `say: cloze`. Tính từ close (gần) đọc đúng dù `phonemes` báo ⚠.

### File thêm

| File | Vai trò |
|---|---|
| `agents/lesson_video/wordlist.py` | Đọc bảng từ English Profile của sách, lọc từ theo unit và cấp độ, báo từ chưa có trong cảnh `words`; lệnh `wordlist` |
| `books/book_english_unlimited_a2_elemetary/lessons/U05-*.yaml` (+ `.mp4`) | 4 kịch bản và video Unit 5 |
| `books/book_english_unlimited_a2_elemetary/work/transcripts/2.1`–`2.14` (`.json`, `.txt`) | Lời chép CD2 track 2.1–2.14, có mốc từng từ |
| `books/book_english_unlimited_a2_elemetary/work/wordlist.json` | Bảng từ của sách (1 332 mục, mọi unit) chuyển từ .xls, dùng cho lệnh `wordlist` và test |

### File sửa

| File | Thay đổi |
|---|---|
| `agents/lesson_video/script.py`, `slides.py` | Cảnh `words` (khóa `w`, `vi`, + `pos`; tối đa 18 ô); vẽ lưới 1–3 cột, ô đang đọc viền đỏ |
| `agents/lesson_video/cli.py` | Lệnh `wordlist` |
| `agents/pyproject.toml`, `agents/README.md` | Extra `wordlist` (xlrd); cách dùng lệnh `wordlist` |
| `books/book_english_unlimited_a2_elemetary/lessons/lessons.json` | 4 mục mới |
| `agents/tests/test_lesson_video.py` | Test mới: cảnh `words` và `wordlist`; hồi quy Unit 5 A2 (đáp án mở một lần sau `track`, bảng từ ở cuối, đủ 59 từ) |
| `tests/web/book.e2e.mjs` | Thẻ A2 có 23 video; Unit 5 bốn nút (Reading, Listening, Speaking, Explore) |
| `docs/agent-hoc-tap/08-giai-doan-0-a1-a2.md` | Mục 5, 6, 6.4–6.8 (độ phủ Unit 5), mục mới 6.9 (đáp án sau khi đọc, bảng từ A2) |
| `docs/agent-hoc-tap/06-video-bai-giang.md` | Bảng kiểu cảnh: thêm `words` |
| `docs/agent-hoc-tap/04-checklist.md` | P2-66 (xong); dòng đợt 32 ở P2-53 |
| `CLAUDE.md`, `docs/agent-hoc-tap/README.md` | Quy ước Giai đoạn 0 từ Unit 5; dòng trạng thái đợt 32 |
| `web/index.html`, `web/ielts-companion.html` | Bản dựng lại |

Không xóa file nào.

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn: English Unlimited A2 có 23 video |
| `cd agents && python -m pytest -q` | 144 passed, 5 skipped (5 test video tiếng Nhật cần `misaki[ja]`) |
| `node --test "tests/web/*.test.mjs"` | 16 passed |
| `node tests/web/book.e2e.mjs` | 20/20 bước OK; thẻ A2 có 23 video, Unit 5 bốn nút 6–9 phút |
| `python -m lesson_video check` / `phonemes` / `wordlist --unit U05` | 4 kịch bản hợp lệ; ⚠ còn lại là tính từ close (đọc đúng); `chưa hiện: 0` |

### Còn treo

- Intro và Unit 1–4 của Giai đoạn 0 (19 video) chưa có bảng từ và vẫn mở đáp án theo từng câu: làm lại theo file 08 mục
  6.9 nếu người học muốn.
- Giai đoạn 0 Unit 6 trở đi: chép lời CD2 2.15–2.57 trước (file 08 mục 5).
- 4 video luyện nói thêm Unit 4 của IELTS Target 5.0 (P2-57); video Oxford Word Skills Basic từ Unit 17 (P2-59).

---

## Đợt 31 — 05/11/2026: video Unit 4 có hình trong sách cho IELTS Target 5.0 và Giai đoạn 0 (English Unlimited A2)

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 30 (`eb68df0`, đã lên `main`). Đẩy lên nhánh và `main` theo yêu cầu
người học ("xong rồi thì commit push main luôn").

### Yêu cầu

Sau khi Oxford Word Skills Basic có hình trong sách ở mọi video (đợt 29–30), người học hỏi: "apply giống cho unit tiếp
theo của sách IELTS Target 5.0 và sách A2 được không?". Unit tiếp theo của cả hai sách là Unit 4.

### Đã làm

**15 video mới, 1:49:31, 83 cảnh có hình trong sách**, không đếm ngược. Mỗi video có ảnh, bài đọc, Tapescript, Answer key
hoặc email cắt từ trang PDF. Khung đỏ chỉ chỗ đang giảng, nhãn đỏ thường là đáp án.

IELTS Target 5.0 · Unit 4 Achievements — 11 video, 1:16:46, đủ sáu phần có trang trong Course Book (file 06 mục 3a):

| Video | Dài | Hình | Ghi chú |
|---|---|---|---|
| `U04-speaking-1` | 8:07 | 5 | sáu ảnh thành tựu; Track 39 không có file: Mai, Jerry, Tom đọc lại, tên che bằng "beep"; Grammar check present perfect / past simple |
| `U04-speaking-2` | 7:04 | 4 | collocation have / achieve / overcome; Pronunciation check (Track 40: Emma đọc); thẻ đề Phần 2 và bài nói mẫu của Tom; Phần 3 |
| `U04-listening-1` | 6:01 | 4 | đoán nội dung từ lời dẫn; phát Track 41 rồi phát lại ba cụm, khung đỏ trên hình Tapescript |
| `U04-listening-2` | 9:36 | 5 | phát Track 43 ba đoạn; đáp án theo Answer key, nhãn trên hình câu hỏi; bẫy |
| `U04-reading-1` | 6:08 | 8 | T / F / NG với bài báo về Ainan; câu bằng chứng; câu đánh lừa |
| `U04-reading-2` | 7:36 | 9 | "Who Needs a Degree to Succeed in Business?"; nối tiêu đề; T / F / NG; từ vựng L / W |
| `U04-writing-1` | 7:49 | 4 | bài luận đầu tiên: hiểu đề, từ khóa; Track 44 đọc lại (Mai, Jerry) và điền 7 ý |
| `U04-writing-2` | 5:59 | 5 | bài luận mẫu viết tay (Jerry đọc); sáu bước bố cục; dàn bài bốn đoạn |
| `U04-consolidation` | 6:25 | 5 | mẹo Phần 3; Track 46 đọc lại bằng bốn giọng; tạo từ; sửa lỗi |
| `U04-exam-reading` | 6:39 | 7 | quảng cáo "London History Museum" ba dải; 14 câu; câu bằng chứng |
| `U04-exam-writing` | 5:23 | 4 | đề "talent alone"; bài luận mẫu Michael Jordan cắt từ Answer key; chia 40 phút |

Giai đoạn 0 · English Unlimited A2 · Unit 4 Changes — 4 video, 32:45 (file 08 mục 6.8):

| Video | Dài | Hình | Ghi chú |
|---|---|---|---|
| `U04-lesson-1` | 9:59 | 8 | bài báo "Three small things that changed the world" ba dải; ghi chú bài 3 (nhãn đáp án); quá khứ đơn (1.45); last / in / ago (1.46) |
| `U04-lesson-2` | 9:11 | 6 | tranh 12 đồ dùng đi công tác (1.47); ba bài nghe Sang-mi (1.48–1.50); trọng âm câu (1.51 thiếu: Emma đọc); did / didn't (1.52) |
| `U04-target` | 6:22 | 3 | Onyinye kể chuyện chuyển từ Nigeria sang Scotland (1.53); bảng good / bad / both; bài nói mẫu của Mai |
| `U04-explore` | 7:13 | 6 | Keyword have; tài liệu tự học; hai email của Judy và Mari (mỗi email hai dải); email mẫu của Mai |

Cách làm, để unit sau làm theo:
- Bài nghe có file của IELTS (Track 41, 43) chép lời bằng `lesson_video transcribe` để lấy mốc từng câu (`work/transcripts/`
  của sách IELTS, lần đầu dùng cho sách này). Máy mới cần cài `sherpa-onnx` và model Parakeet (đầu file `transcribe.py`).
- Trang nhiều chữ cắt thành dải, mỗi dải một cảnh, để chữ đủ to.
- Khung đỏ lệch một từ khi đọc lưới 25 điểm. Đổi sang lưới 10 điểm phóng to, hoặc đo cột điểm ảnh có mực của dòng chữ.
- Câu có hai chỗ cần khung thì cắt thành hai dòng thoại, không đọc lặp.
- Answer key của IELTS Unit 4 chỉ có Listening 3B, Reading 1B–D, Reading 3B và bài luận mẫu. Đáp án khác ghi rõ "suy ra" ở
  đầu kịch bản và có câu bằng chứng trên hình. Đáp án Listening 3B, Reading 1B–D, Reading 3B trong video đã đối chiếu với
  Answer key: khớp.
- Chi tiết nhân vật mới (khớp file 06 mục 9.4 và file 09 mục 5.7; đã ghi vào mục 9.4):
  - mẹ của Tom bỏ học năm 16 tuổi; hơn hai mươi năm trước bắt đầu bán hoa ở một sạp nhỏ ngoài chợ Đà Lạt; nay cửa hàng
    có ba nhân viên và gửi hoa vào TP. Hồ Chí Minh;
  - Tom chuyển vào TP. Hồ Chí Minh học đại học khoảng hai năm trước (tháng 8);
  - Mai (video A2) nhận việc giáo viên tiếng Anh ở Huế năm năm trước (khớp video A2 Unit 1: trước đó làm phục vụ quán cà
    phê), có hai anh / em trai.

Trong lúc dựng, máy làm việc của phiên khởi động lại một lần. Hàng đợi dựng đã chạy xong trước đó nên không mất video nào.

### File thêm

| File | Vai trò |
|---|---|
| `books/ielts_target_5_0/lessons/U04-*.yaml` (+ `.mp4`) | 11 kịch bản và video Unit 4 |
| `books/ielts_target_5_0/work/transcripts/U04-L2B`, `U04-L2C`, `U04-L3B` (`.json`, `.txt`) | Lời chép Track 41–43 có mốc từng từ |
| `books/book_english_unlimited_a2_elemetary/lessons/U04-*.yaml` (+ `.mp4`) | 4 kịch bản và video Unit 4 |

### File sửa

| File | Thay đổi |
|---|---|
| `books/ielts_target_5_0/lessons/lessons.json`, `books/book_english_unlimited_a2_elemetary/lessons/lessons.json` | 11 và 4 mục mới |
| `agents/tests/test_lesson_video.py` | Độ phủ Unit 1–4 của IELTS; test mới: video Unit 4 của hai sách có cảnh hình với `box`, không `wait` / `echo` |
| `tests/web/book.e2e.mjs` | Bước mới cho Unit 4 IELTS (11 nút video, nút Exam practice mở phiên Consolidation & Exam practice); thẻ A2 có 19 video, Unit 4 bốn nút |
| `docs/agent-hoc-tap/06-video-bai-giang.md` | Phần đầu (hình trong sách từ Unit 4), mục 3a (độ phủ Unit 4), mục 4 (11 video), bảng `say`, lỗi đã gặp, mục 8 (cách đã làm, kế hoạch Unit 5) |
| `docs/agent-hoc-tap/08-giai-doan-0-a1-a2.md` | Mục 5, 6 (hình trong sách), 6.3, 6.6, 6.7, 6.8 (độ phủ Unit 4) |
| `docs/agent-hoc-tap/04-checklist.md` | P2-65 (xong); dòng đợt 31 ở P2-53, P2-57 |
| `CLAUDE.md`, `docs/agent-hoc-tap/README.md` | Hình trong sách từ Unit 4; dòng trạng thái đợt 31 |
| `web/index.html`, `web/ielts-companion.html` | Bản dựng lại |

Không xóa file nào.

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn: IELTS Target 5.0 có 59 video, English Unlimited A2 có 19 video |
| `cd agents && python -m pytest -q` | 142 passed, 5 skipped (5 test video tiếng Nhật cần `misaki[ja]`) |
| `node --test "tests/web/*.test.mjs"` | 16 passed |
| `node tests/web/book.e2e.mjs` | 20/20 bước OK, có bước mới cho Unit 4 IELTS; thẻ A2 có 19 video, Unit 4 bốn nút 6–9 phút |
| `python -m lesson_video check` / `phonemes` | 15 kịch bản hợp lệ; ⚠ đã sửa bằng `say` (use, close) |

### Còn treo

- 4 video luyện nói thêm Unit 4 của IELTS Target 5.0 (P2-57), rồi Unit 5 theo file 06 mục 8.1.
- Giai đoạn 0 Unit 5 trở đi: chép lời CD2 trước (file 08 mục 5).
- Video Oxford Word Skills Basic từ Unit 17 (P2-59).

---

## Đợt 30 — 03/11/2026: hình trong sách cho Unit 1–7 của Oxford Word Skills Basic

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 29 (`5ba75fe`, đã lên `main`). Đẩy lên nhánh và `main` theo yêu cầu
người học.

### Yêu cầu

Ở đợt 29 người học góp ý đưa hình trong sách vào bài giảng ("đem hình trong sách ánh xạ vào video"). Đợt đó mới làm cho
module People (Unit 8–16). Người học bảo làm xong thì commit lên `main`. Đợt này làm nốt Unit 1–7, tức mục "Còn treo" của
đợt 29.

### Đã làm

Thêm 16 cảnh có hình vào 7 kịch bản, rồi dựng lại 7 video. Giọng đọc lấy từ bộ nhớ đệm nên mỗi video chỉ mất khoảng 40
giây.

| Video | Dài | Hình | Hình gì (trang in) |
|---|---|---|---|
| `U01-numbers` | 7:26 | 2 | bảng số tr. 14: số 1–20 theo từng nhóm năm số, rồi số lớn và dòng về dấu phẩy |
| `U02-time` | 7:14 | 2 | đồng hồ phần A và bảng giờ phần B tr. 15, đặt bên trái danh sách |
| `U03-days-dates` | 7:14 | 2 | bảng thứ – tháng – ngày lễ (`figure`) và ảnh bốn mùa (`bullets` + `image`) tr. 16 |
| `U04-countries` | 7:43 | 4 | bảng quốc tịch tr. 18 (hai phần), bản đồ Anh và Ireland bên cạnh Spotlight, bản đồ châu Âu ở bài 3 (tr. 19) |
| `U05-classroom` | 7:10 | 2 | tranh lớp học tr. 20 bên trái hai danh sách từ, khung đỏ chỉ đồ vật đang học |
| `U06-language-words` | 7:18 | 2 | hai câu có nhãn loại từ tr. 21, khung đỏ theo từ |
| `U07-questions-language` | 7:07 | 2 | bảng hỏi – đáp về từ tr. 22 (hai dải), khung đỏ theo dòng |

Tổng thời lượng Basic English là 51:11 (trước đây 51:08), cả sách 2:14:06. Nay cả 16 video đều có hình (48 cảnh).

Nội dung bài giảng giữ nguyên, chỉ đổi cách hiện:
- Trang sách có sẵn bảng (Unit 1, 3, 4, 6, 7) thì cảnh danh sách từ đổi thành `figure`. Cảnh `figure` không có danh sách
  chữ, nên nghĩa tiếng Việt chuyển sang dòng `vi` của câu thoại.
- Unit 3: cảnh "Thứ, tháng, mùa" tách thành bảng ngày – tháng và ảnh bốn mùa. Câu về bốn mùa chia thành bốn câu, mỗi câu
  một khung, nên video dài thêm 4 giây.
- Mục danh sách bên cạnh hình viết gọn (Unit 2 phần B, Unit 4 Spotlight) để chữ không bị thu nhỏ.
- Unit 1: câu "Careful with the spelling…" (twelve, fifteen, eighteen) khung cả cột 11–20.
- Unit 7: nhích mép trên vùng cắt của bảng thứ hai, vì vùng cắt cũ lộ nửa dòng chữ của bảng trên.
- Mỗi kịch bản có thêm dòng đầu `# Hình trong sách (đợt 30): …`.

Trước khi dựng, `check` báo hợp lệ cả 7 kịch bản. `phonemes` không có ⚠ mới; Unit 3 vẫn có ⚠ báo nhầm ở "close friends",
đã ghi trong kịch bản và ở file 09 mục 5.5. Sau khi dựng, trích khung hình từ video thật ở mỗi chương có hình để soát khung đỏ.

### File sửa

| File | Thay đổi |
|---|---|
| `books/book_oxford_word_skills_basic/lessons/U01-numbers.yaml` … `U07-questions-language.yaml` (+ `.mp4`) | 16 cảnh có hình; dựng lại |
| `books/book_oxford_word_skills_basic/lessons/lessons.json` | Dung lượng mới; Unit 3 dài 7:14 |
| `agents/tests/test_lesson_video.py` | Test video Oxford: unit nào (1–16) cũng phải có cảnh có hình |
| `docs/agent-hoc-tap/09-oxford-word-skills-basic.md` | Mục 5.1, 5.3a (ví dụ Unit 1–7, mỗi hình một cảnh, viết gọn mục bên cạnh hình), 5.6 (hai lỗi mới), 5.7 (cột Hình cho Unit 1–7, tổng thời lượng) |
| `docs/agent-hoc-tap/04-checklist.md` | P2-64 (xong); dòng đợt 30 ở P2-59 |
| `docs/agent-hoc-tap/05-lich-su-thay-doi.md` | Đợt 30; đợt 29 ghi đã lên `main`, mục còn treo đã làm |
| `CLAUDE.md`, `docs/agent-hoc-tap/README.md` | Mỗi unit có ít nhất một cảnh dùng hình; dòng trạng thái đợt 30 |
| `web/index.html`, `web/ielts-companion.html` | Bản dựng lại |

Không thêm, không xóa file nào.

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn: Oxford Word Skills Basic 92 phiên, 16 video |
| `cd agents && python -m pytest -q` | 141 passed, 5 skipped (5 test video tiếng Nhật cần `misaki[ja]`) |
| `node --test "tests/web/*.test.mjs"` | 16 passed |
| `node tests/web/book.e2e.mjs` | 19/19 bước OK; Unit 1–16 mỗi unit một nút video đúng độ dài |
| `python -m lesson_video check` / `phonemes` | 7 kịch bản hợp lệ, không có ⚠ mới |

### Còn treo

- Video Oxford Word Skills Basic từ Unit 17 (P2-59), kế hoạch module Everyday life ở file 09 mục 5.8.

---

## Đợt 29 — 03/11/2026: Oxford Word Skills Basic module People (Unit 8–16), hình trong sách, unit khó tới 15 phút

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 28 (`c94dae3`). Đẩy lên nhánh, rồi lên `main` (`5ba75fe`) theo yêu cầu
người học.

### Yêu cầu

1. Làm tiếp video Unit 8–16 (module People). Topic nào khó thì kéo video tới 15 phút để ôn tập và luyện nói chung, vẫn
   một video theo chủ đề của unit đó.
2. (Góp ý trong lúc làm) Nếu được, đưa hình trong sách vào video, như chụp hình trang sách, để bài giảng dễ hiểu hơn.

### Đã làm

**9 video Unit 8–16** (1:22:54), theo khuôn file 09 mục 5:

| Video | Dài | Hình | Ghi chú |
|---|---|---|---|
| `U08-personal-info` | 7:15 | 2 | hội thoại lễ tân, Spotlight "information"; mở đầu bài thi Nói IELTS |
| `U09-form` | 7:39 | 3 | phiếu mẫu (3 dải, khung theo dòng); nghe và điền form như Listening phần 1 |
| `U10-family` (khó) | 11:57 | 1 | sơ đồ gia đình; Part 2 "a family member you spend a lot of time with" |
| `U11-actions` | 8:12 | 3 | 24 tranh động từ; làm theo Emma; luyện quá khứ bất quy tắc |
| `U12-body` | 7:10 | 2 | tranh mặt và cơ thể bên trái danh sách từ; cử chỉ; đi khám |
| `U13-describing-people` (khó) | 11:47 | 7 | tranh chiều cao – cân nặng, bảng tóc – mắt, bảng tuổi, tranh X / Y; Part 2 "someone in your family who looks like you" |
| `U14-character` (khó) | 11:20 | 5 | bảng tính từ, đoạn văn của Gemma, hai Spotlight; Part 2 "a person you know who is very kind" |
| `U15-relationships` | 7:24 | 4 | lời kể của Max và của Sophie, hai Spotlight |
| `U16-feelings` (khó) | 10:10 | 5 | bảng cảm giác cơ thể, 10 tranh cảm xúc; Part 2 "a time when you felt very nervous" |

**Unit khó.** Chọn theo độ khó của từ (trừu tượng, nhiều cặp dễ nhầm) và độ quan trọng với IELTS: My family, Describing
people, Character, Feelings. Sau phần sách, video có thêm:
- ôn tập: 6 câu sửa lỗi người Việt hay mắc (We are five, black eyes, He's like very nice, I'm boring…) và một câu đố ôn
  từ;
- luyện nói chung: thẻ đề Part 2, ghi chú 1 phút của Tom, bài nói mẫu của Tom rồi của Emma (đổi vai giám khảo), người học
  tự tạm dừng và nói theo bốn ý trên thẻ, 3–4 câu thảo luận kiểu Part 3.

Không có `wait` / `echo` ở mọi video. Đầu kịch bản ghi `# UNIT KHÓ (đợt 29)` để test cho phép tới 15 phút.

**Hình trong sách** (`lesson_video`):
- cảnh mới `figure`: hình lớn cắt từ trang sách (`image`: trang PDF và `clip`). Mỗi mục có `box` (vùng trên hình, điểm
  PDF) và `label`; dòng thoại `focus` vào mục nào thì vùng đó có khung đỏ, kèm nhãn;
- `bullets` và câu điền từ `blanks` nhận `image`: hình bên trái, nội dung dời sang phải; mục `bullets` có `box` cũng
  đóng khung trên hình;
- `check` báo lỗi khi `figure` thiếu `image`, `image` dùng trong cảnh khác, `box` sai dạng hay đi với `grid` > 1.

Toạ độ lấy bằng cách vẽ trang kèm lưới 25 điểm rồi soát khung hình trước khi dựng (file 09 mục 5.3a). Bản dựng đầu chưa có
hình của Unit 8–13 được dựng lại sau khi thêm hình; giọng đọc lấy từ bộ nhớ đệm nên mỗi video chỉ mất khoảng một phút.

Lúc làm video, gặp và đã xử lý:
- **Câu điền từ hai chỗ trống chỉ hiện chỗ đầu** (Unit 11, 13, 14, 15, 16): tách thành mục `8a`, `8b`, hoặc viết lại
  thành một chỗ trống.
- **Chi tiết nhân vật mâu thuẫn:** bản nháp Unit 14–16 viết Khoa học ở Đà Lạt và chuyện lớn Tom hỏi chị Hoa. Video IELTS
  `U01-speaking-practice-4` đã nói Khoa học y ở Hà Nội và là người Tom gọi đầu tiên khi có chuyện. Đã sửa cho khớp, rồi
  dựng lại Unit 14 (bản dựng đầu bắt đầu trước khi sửa).
- **Hình quá nhỏ** (bảng tóc – mắt, 10 tranh cảm xúc): tách thành nhiều cảnh, mỗi cảnh một dải.
- **Cách đọc mới** (file 09 mục 5.5): Hoa → `Whah`, Hạnh → `Hahn`, Mr / Mrs / Ms → `Mister` / `Missiz` / `Mizz`,
  CB2 4TX, N/A, Kovács, Zsuzsa, Langbiang; động từ live → `liv`.

Hồ sơ nhân vật: gia đình, ngoại hình, tính cách của Tom và Emma lần đầu được nói rõ, ghi ở file 09 mục 5.7 (file 06 mục
9.4 trỏ sang).

### File thêm

| File | Vai trò |
|---|---|
| `books/book_oxford_word_skills_basic/lessons/U08-personal-info.yaml` … `U16-feelings.yaml` (+ `.mp4`) | 9 kịch bản và video module People |

### File sửa

| File | Thay đổi |
|---|---|
| `agents/lesson_video/script.py` | Kiểu cảnh `figure`; `IMAGE_KINDS`; kiểm tra `image`, `box` |
| `agents/lesson_video/slides.py` | `_picture` (hình vừa khung, khung đỏ theo `box`, nhãn); `_k_figure`; hình bên trái cho `bullets` và câu điền từ |
| `agents/tests/test_lesson_video.py` | Test mới: `figure` và hình bên trái (soát điểm ảnh khung đỏ), khai sai bị từ chối. Test video Oxford: Unit 1–16, unit khó tới 15 phút và có bài nói mẫu, Unit 8–16 có hình |
| `books/book_oxford_word_skills_basic/lessons/lessons.json` | 9 mục mới |
| `tests/web/book.e2e.mjs` | Thẻ sách 16 video; Unit 1–16 mỗi unit một nút video đúng độ dài (unit khó 10–15 phút) |
| `docs/agent-hoc-tap/09-oxford-word-skills-basic.md` | Unit khó, hình trong sách (mục 5.3a), bảng `say`, lỗi đã gặp, độ phủ Unit 8–16, hồ sơ nhân vật, kế hoạch module Everyday life |
| `docs/agent-hoc-tap/06-video-bai-giang.md` | Danh mục kiểu cảnh: `figure`, `image` trong `bullets` / `blanks`, mỗi câu điền từ một chỗ trống |
| `docs/agent-hoc-tap/04-checklist.md` | P2-63 (xong); P2-59 ghi tiến độ |
| `CLAUDE.md`, `docs/agent-hoc-tap/README.md` | Unit 1–16 đã có, unit khó, hình trong sách; dòng trạng thái đợt 27–29 |
| `web/index.html`, `web/ielts-companion.html` | Bản dựng lại |

Không xóa file nào.

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn: Oxford Word Skills Basic 92 phiên, 16 video |
| `cd agents && python -m pytest -q` | 141 passed, 5 skipped (5 test video tiếng Nhật cần `misaki[ja]`) |
| `node --test "tests/web/*.test.mjs"` | 16 passed |
| `node tests/web/book.e2e.mjs` | 19/19 bước OK. Thẻ Oxford Word Skills Basic có 16 video; Unit 1–16 mỗi unit một nút video, unit thường 7–9 phút, unit khó (10, 13, 14, 16) 10–11 phút |
| `python -m lesson_video check` / `phonemes` | 9 kịch bản mới hợp lệ, 0 ⚠ |

### Còn treo

- Video Oxford Word Skills Basic từ Unit 17 (P2-59), kế hoạch module Everyday life ở file 09 mục 5.8.
- Unit 1–7 (đợt 26) chưa có hình trong sách — đã làm ở đợt 30.

---

## Đợt 28 — 02/11/2026: giao diện trải hết bề ngang trên màn hình rộng

Nhánh `claude/cool-archimedes-xalg78`, đẩy lên nhánh và `main` theo yêu cầu người học. Làm trong `git worktree` sạch từ
`main` (`2f441fe`, sau đợt 27 của phiên làm GENKI), vì hàng đợi dựng video module People của Oxford Word Skills Basic đang
chạy và ghi `lessons.json` ở thư mục chính (cách làm ở file 08 mục 6.5).

### Yêu cầu

Người học gửi ảnh chụp màn hình rộng: nội dung chỉ nằm trong cột hẹp ở giữa, bên phải bỏ trống. Yêu cầu: "cập nhật thêm
ui full hết bên phải ở đây", xong thì commit và đẩy lên `main`.

### Đã làm

- Từ 900px trở lên (menu nằm dọc bên trái), `.wrap` bỏ giới hạn 700px. Header và nội dung trải hết bề ngang bên phải
  menu, lề hai bên 28px. Dưới 900px (điện thoại) giữ nguyên.
- Video bài giảng rộng bằng khung nhưng không cao quá màn hình: `width: min(100%, (100vh − 190px) × 16/9)`, căn giữa. Ở
  khung 1600×1000, video khoảng 1260×710 thay vì 668×376 như trước.

### File sửa

| File | Thay đổi |
|---|---|
| `web/app.template.html` | `@media (min-width:900px)`: `.wrap{max-width:none; padding:0 28px}` (trước là `max-width:700px`) |
| `web/src/book/book.css` | `.bk-video video`: rộng tối đa bằng khung, cao không quá màn hình, căn giữa |
| `tests/web/book.e2e.mjs` | Bước mới "màn hình rộng" ở khung 1440×900 |
| `docs/agent-hoc-tap/04-checklist.md` | P2-62 (xong) |
| `web/index.html`, `web/ielts-companion.html` | Bản dựng lại |

Không thêm, không xóa file nào.

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn |
| `cd agents && python -m pytest -q` | 140 passed, 5 skipped (5 test video tiếng Nhật cần `misaki[ja]`) |
| `node --test "tests/web/*.test.mjs"` | 16 passed |
| `node tests/web/book.e2e.mjs` | 19/19 bước OK. Bước mới: ở khung 1440×900, `main` bắt đầu ngay sau menu (210px) và chạm mép phải, header rộng hơn 1100px, video Unit 6 rộng hơn 900px mà vẫn thấp hơn màn hình |

---

## Đợt 27 — 02/11/2026: GENKI Unit 0 gom thành bảy video 7–10 phút, bỏ đếm ngược

Nhánh `claude/nifty-darwin-23vvae` (gộp `main` tới đợt 26), đẩy lên `main`. Người học yêu cầu: gom video thành 7–10
phút, bỏ phần "Your turn" luyện nói có đếm ngược, làm Unit 0 trước. Theo cùng quy ước với IELTS đợt 24–25 và Oxford
đợt 26: không `wait` / `echo`, người học tự tạm dừng video.

**Bảy video mới** (`books/Genki/lessons/U00-01-hiragana-1` … `U00-07-numbers`, 7 video, 1:00:10) thay 19 video của đợt 23
(xóa kịch bản rồi `prune` bỏ khỏi `lessons.json` và xóa `.mp4`):
- Hiragana 1: Unit 0 học gì, để làm gì, thứ tự video, cách xem; ba loại chữ; あいうえお; hàng か, さ.
- Hiragana 2: hàng た, な, は, ま, や, ら, わ, ん; cả bảng với JWS-01.
- Hiragana 3: luyện tập (chữ dễ nhầm, chữ viết tay, nghe – viết); ゛゜ (JWS-02); ゃゅょ (JWS-03).
- Hiragana 4 & Katakana 1: っ, ん đôi, trường âm, nhịp, cao độ (JWS-04…08); đọc từ đã biết và từ có mọi âm; katakana
  dùng khi nào, các hàng, cả bảng (JWS-09).
- Katakana 2: chữ dễ nhầm; ゛゜, ャュョ, ー (JWS-10…12); âm ngoại lai (JWS-13); từ mượn, tên tiếng Việt; chữ Hán.
- Greetings: câu chào theo tình huống với K00-01; 10 tình huống đố; tự giới thiệu.
- Numbers: 0–100 với K00-02; bài A, B, C; nghe – viết; tổng kết Unit 0.

**Cách gom** (script trong phiên, ghi lại ở file 07 mục 4.4): giữ nguyên cảnh của 19 kịch bản, theo thứ tự.
- Bỏ đếm ngược: `echo` bỏ, câu đó nghỉ 1 giây. `wait` bỏ: câu đố đọc / nói nghỉ 3 giây, nghe – viết 2,5 giây; viết tay,
  tự giới thiệu, đếm 1–20 thì Emma nhắc tạm dừng video.
- Câu dẫn: cảnh "In this video" của phần giữa thành câu dẫn ("Two small marks change the sound of a letter."); "Next
  video: …" giữa video thành "Next: …"; câu "then your turn" thành "Say it with Yuki"; câu đố đầu mỗi cảnh thêm "Pause
  the video if you need more time". Phần "How the videos work" bỏ đoạn giới thiệu đếm ngược.
- Lộ trình trong phần mở đầu: hiragana video 1–4, katakana 4–5, chào hỏi 6, số đếm 7.
- Cân độ dài: Hiragana 3 dựng lần đầu 10:44 → chuyển cảnh "Words you know" sang video 4, bỏ cảnh đọc từ của ゃゅょ
  (trùng phần đọc từ có mọi âm) → 9:35. Chương của từng phần không còn trùng tên "Goals" / "Read words" / "Review".

**Sửa khác**
- `books/Genki/book.yaml`: tóm tắt sách và ghi chú hai phiên Unit 0 nói bảy video 7–10 phút, không đếm ngược; chạy lại
  agent nhập sách (`book.json`).
- Tài liệu: file 07 mục 4.1 (bảng bảy video), 4.2 (không đếm ngược, video 7–10 phút), 4.4 (lỗi đã gặp); checklist
  P2-60, P2-61 (bài 1–5 theo kiểu Unit 0, nếu người học cần).
- Test: `test_genki_unit0_videos_are_7_to_10_minutes_without_countdown`; e2e: thẻ GENKI có 25 video, Unit 0 có bảy nút
  (Hiragana × 4, Katakana, Greetings, Numbers), mỗi video 7–10 phút.

## Đợt 26 — 02/11/2026: Oxford Word Skills Basic trong tab Sách, 7 video Unit 1–7

Nhánh `claude/cool-archimedes-xalg78`, nối tiếp đợt 25 (`5f8359c`). Người học đã đưa file sách lên `main`
(`cbfc72c`, chỉ có PDF quét). Xong đợt này đẩy lên nhánh, rồi lên `main` theo yêu cầu người học (như đợt 24–25).

### Yêu cầu

1. Rà cuốn *Oxford Word Skills Basic* vừa thêm.
2. Đưa vào menu tab Sách.
3. Học bằng video 7–10 phút, không đếm ngược; mỗi video có 1–2 bài luyện nói theo chủ đề từ vựng.

### Đã làm

**Rà sách** (file 09 mục 1):
- 80 unit 1–3 trang trong 11 module, mỗi module có một bài Review;
- Answer key đủ mọi bài, có câu trả lời mẫu cho ABOUT YOU;
- Word list có phiên âm;
- không có CD-ROM nên không có audio.

Chủ đề trùng phần lớn IELTS Speaking Part 1 và các tình huống General Training. Kết luận: dùng làm **sách từ vựng học
song song**, mỗi ngày một unit, không thay giáo trình chính.

**Lộ trình trong tab Sách:** `book.yaml` mẫu `lessons-v1`, sinh từ trang Contents.
- 92 phiên 30 phút: Starter unit, 80 unit, 11 Review; 19 tuần ở nhịp 5 phiên/tuần.
- Mỗi phiên mở đúng trang sách, nút thứ hai mở trang Answer key của unit. Starter unit mở thêm Vocabulary building và
  Word list; Unit 72 mở thêm bảng Common irregular verbs.
- Bản quét 254 trang thiếu hai trang trắng (tr. in 204, 236), nên cùng một PDF khai ba lần:
  - `course-book`: trang in + 1;
  - `answer-key`: bằng trang in;
  - `word-list`: trang in − 1.
- Độ lệch dò bằng OCR dải chân trang (`rapidocr-onnxruntime`): đọc được số trang in ở 244/254 trang, soát thêm bằng
  mắt 11 trang Review và 12 trang đầu unit.
- Trang Answer key của từng unit dò bằng OCR tiêu đề "Unit N" trên tr. 205–224.
- Thẻ sách trong `books/catalog.json` đứng sau English Unlimited A2, trước IELTS Target 5.0. Ghi chú nhóm IELTS nói cách
  học song song.

**Mẫu `lessons-v1`:** tên bước dùng được `{title}`, `{no}`… như ghi chú (hàm chung `_fill`). Nhờ vậy mỗi phiên mang tên
chủ đề, ví dụ "Unit 1 · Numbers · từ vựng, bài tập, nói" thay vì 80 phiên cùng tên "từ vựng". Các sách cũ không dùng
chỗ thay trong tên bước nên gói của chúng không đổi.

**7 video Unit 1–7** (module Basic English, 51:08), khuôn ở file 09 mục 5. Mỗi video theo cùng thứ tự:
1. từ vựng của trang sách;
2. bài trong sách, đáp án theo Answer key;
3. phần thêm ngoài sách;
4. "Nghe và viết";
5. Nói 1: Tom và Emma hỏi đáp;
6. Nói 2: đến lượt bạn, tự tạm dừng;
7. tổng kết.

Không có `wait` / `echo`. Muốn người học làm bài thì Emma nhắc "Pause the video and try".

| Video | Dài | Thêm ngoài sách | Nói 1 |
|---|---|---|---|
| `U01-numbers` | 7:26 | -teen / -ty, số lớn, số trong đời sống | Những con số quanh bạn (8 cặp) |
| `U02-time` | 7:14 | buổi trong ngày, nearly / just after, nói giờ hai cách | Giờ giấc ở nước bạn (10) |
| `U03-days-dates` | 7:10 | đọc và viết ngày tháng kiểu Anh / Mỹ | Tết, 30/4, 2/9, sinh nhật (9) |
| `U04-countries` | 7:43 | the British / Italians, Britain và the UK, trọng âm -ese / -ian | Quê hương, ngôn ngữ, đồng nghiệp 5 nước của Emma (8) |
| `U05-classroom` | 7:10 | a piece of paper, I've got, borrow / lend, đoán đồ vật "It's a thing you use to…" | IELTS Part 1 "Bags", "Pens and writing" (9) |
| `U06-language-words` | 7:18 | động từ có quy tắc / bất quy tắc, chữ viết tắt trong từ điển, mẹo IELTS đoán loại từ cần điền | Học ngữ pháp và từ (7) |
| `U07-questions-language` | 7:07 | I don't know / can't remember / not sure, tự đặt câu hỏi, chữ cái dễ nhầm, đánh vần tên | Hỏi về từ ngữ (8) |

Lúc làm video, gặp và đã xử lý:
- **Answer key in nhầm** Unit 6 bài 2: đảo câu 4↔5 và 8↔9 so với nhãn trong sách. Video đưa đáp án đúng và nhắc người
  học; file 09 mục 3.3 ghi lại.
- **Video ngắn:** bản dựng đầu Unit 1 dài 6:36. Ba unit một trang (5, 6, 7) ước lượng chỉ 5:45–6:21. Đã thêm "Nghe và
  viết" và các cảnh có ích cho IELTS (không kéo dài câu thoại); mọi video giờ dài 7–10 phút.
- **Câu "Nghe và viết" ở ngôi thứ nhất mâu thuẫn hồ sơ nhân vật**, ví dụ Emma đọc "My birthday is on the
  twenty-second of June" trong khi cùng video đó Emma sinh 15/9. Đã viết lại thành câu trung tính ở Unit 1–4 rồi dựng
  lại; quy ước ghi ở file 09 mục 5.3.
- **Bố cục:**
  - thẻ `mcq` 9 câu bị cắt chữ → đổi sang `blanks`;
  - phông không có ✓ ✗;
  - `notice___` nhìn như hai từ → đáp án ghi cả từ ghép.
- **Cách đọc** (bảng `say` ở file 09 mục 5.5):
  - chữ cái khi đánh vần (`eigh`, `yoo`…);
  - mạo từ khi nói về chính từ đó (`eigh`, `ann`, `thee`);
  - `eigh-teen`;
  - tên tiếng Việt có dấu (`kah feh suh dah`, `fuh`, `bahn mee`);
  - `Checks`.
- **Lệnh `phonemes` đánh ⚠ động từ "close"** (Kokoro đọc /kloʊs/ như tính từ → `cloze`). Lần soát lại thấy lỗi này trong
  `U03-exam-listening` của IELTS Target 5.0 ("had to close one of the offices", Track 37): đã sửa và dựng lại (6:47 → 6:46).

- **Hàng đợi dựng bị ngắt:** lệnh chạy nền của agent chỉ chạy 30 phút, nên bị ngắt khi đang dựng Unit 6–7. Đã dựng
  lại cả hàng bằng một lệnh thời hạn 2 giờ (file 09 mục 5.6).

Chi tiết nhân vật mới ghi ở đầu từng kịch bản và file 09 mục 5.7; file 06 mục 9.4 trỏ sang.

### File thêm

| File | Vai trò |
|---|---|
| `books/book_oxford_word_skills_basic/book.yaml` | Hồ sơ lộ trình (mẫu `lessons-v1`): 12 section, 92 mục, ba lần khai PDF, trang Answer key từng unit |
| `books/book_oxford_word_skills_basic/book.json`, `plan.json`, `report.md` | Kết quả nhập sách |
| `books/book_oxford_word_skills_basic/web/` | 122 đoạn PDF cho app (course-book 94, answer-key 27, word-list 1) |
| `books/book_oxford_word_skills_basic/work/` | `scan.json`, `chunks.json`, `ocr-pages.json`, `ocr-answer-key.json` |
| `books/book_oxford_word_skills_basic/lessons/U01-numbers.yaml` … `U07-questions-language.yaml` (+ `.mp4`), `lessons.json` | 7 kịch bản và video |
| `docs/agent-hoc-tap/09-oxford-word-skills-basic.md` | Đánh giá sách, lộ trình, dò trang, lỗi Answer key, khuôn video 7–10 phút, bảng `say`, độ phủ, chi tiết nhân vật, kế hoạch module People |

### File sửa

| File | Thay đổi |
|---|---|
| `agents/book_ingest/lessons.py` | Tên bước có chỗ thay (`_fill` dùng chung với ghi chú); lỗi ghi rõ "tên bước" hay "ghi chú" |
| `agents/lesson_video/phonemes.py` | Bảng ⚠: động từ "close" → `cloze` |
| `books/catalog.json` | Thẻ Oxford Word Skills Basic; ghi chú nhóm IELTS |
| `books/ielts_target_5_0/lessons/U03-exam-listening.yaml` (+ `.mp4`), `lessons.json` | "close one of the offices" → `say: cloze`; dựng lại |
| `agents/tests/test_lessons_template.py` | Tên bước dùng trường của mục; tên bước có chỗ thay sai bị từ chối; gói Oxford Word Skills Basic hợp lệ và chạy lại ra y hệt |
| `agents/tests/test_lesson_video.py` | `phonemes` bắt "close"; hồi quy "video khớp `lessons.json`" thêm sách này; mỗi video 7–10 phút, không đếm ngược, có `qa` và `practice` tự tạm dừng |
| `tests/web/book.e2e.mjs` | Thứ tự menu Sách (4 thẻ đầu); bước mới cho Oxford Word Skills Basic |
| `web/src/book/ui.js` | Thẻ unit một trang ghi "Trang 21" thay vì "Trang 21–21" (sách này có nhiều unit một trang) |
| `docs/agent-hoc-tap/06-video-bai-giang.md` | Bảng `say`: động từ "close"; mục 9.4 trỏ sang file 09 |
| `docs/agent-hoc-tap/04-checklist.md` | P2-58 (xong), P2-59 (video Unit 8 trở đi) |
| `CLAUDE.md`, `docs/agent-hoc-tap/README.md` | Trỏ tới file 09 |
| `web/index.html`, `web/ielts-companion.html` | Bản dựng lại |

Không xóa file nào.

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `python3 web/build.py && git diff --stat` | Bản dựng khớp nguồn: Oxford Word Skills Basic 92 phiên, 7 video; IELTS Target 5.0 120 phiên, 48 video |
| `cd agents && python -m pytest -q` | 139 passed, 5 skipped. 5 test bỏ qua là video tiếng Nhật, cần `misaki[ja]`. Test mới: tên bước dùng trường của mục, tên bước có chỗ thay sai, gói sách thật hợp lệ và chạy lại ra y hệt, 7 video khớp `lessons.json`, mỗi video 7–10 phút không đếm ngược và có `qa` + `practice`, `phonemes` bắt "close" |
| `node --test "tests/web/*.test.mjs"` | 16 passed |
| `node tests/web/book.e2e.mjs` | 18/18 bước OK. Menu Sách: A1, A2, Oxford Word Skills Basic, IELTS Target 5.0. Thẻ sách: 92 phiên × 30 phút, 7 video. Unit 1–7 mỗi unit một nút video 7–10 phút. Thẻ unit một trang ghi "Trang 21". Phiên Unit 6 mở video `U06-language-words`, trang in 21 qua đoạn PDF 22 và nút Answer key tr. 206 |
| `python -m lesson_video check` / `phonemes` | 7 kịch bản hợp lệ; 1 ⚠ là báo nhầm ("close friends", tính từ), đã ghi chú trong kịch bản |

### Còn treo

- Video Oxford Word Skills Basic từ Unit 8 (P2-59), gợi ý module People ở file 09 mục 5.8.
- Các mục còn treo của đợt 25 (P2-57: luyện nói IELTS Unit 4 trở đi; đếm ngược ở Unit 1 của IELTS).

---

## Đợt 25 — 02/11/2026: 4 video luyện nói thêm Unit 3, bỏ đếm ngược ở "Đến lượt bạn" của Unit 3

Nhánh `claude/cool-archimedes-xalg78`. Đợt 24 đã đẩy lên `main` tại `f11b46d` trước khi làm đợt này; xong đợt này cũng
đẩy thẳng lên `main` theo yêu cầu người học.

### Yêu cầu

1. Commit và đẩy đợt 24 lên `main`.
2. Unit 3: bỏ đếm ngược ở các cảnh "Đến lượt bạn" (như Unit 2), thêm 4 video luyện nói theo khuôn Unit 1–2.
3. Xong thì commit và đẩy lên `main`.

### Đã làm

**4 video luyện nói thêm Unit 3** (30:32, 23 chương), viết theo khuôn file 06 mục 9. Có 62 cặp hỏi qua lại;
thi thử Phần 1 có 15 câu, Phần 3 có 16 câu; 5 bài nói mẫu Phần 2 (116–134 từ). Tom và Emma thay nhau làm giám khảo.
Câu trả lời mẫu dùng ngữ pháp, từ vựng Unit 3: tên nghề, work as / for / in / with, would / could, tính từ tả công việc,
cụm hai từ (past experience, personal qualities, computer literate). Hồ sơ nhân vật thêm phần công việc, ghi ở đầu
`U03-speaking-practice.yaml` và file 06 mục 9.4.

| Video | Hỏi qua lại | Thi thử |
|---|---|---|
| `U03-speaking-practice` Speaking practice 1 (8:45, 6 chương) | Việc làm thêm (8 cặp), công việc mơ ước (8) | Emma giám khảo, Tom thí sinh: Phần 1 (8 câu), Phần 2 "a part-time job you have or had" (Tom phục vụ quán cà phê), Phần 3 (4 câu) |
| `U03-speaking-practice-2` Speaking practice 2 (8:11, 6 chương) | Đồng nghiệp và sếp (8), xin việc và phỏng vấn (8) | Đổi vai, Tom giám khảo, Emma thí sinh: Phần 1 (7 câu), Phần 2 "a person you know who has an interesting job" (anh trai Jack, kỹ sư âm thanh), Phần 3 (4 câu) |
| `U03-speaking-practice-3` Speaking practice 3 (7:20, 6 chương) | Giờ làm và đi làm (8), làm việc ở nhà (8) | Cùng thẻ đề Phần 2 "a job you would like to do in the future": Tom (trưởng phòng marketing), Emma (trường ngoại ngữ ở quê); Phần 3 hỏi hai chiều (2 + 2) |
| `U03-speaking-practice-4` Speaking practice 4 (6:16, 5 chương) | Kỹ năng và phẩm chất (8), nghề nghiệp ở Việt Nam và ở Anh (6) | Phần 2 "a job interview that you had" (Tom, phỏng vấn thực tập), Phần 3 hỏi hai chiều (2 + 2) |

**Bỏ đếm ngược ở 3 cảnh "Đến lượt bạn" của Unit 3.** Đây là các lượt nói dài, trước đây chờ 30–60 giây. Nay Emma nói
rõ cần chuẩn bị và nói bao lâu rồi nhắc tạm dừng video; slide hiện cả danh sách việc cần làm. Đã dựng lại 3 video:

| Video | Cảnh | Trước → sau |
|---|---|---|
| `U03-speaking-1` | Speaking 1B · chọn ảnh, nói về ảnh (2 × 30 giây) | 7:22 → 6:29 |
| `U03-speaking-2` | Speaking 2C · thẻ A: chuẩn bị 1 phút, nói 2 phút (2 × 60 giây) | 7:26 → 5:35 |
| `U03-consolidation` | Speaking E · "What is the best job in the world?" (60 giây) | 5:40 → 4:43 |

Lúc dựng lại, sửa cho khớp hồ sơ nhân vật (hai video này làm ở đợt 12, trước khi có hồ sơ):
- `U03-speaking-2` bài A: bố Tom làm cho công ty cà phê, mẹ có cửa hàng hoa, chị là y tá ở Hà Nội. Trước đó là kỹ sư,
  y tá, nhân viên ngân hàng.
- `U03-speaking-1` bài 1D: Tom là sinh viên kinh doanh, muốn làm trưởng phòng marketing cho công ty cà phê. Trước đó là
  kỹ sư, ngành năng lượng.

Các câu Tom mơ làm kiến trúc sư và có chú là phi công thì giữ, rồi đưa vào hồ sơ.

Các khoảng chờ khác của Unit 3 giữ nguyên: nghe – chép tên nghề, nghe – viết trọng âm, và "Pause the video and …" một
lần cho mỗi bài tập.

Soát cách đọc:
- "I read everything on the website" (quá khứ) → `red`.
- "so much of our lives": Kokoro đọc đúng /laɪvz/ (danh từ). Lệnh `phonemes` đánh ⚠ nhầm; đã ghi chú trong kịch bản để
  không ai "sửa" thành `livz`.
- Khoa → `Kwah`.
- Các câu có "use", "live", "read", "IT", "CV" khác đã phiên âm và đều đúng, không cần `say`.
- Ghi chú bài nói không dùng "✓": phông không có glyph này.

Dựng từng video một: 7 video mất 53 phút (23:55–00:48).

### File thêm

| File | Vai trò |
|---|---|
| `books/ielts_target_5_0/lessons/U03-speaking-practice.yaml`, `-2`, `-3`, `-4` (+ `.mp4`) | Kịch bản và video luyện nói thêm Unit 3 |

### File sửa

| File | Thay đổi |
|---|---|
| `books/ielts_target_5_0/lessons/U03-speaking-1.yaml`, `U03-speaking-2.yaml`, `U03-consolidation.yaml` (+ `.mp4`) | Bỏ `wait` ở 3 cảnh `practice`, lời nhắc tạm dừng, `heading_vi` mới; sửa câu trả lời của Tom cho khớp hồ sơ; dựng lại |
| `books/ielts_target_5_0/lessons/lessons.json` | 4 mục mới, 3 mục cập nhật thời lượng / chương |
| `agents/tests/test_lesson_video.py` | Hồi quy mở rộng: cảnh `practice` của Unit 2–3 không đếm ngược; Unit 1–3 mỗi unit có 4 video luyện nói không có khoảng lặng chờ |
| `tests/web/book-core.test.mjs`, `tests/web/book.e2e.mjs` | Unit 3: 15 video; nhóm Speaking & Vocabulary có 6 video đúng thứ tự; nút "Speaking practice 4" mở phiên Speaking & Vocabulary |
| `docs/agent-hoc-tap/06-video-bai-giang.md` | Bảng độ phủ và kết luận Unit 3; 5 dòng lịch sử; `practice` của Unit 3; cách đọc ("read" quá khứ, "lives" danh từ); mục 9: hồ sơ nhân vật (công việc), chủ đề và thẻ đề Unit 3, gợi ý Unit 4–5 |
| `docs/agent-hoc-tap/04-checklist.md` | P2-56 (xong), P2-57 (luyện nói Unit 4 trở đi); dòng đợt 25 ở P2-33 |
| `CLAUDE.md`, `web/README.md`, `docs/agent-hoc-tap/README.md` | "Unit 1–3 đã có" |
| `web/index.html`, `web/ielts-companion.html` | Bản dựng lại |

Không xóa file nào.

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `cd agents && python -m pytest -q` | 134 passed, 5 skipped. Hồi quy mở rộng: cảnh `practice` của Unit 2–3 không đếm ngược, Unit 1–3 có 4 video luyện nói. 48 kịch bản IELTS khớp `lessons.json`. 5 test bỏ qua là video tiếng Nhật, cần `misaki[ja]` |
| `node --test "tests/web/*.test.mjs"` | 16 passed. Nhóm Speaking & Vocabulary của Unit 3 có 6 video đúng thứ tự |
| `node tests/web/book.e2e.mjs` | 17/17 bước OK. Thẻ Unit 3 có 15 video: Speaking 1, 2 rồi Speaking practice 1–4. Nút "Speaking practice 4" mở phiên Speaking & Vocabulary có 6 video đúng thứ tự, có nút chương |
| `python -m lesson_video check` / `phonemes` | 15 kịch bản Unit 3 hợp lệ; 1 ⚠ là báo nhầm ("our lives", danh từ) |

### Còn treo

- Video luyện nói thêm cho Unit 4 trở đi (P2-57), theo file 06 mục 9.
- Unit 1 (Speaking 1, Speaking 2, Consolidation) vẫn đếm ngược ở cảnh "Đến lượt bạn"; đổi nếu người học muốn.
- Unit 4 trở đi (kế hoạch ở file 06 mục 8).

---

## Đợt 24 — 01/11/2026: 4 video luyện nói thêm Unit 2, bỏ đếm ngược ở "Đến lượt bạn"

Nhánh `claude/cool-archimedes-xalg78` từ `main` tại `b642910`.

### Yêu cầu

1. Rà video bài giảng của IELTS Target 5.0: đã có bao nhiêu video. Trước đợt này có 40 video: Unit 1 có 17 (13 theo
   trang sách + 4 luyện nói thêm), Unit 2 có 12, Unit 3 có 11.
2. Unit 2 chưa có video luyện nói thêm như Unit 1 → thêm theo đúng khuôn Unit 1. Ghi lại cách đã làm để các unit sau
   làm tiếp.
3. Phần "Your turn" của Unit 2 bắt chờ đếm ngược lâu (5–15 giây mỗi câu) → bỏ đếm ngược. Chỉ cần nhắc người học tự
   tạm dừng video và trả lời, rồi Emma đọc hết các câu hỏi.
4. Gợi ý sách từ vựng cho IELTS General Training ở trình độ này (trả lời trong hội thoại, không ghi vào repo).

### Đã làm

**4 video luyện nói thêm Unit 2** (31:04, 23 chương). Có 62 cặp hỏi qua lại; thi thử Phần 1 có 15 câu,
Phần 3 có 16 câu; 5 bài nói mẫu Phần 2 (122–132 từ). Tom và Emma thay nhau làm giám khảo. Câu trả lời mẫu tự viết bằng
ngữ pháp, từ vựng Unit 2 (quá khứ đơn, had to, really enjoyed / keen on / preferred… to…, câu trả lời = trả lời + lý do
+ chi tiết). Nhiều chi tiết nối với bài trong sách: học lái xe ở Anh (Reading 1), khóa nhiếp ảnh (Listening 2), A
level (Exam practice Reading). Thông tin nhân vật giữ khớp với các video Unit 1 và với câu trả lời của Tom trong
`U02-speaking-1`; ghi ở đầu `U02-speaking-practice.yaml` và file 06 mục 9.4.

| Video | Hỏi qua lại | Thi thử |
|---|---|---|
| `U02-speaking-practice` Speaking practice 1 (8:43, 6 chương) | Thời đi học (8 cặp), môn học và thầy cô (8) | Emma giám khảo, Tom thí sinh: Phần 1 (8 câu), Phần 2 "a teacher who helped you a lot" (thẻ đề, ghi chú, bài nói về thầy Nam dạy Hóa), Phần 3 (4 câu) |
| `U02-speaking-practice-2` Speaking practice 2 (8:19, 6 chương) | Học ngoại ngữ (8), kỹ năng mới: lái xe, xe máy, bơi, nấu ăn (8) | Đổi vai, Tom giám khảo, Emma thí sinh: Phần 1 (7 câu), Phần 2 "a useful skill that you learned" (Emma học lái xe năm 17 tuổi, trượt lần đầu), Phần 3 (4 câu) |
| `U02-speaking-practice-3` Speaking practice 3 (7:39, 6 chương) | Thi cử (8), cách học và trí nhớ (8) | Cùng thẻ đề Phần 2 "an important exam that you took": Tom kể kỳ thi đại học, Emma kể A level; Phần 3 hỏi hai chiều (2 + 2) |
| `U02-speaking-practice-4` Speaking practice 4 (6:22, 5 chương) | Đại học và khóa học (8), học với công nghệ (6) | Phần 2 "a course that you would like to take in the future" (Tom, khóa nấu ăn), Phần 3 hỏi hai chiều (2 + 2) |

**Bỏ đếm ngược ở 7 cảnh "Đến lượt bạn" của Unit 2.** Trước đây mỗi câu chờ 5–15 giây, tới 50 giây một cảnh. Nay Emma
nói "Pause the video, and answer these questions out loud" rồi đọc hết các câu hỏi: mỗi câu cách 0,5 giây, câu cuối
giữ thêm 1,5 giây. Slide hiện cả danh sách câu kèm gợi ý nên tạm dừng lúc nào cũng thấy đủ câu hỏi. Listening 1K, 1M
vẫn để Tom đọc mẫu ngay sau mỗi câu, người học tự tạm dừng trước khi nghe Tom. Đã dựng lại 5 video:

| Video | Cảnh | Trước → sau |
|---|---|---|
| `U02-speaking-1` | Your turn · Talk about your school days (5 câu × 10 giây) | 8:48 → 8:03 |
| `U02-speaking-2` | Speaking 2B · Your turn (3 × 12 giây); Your turn · Talk about the subjects you studied (3 × 15 giây) | 8:02 → 6:53 |
| `U02-consolidation` | Speaking D · Your turn (5 × 10 giây) | 6:19 → 5:34 |
| `U02-reading-1` | Reading 1B · Talk with a partner (4 × 8 giây) | 5:40 → 5:13 |
| `U02-listening-2` | Listening 1K (4 × 5 giây), 1M (5 × 6 giây) | 8:35 → 7:54 |

Lúc dựng lại, lệnh `phonemes` bắt 8 câu có động từ "use" bị đọc thành /juːs/, đã sửa bằng `say: yooz`. Các khoảng chờ
"Pause the video and …" một lần cho mỗi bài tập (6–15 giây) giữ nguyên.

Soát cách đọc 4 kịch bản mới:
- "the teacher just read from the book" (quá khứ) → `red`;
- "We have to read long articles" → `reed`;
- "use a smartphone" và các câu "use" khác: phiên âm từng câu, chỉ viết `say` ở câu Kokoro đọc sai ("Should children
  use computers" → `yooz`);
- Mr Nam → `Mister Nahm`; A levels, two As → `eigh levels`, `two eighs`; band 5.5 → `five point five`; six a.m. →
  `six in the morning`.

Máy dựng mới chưa có Kokoro, nên cài từ npm: `kokoro-q8-shards@1.0.0` (sha256 khớp bản Hugging Face) và giọng của
`kokoro-js@1.2.1`, với `kokoro-onnx` 0.6.1. Dựng từng video một: 9 video mất 1 giờ 12 phút (08:30–09:42).

### Công cụ `lesson_video`

| Thêm / sửa | Cách làm |
|---|---|
| `Scene.self_paced` | Cảnh `practice` không có dòng `wait` / `echo` thì người học tự tạm dừng. Kịch bản cũ có `wait` vẫn đếm ngược như trước |
| Slide `practice` tự tạm dừng | Dải "Pause the video and answer out loud · Tạm dừng video, trả lời thành tiếng" (biểu tượng ⏸ vẽ bằng hai thanh vì phông thiếu glyph); cả danh sách câu hỏi, mỗi câu kèm "Gợi ý:"; câu đang đọc nền hồng viền đỏ |

### File thêm

| File | Vai trò |
|---|---|
| `books/ielts_target_5_0/lessons/U02-speaking-practice.yaml`, `-2`, `-3`, `-4` (+ `.mp4`) | Kịch bản và video luyện nói thêm Unit 2 |

### File sửa

| File | Thay đổi |
|---|---|
| `agents/lesson_video/script.py` | `Scene.self_paced`; chú thích kiểu cảnh `practice` |
| `agents/lesson_video/slides.py` | `_practice_list`: slide "Đến lượt bạn" không đếm ngược |
| `agents/tests/test_lesson_video.py` | +2 test: cảnh `practice` tự tạm dừng (không khung đếm ngược, `pause` giữ khung lâu hơn, tô đúng hàng); hồi quy trên sách thật: cảnh `practice` của Unit 2 không đếm ngược, Unit 1–2 mỗi unit có 4 video luyện nói không có khoảng lặng chờ |
| `books/ielts_target_5_0/lessons/U02-speaking-1.yaml`, `U02-speaking-2.yaml`, `U02-consolidation.yaml`, `U02-reading-1.yaml`, `U02-listening-2.yaml` (+ `.mp4`) | Bỏ `wait` ở 7 cảnh `practice`, lời nhắc tạm dừng, `heading_vi` mới, `say: yooz` cho 8 câu; dựng lại |
| `books/ielts_target_5_0/lessons/lessons.json` | 4 mục mới, 5 mục cập nhật thời lượng / chương |
| `tests/web/book-core.test.mjs`, `tests/web/book.e2e.mjs` | Unit 2: 16 video; nhóm Speaking & Vocabulary xếp Speaking 1, 2 rồi Speaking practice 1–4; nút "Speaking practice 1" mở phiên Speaking & Vocabulary có 6 video đúng thứ tự |
| `docs/agent-hoc-tap/06-video-bai-giang.md` | Bảng độ phủ Unit 2, kết luận đợt 24; 5 dòng lịch sử; `practice` không đếm ngược; cách đọc mới; lỗi đã gặp (đếm ngược, cài Kokoro trên máy mới); **mục 9 mới**: khuôn 4 video luyện nói, quy ước viết, hồ sơ nhân vật, chủ đề và thẻ đề đã dùng, gợi ý Unit 3–4, các bước; "Kiểm tra trước khi commit" thành mục 10 |
| `docs/agent-hoc-tap/04-checklist.md` | P2-55 (xong), P2-56 (luyện nói Unit 3 trở đi); dòng đợt 24 ở P2-33 |
| `CLAUDE.md`, `agents/README.md`, `web/README.md`, `docs/agent-hoc-tap/README.md` | Trỏ tới mục 9 file 06; `practice` không có `wait` thì người học tự tạm dừng |
| `web/index.html`, `web/ielts-companion.html` | Bản dựng lại |

Không xóa file nào.

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `cd agents && python -m pytest -q` | 134 passed, 5 skipped. Thêm 2 test: cảnh `practice` tự tạm dừng; hồi quy "Unit 2 không đếm ngược, Unit 1–2 có 4 video luyện nói". Hồi quy 44 kịch bản IELTS khớp `lessons.json`. 5 test bỏ qua là video tiếng Nhật, cần `misaki[ja]`, không liên quan |
| `node --test "tests/web/*.test.mjs"` | 16 passed. Nhóm Speaking & Vocabulary của Unit 2 có 6 video đúng thứ tự |
| `node tests/web/book.e2e.mjs` | 17/17 bước OK. Thẻ Unit 2 có 16 video: Speaking 1, 2 rồi Speaking practice 1–4. Nút "Speaking practice 1" mở phiên Speaking & Vocabulary có 6 video đúng thứ tự, có nút chương |
| `python -m lesson_video check` / `phonemes` | 9 kịch bản Unit 2 hợp lệ; 0 câu có ⚠ |
| Khung hình trích từ MP4, `silencedetect` | Cảnh "Đến lượt bạn" của `U02-speaking-1` hiện danh sách câu, tô đúng câu Emma đang đọc. Trong 30 giây sau mốc chương không còn khoảng lặng nào dài hơn 3 giây (trước đây có 5 lần chờ 10 giây) |

### Còn treo

- Video luyện nói thêm cho Unit 3 trở đi (P2-56), theo file 06 mục 9.
- Unit 1 (Speaking 1, Speaking 2, Consolidation) và Unit 3 (lượt nói 1–2 phút) vẫn đếm ngược ở cảnh "Đến lượt bạn";
  đổi nếu người học muốn.
- Unit 4 trở đi (kế hoạch ở file 06 mục 8).

---

## Đợt 23 — 27/10/2026: GENKI Unit 0 làm lại — 19 video ngắn, chữ sáng theo chỗ đang đọc

Nhánh `claude/nifty-darwin-23vvae`, đẩy lên `main`. Người học góp ý về năm video Unit 0 của đợt 17:
- chữ trên màn hình không khớp lời Emma;
- giọng Nhật đọc mà không có lời dịch tiếng Anh, tiếng Việt;
- học quá nhanh, cần chia nhỏ hơn;
- cả đoạn hiện một lúc nên không biết giọng Nhật đang đọc tới đâu;
- tất cả cần chậm hơn một nhịp, và cần nói bài học để làm gì.

**Công cụ dựng video (`agents/lesson_video/`)**
- `jpcard.py`: tầng 2–3 hiện đúng câu đang nói — Emma: "EMMA SAYS" + lời của cô, "DỊCH LỜI EMMA" + `vi`; câu tiếng
  Nhật, file nghe: "ENGLISH" + `en`, "TIẾNG VIỆT" + `vi`; đếm ngược: "YOUR TURN" + `note`. Dòng thiếu thì hiện `en` /
  `vi` của thẻ như cũ. Tô sáng: chữ đang đọc nền cam nhạt gạch chân cam, chữ vừa đọc nền xanh nhạt, romaji sáng theo.
  Đếm ngược có nhãn cam và vòng số ở góc thẻ. Chữ Nhật trên thẻ tới 60 px (thẻ một hàng chữ cái nhìn rõ nét).
- `timeline.py`: khung hình mang `en`, `hl`, `done`. Câu tiếng Nhật có `step` đọc từng phần (mỗi phần một khung, nghỉ
  `step` giây); dòng `track` có `step` tách file nghe theo khoảng lặng (`speech_spans`, `track_spans`), mỗi đoạn một
  chữ, chữ sáng trước tiếng 0.15 giây, chỗ nghỉ giãn ra ≥ `step`. `echo` sau câu đọc từng phần tính cả chỗ nghỉ.
- `script.py`: dòng thoại có `en`, `hl` (số, danh sách, `all`), `step`; bài có `step`. `reading_plan` (dùng chung cho
  `check` và lúc dựng) quyết định chữ nào sáng và câu đọc thành mấy phần. Cảnh `jp` nay có `wait` / `echo`. `check` so
  từng phần của câu đọc từng phần với đúng chữ của nó, báo số phần khác số chữ được tô, và số đoạn có tiếng của file
  nghe khác số chữ được tô.
- `ja.py`: `card_tokens`, `romaji_tokens`, `split_parts`, `as_said`; âm ghép đọc riêng (みょ, りょ, ぎょ… — misaki đọc
  tách thành hai âm ở mọi cách viết) đưa thẳng âm vị cho Kokoro; `check_line` báo chữ cái hay âm ghép đọc riêng bị đọc
  sai (へ → "e" như trợ từ).

**19 video mới** (`books/Genki/lessons/U00-01-start` … `U00-19-numbers-2`, 19 video, 1:10:43, thay `U00-hiragana-1`,
`U00-hiragana-2`, `U00-katakana`, `U00-greetings`, `U00-numbers`: xóa kịch bản rồi `prune` bỏ khỏi `lessons.json` và
xóa `.mp4`)
- Start here: Unit 0 học gì, để làm gì (đọc được bài 1, chào hỏi và số dùng ngay ở bài 1), thứ tự video, cách xem.
- Hiragana 1–9: ba loại chữ và nguyên âm; hàng か さ, た な, は ま, や ら わ ん (mỗi chữ Yuki đọc riêng, người học nhắc
  lại, rồi cả hàng có YOUR TURN; cả bảng với JWS-01); luyện tập (chữ dễ nhầm, chữ viết tay, nghe – viết); ゛゜ (JWS-02);
  âm ghép (JWS-03); っ, trường âm, nhịp, cao độ (JWS-04…08).
- Katakana 1–4: hàng ア–ホ; hàng マ–ン, cả bảng, chữ dễ nhầm (JWS-09); dấu, âm ghép, ー (JWS-10…12); âm ngoại lai
  (JWS-13), từ mượn, tên tiếng Việt, làm quen chữ Hán.
- Greetings 1–3: mỗi câu chào Emma nói tình huống → Yuki / Takeshi → lượt bạn → audio gốc K00-01 cắt đúng câu đó;
  video 3 là luyện tập: 10 tình huống đố, tự giới thiệu.
- Numbers 1–2: 0–20 từng số, cách đọc thứ hai; hàng chục, 100; audio K00-02 tô từng số; bài A, B, C; nghe – viết.
- Mỗi video mở đầu bằng "In this video" (học gì, để làm gì). Câu nào cũng có lời dịch. Nhịp: Emma 0.9, Yuki / Takeshi
  0.78, nghỉ 0.8 giây giữa hai câu, 1.5 giây giữa hai cảnh, 0.9 giây giữa hai chữ (audio sách 1.2 giây).

**Sửa khác**
- `books/Genki/book.yaml`: tóm tắt sách và ghi chú hai phiên Unit 0 nói 19 video; chạy lại agent nhập sách
  (`book.json`).
- Tài liệu: file 07 mục 4.1 (bảng 19 video), 4.2 (lời dịch từng dòng, tô sáng, `step`, `wait` / `echo` trong cảnh
  `jp`, video Unit 0 2,5–5 phút), 4.3 (tầng 2–3 theo câu, tô sáng, đọc từng chữ, âm vị âm ghép), 4.4 (lỗi đã gặp), 4.6
  (mốc thời gian audio JWS / K00 lấy bằng ASR); `agents/README.md`; checklist P2-54.
- Test (`agents/tests/test_japanese_video.py`): chữ của thẻ, romaji, các phần của câu; `reading_plan`; đọc từng chữ
  (khung, chỗ nghỉ, `echo`); tầng 2–3 theo câu; vẽ tô sáng và đếm ngược; tách file nghe theo khoảng lặng (wav giả ba
  tiếng bíp) và báo lệch số đoạn; kiểm cách đọc từng phần (へ); âm vị âm ghép. E2E: thẻ GENKI có 37 video, Unit 0 có 19
  nút video theo thứ tự (Start, Hiragana × 9, Katakana × 4, Greetings × 3, Numbers × 2), mỗi video 2–5 phút.

## Đợt 22 — 26/10/2026: Video Giai đoạn 0 — Unit 3 (4 video)

Nhánh `claude/nifty-darwin-23vvae`, đẩy lên `main`. Làm theo sổ tay ở file 08 mục 6. Xong đợt này là đủ phần đã hẹn:
Intro và Unit 1–3 (15 video).

**Bốn video Unit 3 · Your time** (27:44, mỗi video gắn vào một phiên của unit)
- `U03-lesson-1` — Reading · Happiness is …: free time, pronouns, don't / doesn't (6:23): tám bài đăng "Happiness
  is …" đọc từng câu (hai cảnh, mỗi cảnh bốn bài cho chữ đủ to); đại từ chủ ngữ và tân ngữ; hoạt động lúc rảnh (1.31,
  mười hai cụm); sáu câu mẫu "Happiness is …" của Mai; don't / doesn't (1.32, bảy câu; bài 2a); Moira và Sam làm gì lúc
  rảnh (Tom và Mai kể lại vì thiếu 1.33); Your turn; lỗi hay gặp.
- `U03-lesson-2` — Listening · Do you like New Year? always / often, do / does questions (8:40): Min và Paul nói về
  năm mới (1.34, phát nguyên hai bài), bài 3a (phát lại sáu câu), 's và s', trạng từ tần suất (phát lại bốn câu), trọng
  âm (1.35, chín từ), Tết của Mai, câu hỏi với do / does (câu hỏi phát từ 1.34 vì thiếu 1.36), sắp xếp câu hỏi (1.37,
  tám câu), Your turn, lỗi hay gặp.
- `U03-target` — Speaking · Invite someone out (5:06): Rocio và Léon mời bạn (1.38), Task vocabulary (phát lại sáu
  câu của 1.38), hỏi trước – mời – trả lời, nói điều mình thích và không thích, chuẩn bị ba lời mời, hội thoại mẫu Mai
  mời Tom, Your turn, lỗi hay gặp.
- `U03-explore` — Explore Speaking · go, conversation topics, phone messages (7:35): Keyword go (bài 1a, bảng bốn
  cách dùng, bài 2a), Across cultures (Ruth kể lại vì thiếu 1.39; Amina 1.40), ở Việt Nam thì sao, Rocio gọi tìm
  Blake (1.41) và tờ ghi tin nhắn, sáu câu điện thoại (1.42), Your turn ghi tin nhắn theo thẻ vai bài 5a.

**Track thiếu của Unit 3** (CD1 thiếu 1.33, 1.36, 1.39): 1.36 thay bằng câu hỏi có sẵn trong 1.34; 1.33 và 1.39 không
có ở track nào, nên nhân vật kể lại theo đáp án Teacher's Book và màn hình ghi rõ không có audio (sổ tay mục 6.5).

### File thêm

| File | Vai trò |
|---|---|
| `books/book_english_unlimited_a2_elemetary/lessons/U03-*.yaml`, `U03-*.mp4` | Kịch bản và video Unit 3 |

### File sửa

| File | Thay đổi |
|---|---|
| `books/book_english_unlimited_a2_elemetary/lessons/lessons.json` | Thêm bốn video Unit 3 (do lệnh `build` ghi) |
| `docs/agent-hoc-tap/08-giai-doan-0-a1-a2.md` | Mục 6.8 (độ phủ Unit 3), mục 5 (việc tiếp theo) |
| `docs/agent-hoc-tap/04-checklist.md` (P2-53) | Đợt 22 |
| `tests/web/book.e2e.mjs` | Thẻ A2 có 15 video; Unit 3: nút video theo thứ tự phiên (Reading, Listening, Speaking, Explore) |
| `web/index.html`, `web/ielts-companion.html` | Bản dựng lại |

### Kiểm thử

- `python3 web/build.py && git diff --stat`: bản dựng khớp nguồn; A2 79 phiên, 15 video.
- `cd agents && python -m pytest -q`: 127 test qua (hồi quy "video A2 khớp `lessons.json`" chạy trên 15 video).
- `node --test "tests/web/*.test.mjs"`: 16 test qua.
- `node tests/web/book.e2e.mjs`: E2E OK; Intro, Unit 1–3 có nút video theo thứ tự phiên, dài 5–10 phút.
- `python -m lesson_video phonemes` trên bốn kịch bản Unit 3: 0 câu có ⚠.
- Bốn video: H.264 1280×720 + AAC, có chương, độ lớn trung bình −17 dB.
- Giao diện ở khổ điện thoại: thẻ Unit 3 hiện "Video bài giảng · 4", mỗi video nằm dưới phiên của nó; phiên Bài 1 mở
  `U03-lesson-1.mp4`. Không có lỗi JS.

### Còn treo

- P2-53: Unit 4–14 chưa có video. Unit 4 dùng tiếp CD1 (đã chép lời tới 1.57); từ Unit 5 cần chép lời CD2, CD3 trước
  (`python -m lesson_video transcribe ../books/book_english_unlimited_a2_elemetary 2.1 2.57`).

---

## Đợt 21 — 26/10/2026: Video Giai đoạn 0 — Unit 2 (4 video)

Nhánh `claude/nifty-darwin-23vvae`, đẩy lên `main`. Làm theo sổ tay ở file 08 mục 6.

**Bốn video Unit 2 · Away from home** (27:51, mỗi video gắn vào một phiên của unit)
- `U02-lesson-1` — Listening · I miss my friends: offers, requests, a / an / some (8:17): tranh A–D trang 18 (lưới
  2×2), bốn người nhớ gì khi xa nhà (1.21, phát từng người), email của Scott, Carly và Scott gọi điện (1.22, phát
  nguyên bài), Scott vui vẻ mang gì; mời và nhờ (phát lại hai câu của 1.22), đáp lời mời và lời nhờ; a / an / some
  (1.23, mười cụm); trọng âm (1.24); tình huống nói mẫu của Tom và Mai; lỗi hay gặp.
- `U02-lesson-2` — Reading · Sofasurfing: present simple, interests and wants (6:50): trang Sofasurfing.com, hồ sơ
  của Melek và Fiona đọc từng câu, điểm chung của hai người; hiện tại đơn (1.25, tám câu), thêm s sau he / she / it;
  thư trả lời của Fiona (bài 5); sở thích và mong muốn; hồ sơ mẫu của Mai.
- `U02-target` — Speaking · Take care of a guest (6:06): thư của Akira, Koji tới nhà Erkan (1.26), Task vocabulary
  (phát lại năm cặp câu của 1.26), mẫu câu của chủ nhà và khách, hội thoại mẫu Mai làm chủ nhà ở Huế, Your turn hai
  vai, lỗi hay gặp.
- `U02-explore` — Explore Writing · in, an email to ask for something (6:37): Keyword in (nơi chốn, thời gian, ngôn
  ngữ; bài 2a), từ loại trong từ điển, ba email của Ju-Yung và Erkan, lời chào và lời kết thư, ba lời nhờ, viết hoa,
  email mẫu của Mai gửi Fiona, Your turn.

**Soát cách đọc thành lệnh** `python -m lesson_video phonemes <kịch bản>` (`agents/lesson_video/phonemes.py`)
- In phiên âm Kokoro (cùng bộ tách âm khi đọc) của các câu có tên riêng, chữ cái rời, số, từ đồng tự; đánh dấu ⚠ ba lỗi
  đã gặp: động từ `use` đọc /juːs/, `live(s)` đọc /laɪv/, `read` hiện tại đọc /rɛd/. Thay cho đoạn script tạm ở
  bước 4 của sổ tay.
- Lỗi `use` tìm ra ở đợt này: câu mệnh lệnh ("Use these phrases", "For the past, use was and were") và sau danh từ
  ("people use both", "nobody uses") bị đọc như danh từ. Sửa `say` (`yooz`, `yoozes`) ở 13 câu của 7 kịch bản; dựng
  lại `U00-personal-info`, `U01-target` (đã đẩy ở đợt 19, 20), `U02-explore`, `U02-lesson-1`. Video dựng lại chỉ đọc
  lại các câu đã sửa (bộ nhớ đệm giữ phần còn lại).

**Vướng và cách xử lý** (đã ghi vào sổ tay file 08 mục 6.5–6.7)
- Track 1.27 (nghe lại Task vocabulary) thiếu trong bộ CD1: năm cặp câu có sẵn trong 1.26, nên cắt từ đó.
- Kokoro đọc động từ `lives` / `live` thành /laɪvz/ sau danh từ và tên riêng: viết `say` là `livz` / `liv`. Lỗi tìm
  ra khi soát phiên âm, trước lúc dựng.
- Nhãn A–D của dải tranh bị cắt sang ô bên cạnh khi chia `grid: 4`: chọn `clip` bắt đầu trước nhãn tranh đầu.
- Máy khởi động lại khi đang dựng `U02-explore`: chạy lại hàng đợi, các câu đã đọc lấy từ bộ nhớ đệm.
- Commit làm trong một `git worktree` ở `origin/main` để hàng đợi dựng Unit 3 vẫn chạy.

### File thêm

| File | Vai trò |
|---|---|
| `books/book_english_unlimited_a2_elemetary/lessons/U02-*.yaml`, `U02-*.mp4` | Kịch bản và video Unit 2 |
| `agents/lesson_video/phonemes.py` | Lệnh `phonemes`: soát cách Kokoro đọc, cảnh báo lỗi đã gặp |

### File sửa

| File | Thay đổi |
|---|---|
| `books/book_english_unlimited_a2_elemetary/lessons/lessons.json` | Thêm bốn video Unit 2 (do lệnh `build` ghi) |
| `books/book_english_unlimited_a2_elemetary/lessons/U00-personal-info.*`, `U01-target.*` | `say` cho động từ `use`; dựng lại |
| `agents/lesson_video/cli.py`, `agents/tests/test_lesson_video.py` | Lệnh `phonemes`; test chọn câu cần soát và cảnh báo |
| `agents/README.md`, `CLAUDE.md` | Lệnh `phonemes` |
| `docs/agent-hoc-tap/08-giai-doan-0-a1-a2.md` | Mục 6.4 (bước 4 dùng lệnh `phonemes`), 6.5 (track thiếu, commit trong worktree), 6.6 (`use`), 6.8 (độ phủ Unit 2) |
| `docs/agent-hoc-tap/04-checklist.md` (P2-53) | Đợt 21 |
| `tests/web/book.e2e.mjs` | Thẻ A2 có 11 video; Intro, Unit 1, Unit 2: nút video theo thứ tự phiên, dài 5–10 phút |
| `web/index.html`, `web/ielts-companion.html` | Bản dựng lại |

### Kiểm thử

- `python3 web/build.py && git diff --stat`: bản dựng khớp nguồn; A2 79 phiên, 11 video.
- `cd agents && python -m pytest -q`: 127 test qua (thêm 1: chọn câu cần soát cách đọc và cảnh báo lỗi đã gặp; hồi quy
  "video A2 khớp `lessons.json`" chạy trên 11 video).
- `node --test "tests/web/*.test.mjs"`: 16 test qua.
- `node tests/web/book.e2e.mjs`: E2E OK; Intro, Unit 1, Unit 2 có nút video theo thứ tự phiên, dài 5–10 phút.
- `python -m lesson_video phonemes` trên cả 15 kịch bản A2 (kể cả Unit 3 chưa dựng): 0 câu có ⚠.
- Sáu video mới và dựng lại: H.264 1280×720 + AAC, có chương, độ lớn trung bình −17 dB.
- Giao diện ở khổ điện thoại: thẻ Unit 2 hiện "Video bài giảng · 4", mỗi video nằm dưới phiên của nó; phiên Bài 1 mở
  `U02-lesson-1.mp4`. Không có lỗi JS.

### Còn treo

- P2-53: Unit 3 (4 video) ở đợt sau; Unit 4–14 chưa làm.

---

## Đợt 20 — 26/10/2026: Video Giai đoạn 0 — Unit 1 (4 video)

Nhánh `claude/nifty-darwin-23vvae`, đẩy lên `main`. Làm theo sổ tay ở file 08 mục 6.

**Bốn video Unit 1 · People in your life** (26:33, mỗi video gắn vào một phiên của unit)
- `U01-lesson-1` — Listening · Nice to meet you: people you know, 's, am / is / are (6:59): từ chỉ người trong gia
  đình và người quen (phát từng từ của 1.8), ai là ai ở bữa tiệc của Rob (1.7), sở hữu 's, giới thiệu nhau (1.9),
  am / is / are (1.10, tám câu), câu hỏi với Are / Is (1.11), Your turn.
- `U01-lesson-2` — Reading · Life's work: jobs, was / were (6:12): bốn nghề (tranh trang 12), bài phỏng vấn Rob đọc
  từng câu, xếp các việc của Rob theo thời gian, tính từ tả công việc (từng cặp trái nghĩa của 1.12), was / were
  (1.13), việc đầu tiên của Sally (1.14), Your turn: việc đầu tiên, tốt nhất, tệ nhất.
- `U01-target` — Speaking · Talk about someone you know well (5:56): Michel nói về Roberto, Donna nói về Adam (1.15),
  Task vocabulary (1.16), chuẩn bị ghi chú, bài nói mẫu của Mai về bạn Lan, Your turn, lỗi hay gặp, viết hồ sơ ngắn
  (bài viết của Look again).
- `U01-explore` — Explore Speaking · OK, greetings, Sorry, can you say that again? (7:26): Keyword OK (tranh A–D trang
  15), chào hỏi ở các nước (sáu tranh, 1.17–1.18), ở Việt Nam thì sao, Maite và Krishnan (1.19), Sorry, which …?,
  hỏi lại để kiểm tra thông tin, Your turn.

**Sổ tay** (file 08 mục 6) thêm điều học được khi viết kịch bản Unit 2 trong lúc chờ dựng:
- Kokoro đọc `lives` / `live` (động từ) thành /laɪvz/, /laɪv/ sau danh từ, tên riêng ("My mother lives", "Erkan
  lives") và trong danh sách từ; viết `say` là `livz` / `liv`. Video đã dựng (Intro, Unit 1) không có chỗ nào bị.
- Ảnh dải tranh `grid` chia đều theo bề ngang nên nhãn A–D bị cắt sang ô bên cạnh: chọn `clip` bắt đầu trước nhãn.
- Cảnh `bullets` tự đánh số; cảnh `vocab` cần `focus` ở dòng đầu; Emma đọc to cả thư thì không khai `emma: teacher`.
- Nhiều lệnh dựng cùng chờ một khóa `flock` thì không chạy theo thứ tự gọi: dựng theo một danh sách id trong file.
- Bảng `say`: năm, ngày tháng, giờ, tên riêng Unit 2, chữ Việt trong câu tiếng Anh.

### File thêm

| File | Vai trò |
|---|---|
| `books/book_english_unlimited_a2_elemetary/lessons/U01-*.yaml`, `U01-*.mp4` | Kịch bản và video Unit 1 |

### File sửa

| File | Thay đổi |
|---|---|
| `books/book_english_unlimited_a2_elemetary/lessons/lessons.json` | Thêm bốn video Unit 1 (do lệnh `build` ghi) |
| `docs/agent-hoc-tap/08-giai-doan-0-a1-a2.md` | Mục 6.4, 6.6, 6.7 (điều mới học được), 6.8 (độ phủ Unit 1) |
| `docs/agent-hoc-tap/04-checklist.md` (P2-53) | Đợt 20 |
| `tests/web/book.e2e.mjs` | Thẻ A2 có 7 video; Unit 1 có bốn nút video 5–10 phút theo thứ tự phiên |
| `web/index.html`, `web/ielts-companion.html` | Bản dựng lại |

### Kiểm thử

- `python3 web/build.py && git diff --stat`: bản dựng khớp nguồn; A2 79 phiên, 7 video.
- `cd agents && python -m pytest -q`: 126 test qua (hồi quy "video A2 khớp `lessons.json`" chạy trên 7 video).
- `node --test "tests/web/*.test.mjs"`: 16 test qua.
- `node tests/web/book.e2e.mjs`: E2E OK; Unit 1 có bốn nút video Listening, Reading, Speaking, Explore, dài 5–10 phút.
- Bốn video: H.264 1280×720 + AAC, có chương, độ lớn trung bình −17 dB như các video trước.
- Giao diện ở khổ điện thoại: thẻ Unit 1 hiện "Video bài giảng · 4", mỗi video nằm dưới phiên của nó; phiên Bài 1 mở
  `U01-lesson-1.mp4`. Không có lỗi JS.

### Còn treo

- P2-53: Unit 2 và Unit 3 (mỗi unit 4 video), làm tiếp ở các đợt sau.

---

## Đợt 19 — 26/10/2026: Video Giai đoạn 0 — Intro (3 video) và sổ tay làm video từng unit

Nhánh `claude/nifty-darwin-23vvae`, đẩy lên `main`.

Người học: "bắt đầu luôn, xong unit nào commit push lên main unit đó; làm gì thì note lại để unit sau tham khảo". Video
làm như GENKI: giảng tiếng Anh, chữ tiếng Việt trên màn hình, phát audio gốc của sách, mỗi video 5–10 phút; Speaking
và Writing trước, Listening và Reading sau. Đợt này là Intro; Unit 1, 2, 3 mỗi unit một đợt, một commit.

**Ba video Intro** (19:24, giảng: Emma; Tom và Mai làm mẫu)
- `U00-introductions` — Speaking · Introduce yourself (5:51, phiên `U00-intro-1`): nghe sáu người tự giới thiệu (1.1,
  phát từng người), tên nước và ngôn ngữ (từng từ của 1.2), mẫu câu, Mai và Tom giới thiệu, Your turn.
- `U00-letters-numbers` — Listening · Letters, numbers and addresses (7:14, phiên `U00-intro-1`): điền phiếu theo 1.3
  (bảy đoạn), bảng chữ cái theo nhóm âm, đánh vần tên, số nhà, mã bưu chính và số điện thoại (1.4), email và trang web,
  nghe địa chỉ đoán nước (1.5).
- `U00-personal-info` — Grammar · Personal information, my / your, can (6:18, phiên `U00-intro-2`): bài 6–8 trang 9,
  my / your / his / her, can / can't (nghe 1.6), Your turn, tự đánh giá.

**Chép lời bài nghe** (Coursebook bản quét không có phần Scripts)
- Lệnh mới `python -m lesson_video transcribe <sách> 1.1 1.57`: Parakeet TDT 0.6B v2 (int8) qua sherpa-onnx, chạy
  offline. Model tải từ GitHub releases của k2-fsa/sherpa-onnx vì Hugging Face bị chặn.
- Chia đoạn theo khoảng lặng (ffmpeg `silencedetect`), ghi `work/transcripts/<track>.txt` và `.json` có mốc từng từ.
  `start` / `end` của dòng `track` lấy từ mốc này.
- Đã chép 52 track của CD1 (Intro–Unit 4 và Achievement test 1). Tên riêng hay sai, nên đối chiếu với trang sách và Teacher's Book.

**Công cụ video**
- Thanh đầu video ghi tên sách lấy từ `book.json`. Trước đây luôn là "IELTS Target 5.0".

**Sổ tay** (file 08 mục 6, để làm các unit sau): bộ bốn video mỗi unit, giọng, nguồn nội dung, quy trình, quy ước
kịch bản, bảng `say` riêng của sách, lỗi đã gặp, bảng độ phủ.

**Vướng và cách xử lý**
- Kokoro đọc "the sound ay" thành /aɪ/ và "a short e" thành /iː/: viết lại câu ("the same sound as day / ten").
- Kyoto, bows (cúi chào), tên Việt, chữ cái rời, số điện thoại: viết `say` (bảng 6.6).
- Bài đọc một dòng dài bị cắt ở thanh phụ đề: tách mỗi câu một dòng.
- Máy khởi động lại giữa lúc dựng: chạy lại lệnh, tiếng các câu đã đọc lấy từ bộ nhớ đệm.

**Sách A1 đã gỡ khỏi repo.** Người học xoá `books/book_english_unlimited_A1_Starter/` trên `main` (commit `7117894`).
Thẻ A1 trong tab Sách và các tài liệu nay ghi "repo chưa có sách này" thay cho "thư mục đã có Teacher's Book, 2 CD".

### File thêm

| File | Vai trò |
|---|---|
| `agents/lesson_video/transcribe.py` | Lệnh `transcribe`: chép lời audio của sách, có mốc từng từ |
| `books/book_english_unlimited_a2_elemetary/work/transcripts/*.txt`, `*.json` | Lời 52 track CD1 |
| `books/book_english_unlimited_a2_elemetary/lessons/U00-*.yaml`, `U00-*.mp4`, `lessons.json` | Kịch bản và video Intro |

### File sửa

| File | Thay đổi |
|---|---|
| `agents/lesson_video/cli.py`, `agents/pyproject.toml` (`.[asr]`) | Lệnh `transcribe` |
| `agents/lesson_video/slides.py` | Tên sách trên thanh đầu lấy từ `book.json` |
| `agents/tests/test_lesson_video.py` | Test tên sách, hàm thuần của `transcribe`; hồi quy video A2 khớp `lessons.json` |
| `docs/agent-hoc-tap/08-giai-doan-0-a1-a2.md` | Mục 6 (sổ tay video), mục 4 (A1 đã gỡ), bảng đầu |
| `docs/agent-hoc-tap/04-checklist.md` (P2-52, P2-53), `06-video-bai-giang.md`, `docs/agent-hoc-tap/README.md`, `agents/README.md`, `CLAUDE.md` | Lệnh `transcribe`, chỗ để sổ tay, A1 đã gỡ |
| `books/catalog.json`, `README.md`, `00-tong-quan-va-cam-ket.md` | Thẻ A1: repo chưa có sách này |
| `tests/web/book.e2e.mjs` | Bước Giai đoạn 0: thẻ A2 có 3 video; unit Intro có ba nút video 5–10 phút, nút Grammar mở phiên Intro 2 |
| `web/index.html`, `web/ielts-companion.html` | Bản dựng lại |

### Kiểm thử

- `python3 web/build.py && git diff --stat`: bản dựng khớp nguồn; A2 79 phiên, 3 video.
- `cd agents && python -m pytest -q`: 126 test qua (thêm 3: tên sách trên thanh đầu, hàm thuần của `transcribe`, hồi
  quy "video A2 khớp `lessons.json`").
- `node --test "tests/web/*.test.mjs"`: 16 test qua.
- `node tests/web/book.e2e.mjs`: E2E OK. Bước Giai đoạn 0 thêm: thẻ A2 có 3 video; unit Intro có ba nút video dài 5–10
  phút (Speaking, Listening, Grammar); nút Grammar mở phiên Intro 2 với `U00-personal-info.mp4`.
- Giao diện ở khổ điện thoại: unit Intro hiện "Video bài giảng · 3", chia theo hai phiên; phiên Intro 1 có hai video;
  thẻ A1 ghi repo chưa có sách. Không có lỗi JS.

### Còn treo

- P2-53: Unit 1–3 (mỗi unit 4 video), làm tiếp ở các đợt sau.
- P2-52: A1 Starter — repo chưa có sách.

---

## Đợt 18 — 26/10/2026: Giai đoạn 0 — English Unlimited A2 trong tab Sách

Nhánh `claude/nifty-darwin-23vvae`, đẩy lên `main`.

Người học (band 3.0) muốn có một cuốn cho người học khác bắt đầu từ con số 0 tới band 3.5 của IELTS GT. Đề xuất của
đợt trước là Giai đoạn 0 với English Unlimited A1 Starter và A2 Elementary, mốc ra là đề mẫu A2 Key. Người học đẩy
hai bộ sách lên `main` (`books/book_english_unlimited_A1_Starter/`, `books/book_english_unlimited_a2_elemetary/`).

**Hai bộ sách nhận được**

- **A2:** đủ để nhập:
  - Coursebook quét, hai phần, tới trang 121 cùng hai trang Activities;
  - Teacher's Book có lớp chữ;
  - 3 CD, 171 track; CD1 thiếu 5 file;
  - Teacher's Pack và wordlist.
- **A1:** Teacher's Book, 2 CD đủ, Teacher's Pack. Coursebook chỉ là **bản mẫu** 26 trang (mục lục, Unit 3, một phần
  Unit 9), chưa dựng được lộ trình. A1 thành thẻ "chưa nhập" và chờ sách đầy đủ.

**Lộ trình A2: 79 phiên, 16 tuần** (file 08 mục 2)
- Intro: 2 phiên.
- 14 unit × 5 phiên: Bài 1, Bài 2, Target activity, Explore (Speaking ở unit lẻ, Writing ở unit chẵn), Look again.
  Target activity và Explore là phiên lõi.
- Sau Unit 4, 9, 14 (theo Teacher's Book): một phiên ôn với bài nghe Achievement test và các trang Look again của
  chặng.
- 4 phiên đề mẫu A2 Key: đúng khoảng 70% mỗi phần thì sang Giai đoạn 1.
- Mỗi phiên mở đúng trang Coursebook, các track của phần đó, trang Teacher's Book có đáp án; bài nói cặp có thêm
  trang Activities.
- Hướng dẫn mỗi phiên bằng tiếng Việt, lấy theo mục lục sách.
- Thẻ A1 và A2 đứng trước IELTS Target 5.0 trong nhóm IELTS. Tuần của A2 đếm riêng; học xong thì đặt lại ngày bắt
  đầu lộ trình.

**Dò trang và track** (file 08 mục 3)
- **Trang quét trùng.** Part 1 có trang 49 quét hai lần, nên khai hai lần: `course-book` lệch 1, `course-book-u6` lệch
  2. Part 2 lệch −65.
- **Nhãn track.** Mỗi đĩa đánh số lại từ 1, nên `Track No07.mp3` ở CD1 là bài 1.7. Track 01 của mỗi đĩa gồm lời giới
  thiệu đĩa rồi tới bài X.1; đã nghe thử bằng nhận dạng giọng nói thô. Track cuối mỗi đĩa là bài nghe Achievement
  test.
- **Track thuộc trang nào.** Lớp chữ Coursebook chỉ cho 13/176 nhãn. Thay vào đó:
  - lọc vùng màu cam của nhãn audio, cắt từng nhãn rồi OCR;
  - soát bằng mắt khoảng 30 nhãn đọc sai;
  - đối chiếu với "play recording X.Y" dưới từng tiêu đề phần của Teacher's Book: khớp 171/171.

**Agent nhập sách** (`lessons-v1`)
- `files.<thư mục audio>.track: "1.{n}"`: id track lấy số cuối trong tên file. Thiếu thì hai đĩa trùng id "Track-No01"
  và `ingest` báo lỗi, chỉ đúng chỗ cần khai.
- Một PDF khai hai lần với `page_offset` khác nhau. Không cần sửa app: mỗi id có đoạn PDF riêng.
- Ghi chú bước dùng được mọi trường của mục. A2 dùng `{l1}`, `{l2}`, `{ta}`, `{ex}`, `{la}`: phần chung nằm ở bước
  mặc định, phần riêng nằm ở từng unit.
- `report.md` ghi "trang in = trang PDF + 65" khi độ lệch âm. Trước đó bảng in "− -65".

**Vướng và cách xử lý**
- Bước nghe của mốc A2 Key không có track, vì audio nằm trong đề tải về. Luật V4 bắt mọi bước id `listening` phải có
  track, nên bước này đặt id `listening-test`.
- Unit chẵn cần bước Explore Writing. Dùng anchor YAML (`explore-writing: &explore-writing`, `<<: *explore`) thay vì
  chép lại cả năm bước.
- E2E cũ bấm thẻ sách đầu tiên và mặc định đó là IELTS Target 5.0. Nay thẻ đầu là Giai đoạn 0, nên test tìm thẻ theo
  đúng tiêu đề.

### File thêm

| File | Vai trò |
|---|---|
| `books/book_english_unlimited_a2_elemetary/book.yaml` | Hồ sơ lộ trình A2: trang, track, trang Teacher's Book của 79 phiên |
| `books/book_english_unlimited_a2_elemetary/book.json`, `plan.json`, `report.md`, `work/scan.json`, `work/chunks.json` | Gói do `ingest` sinh |
| `books/book_english_unlimited_a2_elemetary/web/*.pdf` | 32 đoạn PDF (Coursebook theo unit, Teacher's Book theo unit, hai trang Activities), 130 MB |
| `docs/agent-hoc-tap/08-giai-doan-0-a1-a2.md` | Thiết kế Giai đoạn 0, cách dò trang và track, A1 đang chờ, kế hoạch video |

### File sửa

| File | Thay đổi |
|---|---|
| `agents/book_ingest/lessons.py` | `track: "1.{n}"` cho thư mục audio; ghi chú bước dùng mọi trường của mục; dấu của độ lệch âm trong báo cáo |
| `agents/tests/test_lessons_template.py` | Test nhãn track theo đĩa và PDF khai hai lần; định dạng `track` sai; hồi quy gói A2 thật |
| `books/catalog.json` | Thẻ A1 (chưa nhập) và A2 trước IELTS Target 5.0; ghi chú nhóm IELTS |
| `tests/web/book.e2e.mjs` | Thứ tự thẻ Giai đoạn 0; bước A2: 19 mục, 79 phiên, phiên Unit 6 mở trang in 50 qua đoạn `course-book-u6`, track 2.15–2.18 phát được |
| `README.md`, `00-tong-quan-va-cam-ket.md` (mục 7), `01-giai-doan-1-nen-tang.md`, `05-tai-lieu-mien-phi.md` (mục K) | Giai đoạn 0 trước tuần 1 |
| `docs/agent-hoc-tap/README.md`, `04-checklist.md` (P2-51, P2-52, P2-53), `agents/README.md`, `.claude/skills/book-ingest/SKILL.md`, `CLAUDE.md` | Giai đoạn 0, tùy chọn mới của `lessons-v1` |
| `web/index.html`, `web/ielts-companion.html` | Bản dựng lại |

### Kiểm thử

- `python3 web/build.py && git diff --stat`: bản dựng khớp nguồn; A2 79 phiên, GENKI 23 video, IELTS 40 video.
- `cd agents && python -m pytest -q`: 123 test qua (thêm 6), gồm hồi quy gói A2 và GENKI (chạy lại ra `book.json`, `plan.json`,
  `report.md` y hệt).
- `node --test "tests/web/*.test.mjs"`: 16 test qua.
- `node tests/web/book.e2e.mjs`: E2E OK, có bước Giai đoạn 0 mới.
- Giao diện ở khổ điện thoại:
  - Thẻ A1 hiện mờ, ghi rõ còn thiếu gì. Thẻ A2 hiện "Elementary · CEFR A1 → A2", 171 track, 79 phiên × 60 phút.
  - Phiên Unit 1 Bài 1 mở trang 10, track 1.7–1.11 phát được.
  - Unit 6 mở trang 50 (sau trang quét trùng), Unit 8 mở trang 66 (Part 2).
  - Activities mở trang 123, Teacher's Book mở trang 90.
  - Achievement test 1 có track 1.57 và bốn nút Look again; nút Unit 3 mở trang 33.
  - Không có lỗi JS.

### Còn treo

- P2-52: A1 Starter chờ Coursebook đầy đủ.
- P2-53: video bài giảng A2, làm Intro và Unit 1–3 trước. Coursebook thiếu phần Scripts, nên lời bài nghe phải chép
  lại từ audio.

---

## Đợt 17 — 26/10/2026: GENKI Unit 0, năm video để học không cần mở sách

Nhánh `claude/nifty-darwin-23vvae`, đẩy lên `main`.

Người học chưa biết gì tiếng Nhật hỏi có nên bắt đầu từ Unit 1 không. Câu trả lời là bắt đầu từ Unit 0 (trang 20–35).
Người học muốn có video cho Unit 0 "để học nhanh, không phải mở sách và audio gốc".

**Năm video**

| Phiên | Video | Dài |
|---|---|---|
| Hệ chữ Nhật & hiragana | Hiragana 1 · 46 chữ cơ bản | 6:22 |
| | Hiragana 2 · ゛゜, âm ghép, っ, trường âm | 6:59 |
| | Katakana · từ vay mượn, âm ngoại lai, làm quen chữ Hán | 7:54 |
| Chào hỏi & số đếm | Greetings · あいさつ | 7:02 |
| | Numbers · すうじ 0–100 | 5:52 |

5 video, 34:09, 21 MB. GENKI có 23 video.

- Mỗi video có đủ bảng chữ hoặc câu chào trên màn hình.
- Audio gốc của sách (JWS-01 … JWS-13, K00-01, K00-02) phát ngay trong video, trên thẻ có đúng bảng chữ đó. Nhãn track
  lấy từ trang sách.
- Mẹo phát âm viết cho người Việt: う gần "ư", え như "ê", っ là một nhịp ngắt, hàng chục đếm như tiếng Việt.
- Bài đố có đáp án: đọc từ, nghe – viết chữ cái và số, 10 tình huống chào hỏi, làm tính.
- Ghi chú hai phiên Unit 0 và lời giới thiệu sách nói video có gì. Workbook (W-JWS1, W00) vẫn là phần làm thêm nếu có sách.

**Công cụ**
- `jpcard`: `\n` trong `jp` / `romaji` là xuống dòng bắt buộc, nên bảng chữ hiện mỗi hàng một dòng, hai hoặc ba cột
  như sách. Trước đó cả bảng hiragana dồn trên ba dòng, các hàng cách nhau bằng `/`.

**Cách đọc tiếng Nhật** (lệnh `check` bắt được hết, chi tiết ở file 07 mục 4.4)
- は, へ đứng riêng bị đọc như trợ từ → `say` viết ハ, ヘ.
- Âm ghép đọc rời bị tách thành hai âm (みょ → mi-yo) → mẫu katakana "キャ。キュ。キョ、", mẫu duy nhất đúng cả 11 hàng.
- フィ đứng riêng thành "fu-i" → để audio gốc đọc các âm ngoại lai.

**Độ dài:** Hiragana 1 ước 5:10 và Numbers ước 4:51 khi viết xong. Thêm phần nghe – viết và phần chữ in khác chữ viết
tay trước khi dựng.

### File thêm

| File | Vai trò |
|---|---|
| `books/Genki/lessons/U00-hiragana-1.yaml`, `U00-hiragana-2.yaml`, `U00-katakana.yaml`, `U00-greetings.yaml`, `U00-numbers.yaml` + `.mp4` | 5 kịch bản và video |

### File sửa

| File | Thay đổi |
|---|---|
| `agents/lesson_video/jpcard.py` | `\n` là xuống dòng bắt buộc |
| `agents/lesson_video/script.py`, `agents/README.md` | Ghi chú `\n` trong thẻ `jp` |
| `agents/tests/test_japanese_video.py` | Test xuống dòng bắt buộc |
| `books/Genki/book.yaml`, `book.json` | Ghi chú hai phiên Unit 0, lời giới thiệu sách |
| `books/Genki/lessons/lessons.json` | Thêm 5 video |
| `books/catalog.json` | Ghi chú lộ trình N5 |
| `tests/web/book.e2e.mjs` | Thẻ GENKI có 23 video; Unit 0 có 5 video Hiragana, Hiragana, Katakana, Greetings, Numbers, mỗi video 5–10 phút |
| `docs/agent-hoc-tap/07-lo-trinh-n5-tieng-nhat.md` | Video Unit 0 ở mục 3.2 và 4.1; `\n` ở mục 4.3; lỗi cách đọc ở mục 4.4 |
| `docs/agent-hoc-tap/README.md`, `04-checklist.md` (P2-50) | Trạng thái đợt 17 |
| `web/index.html`, `web/ielts-companion.html` | Bản dựng lại |

### Kiểm thử

- `python3 web/build.py && git diff --stat`: bản dựng khớp nguồn; GENKI 23 video, IELTS 40 video.
- `cd agents && python -m pytest -q`: 117 test qua, gồm hồi quy "kịch bản khớp `lessons.json`" trên `books/Genki`.
- `node --test "tests/web/*.test.mjs"`: 16 test qua.
- `node tests/web/book.e2e.mjs`: E2E OK. Bước GENKI có kiểm tra mới: Unit 0 có 5 video, mỗi video dài 5–10 phút.
- `python -m lesson_video check ../books/Genki/lessons/*.yaml`: 23/23 OK. Độ dài và kích thước 5 file `.mp4` mới khớp
  `lessons.json`.
- Giao diện:
  - Thẻ Unit 0 ở khổ điện thoại có mục lục 5 video, chia theo hai phiên.
  - Phiên Hệ chữ mở từ nút Hiragana 1 hiện ba video của phiên; bảng chữ hai cột trong video hiện đúng.
  - Phiên Chào hỏi ở khổ máy tính hiện video Greetings và Numbers.
  - Không có lỗi JS.
- Soát khung hình video thật: bảng chữ, thẻ đố, nhãn BOOK AUDIO, furigana trên chữ số.

---

## Đợt 16 — 25/10/2026: GENKI bài 1–3, bốn video kỹ năng 5–10 phút mỗi bài

Nhánh `claude/nifty-darwin-23vvae`, đẩy thẳng lên `main` theo yêu cầu người học.

Người học yêu cầu bốn điều:
- xem lại mỗi bài nên có bao nhiêu video, trước hết là bài 1–3;
- mỗi video dài 5–10 phút;
- làm Speaking và Writing trước, rồi tới Listening và Reading;
- kiểm tra giao diện rồi commit, đẩy lên `main`.

**Quyết định**

Mỗi bài có bốn video, mỗi kỹ năng một video, gắn vào phiên luyện đúng kỹ năng đó:

| Video | Phiên | Nội dung |
|---|---|---|
| Speaking | Part B · Mẫu câu | Điểm ngữ pháp của bài qua câu mẫu (Emma giảng, Yuki / Takeshi đọc), hai đoạn hội thoại của sách, câu hỏi về bản thân |
| Writing | Part C · Nói & viết | Chữ (hiragana / katakana / chữ Hán của bài), ghép câu, đoạn văn mẫu, hội thoại hoặc tin nhắn, chính tả (bài 2–3), lỗi hay gặp, bài tập |
| Listening | Hội thoại & từ vựng | Audio gốc K0u-01…04: nghe hai lần tìm đáp án, đáp án, đọc theo, bản có khoảng lặng để nhắc lại; đố nghe |
| Reading | Đọc – viết | Bài tập 読み書き của sách theo thứ tự, kèm track Y; bài 3 thêm mẹo đọc câu không có dấu cách và đố đúng / sai |

- Part A (ngữ pháp) không có video riêng. Từng điểm ngữ pháp được giảng bằng câu mẫu trong Speaking và Writing; ghi chú
  phiên Part A nói rõ điều này.
- Bỏ 9 tập 27–43 giây của bài 1–3, vì nội dung đã nằm trong video mới và tập ngắn trái yêu cầu 5–10 phút. Bài 4–5 giữ
  6 tập cũ đến khi làm theo khung mới (P2-48).
- Listening phát nguyên track hội thoại, không cắt từng câu, vì không nghe được để soát ranh giới câu.
- Không chèn khoảng lặng dài: người học tự dừng video (ý người học ở đợt 14). Phần nhắc lại dùng bản ghi có khoảng
  lặng của chính sách (K0u-02, K0u-04).

**Kết quả**

| Bài | Speaking | Writing | Listening | Reading | Tổng |
|---|---|---|---|---|---|
| 1 New Friends | 8:07 | 5:31 | 7:20 | 8:29 | 29:26 |
| 2 Shopping | 6:12 | 5:49 | 9:05 | 6:22 | 27:28 |
| 3 Making a Date | 6:06 | 5:56 | 8:42 | 6:45 | 27:28 |

- 12 video, 1:24:22, 59 MB, 7–11 chương mỗi video.
- GENKI có 18 video, gồm cả 6 tập ngắn của bài 4–5.

**Công cụ `lesson_video`**
- Cảnh `jp` có nhiều thẻ. Dòng thoại chọn thẻ bằng `focus`; thanh tiêu đề hiện số thẻ `k/n`.
- Dòng `track` trong cảnh `jp`: phát file nghe của sách, thay nhãn người nói bằng nhãn teal "BOOK AUDIO · K01-01".
- Thẻ đề `quiz: true` không bị kiểm cách đọc và được để chữ Hán không furigana, dùng cho đố nghe và bài đọc giá tiền.
- `check` kiểm cách đọc theo từng thẻ. Một thẻ đạt khi mỗi câu đọc trọn thẻ, hoặc các câu ghép lại thành thẻ.
- `ja.py`:
  - romaji kiểu GENKI (`gakusee`, `Soo desu ka`) khớp nhờ chuẩn hóa `ei` = `ee`, `ou` = `oo`;
  - は / へ cuối từ (こんにちは) lấy theo cách phát âm của unidic;
  - số khoanh ①–⑦ vẽ bằng phông CJK.
- Lệnh `prune <sách>` bỏ khỏi `lessons.json` và xóa `.mp4` của video không còn kịch bản.

**Lỗi gặp trong đợt** (chi tiết ở file 07 mục 4.4)
- misaki đọc sai một số từ: 日本人, アメリカ人, 四時, いま何時, 何を, 土曜日, 明日, 時 đứng một mình. Sửa bằng kana trong câu
  thoại hoặc `say`.
- Hiragana さんびゃく bị tách thành さん / び / ゃ / く, nên giọng đọc sai. `check` bắt được vì romaji không khớp. Câu thoại
  đổi sang 三百.
- Ba video ra ngoài khung 5–10 phút:
  - U02-writing dựng lần đầu chỉ 3:56. Thêm cảnh viết số bằng hiragana và cảnh chính tả.
  - U03-writing ước 4:20, U03-reading ước 5:12. Thêm nội dung trước khi dựng: thứ tự nét và chính tả; mẹo đọc và đố
    đúng / sai.
  - U02-listening ước 9:45. Bỏ một lần phát lại hội thoại II.
- Soát khung hình video thật thấy thẻ ngắt dòng xấu:
  - "Q2." hay "5." treo cuối dòng;
  - cặp オランダ — アムステルダム bị tách;
  - dòng bắt đầu bằng `/` hay `・`;
  - "か。" rơi một mình xuống dòng;
  - chữ Latin xuống dòng sớm một từ.

  Sửa bằng quy tắc ngắt dòng mới trong `jpcard` (file 07 mục 4.3) và vạch ` / ` giữa các câu hỏi, các mục đánh số,
  rồi dựng lại cả 12 video.

### File thêm

| File | Vai trò |
|---|---|
| `books/Genki/lessons/U0u-speaking.yaml`, `U0u-writing.yaml`, `U0u-listening.yaml`, `U0u-reading.yaml` (u = 1–3) + `.mp4` | 12 kịch bản và video |

### File sửa

| File | Thay đổi |
|---|---|
| `agents/lesson_video/script.py` | Cảnh `jp` nhiều thẻ, `track` trong cảnh `jp`, thẻ `quiz`, kiểm cách đọc theo thẻ |
| `agents/lesson_video/jpcard.py` | Số thẻ `k/n`, nhãn "BOOK AUDIO" khi phát file nghe của sách. Ngắt dòng: vạch ngăn `\|` `/` `・` trước `—`, số thứ tự đi cùng phần sau, dòng Latin đầy, tránh dòng cuối quá ngắn |
| `agents/lesson_video/ja.py` | Số khoanh dùng phông CJK, romaji kiểu GENKI, は / へ cuối từ theo cách phát âm |
| `agents/lesson_video/video.py`, `cli.py` | `prune_manifest`, lệnh `prune` |
| `agents/tests/test_japanese_video.py` | Cảnh nhiều thẻ + audio sách (vẽ nhãn, số thẻ), kiểm cách đọc theo thẻ, thẻ đề, `focus` ngoài số thẻ, romaji GENKI, こんにちは, ngắt dòng thẻ, tránh dòng cuối quá ngắn (33 test) |
| `agents/tests/test_lesson_video.py` | Hồi quy "kịch bản khớp `lessons.json`" chạy cho cả `books/Genki`; test `prune` |
| `books/Genki/book.yaml`, `book.json` | Lời giới thiệu sách; ghi chú phiên bài 1–3 nói video nào có gì |
| `books/Genki/lessons/lessons.json` | Thêm 12 video, bỏ 9 tập cũ |
| `books/catalog.json` | Ghi chú lộ trình N5 |
| `tests/web/book.e2e.mjs` | Thẻ GENKI có 18 video; Unit 1 có 4 video Listening, Speaking, Writing, Reading, mỗi video 5–10 phút; nút Speaking mở phiên Part B |
| `docs/agent-hoc-tap/07-lo-trinh-n5-tieng-nhat.md` | Mục 4 viết lại: độ phủ, cách làm video, cảnh `jp` nhiều thẻ, lỗi, kế hoạch bài 4–12 theo khung bốn kỹ năng |
| `docs/agent-hoc-tap/README.md`, `04-checklist.md` (P2-47, P2-48, P2-49), `agents/README.md`, `CLAUDE.md` | Trạng thái đợt 16, lệnh `prune` |
| `web/index.html`, `web/ielts-companion.html` | Bản dựng lại |

### File xóa

`books/Genki/lessons/EP_01_01` … `EP_03_03` (`.yaml` và `.mp4`, 9 tập).

### Kiểm thử

- `python3 web/build.py && git diff --stat`: bản dựng khớp nguồn; GENKI 18 video, IELTS 40 video.
- `cd agents && python -m pytest -q`: 117 test qua, gồm hồi quy "kịch bản khớp `lessons.json`" trên cả sách IELTS và
  `books/Genki`.
- `node --test "tests/web/*.test.mjs"`: 16 test qua.
- `node tests/web/book.e2e.mjs`: E2E OK, bước GENKI mới (18 video; Unit 1 có 4 video dài 5–10 phút; nút Speaking mở
  phiên Part B).
- `python -m lesson_video check ../books/Genki/lessons/*.yaml`: 18/18 OK. Độ dài và kích thước của cả 18 file `.mp4`
  khớp `lessons.json`.
- Giao diện: chụp tab Sách ở khổ điện thoại (390 px) và máy tính (1280 px). Đã xem thẻ GENKI, thẻ Unit 1–4 với mục lục
  video và phiên mở từ nút video (khung video, chương). Không có lỗi JS.

### Còn treo

- P2-48: video bài 4–12 theo khung bốn kỹ năng (bài 4–5 thay 6 tập ngắn).
- Đáp án Workbook: cần GENKI Answer Key.

---

## Đợt 15 — 25/10/2026: lộ trình tiếng Nhật JLPT N5 với GENKI I, đánh giá bản thiết kế video, 15 video bài 1–5

Nhánh `claude/nifty-darwin-23vvae`. Giữa đợt đã merge `main` tại `99408f5`: người học thêm GENKI I (3rd Edition)
Textbook, Workbook và audio vào `books/Genki/`.

### Yêu cầu

1. Tích hợp GENKI vào menu Sách và thêm lộ trình N5 tiếng Nhật.
2. Dựng video theo bản thiết kế "MASTER BLUEPRINT: GENKI I (3rd Ed.) × IELTS Target 5.0 Video Pipeline": 15 tập cho
   bài 1–5, kèm hai script Python. Đánh giá lại ý tưởng này.
3. Sau khi người học thêm sách và audio vào `main`: dùng thẳng các file đó. Người học xác nhận bộ sách dùng công khai,
   không cần lo bản quyền.

### Đã làm

**Đánh giá bản thiết kế** — [07-lo-trinh-n5-tieng-nhat.md](07-lo-trinh-n5-tieng-nhat.md) mục 1–2.
- Giữ ba tầng chữ Nhật — Anh — Việt kèm Hán-Việt và việc nối ngữ pháp với chủ đề IELTS.
- Sửa số thứ tự điểm ngữ pháp ở 7 tập cho khớp mục lục sách, cùng vài câu sai nghĩa.
- Không dùng hai script của bản thiết kế, vì:
  - tải model từ Hugging Face;
  - phông chỉ có trên macOS;
  - cắt chữ theo số ký tự, không có furigana;
  - ghép từng đoạn nên lệch tiếng;
  - JSON nằm trong Markdown.
- Bù chỗ yếu về sư phạm:
  - tập chỉ 30–45 giây;
  - không dạy kana;
  - dựa vào romaji;
  - N5 không thi nói – viết.

**Lộ trình N5** — file 07 mục 3.
- `books/catalog.json` có `courses`. Tab Sách gom sách theo lộ trình; trình độ "JLPT N5 · CEFR A1"; nhịp 3–5 phiên/tuần.
- Mẫu `lessons-v1` của agent nhập sách: các bước học và chỗ trong sách của từng bước khai hết trong `book.yaml`.
  - `refs: {<bước>: {pdf, pages, tracks, alt}}` — trang là số in.
  - `tracks` nhận id hoặc khoảng `A..B`.
  - Id track lấy từ tên file: `K01_05.mp3` → `K01-05`, đúng nhãn in trong sách.
  - Agent quét file, cắt PDF thành đoạn theo từng bài, kiểm tra mỗi track thuộc đúng một phiên.
  - Bản đầu của mẫu chưa có file sách: lộ trình chỉ có ghi chú. Khi sách vào `main` thì thêm `files` / `refs`.
- `books/Genki/book.yaml` có:
  - Unit 0: hệ chữ, chào hỏi, số đếm;
  - 12 bài × 6 phiên: Hội thoại & từ vựng, Part A ngữ pháp, Part B luyện tập, Part C ôn tập & nói – viết, Đọc – viết,
    Workbook;
  - 4 phiên ôn thi N5.

  Tổng 78 phiên ≈ 79 giờ, 20 tuần ở 4 phiên/tuần. Có 286 track (461 phút), PDF cắt thành 51 đoạn (70 MB).
- Ranh giới các phần của 12 bài dò bằng OCR (RapidOCR) trang Textbook PDF 36–302: nhãn track và đầu mục Grammar /
  Practice / まとめの練習 / Culture Notes / Useful Expressions. Mọi trang chuyển phần đã soát bằng mắt. Vị trí W00,
  W02-1, WY-1…8, W-JWS1/2 lấy từ OCR các trang Workbook liên quan.
- Ghi chú phiên đổi từ "nghe bằng app OTO Navi" sang "nghe track của bài". Danh sách ngữ pháp bài 6–12 và chữ Hán
  từng bài lấy theo mục lục sách.

**Video** — file 07 mục 4.
- `lesson_video` đọc được tiếng Nhật:
  - cảnh `jp`: thẻ navy ba tầng có furigana `{漢字|かな}`, romaji, tiếng Anh, tiếng Việt;
  - người nói `lang: ja` dùng giọng Kokoro `jf_alpha`, tách âm bằng `misaki[ja]`;
  - `speed` theo người nói hoặc từng dòng;
  - lệnh `check` so cách đọc của bộ đọc với furigana, so romaji, chặn chữ Latin trong câu Nhật.
- 15 kịch bản `books/Genki/lessons/EP_0u_0p.yaml` giữ lời thoại, chữ, tốc độ, khoảng lặng của bản thiết kế. Đã sửa
  nội dung, sửa cách đọc tiếng Nhật (九時, 二十八歳, 日本語, 七時, 日曜日, IT…) và cách đọc từ Nhật trong lời Emma.
- Kết quả: 15 video, 9:20 (27–46 giây mỗi tập), 0,3–0,6 MB mỗi tập.
- Model Kokoro và giọng `bf_emma`, `jf_alpha` lấy từ bản đăng lại trên npm vì máy dựng chặn Hugging Face (xem
  `agents/README.md`).

**Hai lỗi sửa trong đợt**
- **Video dài hơn tiếng.** EP 2.3, 3.3, 4.3 hỏng ở lần dựng đầu: video dài hơn tiếng 3–8 giây vì `loudnorm` giữ
  ~3 giây tiếng nên `-shortest` không cắt được. Nay chuẩn độ to ở lệnh ffmpeg riêng. Video IELTS dựng về sau cũng
  theo cách này; các video đã commit không đổi.
- **Nút "Tapescript của track" vẫn hiện** khi track không có tapescript. Nguyên nhân: `.btn{display:inline-flex}`
  đè thuộc tính `hidden`. Lỗi có từ trước, sách GENKI làm lộ ra.

### File thêm

| File | Vai trò |
|---|---|
| `agents/book_ingest/lessons.py` | Mẫu `lessons-v1`: đọc `book.yaml` (bước, `files`, `pages`, `refs`), mở rộng khoảng track, ranh giới đoạn PDF theo mục, dựng `book.json` / `plan.json` / `report.md` |
| `agents/lesson_video/ja.py` | Furigana, cách đọc kana, romaji (trợ từ は/へ/を), gọi `misaki[ja]`, kiểm tra một câu |
| `agents/lesson_video/jpcard.py` | Vẽ cảnh `jp` 1280×720: chữ trộn CJK + Latin, furigana, ngắt dòng có kinsoku, tự co chữ |
| `agents/tests/test_japanese_video.py` | 27 test: furigana, romaji, kiểm tra cảnh `jp`, vẽ, tốc độ, khóa bộ nhớ tiếng, đọc tiếng Nhật bằng Kokoro |
| `agents/tests/test_lessons_template.py` | 19 test: mẫu không file, mẫu có file (trang in → PDF, khoảng track, đoạn PDF, nhãn trang Workbook), 8 kiểu `refs` sai, hồi quy trên `books/Genki` |
| `books/Genki/book.yaml`, `book.json`, `plan.json`, `report.md`, `work/scan.json`, `work/chunks.json`, `web/*.pdf` | Lộ trình N5 và 51 đoạn PDF |
| `books/Genki/lessons/EP_*.yaml`, `EP_*.mp4`, `lessons.json` | 15 kịch bản và video |
| `docs/agent-hoc-tap/07-lo-trinh-n5-tieng-nhat.md` | Đánh giá bản thiết kế, lộ trình, video tiếng Nhật, kế hoạch Unit 6–12 |

### File sửa

| File | Thay đổi |
|---|---|
| `agents/book_ingest/pipeline.py` | Nhánh `lessons-v1`: quét file (nếu có), cắt đoạn PDF, đóng gói, kiểm tra |
| `agents/book_ingest/validate.py` | `lessons-v1`: mỗi hoạt động đúng một phiên |
| `agents/book_ingest/schemas.py`, `schemas/book.schema.json` | `BookInfo.course`, `BookInfo.level` (tùy chọn — `book.json` của IELTS không đổi) |
| `agents/lesson_video/script.py` | Kiểu cảnh `jp`, `lang` và `speed` của người nói, `speed` của dòng, kiểm tra tiếng Nhật |
| `agents/lesson_video/tts.py`, `timeline.py` | Kokoro đọc tiếng Nhật qua phiên âm misaki; tốc độ riêng từng câu (vào khóa bộ nhớ tiếng) |
| `agents/lesson_video/slides.py` | Phông `jp` / `jp-bold` (Noto Sans CJK), chuyển cảnh `jp` sang `jpcard` |
| `agents/lesson_video/video.py` | Chuẩn độ to ở bước riêng (sửa video dài hơn tiếng) |
| `agents/lesson_video/coverage.py` | Cột trang ghi "Workbook tr." cho hoạt động trên Workbook |
| `agents/pyproject.toml` | Extra `ja = ["misaki[ja]>=0.7.4"]` |
| `books/catalog.json` | `courses` (`ielts`, `ja-n5`) và sách `genki-1-n5` |
| `web/src/book/core.js` | `courseOf`, `groupCourses`, `levelText` (band hoặc JLPT), `paceOptions` |
| `web/src/book/ui.js` | Danh sách sách theo lộ trình; nội dung sách bỏ số 0, thêm số video; nhịp học, câu "học xong" và cảnh báo chậm theo lộ trình / `plan.rules`; thẻ quản lý file chỉ hiện khi sách có file; giờ học không tự cộng cho lộ trình ngoài IELTS |
| `web/src/book/book.css` | `.btn[hidden]{display:none}` |
| `tests/web/book-core.test.mjs` | Gom theo lộ trình, trình độ, nhịp; gói GENKI: trang in, track từng phiên, mỗi track thuộc đúng một hoạt động, mọi trang nằm trong một đoạn, mọi file cần có tồn tại |
| `tests/web/book.e2e.mjs` | Bước mới: thẻ GENKI (286 track, 15 video), thẻ Unit 1 "Trang 36–55", nút video EP 1.2 mở phiên Part B: "Mở trang 46–53", 15 track K01-09…K01-23, không có nút Tapescript, tải đoạn `course-book-p0044-0063.pdf` |
| `docs/agent-hoc-tap/README.md`, `04-checklist.md` (P2-46, P2-47, P2-48), `agents/README.md`, `.claude/skills/book-ingest/SKILL.md`, `web/README.md`, `CLAUDE.md` | Lộ trình N5, mẫu `lessons-v1`, video tiếng Nhật |
| `web/index.html`, `web/ielts-companion.html` | Bản dựng lại |

### File xóa

`books/genki_1_n5/` (bản đầu của lộ trình, chưa có file sách) chuyển vào `books/Genki/` cạnh PDF và audio.

### Kiểm thử

- `python3 web/build.py && git diff --stat`: bản dựng khớp nguồn.
- `cd agents && python -m pytest -q`: 109 test qua, gồm hồi quy trên sách IELTS thật và trên `books/Genki`.
- `node --test "tests/web/*.test.mjs"`: qua.
- `node tests/web/book.e2e.mjs`: E2E OK, có bước GENKI mới.
- `python -m lesson_video check ../books/Genki/lessons/*.yaml`: 15/15 OK. Độ dài mọi video khớp tiếng: video ngắn hơn
  tiếng dưới 0,07 giây.

### Còn treo

- P2-48: video Unit 6–12.
- Đáp án Workbook: cần GENKI Answer Key.
- Đề mẫu JLPT N5 kèm file nghe để vào sách thì khối ôn thi có trang và track.

---

## Đợt 14 — 19/10/2026: 4 video luyện nói thêm Unit 1 (hỏi đáp qua lại, thi thử Speaking)

Nhánh `claude/gallant-ramanujan-ym30oy` đặt lại từ `main` tại `930feee` (đã merge PR #14); xong thì đẩy thẳng lên `main`
theo yêu cầu người học.

### Yêu cầu

1. Người học đang luyện Speaking Unit 1 (chủ đề Life) và muốn một video khoảng 10 phút. Trong video, Tom và Emma hỏi
   đáp qua lại, đóng vai một buổi thi thử Speaking, và người học shadowing được giọng của cả hai.
2. Sau khi xem bản đầu: không cần phần nghe – nhắc lại, vì người học tự tạm dừng video để nói. Chủ yếu cần **càng
   nhiều nội dung càng tốt** để luyện.
3. Commit, đẩy lên `main`, và bảo đảm giao diện hiện các video sau khi sửa.

### Đã làm

Bản đầu (một video 10:22) có các phần: hỏi đáp, thi thử Phần 1–3, nghe – nhắc lại 8 câu (cảnh `shadow`, khoảng lặng
`echo`) và lượt thi thử chờ 15 giây mỗi câu. Theo góp ý của người học, bản cuối bỏ mọi khoảng lặng chờ và mở rộng thành
**4 video, 35:24, 27 chương**. Có 115 cặp hỏi – đáp (tính cả câu thi thử Phần 1 và 16 câu Phần 3) và 5 bài nói mẫu Phần 2 hiện chữ theo đoạn. Tom và Emma thay nhau
làm giám khảo, nên cả hai giọng đều có câu trả lời mẫu để shadow. Câu trả lời mẫu tự viết bằng từ vựng Unit 1. Thông tin
nhân vật giữ khớp ở cả 4 video và các video Unit 1 trước (ghi ở đầu `U01-speaking-practice.yaml`).

| Video | Hỏi qua lại | Thi thử |
|---|---|---|
| `U01-speaking-practice` Speaking practice 1 (8:45, 6 chương) | Gia đình (8 cặp), nơi ở và quê nhà (8) | Emma giám khảo, Tom thí sinh: Phần 1 (8 câu), Phần 2 "an older person in your family who you admire" (thẻ đề, ghi chú, bài nói 123 từ), Phần 3 (4 câu) |
| `U01-speaking-practice-2` Speaking practice 2 (9:21, 7 chương) | Tuổi thơ (8), thời gian rảnh (8), việc học và công việc (6) | Đổi vai, Tom giám khảo, Emma thí sinh: Phần 1 (7 câu), Phần 2 "a happy memory from your childhood", Phần 3 (4 câu) |
| `U01-speaking-practice-3` Speaking practice 3 (9:49, 8 chương) | Các giai đoạn cuộc đời (8), sinh nhật, Tết, lễ hội (8), bạn bè (6), tương lai (4) | Cùng một thẻ đề Phần 2 "a family celebration that you enjoyed" do hai người trả lời: Tom kể Tết, Emma kể kỷ niệm 50 năm ngày cưới của ông bà. Phần 3 hỏi hai chiều |
| `U01-speaking-practice-4` Speaking practice 4 (7:29, 6 chương) | Sinh hoạt hằng ngày (8), tên gọi (6), ảnh (6) | Phần 2 "a friend you have known for a long time" (Tom), Phần 3 hỏi hai chiều |

Mỗi câu hỏi hiện trước ("Think: how would you answer?") rồi mới mở câu trả lời, kèm cụm từ hay dùng và phụ đề tiếng Việt.
Đó là chỗ để người học tạm dừng tự trả lời; trong app có thể bấm "Lặp chương này" để luyện một chương nhiều lần.

Soát cách đọc bằng phiên âm của Kokoro, viết lại trong `say`:
- **Từ đồng tự:**
  - "My family lives", "My grandfather lives" → `livz`;
  - "often live with", "young couples live on their own" → `liv`;
  - "record yourself" → `re-cord`;
  - "Use the right tense" → `Yooz`;
  - "I'm used to it" → `yoost`;
  - "close my eyes" → `cloze`.
- **Tên riêng:** Tran Minh Tuan → `Chan Min Twan`, Khoa → `Kwah`, Nguyen → `Win`.

Lần dựng đầu, phông thiếu glyph "↘" nên hiện thành ô vuông. Đã đổi sang chữ, và giờ dò ký tự ngoài ASCII trước khi dựng.

### Công cụ `lesson_video`

| Thêm / sửa | Cách làm |
|---|---|
| Cảnh `shadow` | Danh sách câu (đầu cảnh), rồi từng câu chữ to trong thẻ màu người nói (`by`), nghĩa `vi`, mẹo `tip` ở đáy; tới lượt người học thì viền đỏ và đồng hồ "Now you!" (bản cuối của video không dùng; công cụ giữ cho video sau) |
| Dòng `echo: true` | Sau câu thoại, tự thêm khoảng lặng đếm ngược ⌈1,3 × độ dài câu + 1⌉ giây (ít nhất 3) với lời nhắc "Your turn — repeat after Tom"; `note` thay lời nhắc; chỉ dùng cho câu thoại, không dùng trong `letter` |
| Đếm ngược | Gom thành một hàm dùng chung cho `wait` và `echo` |
| Cảnh `letter` có `roles` | Nhãn góc trang "Tom · candidate — đang nói" thay "Tom is reading" (bài nói mẫu trong thi thử); video cũ không đổi vì chưa cảnh `letter` nào có `roles` |
| Kiểm tra cảnh `qa` | Dòng `reveal` phải do đúng người trả lời ghi trên thẻ (`by`, mặc định người nói cuối). Lỗi này lộ ra ở bản dựng đầu: ba cảnh Tom làm giám khảo ghi "Tom:" cho câu Emma trả lời. Đã thêm `ask` / `by` rồi dựng lại; mọi kịch bản cũ đều qua kiểm tra |

### File thêm

| File | Vai trò |
|---|---|
| `books/ielts_target_5_0/lessons/U01-speaking-practice.yaml`, `-2`, `-3`, `-4` (+ `.mp4`) | Kịch bản và video |

### File sửa

| File | Thay đổi |
|---|---|
| `agents/lesson_video/script.py` | Kiểu cảnh `shadow`, trường `echo`; kiểm tra người trả lời trong cảnh `qa` |
| `agents/lesson_video/timeline.py` | `echo_seconds()`, hàm đếm ngược dùng chung |
| `agents/lesson_video/slides.py` | `_k_shadow`; nhãn vai trong cảnh `letter` |
| `agents/tests/test_lesson_video.py` | +6 test (`echo` + `shadow` dựng và vẽ được; 4 kịch bản sai bị chặn; thẻ `qa` ghi sai người trả lời bị chặn) |
| `books/ielts_target_5_0/lessons/lessons.json` | Thêm 4 mục luyện nói |
| `tests/web/book-core.test.mjs`, `tests/web/book.e2e.mjs` | Unit 1: 17 video; phiên Speaking & Vocabulary có 7 video; bước mới: nút "Speaking practice 4" trên thẻ unit mở đúng phiên, đủ 4 video luyện nói theo thứ tự, có nút chương, máy chủ trả MP4 |
| `docs/agent-hoc-tap/06-video-bai-giang.md` | Bảng độ phủ Unit 1; 4 dòng lịch sử; bảng lịch sử xếp lại theo unit (các dòng Unit 3 từng chèn giữa Unit 1 và Unit 2); `shadow`, `echo`; cách đọc mới; lỗi đã gặp (từ đồng tự theo ngữ cảnh, glyph thiếu, video luyện nói không chờ) |
| `agents/README.md`, `web/README.md`, `docs/agent-hoc-tap/04-checklist.md`, `README.md` (thư mục docs) | `shadow`, `echo`; 4 video luyện nói; task P2-45; trạng thái |
| `web/index.html`, `web/ielts-companion.html` | Bản dựng lại |

Không xóa file nào.

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `cd agents && python -m pytest -q` | 63 passed (+6: `echo` + `shadow`, 4 kịch bản sai bị chặn, thẻ `qa` ghi sai người trả lời bị chặn; hồi quy 40 kịch bản khớp `lessons.json`) |
| `node --test "tests/web/*.test.mjs"` | 14 passed (Unit 1: 17 video, nhóm Speaking & Vocabulary có 7 video đúng thứ tự) |
| `node tests/web/book.e2e.mjs` | 15/15 bước OK. Thẻ Unit 1 có 17 video, phiên Speaking & Vocabulary có 7 video. Bước mới: nút "Speaking practice 4" mở đúng phiên, đủ 4 video luyện nói theo thứ tự, có nút chương, máy chủ trả 206 khi tua |
| Ảnh chụp tab Sách (Playwright, 420 px) | Thẻ Unit 1 hiện "Speaking practice 1–4" kèm thời lượng; phiên học hiện video với các nút chương |
| `ffprobe` / `volumedetect` / khung hình trích từ MP4 | 4 video, tổng 35:24, 27 chương; tiếng trung bình −17,1 đến −17,4 dB, đỉnh ≤ −0,7 dB. Bản dựng đầu ghi "Tom:" trên thẻ câu trả lời của Emma ở ba cảnh đổi vai; đã sửa (`ask` / `by` + kiểm tra mới), dựng lại và soát lại khung hình |
| Soát cách đọc, dò ký tự | 7 từ đồng tự và 3 tên riêng viết lại trong `say` (xem trên); mạo từ "A" đầu câu đọc đúng /ɐ/; không còn ký tự thiếu glyph |

### Còn treo

- Unit 4 trở đi (kế hoạch ở file 06 mục 8).
- Video luyện nói thêm cho Unit 2, 3 nếu người học cần (làm theo mẫu 4 video này).

---

## Đợt 13 — 07/10/2026: nghe / xem lặp lại

Nhánh `claude/gallant-ramanujan-ym30oy` đặt lại từ `main` tại `b6b1b51` (đã merge PR #13).

### Yêu cầu

Thêm cơ chế lặp khi xem video / nghe file MP3, để học nghe đi nghe lại trong thời gian dài; xong thì tạo PR.

### Đã làm

Tab Sách, trong phiên học: thanh audio và danh sách video của mỗi hoạt động có thêm hàng **Lặp lại**.

| Phần | Cách chạy |
|---|---|
| Chế độ lặp | **Tắt** (phát một lần) · **Track này / Video này** (hết bài thì phát lại từ đầu) · **Cả N track / Cả N video** (hết bài thì sang bài sau, hết bài cuối thì quay về bài đầu). Audio chuyển track rồi phát tiếp luôn, kể cả khi màn hình khóa; video cuộn tới video sau rồi phát |
| Hẹn giờ dừng | Không hẹn giờ, 15 / 30 / 45 phút, 1 giờ, 1 giờ 30, 2 giờ, 3 giờ — đổi hẹn giờ thì tính lại từ lúc đó; hết giờ thì dừng và báo "Đã dừng theo hẹn giờ …" |
| Dòng trạng thái | Số lượt đã nghe hết (cả lượt quay về A), thời gian nghe lần này (còn bao lâu nếu có hẹn giờ), thời gian nghe **cả ngày** — dùng chung mọi thanh trên trang |
| Đoạn A–B | Video cũng có A / B (trước chỉ có audio); đặt lại A thì xóa B cũ (trước đây B cũ nằm trước A mới sẽ làm audio nhảy liên tục) |
| Lặp chương | Nút *Lặp chương này* trên mỗi video: lặp chương đang xem; đang lặp chương mà bấm chương khác thì lặp chương đó |
| Một bài một lúc | Phát một audio / video thì các bài khác trên trang tự dừng |
| Màn hình khóa | Nút bài trước / bài sau (Media Session) chuyển bài trong danh sách vừa phát (track audio hoặc video) |
| Ghi nhớ | Chế độ lặp và hẹn giờ nhớ riêng cho audio / video (`<LS>:repeat:audio`, `<LS>:repeat:video`); thời gian nghe trong ngày ở `<LS>:<slug>:listen`. Mỗi lần cộng tối đa 2 phút, để máy ngủ giữa chừng không làm số vọt lên |

### File sửa

| File | Thay đổi |
|---|---|
| `web/src/book/core.js` | Hàm thuần `nextOnEnd` (bài phát tiếp theo chế độ), `sleepLeft` (hẹn giờ), `addListen` (cộng thời gian nghe theo ngày), `chapterRange` (khoảng của một chương), `fmtHms` (giờ:phút:giây) |
| `web/src/book/ui.js` | `repeater()` (hàng Lặp lại dùng chung cho audio và video), `abLoop()` (đoạn A–B, lặp chương); thanh audio dùng hai hàm này; nút bài trước / bài sau trên màn hình khóa theo danh sách vừa phát; `videoBox()` có hàng A–B / lặp chương; phiên học tạo một thanh lặp cho danh sách video của mỗi hoạt động |
| `web/src/book/book.css` | Kiểu cho hàng Lặp lại, ô hẹn giờ, hàng A–B |
| `tests/web/book-core.test.mjs` | +1 test các hàm lặp |
| `tests/web/book.e2e.mjs` | +1 bước: lặp track, lặp cả 3 track (quay vòng về track đầu), A–B, hẹn giờ dừng (cho đồng hồ trang chạy nhanh), lặp chương video, nhớ chế độ |
| `web/README.md` | Mục *Nghe / xem lặp lại*; mô tả tab Sách |
| `docs/agent-hoc-tap/04-checklist.md`, `README.md` (thư mục docs) | Task P2-44; trạng thái |
| `web/index.html`, `web/ielts-companion.html` | Bản dựng lại |

Không thêm, không xóa file nào.

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `node --test "tests/web/*.test.mjs"` | 14 passed (+1: bài phát tiếp, hẹn giờ, cộng thời gian theo ngày, khoảng chương, giờ:phút:giây) |
| `node tests/web/book.e2e.mjs` | 15/15 bước OK. Bước mới: Track này phát lại từ đầu (1 lượt); Cả 3 track đi 1 → 2 → 3 → 1 (4 lượt); A–B quay về A; hẹn giờ 15 phút dừng phát; thời gian nghe trong ngày tăng đúng; Lặp chương 0:00 → 0:18, bấm chương khác thì lặp chương đó |
| `cd agents && python -m pytest -q` | 57 passed (không đổi) |
| Ảnh chụp bề ngang 390 px và 1100 px | Nhãn ngắn (Tắt / Track này / Cả 3 track) không xuống dòng; A–B nằm hàng riêng |

### Còn treo

- Unit 4 trở đi (kế hoạch ở file 06 mục 8).

---

## Đợt 12 — 07/10/2026: 11 video Unit 3

Nhánh `claude/gallant-ramanujan-ym30oy` đặt lại từ `main` tại `80e0a4c` (đã merge PR #12).

### Yêu cầu

Tiếp tục làm video cho Unit 3, xong thì tạo PR.

### Đã làm

Làm theo kế hoạch Unit 3 ở [06-video-bai-giang.md](06-video-bai-giang.md) (viết ở đợt 10). Khác kế hoạch: Exam practice
có Listening và Reading (không có Writing) nên hai video luyện đề là `U03-exam-listening` và `U03-exam-reading`; file
nghe Track 37 không có trong bộ sách nên đọc lại bằng bốn giọng. Unit 3 có video cho **mọi phần có trang sách** — 11 video, tổng 1:09:08, 95 chương.

| Phần | Video | Nội dung |
|---|---|---|
| Speaking & Vocabulary | `U03-speaking-1` (7:22, 11 chương) | Bốn ảnh nghề (xếp lưới 2×2), bài nói mẫu 1 phút về ảnh c dùng cụm trong khung, đến lượt bạn, 8 tên nghề (Track 28 đọc lại) và trọng âm, work as / for / in / with, nói về công việc của bạn, 6 tính từ P/N, *Watch out!* (an engineer, a good job) |
| | `U03-speaking-2` (7:26, 12 chương) | Ba câu hỏi về nghề, Grammar check would / could, nối âm would you / could you, *Watch out!*, Exam tip Phần 2, hai thẻ đề, chia 1 + 2 phút, ghi chú từ khóa và **bài nói mẫu 172 từ** (thẻ B, mỗi ý một đoạn), đến lượt bạn với thẻ A (1 phút chuẩn bị, 1 phút nói, tạm dừng nếu cần thêm) |
| Listening | `U03-listening-1` (8:29, 10 chương) | Gist là gì, nhìn tranh, **phát Track 31**, nối 4 đoạn (a 2 · b 4 · c 1 · d 3), cách làm, điền đoạn văn (topic · details · word · skimming), Exam tip đoán trước, đoán từ 4 hình, **phát Track 32**, nối (1 c · 2 a · 3 d · 4 b) |
| | `U03-listening-2` (10:34, 8 chương) | **Phát Track 33** cho câu 1–4, **phát lại từng đoạn** cho câu 5–12; đáp án theo **Answer key** (b c a d · c b a a c b a b) kèm câu nghe được, bẫy *garden / car park*, *new kitchens*; design / staff / customer / product |
| Reading | `U03-reading-1` (4:35, 7 chương) | Exam tip phần 2 bài Đọc, bốn nghề (farms, flights, pitch, tips), "The Best Job I Ever Had": tìm nghề, câu E (C B A D) và F (C A D B) với **cụm diễn đạt lại tô vàng** (exhausted = very tired, a fortune = a lot of money…) |
| | `U03-reading-2` (4:12, 8 chương) | Ba quảng cáo tuyển dụng, nối với mô tả (d b a), câu 4–9 tô cụm từ (C A B C B A — **Answer key**), Exam tip đoán và tìm bằng chứng, 5 từ vựng |
| Writing | `U03-writing-1` (4:10, 7 chương) | Register là gì, VF / QF / INF cho 7 loại thư, nối 8 cách nói trang trọng – thân mật, dấu hiệu văn phong, cùng một tin viết hai kiểu |
| | `U03-writing-2` (5:40, 8 chương) | Công ty ở quảng cáo B cần người thế nào, thư nháp của Ahmed, vị trí 5 mẹo, sửa 6 chỗ quá thân mật, **thư hoàn chỉnh theo Answer key** (Writing 2D, 2 trang), 6 cụm từ thư xin việc |
| Consolidation | `U03-consolidation` (5:40, 7 chương) | Lời khuyên Phần 2 (B B A A A A), thẻ đề, **cách hỏi giám khảo** (Track 34 đọc lại), nói 1 phút, 6 cụm hai từ, trọng âm 10 từ (Track 36), sửa 8 lỗi |
| Exam practice | `U03-exam-listening` (6:47, 9 chương) | Làm việc tại nhà, Exam tip và Question-type tip, câu 1–2 (b c), chọn 6 trong 10 (A C D E G I) và vì sao loại B F H J — **Track 37 đọc lại bằng bốn giọng** (Mai, Tom = Simon, Jerry `am_liam`), phụ đề ẩn khi nghe |
| | `U03-exam-reading` (4:13, 8 chương) | "The Worst Job I Ever Had": câu 1–8 (C A D A B D B C) tô cụm diễn đạt lại, câu 9–12 ≤ 2 từ (saved, home, became busier, was late), từ khóa |

Đáp án không có trong Answer key đều ghi "suy ra" / "gợi ý" trong video và đầu kịch bản.

### Công cụ `lesson_video`

| Thêm / sửa | Cách làm |
|---|---|
| `image.grid` | Dải `grid` tranh bằng nhau nằm ngang (thường gặp trong sách) được cắt và xếp lại thành 2 hàng — tranh trong video to gấp đôi |
| Phương án `mcq` dài | Xuống tối đa hai dòng (chữ ≥ 18) thay vì thu nhỏ; số dòng tính theo chữ đậm nên ô không đổi cỡ khi mở đáp án |
| `passage` dài | Giữ chữ ≥ 19: nếu không vừa thì các đoạn không đang giảng thu gọn còn 2 dòng (hoặc 1) kèm "…", đoạn đang giảng hiện đủ |
| `mark` | Tô cả cụm bị ngắt sang dòng sau (dò trên cả đoạn rồi chia theo dòng) |

### File thêm

| File | Vai trò |
|---|---|
| `books/ielts_target_5_0/lessons/U03-*.yaml`, `U03-*.mp4` (11 cặp) | Kịch bản và video Unit 3 |

### File sửa

| File | Thay đổi |
|---|---|
| `agents/lesson_video/script.py` | `ImageRef.grid` |
| `agents/lesson_video/slides.py` | Xếp lưới ảnh; `mcq` hai dòng; `passage` thu gọn đoạn, tô cụm qua dòng |
| `agents/tests/test_lesson_video.py` | +1 test lưới ảnh / mcq dài / passage dài; độ phủ Unit 1–3 trên sách thật |
| `books/ielts_target_5_0/lessons/lessons.json` | Thêm 11 mục Unit 3 |
| `tests/web/book-core.test.mjs`, `tests/web/book.e2e.mjs` | Unit 3: 11 video, 6 nhóm theo thứ tự sách; nút "a letter of application" mở phiên Writing có 2 video |
| `docs/agent-hoc-tap/06-video-bai-giang.md` | Bảng độ phủ Unit 3, 11 dòng lịch sử, mẹo bố cục mới, cách đọc mới, **kế hoạch Unit 4** (OCR trang PDF 47–58) |
| `web/app.template.html` | Mô tả file 06 |
| `agents/README.md`, `docs/agent-hoc-tap/04-checklist.md`, `README.md` (thư mục docs) | `image.grid`; task P2-43; trạng thái |
| `web/index.html`, `web/ielts-companion.html` | Bản dựng lại |

Không xóa file nào. Video Unit 1–2 giữ nguyên (bố cục các cảnh chúng dùng không đổi đáng kể).

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `cd agents && python -m pytest -q` | 57 passed (hồi quy: 36 kịch bản khớp `lessons.json`; độ phủ Unit 1–3 đủ sáu phần; +1 test lưới ảnh / mcq hai dòng / passage thu gọn) |
| `node --test "tests/web/*.test.mjs"` | 13 passed (Unit 3: 11 video, 6 nhóm đúng thứ tự sách) |
| `node tests/web/book.e2e.mjs` | 14/14 bước OK (bước mới: thẻ Unit 3 có 11 video, nút Writing 2 mở phiên có `U03-writing-1`, `U03-writing-2`) |
| `ffprobe` / `volumedetect` / khung hình trích từ MP4 | 11 video, tổng 1:09:08, 95 chương; tiếng trung bình −16,9 đến −19,2 dB, đỉnh ≤ −0,4 dB; khung hình lưới ảnh 2×2, "Track 33 · extract 1", đáp án mcq tô xanh, thư hai trang ≈ 152 từ, bài đọc thu gọn đoạn và tô cụm qua dòng đều đúng |
| Xem trước (`--engine silent`) + soát cách đọc | Sửa trước khi dựng: phương án mcq bị cắt (hai dòng), chữ bài đọc quá nhỏ (thu gọn đoạn), tranh quá nhỏ (`grid`), "a.s.a.p." / "Unit 3" / chữ cái rời đọc sai (viết lại trong `say`) |

### Còn treo

- Unit 4 trở đi (kế hoạch ở file 06 mục 8).

---

## Đợt 11 — 06/10/2026: video Unit 1 Listening và Reading; bỏ Workbook

Nhánh `claude/gallant-ramanujan-ym30oy` đặt lại từ `main` tại `e973c3f` (đã merge PR #11).

### Yêu cầu

Làm video Unit 1 Listening và Reading; bỏ qua Workbook vì không có sách này — tập trung vào Course Book hiện tại;
xong thì tạo PR.

### Đã làm

| Video | Nội dung |
|---|---|
| `U01-listening-1` Listening 1: listening for specific information (6:32, 7 chương) | **A** đoán loại thông tin còn thiếu — nối 10 câu với a–j (g h e b j i c f a d, suy ra từ chữ quanh chỗ trống) · **B** câu nào viết hoa, câu nào viết số · **C** phát nguyên **Track 5** để kiểm tra dự đoán · **D** phát lại **từng câu** của Track 5 (mốc `start` / `end` lấy bằng ffmpeg silencedetect) rồi chữa ngay: Ocean, 1984, 0207 389 152, Henderson, 320, Green, four, twenty years, Manchester, April 17 (theo Tapescript) · tổng kết |
| `U01-listening-2` Listening 2: practising listening for specific information (6:36, 8 chương) | Exam tip phần 1 bài thi Nghe · đọc phiếu và đoán · phát nguyên **Track 7** (Greg gọi Maggie kiểm tra dữ liệu nhân viên) · đáp án theo **Answer key**: Austin, 110, 47, three children, 2003, Moore, Cedar, 650396, 22, single — kèm câu nghe được và cách đánh vần tên · tự đánh giá, Question-type tip · address / age / marital status |
| `U01-reading-1` Reading 1: skimming (4:34, 7 chương) | Exam tip nguồn văn bản · **A** nối 6 văn bản (ảnh cắt từ trang sách) với nguồn: E A B F D C · **B** đọc lướt bằng hình, hình thức, từ khóa, dòng đầu – cuối · Exam tip mục đích · **C** C A F B D E · **D** quickly, general, before, slowly (đáp án suy ra, có giải thích) |
| `U01-reading-2` Reading 2: practise skimming (3:52, 7 chương) | Đọc sáu nguồn trước · nối văn bản A–C và D–F (hai ảnh cắt từ hai trang) theo **Answer key**: 1 B · 2 D · 3 E · 4 C · 5 A · 6 F · tự đánh giá · 6 từ trong ngữ cảnh (gets better, goes up, how you see things, person, gets married, are hurt) |

Thẻ Unit 1 trong tab Sách: **13 video trong 6 nhóm** (Speaking & Vocabulary · Listening · Reading · Writing ·
Consolidation · Exam practice). Unit 1 và Unit 2 đủ video cho mọi phần có trang trong Course Book (25 video).

**Workbook:** bỏ hẳn — P2-36 đóng ("bỏ"), hồ sơ [06-video-bai-giang.md](06-video-bai-giang.md) ghi rõ phạm vi chỉ
Course Book và file nghe đi kèm; các chỗ sách ghi "go to Workbook page …" bỏ qua.

### Công cụ

| Sửa | Cách làm |
|---|---|
| Ô gợi ý câu điền từ | Rộng 166 px như cũ, nới tới 420 px khi có gợi ý dài ("what you do at work / how you see things") thay vì thu nhỏ rồi cắt chữ |

Không thêm kiểu cảnh mới: Listening dùng lại dòng `track` (đợt 10) với `start` / `end` để phát lại từng câu.

### File thêm

| File | Vai trò |
|---|---|
| `books/ielts_target_5_0/lessons/U01-listening-1.yaml`, `.mp4` | Kịch bản và video Listening 1 |
| `books/ielts_target_5_0/lessons/U01-listening-2.yaml`, `.mp4` | Kịch bản và video Listening 2 |
| `books/ielts_target_5_0/lessons/U01-reading-1.yaml`, `.mp4` | Kịch bản và video Reading 1 |
| `books/ielts_target_5_0/lessons/U01-reading-2.yaml`, `.mp4` | Kịch bản và video Reading 2 |

### File sửa

| File | Thay đổi |
|---|---|
| `agents/lesson_video/slides.py` | Ô gợi ý nới rộng theo gợi ý dài nhất |
| `agents/tests/test_lesson_video.py` | Test độ phủ trên sách thật: Unit 1 và Unit 2 đủ sáu phần có video, phiên ôn unit thì không |
| `books/ielts_target_5_0/lessons/lessons.json` | Thêm 4 mục Unit 1 |
| `tests/web/book-core.test.mjs`, `tests/web/book.e2e.mjs` | Unit 1: 13 video, 6 nhóm theo thứ tự sách |
| `docs/agent-hoc-tap/06-video-bai-giang.md` | Phạm vi chỉ Course Book; bảng độ phủ Unit 1 mới; 4 dòng lịch sử; cách lấy mốc phát lại từng câu |
| `docs/agent-hoc-tap/04-checklist.md`, `README.md` (thư mục docs) | Task P2-42; P2-36 (Workbook) đóng — bỏ; trạng thái |
| `web/index.html`, `web/ielts-companion.html` | Bản dựng lại |

Không xóa file nào. Video cũ giữ nguyên.

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `cd agents && python -m pytest -q` | 56 passed (hồi quy: 25 kịch bản khớp `lessons.json`; độ phủ Unit 1–2 đủ sáu phần) |
| `node --test "tests/web/*.test.mjs"` | 13 passed (Unit 1: 13 video, 6 nhóm đúng thứ tự sách) |
| `node tests/web/book.e2e.mjs` | 13/13 bước OK (thẻ Unit 1 có 13 video, 6 nhóm) |
| `ffprobe` / `volumedetect` / khung hình trích từ MP4 | 4 video, tổng 21:34, 29 chương; tiếng trung bình −17,4 đến −18,0 dB, đỉnh ≤ −0,7 dB; khung "Track 5 · sentence 3" đúng câu đang phát lại |
| Xem trước (`--engine silent`) + soát cách đọc | Sửa trước khi dựng: ô gợi ý cắt chữ (nới rộng), chi tiết "a week later" không có trong bài (bỏ) |

### Còn treo

- Unit 3 trở đi (kế hoạch ở file 06 mục 7).

---

## Đợt 10 — 06/10/2026: 12 video Unit 2; phát file nghe của sách trong video

Nhánh `claude/gallant-ramanujan-ym30oy` đặt lại từ `main` tại `a55277e` (đã merge PR #10).

### Yêu cầu

Tiếp tục làm video cho Unit 2, xong thì tạo PR.

### Đã làm

Làm theo hồ sơ [06-video-bai-giang.md](06-video-bai-giang.md) (kế hoạch Unit 2 viết ở đợt 9). Khác kế hoạch: phần
**Listening** đợt 9 định để sau vì công cụ chưa phát được file nghe của sách — đợt này thêm dòng `track` nên làm luôn
(3 video); **Reading** tách hai video và dùng cảnh mới `passage` để dạy dò tìm. Unit 2 có video cho **mọi phần có
trang sách**.

| Phần | Video | Nội dung |
|---|---|---|
| Speaking & Vocabulary | `U02-speaking-1` (8:48, 12 chương) | Chính tả 8 môn học (đánh vần từng chữ), nghĩa từng môn, đuôi -ics, nối 6 tranh (gợi ý), kể về trường cũ, Grammar check quá khứ đơn (learned, studied, decided, stopped; knew, read, thought, taught, chose), *Watch out!* (didn't + nguyên mẫu, did you…?, had to), đuôi -ed /t/ /d/ /ɪd/ (Track 13), đến lượt bạn |
| | `U02-speaking-2` (8:02, 11 chương) | Track 14 không có file nghe → Emma (giám khảo), Tom (Speaker 1), **Mai** (Speaker 2, giọng `af_bella`) đọc lại, phụ đề ẩn; chọn câu trả lời hay hơn (2, 1, 2 — gợi ý) và vì sao; trả lời + lý do + chi tiết; Vocabulary 2 P/N 10 câu; cụm từ enjoy / keen on / prefer A to B / boring; bài nói mẫu của Mai; đến lượt bạn |
| Listening | `U02-listening-1` (5:20, 6 chương) | -teen / -ty, *and* sau hundred, **phát Track 15, 16, 17** của sách, viết 8 số (18, 80, 96, 120, 243, 531, 852, 984), số hàng nghìn |
| | `U02-listening-2` (8:35, 8 chương) | Sắp chữ thành 12 tháng, trọng âm tên tháng (**Track 18**), 15 số thứ tự (**Track 19**), hai cách đọc ngày (**Track 20**), đọc ngày theo hai cách, nghe – viết 4 ngày (**Track 21**: 2 June, 21 November, 17 July, 31 August), trả lời bằng ngày |
| | `U02-listening-3` (7:12, 8 chương) | Đọc trước 12 câu, **phát nguyên Track 22** (cuộc gọi đăng ký khóa nhiếp ảnh), đáp án theo Answer key kèm câu nghe được, bẫy 96/69 và ba khóa học, tự đánh giá, course / class / lesson |
| Reading | `U02-reading-1` (5:40, 9 chương) | Đọc lướt 5 trích đoạn học lái xe, **dò tìm với từ khóa tô vàng ngay trên bài** (two hours, over 21, £38, about 40 minutes, 'L' plates), đúng / sai F F F T, định nghĩa scanning, skimming ≠ scanning |
| | `U02-reading-2` (5:33, 8 chương) | Emma đọc trang web "Swimming – safe and fun!" (2 trang), nối tranh (C, A, B — gợi ý), 6 câu trả lời ngắn có tô từ khóa (theo Answer key Reading 2B), Exam tip lấy từ trong bài, 4 danh từ và 4 cặp tính từ – danh từ |
| Writing | `U02-writing-1` (5:48, 10 chương) | Exam tip phần 1 bài thi Viết, ba phần của thư (mục đích → tình huống → điều muốn), độ dài từng phần, quảng cáo khóa tiếng Anh thương mại cắt từ trang sách với 4 lời hứa ✗, chọn câu mở đầu tốt nhất (câu 2) và vì sao ba câu kia sai, viết câu mở đầu cho 3 tình huống |
| | `U02-writing-2` (6:08, 9 chương) | Câu chủ đề 4-1-2-3 (Answer key 3A), lời hứa → thực tế, học viên muốn hoàn 50%, xóa 5 từ thừa (to, was, the, that, am — Answer key 4B), **thư phàn nàn hoàn chỉnh 228 từ đọc thành tiếng (2 trang)**, 6 cụm từ cho thư phàn nàn |
| Consolidation | `U02-consolidation` (6:19, 10 chương) | Từ để hỏi (Track 23), Track 23 đọc lại và cách trả lời, đến lượt bạn, 8 môn học, have / fail / pass / apply / do, *Watch out!* do homework / take a test, trọng âm 7 từ (Track 25), sửa 6 lỗi |
| Exam practice | `U02-exam-reading` (6:43, 8 chương) | Exam tip bài thi Đọc (3 phần, 4–6 bài, 40 câu, 60 phút), cách làm, Emma đọc "Are A Levels Just Too Easy?" (2 trang), câu 1–7 (B D A C B D C), 8–12 (10%, more than 20%, five, three, the long jump), từ khóa |
| | `U02-exam-writing` (6:12, 10 chương) | Đúng / sai 8 câu về bài thi Viết phần 1, đề thư gửi Learn Fast Driving School, chia 20 phút (3 + 3 + 11 + 3), dàn ý 5 đoạn, **thư mẫu Terry Black theo Answer key (2 trang)**, từ nối, bảng soát lỗi 3 phút |

Thẻ Unit 2 trong tab Sách: 12 video trong 6 nhóm (Speaking & Vocabulary · Listening · Reading · Writing ·
Consolidation · Exam practice). Đáp án không có trong Answer key đều ghi "gợi ý" trong video và đầu kịch bản.

### Công cụ `lesson_video`

| Thêm / sửa | Cách làm |
|---|---|
| Phát file nghe của sách | Dòng `{track: U02-L2A, note: "Track 22 · Listening 2A", start, end}`: `timeline` cắt đoạn bằng ffmpeg, chuẩn hóa đỉnh như giọng đọc, ghép vào dải tiếng; thanh phụ đề hiện nút ▶ và nhãn; `check` báo mã file sai, thiếu file, `end` vượt độ dài |
| Cảnh `passage` | Bài đọc trên màn hình (phía trên phụ đề), nhãn đầu đoạn, ghi chú lề; dòng thoại `mark: [cụm từ]` tô vàng cụm từ trong đoạn `focus` (giữ tới khi đổi đoạn); `mark` ngoài cảnh passage bị chặn |
| Thư chia hai trang | Trường cảnh `words` giữ số từ của cả lá thư khi chia hai cảnh `letter` (chữ to hơn) |
| Bố cục | Câu điền từ dài tự thu nhỏ cho vừa một dòng; chữ gợi ý (`hint`) co cho vừa ô; đáp án ✓ / ✗ trong cảnh `match` dùng phông có ký hiệu |

### File thêm

| File | Vai trò |
|---|---|
| `books/ielts_target_5_0/lessons/U02-*.yaml`, `U02-*.mp4` (12 cặp) | Kịch bản và video Unit 2 |

### File sửa

| File | Thay đổi |
|---|---|
| `agents/lesson_video/script.py` | Kiểu `passage`; dòng `mark`, `track`, `start`, `end` (một dòng là câu thoại, khoảng lặng hoặc đoạn nghe); trường cảnh `words`; `check` kiểm file nghe |
| `agents/lesson_video/timeline.py` | `build(…, book_dir)`; `_decode` (ffmpeg); khung hình có `mark`, `audio` |
| `agents/lesson_video/slides.py` | `_k_passage`; phụ đề khi phát file nghe; `words`; thu nhỏ câu điền từ dài, chữ gợi ý; phông ký hiệu cho ✓/✗ |
| `agents/lesson_video/cli.py` | Truyền thư mục sách cho `timeline.build` |
| `agents/tests/test_lesson_video.py` | +9 test: passage / mark / track (file wav tạo trong test), `check` báo file nghe sai, 5 kịch bản sai bị chặn, thư chia trang |
| `books/ielts_target_5_0/lessons/lessons.json` | Thêm 12 mục Unit 2 |
| `tests/web/book-core.test.mjs`, `tests/web/book.e2e.mjs` | Unit 2: 12 video, 6 nhóm theo thứ tự sách; nút Listening mở phiên Listening có 3 video |
| `docs/agent-hoc-tap/06-video-bai-giang.md` | Bảng độ phủ Unit 2, lịch sử 21 video, quy trình có file nghe, kiểu cảnh `passage`, cách đọc mới, **kế hoạch Unit 3** (OCR trang PDF 35–46) |
| `web/app.template.html` | Mô tả file 06 |
| `agents/README.md`, `docs/agent-hoc-tap/04-checklist.md`, `README.md` (thư mục docs) | Kiểu cảnh, dòng `track`; task P2-41; trạng thái |
| `web/index.html`, `web/ielts-companion.html` | Bản dựng lại |

Không xóa file nào. Video Unit 1 giữ nguyên.

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `cd agents && python -m pytest -q` | 56 passed (kể cả hồi quy: 21 kịch bản khớp `lessons.json`, độ phủ Unit 1) |
| `node --test "tests/web/*.test.mjs"` | 13 passed (Unit 2: 12 video, 6 nhóm đúng thứ tự sách) |
| `node tests/web/book.e2e.mjs` | 13/13 bước OK (thêm bước Unit 2: 12 video, nút Listening mở phiên có 3 video) |
| `ffprobe` / `volumedetect` / khung hình trích từ MP4 | Tổng 1:20:22, 109 chương; thời lượng khớp lời thoại; tiếng trung bình −17,5 đến −19,7 dB, đỉnh ≤ −0,1 dB; đoạn phát file nghe của sách (đo ở Listening 1) đỉnh ngang giọng đọc, trung bình thấp hơn 3–4 dB vì bản ghi có khoảng nghỉ để nhắc lại |
| Xem trước từng cảnh (`--engine silent`) + soát cách đọc bằng phonemizer | Sửa trước khi dựng: chữ gợi ý tràn ô, thư 228 / 218 từ chữ quá nhỏ (chia hai trang), "A levels", "part A", "a.m." đọc sai, ✗ không có trong phông |

### Còn treo

- Unit 1 Listening và Reading chưa có video (công cụ đã sẵn sàng).
- Workbook vẫn thiếu (P2-36): Unit 1 trang 6, Unit 2 trang 8.

---

## Đợt 9 — 06/10/2026: video Unit 1 Consolidation và Exam practice; hồ sơ video bài giảng

Nhánh `claude/gallant-ramanujan-ym30oy` đặt lại từ `main` tại `e789ae0` (đã merge PR #9).

### Yêu cầu

Làm video hướng dẫn cho Consolidation và Exam practice để xong Unit 1; đóng gói lịch sử làm video của tất cả các
phần (phần nào có video, phần nào không) làm căn cứ cho Unit 2; xong thì tạo PR.

### Đã làm

| Việc | Cách làm |
|---|---|
| **Consolidation** (6:52, 10 chương, 5,5 MB) | **Speaking A** ba câu hỏi về Phần 1 bài thi Nói (4–5 phút, khoảng một phần ba của 11–14 phút, câu hỏi về chủ đề quen thuộc) · **B** câu dễ / khó, Tom trả lời mẫu ba câu khó (Japan, Nguyễn Thị Ánh Viên, thầy Long) · **C** sáu câu "Đến lượt bạn" có đếm ngược · **Vocabulary A** 7 câu điền từ gia đình · **B** dạng từ từ gốc (living, children, childhood, married, retirement) · **C** trọng âm theo **Tapescript Track 8**, nghe và nhắc lại · **Errors** sửa 8 câu (viết hoa tên riêng, a/an, have got, tuổi, were, I am writing to…) · tổng kết |
| **Exam practice: Listening** (7:08, 11 chương, 5,4 MB) | Đọc ghi chú trước, đoán loại từ · **Track 9 không có file nghe** trong bộ sách → Emma (lễ tân) và Tom (khách) **đọc lại đúng Tapescript**, chia ba đoạn theo nhóm câu; khi nghe, phụ đề chỉ hiện người nói và "Listen carefully…" · đáp án kèm câu nghe được: 1 Hunt, 2 two, 3 Manchester, 4 104 · 5 b, 6 c, 7 b (từ đồng nghĩa: conference = business, tiny = small; bẫy "football match") · 8 D, 9 B — lần theo lời chỉ đường trên **bản đồ cắt từ trang 20** · Question-type tip và mẹo nghe · bảng tự chấm 9 câu |
| **Exam practice: Reading** (5:40, 8 chương, 4,8 MB) | **A** đọc lướt một phút chọn chủ đề (1/2/3) → Emma đọc cả bài "Perspectives of work and job satisfaction" (đoạn đang đọc tô màu, từ khóa ở lề) → đáp án 3 và vì sao không phải 1, 2 · 6 từ khóa kèm ví dụ · **B** nối câu 1–5 với đoạn A–E: 1 C, 2 A, 3 E, 4 D, 5 B (mỗi đáp án kèm câu trong bài) · hai Question-type tip của sách + mẹo đọc · tổng kết |
| Mục lục video | Thẻ Unit 1 có **9 video trong 4 phần**, xếp theo thứ tự trong sách: Speaking & Vocabulary (3) · Writing (3) · Consolidation (1) · Exam practice (Listening, Reading). Trước đây nhóm xếp theo thứ tự chữ cái của `lessons.json` nên Consolidation sẽ đứng đầu |
| Công cụ | Kiểu cảnh **`mcq`** (thẻ mỗi câu, phương án đúng tô xanh, `keys` để dùng nhãn 1/2/3); **`blanks` dạng câu** (`q` chứa `___`, `hint` = từ gốc ở lề phải, dấu câu dính sát chỗ trống); trường cảnh **`hide_text`** và **`roles`**; ô mẹo và thẻ trắc nghiệm cao vừa nội dung; nhãn người đọc của cảnh `letter` đổi thành "đang đọc thành tiếng" (dùng cho cả bài đọc) |
| **Hồ sơ video** | [06-video-bai-giang.md](06-video-bai-giang.md): bảng độ phủ Unit 1, phần chưa có video và vì sao (Listening — chưa chèn được audio sách vào video; Reading; Ôn unit; Workbook), lịch sử 9 video, quy trình 9 bước, danh mục 14 kiểu cảnh, bảng cách đọc `say` (đã kiểm bằng phonemizer của Kokoro), lỗi đã gặp, **kế hoạch Unit 2** theo từng phần (tên mục lấy bằng OCR trang PDF 23–34). Lệnh mới `python -m lesson_video coverage` in lại bảng độ phủ |

### File thêm

| File | Vai trò |
|---|---|
| `books/ielts_target_5_0/lessons/U01-consolidation.yaml`, `.mp4` | Kịch bản và video Consolidation |
| `books/ielts_target_5_0/lessons/U01-exam-listening.yaml`, `.mp4` | Kịch bản và video Exam practice: Listening |
| `books/ielts_target_5_0/lessons/U01-exam-reading.yaml`, `.mp4` | Kịch bản và video Exam practice: Reading |
| `agents/lesson_video/coverage.py` | Bảng độ phủ video theo unit (book.json + lessons.json + kịch bản chưa dựng) |
| `docs/agent-hoc-tap/06-video-bai-giang.md` | Hồ sơ video bài giảng và kế hoạch Unit 2 |

### File sửa

| File | Thay đổi |
|---|---|
| `agents/lesson_video/script.py` | Kiểu `mcq`, `mcq_keys`; `hide_text`, `roles` (kiểm người nói); mô tả `blanks` dạng câu |
| `agents/lesson_video/slides.py` | `_k_mcq`, `_blank_sentences`; phụ đề ẩn lời trong cảnh nghe, nhãn vai theo `roles`; ô mẹo / thẻ cao vừa nội dung |
| `agents/lesson_video/cli.py` | Lệnh `coverage` |
| `agents/tests/test_lesson_video.py` | +9 test: kiểu cảnh luyện đề dựng và vẽ được, 6 kịch bản sai bị chặn, bảng độ phủ, độ phủ Unit 1 trên sách thật |
| `books/ielts_target_5_0/lessons/lessons.json` | Thêm 3 mục |
| `web/src/book/core.js`, `ui.js` | `groupLessons(lessons, order)`: nhóm video theo thứ tự phần trong `book.json` |
| `web/app.template.html` | File 06 trong tab Kế hoạch (nhóm "Agent học tập") |
| `tests/web/book-core.test.mjs`, `tests/web/book.e2e.mjs` | Unit 1 có 9 video, 4 nhóm theo thứ tự sách; nút "Exam practice: Listening" mở phiên Consolidation & Exam practice có 3 video |
| `agents/README.md`, `web/README.md`, `CLAUDE.md`, `docs/agent-hoc-tap/04-checklist.md`, `README.md` (thư mục docs) | Kiểu cảnh mới, lệnh `coverage`, quy ước làm video; task P2-39, P2-40; trạng thái |
| `web/index.html`, `web/ielts-companion.html` | Bản dựng lại |

Không xóa file nào. Sáu video cũ giữ nguyên (bố cục các kiểu cảnh chúng dùng không đổi; nếu dựng lại, nhãn người đọc trong cảnh thư sẽ là "đang đọc thành tiếng").

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `cd agents && python -m pytest -q` | 48 passed |
| `node --test "tests/web/*.test.mjs"` | 13 passed |
| `node tests/web/book.e2e.mjs` | 12/12 bước OK (Unit 1 có 9 video, 4 nhóm theo thứ tự sách; nút Exam practice mở đúng phiên) |
| `ffprobe` / `volumedetect` / khung hình trích từ MP4 | Thời lượng khớp lời thoại; chương 10 / 11 / 8; tiếng trung bình -18,0 / -17,4 / -17,4 dB, đỉnh ≤ -0,6 dB |
| Xem trước từng cảnh bằng `--engine silent` + soát cách đọc bằng phonemizer của Kokoro | Sửa 3 chỗ trước khi dựng thật: câu đáp án quá dài (Errors 8), mẹo "IN-trests", "part A" đọc thành mạo từ |

### Còn treo

- Unit 1 Listening và Reading chưa có video (lý do và cách làm ở file 06, mục 1).
- Workbook vẫn thiếu (P2-36).

---

## Đợt 8 — 06/10/2026: sửa nút phóng to / thu nhỏ trang sách

Nhánh `claude/gallant-ramanujan-ym30oy` đặt lại từ `main` tại `79c9392` (đã merge PR #8).

### Yêu cầu

Nút phóng to / thu nhỏ hình trang bài học (trình xem PDF trong phiên học) chưa hoạt động.

### Nguyên nhân (đo trên Chromium thật)

| Màn hình | Trước khi sửa: bề ngang trang sau mỗi lần bấm + | Vì sao |
|---|---|---|
| Điện thoại 390 px, dpr 3 | 370 → 555 → 740 → 925 → 1110 px | Chạy, nhưng nút − không xuống dưới 100% |
| Laptop 1280 px, dpr 2 | 1260 → 1681 → 1681 → 1681 px (kẹt) | Cỡ hiển thị tính từ độ phân giải canvas, mà độ phân giải bị chặn ở ~16 triệu điểm ảnh (trần của Safari iOS) |
| Mọi màn hình | − ở mức đầu không làm gì | Mức nhỏ nhất là 100% (vừa khung) — không thu nhỏ được để xem trọn trang |

### Đã làm

| Việc | Cách làm |
|---|---|
| Mức phóng | 50%, 75%, **100% (vừa bề ngang khung)**, 125%, 150%, 200%, 250%, 300%; nút giữa hiện mức đang dùng ("100%"), bấm để về vừa khung; nút − / + mờ khi tới giới hạn; phím `+` `-` `0` |
| Cỡ hiển thị tách khỏi độ phân giải | Bề ngang trang = vừa khung × mức phóng (luôn đúng); chỉ độ phân giải canvas có trần 16 triệu điểm ảnh — ở mức rất lớn trên màn hình nét cao ảnh hơi mềm nhưng vẫn phóng được |
| Mượt hơn | Bấm là đổi cỡ ngay bằng CSS và giữ điểm giữa khung nhìn, rồi vẽ lại trang vào canvas mới và thay vào khi xong (không chớp trắng, không hiện "Đang mở trang…", không nhảy về đầu trang); lật trang vẫn giữ mức phóng |

Sau khi sửa: laptop dpr 2 → 1260 → 1575 → 1890 → 2520 → 3150 px; thu nhỏ 945 px (75%), 630 px (50%, thấy gần trọn trang).

### File sửa

| File | Thay đổi |
|---|---|
| `web/src/book/ui.js` | `openViewer`: bảng mức phóng, `setZoom`, `paintZoom`, nhãn %, phím tắt; `draw(keepView)` tính cỡ hiển thị theo mức phóng, vẽ vào canvas mới rồi thay |
| `web/src/book/book.css` | Kiểu nút mức phóng |
| `tests/web/book.e2e.mjs` | Bước xem trang sách: phóng 150% (bề ngang > 1,45×), thu 50% (< 0,55×, nút − mờ), về vừa khung |
| `web/README.md`, `docs/agent-hoc-tap/04-checklist.md`, `README.md` (thư mục docs) | Mô tả phóng to / thu nhỏ; task P2-38; trạng thái |
| `web/index.html`, `web/ielts-companion.html` | Bản dựng lại |

Không thêm, không xóa file nào.

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `cd agents && python -m pytest -q` | 39 passed |
| `node --test "tests/web/*.test.mjs"` | 13 passed |
| `node tests/web/book.e2e.mjs` | 12/12 bước OK (có kiểm tra phóng to / thu nhỏ) |
| Đo tay bằng Playwright ở 390 px dpr 3, 1280 px dpr 2 và dpr 1 | Cỡ trang đổi đúng mọi mức, không lỗi JS |

---

## Đợt 7 — 06/10/2026: video Unit 1 Vocabulary 1–3; mục lục video theo từng phần

Nhánh `claude/gallant-ramanujan-ym30oy` đặt lại từ `main` tại `dfd0d51` (đã merge PR #7).

### Yêu cầu

Unit 1 thiếu phần Vocabulary 1, 2, 3 (sách in trang 11): làm một video hướng dẫn cả ba bài, đọc đáp án và thêm ví dụ
theo chủ đề; thêm mục còn thiếu vào menu; xong thì tạo PR.

### Đã làm

| Việc | Cách làm |
|---|---|
| **Vocabulary 1–3: family, stages of life, key words** (8:24, 12 chương, 7,0 MB) | **1A** nghe – chép 10 từ (Emma đọc, đếm ngược 4 giây mỗi từ), rồi Tom đọc đáp án và mẹo chính tả: father, mother, brother, sister, grandfather, son, daughter, aunt, uncle, cousin — **đáp án theo Tapescript Track 3** (sách in trang 277) · **Pronunciation check**: âm /ʌ/ trong mother, brother, son, uncle, cousin, husband… · **2A** gắn tranh: a retirement, b childhood, c death, d middle age, e birth, f adolescence (đáp án gợi ý) · **2B** thứ tự: birth → childhood → adolescence → middle age → retirement → death (+ adulthood) · thêm ví dụ dạng từ: be born, a teenager, an adult, middle-aged, retire/retired, die · **3A** sáu từ khóa (parents, relatives, retired, teenagers, children, adult) và 6 câu trả lời mẫu của Tom · Watch out (childs, he is teenager, where did you born, is retire) · **câu trả lời mẫu "Tell me about your family"** dùng từ của cả ba bài · bài về nhà: vẽ cây gia đình |
| Menu còn thiếu | Thẻ unit trong tab Sách nay là **mục lục video theo từng phần**: "Speaking & Vocabulary: ▶ Speaking 1 · ▶ Speaking 2 · ▶ Vocabulary 1–3", "Writing: ▶ Writing 1 · ▶ Writing 2 · ▶ Writing 3". Video Vocabulary gắn vào hoạt động `U01-speaking-vocab` (phiên 1), nên trong phiên học có 3 video |
| Công cụ | Kiểu cảnh `blanks` (ô trống đánh số, mở dần, mẹo chính tả); mục của `order` có thể ẩn chữ cái (`label: ""`); cảnh `letter` chừa một hàng cho nhãn người đọc khi dòng đầu dài (bài nói mẫu không có lời chào) |

### File thêm

| File | Vai trò |
|---|---|
| `books/ielts_target_5_0/lessons/U01-vocabulary.yaml` | Kịch bản video Vocabulary 1–3 |
| `books/ielts_target_5_0/lessons/U01-vocabulary.mp4` | Video 1280×720, H.264 + AAC, có chương, tiếng chuẩn -16 LUFS |

### File sửa

| File | Thay đổi |
|---|---|
| `agents/lesson_video/script.py`, `slides.py` | Kiểu cảnh `blanks`; `label` cho `order`; nhãn người đọc trong cảnh `letter` không đè chữ; chữ phụ "đang đọc bài mẫu" |
| `agents/tests/test_lesson_video.py` | +1 test: `blanks` và `order` không chữ cái dựng, vẽ được, reveal sai bị chặn |
| `books/ielts_target_5_0/lessons/lessons.json` | Thêm mục Vocabulary |
| `web/src/book/core.js` | `groupLessons` (gom video theo hoạt động) |
| `web/src/book/ui.js`, `book.css` | Thẻ unit: mỗi phần một hàng nhãn + nút video |
| `tests/web/book-core.test.mjs`, `tests/web/book.e2e.mjs` | `groupLessons`; Unit 1 có 6 video, hai nhóm "Speaking & Vocabulary", "Writing"; phiên Speaking & Vocabulary có 3 video; mở video Writing theo tên nút |
| `agents/README.md`, `web/README.md`, `docs/agent-hoc-tap/04-checklist.md`, `README.md` (thư mục docs) | Kiểu cảnh mới; mục lục video; task P2-37; trạng thái |
| `web/index.html`, `web/ielts-companion.html` | Bản dựng lại |

Không xóa file nào. Các video cũ không cần dựng lại (cảnh thư của Writing mở bằng lời chào ngắn nên bố cục không đổi).

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `cd agents && python -m pytest -q` | 39 passed |
| `node --test "tests/web/*.test.mjs"` | 13 passed |
| `node tests/web/book.e2e.mjs` | 12/12 bước OK |
| `ffprobe` / `volumedetect` / khung hình trích từ MP4 | Thời lượng khớp lời thoại, 12 chương; tiếng trung bình -18,2 dB, đỉnh -0,8 dB |

---

## Đợt 6 — 06/10/2026: video Unit 1 Writing 3; Workbook trang 6

Nhánh `claude/gallant-ramanujan-ym30oy` đặt lại từ `main` tại `1d204cc` (đã merge PR #6).

### Yêu cầu

Tạo video hướng dẫn học và giải bài Writing 3 (sách in trang 18); hướng dẫn tới Workbook trang 6 để giải các bài tập
Workbook; xong thì tạo PR.

### Đã làm

| Việc | Cách làm |
|---|---|
| **Writing 3: organizing points in a personal letter** (8:30, 10 chương, 7,6 MB) | 9 từ mới (host family, appearance, personality, outgoing, generous, stubborn…) · **Bài A**: chọn ý cho thư giới thiệu bản thân gửi gia đình ở Anh (nên viết / bỏ qua hoặc một câu — bài mở, nói rõ không có một đáp án duy nhất) · **Bài B**: Tom đọc thư của Bruno (còn trống lời chào, lời kết), rồi sắp xếp 9 ý theo thứ tự xuất hiện (tên → tuổi → nơi ở → gia đình → việc học → sở thích → âm nhạc → tính cách → lý do học tiếng Anh; Bruno không nói ngoại hình, món ăn) · cách Bruno gom ý thành 4 đoạn · **Bài C**: Dear Mr and Mrs Gray … Best wishes / Kind regards (Yours sincerely đúng nhưng hơi trang trọng; không dùng Yours faithfully, Love, Hi) và đọc lại thư đã điền · **Thư mẫu của Lan** (sinh viên Việt Nam, 156 từ) cùng dạng đề, chia đoạn như Bruno · cách làm bài viết Workbook trang 6 theo 5 bước |
| Workbook trang 6 | **Chưa giải được**: bộ sách đã nhập không có Workbook (`book.yaml › missing: [work-book, test-books]`). Video chỉ hướng dẫn cách làm bài viết mà sách in yêu cầu ("Go to Workbook page 6 for the writing task"), không đoán nội dung đề. Ghi task P2-36: cần file Workbook hoặc ảnh trang 6 |
| Gắn vào app | Hoạt động `U01-writing` nay có 3 video; thẻ Unit 1 có 5 nút video |

Đáp án bài A, B, C là gợi ý (Answer key không có Unit 1 Writing). Thư của Bruno là văn bản trong sách (trang 18).

### File thêm

| File | Vai trò |
|---|---|
| `books/ielts_target_5_0/lessons/U01-writing-3.yaml` | Kịch bản video Writing 3 |
| `books/ielts_target_5_0/lessons/U01-writing-3.mp4` | Video 1280×720, H.264 + AAC, có chương, tiếng chuẩn -16 LUFS |

### File sửa

| File | Thay đổi |
|---|---|
| `books/ielts_target_5_0/lessons/lessons.json` | Thêm mục Writing 3 |
| `tests/web/book-core.test.mjs`, `tests/web/book.e2e.mjs` | Unit 1 có 5 video; phiên Writing có 3 video |
| `agents/README.md`, `web/README.md`, `docs/agent-hoc-tap/04-checklist.md`, `README.md` (thư mục docs) | Ghi chú `body: false`; video Writing 1–3; task P2-35, P2-36; trạng thái |
| `web/index.html`, `web/ielts-companion.html` | Bản dựng lại |

Không xóa file nào. Mã `agents/lesson_video` không đổi.

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `cd agents && python -m pytest -q` | 38 passed (hồi quy: 5 kịch bản khớp `lessons.json`) |
| `node --test "tests/web/*.test.mjs"` | 13 passed |
| `node tests/web/book.e2e.mjs` | 12/12 bước OK |
| `ffprobe` / `volumedetect` / khung hình trích từ MP4 | Thời lượng khớp lời thoại, 10 chương; tiếng trung bình -17,4 dB, đỉnh -0,6 dB |

---

## Đợt 5 — 06/10/2026: video Unit 1 Writing 1 và Writing 2

Nhánh `claude/gallant-ramanujan-ym30oy` đặt lại từ `main` tại `da67bcb` (đã merge PR #5).

### Yêu cầu

Tạo hai video hướng dẫn cho Writing 1 và Writing 2 của Unit 1 (sách in trang 17–18); hướng dẫn xong thì mỗi video đọc
luôn một đoạn ví dụ; rồi tạo PR.

### Đã làm

| Video | Nội dung |
|---|---|
| **Writing 1: organizing your writing** (7:08, 12 chương, 6,3 MB) | Giới thiệu Task 1 (thư ≥ 150 từ, ~20 phút) · 8 từ mới · Exam tip · Bài A: sắp xếp 6 bước (c → a → e → f → d → b, đáp án gợi ý vì Answer key không có) · Bài B: chia 20 phút (1 + 2 + 1 + 2 phút chuẩn bị, 11 phút viết, 3 phút soát lỗi) · **Ví dụ đi qua đủ 6 bước** với đề "chuyển tới thành phố mới, viết thư cho bạn": đọc đề, ghi ý, chọn ý, dàn ý theo đoạn, **Tom đọc thư mẫu thân mật 160 từ**, soát lỗi · Tổng kết + bài về nhà |
| **Writing 2: types of letter / starting and ending letters** (7:58, 10 chương, 7,1 MB) | 9 từ mới · Bài A: 6 loại thư ↔ câu mở đầu A–F (1-D, 2-F, 3-E, 4-A, 5-B, 6-C, đáp án gợi ý) · Bài B: 6 cụm từ mở đầu, đếm ngược để viết lại theo trí nhớ · Bài C: cách kết 1–5 ↔ thư A–F (thư F không có cách kết → Yours sincerely) · Bài D: Yours faithfully / Yours sincerely, Best wishes / Regards, các cách kết thân mật · **Emma đọc thư mẫu trang trọng hỏi thông tin 154 từ** (Dear Sir/Madam … Yours faithfully) · Tổng kết + bài về nhà (viết lại cho Ms Taylor → Yours sincerely) |
| Gắn vào app | Hoạt động `U01-writing` (phiên 4 "Writing: học kỹ năng" và phiên 5 "Writing: chấm, viết lại"); thẻ Unit 1 nay có 4 nút video |
| Kiểu cảnh mới | `order` (sắp xếp: số thứ tự hiện dần, cột phải dựng thứ tự đúng), `timing` (thanh ngang chia phút, mở dần từng bước), `letter` (cả lá thư trên một trang, đoạn đang đọc tô màu, ghi chú vai trò từng đoạn ở lề, đếm từ, không có thanh phụ đề); dòng `read: <người nói>` đọc nguyên một đoạn thư (lấy cả `say` của đoạn); hàng của `pairs` được xuống hai dòng |

Giọng: Kokoro q8, Emma `af_heart`, Tom `am_michael` như đợt 4; cách đọc trong `say` soát lại với Kokoro
(Sir/Madam → "Sir or Madam", 150 → "a hundred and fifty", chữ cái A → `eigh`).

### File thêm

| File | Vai trò |
|---|---|
| `books/ielts_target_5_0/lessons/U01-writing-1.yaml`, `U01-writing-2.yaml` | Kịch bản hai video |
| `books/ielts_target_5_0/lessons/U01-writing-1.mp4`, `U01-writing-2.mp4` | Video 1280×720, H.264 + AAC, có chương, tiếng chuẩn -16 LUFS |

### File sửa

| File | Thay đổi |
|---|---|
| `agents/lesson_video/script.py` | Kiểu cảnh `order`, `timing`, `letter`; dòng `read`; kiểm tra `pos` 1…n, `read` chỉ trong cảnh letter kèm `focus`, cảnh letter không có `wait` |
| `agents/lesson_video/slides.py` | Vẽ ba kiểu cảnh mới; cảnh letter bỏ thanh phụ đề; ô chữ hai dòng cho `pairs`, `order` |
| `agents/tests/test_lesson_video.py` | +7 test: ba kiểu cảnh mới dựng và vẽ được, dòng `read` lấy đúng chữ và cách đọc, 6 kịch bản sai bị chặn |
| `books/ielts_target_5_0/lessons/lessons.json` | Thêm hai mục Writing |
| `tests/web/book-core.test.mjs`, `tests/web/book.e2e.mjs` | Unit 1 có 4 video; mở video Writing từ thẻ unit vào đúng phiên Writing |
| `agents/README.md`, `web/README.md`, `docs/agent-hoc-tap/04-checklist.md`, `README.md` (thư mục docs) | Kiểu cảnh mới; video Writing trong tab Sách; task P2-34; trạng thái |
| `web/index.html`, `web/ielts-companion.html` | Bản dựng lại |

Không xóa file nào.

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `cd agents && python -m pytest -q` | 38 passed |
| `node --test "tests/web/*.test.mjs"` | 13 passed |
| `node tests/web/book.e2e.mjs` | 12/12 bước OK |
| `ffprobe` / `volumedetect` / khung hình trích từ MP4 | Thời lượng khớp lời thoại, đủ chương; tiếng trung bình ~-18 dB, đỉnh dưới 0 dB; thư mẫu và các cảnh mới hiển thị đúng |

---

## Đợt 4 — 05/10/2026: giọng Kokoro cho video bài giảng

Nhánh `claude/gallant-ramanujan-ym30oy` đặt lại từ `main` tại `8dd99b8` (đã merge PR #4).

### Yêu cầu

Giọng Flite nghe dở; gợi ý giọng miễn phí khác. Người dùng chọn **Kokoro bản q8**.

### Đã làm

| Việc | Cách làm |
|---|---|
| Lấy model | Hugging Face bị chặn bởi chính sách mạng của môi trường cloud → dùng bản q8 trong gói npm `kokoro-q8-shards` (6 mảnh ghép lại, sha256 `fbae9257…a1478` khớp mã gói ghi; bản gốc là `model_quantized.onnx` của `onnx-community/Kokoro-82M-v1.0-ONNX`) và file giọng trong gói npm `kokoro-js` (thư mục `voices/`, 28 giọng tiếng Anh, ~0,5 MB mỗi giọng). Không commit model hay giọng: đặt ở `~/.cache/lesson_video/kokoro/` |
| Bộ đọc Kokoro | `tts.Kokoro` qua thư viện `kokoro-onnx` 0.6: đọc 24 kHz, giọng `b*` tách âm `en-gb`, còn lại `en-us`; tốc độ 0,9. `--engine auto` chọn Kokoro khi tìm thấy model + giọng (tham số, biến môi trường hoặc thư mục mặc định), không thì Flite và báo lý do |
| Chọn giọng | Video mẫu 53 giây với 4 cặp (bf_emma + am_michael · af_heart + am_michael · bf_emma + bm_george · af_bella + am_fenrir). Người dùng nghe mẫu và chọn **cặp 2**: Emma `af_heart` (nữ, giọng Mỹ), Tom `am_michael` (nam, giọng Mỹ). Lượt dựng đầu bằng cặp 1 (`bf_emma`) dừng giữa chừng; câu của Tom đã đọc dùng lại từ bộ nhớ tiếng |
| Kịch bản | `voice` khai theo bộ đọc `{kokoro: …, flite: …}`. Soát cách Kokoro tách âm: `ay` (đã dùng cho Flite) bị đọc thành "eye", `Hway` thành "aitch-way" → đổi sang `eigh`, `Whey` (đúng ở cả hai bộ đọc) |
| Dựng lại nhanh | Tiếng từng câu lưu ở `~/.cache/lesson_video/tts/` theo (bộ đọc, giọng, chữ); dựng lại chỉ đọc câu đã đổi. Kokoro trên CPU 4 nhân chậm hơn thời gian thật một chút (~5 giây cho một câu) |

### File sửa

| File | Thay đổi |
|---|---|
| `agents/lesson_video/tts.py` | Thêm `Kokoro`, `load_voices`, `kokoro_files`, chế độ `auto`; mọi bộ đọc có `check(voice)` và `tag`; Flite nhận `speed` thay cho `stretch` |
| `agents/lesson_video/script.py` | `Speaker.voice` là một giọng hoặc bảng giọng theo bộ đọc, `voice_for()`; chuẩn hóa dòng thoại không sửa dữ liệu của người gọi và đọc lại được dạng chuẩn |
| `agents/lesson_video/timeline.py` | Kiểm tra giọng trước khi đọc; bộ nhớ tiếng từng câu (`cache_dir`) |
| `agents/lesson_video/cli.py` | `--engine auto|kokoro|flite|silent`, `--speed`, `--model`, `--voices`, `--cache`, `--no-cache`; in bộ đọc đang dùng |
| `agents/lesson_video/video.py` | `lessons.json` ghi thêm `engine`; chuẩn độ to lời nói -16 LUFS khi mã hóa (tiếng Kokoro nhỏ hơn Flite, trung bình -20,5 dB) |
| `agents/tests/test_lesson_video.py` | +5 test: giọng theo bộ đọc, bộ nhớ tiếng, thiếu model Kokoro, đọc file giọng, Kokoro đọc giọng tiếng Anh (bỏ qua khi máy chưa có model); hồi quy kiểm tra giọng khớp bộ đọc đã dùng |
| `agents/pyproject.toml` | Extra `[kokoro]` (`kokoro-onnx>=0.6`) |
| `books/ielts_target_5_0/lessons/U01-speaking-1.yaml`, `U01-speaking-2.yaml` | Giọng theo bộ đọc; `say` đúng với cả hai bộ đọc |
| `books/ielts_target_5_0/lessons/U01-speaking-1.mp4`, `U01-speaking-2.mp4`, `lessons.json` | Dựng lại bằng Kokoro: Speaking 1 dài 7:14 (6,0 MB), Speaking 2 dài 6:16 (4,7 MB) — ngắn hơn bản Flite (8:06, 6:56) vì đọc liền mạch hơn; chương giữ nguyên (8 và 9) |
| `agents/README.md`, `CLAUDE.md`, `docs/agent-hoc-tap/04-checklist.md`, `README.md` (thư mục docs) | Cài và dùng Kokoro; task P2-32 |
| `web/index.html`, `web/ielts-companion.html` | Bản dựng lại (`lessons.json` mới) |

Không thêm, không xóa file nào trong repo.

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `cd agents && python -m pytest -q` | 31 passed (kể cả Kokoro đọc giọng tiếng Anh vì máy có model) |
| `node --test "tests/web/*.test.mjs"` | 13 passed |
| `node tests/web/book.e2e.mjs` | 12/12 bước OK |
| `ffprobe` / `volumedetect` | Thời lượng khớp lời thoại; tiếng trung bình -18 dB, đỉnh dưới 0 dB |

---

## Đợt 3 — 05/10/2026: video bài giảng Unit 1 Speaking 1 và 2

Nhánh `claude/gallant-ramanujan-ym30oy` đặt lại từ `main` tại `9c436de` (đã merge PR #3).

### Yêu cầu

Tạo video nói tiếng Anh dạy Speaking Unit 1 (Speaking 1: talking about personal information; Speaking 2:
exchanging personal information), dạy cả từ mới, mỗi bài một video, giọng miễn phí có hai người; gắn video vào
section Unit 1 trong app.

### Đã làm

| Việc | Cách làm |
|---|---|
| Công cụ dựng video | `agents/lesson_video`: kịch bản YAML → đọc từng câu bằng Flite → Pillow vẽ slide → ffmpeg ghép MP4 có chương → `lessons.json`. Tách khỏi agent nhập sách, không đụng `book.json` / `plan.json` |
| Giọng đọc | Hai giọng Flite có sẵn trên Ubuntu (`libflite1`): Emma — cô giáo, `cmu_us_slt` (nữ); Tom — học viên, `cmu_us_rms` (nam). Đọc chậm hơn bình thường 10%. Hugging Face (Kokoro, Piper) bị chặn trong môi trường cloud; chạy model Kokoro lấy từ npm thì bị chặn quyền vì là model tải từ ngoài → dùng Flite |
| Speaking 1 (8:06) | Giới thiệu · Hôm nay học gì · 10 từ mới (nghe Emma, nhắc lại theo Tom, câu ví dụ) · Bài A: nối 6 tranh (ảnh cắt từ trang 10) với 6 câu hỏi, có đếm ngược để tự làm, đáp án gợi ý (Answer key của sách không có bài này) · Bài B: 6 câu trả lời mẫu kèm cụm từ hữu ích · Grammar check: Do you have…? / Have you got…? và vì sao câu 1, 3 dùng hiện tại tiếp diễn · Đến lượt bạn: 6 câu, mỗi câu 10 giây · Tổng kết, bài về nhà |
| Speaking 2 (6:56) | Giới thiệu · Hôm nay học gì · 10 từ mới · Bài A: nối 8 câu hỏi với 8 câu trả lời (Tom hỏi, Emma trả lời và đọc đáp án) · Pronunciation check (what's, âm yếu của are, do) · Watch out: 4 lỗi hay gặp · Bài C: hội thoại mẫu · Đến lượt bạn: 8 câu, mỗi câu 8 giây · Tổng kết |
| Gắn vào Unit 1 | Thẻ Unit 1 ở màn chi tiết sách có dòng "Video bài giảng" với hai nút; bấm thì mở phiên Unit 1 · Speaking & Vocabulary, cuộn tới video và phát. Trong phiên, hoạt động Speaking & Vocabulary có trình phát từng video, nút nhảy theo chương (sáng nút chương đang phát), nhớ vị trí đang xem khi quay lại. Trình duyệt không phát được MP4 H.264 hoặc không tải được file thì báo rõ |

### File thêm

| File | Vai trò |
|---|---|
| `agents/lesson_video/__init__.py`, `__main__.py`, `cli.py` | Lệnh `python -m lesson_video check|build` |
| `agents/lesson_video/script.py` | Model kịch bản (pydantic), chuẩn hóa dòng thoại, kiểm tra với `book.json` |
| `agents/lesson_video/tts.py` | Giọng Flite qua `ctypes`; bộ đọc `silent` |
| `agents/lesson_video/timeline.py` | Ghép tiếng, tính thời lượng từng khung hình, đếm ngược, chương |
| `agents/lesson_video/slides.py` | Vẽ slide 9 kiểu cảnh bằng Pillow |
| `agents/lesson_video/video.py` | ffmpeg → MP4 có chương; ghi `lessons.json` |
| `agents/tests/test_lesson_video.py` | 14 test (kể cả 7 kịch bản lỗi, Flite hai giọng, dựng video thật bằng `silent`, hồi quy kịch bản đã commit) |
| `books/ielts_target_5_0/lessons/U01-speaking-1.yaml`, `U01-speaking-2.yaml` | Kịch bản hai video |
| `books/ielts_target_5_0/lessons/U01-speaking-1.mp4` (6,7 MB), `U01-speaking-2.mp4` (5,3 MB) | Video 1280×720, H.264 + AAC mono, có chương |
| `books/ielts_target_5_0/lessons/lessons.json` | Mục lục video: hoạt động, unit, thời lượng, chương, giọng |

### File sửa

| File | Thay đổi |
|---|---|
| `agents/pyproject.toml` | Thêm gói `lesson_video`, lệnh `lesson-video`, extra `[video]` (pillow, numpy) |
| `web/build.py` | Nhúng `books/<sách>/lessons/lessons.json` vào `BOOKS[id].lessons` |
| `web/src/book/core.js` | `lessonsOf`, `lessonSession`, `chapterAt` |
| `web/src/book/ui.js` | Nút video trên thẻ unit; khối "Video bài giảng" trong hoạt động của phiên (trình phát, chương, báo lỗi) |
| `web/src/book/book.css` | Kiểu khối video, nút chương |
| `tests/web/book-core.test.mjs` | +2 test: hàm video, dữ liệu video thật trỏ đúng hoạt động và file |
| `tests/web/book.e2e.mjs` | +1 bước: Unit 1 có 2 video, mở từ thẻ unit, 8 nút chương, máy chủ trả đoạn 206 |
| `agents/README.md`, `web/README.md`, `CLAUDE.md`, `docs/agent-hoc-tap/04-checklist.md`, `README.md` (thư mục docs) | Hướng dẫn `lesson_video`; mô tả video trong tab Sách; task P2-30 … P2-33; trạng thái |
| `web/index.html`, `web/ielts-companion.html` | Bản dựng lại |

Không xóa file nào. `book.json`, `plan.json` không đổi.

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `cd agents && python -m pytest -q` | 26 passed (12 cũ + 14 video) |
| `node --test "tests/web/*.test.mjs"` | 13 passed |
| `node tests/web/book.e2e.mjs` | 12/12 bước OK |
| `python3 web/build.py` | 22 tài liệu + 1 sách 120 phiên, 2 video |

Chromium của Playwright không có H.264 nên e2e chỉ kiểm tra trang báo lỗi rõ ràng và máy chủ phục vụ file; giải mã
video kiểm tra bằng `ffprobe` (thời lượng khớp lời thoại, có chương) và xem khung hình trích từ MP4.

### Việc còn treo

- Giọng Flite nghe máy hơn giọng thật; muốn giọng tự nhiên (Kokoro) cần cho phép tải và chạy model ngoài (P2-32).
- Bài Speaking 2B "Listen and check" cần audio của sách, nhưng hoạt động Unit 1 · Speaking & Vocabulary trong gói chưa có track nào.

---

## Đợt 2 — 04/10/2026: danh sách sách, chọn unit tự do, xem checklist trong app

Nhánh `claude/gallant-ramanujan-ym30oy` đặt lại từ `main` tại `754d175` (đã merge PR #2).

### Yêu cầu

1. Xem checklist những gì đã triển khai cho agent ngay trên UI.
2. Bấm menu Sách → danh sách sách, mỗi sách có thông tin lộ trình: học bao lâu, từ trình độ nào, học xong đạt tới đâu.
3. Bấm vào một sách → liệt kê mọi section và unit để chọn học bất kỳ unit nào.

### Đã làm

| Yêu cầu | Cách làm |
|---|---|
| Checklist trên UI | `build.py` nhúng `docs/agent-hoc-tap/*.md` vào tab Kế hoạch, nhóm "Agent học tập — checklist và kế hoạch" (checklist đứng đầu, ô tick hiện sẵn). Thẻ "Agent nhập sách" cuối màn danh sách sách đếm task đã xong theo giai đoạn (đọc thẳng từ checklist) và có nút mở Checklist, Lịch sử thay đổi. Link tương đối giữa các tài liệu nay bấm được |
| Danh sách sách | Menu Sách luôn mở màn danh sách. Sách đã nhập hiện: vai trò và tuần trong lộ trình, tác giả/NXB, trình độ (Band 3.5 → 5.0 · CEFR A2–B1), nội dung (3 section · 15 unit · 3 review · 3 test · 59 track), thời lượng (120 phiên × 75 phút ≈ 150 giờ), học xong trong (khoảng 4–5,5 tháng ở nhịp 7–5 phiên/tuần; nhịp đang chọn ra số tuần và tháng), bắt đầu khi nào, mục tiêu, tiến độ, nút "Xem unit & chọn bài học" và "Học tiếp". Bốn sách còn lại của lộ trình (Cambridge 20 GT, Trainer 2 GT, Barron's Writing, Cambridge 21 GT) hiện mờ kèm "chưa nhập vào app" |
| Chi tiết sách, chọn unit | Màn chi tiết có nút quay về danh sách, thẻ giới thiệu, phiên kế tiếp, tiến độ, cài đặt, quản lý file, rồi "Chọn unit để học": 3 section, 21 thẻ (15 unit, 3 review, 3 test) — mỗi thẻ có trang in, số phiên, chấm trạng thái từng phiên, nút Học / Học tiếp / Ôn lại và danh sách phiên để chọn lẻ. Bấm Học ở một unit thì "Phiên kế tiếp" chuyển sang chế độ unit tự chọn cho tới khi unit đó xong; nút "Quay về theo lộ trình" bỏ chế độ này |

### File thêm

| File | Vai trò |
|---|---|
| `books/catalog.json` | Thứ tự và vai trò 5 sách trong lộ trình 40 tuần (tuần, mục tiêu, giới thiệu ngắn cho sách chưa nhập) |

### File sửa

| File | Thay đổi |
|---|---|
| `agents/book_ingest/schemas.py` | Model `BookInfo` (role, module, author, publisher, cefr, bandFrom, bandTo, summary, startWhen); `Book.info` |
| `agents/book_ingest/profile.py`, `templates.py` | Đọc `info` trong `book.yaml`, ghi vào `book.json` (khóa lạ bị bỏ qua) |
| `agents/tests/test_pipeline.py` | Test `info` đi từ `book.yaml` sang `book.json` |
| `schemas/book.schema.json` | Xuất lại theo model mới |
| `books/ielts_target_5_0/book.yaml` | Thêm mục `info` (tác giả theo bìa sách; trình độ theo technical summary) |
| `books/ielts_target_5_0/book.json` | Chạy lại agent: thêm `info`; `plan.json` không đổi |
| `web/build.py` | Nhúng `docs/agent-hoc-tap/` vào tab Kế hoạch; nhúng `books/catalog.json` vào chỗ đánh dấu `/*__BOOK_CATALOG__*/` |
| `web/app.template.html` | +9 dòng nhãn và nhóm tài liệu agent trong `DOCMETA`/`DOCGROUPS`; `const BOOK_CATALOG`; `mdInline` tìm link tương đối theo tên file (2 dòng) |
| `web/src/book/core.js` | `focusOf`, `nextSession` theo unit tự chọn, `itemSessions`, `itemCounts`, `entrySession`, `duration`, `checklistStats` |
| `web/src/book/ui.js` | Màn danh sách sách, màn chi tiết với thẻ unit, nút Học theo unit, nút quay về lộ trình, thẻ Agent nhập sách; menu Sách luôn mở danh sách; nút quay lại trong phiên ghi "← Danh sách unit" |
| `web/src/book/book.css` | Kiểu thẻ sách, dòng thông tin, thẻ unit, chấm tiến độ |
| `tests/web/book-core.test.mjs` | +3 test: unit tự chọn, thời lượng theo nhịp, đếm checklist |
| `tests/web/book.e2e.mjs` | Đi qua danh sách → chi tiết; thêm bước chọn Unit 7 rồi quay về lộ trình, bước mở checklist và bấm link sang lịch sử |
| `web/README.md`, `docs/agent-hoc-tap/04-checklist.md`, `README.md` (thư mục docs), `02-kien-truc-va-hop-dong-du-lieu.md` | Mô tả tab Sách mới; task P2-27 … P2-29; trạng thái; sửa ghi chú cũ "thư mục này không nhúng vào app" |
| `web/index.html`, `web/ielts-companion.html` | Bản dựng lại (thêm tài liệu agent và catalog, khoảng +120 KB) |

Không xóa file nào.

### Kiểm thử

| Lệnh | Kết quả |
|---|---|
| `cd agents && python -m pytest -q` | 12 passed |
| `node --test "tests/web/*.test.mjs"` | 11 passed |
| `node tests/web/book.e2e.mjs` | 11/11 bước OK |
| `python3 web/build.py` | 22 tài liệu (thêm 6 tài liệu agent) + 1 sách 120 phiên |

---

## Đợt 1 — 04/10/2026: agent nhập sách + tab Sách

Nhánh `claude/gallant-ramanujan-ym30oy`, dựa trên `main` tại `89133a0` (commit thêm bộ sách
IELTS Target 5.0 vào `books/ielts_target_5_0/`).

### Phạm vi theo yêu cầu

- Agent **chỉ** phục vụ nhập sách: biến PDF + MP3 thành menu học theo lộ trình.
- Thêm menu học vào web, **hạn chế đụng code cũ**: các bản sửa lỗi đồng bộ B1–B4, tích hợp tab Hôm nay,
  Tiến độ chưa làm trong đợt này (xem mục "Chưa làm").
- Không bàn về nguồn gốc dữ liệu sách; dữ liệu nằm trong repo theo lựa chọn của chủ repo.

### Kết quả trên IELTS Target 5.0

| Hạng mục | Kết quả |
|---|---|
| Course Book | `IELTS_Target_5.0.pdf`: 325 trang, bản scan (lớp chữ ~5%, chỉ watermark), có mã hóa `/Encrypt`, độ lệch trang in → PDF là 1 |
| Bản trích Listening | `Target5.0_Listening_R.pdf`: 90 trang — bìa, 2 trang Listening mỗi unit (trang 2N–2N+1), Answer key 32–42, Tapescript 43–90 |
| Audio | 59 file `UnitN_listening_<bài>.mp3`, 113 phút, đủ 15 unit; ghép 59/59 theo tên |
| Cấu trúc | 15 unit × 6 module nhận ra bằng băng tiêu đề đỏ: 14 unit khớp ngay; Unit 15 có băng thừa (Exam practice dài 4 trang) → 1 mục duyệt, đã đồng ý gộp |
| OCR | 57 trang (Answer key 9, Tapescript 48), chạy một lần ~4 phút, cache trong `work/ocr-cache.json` |
| Answer key | Trang đáp án riêng cho từng unit và từng module (Listening, Reading, Writing, Exam practice) + Review 3 |
| Tapescript | Khoảng trang từng unit + TEST 1–3; 58/59 track có trang tapescript chính xác (U02-L1I dùng khoảng Listening của Unit 2) |
| Đoạn PDF cho web | 27 đoạn, 86 MB trong `books/ielts_target_5_0/web/` — mở một trang tải ~3–6 MB thay vì ~70 MB |
| Kế hoạch | 120 phiên × 75 phút, 6 phiên/tuần, tuần 6–25; `book validate` OK |

### Phát hiện về dữ liệu làm thay đổi cách làm

1. **PDF là bản scan** → bước "hiểu cấu trúc" không đọc được chữ. Ranh giới module nhận bằng màu băng tiêu đề
   (code tất định); Answer key và Tapescript lập chỉ mục bằng OCR (RapidOCR, tùy chọn, có cache).
2. **PDF.js đọc gần hết file 100 MB chỉ để mở một trang.** Nguyên nhân: PDF.js luôn kiểm tra trang cuối khi mở
   tài liệu (`checkLastPage`), còn file này có cây trang phẳng 325 trang với page dict nằm rải cạnh ảnh scan
   → 280 yêu cầu Range (~72 MB). Đo bằng log máy chủ. Cách xử lý đúng như quyết định D5 của plan: agent cắt
   Course Book thành đoạn theo unit/review/phần đáp án/tapescript.
3. **Thiếu Work Book và 3 quyển Test.** Phiên 7 của mỗi unit thành "Ôn unit + sổ lỗi" (dùng trang đáp án + Key
   exam vocabulary); phiên Test giữ chỗ trong lịch, ghi chú làm đề Cambridge GT, và vẫn trỏ tới tapescript
   TEST 1–3 có trong Course Book.
4. **Tên audio đã chuẩn** (`Unit4_listening_3b.mp3`) → không cần Whisper; ghép theo mẫu tên trong `book.yaml`.
5. **OCR dính chữ** ("Unit 13Listening3", "CNow listen…", "Unit 12-Speaking 3") → regex tiêu đề không bắt buộc
   khoảng trắng, chấp nhận dấu gạch; nhận "TEST n" làm mốc riêng để phần Test không bị tính vào Unit 15.

### File thêm

| File | Vai trò |
|---|---|
| `agents/pyproject.toml`, `agents/README.md` | Dự án Python `book-ingest`, lệnh `book`; extras `[ocr]`, `[llm]`, `[review]`, `[dev]` |
| `agents/book_ingest/schemas.py` | Model Pydantic: `Book`, `Activity`, `Ref`, `PdfFile` (+ `Chunk`), `AudioFile`, `Plan`, `Session`, `Review`, `TocDraft` |
| `agents/book_ingest/profile.py` | Đọc `book.yaml`, tính trang cuối từng phần, đổi trang in ↔ trang PDF |
| `agents/book_ingest/pdfutil.py` | sha256, mở PDF, đo băng tiêu đề đỏ, vẽ trang |
| `agents/book_ingest/ocr.py` | OCR tùy chọn (RapidOCR) có cache JSON, thứ tự đọc trang hai cột |
| `agents/book_ingest/scan.py` | Bước quét: số trang, lớp chữ, sha256, file trùng, độ dài audio; lệnh `inventory` |
| `agents/book_ingest/structure.py` | Ranh giới module, kiểm tra độ lệch trang, review chia 2 phần, chỉ mục Answer key/Tapescript (theo unit, module, track, TEST) |
| `agents/book_ingest/audio.py` | Ghép audio theo mẫu tên, ID track `U04-L3B`, gắn trang tapescript từng track |
| `agents/book_ingest/review.py` | Hộp duyệt `work/review.json`: gộp, giữ quyết định cũ, `--accept-all`, duyệt từng mục trên terminal |
| `agents/book_ingest/templates.py` | Mẫu phiên `target-gt-v1` → `book.json` và `plan.json` |
| `agents/book_ingest/chunks.py` | Cắt PDF lớn thành đoạn theo cấu trúc sách, ổn định giữa các lần chạy, dùng lại đoạn cũ |
| `agents/book_ingest/validate.py` | Kiểm tra schema + V3 (trang nằm trong file/đoạn), V4 (track), V5 (độ dài), V7 (số phiên), V8 (file, cỡ, sha256) |
| `agents/book_ingest/pipeline.py` | Chạy nối các bước, dừng ở hộp duyệt (mã 2), ghi `report.md` |
| `agents/book_ingest/llm.py` | Bước đọc mục lục: `manual` (vẽ trang cho Claude Code) và `api` (Claude qua SDK `anthropic`, structured output `TocDraft`, mặc định `claude-opus-5-5`) |
| `agents/book_ingest/cli.py`, `__init__.py`, `__main__.py` | Lệnh `inventory`, `profile`, `ingest`, `review`, `validate`, `schemas` |
| `agents/tests/*` | Sách giả sinh lúc chạy (băng đỏ, OCR giả, MP3 tối thiểu); test pipeline, regex, LLM giả, schema, hồi quy trên sách thật |
| `.claude/skills/book-ingest/SKILL.md` | Skill để Claude Code vận hành agent cho sách mới |
| `schemas/{book,plan,review}.schema.json` | JSON Schema xuất từ Pydantic |
| `books/ielts_target_5_0/book.yaml` | Hồ sơ sách, viết ở chế độ manual sau khi đọc trang Contents (PDF trang 4) |
| `books/ielts_target_5_0/{book.json,plan.json,report.md}` | Đầu ra của agent |
| `books/ielts_target_5_0/work/*` | Kết quả từng bước + cache OCR + `chunks.json` + `review.json` (quyết định duyệt) — commit để chạy lại không cần OCR |
| `books/ielts_target_5_0/web/course-book-p*.pdf` | 27 đoạn PDF cho app |
| `web/src/book/core.js` | Hàm thuần: phiên kế tiếp, đếm, tuần dự kiến, dự báo tuần xong, `canSkip`, hợp nhất tiến độ theo `t`, đồng hồ theo mốc thời gian, tìm đoạn PDF, ghép file nhập |
| `web/src/book/ui.js` | Tab Sách: menu theo section/unit, phiên kế tiếp, tiến độ, cài đặt nhịp học, quản lý file (nhập IndexedDB), màn hình Phiên học (đồng hồ, trang sách, đáp án, tapescript, từ vựng, audio, ghi sổ lỗi, kết thúc phiên), trình xem PDF, đồng bộ `students/<slug>/books/<id>` |
| `web/src/book/book.css` | Giao diện tab Sách, dùng lại biến màu và class sẵn có |
| `web/vendor/pdfjs/*` | PDF.js 4.10.38 bản legacy + LICENSE (Apache-2.0) + VERSION.txt |
| `web/serve.py` | Máy chủ chạy thử có HTTP Range |
| `tests/web/book-core.test.mjs` | 8 test `node:test` cho `core.js` và gói sách thật |
| `tests/web/book.e2e.mjs` | E2E Playwright 8 bước trên `web/index.html` |
| `.gitignore`, `CLAUDE.md` | Bỏ qua rác (`.DS_Store`, cache Python, ảnh lỗi e2e, sản phẩm phụ của agent); quy ước repo |
| `docs/agent-hoc-tap/05-lich-su-thay-doi.md` | File này |

### File sửa

| File | Thay đổi |
|---|---|
| `web/app.template.html` | **+12 dòng, không xóa dòng nào**: chỗ đánh dấu `/*__BOOK_CSS__*/` trong `<style>`; `<section id="p-book">` sau tab Lộ trình; nút menu **Sách** (thứ 3); `const BOOKS = /*__BOOKS__*/{}` và `/*__BOOK_JS__*/` trước phần khởi động; `BookUI.init()` sau `renderRootNote()` |
| `web/build.py` | Gom `books/*/book.json` + `plan.json`, chèn mã/CSS tab Sách (chặn chuỗi đóng thẻ), thay chỗ đánh dấu của Sách trước tài liệu; không nhúng `agents/`, `.claude/`, `books/`, `vendor/`, `CLAUDE.md` vào tab Kế hoạch; xét đường dẫn tương đối khi lọc thư mục |
| `web/index.html`, `web/ielts-companion.html` | Bản dựng lại (thêm ~140 KB: dữ liệu sách + mã tab Sách) |
| `web/README.md` | Thêm dòng tab Sách, mục "Tab Sách" (nguồn file, đoạn PDF, nơi lưu tiến độ, giới hạn bản Claude), cập nhật bảng file |
| `docs/agent-hoc-tap/04-checklist.md` | Tick các task đã làm, ghi chú task làm khác plan hoặc hoãn |
| `docs/agent-hoc-tap/README.md` | Thêm file 05 vào mục lục |

### File xóa

| File | Lý do |
|---|---|
| `.DS_Store`, `books/.DS_Store` | Bỏ khỏi git (file hệ thống macOS); thêm vào `.gitignore` |

Không xóa hay đổi tên file sách nào của người dùng.

### Khác với plan

| Mục | Plan | Đã làm | Vì sao |
|---|---|---|---|
| Tab Sách | Thay tab Tài liệu (giữ 7 tab) | Thêm tab thứ 8 "Sách" | Không đụng tab cũ theo yêu cầu; thanh menu dạng flex vẫn vừa trên điện thoại 390 px |
| CLI | Typer | `argparse` (thư viện chuẩn) | Bớt một phụ thuộc |
| Độ lệch trang | Đọc số in ở chân trang | Kiểm tra băng tiêu đề ở trang đầu mọi unit, dò 0–20 nếu lệch | Sách scan không có lớp chữ |
| Ghép audio | rapidfuzz + suy theo thứ tự + Whisper | Chỉ theo mẫu tên trong `book.yaml`, tên lạ → mục duyệt | Tên file đã chuẩn; Whisper/rapidfuzz để lúc có sách cần |
| Màn hình duyệt | Streamlit | Terminal (`review`, `--accept-all`, `--list`) | Chỉ có 1 mục cần duyệt |
| Vendor PDF.js | Nhúng vào HTML, worker từ Blob | File riêng `web/vendor/pdfjs/`, tải lười; dự phòng jsDelivr | Không làm bản dựng nặng thêm 1,8 MB |
| Gói sách | Zip theo section | Đoạn PDF + file rời trong `books/` | Sách đã ở trong repo; app đọc trực tiếp hoặc nhập file rời |
| Thư mục làm việc | Ngoài repo, pipeline từ chối ghi vào git repo | `books/<sách>/work/` trong repo, commit | Chủ repo để sách trong repo; cache OCR giúp người khác chạy lại |
| Hợp đồng `book/1` | `answerPages`, `vocabPages`, `generatedAt` | `answer`/`script`/`vocab`/`alt` dạng `Ref {pdf,pages}`; `source.profileSha256` thay thời điểm | Đáp án và tapescript nằm ở file khác file bài; đầu ra phải ổn định giữa các lần chạy |
| Đồng bộ tiến độ sách | Đăng ký `onSnapshot` trong `connectSync()` | Đọc và hợp nhất khi mở tab Sách, ghi sau 900 ms | Không sửa `boot()` cũ; hợp nhất theo từng phiên nên không mất dữ liệu |

### Quyết định áp dụng theo mặc định (chưa chốt chính thức — P0-01)

D1 cả hai bản (Claude, tự host) đều có tab Sách; D2 CLI + skill, LangGraph để Giai đoạn 4; D3 SDK `anthropic`;
D5 cắt PDF (bắt buộc với file này); D6 `<audio>` gốc; D7 `students/<slug>/books/<id>`, không vào `roster`;
D9 hàm `canSkip` chặn bỏ phiên lõi; D10 pipeline chạy trên máy cá nhân hoặc container. D4 (tuần 6–12) và D8
(AI chữa bài trong phiên) chưa động tới.

### Kiểm thử đã chạy

| Lệnh | Kết quả |
|---|---|
| `cd agents && python -m pytest -q` | 11 passed (gồm hồi quy: chạy lại pipeline trên sách thật cho ra `book.json`/`plan.json` giống hệt) |
| `node --test "tests/web/*.test.mjs"` | 8 passed |
| `node tests/web/book.e2e.mjs` | 8/8 bước OK trên Chromium khổ 390 px: các tab cũ vẫn chạy; tab Sách hiện 120 phiên; mở trang sách tải < 15 MB; xong phiên cộng đúng 1 giờ vào giờ học hôm nay; audio phát và tua +5s; tải lại trang còn tiến độ; nhập file vào IndexedDB; xem trang từ đoạn đã nhập khi máy chủ không có file |
| `python -m book_ingest validate ../books/ielts_target_5_0 --hashes` | OK — 15 unit, 3 review, 3 test, 59 track, 120 phiên, tuần 6–25 |
| `python3 web/build.py` | Nhúng 16 tài liệu (không đổi) + 1 sách 120 phiên |

Chưa kiểm tra được: iPhone/Android thật, bản đăng trên Claude (nạp PDF.js, IndexedDB, micro — spike S0.1–S0.4).

### Chưa làm trong đợt này

- Sửa lỗi đồng bộ B1–B8 (P0-04 … P0-07) — hoãn theo yêu cầu không đụng code cũ. B1 vẫn còn: người chưa đặt
  tên dùng chung gốc `mac-dinh` trên máy chủ.
- Nối tab Hôm nay, Lộ trình, Tiến độ, Luyện tập với sách (P2-14, P2-15, P2-16, P2-21).
- Phiếu trả lời theo câu, Writing/Speaking trong phiên, luật xếp lớp và rút gọn, chế độ không gói
  (P2-10 … P2-12, P2-17, P2-18, P2-20). Dự báo tuần xong và cảnh báo quá tuần 30 đã có.
- CI, `tools/check_repo.py` (không còn hợp vì sách nằm trong repo), Streamlit, Whisper, fixture "sách kiểu khác".
- Đăng lại artifact trên Claude (P2-25) — cần chủ tài khoản; bản dựng đã sẵn sàng.

### Chạy lại

```bash
cd agents && pip install -e '.[ocr,dev]'          # hoặc pip install pymupdf pyyaml pydantic mutagen
python -m book_ingest ingest ../books/ielts_target_5_0
cd .. && python3 web/build.py && python3 web/serve.py   # mở http://localhost:8000/web/index.html → tab Sách
```

---

## Trước đợt 1

| Commit | Nội dung |
|---|---|
| `2c24941` (PR #1, đã merge) | Thêm `docs/agent-hoc-tap/01–04` + README; `web/build.py` bỏ qua `docs/` |
| `f670068` | `05-tai-lieu-mien-phi.md` thêm mục K (bộ sách chốt, lọc danh sách tổng hợp); checklist P0-08, P3-10 |
| `185e885` | Merge `main` (`89133a0` — thêm bộ sách IELTS Target 5.0) vào nhánh làm việc |
