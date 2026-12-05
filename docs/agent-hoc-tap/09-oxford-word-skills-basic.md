# 09 — Oxford Word Skills Basic: từ vựng A1–A2 học song song, video 7–10 phút

Đợt 26, người học thêm cuốn *Oxford Word Skills Basic* vào repo (commit `cbfc72c`) và yêu cầu:
- rà cuốn sách;
- đưa vào menu tab Sách;
- học bằng video 7–10 phút, không đếm ngược;
- mỗi video có 1–2 phần luyện nói theo chủ đề từ vựng của unit.

Đợt 36, người học yêu cầu thêm mỗi chủ đề một video nghe – viết 10 phút chạy liền, gồm mọi từ của unit trong sách, thêm từ
và câu giao tiếp theo chủ đề (mục 5.9).

Đợt 37, người học: "tiếp tục làm video bài học unit 17-23 của oxford" — module Everyday life, mỗi unit hai video (bài giảng
mục 5.7, nghe – viết mục 5.9); không sửa video cũ.

Đợt 38, người học: "tạo các video của phần tiếp theo sách oxford xong rồi commit push main luôn" — module Food and drink
(Unit 24–28), mỗi unit hai video như đợt 37.

Đợt 39, người học: "tiếp tục module tiếp theo", rồi "xong rồi commit push lên main" — module Getting around (Unit 29–33), mỗi
unit hai video như đợt 37–38.

Đợt 40, người học: "tiếp tục module tiếp theo của oxford" — module Places (Unit 34–41), mỗi unit hai video như đợt 37–39.

Đợt 41, người học: "tiếp tục module tiếp theo của sách oxford basic", rồi "xong rồi commit push main" — module Study and work
(Unit 42–47), mỗi unit hai video như đợt 37–40.

Đợt 42, người học: "tiếp tục module tiếp theo xong tới đâu commit push main tới đó" — module Hobbies and interests
(Unit 48–53), mỗi unit hai video như đợt 37–41; xong unit nào thì đưa lên `main` unit đó.

Đợt 43, người học: "tiếp tục, xong tới đâu push tới đó" — module Holidays (Unit 54–59), mỗi unit hai video như đợt
37–42; xong unit nào thì đưa lên `main` unit đó.

Đợt 44, người học: "tiếp tục xong tới đâu commit push main tới đó" — module Social English (Unit 60–69), mỗi unit hai
video như đợt 37–43; xong unit nào thì đưa lên `main` unit đó.

Đợt 45, người học: "cập nhật UI mỗi module có nút show random từng vựng để học or show all luôn, cơ chế hoạt động sẽ giống
như anki" — thẻ từ của mỗi module trong tab Sách, lấy từ video nghe – viết, ôn theo lịch kiểu Anki (mục 5.10).

Đợt 46, người học: "từ vựng cần chia theo unit đang group lại theo module" — mỗi unit một bộ thẻ (Học ngẫu nhiên, Xem tất
cả trong thẻ unit), thẻ "Ôn từ vựng" gom thẻ đến hạn của mọi unit (mục 5.10).

Đợt 49, người học: "complete module cuối của sách oxford basic xong rồi commit push main luôn" — module Language
(Unit 70–80), mỗi unit hai video như đợt 37–44; xong unit nào thì đưa lên `main` unit đó (như đợt 42–44).

| Thành phần | Ở đâu |
|---|---|
| Sách, hồ sơ lộ trình | `books/book_oxford_word_skills_basic/`: `Oxford_Word_Skills_Bas.pdf` (bản quét, 254 trang), `book.yaml` (mẫu `lessons-v1`), `book.json`, `plan.json`, `report.md`, `web/` (122 đoạn PDF, 83 MB) |
| Dữ liệu dò trang | `books/book_oxford_word_skills_basic/work/`: `scan.json`, `chunks.json`, `ocr-pages.json` (OCR dải đầu / chân trang), `ocr-answer-key.json` (unit nào ở trang Answer key nào) |
| Vị trí trong tab Sách | `books/catalog.json`: nhóm `ielts`, sau English Unlimited A2, trước IELTS Target 5.0 |
| Mẫu lộ trình | `agents/book_ingest/lessons.py`: tên bước dùng được `{title}`, `{no}`… như ghi chú (đợt 26, mục 4) |
| Video bài giảng | `books/book_oxford_word_skills_basic/lessons/` (kịch bản `.yaml`, `.mp4`, `lessons.json`); sổ tay ở mục 5; Unit 1–80 đã có (mục 5.7) |
| Video nghe – viết (đợt 36) | cùng thư mục, `<id>-dictation`; dữ liệu và bộ sinh kịch bản ở `work/dictation/`; Word list cuối sách ở `work/wordlist.json` (mục 5.9) |
| Thẻ từ trong app (đợt 45–46) | `lessons/vocab.json` (sinh từ video nghe – viết bằng `python -m lesson_video vocab`); tab Sách: mỗi unit có Học ngẫu nhiên (kiểu Anki) và Xem tất cả, thẻ "Ôn từ vựng" gom thẻ đến hạn của mọi unit (mục 5.10) |

---

## 1. Đánh giá sách

### 1.1 Sách gồm gì

*Oxford Word Skills Basic* (Ruth Gairns, Stuart Redman, Oxford University Press 2008) dạy từ vựng cho trình độ
Elementary – Pre-intermediate (A1–A2).

- **80 unit ngắn**, mỗi unit 1–3 trang, gom thành **11 module** theo chủ đề. Mỗi module kết thúc bằng một bài Review
  2–6 trang:
  - Basic English;
  - People;
  - Everyday life;
  - Food and drink;
  - Getting around;
  - Places;
  - Study and work;
  - Hobbies and interests;
  - Holidays;
  - Social English;
  - Language (tính từ, trạng từ thông dụng, động từ bất quy tắc, cụm động từ, giới từ, từ nối, have, get).
- Mỗi unit theo một khuôn:
  1. Tranh hoặc bảng từ có ví dụ.
  2. 2–4 bài tập.
  3. Phần **ABOUT YOU**: nói hoặc viết về bản thân bằng từ vừa học.
  4. **Test yourself**: che bảng từ, nói lại.
- Đầu sách có Introduction (tr. 8–9) và **Starter** (tr. 10–13): cách dùng một unit, cách học từ mới (nhắc lại, ghi
  vở, viết câu, dùng từ điển), các từ chỉ dẫn bài tập (tick, underline, circle…), ký hiệu và bảng phiên âm.
