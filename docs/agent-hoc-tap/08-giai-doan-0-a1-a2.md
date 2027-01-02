# 08 — Giai đoạn 0: nền tảng A1–A2 trước lộ trình IELTS (English Unlimited)

Lộ trình 40 tuần bắt đầu từ band 3.0. Giai đoạn 0 dành cho người học lại từ đầu hoặc dưới band 3.0, để người học khác
cũng dùng được app từ con số 0. Giai đoạn này đứng **trước tuần 1** và không tính vào 40 tuần.

| Thành phần | Ở đâu |
|---|---|
| Sách, audio, hồ sơ lộ trình A2 | `books/book_english_unlimited_a2_elemetary/`: `book.yaml` (mẫu `lessons-v1`), `book.json`, `plan.json`, `report.md`, `web/` (32 đoạn PDF) |
| Sách A1 (chưa có) | Bộ tài liệu A1 đã gỡ khỏi repo ngày 26/10 (commit `7117894`); xem mục 4 |
| Vị trí trong tab Sách | `books/catalog.json`: nhóm `ielts`, hai thẻ A1 và A2 đứng trước IELTS Target 5.0 |
| Mẫu lộ trình | `agents/book_ingest/lessons.py`: nhãn track theo đĩa `track: "1.{n}"`, một PDF khai hai lần |
| Video bài giảng | `books/book_english_unlimited_a2_elemetary/lessons/` (kịch bản `.yaml`, `.mp4`, `lessons.json`); sổ tay ở mục 6 |
| Lời bài nghe (chép tự động) | `books/book_english_unlimited_a2_elemetary/work/transcripts/<track>.txt` / `.json`; lệnh `lesson_video transcribe` |
| Phụ đề audio đã soát (đợt 48) | `books/book_english_unlimited_a2_elemetary/work/subs.json`; lệnh `lesson_video subs` ghi `sub` vào kịch bản (mục 6.10) |

---

## 1. Vì sao chọn English Unlimited

Người học hỏi có nên thêm một cuốn IELTS cho band 0–3.5 kiểu *Bridge to IELTS* không. Kết luận ở đợt 17–18:

- *Bridge to IELTS* bắt đầu từ khoảng band 3.5. Phần lớn nội dung trùng với IELTS Target 5.0, nên không lấp được
  khoảng 0 → 3.0.
- Dưới band 3.0, thứ còn thiếu là tiếng Anh tổng quát A1–A2: vốn từ, thì hiện tại và quá khứ, nghe hội thoại chậm,
  nói câu đơn về bản thân. Sách luyện thi chưa phải lúc này.
- English Unlimited (Cambridge) xây theo khung CEFR: mỗi unit là các việc làm được bằng tiếng Anh. Phần lớn là chủ đề
  của IELTS General Training và Speaking Part 1:
  - giới thiệu người quen, nhờ và mời;
  - thuê phòng, gọi món, mua vé;
  - khám bệnh, kể một chuyến đi.

  Sách có Teacher's Book (đáp án từng bài) và Class Audio, nên tự học được. Danh sách sách ở file 05 mục K cũng xếp
  English Unlimited A1, A2 vào mức "mất gốc".
- Mốc ra là **đề mẫu A2 Key** (Cambridge English, miễn phí): đo được trình độ A2 thật, không cần thang band IELTS.

Người đã ở band 3.0 (như người học hiện tại) làm đề mẫu A2 Key trước. Đạt thì vào thẳng Giai đoạn 1, chỉ học những
unit còn yếu.

## 2. Lộ trình A2 trong tab Sách

**79 phiên** gồm 75 phiên học, 1 phiên ôn sau mỗi chặng (3 phiên) và 4 phiên đề mẫu A2 Key. Phiên mặc định 60 phút;
Target activity và Look again 45 phút. Tổng khoảng 72 giờ. Ở nhịp 5 phiên/tuần là 16 tuần; chọn được 4–6 phiên/tuần
(20–14 tuần).

| Chặng | Mục | Phiên |
|---|---|---|
| 1 · CD1 | Intro (About you) | 2 |
| | Unit 1–4 | 20 |
| | Achievement test 1 | 1 |
| 2 · CD2 | Unit 5–9 | 25 |
| | Achievement test 2 | 1 |
| 3 · CD3 | Unit 10–14 | 25 |
| | Achievement test 3 | 1 |
| | Mốc A2 Key | 4 |

Mỗi unit có 8 trang, chia thành 5 phiên. Mỗi phiên mở đúng trang Coursebook và các track của phần đó. Nút
*Teacher's Book* mở đúng trang ghi chú và đáp án của phần đó:

| Phiên | Trang (unit bắt đầu ở trang s) | Nội dung | Lõi |
|---|---|---|---|
| Bài 1 | s, s+1 | Bài X.1: nghe hoặc đọc, ngữ pháp, từ vựng, phát âm, nói | |
| Bài 2 | s+2, s+3 | Bài X.2 | |
| Target activity | s+4 | Nhiệm vụ nói của unit (kể về một người, thuê phòng, gọi món…) | ✓ |
| Explore | s+5, s+6 | Keyword, Across cultures hoặc Independent learning. Unit lẻ có Explore Speaking, unit chẵn có Explore Writing | ✓ |
| Look again | s+7 | Review, Extension (Spelling and sounds), Self-assessment 1–5 | |

- **Hướng dẫn từng phiên** viết bằng tiếng Việt, lấy theo mục lục sách (trang 2–5). Bước mặc định chứa cách học
  chung. Phần riêng của từng unit nằm ở các trường `l1`, `l2`, `ta`, `ex`, `la` của mục. Ghi chú bước dùng được mọi
  trường của mục (đợt 18).
- **Achievement test 1–3** nằm sau Unit 4, 9 và 14, theo Teacher's Book. Đề giấy nằm trong Teacher's DVD-ROM nên
  không có ở đây. App có bài nghe (track cuối của mỗi đĩa) và nút mở trang Look again của các unit trong chặng để
  chấm lại Self-assessment.
- **Mốc A2 Key** có 4 phiên: Reading & Writing 60 phút, Listening khoảng 35 phút, Speaking tự luyện, rồi chấm điểm
  và quyết định. Đúng khoảng 70% mỗi phần thì sang Giai đoạn 1. Đây là mốc tham khảo; kỳ thi thật đạt A2 từ 120 điểm
  thang Cambridge English Scale. Đề tải ở cambridgeenglish.org (A2 Key → Preparation), nên phiên không có trang sách
  hay track. Bước nghe đặt id `listening-test`, không đặt `listening`: luật V4 bắt mọi bước `listening` phải có track.
- `missing` có `test-books`, nên thẻ các bài test hiện "chưa có sách Test".
- Tuần trong lộ trình A2 đếm riêng (bắt đầu tuần 1). Học xong thì đặt lại ngày bắt đầu lộ trình 40 tuần cho Giai
  đoạn 1. Ghi chú "Bắt đầu khi" của sách nói điều này.

## 3. Dò trang và track

### 3.1 Trang

| File | Trang in | Trang PDF |
|---|---|---|
| Coursebook Part 1 (`course-book`) | 1–49 (Intro trang 7) | trang in + 1 |
| Coursebook Part 1 lần hai (`course-book-u6`) | 50–65 (Unit 6–7) | trang in + 2 |
| Coursebook Part 2 (`course-book-2`) | 66–121 (Unit 8–14) + 122–123 (Activities) | trang in − 65 |
| Teacher's Book (`teachers-book`) | 1–124 | bằng trang in |

- **Trang quét trùng.** Part 1 có trang 49 quét hai lần (PDF 50 và 51 giống nhau). App tính trang in bằng
  `trang PDF − pageOffset`, mỗi file một số. Vì thế Part 1 khai hai lần: hai id, cùng `path`, `page_offset` 1 và 2. Mỗi
  id có đoạn PDF riêng (`course-book-p…`, `course-book-u6-p…`), không cần sửa app.
- `item.pages` (dòng "Trang 50–57" trên thẻ unit) tính theo file `course-book`. Kết quả vẫn đúng với mọi unit, vì app
  đổi ngược bằng cùng độ lệch đó.
- **Trang Activities 122–123** có phiếu đăng ký (Intro bài 8a), đáp án quiz (Unit 2 Look again) và thông tin Student
  A / B cho bốn bài nói cặp (Unit 3, 10, 11, 13). Các trang này gắn vào phiên tương ứng bằng `alt`.
- **Teacher's Book:** trang của từng phiên lấy từ tiêu đề cỡ chữ lớn ("1.1", "1.2", "1.3 Target activity",
  "1 Explore", "1 Look again"). Một trang Teacher's Book có thể vừa là cuối phần này vừa là đầu phần sau; khi đó
  trang ấy thuộc cả hai phiên.

### 3.2 Track

- Mỗi đĩa đánh số lại từ 1: `Track No07.mp3` ở CD1 là bài **1.7** in trong sách. Thư mục audio khai
  `track: "1.{n}"`; `{n}` là số cuối trong tên file.
- Track 01 của mỗi đĩa gồm lời giới thiệu đĩa rồi tới bài 1.1, 2.1, 3.1. Đã kiểm bằng nhận dạng giọng nói thô
  (pocketsphinx, chạy ngoài repo): "English Unlimited Elementary, published by Cambridge…", tiếp theo là "I'm from
  Wales and I can speak some French…".
- Track cuối mỗi đĩa (1.57, 2.57, 3.62) là phần nghe của Achievement test 1–3. Teacher's Book trang 18 ghi đúng như
  vậy.
- CD1 thiếu 5 file (track 27, 33, 36, 39, 51). Khoảng `1.26..1.28` tự bỏ qua track thiếu. Một track đứng riêng thì ghi
  bài kề nó (Target activity Unit 2 chỉ còn 1.26).

Cách dò track nào thuộc trang nào:
1. **OCR nhãn cam.** Lớp chữ của Coursebook quét quá kém: chỉ tìm được 13/176 nhãn. Thay vào đó:
   - vẽ từng trang ở 200 dpi;
   - lọc vùng màu cam của nhãn audio (R > 190, G 40–130, B < 110), gộp vùng và lọc theo kích thước;
   - cắt từng nhãn, phóng to 3 lần, đọc bằng RapidOCR.

   Cách này tìm được gần hết nhãn. Khoảng 30 nhãn đọc sai (ví dụ "2 6" thay vì 2.9) được soát bằng mắt trên ảnh cắt.
2. **Gán theo trang xuất hiện đầu tiên.** Nhãn xuất hiện lại sau đó ("Listen again", Look again nhắc lại bài cũ) không
   tính. Mỗi track theo trang đó vào phiên Bài 1, Bài 2, Target activity, Explore hoặc Look again.
3. **Đối chiếu với Teacher's Book.** Teacher's Book có lớp chữ sạch. Mỗi chỗ "play recording X.Y" nằm dưới tiêu đề
   phần nào thì thuộc phần đó. Kết quả khớp với cách 2 ở **171/171** nhãn Teacher's Book có nhắc; 7 chỗ khác chỉ là số
   mục ("2.1", "3.30") bị đọc nhầm thành nhãn. Ba nhãn OCR không thấy lấy từ Teacher's Book:
   - 1.25 ở bài 2.2;
   - 3.7 (Keyword about) và 3.10 (đọc phiên âm) ở Explore Unit 10.

Kết quả: 171 track, mỗi track thuộc đúng một phiên (V4). `ingest` báo OK: 15 unit, 4 test, 79 phiên, tuần 1–16.

## 4. English Unlimited A1 Starter — chưa có sách

Thư mục `books/book_english_unlimited_A1_Starter/` từng có:
- Teacher's Book (ghi chú Unit 1–10);
- CD1 (92 track) và CD2 (69 track), đủ cả hai;
- Teacher's Pack: Progress test 1–10 kèm đáp án, worksheet, thang chấm Speaking;
- wordlist.

File Coursebook chỉ là **bản mẫu** 26 trang: mục lục, Unit 3 và một phần Unit 9. Chưa đủ để dựng lộ trình, vì mỗi
phiên cần trang sách để làm bài. Ngày 26/10 người học gỡ cả thư mục khỏi repo (commit `7117894`).