- Cuối sách:
  - **Vocabulary building** (tr. 199–201);
  - **Common irregular verbs** (tr. 202);
  - **Answer key** (tr. 205–235): đáp án mọi bài, kể cả câu trả lời mẫu cho ABOUT YOU ("Answers from a British
    person", "… from an Argentinian person");
  - **Word list** có phiên âm (tr. 237–254).
- Hơn 2.000 từ và cụm từ mới. Theo lời giới thiệu, cả bộ ba cuốn (Basic, Intermediate, Advanced) gần như phủ trọn
  Oxford 3000; cuốn Basic là phần thông dụng nhất.

### 1.2 Vì sao hợp với người học này

- **Chủ đề trùng IELTS:** phần lớn unit đúng chủ đề IELTS Speaking Part 1 (số, giờ, ngày tháng, gia đình, nhà, quần
  áo, đồ ăn, thời tiết, sở thích, kỳ nghỉ) và các tình huống General Training (điền phiếu, mua sắm, hỏi đường, biển
  báo, đi khám, công việc).
- **Tự học được:** Answer key đầy đủ và có câu trả lời mẫu. Unit ngắn, nên mỗi ngày học xong một unit trong khoảng
  30 phút.
- **Bù đúng chỗ thiếu:** giáo trình chính (English Unlimited A2, IELTS Target 5.0) dạy kỹ năng; cuốn này bù vốn từ cơ
  bản mà band 3.0 còn thiếu, theo chủ đề nên nói được ngay.

### 1.3 Hạn chế và cách bù

| Hạn chế | Cách bù |
|---|---|
| Bộ dữ liệu không có CD-ROM (không có audio phát âm, bài nghe) | Video đọc mọi từ mới bằng giọng Kokoro, có phần "Nghe và viết"; Word list cuối sách có phiên âm |
| Sách năm 2008, có vài đồ vật cũ (cassette player, CD player) | Video vẫn dạy theo sách nhưng nói rõ là đồ cũ, thêm từ hiện đại khi cần (whiteboard, screen, dictionary app) |
| Tiếng Anh – Anh (rubber, I've got) | Video nhắc từ Mỹ tương ứng (eraser, I have) và nói rõ IELTS chấp nhận cả hai |
| Answer key có chỗ in nhầm | Video đưa đáp án đúng và nhắc người học. Lỗi đã gặp ghi ở mục 3.3 |
| Trình độ A1–A2: người đã ở band 3.0 thấy hai module đầu dễ | Ghi chú `start_when`: đi nhanh Basic English và People, dồn sức từ module Everyday life |

### 1.4 Chỗ đứng trong lộ trình

Đây là sách **học song song**, không thay giáo trình chính. Người học dùng nó cùng Giai đoạn 0 (English Unlimited A2,
file 08) hoặc Giai đoạn 1 (IELTS Target 5.0): mỗi ngày một unit, 5 phiên một tuần. Tuần của cuốn này đếm riêng
(`start_week: 1`).

## 2. Lộ trình trong tab Sách

**92 phiên:** Starter unit, 80 unit, 11 phiên Review. Mỗi phiên 30 phút, 5 phiên một tuần, tổng 19 tuần.

- Mỗi unit một phiên, tên phiên có chủ đề, ví dụ "Unit 1 · Numbers · từ vựng, bài tập, nói". Phiên mở đúng trang
  sách; nút thứ hai mở trang Answer key của unit đó.
- Ghi chú phiên ghi việc cần làm:
  1. xem video (không đếm ngược);
  2. làm bài trong sách, chữa bằng Answer key;
  3. nói phần ABOUT YOU thành tiếng rồi so với câu mẫu;
  4. chép 5–8 từ vào Anki;
  5. làm Test yourself.
- Starter unit có thêm nút Vocabulary building (tr. 199–201) và Word list (tr. 237–254).
- Cuối mỗi module một phiên Review: trang bài ôn trong sách, kèm Answer key phần "Review units".

| Module | Unit | Trang Review | Answer key Review |
|---|---|---|---|
| 1 Basic English | 1–7 | 23–25 | 225 |
| 2 People | 8–16 | 42–45 | 225–226 |
| 3 Everyday life | 17–23 | 61–64 | 227 |
| 4 Food and drink | 24–28 | 75–77 | 228 |
| 5 Getting around | 29–33 | 87–89 | 228–229 |
| 6 Places | 34–41 | 105–108 | 229–230 |
| 7 Study and work | 42–47 | 122–125 | 230 |
| 8 Hobbies and interests | 48–53 | 138–140 | 230–231 |
| 9 Holidays | 54–59 | 150–152 | 231–232 |
| 10 Social English | 60–69 | 168–171 | 232–233 |
| 11 Language | 70–80 | 193–198 | 233–234 |

Không có track: sách không kèm audio (`missing: [cd-rom]`).

## 3. Dò trang

### 3.1 Độ lệch trang

File PDF là bản quét 254 trang. So với sách in, bản quét **thiếu hai trang trắng**: tr. 204 (sau trang tựa Answer
key) và tr. 236 (trước Word list). Vì vậy `book.yaml` khai cùng một PDF ba lần, mỗi lần một `page_offset`:

| id | Trang in | Trang PDF |
|---|---|---|
| `course-book` | 1–203 | trang in + 1 |
| `answer-key` | 205–235 | = trang in |
| `word-list` | 237–254 | trang in − 1 |

Cách dò:
- OCR dải chân trang bằng `rapidocr-onnxruntime` (cài bằng `pip install -e ".[ocr]"`), ra `work/ocr-pages.json`.
- Số trang in đọc được ở 244/254 trang.
- Soát thêm bằng mắt 11 trang Review và 12 trang đầu unit.

### 3.2 Trang Answer key của từng unit

OCR tiêu đề "Unit N" trên các trang 205–224, ra `work/ocr-answer-key.json`. Mỗi unit trỏ tới trang có tiêu đề của nó.
Nếu đáp án tràn sang trang sau (unit N+1 bắt đầu ở trang sau), unit trỏ tới cả hai trang. Unit 72 trỏ thêm Common
irregular verbs (tr. 202).

### 3.3 Answer key in nhầm (đã gặp)

| Unit | Bài | Answer key ghi | Đúng theo nhãn trong sách |
|---|---|---|---|
| 6 | 2 | 4 a · 5 from/in · 8 asked · 9 spoke | 4 *a preposition*: from / in · 5 *an indefinite article*: a · 8 *an irregular past simple*: spoke · 9 *a regular past simple*: asked |
| 17 | 3 (ABOUT YOU) | 8 câu trả lời mẫu ("a Japanese person"), có câu không ứng với câu hỏi nào (In the sitting room, About 8 hours) | Bài 2 chỉ có 6 câu hỏi: trả lời 6 câu (video nói rõ) |
| 22 | 1 | (đề in trùng) câu 10 giống hệt câu 8: *Is / Has she got a temperature?* | Đáp án cả hai câu là Has (video nói rõ) |
| 36 | 1 | 2 T (*The farmer's in the boat*) | F: trong tranh người nông dân đứng cạnh hàng rào, thuyền trống (video nói rõ — đợt 40) |
| Word list | — | like *as in* What's he/she/it like? 14, **23**, 62 · have got 10, 13, **21**, … · what's the matter? 16, **21** | Unit 21 (What's the weather like?), Unit 22, Unit 22 — có vẻ số unit của bản thảo cũ; `work/wordlist.json` xếp theo trang thật (mục 5.9) |
| Word list (đợt 44) | — | many *as in* how many 26, **61** · could (= suggestion) **64** · line **68** · camera *as in* speed camera **69** | Unit 62 (how many, tr. 157), Unit 65 (we could…, tr. 161), Unit 69 (the line is engaged, tr. 166) — `work/wordlist.json` xếp theo trang thật; camera là từ của Unit 32 nhưng video Unit 32 đã có nên để Unit 69 như sách in (mục 5.9) |
| 55 (Review tr. 150) | 2 | Answer key to review units tr. 231: 2 suite | en suite (phòng có phòng tắm riêng) — video Review nói rõ (đợt 50) |
| 65 (Review tr. 170) | — | (đề in) dòng cuối hội thoại ghi A: *Yes, that's a good idea. Let's do that.* | Người nói là B (A gợi ý, B đồng ý) — video Review nói rõ (đợt 50) |
| 72 (Review tr. 194) | ô chữ | Answer key to review units tr. 233: Across 1 been | been là ví dụ, ô 3 ngang (1 là từ dọc went) — video Review nói rõ (đợt 50) |
| 75 (Review tr. 195–196) | 1, 2 | Answer key tr. 233 đảo số bài: "1" là các cụm trên trục thời gian, "2" là câu về đoạn văn | Bài 1 là đoạn văn (I stayed … until I found an apartment …), bài 2 là trục thời gian — video Review nói rõ (đợt 50) |
| 80 (Review tr. 198) | 2 (ABOUT YOU) | Answer key tr. 234: câu trả lời mẫu 1–8 ("a Hungarian person") | Ứng với câu hỏi 2–9 của bài 1 (1 No, I'm happy in my current job. là câu hỏi 2) — video Review nói rõ (đợt 50) |

Gặp lỗi mới thì thêm vào bảng này. Video phải nói rõ chỗ in nhầm, vì người học chữa bài bằng Answer key.

## 4. Mẫu `lessons-v1`: tên bước có chỗ thay (đợt 26)

Trước đợt 26, mọi phiên của một bước có cùng tên, ví dụ "Unit 1 · từ vựng". Sách này có 80 unit, mỗi unit đúng một
bước, nên danh sách phiên không cho biết unit nào học gì.

Đợt 26, `lessons.py` thay chỗ trong **tên bước** như đã làm với ghi chú, dùng chung hàm `_fill`:
- `title: "{title} · từ vựng, bài tập, nói"` cho ra "Unit 1 · Numbers · từ vựng, bài tập, nói";
- chỗ thay sai (ví dụ `{bogus}`) báo `ProfileError` có ghi "tên bước".

Các sách cũ không dùng chỗ thay trong tên bước, nên `book.json` / `plan.json` của chúng không đổi (test hồi quy chạy
lại ra y hệt).

## 5. Video bài giảng — khuôn 7–10 phút (unit khó tới 15 phút)

### 5.1 Yêu cầu

- Mỗi unit một video **7–10 phút**, gắn vào phiên của unit đó.
- **Không đếm ngược:** không dùng `wait` / `echo`. Muốn người học trả lời thì Emma nói "Pause the video and try",
  "Pause the video after each sentence"…, rồi Tom (hoặc Emma) chữa ngay.
- **1–2 phần luyện nói** theo chủ đề từ vựng của unit:
  - Nói 1 (`qa`): Tom và Emma hỏi đáp qua lại;
  - Nói 2 (`practice` không có `wait`): người học tự tạm dừng và trả lời.
- **Unit khó** (đợt 29): video dài tới khoảng 15 phút. Sau phần sách thêm **ôn tập** và **luyện nói chung** theo chủ đề,
  vẫn trong cùng một video (mục 5.2, hàng 9–10). Unit khó là unit nhiều từ, từ trừu tượng, nhiều cặp dễ nhầm, hay chủ đề
  hay gặp ở IELTS Part 2. Module People có 4 unit khó: 10 My family, 13 Describing people, 14 Character, 16 Feelings;
  Everyday life có 3 (17, 19, 22 — đợt 37); Food and drink có 2 (26, 28 — đợt 38); Getting around có 2 (30, 32 — đợt 39);
  Places có 3 (35, 38, 39 — đợt 40); Study and work có 3 (42, 43, 45 — đợt 41); Hobbies and interests có 5 (48, 49, 50, 52, 53 — đợt 42); Holidays có 3 (55, 56, 59 — đợt 43); Social English có 5 (60, 62, 63, 66, 69 — đợt 44); Language có 7 (71, 72, 73, 75, 76, 78, 79 — đợt 49).
  Đầu kịch bản ghi `# UNIT KHÓ (đợt …)`; test dùng dấu này để cho phép tới 15 phút.
- **Hình trong sách** (đợt 29, theo góp ý người học): tranh, bảng, đoạn văn của trang sách hiện ngay trong video, kèm
  khung đỏ chỉ đúng chỗ đang nói tới (mục 5.3a). Mọi unit đều có ít nhất một cảnh có hình (test kiểm): module People
  từ đợt 29, Unit 1–7 thêm ở đợt 30.

### 5.2 Bộ cảnh của một video

| # | Cảnh | Kiểu | Nội dung |
|---|---|---|---|
| 1 | Giới thiệu | `title` | Unit học gì; nhắc "no countdown, pause the video" |
| 2 | Từ vựng | `bullets` / `compare` | Từ của trang sách theo nhóm. Emma đọc, Tom đọc tiếp hoặc dùng từ trong câu. Thêm điểm phát âm (trọng âm, -teen / -ty), Anh – Mỹ, ngữ pháp đi kèm (Spotlight) |
| 3 | Bài tập trong sách | `blanks` (nhiều câu) hoặc `mcq` (≤ 6 câu) | Đề như sách. Emma: "Pause the video and try". Tom đọc đáp án theo Answer key, có lý do cho câu khó |
| 4 | Thêm ngoài sách (tùy unit) | `blanks` / `bullets` | Câu đố mô tả đồ vật, tự đặt câu hỏi, mẹo IELTS: đoán loại từ cần điền, xin nhắc lại câu hỏi, đánh vần tên |
| 5 | Nghe và viết | `blanks` | Emma đọc 6 câu, người học tạm dừng sau mỗi câu và viết từ còn thiếu. Tom chữa, đánh vần từ khó. Như IELTS Listening phần 1 |
| 6 | Nói 1 | `qa` | 7–10 cặp hỏi đáp về chủ đề: ABOUT YOU của sách (Emma dùng câu mẫu Answer key nếu có), chủ đề IELTS Part 1 gần nhất |
| 7 | Nói 2 · đến lượt bạn | `practice` (self-paced) | 5 câu hỏi có gợi ý. Emma đọc hết, `pause: 0.5`, câu cuối `pause: 1.0` (từ đợt 37; trước là 1.5 — mục 5.6) |
| 8 | Tổng kết | `bullets` | 4 điều cần nhớ, Test yourself của sách, unit tiếp theo |
| 9 | Ôn tập (unit khó) | `blanks` | Lỗi người Việt hay mắc (6 câu sửa lỗi) và một câu đố ôn từ (từ trái nghĩa, "ai là ai", đoán cảm xúc theo tình huống) |
| 10 | Luyện nói chung (unit khó) | `bullets` (thẻ đề) → `bullets` (ghi chú) → `letter` → `practice` → `qa` | Thẻ đề Part 2 theo chủ đề; ghi chú 1 phút của Tom; bài nói mẫu của Tom và của Emma (đổi vai giám khảo); người học tự nói theo bốn ý trên thẻ; 3 câu thảo luận kiểu Part 3 |

Hàng 9–10 nằm giữa hàng 7 và hàng 8 (tổng kết vẫn ở cuối). Hàng 2 và 3 dùng hình trong sách khi trang có tranh, bảng hay
đoạn văn (mục 5.3a).

Ước lượng thời lượng: dựng thử bằng bộ đọc im lặng. Video thật lệch ước lượng từ −10 đến +27 giây (mục 5.6). Ước
lượng dưới 7:00 thì thêm cảnh ở hàng 4 (có ích cho IELTS) chứ không kéo dài câu thoại.

### 5.3 Quy ước kịch bản

- Đầu file ghi:
  - trang sách và trang Answer key;
  - bài nào theo Answer key, bài nào tự làm;
  - phần thêm ngoài sách;
  - **chi tiết nhân vật mới**.
- Đặt tên: `id: U0N-slug`, `activity: U0N-words`, `tag: "BASIC ENGLISH · UNIT N"`. Module sau dùng tên module, ví dụ
  `"PEOPLE · UNIT 10"`.
- Tom và Emma khớp hồ sơ ở file 06 mục 9.4. Chi tiết mới của các video sách này ghi ở mục 5.7 dưới đây.
- Câu ngôi thứ nhất (My…, I…, We…) do Emma hay Tom đọc, kể cả câu "Nghe và viết", là chuyện của chính nhân vật đó.
  Câu như vậy phải khớp hồ sơ; không thì viết trung tính (the hotel, the party, the football coach).
- Chữ trên màn hình dùng phông Liberation Sans: **không** dùng ✓ ✗ (không có glyph). Ký hiệu IPA (/ɪ/, /ə/…) và → thì
  hiện được.
- Bài trên 6 câu không dùng `mcq`: thẻ quá hẹp, chữ bị cắt. Dùng `blanks` dạng `"câu  →  ___"`.
- Từ ghép viết liền thì đưa cả từ vào đáp án (`notice → noticeboard`). Không tách thành `notice___`, vì ô trống có
  khoảng cách nên nhìn như hai từ.

### 5.3a Hình trong sách (đợt 29–30)

Người học góp ý nên đưa hình trong sách vào video. Công cụ dựng video (`lesson_video`) có:

| Cảnh | Cách hiện hình | Dùng cho |
|---|---|---|
| `figure` (mới) | Hình lớn cắt từ trang sách giữa khung; mỗi mục `items` có `box` (vùng trên hình) và `label` (nhãn, không bắt buộc). Dòng thoại `focus` vào mục nào thì vùng đó có khung đỏ | Tranh nhiều người / vật (sơ đồ gia đình, tranh động từ, tranh cảm xúc), bảng từ (bảng số Unit 1, bảng ngày – tháng Unit 3, bảng quốc tịch Unit 4, bảng câu hỏi Unit 7, phiếu mẫu Unit 9, bảng tính từ Unit 14) — khung theo từng dòng; câu có nhãn loại từ (Unit 6) — khung theo từ |
| `bullets` + `image` | Hình bên trái, danh sách từ bên phải; mục có `box` thì khung đỏ trên hình theo dòng đang học | Đồng hồ và bảng giờ trong ngày (Unit 2), ảnh bốn mùa (Unit 3), bản đồ Anh và Ireland (Unit 4), tranh lớp học (Unit 5), tranh mặt và cơ thể (Unit 12); đoạn văn (lời kể của Gemma, Sophie, Max) với danh sách từ trong Glossary; khung Spotlight |
| `blanks` câu điền từ + `image` | Hình bên trái, câu điền từ bên phải | Bài tập cần nhìn tranh (bản đồ châu Âu, Unit 4 bài 3) |
| `match` (đã có) | Hình bên trái, cột đáp án bên phải | Như các sách khác |

Cách khai:
```yaml
- kind: figure
  image: {pdf: course-book, page: 29, clip: [20, 68, 448, 296]}   # trang PDF, vùng cắt (điểm PDF)
  items:
    - {box: [24, 133, 192, 208], label: "father · mother = parents"} # cùng hệ toạ độ với clip
  lines:
    - {tom: "Dave is his father, and Maggie is his mother.", focus: 0}
```

- `page` là **trang PDF** (sách này: trang in + 1), `clip` và `box` tính bằng điểm PDF (trang 496 × 737).
- Lấy toạ độ: vẽ trang kèm lưới 25 điểm (đợt 29 dùng `grid.py` trong scratchpad: `pymupdf`, vạch đỏ theo x, xanh theo y,
  số mỗi 50 điểm), đọc vùng cần cắt, rồi xem trước khung hình (mục 5.4 bước 4).
- Khung theo dòng chữ (đoạn văn, hội thoại, Glossary — đợt 37): đo bằng máy thay vì đọc lưới. Dựng vùng bằng `pymupdf` ở 300
  dpi, thang xám; đếm điểm ảnh tối (< 110) trên mỗi hàng; mỗi dải hàng liền nhau là một dòng chữ, tâm dòng = giữa hai mép (đổi ra
  điểm PDF: y0 + hàng × 72 / 300). Khung một dòng lấy tâm ± 6 điểm; dòng sách cách nhau khoảng 12 điểm.
- Khung theo tranh (hàng tranh, đồ vật trên bàn ăn, đồ đựng — đợt 38): đo theo cả hai chiều. `blobs.py` trong scratchpad dựng
  vùng ở 200 dpi, thang xám, điểm ảnh "có mực" khi xám < 235. Nó in các dải ngang cách nhau ít nhất 3 điểm trắng, rồi trong mỗi
  dải là các đoạn theo x cách nhau ít nhất 4 điểm trắng. Mỗi đoạn là một tranh hay một nhãn; `box` lấy mép đo được, nới 2–4
  điểm. Dải thấp khoảng 10 điểm ngay dưới hàng tranh là dòng nhãn, không phải khoảng trống giữa hai hàng: `clip` phải gồm cả dải
  đó (mục 5.6).
- Đáp án hiện trên hình (đợt 39), dùng cho bài tự kiểm tra nhìn bản đồ hay tranh (Unit 29 bài 5, Unit 32 bài 3): mỗi câu hỏi
  hai mục `figure` cùng `box`. Mục thứ nhất không có `label`, dùng lúc Emma hỏi; mục thứ hai có `label` là đáp án (nhãn đỏ trên
  khung), dùng lúc Tom trả lời.
- `blanks` + `image` chỉ hợp với hình cao, hẹp: bản đồ nhỏ bài 3 Unit 31, danh sách a–j bài 1 Unit 33. Hình rộng như bản đồ
  tuyến xe buýt Unit 29 chỉ chiếm khoảng 40 % bề ngang khung hình, tên trạm cao khoảng 10 điểm ảnh ở 1080p, khó đọc; khi đó dùng
  cảnh `figure` riêng (mục 5.6).
- `box` không dùng với `grid` > 1. Hình chỉ dùng trong `match`, `figure`, `bullets`, `blanks` câu điền từ; khai sai thì
  `check` báo lỗi.
- Khung nhiều đoạn (đợt 50): `box` nhận một danh sách khung `[[x0, y0, x1, y1], …]` cho từ rẽ góc trong ô chữ (date of birth
  đi xuống rồi sang ngang ở Review People, đường rắn của câu đố Unit 19), một nhóm từ trong khung chữ (sáu từ phòng ngủ ở
  Review Places), hay hai vật ở hai tranh. Mọi đoạn cùng có khung đỏ, nhãn ở đoạn đầu.
- Bảng đã ghi sẵn chữ thì bỏ `label`, để khung đỏ tự nói. Tranh không có chữ thì ghi `label` ngắn.
- Hình rộng mà thấp (hàng tranh, dải bảng) thì cắt thành nhiều cảnh nhỏ cho chữ đủ to: bảng tóc và mắt Unit 13 tách
  hai cảnh, 10 tranh cảm xúc Unit 16 tách ba cảnh. Trang có hai hình khác nhau thì mỗi hình một cảnh: Unit 3 tách bảng
  ngày – tháng (`figure`) và ảnh bốn mùa (`bullets` + `image`).
- Có hình bên trái thì danh sách chỉ còn khoảng nửa bề ngang: viết mục ngắn (`9 a.m. = in the morning`,
  `English = from England · British = from the UK`), không thì chữ bị thu nhỏ.

### 5.4 Quy trình một unit

1. Xem trang sách (`pdftoppm -f <trang PDF> -r 110`) và trang Answer key (độ phân giải cao hơn nếu chữ nhỏ). Ghi đáp
   án, đối chiếu nhãn câu hỏi với Answer key (mục 3.3).
2. Viết kịch bản theo mục 5.2–5.3a, rồi chạy:
   ```bash
   cd agents && python -m lesson_video check ../books/book_oxford_word_skills_basic/lessons/<id>.yaml
   ```
3. Soát cách đọc bằng `python -m lesson_video phonemes <kịch bản>` và sửa bằng `say` (mục 5.5).
4. Ước lượng thời lượng, rồi xem vài khung hình bằng bộ đọc im lặng (`tts.Silent()` + `Slides.render`, như
   `preview.py` trong đợt 26). Dưới 7:00 thì thêm cảnh; chữ tràn thì sửa. Từ đợt 38 dùng `scenepick.py` (scratchpad): mỗi
   cảnh có hình lấy ba khung hình (mục đầu, giữa, cuối được `focus`), ghép thành một tờ, để soát khung đỏ và mép cắt của cả
   video một lần.
5. Dựng từng video một (Kokoro dùng hết CPU):
   ```bash
   cd agents && python -m lesson_video build ../books/book_oxford_word_skills_basic/lessons/<id>.yaml
   ```
6. Chạy `python3 web/build.py`, rồi cập nhật bảng mục 5.7, file 04 và file 05.

### 5.5 Cách đọc (`say`) riêng của sách này

| Viết | `say` | Vì sao |
|---|---|---|
| thirteen, eighteen… (khi dạy hoặc cuối câu) | `thir-teen`, `eigh-teen` | Kokoro nhấn âm đầu, nghe như thirty |
| use (động từ) | `yooz` | Đọc /juːs/ như danh từ (⚠ của `phonemes`) |
| close (động từ: đóng cửa) | `cloze` | Đọc /kloʊs/ như tính từ. Đợt 26 thêm vào bảng ⚠ của `phonemes`. "close friends" (tính từ) đúng, để nguyên |
| chữ cái khi đánh vần | `eigh, bee, see, dee, ee, ef, gee, aitch, eye, jay, kay, el, em, en, oh, pee, ar, ess, tee, yoo, vee, double you, ex, why` | Viết "A" thì Kokoro đọc như mạo từ /ə/; "ay" đọc thành /aɪ/ |
| mạo từ khi nói về chính từ đó (*A and an are…*, *the is…*) | `eigh`, `ann`, `thee` | Dạng yếu /ə/, /ən/, /ðə/ nghe như nuốt mất |
| IELTS | `eye-elts` | Kokoro đọc từng chữ cái |
| Da Lat, Hanoi, Tran, Tuan | `Dah Lot`, `Ha Noi`, `Chan`, `Twan` | Tên Việt theo hồ sơ nhân vật |
| Czechs | `Checks` | Kokoro đọc /tʃɛkz/ |
| cà phê sữa đá, phở, bánh mì, cái ô | `kah feh suh dah`, `fuh`, `bahn mee`, `kai oh` | Chữ tiếng Việt có dấu đọc sai hoàn toàn |
| pasaporte | `pah-sah-por-tay` | Từ tiếng Tây Ban Nha |
| Wednesday đọc sai kiểu người học (cố ý) | `Wed-nes-day` | Để Emma chữa |
| CD player, the UK | `C D player`, `the U K` | Chữ viết tắt phải đọc từng chữ cái |
| Hoa, Hạnh, Khoa | `Whah`, `Hahn`, `Kwah` | Tên người Việt (đợt 29: chị Hoa, mẹ Hạnh của Tom). `Hoa` đọc thành /hoʊə/, `Hwa` đọc từng chữ |
| Mr, Mrs, Ms; Mrs Green | `Mister`, `Missiz`, `Mizz`; `Missiz Green` | Danh xưng đứng riêng (Unit 9) đọc sai hoặc đọc từng chữ |
| CB2 4TX, N/A | `C B two, four T X`, `N A` | Mã bưu điện, chữ viết tắt trên form |
| Kovács, Zsuzsa | `Kovach`, `Zhoozha` | Tên Hungary trong bài 2 Unit 8 |
| Langbiang | `Lang Bee-ang` | Núi ở Đà Lạt (Unit 11) |
| live, lives (động từ) | `liv`, `livz` | Đọc /laɪv/ (⚠ của `phonemes`); "lived" đọc đúng, không cần `say` |
| used (động từ, quá khứ) | `yoozd` | Như `yooz` |
| phở bò, xôi gà, cơm tấm, bún chả | `fuh baw`, `Soy gah`, `Gum tum`, `Boon cha` | Món Việt (đợt 38): chữ có dấu bị đọc thành từng chữ cái |
| Vũng Tàu (viết Vung Tau), Ho Chi Minh City | `Voong Tau`, `Ho Chee Min City` | "Vung" đọc /vʌŋ/; Chi đọc /kaɪ/ (file 08). Bản nháp đợt 38 viết `Voong Tow` thì "Tow" thành /toʊ/ — đã sửa trước khi dựng |
| lychee | `lie-chee` | Kokoro đọc kiểu Mỹ /ˈliːtʃi/; sách dùng tiếng Anh – Anh |
| Nha Trang | `Nah Trang` | Đợt 39: "Nha" bị đọc thành từng chữ cái; `Nya` đọc /naɪə/ |
| Trại Mát, Phan Thiết, Mũi Né, Suối Tiên, Bến Thành | `Chai Mat`, `Fan Tee-et`, `Moo-ee Neh`, `Soo-ee Tee-en`, `Ben Tahn` | Địa danh Việt (đợt 39; `Ben Tahn` như Unit 19) |
| lối ra, giảm giá | `Loy rah`, `yahm yah` | Chữ Việt trên biển báo (Unit 33) |
| Cheltenham | `Cheltnum` | Kokoro đọc "Chel-ten-ham"; tiếng Anh – Anh đọc /ˈtʃeltnəm/ |
| số tuyến xe 16 (cuối câu, đứng riêng), 109 | `six-teen`, `one oh nine` | Như -teen ở trên; số tuyến đọc từng chữ số |
| km/h, mph (khi nói về chữ viết tắt) | `kay em aitch`, `em pee aitch` | M4, A46, M25 thì Kokoro đọc đúng, không cần `say` |
| Hội An, Hạ Long, Cần Thơ, Sa Pa, Huế | `Hoy Ann`, `Hah Long`, `Kahn Toh`, `Sah Pah`, `Whey` | Địa danh Việt (đợt 40; `Whey` như Giai đoạn 0) |
| Montpellier | `Mon-pel-yay` | Tên khu phố trong lời kể Unit 38 |
| DVD, DVD player | `dee vee dee` | Đọc từng chữ cái như CD; "TV" thì Kokoro đọc đúng |
| PE, ICT, RE, IT (môn học) | `pee ee`, `eye see tee`, `ar ee`, `eye tee` | Đợt 41: "PE" đọc /piː/, "ICT" thành một âm /aɪkt/, "RE" /riː/ |
| BA, BSc, MA, MSc | `bee eigh`, `bee ess see`, `em eigh`, `em ess see` | "BA" đọc /bɑː/, "MA" /mɑː/; PhD đọc đúng |
| A levels, GCSEs | `eigh levels`, `gee see ess eez` | "A" đọc như mạo từ /ə/ (như chữ cái khi đánh vần) |
| địa chỉ email, web (louella@yahoo.co.uk, www.bbc.co.uk) | `loo-ella at yahoo dot co dot you kay`, `double-yoo double-yoo double-yoo dot bee bee see dot co dot you kay` | @, dấu chấm, chữ viết tắt phải viết ra |
| Ctrl + C / X / V / S / P | `control see`, `control ex`, `control vee`, `control ess`, `control pee` | Phím tắt (Unit 46) |
| São Paulo | `Sao Paulo` | Đợt 49 (Unit 71): chữ ã làm `phonemes` báo ⚠ như chữ Việt có dấu; màn hình vẫn viết São Paulo |
| Jacqui | `Jackie` | Tên trong bài 3 Unit 71 |
| read (quá khứ, quá khứ phân từ) | `red` | Đợt 49 (Unit 72): Kokoro đọc /riːd/ cả khi là quá khứ. Khi đọc cả ba dạng thì ghi `reed, red, red` |
| was/were (dấu gạch chéo) | `was or were` | Kokoro đọc dấu / thành "slash" |
| Maciej | `Mah-chay` | Tên Ba Lan trong bài 2 Unit 73 |
| Mmm, Mm (thán từ) | không dùng — đổi câu (Wow, …) | Đợt 49 (Unit 78): Kokoro đọc từng chữ cái "em em em"; Hmm đọc /həm/ là nghĩa khác |
| Kyoto, Parati | `Keyoto`, `Parra-tee` | Đợt 49 (Unit 79): Kokoro đọc Kyoto thành "kai-oh-to", nhấn sai Parati |

Từ thường đúng, không cần `say`: Anki, Mandarin, Cantonese, Australasia, Portuguese, Egypt, comfortable, island,
Wednesday, umbrella, tomato (Kokoro đọc kiểu Mỹ; muốn kiểu Anh thì `tomahto`). Đợt 38 soát cả 184 mục Word list Unit 24–28
bằng bộ tách âm của Kokoro: đều đúng (chữ câm trong salmon, lamb; aubergine, croissant, dessert…), kể cả Wi-Fi và café — viết `why-fy`
thì Kokoro nhấn âm sau, nên đã bỏ. Đợt 40 thêm: Fansipan, Pico da Neblina, Brasilia, Recife, Stonehenge, bidet (chữ t câm),
washbasin, chest of drawers, toothpaste, saucer, hob, deli, newsagent's, chemist's — đều đúng. Đợt 41: psychology, psychologist (p câm), economist, politician, architecture, Cathay Pacific, PC, webcam, iPod — đều
đúng. Đợt 49: Budapest, Heidelberg, Munich, Vienna, Mozart, Mallorca, Buenos Aires, pizzeria, Coldplay — đều đúng. Thử một cách
đọc mới trước khi dựng (trong `agents/`):
`python -c "from lesson_video import phonemes; print(phonemes.tokenizer()('Voong Tau', 'en-us'))"`.

### 5.6 Lỗi đã gặp

- **Video ngắn hơn 7 phút:** bản dựng đầu của Unit 1 dài 6:36. Thêm "Nghe và viết" và câu hỏi đáp thì thành 7:26.
  - Ước lượng im lặng khá sát: U01 ước 7:31, thật 7:26; U02 ước 7:03, thật 7:14; U04 ước 7:16, thật 7:43; U07 ước
    7:18, thật 7:07.
  - Unit chỉ có một trang (Unit 5, 6, 7) cần thêm 1–2 cảnh ngoài sách: ước lượng đầu tiên chỉ 5:45–6:21.
- **Thẻ `mcq` 9 câu chữ bị cắt** (Unit 4 bài 1): đổi sang `blanks` "câu → T / F (sửa)".
- **✓ ✗ không có trong phông** (Unit 5 tiêu đề phụ): viết chữ "tick / cross", trả lời Yes / No.
- **Answer key in nhầm** (Unit 6 bài 2): mục 3.3.
- **Hàng đợi dựng bị ngắt giữa chừng:** lệnh chạy nền của phiên làm việc (agent) mặc định chỉ chạy 30 phút. Ba lệnh nền
  cùng chờ một khóa `flock` bị ngắt khi đang dựng Unit 6 và Unit 7. Dựng nhiều video thì gộp vào **một** lệnh với thời
  hạn dài (tối đa 2 giờ); bị ngắt thì dựng lại, câu đã đọc lấy từ bộ nhớ đệm nên nhanh.
- **Câu nghe – viết vô tình thành chuyện của Emma, mâu thuẫn hồ sơ:**
  - Unit 3: "My birthday is on the twenty-second of June", trong khi cùng video đó Emma sinh 15/9;
  - Unit 1: "There are thirty students in my class";
  - Unit 4: "My teacher is Portuguese", trong khi cùng video có danh sách giáo viên 5 nước.

  Đã viết lại thành câu trung tính (quy ước ở mục 5.3) và dựng lại Unit 1–4.
- **Câu điền từ hai chỗ trống chỉ hiện chỗ đầu** (đợt 29: Unit 11 bài 2, Unit 13 bài 5, Unit 14 bài 3, Unit 15 bài 2,
  Unit 16 bài 2): cảnh `blanks` chỉ vẽ một `___` mỗi câu. Tách thành mục `8a`, `8b`… (`reveal: ["8a", "8b"]`) hoặc viết lại
  câu thành một chỗ trống kèm gợi ý trong ngoặc. Tìm nhanh: `grep -n 'q: "[^"]*___[^"]*___' books/*/lessons/*.yaml`.
- **Chi tiết nhân vật mâu thuẫn với video cũ:** bản nháp Unit 15 viết Khoa học đại học ở Đà Lạt, trong khi
  `U01-speaking-practice-4` (IELTS) nói Khoa học y ở Hà Nội. Trước khi viết chi tiết mới về một người, `grep` tên người
  đó trong `books/*/lessons/*.yaml`.
- **Hình quá nhỏ:** bảng tóc – mắt (Unit 13) và 10 tranh cảm xúc (Unit 16) thu cả trang vào khung thì chữ khó đọc. Tách
  thành nhiều cảnh `figure`, mỗi cảnh một dải (mục 5.3a).
- **Sửa kịch bản khi video đang dựng:** bản dựng đọc kịch bản lúc bắt đầu, nên sửa sau đó thì video vẫn là bản cũ (Unit 14,
  câu về Khoa). Xếp dựng lại unit đó.
- **Chữ bên cạnh hình bị thu nhỏ** (đợt 30: Unit 2 "Buổi trong ngày", Unit 4 "Người của một nước"): mục dài như câu đầy đủ
  không vừa nửa khung còn lại nên bị thu nhỏ. Rút gọn mục (mục 5.3a).
- **Mép vùng cắt lộ nửa dòng chữ** của phần liền trên (đợt 30: bảng thứ hai Unit 7). Xem trước khung hình rồi nhích `clip`
  vài điểm.
- **Khung theo dòng lệch nửa dòng** (đợt 37: đoạn văn Unit 20, Spotlight too / very Unit 19): đọc lưới bằng mắt sai vài điểm,
  lần sửa thứ hai còn lệch ngược lại. Đo dòng bằng máy (mục 5.3a) thì khớp ngay. Ảnh thu nhỏ dễ đánh lừa: viền khung chạm chữ dòng
  bên cạnh vì dòng sát nhau — xem khung hình cỡ thật trước khi sửa.
- **Khoảng lặng cuối cảnh "Đến lượt bạn"** (đợt 37: Unit 17 dựng lần đầu): `pause` 1,5 giây ở câu cuối + `gap` 0,45 + `scene_gap`
  0,8 + đuôi lặng của giọng đọc = 2,96 giây, sát mức 3 giây người học cho phép. Từ đợt 37 câu cuối `pause: 1.0` (khoảng 2,5 giây),
  dựng lại Unit 17, 18; test kiểm video từ Unit 17.
- **Video ngắn hơn mức tối thiểu** (đợt 37): ước lượng đầu Unit 18 6:54, Unit 20 6:06, Unit 21 7:12, Unit 23 6:02; unit khó
  Unit 19 9:30, Unit 22 9:22 (phải trên 10 phút). Thêm cảnh ngoài sách có ích cho IELTS General Training (mặc gì khi…, nghe và
  viết giá tiền, câu hay dùng ở chợ, nhiệt độ và dự báo, đóng vai mua đồ, câu đố too / very, email xin nghỉ ốm, đọc nhãn thuốc),
  không kéo dài câu thoại.
- **Bỏ cảnh "Nghe và viết"** (mục 5.2 hàng 5) ở unit có nhiều bài trong sách (Unit 17, 19): unit đã có video nghe – viết riêng;
  ghi ở đầu kịch bản.
- **Mép cắt mất dòng nhãn hay tiêu đề** (đợt 38):
  - hàng trái cây Unit 25: dải nhãn cao khoảng 10 điểm bị tưởng là khoảng trống giữa hai hàng tranh;
  - tranh bàn ăn Unit 28: mất nhãn đồ vật;
  - tiêu đề hàng cá Unit 24, tiêu đề đồ đựng Unit 26, dòng đầu bài 3 Unit 24.

  Đo dải bằng `blobs.py` (mục 5.3a), rồi xem khung hình của mọi cảnh có hình trước khi dựng.
- **Hình quá nhỏ** (đợt 38):
  - thực đơn Unit 28 (hai cột chữ nhỏ và 8 tranh món) tách ba cảnh: món khai vị và món chính; tranh 1–4; tranh 5–8 và món
    tráng miệng;
  - Glossary và Spotlight another / some more tách hai cảnh.
- **Chữ hội thoại bên cạnh hình bị thu nhỏ** (đợt 38: hội thoại Unit 26, 27, 28): câu thoại đầy đủ như sách không vừa nửa khung.
  Rút gọn mục, ví dụ "I'd like a ham sandwich on brown bread …" (mục 5.3a).
- **Phiên làm việc khởi động lại giữa lúc dựng** (đợt 38, Unit 25): lệnh nền mất, video dở không vào `lessons.json`. Trước một
  hàng đợi dựng dài thì commit phần đã xong (kịch bản, video đã dựng). Bị ngắt thì xếp dựng lại; câu đã đọc lấy từ bộ nhớ đệm.
- **`say` tự đặt bị đọc sai** (đợt 38): `Voong Tow` (Vũng Tàu) cho "Tow" /toʊ/; `why-fy` nhấn âm sau, trong khi "Wi-Fi" vốn
  được đọc đúng. Thử từng cách đọc mới bằng bộ tách âm của Kokoro (mục 5.5) và sửa trước khi dựng. Unit 27 đã dựng nên phải dựng
  lại.
- **Dấu "…" trong đáp án nghe – viết** (đợt 38, Unit 28): đáp án "I'll have …" trông như chữ bị cắt khi soát thẻ
  (`trunc_check.py` báo), mà người học cũng không viết dấu đó. Đã bỏ dấu ba chấm ở `answer`.
- **Unit một trang ngắn** (đợt 38): Unit 24, 27 (và Unit 25) thêm cảnh ngoài sách có ích cho IELTS: tả một món ăn, câu đố con vật
  hay thịt, trái cây Việt Nam, câu đố vị, đồ uống quán Việt, câu hay dùng ở quán, câu đố tình huống.
- **Hình rộng cạnh bài tập quá nhỏ** (đợt 39, Unit 29 bài 2 và bài 5): bản đồ tuyến xe buýt đặt cạnh câu hỏi (`blanks` + `image`)
  chỉ chiếm khoảng 40 % bề ngang khung hình, tên trạm khó đọc. Bài 2 bỏ hình, ghi đủ câu hỏi; bài 5 thành cảnh `figure` với đáp án
  hiện trên hình (mục 5.3a).
- **Glossary cao, hẹp** (đợt 39, Unit 30 tr. 81): Glossary và Spotlight chung một cảnh thì chữ quá nhỏ — tách hai cảnh, như Unit 28.
- **Tranh lấn xuống bài tập** (đợt 39, Unit 32 tr. 84): `blobs.py` gộp tranh và danh sách tên thành một dải (y 91–389), nên
  đọc nhầm mép dưới của tranh; `clip` lấy thêm bài 1, tranh bị thu nhỏ. Đo lại riêng dải danh sách tên (y 354–389), rồi tách tranh
  thành nửa trên, nửa dưới; cảnh tự kiểm tra cắt bỏ danh sách tên.
- **Video ngắn hơn mức tối thiểu** (đợt 39): ước lượng đầu Unit 31 6:44, Unit 33 6:34; unit khó Unit 30 10:35, Unit 32 10:15 (sát
  10 phút). Thêm cảnh ngoài sách có ích cho IELTS: câu khi bị lạc, chỉ đường ở thành phố Việt Nam, câu đố tình huống (Unit 31);
  câu đố "Where would you see it?", thông báo thư viện và câu True / False (Unit 33); thông báo ở nhà ga (Unit 30); How far? /
  How long? (Unit 32).
- **`say` tự đặt đọc sai** (đợt 39): `Nya Trang` cho /naɪə/; thử bằng bộ tách âm thì `Nah Trang` gần nhất (mục 5.5).
- **Chi tiết nhân vật mâu thuẫn** (đợt 39, bản nháp Unit 31): "căn hộ của Tom ở trong hẻm" trái với Unit 29 (trạm xe buýt ngay
  trước hiệu thuốc dưới căn hộ) — đổi thành "nhiều bạn của Tom sống trong hẻm". Đầu kịch bản Unit 29–31 ghi vài chi tiết không có
  trong lời thoại — sửa đầu kịch bản cho khớp. Soát đầu kịch bản với lời thoại trước khi ghi mục 5.7.
- **Hàng đợi dựng bị ngắt** (đợt 40): máy chạy khởi động lại khi đang dựng Unit 37, mọi tiến trình dựng nền mất theo. Unit 35, 36
  đã xong được commit ngay làm mốc; Unit 37–39 xếp dựng lại. Hàng đợi dùng `flock` nên không theo thứ tự xếp: Unit 40 dựng trước
  Unit 38.
- **Sửa kịch bản khi lệnh dựng đã chạy** (đợt 40, Unit 40): lệnh dựng đọc kịch bản lúc bắt đầu. Bản nháp viết `ay` cho chữ cái A
  ("Write a, an or nothing", "Tick a or b") thì Kokoro đọc /aɪ/ — bảng mục 5.5 đã ghi phải viết `eigh`. Sửa lúc video đang dựng nên
  video vẫn đọc sai, phải dựng lại. So giờ sửa file với giờ "start" trong nhật ký dựng trước khi commit video.
- **Spotlight cắt nhầm cột** (đợt 40, Unit 36 tr. 95): `blobs.py` gộp Spotlight alone and lonely với khung ABOUT YOU bên cạnh, `clip`
  lấy sai cột. Xem hình kiểm tra (`scenepick.py`, đối số thứ ba là số thứ tự cảnh, không phải số thứ tự cảnh có hình) rồi đo lại
  riêng cột phải [342, 304, 488, 440].
- **Hình gần vuông thì nhỏ** (đợt 40, Unit 41): vùng hình của cảnh `figure` rộng 1160, cao 386 điểm ảnh (3 : 1), nên tranh phòng
  khách gần vuông chỉ rộng khoảng 450 điểm ảnh. Tách nửa trên, nửa dưới (mỗi nửa rộng khoảng 860 điểm ảnh, gấp đôi) cho phần giới
  thiệu 19 từ và bài tự kiểm tra; tranh cả phòng chỉ dùng cho bài 1 (đếm đồ vật) và cảnh giới từ. Tương tự: Glossary Unit 35 tách
  ba cảnh, Glossary Unit 34 bỏ la bàn.
- **Ước lượng ngắn** (đợt 40): Unit 34 ước 7:14, Unit 41 6:23 (unit một trang); unit khó Unit 38 10:12, Unit 39 9:34. Thêm cảnh
  ngoài sách: famous for / popular with, câu đố vị trí về Việt Nam (Unit 34); giới từ tả vị trí trên tranh sách, bài nói mẫu tả
  phòng khách (Unit 41); thuê nhà, tự kiểm tra tranh tòa nhà (Unit 38); do hay make, bếp Việt Nam (Unit 39).
- **Phần "từ thêm" của video nghe – viết** (đợt 40, Unit 35): Word list 54 mục nên bản nháp chỉ còn 8 từ thêm để video không quá
  11 phút; test cần ít nhất 10. Ghép dòng các mục đi cùng nhau ở phần 1 (north, south, east, west; over, under…), thêm 2 từ, bớt
  6 câu giao tiếp.
- **Câu có hai chỗ trống** (đợt 40): cảnh `blanks` chỉ điền `answer` vào `___` đầu tiên. Unit 36 bài 2 câu 4 viết
  `f___ds … → ___` nên đáp án nằm giữa từ ("f fields ds") còn chỗ trống sau mũi tên để nguyên; Unit 39 bài 1 câu 1, 7
  (`w___ m___`) và câu đố do / make (`___ the washing-up → ___`) còn thừa một chỗ trống. Mỗi câu chỉ một `___`: chữ cái bị
  thiếu trong từ viết `_ _ _` (cách nhau) hoặc `__`; chữ gợi ý của cụm hai từ đưa vào `hint` (`w… m…`). Đã dựng lại Unit 36, 39.
  Unit 27 bài 1 câu 5 (`eat here or ___ ___`, đợt 38) cũng vậy — video cũ, không sửa. Soát trước khi dựng:
  `grep -n 'q: "[^"]*___[^"]*___' lessons/*.yaml`.
- **Nhãn số dài dính vào câu** (đợt 40, Unit 39): nhãn "10a." của cảnh `blanks` dính vào chữ đầu câu ("10a.Heat"). `slides.py`
  (`text_col`) cho cột câu lùi theo nhãn dài nhất của cảnh; nhãn một – hai ký tự ("12.", "2a.") giữ vị trí cũ.
- **Nghe – viết dài hơn ước lượng tới 9 %** (đợt 40): Unit 34 ước 9:15, dựng thật 10:05 (các đợt trước 5–6 %). Unit 35 ước 10:02
  thì có thể chạm 11 phút — bớt câu trước khi dựng, còn ước 9:38. Nhắm ước lượng 9:10–9:40.
- **Máy chạy khởi động lại lần nữa** (đợt 41, hai lần): mất hàng đợi khi đang dựng Unit 42 (kịch bản Unit 42–44 chưa commit), rồi
  khi đang dựng Unit 45 (mất khoảng hai tiếng). Commit kịch bản ngay khi viết xong (không chờ video), commit từng video ngay khi dựng
  xong, rồi xếp dựng lại phần còn thiếu trong **một** hàng đợi (nhiều hàng đợi cùng chờ `flock` thì không chạy theo thứ tự xếp). Câu đã đọc lấy từ bộ nhớ đệm giọng đọc (`~/.cache/lesson_video/tts`),
  nên lần dựng lại Unit 42 chỉ mất 3,5 phút.
- **Unit khó sát 15 phút** (đợt 41, Unit 42: 3 trang, 10 bài): ước lượng đầu 14:41, bản dựng thật dài hơn 0–4 % nên có thể vượt 15
  phút. Bỏ cảnh ngoài sách (trường học ở Việt Nam và ở Anh — bài 7 đã nói về Việt Nam), rút gọn tổng kết: ước 13:48, thật 14:24. Nhắm
  ước lượng unit khó dưới 14 phút.
- **Dấu ✓ trong đáp án `blanks`** (đợt 41, Unit 45 bài 4): phông Liberation Sans không có ✓ nên hiện ô vuông. Câu đúng ghi
  "correct (no mistake)". Cảnh `errors` vẽ ✓ ✗ bằng phông riêng nên không bị.
- **Chỗ trống liền hậu tố** (đợt 41, Unit 45 bài 2: `___-time`): đáp án "part" hiện thành "part -time". Đưa cả từ vào `answer`
  ("part-time"), chỗ trống đứng riêng.
- **Khung đỏ cắt ngang chữ** (đợt 41, Unit 45 phần A): sách in "She works for { a car company / an airline", khung theo dòng lấy từ
  mép trái nên đè lên "She works for". Khung chỉ lấy phần sau dấu ngoặc.
- **Tranh tự kiểm tra lộ đáp án** (đợt 41): tranh môn học (Unit 42), tranh nghề (Unit 44) và biểu tượng (Unit 46) in tên ngay dưới
  hình. Cảnh tự kiểm tra cắt bỏ dải tên (đo bằng `blobs.py`: dải thấp khoảng 10 điểm dưới hàng tranh), mỗi hàng một cảnh.
- **Sắp xếp câu chuyện** (đợt 41, Unit 42 bài 5): dùng cảnh `order` như Giai đoạn 0 (cột trái a–j, cột phải thứ tự đúng). Nhân vật
  trong bài tên Tom nên Tom nói rõ "this Tom isn't me".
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
- **Bảng rộng chia theo hàng** (đợt 43, Unit 58): bảng ba cột rộng cả trang (Word – Example – Meaning) cắt thành ba cảnh theo nhóm
  hàng, khung đỏ theo hàng; chữ bị giới hạn theo chiều ngang nên không cắt nhỏ hơn. Unit 58 một trang, bản đầu ước 6:32: thêm bài
  nghe kiểu phần 2 (hướng dẫn viên) và bài nói mẫu thứ hai — còn ước 7:58.
- **Unit khó ước dưới 10 phút** (đợt 43, Unit 59): bản đầu ước 9:22, dưới mức 10 phút của unit khó; thêm hỏi lịch sự (Can I have…?
  / Can you…?), bài nghe kiểu phần 1 (gọi ngân hàng báo mất thẻ, điền phiếu) và ba câu thảo luận — còn ước 11:17. Bài nối a–f thì
  đặt cột a–f của sách làm hình bên cạnh, chữ to hơn ghi a–f vào dòng phụ.
- **Đọc tọa độ trên lưới** (đợt 44, Unit 60): đọc nhầm số pixel trên ảnh lưới (Z = 2) thành điểm PDF, khung cắt hội thoại phần B
  dính sang cột Glossary bên phải; xem trước bằng `scenepick.py` mới thấy. Đổi pixel ra điểm: gốc + pixel / Z, rồi đo lại bằng
  `textlines.py` trong đúng cột.
- **Cột hẹp và cao** (đợt 44, Unit 61): cột một của bảng (rộng 173 điểm, cao 168 điểm) để chung một cảnh thì hình bị giới hạn theo
  chiều cao, chữ nhỏ; tách cảnh sao cho mỗi khung cắt cao khoảng nửa chiều rộng thì chữ to gần gấp đôi. Bản đầu ước 6:35 (một
  trang, ba bài) nên thêm tình huống mới và Part 1 mẫu — còn ước 7:31.
- **Tranh rộng cả trang** (đợt 44, Unit 62): tranh quầy thông tin du lịch phần B cắt đôi theo chiều dọc thì nửa phải vẫn cao hơn
  rộng, chữ trong bong bóng nhỏ; cắt theo chiều ngang thành hai cảnh rộng hết trang (mỗi cảnh cao khoảng một phần tư chiều rộng)
  thì chữ to và rõ. Bản đầu ước 8:40 (unit khó) nên thêm cảnh đặt câu hỏi, bài nói của Emma và phần thảo luận.
- **Hội thoại nhiều chỗ trống** (đợt 44, từ Unit 63): cảnh `blanks` chỉ nhận một `___` mỗi dòng; câu có ba, bốn chỗ trống tách
  thành 1a / 1b…, chỗ trống khác ghi "…" để không lộ đáp án của dòng khác; chín dòng một cảnh vẫn đọc rõ.
- **Nghe – viết sát ngưỡng 9 phút** (đợt 44, Unit 66): bản ước 9:20 dựng ra 9:02 (ngắn hơn ước tính, thường dài hơn 2–7 %), chỉ
  hơn ngưỡng 9 phút của test 2 giây; thêm hai từ và bốn câu giao tiếp (ước 10:01), dựng lại 9:41. Nên ước từ 9:30 trở lên.
- **Dài hơn ước lượng 6–8 %** (đợt 49, Unit 70): bài giảng ước 8:30, dựng thật 9:09 (+7,6 %); nghe – viết ước 9:40, dựng thật
  10:13 (+5,7 %). Unit thường nhắm ước dưới 9:15 để bản dựng dưới 10 phút; nghe – viết vẫn nhắm ước 9:20–9:40 (bản dựng 9:00–10:59
  đều qua test 9–11 phút và e2e).

### 5.7 Độ phủ video và chi tiết nhân vật

Module Basic English đủ 7/7 unit, tổng 51:11 (đợt 26, thêm hình ở đợt 30). Module People đủ 9/9 unit, tổng 1:22:54
(đợt 29). Module Everyday life đủ 7/7 unit, tổng 1:07:37 (đợt 37). Module Food and drink đủ 5/5 unit, tổng
48:22 (đợt 38). Module Getting around đủ 5/5 unit, tổng 48:26 (đợt 39). Module Places đủ 8/8 unit, tổng 1:17:38 (đợt 40). Module Study and work đủ 6/6 unit, tổng 1:03:57 (đợt 41). Module Hobbies and interests đủ 6/6 unit, tổng 1:06:52 (đợt 42). Module Holidays đủ 6/6 unit, tổng 1:01:25 (đợt 43). Module Social English đủ 10/10 unit, tổng 1:35:28 (đợt 44). Module Language đủ 11/11 unit, tổng 1:53:29 (đợt 49). Cả sách: 80 video bài giảng, 12:57:20, 515 cảnh có hình. Cột "Hình" là số cảnh có hình trong sách (mục 5.3a).

| Unit | Video | Dài | Chương | Hình | Bài trong sách | Nói 1 (Tom ↔ Emma) | Nói 2 (đến lượt bạn) | Thêm ngoài sách |
|---|---|---|---|---|---|---|---|---|
| 1 Numbers | `U01-numbers` | 7:26 | 12 | 2 | 1–3 | Những con số quanh bạn (8 cặp) | 5 câu | -teen / -ty, số lớn, số trong đời sống (điện thoại, giá, %) |
| 2 The time | `U02-time` | 7:14 | 11 | 2 | 1, 2, 4, Test yourself | Giờ giấc ở nước bạn (10) | 5 câu | buổi trong ngày, nearly / just after |
| 3 Days and dates | `U03-days-dates` | 7:14 | 12 | 2 | 2, 5, 6, 7 | Về bạn và đất nước bạn (9: Tết, 30/4, 2/9, sinh nhật) | 5 câu | đọc và viết ngày tháng kiểu Anh / Mỹ |
| 4 Countries and nationalities | `U04-countries` | 7:43 | 14 | 4 | 1–4 | Quê hương và ngôn ngữ (8) | 5 câu | the British / Italians, Britain và the UK, trọng âm -ese / -ian |
| 5 Classroom vocabulary | `U05-classroom` | 7:10 | 13 | 2 | 1–3 | IELTS Part 1 "Bags", "Pens and writing" (9) | 5 câu | a piece of paper, I've got, borrow / lend, đoán đồ vật "It's a thing you use to…" |
| 6 English language words | `U06-language-words` | 7:18 | 13 | 2 | 1, 2 (sửa lỗi Answer key) | Học ngữ pháp và từ (7) | 5 câu | động từ có quy tắc / bất quy tắc, chữ viết tắt trong từ điển, mẹo IELTS đoán loại từ cần điền |
| 7 Questions about language | `U07-questions-language` | 7:07 | 12 | 2 | 1, 2 | Hỏi về từ ngữ (8: exhausted, cà phê sữa đá, phở…) | 5 câu | I don't know / can't remember / not sure, tự đặt câu hỏi, chữ cái dễ nhầm, đánh vần tên |

Module People (đợt 29) — **unit khó** in đậm, video dài hơn vì có ôn tập và luyện nói chung (mục 5.1):

| Unit | Video | Dài | Chương | Hình | Bài trong sách | Nói 1 (Tom ↔ Emma) | Luyện nói chung / Nói 2 | Thêm ngoài sách |
|---|---|---|---|---|---|---|---|---|
| 8 Personal information | `U08-personal-info` | 7:15 | 12 | 2 | 1–3 | Thông tin về bạn (9) | đến lượt bạn (5 câu) | hội thoại lễ tân và Spotlight trong sách; What do you do? ≠ What are you doing?; đặt câu hỏi từ câu trả lời; mở đầu bài thi Nói IELTS |
| 9 Filling in a form | `U09-form` | 7:39 | 12 | 3 | 1, 2 (nói), Test yourself | Form và tên người Việt (10) | điền form thành tiếng (5) | phiếu mẫu trong sách (3 dải); chỉ dẫn trên form; ngày sinh kiểu Anh / Mỹ; nghe và điền form như Listening phần 1; mẹo IELTS điền form |
| **10 My family** | `U10-family` | 11:57 | 18 | 1 | 1, 2, 5, 6 | Gia đình (9) | Part 2 "a family member you spend a lot of time with" (Tom: chị Hoa, Emma: anh Jack); thảo luận (4) | sơ đồ gia đình Damon; một từ tiếng Anh ứng với nhiều cách gọi tiếng Việt; ôn tập: lỗi hay gặp, "ai là ai" |
| 11 Physical actions | `U11-actions` | 8:12 | 14 | 3 | 1, 2, 4, 5 | Đi bộ, đạp xe, leo núi, nhảy (11) | đến lượt bạn (5) | 24 tranh động từ trong sách; làm theo Emma; luyện nhanh quá khứ bất quy tắc; chuyện thứ Bảy của Tom |
| 12 Parts of the body | `U12-body` | 7:10 | 16 | 2 | 1–3 | Cơ thể và sức khỏe (9) | đến lượt bạn (5) | tranh mặt, miệng, cơ thể bên trái danh sách từ; chữ câm; my + bộ phận cơ thể; câu đố; cử chỉ; đi khám (headache, sore throat) |
| **13 Describing people** | `U13-describing-people` | 11:47 | 20 | 7 | 1, 2, 4, 5, 7, 10, 11 | Trông bạn thế nào? (9) | Part 2 "someone in your family who looks like you" (Tom và Emma: mẹ); thảo luận (3) | tranh chiều cao – cân nặng, bảng tóc – mắt, bảng tuổi, tranh X / Y; thứ tự tính từ tả tóc; dark brown eyes ≠ a black eye; ôn tập: lỗi hay gặp, "ai đây?" |
| **14 Character** | `U14-character` | 11:20 | 18 | 5 | 1–5 | Bạn là người thế nào? (9) | Part 2 "a person you know who is very kind" (Tom: ông, Emma: bà); thảo luận (3) | bảng tính từ, đoạn văn của Gemma, hai khung Spotlight; What's he like? ≠ What does he look like?; ôn tập: lỗi hay gặp, từ trái nghĩa |
| 15 Relationships | `U15-relationships` | 7:24 | 13 | 4 | 1–3, 4 (nói) | Bạn thân (9, kèm câu mẫu người Hungary) | đến lượt bạn (5) | lời kể về Max và của Sophie, hai khung Spotlight; Test yourself thành câu đố; advice không đếm được |
| **16 Feelings** | `U16-feelings` | 10:10 | 16 | 5 | 1, 2, 4, 5 | Cảm xúc của bạn (9) | Part 2 "a time when you felt very nervous" (Tom: ngày đầu đi làm thêm, Emma: buổi dạy đầu tiên ở Việt Nam); thảo luận (3) | bảng cảm giác cơ thể, 10 tranh cảm xúc, Spotlight "get + adjective"; ôn tập: lỗi (bored / boring, frightened of), đoán cảm xúc theo tình huống |

Chi tiết nhân vật mới trong các video này đều khớp file 06 mục 9.4.

Module Basic English (đợt 26):
- **Tom:**
  - số yêu thích 9 (sinh 9/3, áo bóng rổ số 9); không phải người dậy sớm;
  - căn hộ cách trường khoảng 1 km; lớp IELTS khoảng 25 người;
  - năm sau hy vọng đi trao đổi ở Úc;
  - đeo ba lô đi học (laptop, vở, hai bút, điện thoại, chai nước, sách IELTS);
  - nghe giảng thì gõ laptop, luyện viết IELTS bằng tay;
  - tra từ bằng app → chép vở → Anki, ôn mỗi tối;
  - ở nhà có bàn, ghế, laptop, bảng ghim kế hoạch học; lớp hồi phổ thông khoảng 40 học sinh, bảng đen;
  - thấy mạo từ khó nhất, có sách ngữ pháp kèm đáp án; từ yêu thích "delicious";
  - thích cà phê sữa đá; họ Trần.
- **Emma:**
  - sinh 15/9, thích tháng 12; quê khoảng 15.000 dân;
  - dậy lúc 6 giờ, học tiếng Việt trước bữa sáng; đến Việt Nam ngày 4/8/2023 (khớp "dạy ở TP. HCM đã ba năm");
  - nói tiếng Anh, Pháp, chút tiếng Việt;
  - năm nay có 2 học viên Hàn, 1 học viên Nhật;
  - trường có 12 giáo viên từ 5 nước: 2 người Anh, 1 người Scotland, còn lại người Ireland, Mỹ, Úc, Việt;
  - túi có bút viết bảng, bìa phiếu bài tập, laptop, sổ ghi từ tiếng Việt; ghi từ tiếng Việt bằng bút chì (hay sai dấu);
  - hồi đi học có từ điển tiếng Pháp bằng giấy; thầy dạy tiếng Pháp giao danh sách động từ mỗi tuần;
  - lớp hiện tại nhỏ, sáng, có màn hình lớn; thấy thanh điệu tiếng Việt khó; từ yêu thích "cosy".

Module People (đợt 29) — gia đình, ngoại hình, tính cách lần đầu được nói rõ:
- **Tom** (Trần Minh Tuấn):
  - 20 tuổi, sinh 9/3/2006, độc thân; tên tiếng Anh Tom vì ngắn và cùng chữ T với Tuấn; trên form: Surname TRAN,
    Forenames MINH TUAN; lần đầu điền form visa viết nhầm tên vào ô họ;
  - nhà 6 người: ông 78 tuổi (thầy Toán về hưu, làm vườn rau mỗi sáng, kiên nhẫn, trời mưa đau đầu gối); bố mẹ cưới năm
    1998; mẹ tên Hạnh, 50 tuổi, thấp (1m55), tóc đen ngắn hơi gợn sóng; chị Hoa 26 tuổi, y tá ở Hà Nội, gọi điện gần như
    mỗi tối, khuyên chuyện gia đình; em Bao 15 tuổi, mê bóng đá;
  - khoảng 1m75, tóc đen ngắn thẳng, mắt nâu sẫm, sáng nào cũng cạo râu; giống mẹ (mắt, nụ cười), chị Hoa cũng vậy; các dì
    bảo Tom gầy quá;
  - hơi trầm khi mới gặp, thân thiện khi đã quen, chăm chỉ, biết lắng nghe; bàn học gọn nhưng phòng bừa;
  - gãy cổ tay năm 12 tuổi (ngã xe đạp trên dốc ở Đà Lạt); ngồi laptop lâu thì đau lưng, đau cổ; trước kỳ thi không ăn
    sáng được, năm ngoái đau bụng vì căng thẳng; lo lắng thì gọi Khoa hoặc chị Hoa;
  - bóng rổ hai buổi một tuần; đã leo núi Langbiang; xe buýt đông thì đứng suốt; học từ mới thì đi quanh phòng đọc to;
  - ngày đầu làm thêm ở quán cà phê (tháng 9, khớp hồ sơ) làm rơi khay cà phê sữa đá, vỡ hai ly; tuần trước lại làm rơi
    khay đồ uống;
  - Khoa (khớp `U01-speaking-practice-4`): học y ở Hà Nội; cao trung bình, tóc đen ngắn, đeo kính, lúc nào cũng cười;
    vui tính, tốt bụng, chăm chỉ; quen 14 năm, ngồi cùng bàn từ lớp 1; gặp dịp Tết, nhắn tin gần như mỗi ngày; có chuyện
    là Tom gọi Khoa đầu tiên.
- **Emma** (Emma Louise Clarke):
  - 28 tuổi, sinh 15/9/1998, độc thân (bà hỏi chuyện này mỗi Giáng sinh); quê miền nam nước Anh; dùng Ms trên form;
  - nhà 4 người: bố mẹ 62 tuổi, sang năm nghỉ hưu, quen nhau ở đám cưới một người bạn năm 27 tuổi, bên nhau 35 năm; mẹ đeo
    kính, tóc nay đã bạc; anh Jack 30 tuổi, giống bố (cao, tóc sẫm, có râu), nhắn tin gần như mỗi ngày, gọi video hai tuần
    một lần; bà sống gần bố mẹ Emma, đan áo cho cả nhà, gửi thư sang Việt Nam;
  - cao trung bình (1m65), mảnh mai, tóc dài gợn sóng nâu sáng, mắt xanh, giống mẹ;
  - hòa đồng, khá thoải mái, ở nhà không gọn gàng; hồi thiếu niên rất nhút nhát, đi dạy giúp tự tin hơn;
  - gọi video cho mẹ mỗi Chủ nhật, nhớ nhà nhất dịp Giáng sinh; sợ nhện, hơi sợ giao thông, không đi xe máy ở TP. HCM (đi
    bộ hoặc gọi xe ôm qua ứng dụng); nhảy dở; năm 12 tuổi làm vỡ guitar của Jack; tháng trước trượt ngã trên đường ướt;
  - giận người đến muộn mà không nhắn, và xe máy chạy trên vỉa hè; sinh nhật năm ngoái học viên làm bánh có tên Emma bằng
    tiếng Việt; buổi dạy đầu tiên ở Việt Nam (lớp 20 người lớn) chào "Chào buổi sáng" sai thanh;
  - Lucy: hàng xóm, quen từ năm 5 tuổi, nay sống ở Bristol, gọi video mỗi tháng; cao, mảnh mai, tóc đỏ ngắn xoăn; rất hòa
    đồng, rất ngăn nắp.

Module Everyday life (đợt 37) — **unit khó** in đậm; mọi unit đủ bài tập trong sách (Answer key in lệch ở mục 3.3):

| Unit | Video | Dài | Chương | Hình | Bài trong sách | Nói 1 (Tom ↔ Emma) | Luyện nói chung / Nói 2 | Thêm ngoài sách |
|---|---|---|---|---|---|---|---|---|
| **17 My routine** | `U17-routine` | 13:22 | 20 | 6 | 1–9 (bài 3: Answer key in lệch) | Cuối tuần, thói quen (8) | Part 2 "your favourite day of the week" (Tom: thứ Bảy, Emma: Chủ nhật); thảo luận (3) | 10 tranh việc trong ngày, đoạn văn cuối tuần, bảng tìm cụm từ, thang tần suất; ôn tập: lỗi hay gặp |
| 18 Clothes | `U18-clothes` | 8:06 | 16 | 6 | 1–8 | Bài 7: bạn mặc gì (7) | Part 1 "Clothes" (5 câu) | tranh 12 món quần áo, bảng màu, tranh phụ kiện; wear / put on; mặc gì khi…; Nghe và viết |
| **19 Buying clothes** | `U19-buying-clothes` | 10:58 | 22 | 7 | 1–9 | Bài 9: mua sắm (6) | đóng vai mua đồ; Part 2 "the last time you bought some clothes" (Tom: sơ mi đen, Emma: giày đi bộ); thảo luận (3) | 12 tranh tả quần áo, bảng cỡ, too / very, hội thoại cửa hàng; câu hỏi thêm khi mua đồ; ôn tập: lỗi, too hay very |
| 20 Money | `U20-money` | 8:15 | 16 | 4 | 1–6 | Bài 6: tiền ở Việt Nam và ở Anh (7) | Part 1 "Money and shopping" (5 câu) | 7 tranh tiền, đoạn văn mua CD, Spotlight đọc giá, 7 quảng cáo; đọc giá đồng; nghe và viết giá; câu ở chợ; Nghe và viết |
| 21 The weather | `U21-weather` | 8:03 | 16 | 5 | 1–6 | Thời tiết quê bạn (7) | Part 1 "Weather and seasons" (5 câu) | bảng thời tiết, Spotlight a lot / a bit, ảnh bão, đoạn văn; nhiệt độ và dự báo; bài 6 về miền Nam; Nghe và viết |
| **22 Illness** | `U22-illness` | 11:06 | 18 | 4 | 1–5 (bài 1: câu 10 trùng câu 8) | Sức khỏe (6) | Part 2 "a time when you were ill" (Tom: cúm, Emma: ho mùa mưa); thảo luận (3) | 11 tranh triệu chứng, tranh lời khuyên, Glossary; Nghe và viết; ôn tập: lỗi, câu đố should; email xin nghỉ ốm |
| 23 At the chemist's | `U23-chemists` | 7:48 | 15 | 5 | 1–3 (bài 3 thành câu đố tranh) | Hiệu thuốc, tủ thuốc (5) | đóng vai ở hiệu thuốc (5 câu) | 7 tranh, hai hội thoại, Glossary và Spotlight; cần mua gì; đọc nhãn thuốc; hội thoại đau họng; Nghe và viết |

Module Everyday life (đợt 37) — sinh hoạt, mua sắm, tiền, thời tiết, sức khỏe:
- **Tom:**
  - dậy khoảng 6:30 ngày thường (U02), Chủ nhật sau 9 giờ; ăn sáng rồi mới thay đồ; đi bộ 15 phút đến trường, lớp đầu 7:30;
    ăn tối với hai bạn cùng phòng (chia nhau nấu), thứ Ba và thứ Năm ăn ở quán; ngủ khoảng 11:30, khoảng bảy tiếng; sáng thứ
    Bảy đi chợ với bạn cùng phòng, chiều chơi bóng rổ, tối xem phim khoa học viễn tưởng; Chủ nhật gọi bố mẹ ở Đà Lạt, ôn IELTS;
  - áo phông, quần bò, giày thể thao ("đồng phục sinh viên"); không đeo kính, kính râm mùa khô; luôn đeo đồng hồ (quà của
    bố); ở quán mặc sơ mi đen — mua ở chợ Bến Thành tháng 9, cỡ M, 150.000 đồng (cỡ L quá rộng); thích mua trực tuyến nhưng
    quần áo phải thử; ghi danh sách, không mua thứ không cần;
  - khoảng 700.000 đồng một tuần cho ăn uống; cước điện thoại khoảng 100.000 đồng một tháng; về Đà Lạt bằng xe khách (khoảng
    300.000 đồng, bảy tiếng); để dành tiền đi trao đổi ở Úc;
  - Đà Lạt mát quanh năm (15–25 độ), sáng sương mù, tháng 12 tối lạnh; thích tiếng mưa, ghét đi xe máy dưới mưa to;
  - cúm tháng 12 năm ngoái trước kỳ thi (sốt 39 độ, nằm ba ngày, bạn cùng phòng nấu cháo, chị Hoa dặn uống nhiều nước); email
    xin nghỉ gửi quản lý quán, Ms Linh; tuần trước đứt tay khi thái rau (đang học nấu ăn); hiệu thuốc ngay dưới căn hộ; tủ
    thuốc có băng dán, kem sát trùng, thuốc đau đầu.
- **Emma:**
  - dậy 6 giờ, học tiếng Việt nửa tiếng trước bữa sáng (U02); đi làm bằng xe ôm công nghệ (khoảng 20 phút); dạy khoảng 25
    giờ một tuần, thường xong 6 giờ chiều; học tiếng Việt tối thứ Hai và thứ Tư; ngủ khoảng 10:30; sáng thứ Bảy đi chợ rồi nấu
    món mới; Chủ nhật đi dạo, đọc truyện trinh thám, gọi cho mẹ;
  - chân váy dài, áo màu kem, xăng-đan; giày thể thao khi đi bộ đường dài; đội mũ mỗi ngày; hầu như không đeo đồng hồ; thích
    màu xanh lá; mua quần áo khoảng ba lần một năm, thường ở chợ; tháng trước mua giày đi bộ đường dài (cỡ 39, khoảng hai triệu
    đồng, thẻ ghi nợ) — ở Việt Nam khó tìm cỡ giày của Emma;
  - ở Anh vé tàu rất đắt, nước máy ở nhà hàng miễn phí; thích trà đá miễn phí ở quán nhỏ; quê ven biển lúc nào cũng có gió nhẹ,
    thời tiết hay đổi; thích ngày xuân nắng mà không nóng, thấy TP. HCM quá ẩm; ngày mưa ở nhà đọc sách, mùa mưa luôn có ô;
  - mùa mưa đầu tiên ở Việt Nam bị cảm và ho hai tuần, dược sĩ gần nhà giúp, từ đó luôn có trà gừng; ít uống thuốc; ở Anh khám
    GP, ở Việt Nam ra hiệu thuốc trước.

Module Food and drink (đợt 38) — **unit khó** in đậm; mọi unit đủ bài tập trong sách:

| Unit | Video | Dài | Chương | Hình | Bài trong sách | Nói 1 (Tom ↔ Emma) | Luyện nói chung / Nói 2 | Thêm ngoài sách |
|---|---|---|---|---|---|---|---|---|
| 24 Meat and fish | `U24-meat-fish` | 8:03 | 16 | 4 | 1–5 (bài 4 thành Nói 1) | Bài 4: Do you like …? (7) | Part 1 "Food" (5 câu) | bảng animal → meat, Spotlight pig, tranh cá và hải sản, tranh bài 3; a chicken / some chicken; câu đố con vật hay thịt; món Việt bằng tiếng Anh; tả một món ăn (Tom: phở bò); I don't eat meat; Nghe và viết |
| 25 Fruit and vegetables | `U25-fruit-vegetables` | 8:14 | 17 | 9 | 1–7 | Rau quả ở Đà Lạt, đi chợ (5) | Part 1 "Fruit" (5 câu) | hai hàng tranh trái cây, bảng vị, bốn hàng tranh rau, raw / frozen / cooked, Spotlight salad; sour ≠ bitter; trái cây Việt Nam; câu đố vị; Nghe và viết |
| **26 Buying food** | `U26-buying-food` | 11:35 | 21 | 9 | 1–8 | Đi chợ mua thực phẩm (5) | đóng vai ở chợ; Part 2 "a shop or market where you often buy food" (Tom: chợ nhỏ gần căn hộ, Emma: cửa hàng đồ nhập khẩu gần trường); thảo luận (3) | ba hàng tranh thực phẩm, đồ đựng và số lượng, Spotlight tin / can, hai hội thoại, Glossary, Spotlight how much / how many; ôn tập: lỗi hay gặp |
| 27 In a café | `U27-cafe` | 8:01 | 17 | 3 | 1–4 (bài 4 thành nghe tiếng Việt, nói tiếng Anh) | Cà phê, trà, quán (4) | Part 1 "Coffee and tea" (5 câu) | 12 tranh đồ uống và đồ ăn, hội thoại, Glossary và Spotlight; đồ uống quán Việt; cỡ ly và yêu cầu riêng; câu hay dùng ở quán; câu đố tình huống; đóng vai gọi đồ (Tom là phục vụ); Nghe và viết |
| **28 In a restaurant** | `U28-restaurant` | 12:30 | 22 | 10 | 1–9 (bài 3, 7: tự kiểm tra ở phần ôn tập) | Bài 6: chọn món (5) | đóng vai gọi món (Emma là phục vụ); Part 2 "a restaurant that you enjoyed going to" (Tom: lẩu bò ở Đà Lạt dịp Tết, Emma: hải sản ở Vũng Tàu); thảo luận (3) | tranh bàn ăn 12 đồ vật, cách nấu và thang steak, thực đơn (ba cảnh), hai hội thoại, Glossary, Spotlight another / some more; đặt bàn qua điện thoại; ôn tập: tự kiểm tra bàn ăn, lỗi hay gặp |

Module Food and drink (đợt 38) — món ăn, đi chợ, quán cà phê, nhà hàng:
- **Tom:**
  - thích thịt bò (bữa sáng yêu thích là phở bò), thích tôm, không thích mực; Đà Lạt trên núi, xa biển, nên hồi nhỏ ít ăn hải
    sản; mẹ nấu canh cá ngon nhất;
  - thích xoài và sinh tố bơ (bơ ở Đà Lạt rẻ); không thích mướp đắng, dù mẹ bảo tốt cho sức khỏe; ông trồng bắp cải, cà rốt, xà
    lách trong vườn;
  - sáng thứ Bảy đi chợ gần căn hộ với hai bạn cùng phòng (gạo, trứng, rau, thịt lợn, mì), mua bánh mì ở tiệm đầu ngõ; về Đà Lạt
    thì đi chợ với mẹ;
  - ở quán cà phê: món khách gọi nhiều nhất là cà phê sữa đá, cũng là món Tom thích nhất (ít đường); tối nào cũng có khách hỏi
    mật khẩu wifi;
  - mới ăn bít tết một lần, thích chín vừa; Tết năm nay cả nhà (ông, bố mẹ, chị Hoa từ Hà Nội về, em Bao) đi ăn lẩu bò ở một quán
    gần chợ Đà Lạt.
- **Emma:**
  - lớn lên ở thị trấn ven biển nên thích hải sản, nhất là cua và vẹm, và fish and chips; không thích vịt; cuối tuần thỉnh thoảng
    ăn sáng kiểu Anh (bacon, xúc xích);
  - thích dâu tây với kem (mùa hè ở Anh); đã thử sầu riêng một lần, không thích;
  - mua phô mai và bơ ở một cửa hàng nhỏ bán đồ nhập khẩu vì chợ không có; nhớ bánh mì kiểu Anh;
  - sáng uống cappuccino, chiều uống trà sữa kiểu Anh; đã thử cà phê trứng ở Hà Nội và rất thích; chiều thứ Bảy chấm bài ở một quán
    cà phê gần trường (yên hơn căn hộ);
  - hè năm ngoái đi Vũng Tàu với ba giáo viên cùng trường, ăn ở một quán hải sản cạnh biển — gợi nhớ quê.

Module Getting around (đợt 39) — **unit khó** in đậm; mọi unit đủ bài tập trong sách:

| Unit | Video | Dài | Chương | Hình | Bài trong sách | Nói 1 (Tom ↔ Emma) | Luyện nói chung / Nói 2 | Thêm ngoài sách |
|---|---|---|---|---|---|---|---|---|
| 29 Buses | `U29-buses` | 8:25 | 14 | 4 | 1–5 (bài 5: câu hỏi mới về bản đồ, đáp án hiện trên hình) | Bài 4: xe buýt gần nhà (6) | Part 1 "Public transport" (5 câu) | bản đồ tuyến 24 / 16, bảng hỏi – đáp, Glossary (near / outside) và Spotlight How long does it take?; đi lại ở Việt Nam (xe khách, xe giường nằm, xe ôm qua ứng dụng); Nghe và viết |
| **30 Trains** | `U30-trains` | 11:32 | 20 | 6 | 1–5 (bài 4: bảng giờ tàu hiện riêng) | Bài 5: chuyến tàu gần đây (5) | đóng vai mua vé; Part 2 "a journey that you remember" (Tom: tàu Đà Lạt – Trại Mát với ông, Emma: tàu ra Phan Thiết); thảo luận (3) | tranh ga tàu, hai Glossary, Spotlight last / book in advance, hội thoại mua vé; đường sắt Việt Nam, thông báo ở nhà ga; ôn tập: lỗi hay gặp |
| 31 Directions | `U31-directions` | 8:37 | 19 | 7 | 1–4 (bài 3: ba hội thoại, bản đồ nhỏ của sách) | Chỉ đường quanh nhà, trường (4) | đóng vai chỉ đường cho khách du lịch (5 câu) | câu hỏi đường, năm sơ đồ chỉ đường; giới từ chỉ vị trí (bài bản đồ IELTS Listening); câu khi bị lạc; chỉ đường ở thành phố Việt Nam; câu đố tình huống; Nghe và viết |
| **32 Roads and traffic** | `U32-roads-traffic` | 11:30 | 19 | 6 | 1–6 (bài 3: tự kiểm tra tranh ở phần ôn tập) | Bài 6: đường sá ở Việt Nam và ở Anh (5) | Part 2 "a place in your city where there is often a lot of traffic" (Tom: vòng xoay gần trường, Emma: đường trước trường); thảo luận (3) | tranh khu phố 12 mục (hai cảnh), hội thoại Beth – Marco, Glossary hai cảnh; giao thông ở Việt Nam; How far? / How long?; ôn tập: lỗi hay gặp, tự kiểm tra tranh |
| 33 Signs and notices | `U33-signs-notices` | 8:23 | 17 | 4 | 1–3 (bài 1: danh sách a–j của sách) | Biển báo quanh bạn (4) | biển báo trong đời sống (5 câu) | bảng 14 biển báo (ba cảnh); thêm biển báo; biển tiếng Việt → tiếng Anh; Where would you see it?; thông báo kiểu IELTS GT Reading, câu True / False; Nghe và viết |

Module Getting around (đợt 39) — xe buýt, tàu hỏa, chỉ đường, giao thông, biển báo:
- **Tom:**
  - trạm xe buýt ngay trước hiệu thuốc dưới căn hộ, tuyến 19 và 33, khoảng 15 phút một chuyến (xem giờ trên ứng dụng); về Đà Lạt
    thường đi xe khách đêm, ngủ suốt đường; trước Tết luôn đặt vé xe trước;
  - Đà Lạt không có tàu đi TP. HCM, chỉ có ga cổ và tàu du lịch đi Trại Mát; năm 10 tuổi đi tàu đó với ông (ghế gỗ, khoảng 30
    phút, ông mua cho một túi dâu tây); hè năm ngoái đi tàu ra Nha Trang với hai bạn cùng phòng (vé ngồi khoảng 300.000 đồng, đi
    thẳng khoảng tám tiếng);
  - từ căn hộ ra chợ: ra khỏi tòa nhà rẽ trái, rồi rẽ phải ở ngã rẽ đầu tiên, chợ sau trường đại học; ít hỏi đường, dùng bản đồ
    trên điện thoại; ở Đà Lạt khách du lịch hay hỏi Tom đường ra chợ; nhiều bạn sống trong hẻm;
  - thỉnh thoảng đi xe máy, ghét đi dưới mưa to; vòng xoay lớn gần trường đại học hay kẹt xe (5–7 giờ tối, khi mưa) — Tom đi sớm;
  - cửa bếp ở quán cà phê có biển Staff only; hồi nhỏ giẫm lên cỏ trong công viên ở Đà Lạt và bị nhắc "keep off the grass".
- **Emma:**
  - nhà bố mẹ ở Anh có trạm xe buýt cuối đường, đi vào trung tâm thị trấn bốn trạm, 5–10 phút; ở TP. HCM đi xe ôm công nghệ;
  - luôn đặt vé tàu trước vì được giảm giá; tháng Tư năm nay đi tàu một mình ra Phan Thiết (đặt qua ứng dụng, khoảng bốn tiếng),
    ngồi cạnh một gia đình Việt, tập nói tiếng Việt với bọn trẻ, đi qua nhiều trang trại thanh long; thích tuyến metro mới (nhanh,
    sạch);
  - quán cà phê gần trường ở góc đường, đối diện ngân hàng; luôn xem bản đồ trên điện thoại, thấy hẻm nhỏ ở TP. HCM dễ lẫn;
  - không đi xe máy, hơi sợ giao thông nên luôn qua đường ở vạch kẻ; đường trước trường đông vào giờ đưa đón học sinh và giờ cao
    điểm, giận xe máy chạy trên vỉa hè; cho rằng thành phố cần thêm xe buýt, metro;
  - biển tiếng Việt học đầu tiên: "lối ra", "giảm giá"; ngân hàng, bưu điện có biển xếp hàng; trường có biển nhắc tắt điện thoại
    trong lớp.

Module Places (đợt 40) — **unit khó** in đậm; mọi unit đủ bài tập trong sách (Answer key in lệch ở mục 3.3):

| Unit | Video | Dài | Chương | Hình | Bài trong sách | Nói 1 (Tom ↔ Emma) | Luyện nói chung / Nói 2 | Thêm ngoài sách |
|---|---|---|---|---|---|---|---|---|
| 34 My country | `U34-my-country` | 8:00 | 15 | 7 | 1–3 (bài 2: đáp án hiện trên bản đồ) | Bài 3: Việt Nam và nước Anh (5) | Part 1 "Your country" (5 câu) | bản đồ Brazil, đoạn văn, Glossary hai cảnh; famous for / popular with, high hay tall; Việt Nam bằng tiếng Anh, câu đố vị trí; Nghe và viết |
| **35 My town** | `U35-my-town` | 13:50 | 28 | 12 | 1–9 (bài 6: đoạn văn mẫu của Tom về TP. HCM) | Bài 9: TP. Hồ Chí Minh (6) | Part 2 "your hometown" (Tom: Đà Lạt, Emma: thị trấn ven biển nước Anh); thảo luận (3) | ba hàng tranh công trình, Spotlight place, bảng Facts và Opinions, Glossary ba cảnh; ôn tập: lỗi hay gặp |
| 36 The countryside | `U36-countryside` | 8:36 | 18 | 9 | 1–7 (bài 1 câu 2: Answer key in lệch) | Bài 3: quê bạn (5) | Part 1 "The countryside" (5 câu) | tranh trang trại 14 mục, đoạn Jack Robson, lời kể, Spotlight alone and lonely; nông thôn Việt Nam |
| 37 Shops | `U37-shops` | 8:29 | 17 | 6 | 1–6 (bài 6 thành Nói 1) | Bài 6: thói quen mua sắm (6) | Part 1 "Shopping" (5 câu) | bảng nơi mua sắm, Spotlight noun + shop, sáu lời nói về thói quen mua sắm, Glossary hai cảnh; mua sắm ở Việt Nam; Nghe và viết |
| **38 My home** | `U38-my-home` | 11:02 | 23 | 10 | 1–6 (bài 3: tự kiểm tra tranh ở phần ôn tập) | Bài 6: nhà của bạn (6) | Part 2 "a home you like" (Tom: nhà ở Đà Lạt, Emma: căn hộ tầng tám); thảo luận (3) | tranh tòa nhà (hai cảnh), sơ đồ nhà Bathford, quảng cáo, Glossary hai cảnh, Spotlight flat, house and home; nhà ở Việt Nam, thuê nhà; ôn tập: lỗi hay gặp |
| **39 The kitchen** | `U39-kitchen` | 10:52 | 23 | 6 | 1–6 (bài 3: tự kiểm tra tranh) | Bài 5: việc nhà ở nhà bạn (5) | Part 1 "Cooking" (5 câu); Part 2 "a time when you cooked a meal for other people" (Tom: canh cá của mẹ, Emma: bữa tối Giáng sinh); thảo luận (3) | tranh bếp 17 mục, 10 tranh việc nhà, Spotlight do + noun; do hay make, bếp Việt Nam; ôn tập: lỗi hay gặp |
| 40 Bedroom and bathroom | `U40-bedroom-bathroom` | 8:58 | 16 | 6 | 1–7 (bài 4: tự kiểm tra tranh) | Bài 7: thói quen của bạn (7) | Part 1 "Your room" (5 câu) | tờ giới thiệu, tranh phòng ngủ và phòng tắm 14 mục, bảng In the bathroom, Spotlight have + noun; sự cố trong phòng (thư GT Task 1) |
| 41 The living room | `U41-living-room` | 7:51 | 14 | 8 | 1–4 (bài 4: tự kiểm tra hai nửa tranh) | Bài 3: phòng khách của bạn (6) | bài nói mẫu của Tom; Part 1 "Your home" (5 câu) | tranh phòng khách 19 mục (hai nửa), ghi chú furniture; giới từ tả vị trí, phòng khách Việt Nam; tổng kết module |

Module Places (đợt 40) — đất nước, thành phố, nông thôn, cửa hàng, nhà, bếp, phòng ngủ, phòng tắm, phòng khách:
- **Tom:**
  - sinh ở Hà Nội, lớn lên ở Đà Lạt, muốn leo Fansipan một ngày nào đó (Unit 34); Đà Lạt có hồ, chợ, vườn hoa, chợ đêm, giờ đông
    khách du lịch hơn trước (Unit 35);
  - nhà ở Đà Lạt trên đồi, nhìn xuống thung lũng; quanh Đà Lạt trồng rau, hoa, dâu tây, cà phê, công ty của bố mua cà phê của nông
    dân; ông chăm vườn, rất khỏe so với tuổi; đôi khi Tom thấy cô đơn, nhớ nhà (Unit 36);
  - mua đồ dùng, mì gói ở cửa hàng tiện lợi dưới phố, hay đặt hàng qua ứng dụng (Unit 37);
  - căn hộ ở TP. HCM tầng ba, không có thang máy: ba phòng ngủ nhỏ, bếp nhỏ, phòng tắm, phòng khách rất nhỏ, chỗ để xe máy ở tầng
    trệt; nhà ở Đà Lạt hai tầng — tầng dưới bếp lớn, phòng khách, phòng của ông; tầng trên ba phòng ngủ, phòng tắm (Unit 38);
  - căn hộ không có lò nướng, máy rửa bát, nấu bằng bếp ga, máy giặt ở ban công; Tom đổ rác, ba người thay nhau rửa bát, không ai là
    quần áo; tháng trước nấu canh cá của mẹ cho hai bạn cùng phòng (Unit 39);
  - phòng riêng có giường đơn, bàn ghế, tủ quần áo nhỏ; phòng tắm có vòi sen, không có bồn tắm; gội đầu gần như mỗi ngày vì chơi bóng
    rổ, dùng lược, máy cạo râu điện (Unit 40);
  - phòng khách căn hộ có một cửa sổ nhỏ, sàn lát gạch, đèn và quạt trần; phòng khách nhà ở Đà Lạt có bộ bàn ghế gỗ, ảnh gia đình,
    tranh núi, buổi tối cả nhà uống trà, xem ti vi, ông luôn ngồi một ghế bành (Unit 41).
- **Emma:**
  - lớn lên ở thị trấn nhỏ ven biển miền nam nước Anh, khoảng 15.000 dân, có nhà thờ cổ, bến cảng nhỏ, bãi biển; mùa hè người Anh
    thích ra bờ biển miền tây nam (Unit 34, 35); thấy TP. HCM rất đa văn hóa, an toàn nhưng ồn (Unit 35);
  - đi Sa Pa hai năm trước; gần quê có nhiều trang trại, bố mẹ mua trứng, rau tươi ở đó; từ ban công chỉ thấy vài cây (Unit 36);
  - thấy siêu thị tiện, nhưng thích chợ vì thân thiện, được tập nói tiếng Việt (Unit 37);
  - căn hộ tầng tám có thang máy, chỗ để xe ở tầng hầm; ban đêm nhìn đèn thành phố (Unit 38);
  - có lò nướng nhỏ mua ở TP. HCM, không có máy rửa bát, máy giặt trong phòng tắm, tự làm mọi việc nhà; Giáng sinh năm ngoái nấu
    bữa tối kiểu Anh (gà quay, khoai tây nướng) cho ba giáo viên cùng trường (Unit 39);
  - phòng ngủ có giường đôi, bàn đầu giường, tủ ngăn kéo, tủ quần áo lớn; phòng tắm có bồn tắm kèm vòi sen, gương dài; ít dùng nước
    hoa, trang điểm nhẹ khi đi làm (Unit 40);
  - phòng khách có máy lạnh (nhà bố mẹ ở Anh có lò sưởi radiator), ảnh gia đình và bản đồ Việt Nam trên tường, sô-pha, bàn nước, giá
    sách — không đủ chỗ cho ghế bành (Unit 41).

Module Study and work (đợt 41) — **unit khó** in đậm; mọi unit đủ bài tập trong sách:

| Unit | Video | Dài | Chương | Hình | Bài trong sách | Nói 1 (Tom ↔ Emma) | Luyện nói chung / Nói 2 | Thêm ngoài sách |
|---|---|---|---|---|---|---|---|---|
| **42 My school** | `U42-school` | 14:24 | 30 | 16 | 1–10 (bài 4: ba hàng tranh không chữ; bài 5: cảnh order) | Bài 7: trường học ở Việt Nam (6); bài 10: chuyện học hành (6) | Part 2 "a subject you enjoyed at school" (Tom: Hóa, Emma: Anh văn); thảo luận (3) | tranh môn học (hai cảnh), Spotlight be good at, sơ đồ hệ thống giáo dục, Glossary ba cảnh, Spotlight at the age of, lời kể của Rafael (hai cảnh), Spotlight exam, bảng điểm; ôn tập: lỗi hay gặp |
| **43 University** | `U43-university` | 11:50 | 22 | 9 | 1–6 (bài 6: tự kiểm tra tranh 1–10) | Bài 3: đại học ở Việt Nam và ở Anh (5); Part 1 "your studies" (6) | Part 2 "a course you have taken or are taking" (Tom: môn Marketing, Emma: khóa đào tạo giáo viên); thảo luận (3) | lời kể của sinh viên (hai cảnh), Glossary hai cảnh, Spotlight How long does it last?, bảng ngành học – người (hai cảnh); họ từ -ist / -er / -ian, trọng âm; ôn tập: lỗi hay gặp |
| 44 Jobs | `U44-jobs` | 8:11 | 20 | 11 | 1–5 (bài 5: năm hàng tranh và cột Meaning) | Bài 4: người quen làm các nghề (6) | Part 1 "Work" (5 câu) | What do you do? và Spotlight a / an, 15 tranh nghề (ba cảnh), bảng self-employed … boss; thêm nghề hay gặp ở Việt Nam; Nghe và viết |
| **45 Describing a job** | `U45-describing-job` | 11:27 | 23 | 10 | 1–5 (bài 1: khung từ hiện trước) | Bài 3: công việc của bạn (6); việc phải làm (5) | Part 2 "a job you would like to do in the future" (Tom: marketing cà phê, Emma: trường ngoại ngữ riêng); thảo luận (3) | thông tin cơ bản (hai cảnh), Glossary A, tranh văn phòng 1–5, lời kể của Daniel và Eliane, Spotlight spend time doing, Glossary B hai cảnh; câu tả công việc kiểu IELTS; ôn tập: lỗi hay gặp |
| 46 Using a computer | `U46-computer` | 8:16 | 20 | 11 | 1–7 (bài 4: tranh 1–13; bài 7: biểu tượng) | Bài 3: máy tính của bạn (5) | Part 1 "Computers" (5 câu) | tranh máy tính 13 mục (hai cảnh), Spotlight keep, bảy biểu tượng, sáu câu dùng máy tính, Glossary hai cảnh; máy tính ngày nay, phím tắt |
| 47 Email and the internet | `U47-email-internet` | 9:49 | 20 | 8 | 1–6 (bài 6 thành Nói 2) | Bài 3: email của bạn (5); bài 6: internet và bạn (6) | Part 1 "The internet" (5 câu) | màn hình email (hai cảnh), lời Jan và Lucy, Glossary A, bảng câu hỏi về internet (hai cảnh), Glossary B hai cảnh; câu viết email (GT Task 1), internet ngày nay; Nghe và viết; tổng kết module |

Module Study and work (đợt 41) — trường học, đại học, nghề nghiệp, công việc, máy tính, email và internet:
- **Tom:**
  - ở trường: tiết học 45 phút, giỏi Hóa, khá Toán (ông kèm Toán mỗi tối), rất dở Lý, trường không học giáo dục tôn giáo; năm 18 tuổi
    thi quốc gia sáu môn (Toán, Văn, Anh, Lý, Hóa, Sinh), đỗ cả nhưng điểm Lý không cao (Unit 42); Part 2 "a subject you enjoyed at
    school": Hóa với thầy Nam (trẻ, thân thiện, giảng rõ, hay làm thí nghiệm);
  - đại học: năm hai ngành quản trị kinh doanh ở TP. HCM, khóa bốn năm, hai học kỳ mỗi năm, thi cuối kỳ, viết nhiều bài luận, hay học
    ở thư viện; học kỳ này học môn Marketing 15 tuần (thứ Hai, dự án nhóm); cần IELTS 5.5 để đi trao đổi ở Úc (Unit 43);
  - người quen: chị Hoa là y tá ở bệnh viện lớn ở Hà Nội, ông là thầy giáo Toán đã nghỉ hưu và chăm vườn, chú là phi công bay đi
    Singapore và Bangkok, bố làm cho công ty cà phê, mẹ tự làm chủ cửa hàng hoa; Tom không quen ai là lính (Unit 44);
  - làm thêm phục vụ ở quán cà phê nhỏ gần trường, 8 tiếng một tuần (6–10 giờ tối thứ Ba và thứ Năm), nhận đồ uống, pha cà phê, lau
    bàn, tối thứ Ba pha khoảng một trăm ly cà phê đá; Part 2 "a job you would like to do in the future": trưởng phòng marketing của
    một công ty cà phê quốc tế, mơ có thương hiệu cà phê Đà Lạt riêng (Unit 45);
  - chỉ có một máy tính xách tay cũ, để trong ba lô vì ngày nào cũng mang lên trường, in tài liệu ở thư viện trường (Unit 46);
  - ít gửi email (hai ba thư một tuần, cho thầy cô và công ty khi tìm việc), hay nhắn tin; mua quần áo, sách qua ứng dụng; không tải
    nhạc nữa mà nghe trực tuyến (Unit 47).
- **Emma:**
  - ở trường: giỏi Anh văn và Mỹ thuật, khá tiếng Pháp, rất dở Toán, không học tiếng Trung; 15 tuổi trượt một bài thi Toán, năm sau thi
    lại; 18 tuổi đỗ cả (A, A, B); Part 2: môn Anh văn với cô Green (tốt bụng nhưng nghiêm, cho đọc nhiều sách) — lý do Emma đi dạy
    (Unit 42);
  - có bằng BA Văn học Anh; làm văn phòng một năm rồi học khóa đào tạo giáo viên một tháng ở London (học 9–6 giờ mỗi ngày, dạy học viên
    thật), xong khóa thì có việc dạy đầu tiên; ba năm trước sang Việt Nam (Unit 43);
  - sếp là giám đốc trường (nữ), rất tốt bụng, giúp giáo viên mới (Unit 44);
  - dạy khoảng 25 giờ một tuần ở trường và trực tuyến: soạn bài (thường vào buổi tối), dạy, chấm bài, họp giáo viên mỗi tuần một lần;
    Part 2: muốn mở trường ngoại ngữ nhỏ ở quê ven biển, tầng trệt có quán cà phê (Unit 45);
  - có máy tính xách tay có webcam (dạy trực tuyến, gọi cho bố mẹ), lưu ảnh gia đình ở Anh và ảnh đi chơi ở Việt Nam (Unit 46);
  - nhận nhiều thư rác (vé máy bay rẻ, du lịch miễn phí), học viên gửi bài tập dạng tệp đính kèm, trả lời trong ngày trừ cuối tuần;
    internet băng thông rộng khá nhanh; hay vào YouTube và một trang tin của Anh; không vào phòng chat, nhắn tin với bạn bè (Unit 47).

Module Hobbies and interests (đợt 42, đưa lên `main` từng unit) — **unit khó** in đậm; mọi unit đủ bài tập trong sách:

| Unit | Video | Dài | Chương | Hình | Bài trong sách | Nói 1 (Tom ↔ Emma) | Luyện nói chung / Nói 2 | Thêm ngoài sách |
|---|---|---|---|---|---|---|---|---|
| **48 Likes and dislikes** | `U48-likes-dislikes` | 11:58 | 20 | 10 | 1–6 (bài 4: bảng ba cột, đáp án có hình bảng; bài 3, 6 thành Nói 1, Nói 2) | Bài 3: bạn có thích…? (8); bài 6: trả lời câu hỏi bài 5 (7) | Part 2 "something you enjoy doing in your free time" (Tom: nấu ăn, Emma: đi bộ đường dài); thảo luận (3) | thang Love it or hate it?, Spotlight like + -ing, hồ sơ của Mirko (hai cảnh), Glossary hai cảnh, Spotlight interesting / interested, bảng bài 4 (hai cảnh), khung từ bài 5; câu nói thích / không thích kiểu IELTS; ôn tập: lỗi hay gặp |
| **49 Sport** | `U49-sport` | 11:49 | 18 | 9 | 1–6 (bài 3, 5: câu hai chỗ trống tách a / b; bài 6: câu mẫu và trận bóng rổ của Tom) | Thể thao và bạn (6) | Part 2 "a sport you like" (Tom: bóng rổ, Emma: bơi); thảo luận (3) | bảng Games hai cảnh, ô chữ bài 1, kết quả bóng đá Ý, bảng xếp hạng, bài báo hai cột, Glossary hai cảnh, Spotlight động từ bất quy tắc; ôn tập: lỗi hay gặp (win / beat, lose to, nil) |
| **50 Free time** | `U50-free-time` | 12:13 | 16 | 16 | 1–6 (bài 4: tám cảnh nửa hàng tranh không chữ; bài 3, 6 thành Nói 1, Nói 2) | Bài 3: bạn làm gì lúc rảnh (6); bài 6: sở thích ở nước bạn (6) | Part 2 "a hobby you had as a child" (Tom: vẽ, Emma: sưu tầm vỏ sò); thảo luận (3) | bảng Common activities hai cảnh, bài đọc Favourite hobbies in Russia ba cảnh, Glossary ba cảnh; quy tắc go / play / do; ôn tập: lỗi hay gặp |
| 51 Music | `U51-music` | 7:52 | 15 | 9 | 1–6 (bài 5 câu 9 tách 9a / 9b; bài 6: hai hàng ảnh không chú thích) | Bài 3: ban nhạc bạn thích (6) | Part 1 "Music" (5 câu) | bài đọc Arctic Monkeys hai cảnh, Glossary hai cảnh, sáu ảnh nhạc cổ điển (hai cảnh), Spotlight by; các loại nhạc; Nghe và viết |
| **52 Films** | `U52-films` | 10:46 | 19 | 10 | 1–6 (bài 3: nhãn trên tranh; bài 4: hai hàng tranh không chữ; bài 6 thành Nói 2) | Phim và bạn (6); bài 6: bộ phim xem gần nhất (5) | Part 2 "a film you enjoyed" (Tom: Spirited Away, Emma: Knives Out); thảo luận (3) | bảy tranh loại phim (hai cảnh), Spotlight What kind of…?, áp phích và hội thoại What's on? (ba cảnh), Glossary hai cảnh; tính từ -ing / -ed, câu mua vé ở rạp (GT), câu tả phim kiểu IELTS; ôn tập: lỗi hay gặp |
| **53 The media** | `U53-media` | 12:14 | 17 | 13 | 1–6 (bài 1: nhãn S / D trên bảng; bài 3: cột Meaning; bài 5: câu hai chỗ trống tách a / b) | Bài 6: bảng hỏi về báo đài (6) | Part 2 "a TV programme you enjoy" (Tom: Planet Earth, Emma: Sherlock); thảo luận (3) | bảng Word – Example – Meaning hai cảnh, bảng bài 1, bảng hỏi bốn cảnh, Glossary ba cảnh, Spotlight watch / see / listen / hear; câu nói về tin tức kiểu IELTS; ôn tập: lỗi hay gặp; tổng kết module |

Module Hobbies and interests (đợt 42) — thích và không thích, thể thao, thời gian rảnh, âm nhạc, phim, báo đài:
- **Tom:**
  - không thích xem TV lắm (xem phim trên laptop), rất thích học tiếng Anh dù nghe khó, không thích mua quần áo lắm (chỉ mua thứ
    cần), không thích viết email (thích nhắn tin hơn), rất thích đi rạp xem phim khoa học viễn tưởng; thành phố yêu thích là Đà
    Lạt; không mê nhạc cổ điển (thích pop và vài ban nhạc Việt); hồi đi học thấy Sử chán nhưng khá thích phim lịch sử; Part 2: nấu
    ăn — hai năm trước chỉ biết nấu mì và trứng, nay nấu buổi tối hoặc cuối tuần, chia nhau nấu với hai bạn cùng phòng, gọi mẹ xin
    công thức, tháng trước nấu canh cá của mẹ, muốn học món Âu; bóng rổ chơi với bạn mới vui, đọc sách thì một mình (Unit 48);
  - chơi bóng rổ từ hồi cấp ba ở Đà Lạt, nay hai buổi một tuần với bạn ở trường, sân ngoài trời gần trường (mùa mưa vào nhà thi
    đấu), đôi khi đấu với trường khác; áo số 9 (số may mắn); thứ Bảy vừa rồi đội thắng trường y 62–58, Tom ghi 18 điểm; em Bao
    chiều nào tan học cũng đá bóng, muốn làm cầu thủ (Unit 49);
  - chơi game ngày mưa, đi xem phim, nấu ăn khá nhiều; muốn một lần đi trượt tuyết; không hứng thú cắm hoa (dù mẹ có cửa hàng
    hoa); ông sưu tầm tiền xu cũ (hàng trăm đồng); thích karaoke dù hát không hay; Part 2: hồi bé ở Đà Lạt vẽ nhà, hoa, rừng thông
    gần nhà, bên bàn bếp trong lúc ông chấm bài; ông mua hộp bút chì màu đầu tiên, treo tranh đẹp lên tường; giờ vẫn vẽ vào vở
    trong giờ học chán (Unit 50);
  - ban nhạc yêu thích là Coldplay (chị Hoa cũng thích), hay nghe Fix You trên xe buýt; nghe nhạc trực tuyến, có danh sách nhạc và
    tai nghe (Unit 51);
  - thích phim khoa học viễn tưởng và phim hài, không thích phim kinh dị; đi rạp khoảng tháng một lần (rạp gần trường chiếu nhiều
    phim Hàn, phim Mỹ); xem phim tiếng Anh có phụ đề tiếng Anh để luyện nghe; gần đây xem lại Interstellar ở nhà trên laptop; Part
    2: hồi khoảng 12 tuổi xem Spirited Away trên TV với chị Hoa, Tết vừa rồi xem lại cùng chị (Unit 52);
  - không mua báo, đọc tin trên ứng dụng điện thoại, xem phim và phim tài liệu trên laptop, không nghe đài, chỉ tin một phần tin
    trên mạng (kiểm tra ở hai ba trang); Part 2: Planet Earth (phim tài liệu thiên nhiên của BBC, David Attenborough kể chuyện),
    xem trên laptop vào cuối tuần, thích nhất phần về đại dương (Unit 53).
- **Emma:**
  - khá thích lái xe ở Anh nhưng không bao giờ lái ở TP. HCM; ghét dọn nhà; thích nói chuyện điện thoại (Chủ nhật nói với mẹ cả
    tiếng); thích cá hơn thịt (lớn lên ven biển, mê hải sản); không mê thể thao, không xem trên TV, nhưng thích bơi; Part 2: đi bộ
    đường dài khi có cuối tuần rảnh — ở Anh dọc biển gần quê, ở Việt Nam đồi gần Đà Lạt, đi với bạn ở trường hoặc một mình; bà mê
    đan len (Unit 48);
  - không mê môn đồng đội; hồi đi học chơi khúc côn cầu trên cỏ (không giỏi); anh Jack mê bóng bầu dục; bơi ở hồ bơi gần nhà sau
    giờ làm, hai ba lần một tuần, thường đi một mình; bơi tốt cho lưng sau ngày dạy dài (Unit 49);
  - nấu ăn và đi du lịch nhiều, thỉnh thoảng tập gym; không hứng thú câu cá; nghe Mozart khi chấm bài; học viên mê karaoke, quán
    cà phê, trò chơi điện tử; Part 2: hồi bé sưu tầm vỏ sò — cuối tuần đi dọc biển với ông, cất trong hộp to dưới gầm giường (hơn
    hai trăm cái), hộp vẫn ở nhà bố mẹ; bà giữ mọi bưu thiếp Emma gửi (Unit 50);
  - thích The Beatles vì bố mở album của họ mỗi Chủ nhật, thuộc hết bài; đã nghe hòa nhạc cổ điển một lần ở London (Unit 51);
  - ghét phim kinh dị, thích phim giật gân và trinh thám; luôn đọc sách trước rồi mới xem phim; thỉnh thoảng xem phim Việt có phụ
    đề tiếng Anh, tháng trước đi xem một phim hài Việt với học viên; học viên xem phim Mỹ để luyện tiếng Anh; Part 2: xem Knives
    Out ở rạp ở London với anh Jack trước khi sang Việt Nam, không đoán được kết (Unit 52);
  - sáng nào cũng đọc một trang tin của Anh, nghe BBC qua mạng khi làm bữa sáng, tin phần lớn tin tức; Part 2: phim truyền hình
    Sherlock, xem ở nhà tại Anh với anh Jack, nay thỉnh thoảng xem lại trên mạng (Unit 53).

Module Holidays (đợt 43, đưa lên `main` từng unit) — **unit khó** in đậm; mọi unit đủ bài tập trong sách:

| Unit | Video | Dài | Chương | Hình | Bài trong sách | Nói 1 (Tom ↔ Emma) | Luyện nói chung / Nói 2 | Thêm ngoài sách |
|---|---|---|---|---|---|---|---|---|
| 54 Arranging a holiday | `U54-arranging-holiday` | 8:12 | 15 | 6 | 1–3 (bài 3: nói lại tám cụm từ theo nghĩa tiếng Việt; phần tự viết danh sách thành Nói 1) | Bài 3: danh sách trước chuyến đi (6); đóng vai ở đại lý du lịch (5) | Part 1 "Travel and holidays" (5 câu) | danh sách việc cần làm trước khi đi nước ngoài, Spotlight might, Glossary bốn cảnh; might hay will, travel / trip / journey / holiday, đóng vai ở đại lý du lịch, lỗi hay gặp; Nghe và viết |
| **55 Booking a hotel room** | `U55-hotel-room` | 12:23 | 19 | 11 | 1–5 (bài 3: Tom và Emma trả lời các câu hỏi ở bài 2; bài 5: hội thoại 15 chỗ trống) | Bài 3: khách sạn đã ở (8) | Part 2 "a hotel you stayed in" (Tom, Emma, đến lượt bạn); thảo luận (3) | bài đánh giá khách sạn hai cảnh, hội thoại đặt phòng hai cảnh, Glossary bốn cảnh; câu hỏi khi gọi khách sạn, đóng vai gọi đặt phòng (mẫu, rồi người học làm khách), lỗi hay gặp |
| **56 At the airport** | `U56-airport` | 12:02 | 20 | 13 | 1–8 (bài 2, 8 Test yourself: tranh quầy làm thủ tục, sáu tranh cắt bỏ chú thích; bài 3, 4 kèm bảng giờ bay; bài 7: Tom và Emma trả lời) | Bài 7: đi máy bay (8); đóng vai ở quầy làm thủ tục (6) | Part 2 "a time when you travelled by plane" (Tom, Emma, đến lượt bạn) | đoạn văn Check-in hai cảnh, tranh quầy làm thủ tục hai nửa, bảng giờ bay, Glossary hai cảnh, tranh Take-off and landing hai cảnh; luggage / baggage, đóng vai ở quầy làm thủ tục (mẫu, rồi người học làm hành khách), lỗi hay gặp |
| 57 Beach holidays | `U57-beach-holiday` | 7:57 | 15 | 7 | 1–3 (bài 2: câu hai chỗ trống tách a / b; bài 3 Test yourself: tranh 1–4) | Kỳ nghỉ ở biển gần nhất (8) | Part 2 "a holiday by the sea that you enjoyed" (Emma: Vũng Tàu; đến lượt bạn) | đoạn văn hai cảnh, Glossary ba cảnh, tranh bãi biển hai cảnh (bài 3, tả tranh); quá khứ của động từ đi nghỉ, go for a walk ≠ go swimming, rent ≠ hire, lỗi hay gặp, thư cho bạn kiểu General Training |
| 58 Sightseeing holidays | `U58-sightseeing` | 8:11 | 13 | 4 | 1–3 (bài 2: câu hai chỗ trống tách a / b; bài 3 ABOUT YOU: Tom và Emma trả lời tám câu) | Bài 3: khi đến thành phố mới (8); đóng vai ở quầy thông tin du lịch (6) | Part 2 "a city or town you visited as a tourist" (Tom: Hội An, Emma: Hà Nội; đến lượt bạn) | bảng Word – Example – Meaning ba cảnh, Spotlight should; should để khuyên khách du lịch, đóng vai ở quầy thông tin du lịch, Nghe và viết (hướng dẫn viên tour xe đạp), lỗi hay gặp |
| **59 The bank and post office** | `U59-bank-post-office` | 12:40 | 21 | 9 | 1–6 (bài 1: nối 1–5 với a–f, khung a–f là hình trong sách; bài 4 kèm khung đáp án; bài 5: thêm một từ; bài 6 Test yourself: tám tranh cắt bỏ chú thích) | Bài 3: tiền ở nước bạn (8); đóng vai đổi tiền ở ngân hàng (6) | Part 1 "Money and post" (Tom, Emma, đến lượt bạn); Part 2 "a letter or card that you received" (Emma, đến lượt bạn); thảo luận (3) | bảng Questions – Answers – Meaning ba cảnh, tranh gửi thư và gửi bưu kiện hai cảnh; từ về tiền, hỏi lịch sự, đóng vai đổi tiền, Nghe và viết (gọi ngân hàng báo mất thẻ), đến lượt người học ở bưu điện, lỗi hay gặp; tổng kết module |

Module Holidays (đợt 43) — chuẩn bị đi nghỉ, khách sạn, sân bay, nghỉ biển, tham quan, ngân hàng và bưu điện:
- **Tom:**
  - nếu đạt IELTS 5.5, năm sau có thể sang Úc theo chương trình trao đổi: phải xin visa du học, đặt vé máy bay, có thể ở với một
    gia đình người Úc; chưa từng ra nước ngoài, chưa có va li (chị Hoa có thể cho mượn) (Unit 54);
  - chuyến Nha Trang hè năm ngoái: ba bạn ở một khách sạn nhỏ ba đêm, chung một phòng ba giường, có wifi miễn phí nhưng không có
    minibar, nhân viên chỉ các quán hải sản ngon; lần sau muốn phòng nhìn ra biển (Unit 55);
  - đi máy bay mỗi năm một lần (về Đà Lạt dịp Tết), thường đi xe khách cho rẻ; thích ghế cạnh cửa sổ, hành lý xách tay chỉ một ba
    lô; chuyến bay đầu tiên (Đà Lạt – TP. Hồ Chí Minh, hai năm trước): bố giúp mang hành lý, bay khoảng năm mươi phút, hơi sợ
    nhưng chú phi công bảo đi máy bay rất an toàn (Unit 56);
  - ở Nha Trang sáng nào ba bạn cũng bơi, chiều nằm trên bãi biển, tối đi dạo; ngày đầu không bôi kem chống nắng nên bị cháy đỏ
    (Unit 57);
  - đến thành phố mới thì đi bộ quanh phố cổ, xem bản đồ trên điện thoại, đọc về các nơi trên mạng thay vì mua sách hướng dẫn,
    chụp nhiều ảnh món ăn; hè năm ngoái từ Đà Nẵng đi một ngày ra Hội An với gia đình: tour có hướng dẫn viên ở phố cổ, một ngôi
    nhà cổ, chợ đêm, đèn lồng trên sông, lạc một lần (Unit 58);
  - chưa đổi tiền bao giờ, sang Úc sẽ cần đô la; trường có cây ATM; thường trả tiền bằng điện thoại (quét mã QR), ra chợ trả tiền
    mặt; ông nội vẫn thích tiền mặt (Unit 59).
- **Emma:**
  - về Anh dịp Giáng sinh năm nay, đặt vé sớm vì tháng 12 vé đắt; không cần visa vào Anh nhưng phải kiểm tra visa Việt Nam trước
    khi quay lại; mang quần áo ấm và cà phê Đà Lạt làm quà cho bố (Unit 54);
  - tháng Tư ở một khách sạn nhỏ cạnh biển ở Mũi Né hai đêm (đặt qua ứng dụng hôm trước): phòng đôi có phòng tắm riêng và điều
    hòa, giá gồm bữa sáng, ăn sáng cùng hai cô người Úc (Unit 55);
  - đi máy bay hai ba lần một năm (về Anh dịp Giáng sinh, thỉnh thoảng đi Đà Nẵng, Hà Nội), thích ghế cạnh lối đi, chuyến bay bị
    hoãn thì đọc truyện trinh thám; ba năm trước bay từ London sang TP. Hồ Chí Minh khoảng mười ba tiếng, hai va li nặng phải trả
    thêm tiền, vừa háo hức vừa buồn vì xa gia đình (Unit 56);
  - ở Mũi Né đọc sách trên bãi biển, sáng nào cũng bơi, tối ăn hải sản — nhớ thị trấn quê; viết thư cho bạn thân Lucy, hẹn gặp dịp
    Giáng sinh; cuối tuần ở Vũng Tàu hè năm ngoái với ba giáo viên: đi xe buýt khoảng hai tiếng, thuê một căn hộ nhỏ gần biển
    (Unit 57);
  - thích bảo tàng và phòng tranh, thích dạo chợ hơn cửa hàng lớn, thỉnh thoảng lạc đường, thích tour đi bộ; mùa xuân năm ngoái đi
    Hà Nội một mình một kỳ nghỉ cuối tuần dài: tour đi bộ phố cổ, Văn Miếu, phòng tranh, cà phê trứng, lạc trong các phố nhỏ (Unit
    58);
  - thường rút tiền ở cây ATM ở sân bay; tháng trước gửi thiệp sinh nhật cho bà ở Anh — bà thích nhận thư thật, giữ mọi lá thư của
    Emma trong một cái hộp; năm ngoái bà gửi thiệp sinh nhật sang, viết về ông (người dạy Emma bơi năm 10 tuổi), Emma để thiệp
    trên bàn (Unit 59).

Module Social English (đợt 44, đưa lên `main` từng unit) — **unit khó** in đậm; mọi unit đủ bài tập trong sách:

| Unit | Video | Dài | Chương | Hình | Bài trong sách | Nói 1 (Tom ↔ Emma) | Luyện nói chung / Nói 2 | Thêm ngoài sách |
|---|---|---|---|---|---|---|---|---|
| **60 Meeting people** | `U60-meeting-people` | 11:10 | 20 | 7 | 1–5 (bài 2, 4: hội thoại, mỗi chỗ trống một dòng; bài 5 Test yourself: che bảng, trả lời cả hai cột) | Chào hỏi ở Việt Nam và ở Anh (5); đóng vai gặp bạn (4) | Phút đầu bài thi Nói và Part 1 "Meeting people" (Tom, đến lượt bạn); Part 2 "a time when you met someone for the first time" (Tom, Emma, đến lượt bạn) | hai tranh và hội thoại phần A, Glossary và Spotlight Introductions, hội thoại Tess – Matt hai cảnh, Glossary B, Spotlight See you…, bảng phần C (khung theo cột); meet hay see, lỗi hay gặp |
| 61 Special greetings | `U61-special-greetings` | 7:33 | 14 | 8 | 1–3 (bài 1: cột a–j là hình trong sách; bài 3 Test yourself: cột một của bảng, ba cảnh) | Tết, sinh nhật, Giáng sinh (4); nói gì trong tình huống mới (4) | Part 1 "Celebrations" (Tom trả lời mẫu, đến lượt bạn) | bảng lời chúc ba cảnh, Spotlight cheers; lời chúc khi viết thiệp, đến lượt bạn đáp lời chúc, lỗi hay gặp |
| **62 Asking for information** | `U62-asking-information` | 10:41 | 19 | 6 | 1–6 (bài 2: đáp án là số câu hỏi ở bài 1; bài 6 ABOUT YOUR TOWN: Tom trả lời) | Đặt câu hỏi từ thông tin cần biết (5); Tom hỏi Emma để làm quen (5), rồi đến lượt bạn | Part 2 "a place in your city that you would recommend to visitors" (Tom: Bưu điện Thành phố và Đường sách, Emma: Bảo tàng Mỹ thuật, đến lượt bạn); ba câu thảo luận kiểu Part 3 | hội thoại phần A hai cảnh, Glossary và Spotlight whose / belong to, tranh quầy thông tin du lịch hai cảnh, Spotlight which or what?; từ để hỏi và loại câu trả lời (đoán trước đáp án bài nghe), lỗi hay gặp |
| **63 Asking for things** | `U63-asking-for-things` | 12:37 | 22 | 8 | 1–5 (bài 1: mỗi chỗ trống một dòng, chỗ trống khác ghi …; bài 3: từ in đậm ghi trong ngoặc; bài 5 Test yourself: năm dòng trống) | Tình huống: nhờ hay xin phép (5); đóng vai trong lớp, Tom hỏi Emma (4), rồi đến lượt bạn | Part 1 "Borrowing and lending" (Tom, đến lượt bạn); Part 2 "a time when you borrowed something from someone" (Tom: máy tính của Khoa, Emma: áo mưa của bà chủ cửa hàng, đến lượt bạn) | bảng Requests and responses hai cảnh, Glossary bring / take và năm định nghĩa, Spotlight Being polite, tranh thư viện sáu cặp bong bóng, Glossary B, Spotlight lend and borrow; bảng nhờ / xin phép, câu nhờ giám khảo nhắc lại, lỗi hay gặp |
| 64 Invitations | `U64-invitations` | 7:45 | 16 | 5 | 1–2 (bài 1: từ còn thiếu ghi ở cuối câu; bài 2: mỗi lời mời / câu trả lời một dòng, chữ gợi ý của sách giữ nguyên) | Đóng vai: Tom mời Emma, Emma mời Tom (4); lời mời ở Việt Nam và ở Anh (3) | Part 1 "Going out" (Tom, đến lượt bạn) | bảng Inviting – Saying yes – Saying no hai cảnh, Spotlight Would you like to… or Do you want to…?, Glossary hai cảnh; nhận lời, từ chối và hỏi thêm chi tiết, thư mời kiểu Writing Task 1, đến lượt bạn, lỗi hay gặp |
| 65 Suggestions | `U65-suggestions` | 7:14 | 16 | 4 | 1–3 (bài 1: nhãn a–g theo thứ tự in, đáp án là số thứ tự, rồi đọc lại hội thoại trên hình trong sách; bài 3: mỗi lượt lời một dòng) | Đóng vai lên kế hoạch chuyến đi của lớp (4); vấn đề và gợi ý (4) | Part 1 "Weekends" và gợi ý trong Part 3 (Tom, đến lượt bạn) | sơ đồ hỏi – gợi ý – đồng ý / từ chối hai cảnh, Glossary và Spotlight Saying no, hội thoại bài 1; ngữ pháp của lời gợi ý, đến lượt bạn, lỗi hay gặp |
| **66 Offers** | `U66-offers` | 11:12 | 22 | 6 | 1–6 (bài 1: mỗi câu một dòng; bài 3, 6: mỗi chỗ trống một dòng, chỗ trống khác ghi …; bài 4: cột a–g là hình trong sách bên trái) | Mời ở Việt Nam và ở Anh (4); đóng vai ở bữa tối sinh nhật của Tom (5), rồi đến lượt bạn | Part 1 "Helping people" (Tom, đến lượt bạn); Part 2 "a time when you helped someone" (Tom: du khách ở bến xe, Emma: học viên luyện nói, đến lượt bạn); hai câu thảo luận kiểu Part 3 | hai tranh và chữ phần A, Spotlight Saying thank you, bốn tranh phần B, Spotlight let me + verb, cột a–g bài 4; bảng mẫu câu, lỗi hay gặp |
| 67 Saying sorry | `U67-saying-sorry` | 7:38 | 15 | 6 | 1–3 (bài 2: mỗi chỗ trống một dòng, hai cảnh; bài 3 Test yourself: cột trái của bảng, Tom đọc lời xin lỗi, Emma đáp) | Xin lỗi ở Việt Nam và ở Anh (3); đóng vai trong lớp (4), rồi đến lượt bạn | Part 1 "Being on time" (Tom, đến lượt bạn) | tranh hai bong bóng, bảng Saying sorry – Responses, Glossary hai cảnh, Spotlight (I'm) sorry; ngữ pháp và ba nghĩa của sorry, lỗi hay gặp |
| 68 Opinions | `U68-opinions` | 7:27 | 15 | 3 | 1–3 (bài 2: mỗi chỗ trống một dòng; bài 3 ABOUT YOU: Tom nêu ý kiến về năm câu, rồi đến lượt bạn) | Đóng vai bàn về một bộ phim (4); Tom và Emma hỏi ý kiến nhau (2) | Part 3 "Cities and transport" (Tom: ý kiến + lý do + ví dụ, đến lượt bạn) | mười hai bong bóng, Glossary hai cảnh; ngữ pháp của ý kiến, câu nêu ý kiến cho Writing Task 2 và Part 3, lỗi hay gặp |
| **69 Using the phone** | `U69-using-the-phone` | 12:10 | 21 | 8 | 1–5 (bài 2: chữ cái gợi ý của sách giữ nguyên; bài 3 ABOUT YOU: Tom trả lời, rồi đến lượt bạn; bài 4: hai câu trả lời ghi trong ngoặc; bài 5: chỗ trống (1)–(11), hai cảnh) | Điện thoại ở Việt Nam và ở Anh (3); đóng vai gọi điện tìm Khoa (đến lượt bạn) | Part 2 "an important phone call" (Tom: cuộc gọi báo đỗ đại học, Emma: phỏng vấn xin việc qua điện thoại, đến lượt bạn) | bảng Phone numbers – Phone verbs – Phone problems ba cảnh, Spotlight Saying phone numbers, hai hội thoại phần B, Glossary hai cảnh; Nghe và viết kiểu bài nghe phần 1 (ghi lời nhắn), các bước một cuộc gọi, lỗi hay gặp; tổng kết module |

Module Social English (đợt 44) — chào hỏi, chúc mừng, hỏi thông tin, nhờ và xin phép, mời, gợi ý, đề nghị giúp, xin lỗi, nêu ý kiến, gọi điện:
- **Tom:**
  - chào bạn bè bằng hi hay chào, đôi khi hỏi "ăn cơm chưa?"; ít bắt tay với bạn; Part 2: ngày đầu ở TP. Hồ Chí Minh (tháng 8, hai
    năm trước) gặp hai bạn cùng phòng đang nấu cơm, được mời ăn cùng, nay nấu ăn chung và đi chợ sáng thứ Bảy (Unit 60);
  - Tết vừa rồi lần đầu lì xì cho em Bao vì đã đi làm thêm; sinh nhật thì nấu một bữa lớn với hai bạn cùng phòng, gia đình gọi từ
    Đà Lạt (Unit 61);
  - giới thiệu Bưu điện Thành phố và Đường sách bên cạnh (khoảng hai mươi phút đi xe buýt), quán phở gần căn hộ (Unit 62);
  - năm ngoái, một tuần trước kỳ thi cuối năm, máy tính hỏng, mượn máy của Khoa bốn ngày, trả kèm một hộp dâu tây Đà Lạt (Unit
    63);
  - mời Emma ăn tối sinh nhật ở căn hộ tối thứ Bảy lúc bảy giờ (hai bạn cùng phòng cùng nấu); tối thứ Sáu làm ở quán cà phê nên từ
    chối tiệc cuối khóa; tháng trước mời bạn cùng lớp đến ăn tối (Unit 64);
  - gợi ý Cần Giờ cho chuyến đi của lớp, rồi cả lớp đi thuyền trên sông Sài Gòn và ăn trưa ở nhà hàng ven sông; thứ Bảy dậy muộn,
    chiều đi cà phê với bạn; nhóm bạn hay để Khoa quyết định (Unit 65);
  - ở bữa tối sinh nhật, bạn cùng phòng làm chả giò, Tom gọi taxi cho Emma; Tết ông nội mời khách một ly rượu; tháng trước giúp
    một du khách Đức mang va li ở bến xe khi về Đà Lạt (Unit 66);
  - đến lớp muộn vì kẹt xe, quên bài tập về nhà; thường đúng giờ, muộn thì nhắn tin xin lỗi; tuần trước làm vỡ cốc của bạn cùng
    phòng (Unit 67);
  - thích phim khoa học viễn tưởng mới; thích bóng rổ hơn bóng đá; xe buýt giờ cao điểm vào trung tâm mất bốn mươi phút, mong thêm
    tuyến metro; món Anh duy nhất từng ăn là cá rán khoai tây chiên (Unit 68);
  - ít gọi điện, nhắn tin qua ứng dụng, gọi bố mẹ ở Đà Lạt tối Chủ nhật; Part 2: hai năm trước, tháng Bảy, ở nhà ở Đà Lạt nhận
    cuộc gọi báo đỗ ngành kinh doanh (Unit 69).
- **Emma:**
  - ở Anh bạn bè chào nhau hi, hiya, bạn thân hay ôm; Part 2: ngày đầu ở trường ba năm trước, giám đốc trường đón ở cửa, giới
    thiệu ở phòng giáo viên (12 giáo viên từ 5 nước), một người mời cà phê; nay vài người là bạn thân nhất của Emma ở Việt Nam
    (Unit 60);
  - nhà gửi thiệp Giáng sinh, Giáng sinh nào bà cũng đan cho mỗi người một áo len; sinh nhật năm ngoái học viên làm bánh có tên
    Emma bằng tiếng Việt (khớp hồ sơ) và cả lớp hát mừng sinh nhật (Unit 61);
  - tự quyết định sang Việt Nam vì muốn dạy ở châu Á, mỗi năm về Anh một lần dịp Giáng sinh; giới thiệu Bảo tàng Mỹ thuật (đi bộ
    khoảng mười lăm phút từ căn hộ), thường dùng ứng dụng bản đồ (Unit 62);
  - tháng đầu ở TP. Hồ Chí Minh, mùa mưa, mượn áo mưa của bà chủ một cửa hàng nhỏ, hôm sau trả kèm sô-cô-la từ Anh; giờ tuần nào
    cũng mua trái cây ở đó (Unit 63);
  - nhận lời và hỏi mang gì theo; ở Anh khách thường mang hoa hoặc một hộp sô-cô-la (Unit 64);
  - ngại Cần Giờ vì xa; một người em họ sang TP. Hồ Chí Minh một ngày (Unit 65);
  - ở bữa tối sinh nhật xin nước cam, đề nghị rửa bát; kèm học viên Lan luyện nói hai tuần trước kỳ thi IELTS, Lan đạt điểm cần và
    tặng hoa (Unit 66);
  - ở Anh người ta nói sorry cả khi người khác va vào mình (Unit 67);
  - thấy phim hơi dài, kết buồn, thích phần một hơn; thấy TP. Hồ Chí Minh sôi động, đồ ăn tuyệt nhưng không thích kẹt xe (Unit
    68);
  - bà ở Anh vẫn gọi cho Emma mỗi Chủ nhật; Part 2: ba năm trước phỏng vấn xin việc qua điện thoại với trường ở TP. Hồ Chí Minh,
    đường truyền kém phải nhờ nhắc lại, một tuần sau trường gọi lại nhận (Unit 69).

Module Language (đợt 49, đưa lên `main` từng unit) — **unit khó** in đậm; mọi unit đủ bài tập trong sách:

| Unit | Video | Dài | Chương | Hình | Bài trong sách | Nói 1 (Tom ↔ Emma) | Nói 2 / Luyện nói chung | Thêm ngoài sách |
|---|---|---|---|---|---|---|---|---|
| 70 Common adjectives | `U70-common-adjectives` | 9:09 | 15 | 10 | 1–5 (bài 1: T / F; bài 3 Test yourself: tám tranh phần A, nhãn hiện khi Tom trả lời; bài 5 có câu hai đáp án) | Học từ mới thế nào (5) | 5 câu về lớp học tiếng Anh của bạn | hai hàng tranh phần A, Spotlight Position of adjectives, tám bong bóng phần B (bốn cảnh), Glossary hai cảnh; tạo từ trái nghĩa un- / im- / -less, Nghe và viết (đánh vần necessary, unusual) |
| **71 Common adverbs** | `U71-common-adverbs` | 12:04 | 19 | 6 | 1–5 (bài 1: viết lại cả câu, sách in nhầm São Paolo; bài 4 có câu cả hai đáp án đều đúng; bài 5 đáp án gợi ý, Tom nói thêm cách khác) | Trạng từ khi nói (5) | 5 câu dùng trạng từ; ôn tập: 6 lỗi hay gặp (very delicious, a bit good, I very like…); Part 2 "a day when you were extremely busy" (bài mẫu của Tom và Emma) | bảng phần A hai cảnh (khung theo hàng), thang mức độ (khung theo từ), bảng phần B hai cảnh, Spotlight Gradable and ungradable adjectives; vị trí của only / even / still, Nghe và viết (đánh vần especially, extremely) |
| **72 Irregular verbs** | `U72-irregular-verbs` | 11:50 | 20 | 5 | 1–9 (bài 4 và 9 Test yourself: che bảng, nói dạng quá khứ / phân từ; bài 3 có câu hai chỗ trống; bài 8 ABOUT YOU là Nói 1) | Bài 8: Have you ever…? (8 câu, Tom và Emma) | 5 câu Have you ever…?; ôn tập: 6 lỗi hay gặp (buyed, has went, teached, Have you ever drove…?, Yes, I ever have, have wrote); Part 2 "a journey you remember well" (bài mẫu của Tom và Emma) | bảng A và bảng B (khung theo cột), chuỗi chữ bài 2 (khung theo từ), khung động từ bài 5 (nhãn là đáp án), Spotlight ever; nhóm dễ nhớ (put – put – put, i – a – u, -ought / -aught, d → t, -n / -en), Nghe và viết |
| **73 Phrasal verbs** | `U73-phrasal-verbs` | 10:42 | 19 | 5 | 1–6 (bài 3 Test yourself: nghĩa ở bảng A, nói cụm động từ; bài 6 ABOUT YOU là Nói 1) | Bài 6: năm câu về thói quen, gia đình (Tom và Emma) | 5 câu dùng cụm động từ; ôn tập: 6 lỗi hay gặp (Take off it, Can I try on them?, I'll look up it, I grew in…); Part 2 "a person you get on well with" (bài mẫu của Tom và Emma) | bốn tranh phần A, bảng A (khung theo hàng), Spotlight Phrasal verbs, bảng B, ba tranh và quy tắc đại từ phần B; ghi nhớ vị trí tân ngữ, go out for a meal / a drink (Word list), Nghe và viết |
| 74 Prepositions of time | `U74-prepositions-of-time` | 8:28 | 14 | 4 | 1–3 (bài 1: gạch cụm sai; bài 3 ABOUT YOU là Nói 1 và Nói 2) | Bài 3: mười câu When do you …? / When was the last time …? (Tom và Emma) | IELTS Part 1 về giờ giấc, ngày lễ (4 câu); đến lượt bạn (5 câu) | bảng at / on / in (ba cảnh, khung theo ô), Spotlight at (at the weekend, at night, at Christmas); không giới từ trước this / next / last / every; on Friday evening nhưng in the evening; đọc ngày tháng (on the sixth of May); 6 lỗi hay gặp; Nghe và viết |
| **75 Time words and phrases** | `U75-time-words` | 11:24 | 21 | 8 | 1–6 (bài 3: nay là thứ Tư 17/4, đáp án trên cuốn lịch; bài 6: dịch từ in đậm sang tiếng Việt) | for, since, ago (5) | 5 câu dùng từ chỉ thời gian; ôn tập: 6 lỗi hay gặp (before two days, in the next week, since five years…); Part 2 "a plan you have for the near future" (bài mẫu của Tom và Emma) | cuốn lịch phần A (ba cảnh, nhãn là cụm thời gian / đáp án), Glossary, bảng B (tranh before / after, ba hàng giữa, for / since), Spotlight for and since; Nghe và viết |
| **76 Prepositions of place and movement** | `U76-prepositions-of-place` | 10:48 | 21 | 9 | 1–10 (bài 3 ABOUT YOU là Nói 1; bài 6 ABOUT YOU: người học tự nói; bài 7 và 10 Test yourself: nhìn tranh, nhãn hiện khi Tom trả lời; bài 4, 5 có tranh phố bên cạnh câu) | Bài 3: in, on, at (6 câu, Tom và Emma) | chỉ đường từ căn hộ của Tom ra chợ (khớp Unit 31), rồi đến lượt bạn; ôn tập: 6 lỗi hay gặp (at Ho Chi Minh City, in the bus stop, in the third floor…); Part 2 "the place where you live" (bài mẫu của Tom và Emma) | phần A hai cảnh (khung theo ô: chữ và tranh), tranh phố phần B (nhãn bài 7), tranh phần C hai hàng (nhãn hiện khi nói tới); Nghe và viết kiểu bản đồ IELTS Listening phần 2 |
| 77 Link words (1) | `U77-link-words-1` | 8:19 | 15 | 3 | 1–5 (bài 1: đúng chỗ chưa, câu sai thì sửa; bài 2: sắp xếp từ; bài 3 ABOUT YOU là Nói 1: câu bài 2 có đúng với Tom, Emma không) | Bài 3: sáu câu bài 2 (Tom và Emma) | IELTS Part 1 câu hỏi Why? (3 câu); đến lượt bạn (4 câu) | bảng A (khung theo hàng), tranh quán cà phê phần B (khung theo bóng thoại, cửa sổ mưa, người), bảng B (khung theo hàng); but và however (Word list); 6 lỗi hay gặp (Because it was raining, so I…, because of + mệnh đề, for + động từ); Nghe và viết |
| **78 Link words (2)** | `U78-link-words-2` | 11:29 | 19 | 4 | 1–6 (bài 1: chắc hay không chắc; bài 3 có câu cả hai đáp án đều đúng; bài 4: hai đoạn văn, không lặp từ nối; bài 5: sắp xếp câu rồi thêm từ nối — đáp án gợi ý; bài 6 ABOUT YOU là Nói 1, rồi người học — Nói 2) | Bài 6: cuối tuần vừa rồi (Tom và Emma) | IELTS Part 1 when / if / while (3 câu); ôn tập: 6 lỗi hay gặp (I'll call you when I will arrive, at first thay cho first of all, after thay cho after that…); Part 2 "a meal you cooked" (bài mẫu của Tom và Emma), thảo luận kiểu Part 3 (3 câu) | bảng A (khung theo dòng), bảng B hai cảnh có trục thời gian, hai đoạn văn và Glossary phần C; at first ≠ first of all, after ≠ after that; Nghe và viết |
| **79 'have' and 'have got'** | `U79-have-have-got` | 10:56 | 20 | 5 | 1–7 (bài 2 có hai đáp án; bài 4 ABOUT YOU: Tom và Emma trả lời câu hỏi bài 3 — Nói 1, rồi người học — Nói 2; bài 5: năm nhóm từ; bài 6: tấm bưu thiếp, nhãn hiện khi Tom trả lời) | Bài 4: sáu câu hỏi bài 3 (Tom và Emma) | IELTS Part 1 gia đình, ngoại hình, bữa sáng (3 câu); ôn tập: 6 lỗi hay gặp (Do you have got…?, Yes, I have got, I've got a shower every morning, have the lunch…); Part 2 "a holiday you enjoyed" (bài mẫu của Tom và Emma), thảo luận kiểu Part 3 (3 câu) | bảng A (khung theo hàng), Spotlight have and have got, bảng B hai cảnh, bưu thiếp bài 6 (khung theo chỗ trống); chú ý had cho quá khứ, have got là tiếng Anh – Anh; Nghe và viết |
| 80 'get' | `U80-get` | 8:20 | 16 | 2 | 1–3 (bài 1: viết lại câu với get; bài 2: get trong mỗi câu nghĩa là gì; bài 3: hoàn thành câu theo cách hợp lý, có câu nhiều đáp án) | IELTS Part 1 với get (6 câu: đi lại, giờ về nhà, mua quần áo, cỡ giày, tiếng Anh tiến bộ, nhớ nhà) | 4 câu dùng get | sơ đồ sáu nghĩa của get (khung theo ô, vòng tròn get), Spotlight get (khung theo câu); get + nơi chốn (get to + nơi; get home / here / there / back không có to), get + tính từ, cụm get hằng ngày, get nghĩa là gì (thêm 6 câu), một ngày của Tom (thư, ghi chú nghĩa của get bên lề), 6 lỗi hay gặp (got to home, get the station…); Nghe và viết; ôn nhanh cả module Language, kết sách (ôn tập tr. 193–198) |

Module Language (đợt 49) — tính từ, trạng từ, động từ bất quy tắc, cụm động từ, giới từ, từ nối, have, get:
- **Tom:**
  - tra từ bằng app, chép vở rồi đưa vào Anki; học từ mới thì đi quanh phòng đọc to, hai bạn cùng phòng thấy hơi "mad"; cho rằng
    học tiếng Anh không chỉ có một cách nhưng phải luyện mỗi ngày (Unit 70);
  - thứ Bảy chơi bóng rổ, đội còn thắng; thấy lớp tiếng Anh khá khó, nhất là phần nghe; TP. Hồ Chí Minh tháng Tư cực nóng; Part 2:
    ngày trước Tết năm nay phụ mẹ ở cửa hàng hoa ở Đà Lạt từ sáu giờ sáng tới mười giờ tối, ông 78 tuổi cũng đến giúp (Unit 71);
  - hè rồi dạy toán cho em Bao; có lần gửi nhầm bài tập cho chủ quán cà phê; chưa đến châu Âu nhưng đã bơi ở biển Vũng Tàu; Part 2:
    hai năm trước bố lái xe đưa từ Đà Lạt xuống TP. Hồ Chí Minh nhập học (khoảng bảy tiếng, hai túi rất to), tối gặp hai bạn cùng
    phòng, hôm đầu hơi buồn nhưng nhanh có bạn (Unit 72);
  - tối hiếm khi đi chơi, cuối tuần thỉnh thoảng đi uống với hai bạn cùng phòng; có lần mua áo sơ mi không thử, bị chật; Part 2:
    ông nội (78 tuổi, giáo viên toán đã nghỉ hưu, bỏ thuốc lá hai mươi năm trước, ngày nào cũng đi bộ) — về Đà Lạt thì hai ông
    cháu đi cà phê lúc sáu giờ sáng (Unit 73);
  - ngày thường dậy khoảng sáu rưỡi, Chủ nhật sau chín giờ; lớp tiếng Anh tối thứ Hai và thứ Tư, từ bảy đến chín giờ; thứ Bảy
    vừa rồi xem bóng rổ, hai giờ sáng mới ngủ; tháng trước dự sinh nhật bạn Khoa, tiệc tan lúc nửa đêm (Unit 74);
  - sống ở TP. Hồ Chí Minh hai năm, từ khi vào đại học; tối nào cũng ôn IELTS từ tháng Chín; Part 2: sau kỳ thi nghỉ vài ngày,
    Tết về Đà Lạt một tuần (chưa gặp gia đình từ hè), năm sau đi Úc một học kỳ với hai bạn cùng lớp nếu đạt 5.5 (Unit 75);
  - Part 2 nơi ở: căn hộ tầng ba phía trên hiệu thuốc (không thang máy), trạm xe buýt trước hiệu thuốc, đối diện là một cửa hàng
    tiện lợi nhỏ, chợ sau trường đại học; phòng ngủ giữa bếp và phòng tắm, bảng kế hoạch học treo trên bàn; đi bộ tới trường
    (khoảng 1 km), ít khi đi xe máy; chỉ đường ra chợ như Unit 31 (Unit 76);
  - TP. Hồ Chí Minh không có thu, đông, chỉ có mùa khô và mùa mưa; đọc nhiều sách ôn IELTS, nghe nhạc, thích nhất Coldplay; học
    tiếng Anh để đạt 5.5 rồi đi học ở Úc năm sau; thích sống ở thành phố lớn nhưng nhớ Đà Lạt, Tết về nhà (Unit 77);
  - mẹ dạy nấu cơm rồi vài món dễ, nay muốn món mới thì gọi mẹ; Part 2: tháng trước nấu canh cá của mẹ (cà chua, dứa) cho hai bạn
    cùng phòng, hai bạn nấu cơm trong lúc canh sôi; học xong đại học sẽ tìm việc marketing cho công ty cà phê (khớp Unit 45);
    thứ Bảy vừa rồi chơi bóng rổ từ sáng sớm rồi đi chợ (thường sáng thứ Bảy đi chợ — Unit 17) (Unit 78);
  - có xe máy nhưng ít đi, laptop hơi cũ, từ điển Oxford Learner's trên điện thoại; bữa sáng ăn mì hoặc bánh mì với trứng, luôn
    uống cà phê; nhà tắm chỉ có vòi sen (Unit 40); Part 2: chuyến Nha Trang với hai bạn cùng phòng (khớp Unit 30, 55, 57) (Unit 79);
  - thứ Hai: dậy 6 giờ 30, tới trường 7 giờ 30, trưa nhận tin nhắn của chị Hoa hỏi chuyện thi IELTS, tan lớp tiếng Anh lúc 9 giờ
    thì đi taxi về vì mưa to; đi bộ khoảng 15 phút tới trường; mua quần áo ở chợ sau trường, chỉ mua khi cần; nói dễ hơn rồi,
    nghe vẫn khó (Unit 80).
- **Emma:**
  - bực khi học viên đến muộn mà không nhắn; thấy thanh điệu tiếng Việt khó, ghi từ tiếng Việt bằng bút chì vì hay sai dấu
    (Unit 70);
  - thấy đồ ăn Việt ngon tuyệt, nhất là trái cây; vẫn nói tiếng Pháp khá tốt nhưng chỉ dùng khi đi nghỉ; Part 2: ngày đầu ở TP. Hồ
    Chí Minh ba năm trước — bay mười ba tiếng từ London, nhận chìa khóa căn hộ, mua SIM, đi chợ, tối dạo trung tâm (Unit 71);
  - từng lái chiếc xe cũ của bố ở Anh; hồi đi học trúng năm mươi bảng trong một cuộc thi; năm ngoái ngủ trên thuyền ở vịnh Hạ Long;
    từng nói chuyện với một cầu thủ bóng đá nổi tiếng ở sân bay London; Part 2: năm ngoái đi Sa Pa với hai người bạn — bay ra Hà
    Nội, đi tàu đêm, đi bộ hai ngày, ngủ ở nhà một gia đình người địa phương, được dạy vài từ tiếng của họ (Unit 72);
  - sáu giờ dậy rồi đi bơi; hàng xóm thân thiện, đôi khi cho trái cây; Part 2: bà (82 tuổi, sống ở thị trấn ven biển nơi Emma
    lớn lên) — hồi bé ngày nào tan học cũng sang nhà bà, nay về Anh thì cùng đi dạo biển rồi ăn trưa; bà tự tìm ra cách gọi video
    nên Chủ nhật nào cũng gọi (Unit 73);
  - chuyến Sa Pa năm ngoái (Unit 72) là vào tháng Mười; sang Việt Nam tháng Tám ba năm trước (khớp Unit 3: 4/8/2023) (Unit 74);
  - Part 2: Giáng sinh này bay về London ngày 20/12, ở tới 2/1, anh Jack đón ở sân bay (cả năm chưa gặp gia đình), ngày Giáng
    sinh mẹ nấu bữa trưa lớn, tối chơi trò chơi; lớp học lại ngày 5/1 (Unit 75);
  - Part 2 nơi ở: căn hộ tầng tám có thang máy trong một tòa chung cư gần trung tâm, hay bơi ở hồ bơi gần nhà lúc sáu giờ sáng
    (khớp Unit 49: hai ba lần một tuần, và Unit 73), chỗ để xe máy dưới tòa nhà, bản đồ Việt Nam cạnh ảnh gia đình trong phòng
    khách, đêm nhìn đèn thành phố; hàng xóm thân thiện, đôi khi để trái cây trước cửa (Unit 76);
  - hay ăn sữa chua bữa sáng, thích kem, nhất là ngày nóng; nói tiếng Anh và tiếng Pháp, không hiểu tiếng Đức; không đá bóng, không
    xem thể thao trên TV, nhưng bơi và đi bộ; sang Việt Nam vì muốn dạy ở châu Á, mê đồ ăn Việt (Unit 77);
  - lúc đầu không thích giao thông ở TP. Hồ Chí Minh, nay đã quen; căng thẳng thì đi bơi, trời mưa thì nghe nhạc ở nhà; nghe Mozart
    khi chấm bài; Part 2: lần đầu làm gỏi cuốn ở bếp nhà hàng xóm, nay làm cho bạn bè đến chơi (Unit 78);
  - bố mẹ ở Anh có con chó già tên Biscuit, thích đi dạo trên bãi biển; nay có nhiều bạn Việt; thích kỳ nghỉ thư thả, anh Jack
    thích đi thành phố; Part 2: chuyến Phan Thiết tháng Tư (khớp Unit 30) (Unit 79);
  - về tới nhà khoảng 6 giờ 30 (xong việc lúc 6 giờ, đi xe ôm công nghệ); quần áo thì dễ mua, giày vừa cỡ thì khó, tìm giày đi
    bộ đường dài mất nhiều thời gian; nhớ nhà thì gọi mẹ, Giáng sinh bay về Anh (Unit 80).

### 5.8 Module Everyday life (Unit 17–23, Review tr. 61–64) — kế hoạch đợt 37

| Unit | Trang | Có thể khó (tới 15 phút) | Gợi ý phần nói | Hình trong sách (đã xem trang) |
|---|---|---|---|---|
| 17 My routine | 46–48 | Có: 3 trang, nhiều cụm động từ và trạng từ tần suất | Part 1 "Daily routine", "Weekends"; Part 2 "a typical day" | 12 tranh việc trong ngày (tr. 46); bài "What do you do at the weekend?" kèm Glossary (tr. 47); thang always → never và Spotlight every / all (tr. 48) |
| 18 Clothes | 49–50 | | Part 1 "Clothes", "Colours" | tranh quần áo, bảng màu (tr. 49); tranh phụ kiện (tr. 50) |
| 19 Buying clothes | 51–53 | Có: 3 trang, hội thoại cửa hàng | đóng vai mua đồ, hỏi cỡ, trả tiền (GT) | tranh tả quần áo long / tight / loose… (tr. 51); bảng cỡ và ảnh cửa hàng (tr. 52); hội thoại trong cửa hàng (tr. 53) |
| 20 Money | 54–55 | | Part 1 "Money", "Shopping" | tranh tiền, thẻ, hóa đơn và hội thoại (tr. 54); quảng cáo kèm Glossary (tr. 55) |
| 21 The weather | 56–57 | | Part 1 "Weather", "Seasons" | bảng ký hiệu thời tiết sunny / cloudy / windy… (tr. 56); ảnh bão và bài đọc (tr. 57) |
| 22 Illness | 58–59 | Có: nhiều triệu chứng, lời khuyên với should; chủ đề GT | đi khám, gọi xin nghỉ (GT); nối với Unit 12, 16 | 12 tranh triệu chứng (tr. 58); tranh người ốm với lời khuyên (tr. 59) |
| 23 At the chemist's | 60 | | hỏi mua thuốc (GT) | hội thoại ở hiệu thuốc và tranh đồ bán ở hiệu thuốc |

Nhân vật đã có nhiều chi tiết về giờ giấc (Unit 2), quán cà phê (Unit 16), đi khám (Unit 12) — soát mục 5.7 trước khi viết.
Phiên Review của module chưa có video. Nếu làm thì dùng cảnh `blanks` ôn từ của cả module, không đếm ngược.

Đã làm ở đợt 37 (bảng mục 5.7): unit khó là 17, 19, 22 như dự kiến. Module tiếp theo: **Food and drink** (Unit 24–28, Review
tr. 75–77) — 24 Meat and fish (tr. 65), 25 Fruit and vegetables (66–67), 26 Buying food (68–70), 27 In a café (71), 28 In a
restaurant (72–74). Chưa xem trang; unit ba trang (26, 28) có thể là unit khó, unit một trang (24, 27) cần thêm cảnh ngoài sách.

Đã làm ở đợt 38 (bảng mục 5.7): unit ba trang 26, 28 là unit khó; unit một trang 24, 27 thêm cảnh ngoài sách. Module tiếp theo:
**Getting around** (Unit 29–33, Review tr. 87–89):
- 29 Buses (tr. 78–79), 30 Trains (80–81), 31 Directions (82–83), 32 Roads and traffic (84–85), 33 Signs and notices (86);
- Answer key tr. 211 đã có đáp án Unit 29–30;
- chưa xem trang; chủ đề đi lại hay gặp ở IELTS General Training (hỏi đường, mua vé, biển báo).

Đã làm ở đợt 39 (bảng mục 5.7): unit khó là 30 Trains, 32 Roads and traffic (hai trang, hai phần, nhiều từ, chủ đề IELTS); unit
một trang 33 và unit 31 thêm cảnh ngoài sách. Module tiếp theo: **Places** (Unit 34–41, Review tr. 105–108):
- 34 My country (tr. 90), 35 My town (91–93), 36 The countryside (94–95), 37 Shops (96–97), 38 My home (98–99), 39 The kitchen
  (100–101), 40 Bedroom and bathroom (102–103), 41 The living room (104);
- chưa xem trang; unit ba trang (35) có thể là unit khó; chủ đề nơi ở, quê hương, nhà cửa hay gặp ở IELTS Part 1–2.

Đã làm ở đợt 40 (bảng mục 5.7): unit khó là 35 My town (ba trang, ba phần, "your hometown" là chủ đề IELTS hay gặp nhất), 38 My
home (nhà ở, thuê nhà — thư GT Task 1) và 39 The kitchen (17 đồ dùng, 10 cụm việc nhà, do / make); unit một trang 34, 41 thêm cảnh
ngoài sách. Module tiếp theo: **Study and work** (Unit 42–47, Review tr. 122–125):
- 42 My school (tr. 109–111), 43 University (112–113), 44 Jobs (114–115), 45 Describing a job (116–117), 46 Using a computer
  (118–119), 47 Email and the internet (120–121);
- Answer key tr. 214 đã có đáp án Unit 42 (môn học);
- chưa xem trang; unit ba trang (42) có thể là unit khó; học tập và công việc là chủ đề IELTS Part 1 bắt buộc ("Do you work or
  are you a student?"), email là chủ đề thư GT Task 1.

Đã làm ở đợt 41 (bảng mục 5.7): unit khó là 42 My school (ba trang, 10 bài), 43 University (44 mục Word list, cặp ngành học – người)
và 45 Describing a job (hai phần, "work" là chủ đề Part 1 bắt buộc); unit 47 thêm câu viết email (GT Task 1) và internet ngày nay.
Module tiếp theo: **Hobbies and interests** (Unit 48–53, Review tr. 138–140):
- 48 Likes and dislikes (tr. 126–127), 49 Sport (128–129), 50 Free time (130–131), 51 Music (132–133), 52 Films (134–135), 53 The
  media (136–137);
- Answer key tr. 216 đã có đáp án Unit 48;
- chưa xem trang; sở thích, thể thao, âm nhạc, phim là chủ đề IELTS Part 1–2 rất hay gặp.

Đợt 42 (đưa lên `main` từng unit, bảng mục 5.7): xong Unit 48–53. Unit khó: 48 Likes and dislikes (tám mức thích với trật tự
really / quite / very much, like + -ing, interesting ≠ interested; "Do you like…?" là câu hỏi Part 1 hay gặp nhất); 49 Sport (40
mục Word list; win ≠ beat, draw with, lose to; goals ≠ points; "a sport you like" là đề Part 2 hay gặp); 50 Free time (go / play /
do đi với từng hoạt động; sở thích là chủ đề Part 1 bắt buộc, "a hobby you had as a child" là đề Part 2 hay gặp); 52 Films (hỏi về
phim, see ≠ watch, -ing / -ed; "a film you enjoyed" là đề Part 2 rất hay gặp); 53 The media (39 mục Word list, watch / see /
listen / hear, in the paper ≠ on TV, the news is; tin tức và TV là chủ đề Part 1). Module đủ 6/6 unit; unit 51 Music là unit
thường. Module tiếp theo: **Holidays** (Unit 54–59, Review tr. 150–152): 54 Arranging a holiday (tr. 141), 55 Booking a hotel room
(142–143), 56 At the airport (144–145), 57 Beach holidays (146), 58 Sightseeing holidays (147), 59 The bank and post office
(148–149); Answer key tr. 218–219; chưa xem trang; đặt phòng, sân bay, ngân hàng là tình huống General Training, kỳ nghỉ là đề
Part 2 hay gặp.

Đợt 43 (đưa lên `main` từng unit, bảng mục 5.7): xong Unit 54–59. Unit khó: 55 Booking a hotel room (40 mục Word list, nhiều cụm
cố định: I'd like to, I'm afraid not, never mind, what a shame; đặt phòng là tình huống General Training, "a hotel you stayed in"
là đề Part 2 hay gặp); 56 At the airport (41 mục Word list, tám bài; bảng giờ bay và thông báo ở sân bay là kiểu bài nghe General
Training, thứ tự các bước từ lúc lên máy bay đến khi ra khỏi nhà ga); 59 The bank and post office (38 mục Word list, sáu bài; đổi
tiền và gửi bưu phẩm là tình huống General Training). Module đủ 6/6 unit. Module tiếp theo: **Social English** (Unit 60–69, Review
tr. 168–171): 60 Meeting people (tr. 153–154), 61 Special greetings (155), 62 Asking for information (156–157), 63 Asking for
things (158–159), 64 Invitations (160), 65 Suggestions (161), 66 Offers (162–163), 67 Saying sorry (164), 68 Opinions (165), 69
Using the phone (166–167); Answer key tr. 219–221; chưa xem trang; câu giao tiếp hằng ngày, gọi điện là tình huống General
Training.

Đợt 44 (đưa lên `main` từng unit, bảng mục 5.7): xong Unit 60–69. Unit khó: 60 Meeting people (41 mục Word list toàn cụm cố định;
trang trọng hay thân mật, gặp hay chia tay — người Việt hay dùng sai; chào hỏi là phút đầu bài thi Nói); 62 Asking for information
(sáu bài; từ để hỏi người Việt hay nhầm — how long time, whose … belong to, which / what, what does he like / what's he like; câu
hỏi là phần 1 bài nghe và cả bài thi Nói); 63 Asking for things (năm bài; nhờ và xin phép — lend / borrow cùng là "mượn", Do you
mind if…? – No, go ahead, I'm afraid…; nhờ giám khảo nhắc lại câu hỏi); 66 Offers (sáu bài; mời, đề nghị, nhận lời và từ chối — Do
you want that I…?, Let me to…, kind for you; người Việt hay từ chối lần đầu cho lịch sự); 69 Using the phone (năm bài; đọc và nghe
số điện thoại, tên đánh vần — phần 1 bài nghe IELTS thường là một cuộc gọi; người Việt hay nói Are you…?, I am…). Module đủ 10/10
unit. Module tiếp theo: **Language** (Unit 70–80, Review tr. 193–198): 70 Common adjectives (tr. 172–173), 71 Common adverbs
(174–175), 72 Irregular verbs (176–177), 73 Phrasal verbs (178–179), 74 Prepositions of time (180), 75 Time words and phrases
(181–182), 76 Prepositions of place and movement (183–185), 77 Link words (1) (186–187), 78 Link words (2) (188–189), 79 'have'
and 'have got' (190–191), 80 'get' (192); Answer key tr. 221–224; chưa xem trang; ngữ pháp từ vựng nền cho cả bốn kỹ năng (từ nối
cho Writing, giới từ thời gian cho Listening).

Đợt 49 (đưa lên `main` từng unit, bảng mục 5.7): xong Unit 70–80 — module đủ 11/11 unit, cả sách đủ video Unit 1–80. Unit khó: 71
Common adverbs (năm bài; trạng từ nhấn mạnh và mức độ, gradable / ungradable — người Việt hay nói very delicious, a bit good, I
very like…; rất cần cho IELTS Speaking); 72 Irregular verbs (chín bài, 35 động từ ba dạng, ever trong câu hỏi thì hiện tại hoàn
thành — người Việt hay nói buyed, has went); 73 Phrasal verbs (sáu bài, 20 cụm động từ, vị trí tân ngữ — người Việt hay nói Take
off it); 75 Time words and phrases (sáu bài, cuốn lịch, các cặp dễ nhầm — người Việt hay nói before two days, since five years);
76 Prepositions of place and movement (ba trang, mười bài — người Việt hay nói at Ho Chi Minh City, in the bus stop, go in the
room); 78 Link words (2) (sáu bài, when / if / while và trình tự — người Việt hay nói when I will arrive, at first thay cho first
of all); 79 'have' and 'have got' (bảy bài — người Việt hay nói Do you have got…?, I've got a shower every morning). Unit 80 'get'
là unit thường (một trang, ba bài — người Việt hay nói got to home, get the station); cuối video ôn nhanh cả module và kết sách.
Đã xem trang tr. 172–192 và Answer key tr. 221–224 (bản quét đủ trang).

### 5.9 Video nghe – viết 10 phút (đợt 36)

Người học: "mỗi chủ đề thêm 1 video luyện nghe 10 phút ko đứt quãng tôi tự pause lại để viết theo từ vựng câu theo chủ đề
phải bao gồm các từ vựng trong sách thuộc chủ đề trong sách rồi tìm thêm các từ vựng câu hay giao tiếp".

**Khuôn:**
- **Mỗi unit một video thứ hai** `<id video unit>-dictation`, ví dụ `U02-time-dictation`. Video dùng cùng `activity` với
  video bài giảng, nên nằm cùng phiên, cùng thẻ unit, đứng ngay sau video bài giảng (`lessons.json` xếp theo id). Nút ghi
  "Dictation · listen and write: …".
- **Khoảng 10 phút, chạy liền, không có khoảng lặng:** không `wait` / `echo`, không đếm ngược, không dòng nào có `pause`.
  Người học: "video ko nên có pause quá 3 giây nếu có ko có càng tốt" — họ tự tạm dừng để viết. Chỉ còn khoảng ngắt tự nhiên
  0,45 giây giữa hai câu (`gap`) và 0,4 giây khi sang cảnh (`scene_gap`). Test cho phép 9–11 phút, và đo bằng ffmpeg
  (`silencedetect`, −45 dB) thì không có khoảng lặng nào từ 3 giây trở lên.
- **Ba phần**, mỗi phần một chương:
  1. *Từ trong sách* (Emma đọc).
     - Gồm mọi mục Word list của unit (`work/wordlist.json`) và từ trên trang unit không có trong Word list: Unit 1 có số
       11–20, -teen / -ty, số lớn, số điện thoại, giá tiền, %; Unit 2 có cách nói giờ; Unit 3 có thứ, tháng, số thứ tự,
       cách đọc năm.
     - Mỗi mục đọc số thứ tự, đọc từ hai lần, rồi câu ví dụ hai lần, để người học viết được cả câu.
     - Mục Word list liền nhau thì ghép một dòng (`France, French`; `grandfather, grandmother`), để Unit 4 (79 mục) vẫn vừa
       10 phút.
  2. *Từ thêm theo chủ đề* (Tom đọc): 10–25 từ ngoài sách, hay gặp và dùng được ngay. Ví dụ Unit 2: hour, on time,
     appointment; Unit 12: headache, sore throat.
  3. *Câu giao tiếp*: 14–30 câu, phần lớn là cặp hỏi – đáp, Emma và Tom đọc xen kẽ, mỗi câu đọc hai lần.
     - Câu ngôi thứ nhất khớp hồ sơ nhân vật (mục 5.7, file 06 mục 9.4), ví dụ: Tom 20 tuổi, quê Đà Lạt, sinh 9/3/2006, chị
       Hoa là y tá ở Hà Nội; Emma 28 tuổi, dạy ở TP. HCM ba năm, gọi cho mẹ mỗi Chủ nhật, sợ nhện.
     - Câu không có trong hồ sơ thì viết trung tính (He / She / They) hoặc thành câu hỏi.
- **Cảnh `dictation`** (thêm vào `agents/lesson_video` ở đợt 36):
  - tối đa 6 dòng; mỗi dòng có số `n`;
  - generator chia mỗi phần thành cảnh 6 dòng; cảnh cuối chỉ còn 1–2 dòng thì chia đều hai cảnh cuối (6 + 1 → 4 + 3,
    6 + 2 → 4 + 4), để không có cảnh gần trống (test: mỗi cảnh ít nhất 3 dòng);
  - dòng chưa `reveal` chỉ có vạch kẻ để viết; mở ra thì hiện `answer` (chữ đậm), nghĩa `vi`, câu ví dụ `ex`;
  - dòng đọc mục k + 1 mở đáp án mục k; câu "Check your answers." cuối cảnh mở mục cuối;
  - phụ đề không bao giờ hiện lời đang đọc, chỉ ghi "Listen and write…";
  - `w` là mục Word list mà dòng đó phủ (một hoặc nhiều); lệnh `wordlist` dùng `w` để soát đủ từ.
- **Word list của sách** (tr. 237–254, tức PDF 236–253; hai cột, mỗi từ kèm số unit):
  - Bản quét không có lớp chữ, nên OCR bằng rapidocr hai lần. Lần đầu lề trên 30 điểm làm mất dòng đầu mỗi cột; lần hai lề
    8 điểm thì đọc "11" thành "1l". Lấy hợp của hai lần rồi soát tay theo ảnh trang.
  - Kết quả ở `work/wordlist.json`: 2250 mục của Unit 1–80 (1742 từ khác nhau); `level` để trống vì sách không chia cấp độ.
  - Đợt 37 thêm 246 mục Unit 17–23 từ cùng hai lần OCR. Soát khoảng hở giữa các dòng OCR (dòng bị bỏ) rồi xem ảnh: sót *get dressed*
    (17); bộ tách bỏ qua dòng *red* (18). Ba mục in số unit của bản thảo cũ (mục 3.3) xếp theo trang thật: *like* vào Unit 21, *have
    got* và *what's the matter?* vào Unit 22; câu chú thích ở `make_wordlist.py` và đầu kịch bản nghe – viết.
  - Đợt 38 thêm 184 mục Unit 24–28 (157 từ chưa có ở Unit 1–23), soát như đợt 37: không sót mục nào. Mục có chú thích nghĩa
    (*can* =container, *matches* =to start a fire, *pepper* =vegetable ở Unit 25 và =spice ở Unit 28, *well done* =cooked for a
    long time…) giữ chú thích ở `def`. `make_wordlist.py` thêm loại từ `adv` (*sure*).
  - Đợt 39 thêm 127 mục Unit 29–33 (92 từ chưa có ở Unit 1–28). Soát khoảng hở như đợt 37: không sót mục nào. Sách in số của
    bản thảo cũ cho năm mục, xếp theo trang thật: *accident* 29 và *kilometres* 31 vào Unit 32 (tr. 85); *order* (out of order),
    *queue here*, *ring* (of a bell) 29 vào Unit 33 (tr. 86). *long* (a metre long) 29 không có trên trang nào nên để Unit 29 như
    sách in. `make_wordlist.py` thêm loại từ `prep` (*outside*, *opposite*).
  - Đợt 40 thêm 271 mục Unit 34–41 (219 từ chưa có ở Unit 1–33). Soát khoảng hở như đợt 37: OCR sót *enormous* (34), thêm tay
    theo ảnh trang. Từ có ở nhiều unit (*market* 35, 37; *do the shopping* 37, 39; *clean* 35, 39, 40; *floor* 38, 41…) thì unit nào
    cũng phải phủ trong video của unit đó; *wash* (danh từ) và *wash* (động từ) chung một khóa. Unit 35 có 54 mục, nhiều nhất từ
    đầu sách (mục 5.6).
  - Đợt 41 thêm 235 mục Unit 42–47 (189 từ chưa có ở Unit 1–41). Soát từng dòng có số unit 42–47 bằng tờ ảnh cắt dòng (hợp hai
    lần OCR) và khoảng hở giữa các dòng: OCR sót năm mục — *computer science* 43, *get a grade* 42, *print something out* 46, và *ICT*,
    *PE* 42 (OCR chỉ đọc được dòng phiên âm) — thêm tay. Unit 42 có 58 mục, nhiều nhất từ đầu sách; *technology* có hai mục (as in
    IT, ICT; as in design and technology) chung một khóa.
  - Đợt 42 thêm 191 mục Unit 48–53 (141 từ chưa có ở Unit 1–47) ngay từ đầu đợt. Soát từng dòng có số unit 48–53 bằng tờ ảnh
    cắt dòng và khoảng hở giữa các dòng OCR (`gap_ocr.py`, OCR lại ở 400 dpi): năm chỗ hở đều là mục đã có, không sót mục nào.
    Unit 52 có hai mục *in* (= taking part; as in Who's in it?) chung một khóa; *on TV/on the radio* (Unit 53) là một mục.
  - Đợt 43 thêm 172 mục Unit 54–59 (124 từ chưa có ở Unit 1–53) ngay từ đầu đợt. Soát khoảng hở giữa các dòng OCR
    (`gap_ocr.py`): sáu chỗ hở đều là mục đã có (gym, like, on time, reclaim, recommend, typical), không sót mục nào; các dòng khó
    đọc (letter box, per cent, en suite, stay, check-in, or so…) soát bằng ảnh cắt dòng. *check-in, check-in desk* là một dòng,
    tách hai khóa.
  - Đợt 44 thêm 225 mục Unit 60–69 (116 từ chưa có ở Unit 1–59) ngay từ đầu đợt. Soát từng dòng có số unit 60–69 bằng tờ ảnh cắt
    dòng và khoảng hở giữa các dòng OCR: OCR sót *disagree* 68, thêm tay. Sách in số của bản thảo cũ cho bốn mục (mục 3.3): *many*
    (as in how many) 26, 61 vào Unit 62, *could* (= suggestion) 64 vào Unit 65, *line* 68 vào Unit 69 — xếp theo trang thật;
    *camera* (as in speed camera) 69 là từ của Unit 32, nhưng video nghe – viết Unit 32 chỉ phủ khóa *speed camera* và video cũ
    không sửa, nên để Unit 69 như sách in, video Unit 69 phủ kèm chú thích. *bye bye, bye*, *hi, hi there*, *agree, agree with
    someone* mỗi dòng tách hai khóa; *text* (v, n) thêm loại từ `v, n` vào `make_wordlist.py`.
  - Đợt 49 thêm 166 mục Unit 70–80 (85 từ chưa có ở Unit 1–69) ngay từ đầu đợt, hết Word list. Soát từng dòng có số unit 70–80
    bằng tờ ảnh cắt dòng (hợp hai lần OCR) và khoảng hở giữa các dòng: không sót mục nào. Mục nhiều nghĩa giữ chú thích ở `def`
    và chung một khóa: *get* sáu nghĩa (=arrive, =become, =buy, =obtain, =receive, =travel by), *take off* (=leave the ground,
    =remove), *at* / *in* / *on* (=time ở Unit 74, =place ở Unit 76). *last night, last week, last year* và *this evening, this
    weekend* (Unit 75) mỗi dòng tách từng khóa.
  - Soát đủ từ: `python -m lesson_video wordlist ../books/book_oxford_word_skills_basic --unit U04 --level all` phải ra
    "chưa hiện: 0" (test kiểm mọi unit có video).
- **Sinh kịch bản:** dữ liệu từng unit (từ, nghĩa, câu ví dụ, mục Word list, cách đọc `s` / `se`) ở `work/dictation/units_*.py`.
  Lệnh `python3 books/book_oxford_word_skills_basic/work/dictation/gen_dictation.py U02` ghi
  `lessons/U02-time-dictation.yaml`. Kịch bản là bản sinh ra: sửa dữ liệu rồi sinh lại, không sửa tay.

**Quy trình một unit:**
1. In mục Word list của unit: `python -m lesson_video wordlist … --unit U17 --level all`. Xem trang unit để thêm từ trên trang
   mà Word list không có.
2. Viết dữ liệu: từ trong sách 20–45 dòng, từ thêm 10–25, câu 14–30. Sinh kịch bản, rồi chạy `check`, `phonemes` (sửa bằng `s`
   / `se`) và `wordlist --level all` (phải ra 0).
3. Ước lượng thời lượng bằng bộ đọc im lặng; nhắm 9:10–9:40 (bản dựng Kokoro dài hơn ước lượng 0–9 %: Unit 2 ước 9:51, dựng thật 10:25; Unit 22 ước 9:02, dựng thật 9:02; Unit 34 ước 9:15, dựng thật 10:05). Thiếu thì thêm từ, câu; không thêm `pause`.
4. Dựng video, rồi chạy `python3 web/build.py`.

**Lưu ý:**
- Bản đầu (đợt 36) có nghỉ 1,5 giây sau mỗi từ và 2 giây sau mỗi câu. Đo bản dựng Unit 2: khoảng lặng trung vị 2,0 giây,
  dài nhất 3,5 giây ở chỗ chuyển cảnh (nghỉ 2 giây + `gap` + `scene_gap` 0,8 giây). Người học yêu cầu không quá 3 giây, tốt
  nhất là không có, nên đã bỏ mọi `pause`, `scene_gap` còn 0,4, câu ví dụ đọc hai lần, thêm từ và câu cho đủ 10 phút.
  Đo lại bản dựng mới của Unit 2: khoảng lặng trung vị 0,54 giây; chỗ chuyển cảnh khoảng 1,05 giây; dài nhất 2,05 giây ở
  cuối video.
- `a.m.`, `p.m.` Kokoro đọc đúng, không cần `say`. Số -teen đứng riêng hoặc cuối câu vẫn dùng `thir-teen`… (mục 5.5).
- `phonemes` báo nhầm ở "for office use only" (Unit 9: use là danh từ) và "close friends" (Unit 15: close là tính từ); đã
  ghi ở đầu kịch bản.
- Đáp án dài thì chữ tự thu nhỏ. Đã soát: không mục nào bị cắt chữ.

**80 video, 13:08:40** (dòng của phần 1 ghép các mục Word list liền nhau, nên có khi ít hơn số mục):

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
| 17 · My routine | `U17-routine-dictation` | 10:22 | 31 · 46 | 17 | 28 |
| 18 · Clothes | `U18-clothes-dictation` | 9:41 | 31 · 47 | 21 | 28 |
| 19 · Buying clothes | `U19-buying-clothes-dictation` | 9:15 | 30 · 41 | 18 | 29 |
| 20 · Money | `U20-money-dictation` | 9:21 | 27 · 31 | 22 | 30 |
| 21 · The weather | `U21-weather-dictation` | 9:14 | 26 · 34 | 20 | 28 |
| 22 · Illness | `U22-illness-dictation` | 9:44 | 25 · 31 | 26 | 32 |
| 23 · At the chemist's | `U23-chemists-dictation` | 9:22 | 24 · 16 | 20 | 30 |
| 24 · Meat and fish | `U24-meat-fish-dictation` | 10:24 | 21 · 21 | 27 | 34 |
| 25 · Fruit and vegetables | `U25-fruit-vegetables-dictation` | 10:05 | 36 · 38 | 18 | 28 |
| 26 · Buying food | `U26-buying-food-dictation` | 9:48 | 35 · 47 | 18 | 30 |
| 27 · In a café | `U27-cafe-dictation` | 10:03 | 22 · 26 | 28 | 34 |
| 28 · In a restaurant | `U28-restaurant-dictation` | 9:55 | 35 · 52 | 17 | 28 |
| 29 · Buses | `U29-buses-dictation` | 10:03 | 21 · 18 | 24 | 33 |
| 30 · Trains | `U30-trains-dictation` | 10:06 | 28 · 34 | 19 | 30 |
| 31 · Directions | `U31-directions-dictation` | 10:00 | 20 · 18 | 24 | 33 |
| 32 · Roads and traffic | `U32-roads-traffic-dictation` | 10:06 | 26 · 32 | 20 | 30 |
| 33 · Signs and notices | `U33-signs-notices-dictation` | 10:06 | 23 · 25 | 24 | 32 |
| 34 · My country | `U34-my-country-dictation` | 10:05 | 25 · 19 | 20 | 28 |
| 35 · My town | `U35-my-town-dictation` | 10:10 | 45 · 54 | 10 | 18 |
| 36 · The countryside | `U36-countryside-dictation` | 9:38 | 32 · 34 | 16 | 26 |
| 37 · Shops | `U37-shops-dictation` | 9:28 | 26 · 30 | 20 | 29 |
| 38 · My home | `U38-my-home-dictation` | 9:27 | 31 · 36 | 16 | 28 |
| 39 · The kitchen | `U39-kitchen-dictation` | 9:30 | 29 · 36 | 19 | 32 |
| 40 · Bedroom and bathroom | `U40-bedroom-bathroom-dictation` | 9:33 | 34 · 39 | 16 | 29 |
| 41 · The living room | `U41-living-room-dictation` | 9:37 | 21 · 23 | 24 | 31 |
| 42 · My school | `U42-school-dictation` | 10:07 | 43 · 58 | 10 | 18 |
| 43 · University | `U43-university-dictation` | 10:19 | 31 · 45 | 15 | 26 |
| 44 · Jobs | `U44-jobs-dictation` | 10:17 | 23 · 27 | 20 | 37 |
| 45 · Describing a job | `U45-describing-job-dictation` | 9:50 | 30 · 36 | 16 | 34 |
| 46 · Using a computer | `U46-computer-dictation` | 9:43 | 30 · 34 | 16 | 35 |
| 47 · Email and the internet | `U47-email-internet-dictation` | 9:44 | 28 · 35 | 18 | 33 |
| 48 · Likes and dislikes | `U48-likes-dislikes-dictation` | 9:37 | 24 · 18 | 20 | 36 |
| 49 · Sport | `U49-sport-dictation` | 9:31 | 31 · 40 | 18 | 33 |
| 50 · Free time | `U50-free-time-dictation` | 9:46 | 32 · 35 | 15 | 33 |
| 51 · Music | `U51-music-dictation` | 9:41 | 25 · 31 | 18 | 33 |
| 52 · Films | `U52-films-dictation` | 9:31 | 24 · 28 | 21 | 37 |
| 53 · The media | `U53-media-dictation` | 9:43 | 29 · 39 | 14 | 32 |
| 54 · Arranging a holiday | `U54-arranging-holiday-dictation` | 9:31 | 24 · 19 | 18 | 36 |
| 55 · Booking a hotel room | `U55-hotel-room-dictation` | 9:43 | 34 · 40 | 12 | 33 |
| 56 · At the airport | `U56-airport-dictation` | 9:52 | 33 · 41 | 13 | 28 |
| 57 · Beach holidays | `U57-beach-holiday-dictation` | 9:31 | 25 · 17 | 18 | 36 |
| 58 · Sightseeing holidays | `U58-sightseeing-dictation` | 9:47 | 24 · 17 | 18 | 36 |
| 59 · The bank and post office | `U59-bank-post-office-dictation` | 9:40 | 31 · 38 | 16 | 32 |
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

### 5.10 Thẻ từ trong app — ôn kiểu Anki theo unit (đợt 45–46)

Người học (đợt 45): "cập nhật UI mỗi module có nút show random từng vựng để học or show all luôn, cơ chế hoạt động sẽ giống
như anki". Đợt 46: "từ vựng cần chia theo unit đang group lại theo module". Checklist P2-80, P2-81.

**Nguồn thẻ.** Video nghe – viết (mục 5.9) đã có đủ một thẻ từ: chữ tiếng Anh, nghĩa tiếng Việt, câu ví dụ, từ loại. Lệnh
`cd agents && python -m lesson_video vocab ../books/<sách>` (`lesson_video/vocab.py`) gom thẻ từ mọi `lessons/*.yaml` vào
`lessons/vocab.json`:

| Cảnh | Phần (`chapter`) | Thẻ |
|---|---|---|
| `dictation` | "1. Từ trong sách" | loại `b` (trong sách): `answer`, `vi`, `ex`, `pos` |
| `dictation` | "2. Từ thêm theo chủ đề" | loại `x` (nhãn "từ thêm") |
| `dictation` | "3. Câu giao tiếp" | không lấy — câu, không phải từ |
| `words` (cuối video Giai đoạn 0, file 08 mục 6.9) | — | loại `b`; `vi` dạng "nghĩa — cụm ví dụ" tách thành nghĩa và ví dụ |

- Thẻ gắn với unit của video (`activity` → mục trong `book.json`); trong một unit, chữ tiếng Anh trùng nhau (không phân
  biệt hoa thường và khoảng trắng) thì giữ thẻ đầu. File một thẻ một dòng (`[tiếng Anh, nghĩa, ví dụ, từ loại, loại]`) để
  diff dễ đọc. `build` và `prune` tự ghi lại, nên làm video nghe – viết Unit 70 trở đi thì unit đó tự có thẻ.
- Không sửa tay: sửa `work/dictation/units_*.py`, sinh lại kịch bản rồi `build` (hoặc chạy `vocab`), rồi `python3 web/build.py`
  (nhúng `vocab.json` cùng `lessons.json`).
- Test `test_vocab_cards_from_dictation_and_words` (gom đúng, bỏ trùng, bỏ phần 3, ghi lại không đổi thì không ghi file) và
  `test_committed_vocab_matches_scripts` (file đã commit khớp kịch bản).
- Đợt 45: Oxford Word Skills Basic 3254 thẻ, 69 unit (1903 từ trong sách, 1351 từ thêm); English Unlimited A2 101 thẻ (Unit 3–5).
  Đợt 49 (module Language, từng unit): 3739 thẻ, 80 unit — đủ sách.

**Mỗi unit một bộ thẻ** (đợt 46). Đợt 45 gộp thẻ theo module (227–445 từ một bộ, trộn lẫn nhiều unit). Người học: "từ vựng
cần chia theo unit đang group lại theo module". Nay mỗi unit một bộ `BookCore.unitDeck`, đúng các từ của video nghe – viết
unit đó (`BookCore.bookDeck` nối mọi unit cho lượt ôn chung).
- Oxford: 40–56 từ một unit (trung bình 47), ví dụ Unit 60 có 46 từ (30 từ trong sách, 16 từ thêm). Module Language (đợt 49)
  có thẻ ở từng unit đã có video nghe – viết: Unit 70 có 44 từ (30 + 14), Unit 71 có 43
  (25 + 18), Unit 72 có 47 (29 + 18), Unit 73 có 43 (25 + 18), Unit 74 có 45 (27 + 18), Unit 75 có 44 (26 + 18), Unit 76 có 45 (27 + 18), Unit 77 có 43 (25 + 18), Unit 78 có 43 (25 + 18), Unit 79 có 44 (26 + 18), Unit 80 có 44 (26 + 18).
- English Unlimited A2: Unit 3 có 11 từ, Unit 4 có 31, Unit 5 có 59.
- Mã thẻ `<unit>:<chữ tiếng Anh viết thường>` (ví dụ `U60:nice to meet you`), như đợt 45, nên thẻ đã học giữ nguyên lịch
  ôn. Sửa nghĩa hay câu ví dụ thì giữ lịch ôn, đổi chữ tiếng Anh thì thành thẻ mới.
- Cùng một chữ ở hai unit là hai thẻ, như hai bộ thẻ trong Anki.

**Trong tab Sách.** Trong thẻ mỗi unit có thẻ từ, dưới hàng video, là thanh "Từ vựng · N từ · đã học R". Thanh ghi số từ mới,
đang học, đến hạn và có hai nút:

- **Học ngẫu nhiên** — lượt học gồm thẻ ôn đến hạn hôm nay và tối đa 20 từ mới mỗi ngày của unit, trộn ngẫu nhiên.
  - Mặt trước: chữ tiếng Anh, từ loại, 🔊. Bấm "Hiện đáp án" (phím cách hoặc Enter) thì hiện nghĩa, câu ví dụ (🔊) và bốn nút
    chấm Lại / Khó / Được / Dễ (phím 1–4). Mỗi nút ghi khoảng ôn kế tiếp như Anki ("1 ph", "6 ph", "10 ph", "4 ngày").
  - Thẻ đang học quay lại trong lượt khi tới giờ. Hết thẻ khác thì được học trước tối đa 20 phút.
  - Hết lượt thì hiện số thẻ đã trả lời, thẻ kế tiếp đến hạn khi nào, và các nút: Học tiếp ngay (khi còn thẻ đang học), Học
    thêm 10 từ mới (vượt giới hạn ngày), Học tất cả N từ (trộn ngẫu nhiên), Xem tất cả từ.
- **Xem tất cả** — mọi từ của unit, hai nhóm: "Từ trong sách" và "Từ thêm theo chủ đề".
  - Mỗi dòng: chữ tiếng Anh, từ loại, trạng thái ("mới", "đang học", "đến hạn", "ôn sau 4 ngày"…), 🔊, nghĩa và câu ví dụ.
  - Ô "Ẩn nghĩa tiếng Việt — chạm vào từ để xem" để tự kiểm tra.
  - Nút Học ngẫu nhiên và Học tất cả (trộn ngẫu nhiên, cả bộ). Khi học tất cả, thẻ ôn chưa tới hạn mà nhớ (Khó / Được / Dễ)
    thì giữ lịch cũ, quên (Lại) thì học lại như Anki.
- Nút "← Danh sách unit" quay về trang sách, cuộn tới đúng thẻ unit vừa học.

**Ôn từ vựng** (đợt 46). Thẻ trên trang sách, ngay dưới "Phiên kế tiếp".
- Chưa học từ nào thì chỉ ghi số từ, số unit và chỗ học từ mới.
- Đã học thì ghi số từ đã học ở bao nhiêu unit, số thẻ đang học, đến hạn, và nút **Ôn thẻ đến hạn**. Nút mở một lượt gồm thẻ
  ôn đến hạn và thẻ đang học của mọi unit, trộn ngẫu nhiên, không có từ mới. Giống bấm bộ thẻ cha trong Anki, chỉ khác là từ
  mới học trong từng unit.
- Hết thẻ cần ôn thì ghi bao lâu nữa thẻ kế tiếp đến hạn.
- Có thẻ này để thẻ đến hạn của mọi unit không nằm rải rác, phải mở từng unit mới ôn được.

🔊 dùng giọng đọc của trình duyệt (`speechSynthesis`, en-GB); máy không có giọng thì không có nút.

**Lịch ôn — như Anki mặc định** (`BookCore.SRS`, `srsAnswer`):

| Thẻ | Lại | Khó | Được | Dễ |
|---|---|---|---|---|
| Mới / đang học (bước 1 phút, 10 phút) | về bước đầu (1 phút) | ở lại bước (bước đầu: 5,5 phút) | sang bước sau; hết bước thì ôn sau 1 ngày | ôn sau 4 ngày |
| Ôn (khoảng I ngày, hệ số E) | học lại 10 phút; E −20 điểm % (thấp nhất 130 %); I về 1 ngày | max(I + 1, I × 1,2); E −15 điểm % | max(Khó + 1, I × E) | max(Được + 1, I × E × 1,3); E +15 điểm % |

- Hệ số ban đầu 250 %, khoảng ôn tối đa 100 năm. Giới hạn 20 từ mới mỗi ngày tính riêng cho từng unit (mỗi unit một bộ thẻ).
- Thẻ ôn đến hạn tính theo ngày: đến hạn hôm nay thì ôn được từ đầu ngày. Thẻ đang học tính theo phút.
- "Từ mới hôm nay" đếm thẻ có ngày học đầu tiên (`f`) là hôm nay.

**Lưu và đồng bộ.** Trên máy này, trạng thái thẻ nằm trong tiến độ sách (`vocab`, localStorage
`ielts-gt-40w-v1:<slug>:book:<id>`):

```json
"U60:nice to meet you": {"q": "review", "step": 0, "ivl": 4, "ease": 2500, "due": 1765000000000, "reps": 2, "lapses": 0, "f": "2026-12-01", "t": 1764650000000}
```

`q` là learn / review / relearn. `f` là ngày học lần đầu, để đếm từ mới trong ngày.

Trên máy chủ, mỗi tài liệu `db` tối đa 256 KiB. Học hết bộ Oxford thì trạng thái thẻ khoảng 440 KB, để chung tài liệu
`students/<slug>/books/<id>` thì vượt trần và hỏng luôn đồng bộ phiên. Vì vậy:

- Tiến độ sách gửi lên không có `vocab` (`BookCore.serverProgress`).
- Thẻ của mỗi section là một tài liệu con `students/<slug>/books/<id>/vocab/<section>`, dạng
  `{"schema": "book-vocab/1", "bookId", "sec", "cards": {…}}` (`splitVocab`, `vocabDoc`). Từ đợt 46, giao diện chia theo
  unit nhưng tài liệu trên máy chủ vẫn theo section, để mỗi lần mở tab Sách chỉ đọc 10 tài liệu chứ không phải 69. Module
  lớn nhất (People, 450 thẻ) khoảng 65 KB; test node kiểm mọi module dưới 160 KiB.
- Mở tab Sách thì đọc tài liệu thẻ của từng module, mỗi sách tối đa một lần trong 5 phút. Hai máy hợp nhất theo `t` từng
  thẻ (`mergeVocab`), như từng phiên (file 02 mục 3.8).
- Chỉ ghi tài liệu khác bản trên máy chủ (so `stableJSON`, khóa xếp thứ tự): chấm một thẻ chỉ ghi tài liệu của module đó,
  không ghi lại tiến độ sách. Mỗi tài liệu một lần ghi một lúc; có bản mới trong lúc đang ghi thì ghi xong mới ghi tiếp.
- E2e có bước chạy với `db` giả trong trang để kiểm những điều trên.

### 5.11 Video phiên Review (đợt 50)

Người học: "làm luôn video của các phiên review, xong rồi commit push luôn". Mỗi module kết thúc bằng một phiên Review
(`Tn-review`): các trang "Review: <module>", mỗi bài ứng với một unit (tiêu đề ghi số unit), chữa bằng Answer key to review
units (sách in tr. 225–234). Video Review chữa đủ mọi bài trên các trang đó.

- Tên và phiên: `T0n-review-<module>`, `activity: Tn-review`. `subtitle` là "Units a–b · pages x–y" — cũng là nhãn nút video
  trong app. Dài 7–15 phút, mỗi phiên một video — Places (4 trang, 14 bài) vẫn vừa một video 11:37: chia hai thì mỗi phần
  chưa tới 7 phút (thời lượng thật bằng khoảng 1,04–1,08 lần ước tính bằng `est.py`). Riêng Language (6 trang, 21 bài; gộp
  một video thì khoảng 19 phút) chia hai video theo unit: `T11-review-language-1` (Unit 70–75, tr. 193–196) và
  `T11-review-language-2` (Unit 76–80, tr. 196–198), cùng phiên `T11-review`; test kiểm các video của một phiên cùng nhau
  đủ mọi unit của module. Video 1 kết bằng "Next: part 2", video 2 dùng bài ABOUT YOU của Unit 80 cho phần hỏi đáp.
- Bộ cảnh: `title` → mỗi bài một cảnh, chương "Unit n: <chủ đề>" (bài dài tách hai cảnh 1–5, 6–10) → video còn ngắn (ước
  tính dưới khoảng 7 phút) thì thêm "Nghe và viết" 6–8 câu ngoài sách → `qa` Tom ↔ Emma bằng từ của cả module (4 câu, khớp
  hồ sơ nhân vật mục 5.7) → `practice` "Đến lượt bạn" (4 câu, câu cuối `pause: 1.0`) → `bullets` tổng kết (Answer key trang
  nào; unit nào sai từ hai câu thì xem lại video của unit đó; ghi câu sai vào sổ lỗi; tiếp theo là module nào).
- Mỗi bài: Emma đọc đề và ví dụ rồi nhắc "Pause the video and try". Tom đọc đáp án theo nhóm 2–4 câu (dòng `reveal` mở đáp án
  của nhóm); đáp án ngắn thì đọc lại cả câu để người học nghe đáp án trong ngữ cảnh. Mẹo tiếng Việt ở `heading_vi` và `vi`;
  ghi chú thêm (alone ≠ lonely, rug ≠ carpet, cupboard không đọc p, lift = elevator) là dòng sau phần đáp án, `focus` đúng mục.
- Câu có hai chỗ trống trở lên: chỗ trống trong câu viết "…", đáp án gộp ở "→ ___" cuối câu — `blanks` chỉ điền chỗ `___`
  đầu tiên. Bài ghép (1–8 với a–i) ghi các chữ a–i ở `heading_vi`, đáp án dạng "f · front door".
- Hình trong sách: ô chữ, lưới chữ, câu đố, tranh, ghi chú viết tay dùng cảnh `figure` (khung đỏ đúng các ô của từng từ, nhãn
  "số · đáp án") hay `blanks` + `image`; mỗi video ít nhất hai cảnh có hình. Đo lưới bằng `vlines.py` (đường kẻ ô) hoặc
  `axes.py` (tâm chữ của lưới không kẻ ô; chỉ đếm mực đen — chữ viết tay màu xanh, vòng tròn ví dụ làm lệch tâm), rồi tính
  khung theo hàng / cột. Từ rẽ góc hay một nhóm từ rải rác dùng `box` nhiều đoạn (mục 5.3a).
- Cách đọc: động từ "use" trong lời dẫn đọc /juːs/ như danh từ — `say: yooz` (lệnh `phonemes` báo ⚠); "China · C" (đáp án
  quốc gia / quốc tịch) đọc "China, country"; chữ cái đánh vần có dấu chấm ("S. T. A. M. P."); giờ "9.30" và số có dấu phẩy
  ("300,000") ghi `say` bằng chữ.
- Sinh kịch bản: dữ liệu gọn mỗi phiên (`rev/data/tNN.py` trong scratchpad, các hàm `blanks`, `figure`, `listen`) → `genrev.py`
  → `.yaml`. Kịch bản `.yaml` trong `lessons/` là nguồn: sửa trực tiếp rồi dựng lại.
- Video Review không có cảnh `dictation` / `words` nên không thêm thẻ từ (vẫn 3739 từ ở 80 unit).

| Phiên | Video | Dài | Trang (Answer key) | Bài trong sách | Hình | Thêm |
|---|---|---|---|---|---|---|
| T1 Basic English | `T01-review-basic-english` | 8:15 | 23–25 (225) | Unit 1–7: 9 bài | đồng hồ, ô chữ Unit 6, chảo và tem Unit 7 | Nghe và viết 6 câu |
| T2 People | `T02-review-people` | 11:10 | 42–45 (225–226) | Unit 8–16: 16 bài | thẻ ghi chú Unit 8, hai ô chữ (khung nhiều đoạn), 4 chân dung Unit 13 | — |
| T3 Everyday life | `T03-review-everyday-life` | 9:22 | 61–64 (227) | Unit 17–23: 13 bài | ô màu Unit 18, câu đố hình rắn Unit 19, ô chữ Unit 21, 22 | — |
| T4 Food and drink | `T04-review-food-and-drink` | 7:17 | 75–77 (228) | Unit 24–28: 8 bài | năm cột màu và ô chữ Unit 25 | Nghe và viết 6 câu |
| T5 Getting around | `T05-review-getting-around` | 7:05 | 87–89 (228–229) | Unit 29–33: 8 bài | ô chữ Unit 30 (ô xám ra passenger), ghi chú vàng hội thoại mua vé | Nghe và viết 8 câu |
| T6 Places | `T06-review-places` | 11:37 | 105–108 (229–230) | Unit 34–41: 14 bài | ba ô chữ Unit 36, 37, khung chữ Unit 40 (khung nhiều đoạn), hai tranh phòng khách Unit 41 | — |
| T7 Study and work | `T07-review-study-and-work` | 8:54 | 122–125 (230) | Unit 42–47: 12 bài | bảng Unit 43, ô chữ FOLDER + tranh Unit 46, vòng tròn chữ và ô chữ Unit 47 | Nghe và viết 6 câu |
| T8 Hobbies and interests | `T08-review-hobbies-and-interests` | 9:50 | 138–140 (230–231) | Unit 48–53: 12 bài | bảng mặt cười Unit 48, bảng kết quả của Chelsea Unit 49 (khung đôi), vòng tròn chữ Unit 51, đoạn văn thiếu từ và sáu tranh Unit 53 | — |
| T9 Holidays | `T09-review-holidays` | 8:11 | 150–152 (231–232) | Unit 54–59: 9 bài | đoạn văn Unit 54 (khung đôi: dòng nghĩa và từ), đoạn văn và khung từ Unit 57 (khung ba đoạn) | — |
| T10 Social English | `T10-review-social-english` | 9:21 | 168–171 (232–233) | Unit 60–69: 14 bài | lưới cụm từ Unit 60 (khung từng ô, cụm rẽ góc), khung câu đáp Unit 63, hội thoại điện thoại Unit 69 (khung đôi) | — |
| T11 Language (1) | `T11-review-language-1` | 10:00 | 193–196 (233) | Unit 70–75: 10 bài | sáu tranh và ô chữ NECESSARY Unit 70, ô chữ động từ bất quy tắc Unit 72 (ngang, dọc), bảng in / at / on Unit 74, đoạn văn và trục thời gian Unit 75 | Emma đọc đoạn văn Unit 75 |
| T11 Language (2) | `T11-review-language-2` | 8:44 | 196–198 (234) | Unit 76–80: 11 bài | bảng in / at / on Unit 76, bảng If / When / While Unit 78 (khung ba đoạn), nghĩa của get Unit 80 (khung theo động từ và câu hỏi) | hỏi đáp = ABOUT YOU Unit 80 |

## 6. Việc tiếp theo

1. Đủ video Unit 1–80 (đợt 49, checklist P2-59, P2-84): mỗi unit hai video, bài giảng (mục 5) và nghe – viết (mục 5.9); video
   nghe – viết của mỗi unit tự thêm thẻ từ cho unit đó (mục 5.10). Phiên Review: đủ 11 phiên, 12 video (đợt 50, mục 5.11,
   P2-85).
2. Có CD-ROM thì thêm audio phát âm từng từ (khai thư mục audio trong `files`, như sách có track).
3. Gặp thêm lỗi in trong Answer key thì ghi vào mục 3.3.