Trong tab Sách, A1 vẫn là thẻ "chưa nhập" đứng trước A2, chỉ có mục tiêu và ghi chú repo chưa có sách. Khi có lại
sách (Coursebook đầy đủ, khoảng 100 trang trở lên, cùng Teacher's Book và audio; có Self-study Pack thì càng tốt),
chép vào `books/` rồi làm như A2:
1. Viết `book.yaml` mẫu `lessons-v1`, mỗi unit 5 phiên.
2. Dò nhãn track bằng OCR nhãn màu rồi đối chiếu với Teacher's Book.
3. Chạy `ingest`.

## 5. Việc tiếp theo

- **Video bài giảng** (P2-53): đã xong Intro và Unit 1–14, 59 video (bảng 6.8). Đủ sách; sổ tay ở mục 6:
  - Unit 4 (đợt 31) là unit đầu tiên có hình trong sách ở mọi video; track 1.51 thiếu, Emma đọc năm câu và người học xem
    chấm trọng âm trên hình trang sách;
  - Unit 5 (đợt 32) là unit đầu tiên hiện đáp án một lần sau khi đọc / nghe xong và có bảng từ A2 cuối mỗi video (mục 6.9);
  - lời CD2 và CD3 đã chép hết (`work/transcripts/`, 2.1–2.57 và 3.1–3.62; đợt 62), chỉ còn soát vào `work/subs.json` theo unit;
  - đợt 33: người học yêu cầu không bỏ bài để giữ video dưới 10 phút. Unit 5 làm lại cho đủ mọi bài tập của trang sách
    (bài 5.2 dài hơn 15 phút); unit sau làm theo mục 6.1 và bước 1 của mục 6.4;
  - đợt 34: người học yêu cầu "fix lại cho unit 3 và unit 4 luôn nhé ko bỏ bài và đáp án hiển thị ra sau nhé". Unit 3–4 làm
    lại theo khuôn của Unit 5: đủ mọi bài tập của trang sách, làm trước rồi mới hiện tất cả đáp án một lần, bảng từ A2 cuối
    mỗi video, hình trong sách ở mọi video (bảng 6.8, mục 6.9);
  - đợt 61: Unit 6 · What would you like? (4 video), đủ mọi bài tập có trang trong bản quét, theo khuôn của Unit 5;
  - đợt 62–69: Unit 7–14 (32 video, 6 giờ 33 phút), xong cả sách: 59 video;
  - đợt 71: làm lại Intro (3 video) theo khuôn mới, người học: "làm lại luôn rồi tiếp tục unit khác";
  - đợt 72: làm lại Unit 1 · People in your life (4 video);
  - đợt 73: làm lại Unit 2 · Away from home (4 video);
  - đợt 74: dựng lại Unit 3 (4 video) và năm video Unit 4–5 còn khoảng lặng dài; cả sách nay 11 giờ 28 phút, mọi video có phụ đề
    audio, không có khoảng lặng từ 3 giây.
- **A1 Starter** (P2-52): repo chưa có sách (đã gỡ ngày 26/10).
- Đề Achievement test và đề mẫu A2 Key: nếu người học đặt file vào thư mục sách, khai thêm vào `files` và `refs` của
  bốn mục test.

## 6. Video bài giảng — sổ tay làm từng unit

Người học yêu cầu ở đợt 19: "làm luôn, xong unit nào commit push lên main unit đó; làm gì thì ghi lại để unit sau
tham khảo". Mục này là bản ghi đó. Mỗi unit làm xong thì thêm một hàng vào bảng 6.8 và ghi điều mới vào 6.6–6.7.

**Hình trong sách (từ Unit 4, đợt 31):** người học muốn video có hình trang sách như sách Oxford Word Skills Basic. Mỗi
video có ít nhất một cảnh dùng hình (test kiểm): tranh, bảng, bài đọc, email cắt từ trang Coursebook, khung đỏ chỉ chỗ
đang giảng. Cách khai và lấy toạ độ ở mục 6.3 và [file 09](09-oxford-word-skills-basic.md) mục 5.3a.

**Đáp án sau khi đọc, bảng từ A2 cuối video (Unit 5 từ đợt 32, Unit 3–4 làm lại ở đợt 34):** người học thấy đáp án hiện
ngay trong lúc đọc / nghe, nên muốn đáp án hiện tất cả một lần sau khi đọc xong, và cuối mỗi video có hết từ vựng A2 mà sách
dùng. Cách làm ở mục 6.9. Unit 6 trở đi làm theo khuôn này từ đầu.

### 6.1 Bộ video của mỗi unit

Mỗi video gắn vào đúng một phiên, id video trùng id hoạt động. Nhãn trên thẻ unit là `subtitle`, bắt đầu bằng kỹ năng
chính.

**Độ dài (đợt 33):** video thường dài 5–10 phút, nhưng phải đủ mọi bài tập trên trang sách của phiên. Người học: "nếu video
dưới 10 phút không đủ cover bài trong sách thì tăng thêm cho đủ". Không bỏ bài tập, bài nghe hay phần luyện nói để giữ dưới
10 phút; bài nhiều nội dung thì video dài hơn (bài 5.2: hơn 15 phút). Chỉ bỏ bài cần trang không có trong bản quét (ví dụ
lời bài nghe tr. 151, câu đố tr. 124), và ghi lại ở đầu kịch bản.

| Video (= hoạt động) | Nhãn (`subtitle`) | Nội dung | Làm thứ |
|---|---|---|---|
| `Uxx-target` | Speaking · <nhiệm vụ của unit> | Bài nghe mẫu của Target activity (audio gốc), Task vocabulary, chuẩn bị ghi chú, bài nói mẫu của Mai, Your turn, lỗi hay gặp; phần viết của unit nếu có | 1 |
| `Uxx-explore` | Explore Speaking · … hoặc Explore Writing · … | Keyword, Across cultures / Independent learning, mẫu câu Explore Speaking hoặc bài viết mẫu Explore Writing, Your turn | 2 |
| `Uxx-lesson-1` | Listening · … (hoặc Reading · …) | Bài X.1: từ vựng (nghe từ của audio gốc), bài nghe / đọc, ngữ pháp, phát âm, Your turn | 3 |
| `Uxx-lesson-2` | Reading · … (hoặc Listening · …) | Bài X.2, như trên | 4 |

- Look again không có video riêng. Bài viết của Look again (ví dụ hồ sơ ngắn ở Unit 1) đưa vào video Speaking.
- Intro có ba video:
  - `U00-introductions` (trang 7) và `U00-letters-numbers` (trang 8), gắn vào phiên `U00-intro-1`;
  - `U00-personal-info` (trang 9), gắn vào phiên `U00-intro-2`.
- Làm Speaking và Writing trước, Listening và Reading sau, như người học muốn (đợt 16).

### 6.2 Giọng và nhân vật

| Người nói | Giọng Kokoro | Vai |
|---|---|---|
| Emma | `af_heart` | giáo viên: giảng, hỏi, chữa |
| Tom | `am_michael` | người học: trả lời mẫu, đọc bài đọc ngôi thứ nhất của nhân vật nam |
| Mai | `af_bella` | người học Việt Nam: tự giới thiệu, bài nói mẫu, trả lời Your turn bằng ví dụ Việt Nam (Huế, Đà Nẵng, tên Việt) |

- Hồ sơ cho câu trả lời mẫu (giữ khớp giữa các unit): Mai là giáo viên tiếng Anh ở một trường ở Huế, thỉnh thoảng đi chơi xa
  với học sinh. Tom là sinh viên năm hai ở TP. Hồ Chí Minh, gia đình ở Đà Lạt (hồ sơ đầy đủ: file 06 mục 9.4). Bản cũ của
  `U03-lesson-2` cho Tom nói "In the US" — đã sửa ở đợt 34.

- Tốc độ mặc định của lệnh build là 0,9.
- Giọng là giọng Mỹ, còn audio của sách là giọng Anh. Chỗ nào khác nhau (can't, Z) thì nói rõ cả hai đều đúng, và để
  audio gốc làm mẫu.
- Mọi câu của Emma có `vi`. Câu của Tom và Mai có `vi` khi câu khó.

### 6.3 Nguồn nội dung

| Cần | Lấy ở đâu |
|---|---|
| Đề bài, chữ trên trang | Kết xuất trang Coursebook (PyMuPDF, 120 dpi) rồi đọc ảnh. PDF là bản quét, không có lớp chữ. Trang PDF = trang in + 1 (tới trang 49), + 2 (50–65), − 65 (Part 2) |
| Đáp án, ý của bài | Teacher's Book (lớp chữ sạch): `fitz.open(...)[trang - 1].get_text()`, trang theo bảng mục 3.1 |
| Lời bài nghe | `work/transcripts/<track>.txt` và `.json` (chép tự động, có mốc từng từ). Tên riêng hay sai, nên đối chiếu với trang sách và Teacher's Book |
| Mốc `start` / `end` để phát một câu | Lấy từ `words` trong `.json`: bắt đầu trước từ đầu 0,2–0,3 giây, kết thúc sau từ cuối 0,3 giây |
| Ảnh minh hoạ | `image: {pdf: course-book, page: <trang PDF>, clip: [x0, y0, x1, y1]}`, đơn vị điểm PDF (trang Part 1 rộng 562 × 828). Lấy toạ độ từ ảnh 120 dpi nhân 0,6 |
| Hình trong sách có khung đỏ (đợt 31) | Cảnh `figure` (hình lớn), `bullets` / câu điền từ `blanks` có `image` (hình bên trái); mỗi mục có `box` [x0, y0, x1, y1] cùng hệ toạ độ với `clip`, thêm `label` (nhãn đỏ, ví dụ đáp án). Lấy toạ độ bằng ảnh trang kèm lưới điểm PDF (file 09 mục 5.3a); chữ nhỏ thì đo vị trí từng từ bằng điểm ảnh (cột có mực) |

Chép lời một đĩa (một lần cho cả sách; kết quả đã commit ở `work/transcripts/`):

```bash
pip install sherpa-onnx          # model Parakeet: ~/.cache/lesson_video/asr/ (xem đầu agents/lesson_video/transcribe.py)
cd agents && python -m lesson_video transcribe ../books/book_english_unlimited_a2_elemetary 2.1 2.57
```

### 6.4 Quy trình một unit

1. Đọc trang của unit (8 trang) và Teacher's Book của unit. Ghi đáp án vào đầu kịch bản. Lập danh sách mọi bài tập của
   từng trang (1a, 1b, 2, 3a…) và đối chiếu với kịch bản trước khi dựng: mỗi bài có cảnh của nó, kể cả bài nói, bài viết,
   "listen again", luyện phát âm và đóng vai. Bài nào không làm được (trang không có trong bản quét) thì ghi ở đầu kịch bản.
2. Viết bốn kịch bản `books/book_english_unlimited_a2_elemetary/lessons/Uxx-*.yaml`. Chép phần đầu (speakers, tag)
   từ kịch bản của Unit 1. Đáp án theo mục 6.9; cuối mỗi kịch bản là cảnh `words`:
   `python -m lesson_video wordlist ../books/book_english_unlimited_a2_elemetary --unit Uxx` in sẵn dòng YAML của các
   từ A2 của unit, chạy lại tới khi báo `chưa hiện: 0`.
3. `python -m lesson_video check <kịch bản>`. Phụ đề cho audio (đợt 48, mục 6.10): `python -m lesson_video subs <kịch bản>`
   in bản nháp cho mọi dòng `track`; soát với trang sách / Teacher's Book, ghi vào `work/subs.json`, rồi `subs <kịch bản>
   --write`. `check` in ⚠ khi còn đoạn nghe chưa có phụ đề.
4. Soát cách đọc: `python -m lesson_video phonemes <kịch bản>` in phiên âm Kokoro của mọi câu có tên riêng, chữ cái,
   số, từ đồng tự (live, read, use, bow, close…) và đánh dấu ⚠ các lỗi đã gặp. Sai thì viết `say` (bảng 6.6). Từ
   riêng của unit thì thêm `--watch từ …`; `--all` in mọi câu.
5. Xem trước không tiếng: `build … --engine silent --out <thư mục tạm> --work <thư mục tạm>/w`, rồi ghép vài khung
   hình mỗi cảnh thành một ảnh để soát: chữ tràn, ảnh cắt lệch, chữ quá nhỏ.
6. Dựng thật lần lượt từng video (Kokoro dùng hết 4 lõi, mỗi video 15–20 phút). Không chạy hai lần dựng cùng lúc:
   `flock /tmp/kokoro.lock python -m lesson_video build <kịch bản> --engine kokoro`. Nhiều lệnh cùng chờ một khóa
   thì không chạy theo thứ tự gọi; muốn đúng thứ tự (xong Unit này mới tới Unit sau) thì dùng một vòng lặp đọc danh
   sách id từ file, dựng từng id rồi ghi lại id đã xong. Máy khởi động lại giữa chừng thì chạy lại lệnh: tiếng các câu
   đã đọc nằm trong `~/.cache/lesson_video/tts`, nên chỉ đọc nốt phần còn lại.
7. `python3 web/build.py`. Chạy các kiểm tra ở mục 9 file 06. Mở phiên trong app xem nút video, thêm hàng vào bảng 6.8,
   ghi 04 / 05. Commit, đẩy `main` (xem mục 6.5 cuối).

### 6.5 Quy ước kịch bản

- `track: "1.7"` phải có ngoặc kép, vì YAML đọc `1.20` thành số 1.2. Bỏ câu đọc số track ở đầu file ("Track 7"):
  `start` bắt đầu sau nó.
- Bài nghe dài có lời in sẵn trong sách thì phát nguyên bài một lần. Tới Unit 4, bài điền từ phát từng câu, mỗi câu
  một dòng `track` kèm `focus`, `reveal` ở dòng nói đáp án ngay sau. Từ Unit 5: phát cả bài (hoặc cả đoạn) rồi mở mọi
  đáp án một lần (mục 6.9).
- Bài đọc (`passage`): người đọc đọc từng câu, mỗi câu một dòng. Một dòng dài cả đoạn sẽ bị cắt ở thanh phụ đề.
  Emma chỉ ý chính bằng `mark`.
- Your turn dùng cảnh `qa`: câu hỏi kèm `pause: 1.5` (không dùng `wait` — người học tự tạm dừng, theo ý ở đợt 14),
  rồi tới câu trả lời mẫu. Ai hỏi ai trả lời thì khai `ask` / `by` (ví dụ `ask: tom, by: mai`).
- Chữ trên màn hình phải khớp lời đọc. Không viết chữ tiếng Việt vào câu tiếng Anh; nghĩa tiếng Việt để ở `vi`.
- Cảnh `letter` dùng cho hội thoại có lời in sẵn: Emma giảng trong cảnh này thì khai `roles: {emma: teacher}`, để nhãn
  không ghi "Emma is reading".
- Track bị thiếu (CD1: 1.27, 1.33, 1.36, 1.39, 1.51):
  - bài "nghe lại để kiểm tra" (1.27, 1.36) thường là các câu đã có trong bài nghe chính: cắt đúng câu đó từ track
    chính (1.26, 1.34) theo mốc từng từ;
  - bài nghe riêng không có ở track nào khác (1.33 Moira và Sam, 1.39 Ruth): nhân vật kể lại theo đáp án Teacher's Book,
    và nói rõ trên màn hình là không có audio;
  - ghi track thiếu và cách thay vào đầu kịch bản.
- Thứ tự commit (mỗi unit một lần): commit trên `origin/main`, `git push origin HEAD:main`, rồi
  `git merge -s ours origin/claude/<nhánh phiên>` và đẩy nhánh phiên. Hàng đợi dựng vẫn chạy trong lúc commit thì làm
  commit trong một `git worktree` riêng ở `origin/main`: chép file của unit sang, chạy `lesson_video prune` để
  `lessons.json` chỉ còn video đã có kịch bản, rồi dựng web và chạy kiểm tra ngay trong worktree.

### 6.6 Cách đọc (`say`) riêng của sách này

| Chữ | `say` | Ghi chú |
|---|---|---|
| Mai, Nguyen, Lan, Minh, Hoa | `My`, `Win`, `Lahn`, `Min`, `Hwah` | Tên Việt |
| Hue, Da Nang, Hanoi | `Whey`, `Dah Nahng`, `Ha Noi` | Địa danh Việt |
| Sameh, Anri, Graz, Maite, Michel, Seung-wan, Uppsala, Kyoto | `Sah-meh`, `Ahn-ree`, `Grahts`, `My-tay`, `Mee-shell`, `Sung-wan`, `Oop-sah-lah`, `Kee-oh-toh` | Tên riêng trong sách |
| Chữ cái rời: A, B, C, D, E, F, G, H, I, J, K, L, R, W, Y, Z | `eigh`, `bee`, `see`, `dee`, `ee`, `ef`, `gee`, `aitch`, `eye`, `jay`, `kay`, `el`, `ar`, `double-you`, `why`, `zee` | Đánh vần: tách bằng dấu chấm `en. gee. you.` |
| 0161 228 3434 · 152 · M20 6RU | `oh one six one, double two eight, three four three four` · `a hundred and fifty-two` · `em twenty, six, ar, you` | Số điện thoại, số nhà, mã bưu chính |
| bows (cúi chào) | `boughs` | Kokoro đọc /boʊz/ (cái nơ) |
| "the sound ay", "a short e" | viết lại câu, không đánh vần âm | Kokoro đọc ay là /aɪ/, e là /iː/ |
| page 7, Exercise 3, lesson 1.1 | `page seven`, `Exercise three`, `lesson one point one` | Số đứng riêng đọc chắc hơn khi viết thành chữ |
| lives, live (động từ) | `livz`, `liv` | Sau danh từ, tên riêng ("My mother lives", "Erkan lives") và trong danh sách từ, Kokoro đọc /laɪvz/, /laɪv/. Sau đại từ (he lives, I live) thì đúng. Lệnh `phonemes` báo ⚠ |
| use, uses (động từ) | `yooz`, `yoozes` | Câu mệnh lệnh ("Use these phrases", "For the past, use was …") và sau danh từ ("people use both", "nobody uses"), Kokoro đọc /juːs/ như danh từ. "Can I use", "We use" thì đúng. Lệnh `phonemes` báo ⚠ |
| 2009, 1989, 31 July, August 1 and 2, 9am | `two thousand and nine`, `nineteen eighty-nine`, `the thirty-first of July`, `August first and second`, `nine eigh em` | Năm, ngày tháng, giờ |
| Ju-Yung, Kildare, Sofasurfing.com | `Joo-young`, `Kill-dare`, `Sofa surfing dot com` | Tên riêng Unit 2 |
| xin chào, bún bò Huế, Tết, tầng mười | `sin chow`, `Boon baw Whey`, `Tet`, `tung moo-ee` | Chữ Việt trong câu tiếng Anh: viết chữ Việt ở dòng thoại, cách đọc gần đúng ở `say`. Không có `say` thì Kokoro đánh vần từng chữ cái ("Tết" thành "T, letter one, E…"); `phonemes` báo ⚠ từ đợt 34 |
| Léon, Martine Duplessis, Chin-Mae | `Lay-on`, `Mar-teen Doo-plessy`, `Chin-May` | Tên riêng Unit 3 (đợt 34). Kokoro đọc Chin-Mae /tʃɪnmiː/, Duplessis /duːpləsɪs/; Rocio đọc /roʊsioʊ/ (audio gốc đọc kiểu Tây Ban Nha), chấp nhận được |
| Sang-mi, Onyinye, Mari, Miki | `Sahng-mee`, `Oh-neen-yeh`, `Mah-ree`, `Mee-kee` | Tên riêng Unit 4 (đợt 31). Kokoro đọc Onyinye /ˈɑːnɪɪnaɪ/, Mari /mæɹi/ |
| Moggridge, Andreas Pavel, Stereobelt, DynaTAC 8000X | `Mog-rij`, `Ahn-dray-as Pah-vel`, `Stereo-belt`, `Dye-na-tack eight thousand ex` | Bài đọc Unit 4 |
| AT&T, NASA, $3,995, 1970s | `eigh tee and tee`, `Nasa`, `three thousand, nine hundred and ninety-five dollars`, `the nineteen seventies` | Chữ viết tắt, giá tiền, thập niên |
| Da Lat, Da Nang, pho | `Dah Lot`, `Dah Nahng`, `fuh` | Địa danh, món ăn trong câu trả lời mẫu của Tom và Mai |
| Ho Chi Minh City | `Ho Chee Min City` | Kokoro đọc Chi là /kaɪ/ (chữ Hy Lạp). `phonemes` báo ⚠ từ đợt 33; đã sửa ở U04-target, U05 và IELTS U04-speaking-2 |
| José Luis Garcia, San Luis, Chorrillos, Paceville | `Ho-say Loo-ees Gar-see-a`, `San Loo-ees`, `Cho-ree-yos`, `Pah-cheh-ville` | Bài đọc Unit 5 (5.1) |
| Estrella, Alicja, Kafé Kontakt, Seollal | `Ess-trella`, `Ah-leets-ya`, `Kafay Kontakt`, `Sol-lahl` | Tên riêng Unit 5 (5.2, Target, Explore) |
| Mai's, DVDs, 3-bed, 8th February | `My's`, `D V Ds`, `three-bed`, `the eighth of February` | Sở hữu cách của tên Việt, chữ viết tắt số nhiều, quảng cáo phòng |
| close (động từ: đóng cửa) | `cloze`, `clozes` | Bảng từ Unit 5. Tính từ close (gần: close to, too close) Kokoro đọc đúng /kloʊs/ nhưng `phonemes` vẫn báo ⚠ — để nguyên, ghi ở đầu kịch bản |
| €8.50, €1.50 · 5.99, 79.95 | `eight euros fifty`, `one euro fifty` · `five ninety-nine`, `seventy-nine ninety-five` | Giá trên thực đơn, giá trong cửa hàng (Unit 6, đợt 61) |
| strawmatoes · CDs · 2001 | `straw-maytoes` · `see-deez` · `two thousand and one` | Unit 6 (6.1, 6.2). Để nguyên thì Kokoro đọc strawmatoes /strɔːmɑːtoʊz/, không vần với tomatoes |
| Ahmed's, Carolina, Johan | `Ah-med's`, `Caro-leena`, `Yo-hahn` | Explore Writing Unit 6. Kokoro đọc /ˈæxmɛdz/, /kæɹəˈlaɪnə/, /ˈdʒoʊhæn/; Luigi's, Mario, Denise, Fenlon đọc đúng |
| Mrs Thu, Linh, Nam | `Mrs Too`, `Lin`, `Nahm` | Tên trong lời nhắn mẫu của Mai (Unit 6) |
| live (tính từ: live music), mạo từ a đứng riêng ("many, a, an") | `lyve`, `eigh` | Mục từ live ở Unit 6: động từ viết `liv`, tính từ viết `lyve` để hai từ đọc khác nhau |
| Dorien, Dagmara, Dmitri, Liam, Geoff, Annabel | để nguyên | Tên riêng Unit 7, Kokoro đọc được |
| 50kg · -ing · St Petersburg · 5.30 | `fifty-kilo` · `eye en gee` · `Saint Petersburg` · `five thirty` | Unit 7 (đợt 62) |
| áo dài | `ao zai` | Trang phục của Mai; không có `say` thì Kokoro đánh vần |
| Vikram Seth · Onyinye · Coco Chanel | `Vikrum Sayt` · `Oh-neen-yeh` · để nguyên (viết `Shannel` là sai trọng âm) | Tên riêng Unit 8 |
| sari · bindi · yunnori · José Luis | `sah-ree` · `bin-dee` · `yoon-norry` · `Ho-say Loo-ees` | Unit 8 (đợt 63) |
| close (tính từ: thân) | để nguyên | `phonemes` báo ⚠ vì close động từ; tính từ /kloʊs/ là đúng, đừng đổi thành `cloze` |
| Lower Sydenham · Lewisham | `Lower Siddenum` · `Lewishum` | Địa danh London, Unit 9 |
| auto-rickshaw · cyclo · Le Loi | `auto rick-shaw` · `sick-low` · `Lay Loy` | Unit 9 (đợt 64) |
| use / uses (động từ) | `yooz` / `yoozes`, hoặc `{{use|yooz}}` | Kokoro đọc như danh từ /juːs/; `phonemes` báo ⚠ |
| Annarth · Niankoro · Souleymane Cissé | `Ah-narth` · `Nee-an-koro` · `Soo-lay-mahn See-say` | Tên trong chương trình phim Unit 10 |
| p.m. · a.m. · 30th | `pee em` · `eigh em` · `thirtieth` | Unit 10 (đợt 65) |
| Khoa | `Kwah` | Bạn thân của Tom |
| Kuma · kumo | `Koo-mah` · `koo-moh` | Từ tiếng Nhật trong truyện Unit 11 |
| perdón · lo lamento · Entschuldigung | `pair-dohn` · `lo lah-men-toe` · `ent-shool-dee-goong` | Across cultures Unit 11 |
| Kuala Lumpur | `Kwala Loompoor` | Unit 11 (đợt 66) |
| sachet | `sash-ay` | Hộp thuốc Unit 12 |
| close your eyes | `cloze your eyes` | Động từ close (đóng, nhắm) |
| three times a day · 24 hours | để nguyên · `twenty-four hours` | Unit 12 (đợt 67) |
| Salto Angel · Güell · Gaudí | `Salto Ahn-hel` · `Gwell` · `Gow-dee` | Unit 13 (đợt 68) |
| Taj Mahal · Agra · Parekupa-Meru | `Tahj Mahal` · `Ahgra` · `Pah-reh-koo-pah Meh-roo` | Bài đọc Unit 13 |
| read (quá khứ, phân từ) | `red` | Hiện tại hoàn thành: I've read → `I've red` |
| Macau · Marek · Poznan | `Muh-cow` · `Mah-rek` · `Poz-nan` | Unit 14 (đợt 69) |
| Au Joyeux Druide · Le Baluchon · Joel Migneault · Lake Chrétien · Saint-Georges · du Parc | `Oh Zhuh-wah-yuh Drew-eed` · `Luh Bah-loo-shon` · `Joel Meen-yo` · `Lake Kret-yen` · `San Zhorzh` · `doo Park` | Tên tiếng Pháp trên trang web Unit 14 |
| Hoa (tên) | `Whah` | `Hwah` bị đánh vần chữ H |
| Ms · Sameh | `Miz` · `Sah-meh` | Intro (đợt 71); "Ms" bị đánh vần M-S |
| 0161 228 3434 · 1111 · 0 | `oh one six one, double two eight, …` · `double one double one` · `oh` | Số điện thoại kiểu Anh |
| Tran (họ của Tom) | `Chan`, đánh vần T-R-A-N | Intro |
| Maite · Michel · Roberto | `My-tay` · `Mee-shell` · `Ro-bear-toe` | Unit 1 (đợt 72) |
| bow, bows (cúi chào) | `bough`, `boughs` | Viết `bouzz` bị đọc như "booze" — soát bằng `phonemes` trước khi dựng |
| Junko · Akio · Rumi · Huy | `Joon-ko` · `Ah-kee-oh` · `Roomi` · `Hwee` | Sơ đồ bạn bè tr. 11, em trai của Mai |
| Seung-wan · Uppsala · Agata | `Sung-wahn` · `Oop-sah-la` · `Ah-gah-ta` | Explore Unit 1 |
| Ireland · Galway · the USA | `Eye-er-land` · `Gall-way` · `the you ess eigh` | Unit 2 (đợt 73) |
| Sofasurfing.com | `sofa surfing dot com` | Trang web trong sách |
| he / she says | `sez` | `says` bị đọc dài |
| Angharad · Eid-al-Fitr | `Ang-harrad` · `Eed al Fitter` | Tên người tr. 18, ngày lễ tr. 24 |

### 6.7 Lỗi đã gặp

- Thanh đầu video luôn ghi "IELTS Target 5.0". Nay lấy tên sách từ `book.json` (đợt 19).
- Phát audio của sách mà thanh phụ đề chỉ có nhãn track ("1.48 · Sang-mi and Mick"), người học không thấy lời (đợt 48:
  "kể cả audio nói cũng phải show transcript ra luôn"). Mọi dòng `track` có `sub` (mục 6.10); test chặn từ Unit 4.
- Phụ đề một dòng quá dài bị cắt. Đã tách bài đọc thành từng câu (6.5).
- Ảnh cắt dính cả chữ của bài tập bên dưới: chấp nhận được khi chữ đó là đề bài (tranh chào hỏi Unit 1).
- Máy khởi động lại giữa lúc dựng: chạy lại lệnh dựng, các câu đã đọc lấy lại từ bộ nhớ đệm.
- Lệnh chờ `while pgrep -f <tên>` tự khớp với chính nó và không bao giờ dừng. Kiểm tra bằng
  `ps aux | grep "[t]ên"`.
- Ảnh dải tranh `grid: 4` chia đều theo bề ngang, nên nhãn tròn A–D ở góc tranh bị cắt sang ô bên cạnh. Chọn `clip`
  bắt đầu trước nhãn của tranh đầu khoảng 12 px (ảnh 120 dpi) để mỗi ô chứa trọn nhãn của nó. Xem ảnh đã cắt:
  `Slides(sc.load(p), sc.book_dir(p)).images[<số cảnh>].save("x.png")` (Unit 2, bài 2.1).
- Cảnh `bullets` tự đánh số, nên `en` không bắt đầu bằng "1 …" (thành "1 1 …").
- Cảnh `vocab` mà dòng đầu không có `focus` sẽ hiện "Listen and repeat · Nghe và nhắc lại theo bạn Tom". Dòng đầu
  đặt `focus: 0` khi người đọc mẫu không phải Tom (ví dụ audio gốc).
- Cảnh `letter` mà Emma đọc to cả thư (thư trả lời của Erkan, Unit 2) thì không khai `emma: teacher`: nhãn ghi "Emma
  is reading" là đúng. Lời giảng đặt ở cảnh trước hoặc sau.
- Đợt 31 (hình trong sách, Unit 4):
  - Một câu chứa hai chỗ cần khung đỏ (Grammar 2: "cost … bought") thì cắt câu thành hai dòng thoại, mỗi dòng một `focus`.
    Đừng đọc lặp lại cả câu.
  - Hình rộng mà nhiều chữ (bài báo cả trang, hai email cạnh nhau) thu vào khung thì chữ quá nhỏ. Cắt thành dải, mỗi dải
    một cảnh: bài báo ba dải, mỗi email hai dải.
  - Khung đỏ lệch một từ: chữ in nhỏ khó đọc trên lưới 25 điểm. Vẽ lưới 10 điểm ở độ phóng 3–4, hoặc đo vị trí từng từ
    bằng cột điểm ảnh có mực (PyMuPDF + numpy), rồi xem lại khung hình bằng bộ đọc im lặng.
  - Ước lượng im lặng bài 4.1 là 11:09, quá 10 phút: gộp hai cảnh đoán đúng / sai vào cảnh câu hỏi và cảnh đọc bài, phát
    bài nghe 1.46 một lần rồi chữa sáu câu bằng hai dòng thoại. Bản dựng thật 9:59.
- Đợt 32 (đáp án sau khi đọc, bảng từ, Unit 5):
  - Bài 5.2 ước lượng 10:58, nên bản đợt 32 bỏ phần trọng âm câu (bài nghe 2.6) và sáu bài khác để giữ dưới 10 phút.
    Đợt 33 người học yêu cầu làm đủ: video dài hơn 10 phút cũng được, e2e nhận nhãn "· m:ss" từ 10 phút trở lên (mục 6.1).
  - Câu điền từ có `n: a` mà `q: "a ___"` thì hiện "a. a ___": để `q: "___"`.
  - Cắt bài báo thành cột / dải bằng mắt hay cắt ngang dòng chữ: đo dải dòng bằng hàng điểm ảnh có mực rồi cắt ở khe
    giữa hai dòng.
  - Chữ màu (cụm tô xanh trong lời thoại, nhãn "Unit 5" đỏ) nhạt hơn ngưỡng mực xám nên không có trong dải đo được: đo
    riêng theo màu (kênh R / G / B), hoặc suy ra từ khoảng cách đều giữa các dòng.
  - Hình rộng hai cột (câu hỏi bài 2a Keyword) đặt bên trái câu điền từ (khung 520 px) thì chữ quá nhỏ: bỏ hình ở cảnh
    đó, hình trang sách đã có ở cảnh trước.
  - `box` của mục chỉ hiện khi có dòng thoại `focus` vào mục đó. Cảnh chỉ có dòng `reveal` thì đừng khai `box`.
  - Part 2 PDF chỉ có 58 trang: không có trang in 124, 128, 143 (Personal space quiz, Vocabulary reference). Kịch bản
    không dẫn người học tới các trang đó.
- Đợt 34 (Unit 3–4 làm lại theo khuôn đáp án hiện sau, mục 6.9):
  - Nhãn đỏ (`label`) trên bài đọc, tranh hay email lúc đang đọc là lộ đáp án. Bản đợt 31 của Unit 4 ghi inventor / year /
    price trên bài báo, tên đồ vật trên tranh 12 đồ dùng, start / news / finish trên email. Nhãn lại chỉ hiện ở mục đang
    `focus`, nên không dùng được để hiện mọi đáp án một lần. Cảnh đọc không có nhãn; đáp án ở cảnh `blanks` / `pairs` /
    `compare` sau bài đọc. Nhãn chỉ dùng cho chú thích không phải đáp án và không được đè lên chữ cần đọc.
  - Cảnh `errors` luôn hiện câu sai và câu đúng cùng lúc, nên chỉ dùng cho "Lỗi hay gặp". Bài tập sửa câu (thêm dấu câu, bài
    4a Explore Writing Unit 4): làm trên hình trang sách (`figure`, `pause: 1.5`), rồi cảnh `blanks` hiện tất cả câu đúng.
  - Bảng nhỏ của sách (thang tần suất, bảng trọng âm, bảng câu hỏi do / does) đặt bên trái danh sách câu (khung 520 px) thì
    không đọc được. Dùng cảnh `figure` cả bề ngang để làm, rồi cảnh `blanks` không hình để hiện đáp án.
  - Một câu có chỗ trống ở hai vế (Yes, they ___. / No, they ___.) tách thành hai mục 2a, 2b, mỗi mục một đáp án.
  - Nghe lại từng câu để nhắc theo (1.42, 1.45, 1.47) đứng sau dòng `reveal` được: mỗi dòng `track` một đoạn, có `focus`.
    Bài nghe để làm hay để kiểm tra thì phải đứng trước `reveal` đầu tiên (test kiểm, mục 6.9).
  - Track không có file: 1.33 (Moira và Sam) thì Tom và Mai kể lại, người học đánh dấu trên bảng của sách rồi mới hiện đáp
    án; 1.36 thì phát câu hỏi từ 1.34, Tom đọc câu trả lời ngắn; 1.39 (Ruth) thì Emma kể lại theo Teacher's Book; 1.51 thì
    Emma đọc năm câu. Bài 3b của bài 3.1 cần lời bài nghe tr. 149, bản quét không có, nên không làm.
  - Đo mức âm ở hai đầu đoạn cắt (cửa sổ 50 ms) sau khi viết kịch bản: tám đoạn của 1.34, 1.38 bắt đầu hoặc kết thúc giữa
    chữ, đã dời vào khoảng lặng (tìm bằng mốc từng từ trong `work/transcripts/` và mức âm 20 ms). Hội thoại 1 của 1.38 có
    tiếng ồn quán cà phê (~52 dB, lời nói ~74 dB): ở đó đầu / cuối đoạn đo được 50–54 dB vẫn là khoảng giữa hai chữ.
  - Cảnh đáp án chỉ có một câu "Here are all the answers." rồi hết: đáp án hiện chưa tới 3 giây đã sang cảnh khác (đo trên
    bản dựng: bài 3 của `U04-lesson-1` 2,7 giây cho mười đáp án). Tìm bằng bộ đọc im lặng (thời gian từ lúc mở mọi đáp án tới
    hết cảnh). Đã thêm phần đọc lại đáp án ở 11 cảnh của Unit 3–5 (cả `U05-explore` bài Keyword 2a), dựng lại các video đó.
  - Chữ Việt có dấu trong câu tiếng Anh (Tết, tầng mười) mà không có `say` thì Kokoro đánh vần từng chữ cái. Câu "tầng
    mười" của Mai ở `U05-lesson-1` (đợt 32) bị lỗi này: đã thêm `say`, dựng lại. Lệnh `phonemes` nay báo ⚠ mọi chữ riêng của
    tiếng Việt (ă, â, đ, ê, ô, ơ, ư và chữ có dấu thanh); é trong José, Léon không bị báo.
- Đợt 61 (Unit 6):
  - Dựng trên máy mới, video ra giọng Flite mà lệnh vẫn báo thành công. Hugging Face giới hạn lượt tải, hai file giọng
    (`af_kore.bin`, `bf_isabella.bin`) chỉ là một dòng báo lỗi 191 byte; thư mục giọng có một file hỏng thì `--engine auto`
    bỏ cả Kokoro và đọc bằng Flite. Luôn dựng bằng `--engine kokoro` (hỏng thì dừng ngay), mỗi file giọng phải đủ 522 240
    byte; lấy lại từ gói npm `kokoro-js@1.2.1` (thư mục `voices/`, giống hệt bản Hugging Face).
  - Đoạn phát lại bắt đầu giữa một câu phụ đề thì thanh phụ đề hiện cả câu, nhiều hơn lời đang nói ("Thanks. How much is
    that?" trong khi chỉ phát "How much is that?"). Tách câu trong `work/subs.json` đúng chỗ đoạn bắt đầu rồi ghi lại `sub`.
  - Audio đọc từng mục (2.16, 2.18, 2.19) có khoảng lặng 2,5–3,6 giây giữa các mục: mỗi mục một dòng `track`.
  - Cảnh `match` không vẽ `box`. Muốn khung đỏ trên hình thì thêm cảnh `figure` cùng `clip` (sơ đồ bài 6.1: nối và kiểm tra ở cảnh
    `match`, rồi nhắc theo ở cảnh `figure` có khung trên từng biểu tượng).
  - Bài báo chữ nhỏ, khung đỏ vẽ từng dòng đè lên chữ dòng dưới: gộp các dòng liền nhau cùng bề ngang thành một khung, chỉ dòng
    đầu và dòng cuối của câu có khung riêng.
  - Lời nhắn viết tay nghiêng 7,5° (note 5, tr. 56): `image.rotate: 7.5` rồi lấy `clip`, `box` trên trang đã xoay.
- Đợt 62 (Unit 7):
  - Model Kokoro bản đầy đủ (`onnx/model.onnx`, 326 MB, cùng kho Hugging Face) đọc nhanh hơn bản q8 khoảng 2,3 lần trên máy có AVX-512 (9,6 giây so
    với 21,7 giây cho 16 giây tiếng, một luồng), giọng như nhau: video 13 phút dựng hết khoảng hai phút. Dựng với
    `--engine kokoro --model ~/.cache/lesson_video/kokoro/model.onnx --jobs 4`.
  - Track chỉ có tiếng động (2.24) vẫn phải có phụ đề: ghi tiếng động trong ngoặc, ví dụ "(Sounds: the sea)", không ghi lời giải của bài đoán. Nhận ra
    tiếng động bằng mô hình gắn nhãn âm thanh của sherpa-onnx (`sherpa-onnx-zipformer-small-audio-tagging-2024-04-15`).
  - Bài báo nhiều cột: cắt thành dải rộng 240–260 điểm để chữ đủ to (tỉ lệ từ 2,5 trở lên); trang web bốn ý kiến (Unit 8) mỗi ý kiến một cảnh.
- Đợt 63 (Unit 8):
  - Khung đỏ theo câu trong đoạn văn in phải đo bằng khoảng trắng giữa các từ trên ảnh phóng to, không ước theo mắt: ước lệch 5–10 điểm là khung cắt ngang
    chữ. Hai khung của một câu không được chồng lên nhau: chia theo dòng.
  - Cảnh nhiều ảnh nhỏ (ba ảnh A–C) chiếu chung thì mỗi ảnh chỉ bằng con tem: mỗi ảnh một cảnh `figure`. Trang web có bốn ý kiến: mỗi ý kiến một cảnh.
  - Phiên âm trong câu điền viết cả hai dấu gạch chéo (/ˈlɪsən/); phông của slide có đủ ký hiệu IPA, `check` báo nếu thiếu.
- Đợt 64 (Unit 9):
  - Khung của từng câu trong bài đọc: nhập y của mỗi dòng và chữ của dòng (dấu ngắt câu đánh dấu), máy tìm khoảng trắng giữa các từ trên ảnh 4× rồi tính x:
    khung vừa khít chữ, không phải chỉnh bằng mắt.
  - Nhận ra ai nói câu nào trong track nhiều người bằng mô hình giọng nói (sherpa-onnx, `wespeaker_en_voxceleb_CAM++.onnx`): so từng câu với vài câu đã
    biết chắc; dùng để ghi tên người nói trong phụ đề.
  - Giữa số thứ tự và câu của nhiều track có khoảng lặng dài: lượt kiểm tra phát từng mục, lượt nhắc theo cắt bỏ số thứ tự.
- Đợt 65 (Unit 10):
  - Đoạn audio chỉ có nhạc và tiếng động (tám đoạn phim 3.1): phụ đề tả tiếng động ("scary music, a scream"), không gọi tên loại phim vì đó là đáp án.
  - Cảnh `pairs` cũng phải có ít nhất một dòng đọc lại sau `reveal`; `qa` không nhận `image`: muốn có hình thì đặt một cảnh `figure` ngay trước.
  - Ghi chú dọc (giấy nhớ của Jon) ghép chung thì chữ quá nhỏ: tách thành ba cảnh, mỗi cảnh một, hai tờ.
- Đợt 66 (Unit 11):
  - Hội thoại hai người cùng giới, không có lời ghi trong sách: bản nghe chép tự động gán nhầm người nói (3.14 mở đầu bằng lời Belinda); kiểm bằng mô hình
    giọng nói rồi mới ghi tên vào phụ đề.
  - Nghe kể chuyện theo tranh: cảnh `figure` có `track` kèm `focus`, mỗi đoạn một khung đỏ quanh tranh đang được kể.
  - Nhắc theo sau câu hỏi trong track (người học trả lời): `pause` 1,4 là tối đa, cộng khoảng cách giữa hai dòng vẫn dưới 3 giây.
- Đợt 67 (Unit 12):
  - Chữ trên hộp thuốc nhỏ và nghiêng: cắt từng mảng (mặt trước, cách dùng, liều dùng) thành cảnh riêng, khung đỏ quanh cả mảng vì dòng chữ nghiêng.
  - Câu "It takes … to do my food shopping" đọc thành tiếng phải thay dấu … bằng lời (`say`: "It takes, how long, to do …"), không thì giọng đọc liền một hơi.
  - Bài có tính y tế: Emma nhắc đây là mẹo trên mạng, ốm nặng thì đi khám.
- Đợt 68 (Unit 13):
  - Bài đọc nằm ở trang thẻ cuối sách: tr. 123 có trong bản quét, tr. 127 không. Kiểm trang trước khi soạn; con số không rõ nghĩa thì bỏ, không đoán.
  - Ba ảnh nhỏ xếp dọc (tr. 111), hai khung tình huống xếp dọc (tr. 112): tách mỗi ảnh một cảnh, chữ mới đủ to.
  - 3.40 và 3.43 có nhiều người nói, bản nghe chép tự động gán nhầm: kiểm bằng mô hình giọng nói rồi mới ghi tên vào phụ đề.
- Đợt 69 (Unit 14):
  - Bài đọc nhiều cột, chữ nhỏ (tr. 114): mỗi cảnh hai ý, khung đỏ quanh cả ý.
  - Trò chơi trên bàn cờ: `figure` có khung đỏ ở ô đang đứng; Mai và Tom đi vài lượt đúng luật (mặt ngửa 1 ô, mặt sấp 2 ô) rồi người học trả lời cùng câu hỏi ở `practice`.
  - Email in hơi nghiêng: khung theo câu nới 1 pt mỗi phía là đủ, không cần `rotate`.
  - Bài viết tự do (Explore Writing 6a): đề bài đứng ở cảnh `bullets` riêng, bài mẫu ở cảnh `letter` sau đó, để người học viết xong mới thấy mẫu. Unit 7–13 để đề và mẫu chung một cảnh `letter`.
- Đợt 71 (Intro):
  - Cột của cảnh `compare` chỉ hiện 7 dòng: tám ngôn ngữ phải chia hai cột (4 + 4), dòng thứ tám bị cắt mất.
  - Nhân vật trong audio trùng tên nhân vật của video (Tom ở trường Allendale): nói rõ "His name is Tom, too" ngay lúc giới thiệu ảnh.
  - Ảnh người trong vòng tròn nằm chồng lên lời của người khác: lúc hỏi tên khoanh ảnh, lúc đọc khoanh lời.
- Đợt 72 (Unit 1):
  - Mốc `end` của đoạn nghe phải sau khi từ cuối nói xong: mốc hết câu trong lời chép có thể sớm hơn tiếng thật vài phần mười giây (1.17, 1.18, 1.19). Lệnh `subs` báo ⚠; đoạn cuối file thì để dư 0,1–0,2 giây.
  - Bài nói mẫu phải khớp hồ sơ nhân vật (file 06 mục 9.4): bản đầu cho đồng nghiệp của Tom làm quản lý quán cà phê, trong khi quản lý là nữ; đổi thành đầu bếp.
  - Cách đọc tự viết (`say`) cũng phải qua lệnh `phonemes`: `bouzz` (bows) ra /buːz/; phát hiện sau khi dựng, sửa thành `boughs` và dựng lại.
  - Lời hội thoại dài in một cột (1.19) để nguyên một hình thì chữ nhỏ: chia hai cảnh `figure`, mỗi cảnh nửa lời.
  - Ảnh người có khung chữ chồng lên (hồ sơ Roberto, Adam): cắt ảnh bên trong mép khung chữ để ảnh sạch.
- Đợt 73 (Unit 2):
  - Email in nghiêng (tr. 24): `image.rotate` −1,7 và 1,3 độ rồi đo `clip`, `box` trên trang đã xoay — khung đỏ theo câu mới thẳng dòng.
  - Bài "thêm in vào câu" (Keyword 2a): câu của sách hiện ở cảnh `figure` để làm; cảnh `blanks` có sẵn chỗ trống thì lộ vị trí, nên chỉ dùng để hiện đáp án.
  - Thiếu track nghe kiểm tra (1.27): cắt đúng năm cặp hỏi – đáp từ 1.26, kiểm tra bằng các đoạn đó trước khi hiện đáp án.
- Đợt 74 (Unit 3):
  - File nghe đọc danh sách (từ, cụm từ, câu đánh số) thường nghỉ 3–5 giây giữa các mục: viết mỗi mục một dòng `track`, `pause` 0,3–0,4, đừng phát liền cả file.
  - Câu mẫu đứng trước chỗ người học viết thì thành bài chép: đề ở cảnh `bullets` (có `pause`), câu mẫu ở cảnh `letter` ngay sau.
  - Khung đỏ lấy theo mắt dễ lệch một hàng: đo lại bằng OCR trang (bảng Pronouns, bảng Moira – Sam).

### 6.8 Độ phủ video

In lại bằng: `cd agents && python -m lesson_video coverage ../books/book_english_unlimited_a2_elemetary --unit U03 --unit U04`
(mỗi unit cần in một `--unit`; bỏ `--unit` thì in mọi unit).

#### U00 · Intro · About you — 2/2 phần có video, 3 video, 24:50 (đợt 71: làm lại, bản cũ 19:24)

| Phần | Trang | Video | Dài | Chương |
|---|---|---|---|---|
| Giới thiệu bản thân · quốc gia, ngôn ngữ, chữ cái và số | sách tr. 7–8 | `U00-introductions` — Speaking · Introduce yourself: countries, languages, My name's … | 6:59 | 11 |
| Giới thiệu bản thân · quốc gia, ngôn ngữ, chữ cái và số | sách tr. 7–8 | `U00-letters-numbers` — Listening · Letters, numbers and addresses: a phone call about a yoga course | 10:43 | 13 |
| Thông tin cá nhân và can · đăng ký khoá học | sách tr. 9 | `U00-personal-info` — Grammar · Personal information, my / your, can: questions about you | 7:08 | 13 |

Làm lại theo khuôn của Unit 5–14 (mục 6.1, 6.9, 6.10); audio 1.1–1.6 phát đủ, có phụ đề từng câu:
- `U00-introductions` (7 cảnh có hình, 2 từ A2): sáu người tr. 7 (ảnh, rồi vừa nghe vừa đọc từng lời giới thiệu, 1.1), đánh số theo thứ tự nghe; sáu nước và tám ngôn ngữ (1.2: nghe kiểm tra, nhắc từng từ), năm nước nữa; sáu câu tự giới thiệu với câu mẫu của Mai; làm quen trong nhóm.
- `U00-letters-numbers` (6 cảnh có hình, 3 từ A2): hai ảnh và phiếu đăng ký khóa yoga (giải thích từng dòng), cuộc gọi của Agata (1.3: nghe cả bài để điền, rồi nghe lại từng ô); bảng chữ cái; chín địa chỉ, mã bưu chính, số điện thoại (1.4) và năm địa chỉ email, trang web (1.5: cách đọc, nước nào); đọc và ghi lại thông tin của một người bạn.
- `U00-personal-info` (4 cảnh có hình, 2 từ A2): bảy câu hỏi và câu trả lời của Agata (nối, rồi nhìn câu trả lời nói câu hỏi); bảng I – my … they – their và ba câu điền; phiếu tr. 122: Mai hỏi Tom, người học ghi rồi kiểm tra; can / can't (1.6), tám câu Can you …?, bảng tự đánh giá.
- Không làm được hoặc làm khác sách: lời ghi tr. 148 (bài Listening 1b nghe lại từng ô thay cho đọc lời ghi), Grammar reference tr. 131 (cách dùng can tự soạn).

#### U01 · People in your life — 4/5 phần có video, 4 video, 45:09 (đợt 72: làm lại, bản cũ 26:33)

| Phần | Trang | Video | Dài | Chương |
|---|---|---|---|---|
| Bài 1 · nghe – đọc, từ vựng, ngữ pháp | sách tr. 10–11 | `U01-lesson-1` — Listening · Nice to meet you: people you know, 's, am / is / are | 11:34 | 16 |
| Bài 2 · nghe – đọc, từ vựng, ngữ pháp | sách tr. 12–13 | `U01-lesson-2` — Reading · Life's work: Rob's jobs, talking about jobs, was / were | 10:41 | 16 |
| Target activity · nhiệm vụ nói | sách tr. 14 | `U01-target` — Speaking · Talk about someone you know well: how you know people, past and present | 9:03 | 12 |
| Explore Speaking · từ khoá và giao tiếp | sách tr. 15–16 | `U01-explore` — Explore Speaking · OK, greetings, Sorry, can you say that again? | 13:51 | 24 |
| Look again · ôn tập và tự đánh giá | sách tr. 17 | không làm video riêng (mục 6.1); bài viết hồ sơ ngắn (1b) nằm trong `U01-target` | — | — |

Làm lại theo khuôn của Unit 5–14 (mục 6.1, 6.9, 6.10); audio 1.7–1.19 phát đủ, có phụ đề từng câu:
- `U01-lesson-1` (7 cảnh có hình, 4 từ A2): hai ảnh bữa tiệc của Rob (từng người), 15 từ chỉ người, đoán họ là ai rồi nghe kiểm tra (1.7); từ một và hai âm tiết (1.8: làm, kiểm tra, nhắc lại); sở hữu 's; kể lại những người ở bữa tiệc; hội thoại của James, Isobel và Maite (1.9) với năm cụm từ; làm quen ở bữa tiệc; am / is / are (1.10), câu hỏi với Are, Is (1.11), sơ đồ năm người quen và năm câu hỏi.
- `U01-lesson-2` (8 cảnh có hình, 13 từ A2): bốn ảnh nghề; đoán việc đầu tiên, tốt nhất, tệ nhất của Rob rồi đọc trọn bài phỏng vấn "Life's work" (khung đỏ theo câu), xếp năm việc theo thứ tự; năm cặp từ trái nghĩa nói về công việc (1.12), ý kiến về việc của Rob và bảy nghề khác; was / were (1.13), Sally kể việc đầu tiên (1.14); hỏi đáp về việc làm, việc làm cả đời có tốt không.
- `U01-target` (7 cảnh có hình, 5 từ A2): ảnh và lời của Michel, Donna (1.15): quen nhau thế nào, hai hồ sơ Roberto và Adam; năm câu nói cách quen nhau và thay từ (1.16); ghi ý, bài nói mẫu của Mai (bạn Lan) và Tom (anh Minh ở quán cà phê), hỏi đáp, bài nói của người học; viết hồ sơ ngắn (Look again 1b, tr. 17).
- `U01-explore` (11 cảnh có hình, 5 từ A2): từ OK: bốn ảnh, bốn hội thoại, bốn nghĩa, luyện và trả lời sáu câu; sáu cách chào, Hàn Quốc (1.17) và nước Anh (1.18), năm tình huống ở Việt Nam, các nền văn hóa khác; Maite và Krishnan (1.19: nghe, đọc lời theo audio), câu xin nhắc lại và câu kiểm tra, Sorry, which …?, who / where / when, hai hội thoại, năm câu của người học và hỏi lại.
- Không làm được hoặc làm khác sách: bảng nghề tr. 145 (Vocabulary 6: bảy nghề tự chọn, có ba nghề trong bảng từ A2), Grammar reference tr. 132–133.

#### U02 · Away from home — 4/5 phần có video, 4 video, 44:43 (đợt 73: làm lại, bản cũ 27:51)

| Phần | Trang | Video | Dài | Chương |
|---|---|---|---|---|
| Bài 1 · nghe – đọc, từ vựng, ngữ pháp | sách tr. 18–19 | `U02-lesson-1` — Listening · I miss my friends; Would you like …? offers, requests, a / an / some | 15:40 | 18 |
| Bài 2 · nghe – đọc, từ vựng, ngữ pháp | sách tr. 20–21 | `U02-lesson-2` — Reading · Sofasurfing: two profiles, present simple, interests and wants | 10:46 | 15 |
| Target activity · nhiệm vụ nói | sách tr. 22 | `U02-target` — Speaking · Take care of a guest: offers, interests, What would you like to do? | 7:21 | 10 |
| Explore Writing · từ khoá và viết | sách tr. 23–24 | `U02-explore` — Explore Writing · in, finding information, an email to a host | 10:56 | 15 |
| Look again · ôn tập và tự đánh giá | sách tr. 25 | không làm video riêng (mục 6.1) | — | — |

Làm lại theo khuôn của Unit 5–14 (mục 6.1, 6.9, 6.10); audio 1.21–1.26 phát đủ, có phụ đề từng câu:
- `U02-lesson-1` (9 cảnh có hình, 15 từ A2): bốn ảnh A–D, bốn người kể nhớ gì khi xa nhà (1.21: đoán, nghe kiểm tra, rồi vừa nghe vừa đọc từng người), bạn nhớ gì; email của Scott; cuộc gọi của Carly và Scott (1.22: họ nói về gì, Scott vui lòng mang gì, đọc trọn lời thoại theo audio), heavy – light, full – empty, old – new; khung lời mời, lời nhờ và câu trả lời, tám lời mời, lời nhờ nữa; a / an / some (1.23) và ba quy tắc; âm tiết, trọng âm (1.24); hai tình huống đóng vai.
- `U02-lesson-2` (9 cảnh có hình, 7 từ A2): bạn ngủ ở đâu khi đi xa; lời giới thiệu Sofasurfing.com và hai hồ sơ của Melek, Fiona đọc trọn (khung đỏ theo câu), điểm chung của hai người; hiện tại đơn khẳng định (1.25), email của Fiona (tám động từ, rồi đọc cả thư); năm câu đúng – sai về Tom; interested in / would like to / want to; tính từ trái nghĩa; viết hồ sơ, hồ sơ mẫu của Tom và Mai, kể về hai người.
- `U02-target` (3 cảnh có hình, 5 từ A2): ảnh Istanbul, email của Akira (đọc theo câu) và hai câu hỏi; Koji tới nhà Erkan (1.26): Erkan hỏi về gì, năm câu hỏi – câu trả lời; đổi câu nói về mình thành câu hỏi khách; chuẩn bị và hai hội thoại (Mai tiếp Emma ở Huế, Tom tiếp Mai ở Đà Lạt), người học làm chủ nhà.
- `U02-explore` (12 cảnh có hình, 4 từ A2): in với nơi chốn, thời gian, ngôn ngữ (bảy câu, sáu cụm từ, tám câu thiếu in, câu của người học); câu đố tìm trang trong sách; năm từ loại trong đoạn văn của Fiona, chữ viết tắt trong từ điển; ba email của Ju-Yung và Erkan đọc theo câu, lời chào và lời kết, ba câu hỏi cho chủ nhà, chữ viết hoa; email của Tom và thư trả lời của chủ nhà.
- Không làm được hoặc làm khác sách: lời ghi tr. 149 (bài Listening 4c đọc theo lời chép từ audio), track 1.27 (bài 3b nghe lại đúng năm đoạn đó của 1.26), các trang 131–160 mà câu đố tr. 23 hỏi tới, Grammar reference tr. 133–134.

#### U03 · Your time — 4/5 phần có video, 4 video, 42:44 (đợt 74: làm lại, bản cũ 43:22)

| Phần | Trang | Video | Dài | Chương |
|---|---|---|---|---|
| Bài 1 · nghe – đọc, từ vựng, ngữ pháp | sách tr. 26–27 | `U03-lesson-1` — Reading · Happiness is …: free time, pronouns, don't / doesn't | 10:55 | 23 |
| Bài 2 · nghe – đọc, từ vựng, ngữ pháp | sách tr. 28–29 | `U03-lesson-2` — Listening · Do you like New Year? always / often, do / does questions | 11:15 | 19 |
| Target activity · nhiệm vụ nói | sách tr. 30 | `U03-target` — Speaking · Invite someone out | 5:48 | 11 |
| Explore Speaking · từ khoá và giao tiếp | sách tr. 31–32 | `U03-explore` — Explore Speaking · go, conversation topics, phone messages | 14:47 | 23 |
| Look again · ôn tập và tự đánh giá | sách tr. 33 | không làm video riêng (mục 6.1) | — | — |

Làm lại theo khuôn của Unit 5–14 (mục 6.1, 6.9, 6.10); audio 1.31–1.42 phát đủ, có phụ đề từng câu:
- `U03-lesson-1` (6 cảnh có hình, 4 từ A2): tranh A–D và trang web "Happiness is …" (đọc tám bài đăng rồi mới nối tranh), ba điều bạn thích, bảng Pronouns; mười hai cụm từ (1.31: điền, nghe kiểm tra, nhắc lại), năm cụm nữa, đố nhau; sáu câu "Happiness is …" (đề trước, câu của Mai sau); don't / doesn't (1.32), năm câu của người học rồi câu của Tom; bảng Moira – Sam (1.33 không có file, Tom và Mai kể lại), việc bạn làm và không làm.
- `U03-lesson-2` (4 cảnh có hình, 2 từ A2): ảnh Min và Paul (1.34: họ có thích năm mới không, sáu chỗ chọn từ), 's và s'; thang tần suất; bảng trọng âm (1.35), Tết của Mai; câu hỏi do / does lấy từ 1.34 (thay 1.36), sắp xếp tám câu hỏi (1.37), một ngày bạn thích.
- `U03-target` (1 cảnh có hình, 3 từ A2): ảnh Rocio – Blake, Léon – Roberto (1.38: mời đi đâu, có đi được không), sáu câu hỏi – mời – trả lời, thích và không thích, ba thứ muốn mời, hội thoại mẫu của Mai và Tom, người học trả lời lời mời.
- `U03-explore` (6 cảnh có hình, 2 từ A2): từ go (sáu câu, bốn cách dùng, hỏi và trả lời), tám tranh chủ đề A–H, Ruth (1.39 không có file, Emma kể lại) và Amina (1.40), ở Việt Nam thì sao; Rocio gọi tìm Blake (1.41), lời thoại tr. 32, sáu câu điện thoại (1.42), ba hội thoại và hai thẻ vai (tr. 32, 123).
- Không làm được hoặc làm khác sách: lời bài nghe tr. 149 (Speaking 3b của bài 3.1), track 1.33, 1.36, 1.39 không có trong bộ CD.

#### U04 · Changes — 4/5 phần có video, 4 video, 41:46 (đợt 31: hình trong sách; đợt 34: đủ mọi bài, đáp án hiện sau, bảng từ A2)

| Phần | Trang | Video | Dài | Chương |
|---|---|---|---|---|
| Bài 1 · nghe – đọc, từ vựng, ngữ pháp | sách tr. 34–35 | `U04-lesson-1` — Reading · Technology firsts: past simple verbs, last / in / ago | 12:44 | 20 |
| Bài 2 · nghe – đọc, từ vựng, ngữ pháp | sách tr. 36–37 | `U04-lesson-2` — Listening · Sang-mi's business trip: things for a trip, did / didn't | 13:26 | 16 |
| Target activity · nhiệm vụ nói | sách tr. 38 | `U04-target` — Speaking · Talk about an important event | 6:32 | 12 |
| Explore Writing · từ khoá và viết | sách tr. 39–40 | `U04-explore` — Explore Writing · have, an email giving news | 9:04 | 17 |
| Look again · ôn tập và tự đánh giá | sách tr. 41 | không làm video riêng (mục 6.1) | — | — |

Hình trong sách của Unit 4, khung đỏ theo chỗ đang giảng. Đợt 34 bỏ mọi nhãn đáp án hiện lúc đang đọc (mục 6.7) và thêm các
bài còn thiếu; bản đợt 31 dài 32:45. Đợt 48 dựng lại `U04-lesson-1`, `U04-lesson-2`, `U04-target` có phụ đề khi phát audio
(1.45–1.50, 1.52, 1.53; mục 6.10), thời lượng như cũ. Đợt 74 dựng lại `U04-lesson-1`, `U04-lesson-2`: các file nghe đọc từng mục
(1.45, 1.47, 1.52) tách thành từng đoạn, không còn khoảng lặng 3–5 giây:
- `U04-lesson-1` (8 cảnh có hình, 9 từ A2): ảnh điện thoại, laptop, máy nghe nhạc (Reading 1); đoán đúng / sai (2a) trước khi
  đọc bài báo ba dải (khung đỏ theo câu), đọc xong mới hiện đáp án; ba tờ ghi chú bài 3 làm trên hình rồi hiện tất cả đáp án;
  Reading 4 (mới); bảng singular / plural; Grammar 1 (1.45 nghe kiểm tra, rồi nhắc theo từng động từ, bài 1b mới); hai đoạn
  Grammar 2; Vocabulary 3 (1.46 phát một lần rồi hiện tất cả đáp án).
- `U04-lesson-2` (6 cảnh, 9 từ): tranh 12 đồ dùng và danh sách "Remember …" (2a làm trên hình, 1.47 nghe kiểm tra, rồi nhắc
  theo từng từ); ba tranh bài nghe 1.48 (5b nghe lại như sách), 1.49, 1.50; năm câu có chấm trọng âm (1.51 không có file, Emma
  đọc; 7b hỏi trước rồi mới nói đáp án; 7c luyện nói, mới); bảng did / didn't (1.52); Speaking 4a thêm ba câu hỏi.
- `U04-target` (3 cảnh, 6 từ): ảnh Nigeria, Scotland, người tuyết; ảnh Onyinye (1.53, nghe xong mới hiện đáp án); bảng Task
  vocabulary làm trên hình rồi hiện tất cả đáp án good / bad / both một lần (bản cũ dán nhãn từng cụm).
- `U04-explore` (7 cảnh, 7 từ): bảng Keyword have (bài 1 làm trên hình, đáp án ở bảng bốn cột); Keyword 2a, 3 thêm câu hỏi;
  Independent learning 1 (mới) và 2a nối sáu tài liệu tự học với tranh A–F (bản cũ ghi sẵn đáp án); câu hỏi bài 1 trước, rồi
  hai email của Judy và Mari (mỗi email hai dải, không nhãn start / news / finish), rồi mới hiện đáp án; 2c, 3c thành câu
  hỏi; bài 4a dấu câu làm trên hình trang sách rồi mới hiện câu đúng (bản cũ hiện sẵn).

#### U05 · Your space — 4/5 phần có video, 4 video, 44:13 (đợt 32–33: đáp án sau khi đọc, bảng từ A2, đủ mọi bài)

| Phần | Trang | Video | Dài | Chương |
|---|---|---|---|---|
| Bài 1 · nghe – đọc, từ vựng, ngữ pháp | sách tr. 42–43 | `U05-lesson-1` — Reading · I live here but I work 800 km away: places, describing places, in / on | 9:09 | 18 |
| Bài 2 · nghe – đọc, từ vựng, ngữ pháp | sách tr. 44–45 | `U05-lesson-2` — Listening · House-sitting: things in the home, there is / there are | 15:45 | 22 |
| Target activity · nhiệm vụ nói | sách tr. 46 | `U05-target` — Speaking · Rent a room: adverts, questions about a room | 7:33 | 10 |
| Explore Speaking · từ khoá và giao tiếp | sách tr. 47–48 | `U05-explore` — Explore Speaking · on, personal space, showing interest | 11:46 | 22 |
| Look again · ôn tập và tự đánh giá | sách tr. 49 | không làm video riêng (mục 6.1) | — | — |

Hình trong sách và bảng từ của Unit 5 (mục 6.9); đợt 33 thêm mọi bài còn thiếu (mục 6.1). Đợt 48 dựng lại cả bốn video có
phụ đề khi phát audio (2.1–2.10; mục 6.10), thời lượng như cũ. Đợt 74 dựng lại `U05-lesson-1`, `U05-lesson-2`, `U05-explore`:
tách các đoạn nghe có khoảng lặng 3–5 giây (2.1–2.3, 2.5, 2.6, 2.10):
- `U05-lesson-1` (13 cảnh có hình, 28 từ A2 ở hai cảnh `words`): khung Places; tranh nơi chốn A–D (2.1, đáp án sau khi
  nghe); bài báo "I live here but I work 800 km away" (tiêu đề và sáu khối theo cột, khung đỏ theo câu); câu hỏi bài 4;
  tính từ trái nghĩa (2.2); bảng giới từ, in / on. Đợt 33: Reading 5, Writing 3 (sáu câu của Mai).
- `U05-lesson-2` (9 cảnh, 16 từ): bốn phòng; đồ trong bếp a–q (2.3); đố nhau trên tranh (2c); căn bếp của Carole (2.4);
  ảnh căn hộ (2.5, rồi nghe lại bốn đoạn có đáp án); bảng Grammar there is / there are; hình bài 6 trọng âm câu, tám câu bài 5
  (2.6 cả bài, đáp án viết HOA, rồi từng câu để nói theo). Đợt 33 thêm 2c, Speaking 4, Listening 1, 3b, 6a–c, 7a, đóng vai 8.
- `U05-target` (4 cảnh, 8 từ): ba quảng cáo phòng A–C (câu hỏi trước, đọc từng quảng cáo, rồi mới hiện đáp án và câu bằng
  chứng); cuộc gọi của Alicja (2.7); đóng vai hỏi phòng A, rồi đổi vai hỏi phòng C (5c, đợt 33).
- `U05-explore` (12 cảnh, 7 từ): tám câu và bảng Keyword on; tranh khoảng cách cá nhân; bài báo Personal space (khung đỏ theo
  câu); ảnh ngôi nhà ở Barcelona (1a) và vết nứt trên trần (2.8, 2.9); lời thoại tr. 48 ba dải, khung đỏ ở câu tô xanh của
  Mike (2c); câu hỏi bài 3 (2.10); hội thoại bài 4a; câu chuyện mẫu của Mai (5a) và đến lượt bạn (5b).
- Không làm được (bản quét thiếu trang): Speaking 3b của bài 5.2 (lời bài nghe tr. 151), Across cultures 4 (câu đố tr. 124).

#### U06 · What would you like? — 4/5 phần có video, 4 video, 52:05 (đợt 61: đủ mọi bài, đáp án hiện sau, bảng từ A2, lời luôn hiện)

| Phần | Trang | Video | Dài | Chương |
|---|---|---|---|---|
| Bài 1 · nghe – đọc, từ vựng, ngữ pháp | sách tr. 50–51 | `U06-lesson-1` — Listening · Shopping: shops and places, buying things, how much / how many | 18:18 | 27 |
| Bài 2 · nghe – đọc, từ vựng, ngữ pháp | sách tr. 52–53 | `U06-lesson-2` — Reading · Weird fruit and veg: food, preferences, some / a lot of / much / many | 12:50 | 24 |
| Target activity · nhiệm vụ nói | sách tr. 54 | `U06-target` — Speaking · Order a meal: a menu, asking for food in a café | 8:38 | 16 |
| Explore Writing · từ khoá và viết | sách tr. 55–56 | `U06-explore` — Explore Writing · this / that / these / those, a dictionary, short messages | 12:18 | 28 |
| Look again · ôn tập và tự đánh giá | sách tr. 57 | không làm video riêng (mục 6.1) | — | — |

Theo khuôn của Unit 5 (mục 6.1, 6.9, 6.10); audio 2.15–2.20 phát đủ, có phụ đề từng câu:
- `U06-lesson-1` (12 cảnh có hình, 9 từ A2): Andrew và Dorien (2.15, hai lượt); sơ đồ trung tâm mua sắm (nối 1–15 với A–O, nghe 2.16 để
  kiểm tra, rồi nhắc theo với khung đỏ trên từng biểu tượng); đi đâu để mua, mua được gì nữa (4a, 4b); ba hội thoại của Jon
  (2.17: cửa hàng nào, mua gì, ai hỏi, bảy cặp hỏi – đáp); how much / how many; trọng âm câu hỏi (2.18, đáp án viết HOA); đóng
  vai khách rồi người bán, đoán cửa hàng.
- `U06-lesson-2` (16 cảnh, 19 từ ở hai cảnh `words`): danh sách mua sắm viết tay; 2a–b món ngọt, tốt cho sức khỏe, nhiều / ít tinh bột;
  tám ảnh A–H; bài báo "Weird fruit and veg" (Tom đọc, khung đỏ theo câu), Charlie thích gì và vì sao; I prefer / I'd rather /
  because / I think và kiểm tra ngay trên bài báo; danh từ đếm được và không đếm được, bảng some / a lot of / much / many
  (2.19); năm câu của Mai; hỏi – đáp về món ăn.
- `U06-target` (6 cảnh, 8 từ): thực đơn ở sân bay (khung đỏ theo món); Indra gọi món (2.20, hai lượt, rồi nhắc theo sáu câu); ba cách gọi món;
  năm vai của bài 4a; đóng vai khách rồi người bán; đoán vai của Mai và Tom.
- `U06-explore` (14 cảnh, 8 từ): Keyword this / that / these / those (bốn tranh, cụm từ với that); dùng từ điển (mục từ live, nhãn A–E); năm lời
  nhắn của gia đình Tim (khung đỏ theo câu), danh sách việc cần làm, lời nhờ và lời nhắc, and / but; ba lời nhắn mẫu của Mai.
- Không làm được (bản quét thiếu trang): bài 2c "Read the script on p152" và Task listening 3b (tr. 153) thay bằng nghe lại từng cặp
  câu; mục từ match ở tr. 146 (Independent learning 3a): người học tra từ điển của mình, video cho câu trả lời mẫu. Keyword 1
  (nối câu với tranh) Teacher's Book không in đáp án: suy ra từ tranh.

#### U07 · Work-life balance — 4/5 phần có video, 4 video, 51:12 (đợt 62)

| Phần | Trang | Video | Dài | Chương |
|---|---|---|---|---|
| Bài 1 · nghe – đọc, từ vựng, ngữ pháp | sách tr. 58–59 | `U07-lesson-1` — Reading · So what do you do all day? jobs, study subjects, how you spend your time | 15:28 | 24 |
| Bài 2 · nghe – đọc, từ vựng, ngữ pháp | sách tr. 60–61 | `U07-lesson-2` — Listening · I'm just watching the news: phone calls, saying you're busy, present progressive | 13:09 | 22 |
| Target activity · nhiệm vụ nói | sách tr. 62 | `U07-target` — Speaking · Explain what you do: your job or course, and what you're working on now | 8:50 | 13 |
| Explore Speaking · từ khoá và giao tiếp | sách tr. 63–64 | `U07-explore` — Explore Speaking · of, different workplaces, saying you're not sure about facts and numbers | 13:46 | 18 |
| Look again · ôn tập và tự đánh giá | sách tr. 65 | không làm video riêng (mục 6.1) | — | — |

Theo khuôn của Unit 5 (mục 6.1, 6.9, 6.10); audio 2.23–2.32 phát đủ, có phụ đề từng câu:
- `U07-lesson-1` (10 cảnh có hình, 14 từ A2): năm ảnh nghề và môn học, hợp nghề gì, full-time / part-time, thay từ (2.23), năm câu về việc làm và việc học; tiếng động trong đời Pete và Dagmara (2.24), bài báo "So what do you do all day?" đọc trọn (khung đỏ theo câu), ai cân bằng tốt hơn; spend + thời gian; tuần của Dorien (2.25) và tuần của bạn.
- `U07-lesson-2` (8 cảnh có hình, 5 từ A2): điện thoại của bạn; năm cuộc gọi của Dean (2.26: xếp thứ tự, nói với ai); ba cách nói mình đang bận; âm /ə/ trong hội thoại (2.27); bốn cuộc gọi phải từ chối; hiện tại tiếp diễn (2.28), tả hai ảnh Dean, dạo này bạn làm gì, kể về bạn mình.
- `U07-target` (3 cảnh có hình, 3 từ A2): tìm trong ba ảnh, Dmitri và Liam ở bữa tiệc (2.29, hai lượt, rồi năm câu có đáp án), hiện tại đơn hay tiếp diễn, cụm từ design / work on / have meetings with / go to / read, write; bài mẫu của Tom và Mai, đổi việc với ai.
- `U07-explore` (7 cảnh có hình, 10 từ A2): Keyword of (số lượng, nơi chốn, thời gian); hai kiểu nơi làm việc (2.30: ai nói câu nào), nơi bạn làm việc; nói khi không chắc (2.31, lời thoại tr. 64, 2.32): I don't know exactly, maybe, about, probably; hỏi – đáp với con số.
- Không làm được hoặc làm khác sách: bài báo về Dagmara ở tr. 125 (Mai kể lại theo Teacher's Book và mục Notice so tr. 65); tranh bài Grammar 3 ở tr. 125, 129 (thay bằng hai ảnh Dean tr. 60); người gọi thứ tư trong 2.26 là "his daughter" theo trang sách, Teacher's Book ghi "his son".

#### U08 · What's she like? — 4/5 phần có video, 4 video, 47:55 (đợt 63)

| Phần | Trang | Video | Dài | Chương |
|---|---|---|---|---|
| Bài 1 · nghe – đọc, từ vựng, ngữ pháp | sách tr. 66–67 | `U08-lesson-1` — Listening · Family and friends: family words, How we met, personality adjectives | 14:21 | 20 |
| Bài 2 · nghe – đọc, từ vựng, ngữ pháp | sách tr. 68–69 | `U08-lesson-2` — Reading · Fashion sense: a guide to an exhibition, describing appearance, have got | 11:12 | 19 |
| Target activity · nhiệm vụ nói | sách tr. 70 | `U08-target` — Speaking · Describe someone you admire: personality, appearance, relationships | 10:28 | 13 |
| Explore Writing · từ khoá và viết | sách tr. 71–72 | `U08-explore` — Explore Writing · like, reading phonemic script, a web posting giving your opinion | 11:55 | 22 |
| Look again · ôn tập và tự đánh giá | sách tr. 73 | không làm video riêng (mục 6.1) | — | — |

Theo khuôn của Unit 5 (mục 6.1, 6.9, 6.10); audio 2.35–2.44 phát đủ, có phụ đề từng câu:
- `U08-lesson-1` (9 cảnh có hình, 6 từ A2): từ về gia đình chia ba nhóm nam, nữ, cả hai (2.35), Onyinye kể về gia đình (2.36: nối câu hỏi, điền bảy câu), kể về nhà bạn; âm /ə/ trong bốn cụm từ (2.37); bài "How we met" của Vikram Seth đọc trọn (khung đỏ theo câu), phần của Ed Smith (Mai kể lại); tính từ tính cách (2.38), năm người trong đời bạn.
- `U08-lesson-2` (12 cảnh có hình, 5 từ A2): ba ảnh A–C (tóc giả, đá quý, nốt ruồi trang điểm …), bài "Changing image" đọc trọn, thời trang và bạn; từ tả ngoại hình, tả một người nổi tiếng; have got (2.39: nghe, điền, nhắc theo), đoán người trong ảnh ở đâu, thời nào.
- `U08-target` (4 cảnh có hình, 4 từ A2): năm người trong ảnh tr. 70; Lesley kể về bà Sybil (2.40, hai lượt, rồi sáu đoạn có đáp án); chín câu về quan hệ chia ba nhóm (2.41); Tom kể về ông, Mai kể về bà, rồi người học kể về người mình ngưỡng mộ.
- `U08-explore` (10 cảnh có hình, 3 từ A2): Keyword like (bốn nghĩa); ký hiệu phiên âm phụ âm (2.42–2.44), viết và đọc phiên âm; bài "First borns are more ambitious" và bốn ý kiến trên trang web đọc trọn; so, cụm nêu ý kiến, hai bài đăng mẫu, bạn có đồng ý không.
- Không làm được hoặc làm khác sách: bài của Ed Smith ở tr. 126 (Mai kể lại theo Teacher's Book); lời ghi tr. 153–154 (nghe lại từng đoạn để kiểm tra); bảng âm tr. 160 và từ điển tr. 146 (dùng từ điển của người học); câu b của bài 3a tr. 70 xếp nhóm 2 theo audio 2.41, Teacher's Book in nhóm 3.

#### U09 · Getting around — 4/5 phần có video, 4 video, 53:54 (đợt 64)

| Phần | Trang | Video | Dài | Chương |
|---|---|---|---|---|
| Bài 1 · nghe – đọc, từ vựng, ngữ pháp | sách tr. 74–75 | `U09-lesson-1` — Listening · How do you get there? transport, getting information, sentence stress | 16:06 | 19 |
| Bài 2 · nghe – đọc, từ vựng, ngữ pháp | sách tr. 76–77 | `U09-lesson-2` — Reading · King of the road: a unicycle in London, comparing, prepositions of movement | 11:28 | 21 |
| Target activity · nhiệm vụ nói | sách tr. 78 | `U09-target` — Speaking · Buy a ticket: coach tickets, prices, times and travel details | 8:45 | 11 |
| Explore Speaking · từ khoá và giao tiếp | sách tr. 79–80 | `U09-explore` — Explore Speaking · get, transport culture, checking and correcting information | 17:34 | 22 |
| Look again · ôn tập và tự đánh giá | sách tr. 81 | không làm video riêng (mục 6.1) | — | — |

Theo khuôn của Unit 5 (mục 6.1, 6.9, 6.10); audio 2.47–2.55 phát đủ, có phụ đề từng câu:
- `U09-lesson-1` (6 cảnh có hình, 10 từ A2): năm câu trả lời của Vijay về đi lại, tám phương tiện (2.47), bạn đi bằng gì; Vijay và Meera ở Lucknow (2.48: hai lượt, đúng / sai, nghe lại năm đoạn); câu hỏi khi cần thông tin chia bốn nhóm, ba hội thoại (2.49), trọng âm câu và /ə/; hỏi đường ở thành phố lạ.
- `U09-lesson-2` (10 cảnh có hình, 12 từ A2): bài "One-wheeled wonder" đọc trọn (khung đỏ theo câu): vì sao Joe Marshall đi xe một bánh, ai nghĩ gì; so sánh hơn và so sánh nhất (bảng, 2.50, bảy tính từ, năm hội thoại đổi tính từ); bài của Jaynie, tám giới từ chỉ hướng với tranh A–H, tả một quãng đường bạn thích.
- `U09-target` (2 cảnh có hình, 3 từ A2): vé xe của Vijay, Vijay mua vé (2.51: chọn từ đúng, nối sáu câu hỏi với câu trả lời, nhắc theo), năm câu hỏi mới; hai hội thoại mua vé tàu và vé xe ở Việt Nam, rồi người học mua vé.
- `U09-explore` (5 cảnh có hình, 7 từ A2): Keyword get (nhận, mua; đến, đi bằng); giao thông ở Amsterdam và Dubai (2.52: thành phố nào, nói gì về sáu thứ, nối câu), nơi bạn sống; Vijay và Sara hẹn gặp (2.53–2.54), cụm để kiểm tra, tự sửa, sửa người khác, tóm tắt; từ được nhấn (2.55), tập sửa và kiểm tra thông tin.
- Không làm được hoặc làm khác sách: lời ghi tr. 154–155 (trọng âm và /ə/ của hội thoại 1, hai từ nhấn mạnh trong 2.55 suy ra từ audio); thẻ đóng vai tr. 127, 129 (thay bằng hội thoại mới giữa Mai và Tom); Grammar reference tr. 138; bài nghe 2a tr. 74 in nhầm số audio 2.49, đúng là 2.48.

#### U10 · Getting together — 4/5 phần có video, 4 video, 46:51 (đợt 65)

| Phần | Trang | Video | Dài | Chương |
|---|---|---|---|---|
| Bài 1 · nghe – đọc, từ vựng, ngữ pháp | sách tr. 82–83 | `U10-lesson-1` — Reading · World cinema: kinds of film, a cinema programme, suggestions | 13:24 | 18 |
| Bài 2 · nghe – đọc, từ vựng, ngữ pháp | sách tr. 84–85 | `U10-lesson-2` — Listening · What are you doing tonight? texts, a phone call, future arrangements | 11:20 | 21 |
| Target activity · nhiệm vụ nói | sách tr. 86 | `U10-target` — Speaking · Arrange a film night: when to meet, what to watch, describing films | 7:08 | 11 |
| Explore Writing · từ khoá và viết | sách tr. 87–88 | `U10-explore` — Explore Writing · about, vowel symbols, invitations, replies and thank-you notes | 15:00 | 23 |
| Look again · ôn tập và tự đánh giá | sách tr. 89 | không làm video riêng (mục 6.1) | — | — |

Theo khuôn của Unit 5 (mục 6.1, 6.9, 6.10); audio 3.1–3.10 phát đủ, có phụ đề từng câu:
- `U10-lesson-1` (8 cảnh có hình, 3 từ A2): tám đoạn phim (3.1), trọng âm tám loại phim, phim bạn thích; chương trình The Picture House đọc trọn (mỗi phim một cảnh, khung đỏ theo câu), phim của từng ngày, phim nào cho bạn; Jon và Mia rủ nhau đi xem phim (3.2), ba nhóm câu rủ – đồng ý – từ chối, cùng chọn phim, bốn câu hỏi về phim.
- `U10-lesson-2` (12 cảnh có hình, 4 từ A2): email và sáu tin nhắn của Jon và Kimiko (xếp thứ tự), ai làm gì; cuộc gọi sau phim (3.3, hai lượt, rồi bốn đoạn có đáp án); hiện tại tiếp diễn nói về việc đã hẹn, at / on / in / this / next, ghi chú của Jon và sổ hẹn của Kimiko (tr. 123); danh từ ghép (3.4–3.5); hẹn nhau đi uống cà phê.
- `U10-target` (1 cảnh có hình, 3 từ A2): xem phim ở nhà; Reeta, Jane và Matthew hẹn một buổi xem phim (3.6), bốn cặp câu hỏi – trả lời về phim; Mai, Tom và Emma chọn ngày, chỗ, phim; người học tự hẹn.
- `U10-explore` (9 cảnh có hình, 4 từ A2): Keyword about với chủ đề và con số (3.7, tám câu đố 3.8); 12 ký hiệu nguyên âm (3.9), đọc phiên âm (3.10), từ cùng nguyên âm; ba email và năm tin nhắn xếp thứ tự, lời mời – trả lời – cảm ơn, viết ngắn trong tin nhắn, ba thư mẫu của Mai và Tom.
- Không làm được hoặc làm khác sách: lời ghi tr. 155 (nghe lại để kiểm tra); đáp án bài từ cùng nguyên âm tr. 127 (suy ra từ phiên âm từ điển); Grammar reference tr. 139; một câu nói nhanh trong đoạn phim hài của 3.1 nghe không rõ (phụ đề ghi dấu …).

#### U11 · Journeys — 4/5 phần có video, 4 video, 46:31 (đợt 66)

| Phần | Trang | Video | Dài | Chương |
|---|---|---|---|---|
| Bài 1 · nghe – đọc, từ vựng, ngữ pháp | sách tr. 90–91 | `U11-lesson-1` — Listening · At the airport: places, a boarding pass, check-in and security | 13:50 | 23 |
| Bài 2 · nghe – đọc, từ vựng, ngữ pháp | sách tr. 92–93 | `U11-lesson-2` — Reading · A traveller's tale: a story from Japan, a / an / the, telling a story | 13:29 | 23 |
| Target activity · nhiệm vụ nói | sách tr. 94 | `U11-target` — Speaking · Describe a journey: what happened, how you felt, was it fun or difficult? | 9:01 | 11 |
| Explore Speaking · từ khoá và giao tiếp | sách tr. 95–96 | `U11-explore` — Explore Speaking · at, saying sorry, keeping a conversation going | 10:11 | 17 |
| Look again · ôn tập và tự đánh giá | sách tr. 97 | không làm video riêng (mục 6.1) | — | — |

Theo khuôn của Unit 5 (mục 6.1, 6.9, 6.10); audio 3.14–3.23 phát đủ, có phụ đề từng câu:
- `U11-lesson-1` (7 cảnh có hình, 7 từ A2): sáu nơi ở sân bay (tranh A–F, trọng âm, thứ tự), thẻ lên máy bay và bảng giờ bay của Belinda; quầy làm thủ tục (3.14: điền, nối câu trả lời; 3.15: người học trả lời), quầy an ninh (3.16: ba lượt, đếm từ, điền hội thoại); ngữ điệu lịch sự (3.17); đóng vai ở hai quầy.
- `U11-lesson-2` (10 cảnh có hình, 6 từ A2): sáu con vật, câu chuyện "Help!" của Belinda ở Nhật đọc trọn (khung đỏ theo câu), ai làm gì, từ dễ nhầm; mạo từ a / an / the, cụm cố định có the, tám câu hỏi (3.18); chín cụm mở đầu – nối – kết thúc câu chuyện (3.19), truyện của Holly theo năm tranh và truyện của Jack (3.20).
- `U11-target` (2 cảnh có hình, 5 từ A2): đoán theo bốn tranh, Sam kể chuyến đi tới Dublin (3.21, khung đỏ theo tranh), mười câu chọn từ (3.22: nghe, nhắc theo); Mai kể chuyến xe khách Huế – Hà Nội, Tom kể chuyến về Đà Lạt, rồi người học kể.
- `U11-explore` (8 cảnh có hình, 2 từ A2): Keyword at (thời gian, nơi chốn, sự kiện, good at), tám câu thiếu at; năm cách dùng sorry với tranh A–E, bốn ý kiến về xin lỗi ở các nước; Nina và Ben (3.23), cụm bắt đầu – phát triển – đổi chủ đề, hoàn thành và luyện hội thoại.
- Không làm được hoặc làm khác sách: thẻ vai B, C tr. 128, 130 (thay bằng hội thoại giữa Mai, Emma và Tom); truyện của Jack tr. 128 (nghe audio 3.20); Grammar reference tr. 140; câu 5 bài nghe 1b theo audio là 11.55 (Teacher's Book ghi 12.15).

#### U12 · Are you OK? — 4/5 phần có video, 4 video, 43:47 (đợt 67)

| Phần | Trang | Video | Dài | Chương |
|---|---|---|---|---|
| Bài 1 · nghe – đọc, từ vựng, ngữ pháp | sách tr. 98–99 | `U12-lesson-1` — Listening · The body and health, at the pharmacy, instructions on medicines | 12:30 | 20 |
| Bài 2 · nghe – đọc, từ vựng, ngữ pháp | sách tr. 100–101 | `U12-lesson-2` — Reading · Home remedies, giving advice, if you get stomach ache … | 11:25 | 18 |
| Target activity · nhiệm vụ nói | sách tr. 102 | `U12-target` — Speaking · Give advice: stay healthy in the workplace, give reasons for advice | 6:01 | 13 |
| Explore Writing · từ khoá và viết | sách tr. 103–104 | `U12-explore` — Explore Writing · take, learning collocations, emails and notes saying sorry | 13:51 | 23 |
| Look again · ôn tập và tự đánh giá | sách tr. 105 | không làm video riêng (mục 6.1) | — | — |

Theo khuôn của Unit 5 (mục 6.1, 6.9, 6.10); audio 3.27–3.35 phát đủ, có phụ đề từng câu:
- `U12-lesson-1` (11 cảnh có hình, 14 từ A2): từ về cơ thể, mười câu đố Body sense (3.27), tám vấn đề sức khỏe với tranh A–H (3.28), hỏi thăm nhau; Marc ở hiệu thuốc (3.29–3.30), đọc trọn hai hộp thuốc Hotlem và paracetamol, đúng / sai; nối âm (3.31); hai hội thoại mua thuốc, rồi người học mua thuốc.
- `U12-lesson-2` (10 cảnh có hình, 12 từ A2): bạn làm gì khi ốm; bốn mẹo chữa bệnh trên trang Knowledge.com đọc trọn (mỗi bài một cảnh); should và câu mệnh lệnh (3.32), đoán bệnh từ lời khuyên; câu if (3.33), sáu vấn đề với sáu lời khuyên; bốn người kể cách chữa cảm (3.34).
- `U12-target` (4 cảnh có hình, 5 từ A2): bài "Stay healthy in the workplace" đọc trọn, chủ đề chính, bảy việc nên và hai việc không nên; năm câu nêu lý do; xin và cho lời khuyên: bài nói của Tom, bữa tiệc của Mai (trang không có bài nghe).
- `U12-explore` (9 cảnh có hình, 2 từ A2): Keyword take (danh từ, thời gian), câu đúng với bạn; Yukio nói về collocation (3.35), cách ghi từ, ba đoạn A–C tìm cụm take / spend / have; ba thư xin lỗi của Abby đọc trọn, nối câu, lý do, câu mở đầu; hai email mẫu của Mai và Tom.
- Không làm được hoặc làm khác sách: Vocabulary reference tr. 147 và Grammar reference tr. 140 (bảng từ cơ thể tự soạn); lời ghi tr. 157 (ba đoạn 3.34 ghi Speaker 1–4 vì không biết tên ứng với giọng nào); câu đố 5 theo audio là "more than half a kilo" (Teacher's Book ghi "half a kilo").

#### U13 · Experiences — 4/5 phần có video, 4 video, 52:19 (đợt 68)

| Phần | Trang | Video | Dài | Chương |
|---|---|---|---|---|
| Bài 1 · nghe – đọc, từ vựng, ngữ pháp | sách tr. 106–107 | `U13-lesson-1` — Reading · I've never …: web postings, present perfect, I've always wanted to … | 12:10 | 18 |
| Bài 2 · nghe – đọc, từ vựng, ngữ pháp | sách tr. 108–109 | `U13-lesson-2` — Listening · Great places: sights, the people behind the places, have you ever …? | 15:22 | 18 |
| Target activity · nhiệm vụ nói | sách tr. 110 | `U13-target` — Speaking · Get information and recommendations: restaurants, books, sports, places | 8:46 | 11 |
| Explore Speaking · từ khoá và giao tiếp | sách tr. 111–112 | `U13-explore` — Explore Speaking · thing, your experiences, starting and finishing conversations | 16:01 | 20 |
| Look again · ôn tập và tự đánh giá | sách tr. 113 | không làm video riêng (mục 6.1) | — | — |

Theo khuôn của Unit 5 (mục 6.1, 6.9, 6.10); audio 3.38–3.46 phát đủ, có phụ đề từng câu:
- `U13-lesson-1` (7 cảnh có hình, 6 từ A2): tám câu "lần gần nhất", chín ý kiến trên trang "Happy to say, I've never …" đọc trọn (khung đỏ theo câu); hiện tại hoàn thành với never (3.38: điền, nhắc theo), phân từ có và không có quy tắc, đặt câu; sáu câu thật – giả của Mai và Tom; Andrei và Anne kể điều luôn muốn làm (3.39).
- `U13-lesson-2` (7 cảnh có hình, 6 từ A2): mười ba thắng cảnh với trọng âm, ba nơi nổi tiếng; hai bài "The people behind the places" (Salto Angel, Güell Park) đọc trọn, tìm nghĩa các con số; Monica và Prema (3.40: ai đã tới đâu, đúng / sai); Have you ever …? (3.41), năm hội thoại; nối âm (3.42); ba danh sách nơi đã tới.
- `U13-target` (3 cảnh có hình, 3 từ A2): cách chọn nhà hàng; Kieran hỏi ba đồng nghiệp (3.43: nghe hiểu, nối câu hỏi với câu trả lời, nhắc theo); năm tình huống xin gợi ý: Mai hỏi về sách, Tom hỏi về thể thao, chọn và giải thích.
- `U13-explore` (9 cảnh có hình, 5 từ A2): Keyword thing (đồ vật, hoạt động, sáu cụm); Jessica, David và Hyun kể trải nghiệm ở nước khác (3.44), bảy câu nối; ba hội thoại mở đầu – kết thúc cuộc trò chuyện (3.45, lời in sẵn có khung đỏ), mười hai cụm (3.46), mười câu tự đặt, hai tình huống đóng vai.
- Không làm được hoặc làm khác sách: bài về Taj Mahal tr. 127 (Mai kể ngắn hai con số 1631 và 20,000; bỏ "25 million" vì không rõ sách nói về gì); Vocabulary reference tr. 147, Grammar reference tr. 141, bảng động từ tr. 160 (nghĩa từ và phân từ tự soạn); lời ghi tr. 157–158.

#### U14 · Choices — 4/5 phần có video, 4 video, 50:50 (đợt 69)

| Phần | Trang | Video | Dài | Chương |
|---|---|---|---|---|
| Bài 1 · nghe – đọc, từ vựng, ngữ pháp | sách tr. 114–115 | `U14-lesson-1` — Reading · Exercising your brain: twelve ideas, too much, enough, not enough | 9:50 | 15 |
| Bài 2 · nghe – đọc, từ vựng, ngữ pháp | sách tr. 116–117 | `U14-lesson-2` — Listening · Barry Cox: life changes, hopes and plans for the future | 15:18 | 17 |
| Target activity · nhiệm vụ nói | sách tr. 118 | `U14-target` — Speaking · Plan a weekend break: where to stay, what to do, making decisions | 10:27 | 13 |
| Explore Writing · từ khoá và viết | sách tr. 119–120 | `U14-explore` — Explore Writing · really, ways to learn languages, an email to an old friend | 15:15 | 23 |
| Look again · ôn tập và tự đánh giá | sách tr. 121 | không làm video riêng (mục 6.1) | — | — |

Theo khuôn của Unit 5 (mục 6.1, 6.9, 6.10); audio 3.50–3.57 phát đủ, có phụ đề từng câu:
- `U14-lesson-1` (11 cảnh có hình, 4 từ A2): bài "Keep your brain in top condition" đọc trọn mười hai ý (khung đỏ theo ý), tám lý do; too much / enough / not enough; Sue và Dan nói về giấc ngủ (3.50: nghe hiểu, điền); ôn trọng âm, dạng yếu, nối âm (3.51); bảy thói quen của người học.
- `U14-lesson-2` (6 cảnh có hình, 4 từ A2): Barry Cox từ nhân viên siêu thị thành ca sĩ ở Trung Quốc (3.52: lựa chọn, năm chi tiết, thứ tự sáu việc), cụm từ chỉ thay đổi trong đời; dự định của Barry (3.53); be going to, be hoping to, would like to (3.54); trò chơi tr. 117: bảy câu hỏi, Mai và Tom chơi thử.
- `U14-target` (6 cảnh có hình, 3 từ A2): trang web La Mauricie đọc trọn tám mục, nối bốn ảnh; Dan và Millie lên kế hoạch (3.55); nêu chuyện, nêu ý kiến, đồng ý – không đồng ý (3.56); Mai, Tom và Emma chọn chỗ ở, việc làm thứ Bảy – Chủ nhật, rồi người học lên kế hoạch.
- `U14-explore` (7 cảnh có hình, 2 từ A2): Keyword really (= very, = thật ra); Greg và Paula nói về cách học ngôn ngữ (3.57: chín cách, cách nào hiệu quả); email của Tom và của Marek đọc trọn (khung đỏ theo câu), quá khứ – hiện tại – tương lai, cụm chỉ thời gian; hai email mẫu gửi bạn cũ của Mai và Tom.
- Không làm được hoặc làm khác sách: trang web bản đầy đủ tr. 130 cho bài 4–6 của Target activity (dùng tám mục ngắn ở tr. 118); Grammar reference tr. 142, lời ghi tr. 159; Teacher's Book không in đáp án trọng âm – nối âm của Pronunciation 4 (đánh dấu theo audio 3.51); câu 2 của 3.51 không có "No," như sách in.

<!-- bảng độ phủ: cập nhật sau mỗi unit -->

### 6.9 Đáp án sau khi đọc, bảng từ A2 cuối video (Unit 3 trở đi; đợt 32, 34)

Người học yêu cầu ở đợt 32: "cần improve hiển thị đáp án tất cả sau khi đọc xong bài nếu có, hiện tại đa số hiển thị đáp
án chung ngay lúc đọc" và "cuối mỗi video cần hiển thị hết từ vựng cho level A2 được sách sử dụng". Đợt 34 làm lại Unit 3–4
theo cùng khuôn: "fix lại cho unit 3 và unit 4 luôn nhé ko bỏ bài và đáp án hiển thị ra sau nhé". Test
`test_a2_answers_after_reading_and_a2_words_at_end` chạy một lượt cho mỗi unit trong bảng `A2_ANSWERS_AFTER` (Intro, U01–U14:
audio của bốn bài, số từ A2). Test còn chạy lệnh `check` (không được có ⚠) và đo khoảng lặng bằng
ffmpeg (đợt 61, mọi unit từ đợt 74); mọi video trong bảng phải là giọng Kokoro. Làm xong unit mới thì thêm unit đó vào bảng.

**Đáp án hiện một lần, sau khi đọc / nghe xong.** Cảnh bài tập (`blanks`, `match`, `pairs`, `mcq`) không mở đáp án theo
từng câu trong lúc phát bài nghe hay đọc bài. Dòng `reveal` đầu tiên của cảnh mở mọi đáp án. Mọi bài nghe để làm hay để
kiểm tra đứng trước dòng đó. Sau dòng đó audio chỉ phát lại từng câu để nhắc theo: mỗi dòng `track` một đoạn, có `focus`.
Nhãn đỏ trên hình không phải chỗ để hiện đáp án (mục 6.7, đợt 34). Đáp án cũng không được chỉ lướt qua: sau "Here are all
the answers." phải có dòng đọc lại đáp án (hoặc ít nhất "Pause the video and check your answers." có `pause`), trừ khi cảnh
ngay sau hiện lại đủ đáp án (`compare`, hội thoại `letter`, hình giải thích `figure`). Test kiểm cả hai điều.

| Loại bài | Trình tự |
|---|---|
| Bài nghe | Emma đọc yêu cầu (`pause: 1`, người học đọc câu hỏi) → dòng `track` phát cả bài hoặc cả đoạn → "Here are all the answers." với `reveal` mọi mục → đọc lại đáp án (dòng `focus` theo mục) hoặc giảng câu khó. Bài nghe hai phần thì mỗi phần một cảnh |
| Bài đọc | Cảnh câu hỏi (neo `items: &q1`, không `reveal`: "Read the questions. Then read the article…") → cảnh `figure` đọc bài, khung đỏ theo câu → cảnh đáp án (`items: *q1`): "Pause the video and answer." `pause: 1.5` → "Here are all the answers." `reveal` mọi mục |
| Bài làm không cần nghe / đọc (nối, điền, xếp bảng) | "Pause the video and try." `pause: 1.5` → "Here are all the answers." `reveal` mọi mục → Tom và Mai đọc lại từng câu đúng (mỗi mục một dòng `focus`). Bảng xếp nhóm thì dùng cảnh `compare` hiện đủ một lần, Emma đọc từng cột (`focus`) |
| Bài làm trên hình trang sách (bảng nhỏ, đoạn văn có chỗ trống, ghi chú, câu cần thêm dấu) | Cảnh `figure` cả bề ngang, không nhãn: "Pause the video and try." `pause: 1.5` → cảnh `blanks` không hình: "Here are all the answers." `reveal` mọi mục |
| Nghe kiểm tra rồi nhắc theo (từ, động từ quá khứ, mẫu câu) | Làm thử → `track` cả bài → "Here are all the answers. Now listen again and repeat." `reveal` mọi mục → từng câu một dòng `track` có `focus` và `pause` |
| Hỏi – đáp mẫu (`qa`) | Như cũ: câu hỏi, `pause: 1.5`, câu trả lời mẫu (`reveal` từng câu). Đây là lời mẫu, không phải đáp án bài tập |

**Bảng từ A2 cuối video.** Nguồn là bảng từ đi kèm sách, "Elementary Wordlist with English Profile"
(`English Unlimited A2_Bilingual Wordlists/…Wordlist.xls`, trang "Unit order": từ, từ loại, cấp độ A1–B2, nghĩa, ví dụ,
unit). Intro có 7 từ A2 (2, 3, 2), Unit 1 có 27, Unit 2 có 31, Unit 3 có 11, Unit 4 có 31, Unit 5 có 59 (63 mục: một từ nhiều nghĩa như on, quiet, rent gộp một ô), Unit 6 có 44, Unit 7 có 32, Unit 8 có 18, Unit 9 có 32, Unit 10 có 14, Unit 11 có 20, Unit 12 có 33, Unit 13 có 20, Unit 14 có 13.

1. `cd agents && python -m lesson_video wordlist ../books/book_english_unlimited_a2_elemetary --unit U05`: in mỗi từ một
   dòng YAML `{w, pos, vi: ""}` kèm định nghĩa tiếng Anh và video đã có từ đó. Lần đầu cần `pip install -e '.[wordlist]'`
   (xlrd đọc file .xls) và lệnh ghi `work/wordlist.json`; từ đó lệnh và test chỉ đọc file JSON (đã commit).
2. Chia từ cho bốn video theo bài có từ đó trong sách. Unit 3: bài 3.1 có 4 từ, 3.2 có 2, Target 3, Explore 2. Unit 4: 9, 9,
   6, 7. Unit 5: 28, 16, 8, 7. Unit 6: 9, 19, 8, 8 (từ món ăn không có trên trang bài học như bean, cream, oil, toast để ở 6.2). Unit 7: 14, 5, 3, 10. Unit 8: 6, 5, 4, 3. Unit 9: 10, 12, 3, 7. Unit 10: 3, 4, 3, 4. Unit 11: 7, 6, 5, 2. Unit 12: 14, 12, 5, 2. Unit 13: 6, 6, 3, 5. Unit 14: 4, 4, 3, 2.
3. Cảnh `words` cuối mỗi video: tối đa 18 ô (3 cột × 6 hàng), nhiều hơn thì hai cảnh liên tiếp. Mỗi ô `w`, `pos` (n, v, adj,
   adv, prep, phr, excl…), `vi` là nghĩa ngắn; từ đồng tự ghi thêm (close v "đóng" ≠ close /s/ "gần").
4. Lời Emma: "Finally, the A2 words from this lesson, from the book's word list. Listen and repeat. Pause the video to
   copy them." rồi đọc từng từ (`focus`); từ đọc khác viết `say` (close → `cloze`). Câu cuối: "Well done!…".
5. Chạy lại lệnh ở bước 1 tới khi báo `chưa hiện: 0`.
6. Từ ở cảnh `words` cũng thành thẻ từ của unit trong tab Sách (đợt 45–46): `build` tự ghi lại `lessons/vocab.json`, nghĩa
   dạng "nghĩa — cụm ví dụ" tách thành nghĩa và ví dụ. Học ngẫu nhiên kiểu Anki và Xem tất cả trong thẻ unit: file 09 mục 5.10.

### 6.10 Phụ đề khi phát audio của sách (Unit 4 trở đi; đợt 48)

Người học: "ko được ẩn transcript luôn show transcript của người nói kể cả audio nói cũng phải show transcript ra luôn",
"chỉ tạo lại video của unit 4 và về sau thôi". Trước đợt 48, lúc phát audio của sách (dòng `track`) thanh phụ đề chỉ có nút
▶ và nhãn track. Nay dòng `track` có `sub` = các câu `[giây trong file, "lời"]`: thanh phụ đề hiện nhãn track ở trên và câu
đang nói, đổi đúng giây câu đó bắt đầu (câu đầu hiện từ đầu đoạn).

1. Lời chép có sẵn ở `work/transcripts/<track>.json` (mục 6.3). `python -m lesson_video subs <kịch bản>` in bản nháp cho mọi
   dòng `track` chưa có `sub`: mỗi câu một mốc (sớm hơn tiếng 0,15 giây), câu dài chia ở dấu phẩy, mẩu ngắn sát nhau gộp.
2. Soát bản nháp với trang sách và Teacher's Book rồi ghi vào `work/subs.json` = `{"<track>": [[giây, "lời"], …]}` cho
   **cả file nghe** (giây tính từ đầu file, như `start` / `end`). Hội thoại ghi tên người nói đầu câu ("Mick: Here's your
   ticket."), mỗi lượt nói một câu; lời chép hay sai tên riêng và từ nước ngoài (Kafé Kontakt, Cesária Évora), số năm (viết
   bằng số), CD / MP3, chính tả Anh (driving licence, yoghurts).
3. `python -m lesson_video subs <kịch bản> --write` thêm `sub` vào mọi dòng `track` viết trên một dòng: lấy các câu của
   `work/subs.json` nằm trong đoạn `start`…`end` (cộng câu đang nói dở lúc đoạn bắt đầu; bỏ câu chỉ còn dưới 0,4 giây ở cuối
   đoạn). Sửa `work/subs.json` sau đó thì chạy thêm `--refresh` để viết lại `sub` đã có. Không sửa tay `sub` trong kịch
   bản: test `test_unit4_on_book_audio_always_shows_the_words` đòi `sub` khớp `work/subs.json`.
4. Xem trước khung hình lúc phát audio (`build --engine silent --out … --work …`): đúng câu, không tràn ba dòng.
5. Đoạn nghe cắt giữa một câu phụ đề thì chữ hiện mà không có tiếng (đợt 70: 10 trên 812 đoạn của sách này). Lệnh `subs` so
   mốc từng từ của lời chép và báo ⚠ "phụ đề hiện … mà đoạn nghe không có": kéo dài `end`, hoặc tách câu đó thành hai mốc trong
   `work/subs.json` rồi `--write --refresh`. Test của A2 chặn mọi unit đã làm theo khuôn mới (`subs.cut_lines`).
6. Đoạn nghe hết giữa từ cuối (đợt 72: cuối 1.17, 1.18, 1.19): mốc `end` đặt theo lời chép sớm hơn tiếng thật vài phần mười
   giây. Lệnh `subs` (và `check`, đợt 74) báo ⚠ khi mất đúng từ cuối câu, hoặc khi `end` rơi vào giữa từ cuối mà ngay sau đó file nghe còn to
   (`clipped_word`, `still_loud`): lùi `end` ra sau 0,1–0,2 giây. Track cuối file không có câu sau thì để dư ra chỗ lặng.

Đã làm ở đợt 48: 18 track (1.45–1.50, 1.52, 1.53, 2.1–2.10), 236 câu; dựng lại 7 video Unit 4–5 có `track` (`U04-lesson-1`,
`U04-lesson-2`, `U04-target`, `U05-lesson-1`, `U05-lesson-2`, `U05-target`, `U05-explore`; `U04-explore` không phát audio).
Từ đợt 74 mọi video của sách có phụ đề audio. Đợt 61 thêm 2.15–2.20 (104 câu) cho bốn video Unit 6. Đợt 62: 2.23–2.32 (120 câu), Unit 7. Đợt 63: 2.35–2.44 (108 câu), Unit 8. Đợt 64: 2.47–2.55 (160 câu), Unit 9. Đợt 65: 3.1–3.10 (152 câu), Unit 10. Đợt 66: 3.14–3.23 (174 câu), Unit 11. Đợt 67: 3.27–3.35 (90 câu), Unit 12. Đợt 68: 3.38–3.46 (199 câu), Unit 13. Đợt 69: 3.50–3.57 (131 câu), Unit 14. Đợt 71: 1.1–1.6 (95 câu), Intro. Đợt 72: 1.7–1.19 (153 câu), Unit 1. Đợt 73: 1.21–1.26 (95 câu), Unit 2. Đợt 74: 1.31–1.42 (156 câu), Unit 3.
