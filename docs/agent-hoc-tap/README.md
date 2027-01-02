# Hệ thống agent học tập — kế hoạch triển khai

Kế hoạch hiện thực hóa technical summary *"Hệ thống agent học tập: từ sách đến app học"*
(04/10/2026) trên mã nguồn hiện có của repo: biến bộ IELTS Target 5.0 (PDF + MP3) thành
menu sách và phiên học trong app, rồi dùng lại cho sách khác và các agent sau.

Thư mục này là tài liệu kỹ thuật. Từ đợt 2, `web/build.py` nhúng cả thư mục vào app học: xem ở tab **Kế hoạch**
(nhóm "Agent học tập — checklist và kế hoạch") hoặc từ thẻ "Agent nhập sách" ở tab **Sách**.

| File | Nội dung |
|---|---|
| [01-review-code-hien-tai.md](01-review-code-hien-tai.md) | Kiến trúc app hiện tại, điểm tích hợp, 10 lỗi và rủi ro (B1–B10), ràng buộc kỹ thuật |
| [02-kien-truc-va-hop-dong-du-lieu.md](02-kien-truc-va-hop-dong-du-lieu.md) | Cấu trúc thư mục, schema `book.yaml` / `book.json` / `plan.json` / `review.json` / tiến độ, thuật toán từng bước nhập sách, thiết kế tích hợp từng tab |
| [03-ke-hoach-trien-khai.md](03-ke-hoach-trien-khai.md) | 10 quyết định cần chốt, đường găng theo tuần học, 5 giai đoạn với spike và cổng kiểm tra, chiến lược test, rủi ro |
| [04-checklist.md](04-checklist.md) | Checklist từng task (P0-01 … P4-07) kèm điều kiện đạt và cổng G0–G4 |
| [05-lich-su-thay-doi.md](05-lich-su-thay-doi.md) | Lịch sử từng đợt triển khai: file thêm/sửa/xóa, chỗ làm khác plan, kết quả kiểm thử, việc còn treo |
| [06-video-bai-giang.md](06-video-bai-giang.md) | Video bài giảng (chỉ Course Book): Unit 1–15 phần nào có video (Unit 6 — đợt 51, Unit 7 — đợt 52, Unit 8 — đợt 53, Unit 9 — đợt 54, Unit 10 — đợt 55, Unit 11 — đợt 56, Unit 12 — đợt 57, Unit 13 — đợt 58, Unit 14 — đợt 59, Unit 15 — đợt 60), lịch sử từng video, quy trình, kiểu cảnh, cách đọc và lỗi đã gặp (lời luôn hiện, phụ đề audio — đợt 48; khung trong sách mà bài tập dùng — đợt 47), khung lời dưới video không cắt câu (đợt 51), chữ cái A đọc như mạo từ và hình tròn `badge` (đợt 52), ký tự thiếu phông (đợt 53); video luyện nói thêm (khuôn 4 video mỗi unit, hồ sơ nhân vật Tom / Emma, chủ đề đã dùng — Unit 1–3 đã có); "Đến lượt bạn" không đếm ngược |
| [07-lo-trinh-n5-tieng-nhat.md](07-lo-trinh-n5-tieng-nhat.md) | Lộ trình JLPT N5 với GENKI I: đánh giá bản thiết kế "Genki I × IELTS Target 5.0", chỗ đã sửa, 78 phiên với trang và track của từng phần, video tiếng Nhật (Unit 0: bảy video 7–10 phút có tô sáng chữ đang đọc, không đếm ngược; bài 1–3: bốn video kỹ năng mỗi bài), kế hoạch bài 4–12 |
| [08-giai-doan-0-a1-a2.md](08-giai-doan-0-a1-a2.md) | Giai đoạn 0 trước lộ trình IELTS: vì sao chọn English Unlimited, 79 phiên của cuốn A2, cách dò trang và track (OCR nhãn cam, đối chiếu Teacher's Book), mốc A2 Key, cuốn A1 đang chờ sách, kế hoạch video |
| [09-oxford-word-skills-basic.md](09-oxford-word-skills-basic.md) | Sách từ vựng A1–A2 học song song: đánh giá sách, 92 phiên (80 unit, 11 module, mỗi phiên 30 phút), dò trang bản quét thiếu hai trang, Answer key in nhầm, khuôn video 7–10 phút không đếm ngược có 1–2 phần nói, unit khó tới 15 phút có ôn tập và luyện nói chung, hình trong sách có khung đỏ (Unit 1–80 đã có), video nghe – viết 10 phút mỗi unit đủ từ của Word list, module Everyday life (đợt 37), Food and drink (đợt 38), Getting around (đợt 39), Places (đợt 40), Study and work (đợt 41), Hobbies and interests (đợt 42, Unit 48–53), Holidays (đợt 43, Unit 54–59), Social English (đợt 44, Unit 60–69), Language (đợt 49, từ Unit 70), thẻ từ ôn kiểu Anki trong tab Sách, mỗi unit một bộ (đợt 45–46), video chữa bài phiên Review (đợt 50) |

## Trạng thái

**Đợt 1 (04/10/2026):** agent nhập sách `agents/book_ingest` đã chạy trên IELTS Target 5.0 (120 phiên, 59 track,
27 đoạn PDF) và app có tab **Sách** để học theo lộ trình.

**Đợt 2 (04/10/2026):** tab Sách có màn danh sách sách (trình độ, thời lượng, số tháng học xong) và màn chi tiết để
chọn học bất kỳ unit nào; bộ tài liệu này xem được ngay trong app (tab Kế hoạch). Chi tiết ở file 05; việc còn lại
tick ở file 04.

**Đợt 3 (05/10/2026):** công cụ `agents/lesson_video` dựng video bài giảng từ kịch bản hai người nói (giọng Flite miễn
phí); hai video Unit 1 Speaking 1 và 2 gắn vào Unit 1 trong tab Sách.

**Đợt 4 (05/10/2026):** video đọc bằng giọng Kokoro-82M (bản q8) — Emma `af_heart`, Tom `am_michael` (giọng Mỹ, người dùng chọn qua video mẫu); Flite giữ làm dự phòng.

**Đợt 5 (06/10/2026):** thêm hai video Unit 1 Writing 1 và 2, mỗi video có thư mẫu đọc thành tiếng.

**Đợt 6 (06/10/2026):** video Unit 1 Writing 3 (giải bài A, B, C, thư mẫu); Workbook chưa có trong bộ sách nên chưa giải đề Workbook trang 6.

**Đợt 7 (06/10/2026):** video Unit 1 Vocabulary 1–3 (đáp án và thêm ví dụ); thẻ unit hiện mục lục video theo từng phần.

**Đợt 8 (06/10/2026):** sửa nút phóng to / thu nhỏ của trình xem trang sách (50%–300%, nhãn mức phóng, phím tắt).

**Đợt 9 (06/10/2026):** video Unit 1 Consolidation, Exam practice Listening và Reading — Unit 1 có 9 video; hồ sơ
video bài giảng (file 06) làm căn cứ cho Unit 2.

**Đợt 10 (06/10/2026):** 12 video Unit 2 cho mọi phần có trang sách, lần đầu phát file nghe của sách trong video
(Listening) và tô từ khóa khi dạy dò tìm (Reading); hồ sơ video (file 06) thêm Unit 2 và kế hoạch Unit 3.

**Đợt 11 (06/10/2026):** video Unit 1 Listening và Reading — Unit 1 (13 video) và Unit 2 (12 video) đủ video cho
mọi phần có trang trong Course Book; bỏ Workbook (bộ sách không có), chỉ làm Course Book.

**Đợt 12 (07/10/2026):** 11 video Unit 3 — Unit 1–3 đủ video cho mọi phần có trang trong Course Book (36 video);
hồ sơ video (file 06) thêm Unit 3 và kế hoạch Unit 4.

**Đợt 13 (07/10/2026):** nghe / xem lặp lại trong tab Sách:
- lặp một bài hoặc cả danh sách;
- hẹn giờ dừng;
- đếm thời gian nghe trong ngày;
- lặp đoạn A–B và lặp chương trên video.

**Đợt 14 (19/10/2026):** 4 video luyện nói thêm cho Unit 1 (khoảng 35 phút, 115 cặp hỏi – đáp):
- Tom và Emma hỏi đáp qua lại về các chủ đề của Unit 1;
- 4 buổi thi thử Speaking, hai người thay nhau làm giám khảo;
- không có khoảng lặng chờ, người học tự tạm dừng video để nói.

Công cụ dựng video có thêm cảnh `shadow` và dòng `echo` (khoảng lặng để nhắc lại).

**Đợt 15 (25/10/2026):** lộ trình **tiếng Nhật JLPT N5** với GENKI I (3rd Edition) trong tab Sách:
- 78 phiên, mỗi phiên mở đúng trang Textbook / Workbook và đúng track audio của phần đó;
- 15 video bài 1–5, dựng lại từ bản thiết kế "Genki I × IELTS Target 5.0" sau khi đánh giá và sửa nội dung;
- công cụ dựng video đọc được tiếng Nhật (giọng `jf_alpha`, furigana, tự kiểm tra cách đọc). Chi tiết ở file 07.

**Đợt 16 (25/10/2026):** GENKI bài 1–3 có **12 video 5–10 phút**, mỗi bài bốn video, thay cho 9 tập ngắn cũ:
- Speaking và Writing làm trước, rồi Listening (phát audio hội thoại gốc của sách) và Reading (bài tập 読み書き);
- mỗi video gắn vào đúng phiên luyện kỹ năng đó: Hội thoại & từ vựng, Part B, Part C, Đọc – viết;
- cảnh tiếng Nhật có nhiều thẻ, phát được file nghe của sách và có thẻ đố. Lệnh `prune` bỏ video không còn kịch bản.

**Đợt 17 (26/10/2026):** Unit 0 của GENKI có **5 video** để người chưa biết gì tiếng Nhật học không cần mở sách:
- phiên Hệ chữ: Hiragana 1 (46 chữ), Hiragana 2 (゛゜, âm ghép, っ, trường âm), Katakana & chữ Hán;
- phiên Chào hỏi & số đếm: Greetings, Numbers;
- video có đủ bảng chữ, mẹo phát âm cho người Việt, audio gốc của sách và bài đố có đáp án;
- thẻ tiếng Nhật xuống dòng được bằng `\n`, nên bảng chữ hiện thành bảng như trong sách.

**Đợt 18 (26/10/2026):** **Giai đoạn 0** cho người học lại từ đầu hoặc dưới band 3.0, đứng trước tuần 1 trong nhóm IELTS:
- English Unlimited A2 Elementary: 79 phiên (16 tuần), mỗi phiên mở đúng trang Coursebook, track audio và trang đáp án
  Teacher's Book;
- sau Unit 4, 9, 14 có một phiên ôn với bài nghe Achievement test; cuối sách là đề mẫu A2 Key để quyết định sang
  Giai đoạn 1;
- thẻ A1 Starter đứng trước, chỉ có mục tiêu: repo chưa có sách này. Chi tiết ở file 08.

**Đợt 26 (02/11/2026):** sách từ vựng **Oxford Word Skills Basic** (A1–A2) vào tab Sách, học song song với giáo trình chính:
- 92 phiên 30 phút (80 unit, 11 phiên Review, Starter unit); mỗi phiên mở đúng trang sách và trang Answer key của unit;
- 7 video Unit 1–7 (module Basic English), mỗi video 7–10 phút, không đếm ngược, có 1–2 phần luyện nói theo chủ đề và
  phần "Nghe và viết". Chi tiết ở file 09.

**Đợt 27 (02/11/2026):** GENKI Unit 0 gom 19 video ngắn thành 7 video 7–10 phút, bỏ đếm ngược. Chi tiết ở file 07.

**Đợt 28 (02/11/2026):** trên màn hình rộng, nội dung trải hết bề ngang bên phải menu; video bài giảng to hơn nhưng vừa
màn hình.

**Đợt 29 (03/11/2026):** Oxford Word Skills Basic module People, **9 video Unit 8–16** (1:22:54):
- unit khó (gia đình, tả người, tính cách, cảm xúc) dài tới 15 phút: thêm ôn tập và luyện nói chung với bài nói mẫu Part 2;
- **hình trong sách** hiện ngay trong video (sơ đồ gia đình, tranh động từ, phiếu mẫu, bảng từ, tranh cảm xúc…), khung đỏ
  chỉ đúng chỗ đang giảng. Chi tiết ở file 09 mục 5.

**Đợt 30 (03/11/2026):** Unit 1–7 của Oxford Word Skills Basic cũng có hình trong sách (bảng số, đồng hồ, bảng ngày –
tháng, ảnh bốn mùa, bảng quốc tịch, bản đồ, tranh lớp học, bảng hỏi – đáp về từ…). Nay cả 16 video đều có hình.

**Đợt 31 (05/11/2026):** Unit 4 có video, mọi video có hình trong sách và khung đỏ như Oxford Word Skills Basic:
- IELTS Target 5.0 Unit 4 · Achievements: 11 video (1:16:50), đủ sáu phần của Course Book; chưa có 4 video luyện nói thêm;
- Giai đoạn 0 (English Unlimited A2) Unit 4 · Changes: 4 video (32:45). Chi tiết ở file 06 và file 08.

**Đợt 32 (09/11/2026):** Giai đoạn 0 Unit 5 · Your space có 4 video (33:05). Từ unit này đáp án hiện tất cả một lần sau
khi đọc / nghe xong, và cuối mỗi video có bảng từ A2 của bài lấy từ bảng từ English Profile của sách (lệnh `lesson_video
wordlist`). Chi tiết ở file 08 mục 6.9.

**Đợt 33 (10/11/2026):** người học muốn video đủ mọi bài trong sách, dài hơn 10 phút nếu cần. Unit 5 làm lại: thêm các bài đã
bỏ (bài 5.2 có thêm phần trọng âm câu với audio 2.6, đóng vai trông nhà…), 4 video 45:30. Từ nay không bỏ bài để giữ dưới 10
phút (file 08 mục 6.1).

**Đợt 34 (10/11/2026):** Giai đoạn 0 Unit 3–4 làm lại theo khuôn của Unit 5 (8 video, 1:26:13): đủ mọi bài trong sách, làm
trước rồi mới hiện tất cả đáp án một lần, không còn nhãn đáp án trên hình lúc đang đọc, bảng từ A2 cuối mỗi video. Intro và
Unit 1–2 chưa làm lại (file 08 mục 5).

**Đợt 35 (20/11/2026):** IELTS Target 5.0 Unit 5 · Thoughts có 11 video (1:16:34) cho đủ sáu phần của Course Book, có hình
trong sách. Từ unit này video IELTS cũng làm trước rồi mới hiện tất cả đáp án như Giai đoạn 0 (file 06 mục 8.1). IELTS Target
5.0 nay có 70 video.

**Đợt 36 (22/11/2026):** Oxford Word Skills Basic: mỗi unit 1–16 thêm **một video nghe – viết khoảng 10 phút** (2:42:38),
chạy liền để người học tự tạm dừng và viết: mọi từ của unit trong Word list cuối sách (OCR thành `work/wordlist.json`), từ
thêm theo chủ đề và câu giao tiếp (file 09 mục 5.9). Sách nay có 32 video.

**Đợt 37 (23/11/2026):** Oxford Word Skills Basic module **Everyday life** (Unit 17–23): mỗi unit một video bài giảng
(1:07:37 cả 7 video; unit khó 17, 19, 22 có ôn tập và Part 2) và một video nghe – viết (1:06:58); đủ mọi bài tập trong
sách, hình trong sách ở mọi video, không có khoảng lặng từ 3 giây. Word list thêm 246 mục. Sách nay có 46 video (file 09 mục 5.7).

**Đợt 38 (24/11/2026):** Oxford Word Skills Basic module **Food and drink** (Unit 24–28): mỗi unit một video bài giảng
(48:22 cả 5 video; unit khó 26, 28 có đóng vai, ôn tập và Part 2) và một video nghe – viết (50:14); đủ mọi bài tập
trong sách, hình trong sách ở mọi video, không có khoảng lặng từ 3 giây. Word list thêm 184 mục. Sách nay có 56 video (file 09
mục 5.7).

**Đợt 39 (24/11/2026):** Oxford Word Skills Basic module **Getting around** (Unit 29–33): mỗi unit một video bài giảng
(48:26 cả 5 video; unit khó 30, 32 có ôn tập và Part 2) và một video nghe – viết (50:21); đủ mọi bài tập trong sách,
hình trong sách ở mọi video, không có khoảng lặng từ 3 giây. Word list thêm 127 mục. Sách nay có 66 video (file 09 mục 5.7).

**Đợt 40 (25/11/2026):** Oxford Word Skills Basic module **Places** (Unit 34–41): mỗi unit một video bài giảng
(1:17:38 cả 8 video; unit khó 35, 38, 39 có ôn tập và Part 2) và một video nghe – viết (1:17:29); đủ mọi bài tập trong
sách, hình trong sách ở mọi video, không có khoảng lặng từ 3 giây. Word list thêm 271 mục. Sách nay có 82 video (file 09 mục 5.7).

**Đợt 41 (25/11/2026):** Oxford Word Skills Basic module **Study and work** (Unit 42–47): mỗi unit một video bài giảng
(1:03:57 cả 6 video; unit khó 42, 43, 45 có ôn tập và Part 2) và một video nghe – viết (1:00:01); đủ mọi bài tập trong
sách, hình trong sách ở mọi video, không có khoảng lặng từ 3 giây. Word list thêm 235 mục. Sách nay có 94 video (file 09 mục 5.7).

**Đợt 42 (25–26/11/2026):** Oxford Word Skills Basic module **Hobbies and interests** (Unit 48–53), đưa lên `main` từng
unit: xong Unit 48–53 — mỗi unit một video bài giảng (1:06:52 cả 6 video; unit khó 48, 49, 50, 52, 53 có ôn tập và Part
2) và một video nghe – viết (57:49); đủ mọi bài tập trong sách, hình trong sách ở mọi video, không có khoảng lặng từ 3
giây. Word list thêm 191 mục (cả module). Sách nay có 106 video (file 09 mục 5.7).

**Đợt 43 (29/11/2026):** Oxford Word Skills Basic module **Holidays** (Unit 54–59), đưa lên `main` từng unit: xong Unit
54–59 — mỗi unit một video bài giảng (1:01:25 cả 6 video; unit khó 55, 56, 59 có ôn tập và luyện nói chung) và một video
nghe – viết (58:04); đủ mọi bài tập trong sách, hình trong sách ở mọi video, không có khoảng lặng từ 3 giây. Word list
thêm 172 mục (cả module). Sách nay có 118 video (file 09 mục 5.7).

**Đợt 44 (29/11/2026):** Oxford Word Skills Basic module **Social English** (Unit 60–69), đưa lên `main` từng unit: xong
Unit 60–69 — mỗi unit một video bài giảng (1:35:28 cả 10 video; unit khó 60, 62, 63, 66, 69 có ôn tập và luyện nói
chung) và một video nghe – viết (1:36:14); đủ mọi bài tập trong sách, hình trong sách ở mọi video, không có khoảng lặng
từ 3 giây. Word list thêm 225 mục (cả module). Sách nay có 138 video (file 09 mục 5.7).

**Đợt 45 (01/12/2026):** **Thẻ từ vựng kiểu Anki** trong tab Sách: mỗi module có thẻ hiện thanh "Từ vựng" với hai nút
*Học ngẫu nhiên* (thẻ đến hạn và tối đa 20 từ mới mỗi ngày, trộn ngẫu nhiên, chấm Lại / Khó / Được / Dễ theo lịch ôn như
Anki) và *Xem tất cả* (danh sách theo unit, ẩn nghĩa để tự kiểm tra). Thẻ lấy từ video nghe – viết và cảnh từ A2 bằng lệnh
mới `python -m lesson_video vocab`: Oxford Word Skills Basic 3254 thẻ (10 module), English Unlimited A2 101 thẻ. Trạng thái
thẻ đồng bộ ở mỗi module một tài liệu riêng (file 09 mục 5.10).

**Đợt 46 (01/12/2026):** Thẻ từ **chia theo unit** thay vì gộp theo module (người học: "từ vựng cần chia theo unit đang group
lại theo module"): thanh "Từ vựng" (Học ngẫu nhiên, Xem tất cả) nằm trong thẻ từng unit, 40–56 từ một unit; thẻ "Ôn từ
vựng" trên trang sách gom thẻ đến hạn của mọi unit để ôn mỗi ngày (file 09 mục 5.10).

**Đợt 47 (03/12/2026):** Làm lại video IELTS **Unit 3 · Speaking 1** (người học: "review lại unit 3 speaking 1 trong video ko
show box này"): khung cụm từ bài 1B hiện lúc giảng và lúc "Đến lượt bạn", hình trong sách ở mọi bài, đáp án hiện sau, không
đếm ngược. Slide mở đầu và dòng chữ dưới video không còn ghi bộ đọc / giọng ("Kokoro af_heart") — file 06 mục 3.

**Đợt 48 (03/12/2026):** Video **luôn hiện lời** (người học: "ko được ẩn transcript luôn show transcript của người nói kể cả
audio nói cũng phải show transcript ra luôn", "chỉ tạo lại video của unit 4 và về sau thôi"): bỏ chế độ giấu lời "Listen
carefully…" (`hide_text`); lúc phát audio của sách, thanh phụ đề hiện câu đang nói (`sub`, lệnh `lesson_video subs`, phụ đề
đã soát ở `work/subs.json`). Dựng lại 17 video Unit 4–5 (IELTS Target 5.0 và English Unlimited A2); mục xử lý lỗi và test
chặn tái phạm — file 06 mục 7, file 08 mục 6.10.

**Đợt 49 (04/12/2026):** Oxford Word Skills Basic module **Language** (Unit 70–80), module cuối của sách, đưa lên `main` từng
unit (người học: "complete module cuối của sách oxford basic xong rồi commit push main luôn"): xong cả module — mỗi unit một
video bài giảng (9:09; 12:04; 11:50; 10:42; 8:28; 11:24; 10:48; 8:19; 11:29; 10:56; 8:20 — Unit 71–73, 75, 76, 78, 79 là unit
khó) và một video nghe – viết (10:13; 10:11; 9:57; 9:31; 10:09; 9:53; 9:41; 10:10; 9:55; 9:39; 9:34); đủ mọi bài tập trong sách,
hình trong sách, không có khoảng lặng từ 3 giây. Word list thêm 166 mục (hết Word list cuối sách). Sách nay đủ video Unit 1–80:
160 video, 3739 thẻ từ (file 09 mục 5.7, 5.10).

**Đợt 50 (05/12/2026):** Oxford Word Skills Basic: **video cho các phiên Review** cuối mỗi module (người học: "làm luôn video của
các phiên review, xong rồi commit push luôn"), đưa lên `main` từng đợt nhỏ. Mỗi video chữa đủ mọi bài trên các trang Review theo
Answer key to review units, có hình trong sách (ô chữ, lưới chữ, tranh — khung đỏ, từ rẽ góc thì khung nhiều đoạn), cuối video
Tom ↔ Emma hỏi đáp và "Đến lượt bạn"; mỗi phiên một video 7–15 phút (Language sáu trang: hai video), không có khoảng lặng
từ 3 giây — đủ 11 phiên, 12 video — file 09 mục 5.11.

**Đợt 51 (18/12/2026):** IELTS Target 5.0 **Unit 6 · Place** (người học: "tiếp tục video cho ielts 5 book unit tiếp theo,
xong rồi push main luôn"): 11 video, đưa lên `main` từng phần, theo khuôn Unit 5: hình trong sách ở mọi video, đáp án hiện
sau, lời luôn hiện (phụ đề Track 61–66), không có khoảng lặng từ 3 giây. Đã lên: Speaking & Vocabulary (9:36; 9:49),
Listening (11:42; 13:03), Reading (10:35; 7:24), Writing (5:36; 7:24), Consolidation (9:35), Exam practice: Listening (9:52;
7:58). Công cụ: `check` báo câu bị cắt "…" ở khung lời dưới video; slide mở đầu nhiều người nói không cắt tên — file 06 mục
3c, 7, 8.2.

**Đợt 52 (19/12/2026):** IELTS Target 5.0 **Unit 7 · Movement** (người học: "tiếp tục xong rồi push luôn"): 11 video, đưa lên
`main` từng phần, theo khuôn Unit 6: hình trong sách ở mọi video, đáp án hiện sau, lời luôn hiện (phụ đề Track 76–79), không có
khoảng lặng từ 3 giây. Đã lên: Speaking & Vocabulary (8:27; 14:01), Listening (11:43; 13:06), Reading (8:35; 12:42), Writing
(7:12; 5:28), Consolidation (7:55), Exam practice: Reading (8:14; 6:08) — đủ 11 video. Công cụ:
`phonemes` đánh ⚠ chữ cái A đứng riêng giữa câu (Kokoro đọc như mạo từ); người nói có `badge` = chữ trong hình tròn (Speaker
A–E) — file 06 mục 3d, 7, 8.3.

**Đợt 53 (23/12/2026):** IELTS Target 5.0 **Unit 8 · Time** (người học: "tiếp tục unit 8"): 11 video, đưa lên `main` từng
phần, theo khuôn Unit 7: hình trong sách ở mọi video, đáp án hiện sau, lời luôn hiện (phụ đề Track 84–86), không có khoảng
lặng từ 3 giây. Đã lên: Speaking & Vocabulary (9:17; 12:04), Listening (10:13; 11:35), Reading (11:10; 8:04), Writing
(7:01; 6:15), Consolidation (8:27), Exam practice: Writing (6:06; 5:22) — đủ 11 video. Công cụ: `check` đánh ⚠ ký tự mà
phông của slide không có (✓ ✗ hiện thành ô vuông), `phonemes` đánh ⚠ "Mm" đọc thành em-em và động từ record đọc như danh
từ — file 06 mục 3e, 7, 8.4.

**Đợt 54 (23/12/2026):** IELTS Target 5.0 **Unit 9 · Money** (người học: "tiếp tục unit 9, xong tới đâu push main tới
đó"): 12 video, đưa lên `main` từng phần, theo khuôn Unit 8: hình trong sách ở mọi video, đáp án hiện sau, lời luôn hiện
(phụ đề Track 92–96), không có khoảng lặng từ 3 giây. Đã lên: Speaking & Vocabulary (9:53; 8:44), Listening (10:39; 6:59;
11:35), Reading (10:37; 11:09), Writing (7:35; 6:42), Consolidation (7:44), Exam practice: Listening (11:00; 7:40) — đủ 12
video. File 06 mục 3f, 8.5.

**Đợt 55 (23–24/12/2026):** IELTS Target 5.0 **Unit 10 · Feelings** (người học: "tiếp tục"): 13 video, đưa lên `main` từng
phần, theo khuôn Unit 9: hình trong sách ở mọi video, đáp án hiện sau, lời luôn hiện (phụ đề Track 106–110), không có
khoảng lặng từ 3 giây. Đã lên: Speaking & Vocabulary (8:21; 8:30; 6:31), Listening (11:47; 10:28; 13:00), Reading (10:32;
8:58), Writing (8:20; 8:35), Consolidation (9:49), Exam practice: Reading (7:28; 5:49) — đủ 13 video, hết các unit của
Section 2. File 06 mục 3g, 8.6.

**Đợt 56 (24/12/2026):** IELTS Target 5.0 **Unit 11 · Health** (người học: "Làm Unit 11"): 13 video, đưa lên `main` từng
phần, theo khuôn Unit 10: hình trong sách ở mọi video, đáp án hiện sau, lời luôn hiện (phụ đề Track 121, 122), không có
khoảng lặng từ 3 giây; `image.rotate` xoay thẳng thẻ đề, quảng cáo in nghiêng. Đã lên: Speaking & Vocabulary (7:22; 8:00;
7:41), Listening (9:19; 9:09), Reading (7:51; 8:29), Writing (6:28; 6:48), Consolidation (8:49; 6:42), Exam practice:
Writing (8:10; 7:16) — đủ 13 video. File 06 mục 3h, 8.7.

**Đợt 57 (25/12/2026):** IELTS Target 5.0 **Unit 12 · Nature** (người học: "Làm Unit 12"): 18 video, đưa lên `main` từng
phần, theo khuôn Unit 11: hình trong sách ở mọi video, đáp án hiện sau, lời luôn hiện (phụ đề Track 128–133), không có
khoảng lặng từ 3 giây. Đã lên: Speaking & Vocabulary (7:29; 6:33; 7:57), Listening (9:54; 11:35; 7:57; 9:29), Reading
(6:51; 7:45; 7:57), Writing (6:48; 7:37; 7:19), Consolidation (6:58; 6:56), Exam practice: Listening (7:34; 7:12; 7:03) —
đủ 18 video. File 06 mục 3i, 8.8.

**Đợt 58 (25–26/12/2026):** IELTS Target 5.0 **Unit 13 · Construction** (người học: "tiếp tục"): 17 video, đưa lên `main`
từng phần, theo khuôn Unit 12: hình trong sách ở mọi video, đáp án hiện sau, lời luôn hiện (phụ đề Track 143, 144), không
có khoảng lặng từ 3 giây. Đã lên: Speaking & Vocabulary (6:15; 5:28; 5:12; 7:03), Listening (5:07; 8:40; 10:17), Reading
(7:40; 9:36; 6:25), Writing (5:53; 6:35; 8:03), Consolidation (6:00; 5:16), Exam practice: Reading (7:52; 6:27) — đủ 17
video. File 06 mục 3j, 8.9.

**Đợt 59 (26/12/2026):** IELTS Target 5.0 **Unit 14 · Technology** (người học: "Làm Unit 14"): 19 video, đưa lên `main`
từng phần, theo khuôn Unit 13: hình trong sách ở mọi video, đáp án hiện sau, lời luôn hiện (phụ đề Track 150–152), không
có khoảng lặng từ 3 giây. Đã lên: Speaking & Vocabulary (6:05; 5:14; 5:03; 7:36), Listening (5:18; 7:41; 9:18; 8:33),
Reading (6:31; 6:56; 7:19; 5:25), Writing (6:35; 6:17; 5:28), Consolidation (5:18; 5:25), Exam practice: Writing (5:37;
5:22) — đủ 19 video. File 06 mục 3k, 8.10.

**Đợt 60 (31/12/2026):** IELTS Target 5.0 **Unit 15 · Society** (người học: "tiếp tục"): 28 video, đưa lên `main` từng
phần, theo khuôn Unit 14: hình trong sách ở mọi video, đáp án hiện sau, lời luôn hiện (phụ đề Track 157–159), không có
khoảng lặng từ 3 giây. Đã lên: Speaking & Vocabulary (6:26; 5:26; 5:31; 5:41; 6:26), Listening (8:58; 5:24; 6:45; 6:37;
6:44), Reading (5:20; 6:29; 5:51; 5:13; 5:14), Writing (5:05; 5:37; 5:32; 5:51), Consolidation (5:07; 5:05; 5:16), Exam
practice: Listening (5:58; 6:11), Exam practice: Reading (7:02; 5:10), Exam practice: Writing (5:22; 6:30) — đủ 28 video,
xong mười lăm unit của sách. File 06 mục 3l, 8.11.

**Đợt 61 (02/01/2027):** Giai đoạn 0 (English Unlimited A2) **Unit 6 · What would you like?** (người học: "làm video tiếp
theo sách unlimited"): 4 video, 52:05 — 6.1 mua sắm (18:18), 6.2 rau quả lạ và danh từ đếm được (12:50), Target gọi món (8:38),
Explore this / that, từ điển, lời nhắn ngắn (12:18). Đủ mọi bài trên trang, hình trong sách, đáp án hiện sau, phụ đề audio
2.15–2.20, 44 từ A2. File 08 mục 6.8.

**Đợt 62 (02/01/2027):** Giai đoạn 0 (English Unlimited A2) **Unit 7 · Work-life balance** (người học: "tiếp tục cho đến hết cuốn sách"): 4 video,
51:12 — Reading · So what do you do all day? jobs, study subjects, how you spend your time (15:28); Listening · I'm just watching the news (13:09); Speaking · Explain what you do (8:50); Explore Speaking · of, different workplaces, saying you're not sure about facts and numbers (13:46). Phụ đề audio 2.23–2.32, 32 từ A2. File 08 mục 6.8.

**Đợt 63 (02/01/2027):** Giai đoạn 0 (English Unlimited A2) **Unit 8 · What's she like?** (người học: "tiếp tục cho đến hết cuốn sách"): 4 video,
47:55 — Listening · Family and friends (14:21); Reading · Fashion sense (11:12); Speaking · Describe someone you admire (10:28); Explore Writing · like, reading phonemic script, a web posting giving your opinion (11:55). Phụ đề audio 2.35–2.44, 18 từ A2. File 08 mục 6.8.

**Đợt 64 (02/01/2027):** Giai đoạn 0 (English Unlimited A2) **Unit 9 · Getting around** (người học: "tiếp tục cho đến hết cuốn sách"): 4 video,
53:54 — Listening · How do you get there? transport, getting information, sentence stress (16:06); Reading · King of the road (11:28); Speaking · Buy a ticket (8:45); Explore Speaking · get, transport culture, checking and correcting information (17:34). Phụ đề audio 2.47–2.55, 32 từ A2. File 08 mục 6.8.

**Đợt 65 (02/01/2027):** Giai đoạn 0 (English Unlimited A2) **Unit 10 · Getting together** (người học: "tiếp tục cho đến hết cuốn sách"): 4 video,
46:51 — Reading · World cinema (13:24); Listening · What are you doing tonight? texts, a phone call, future arrangements (11:20); Speaking · Arrange a film night (7:08); Explore Writing · about, vowel symbols, invitations, replies and thank-you notes (15:00). Phụ đề audio 3.1–3.10, 14 từ A2. File 08 mục 6.8.

**Đợt 66 (02/01/2027):** Giai đoạn 0 (English Unlimited A2) **Unit 11 · Journeys** (người học: "tiếp tục cho đến hết cuốn sách"): 4 video,
46:31 — Listening · At the airport (13:50); Reading · A traveller's tale (13:29); Speaking · Describe a journey (9:01); Explore Speaking · at, saying sorry, keeping a conversation going (10:11). Phụ đề audio 3.14–3.23, 20 từ A2. File 08 mục 6.8.

**Đợt 67 (02/01/2027):** Giai đoạn 0 (English Unlimited A2) **Unit 12 · Are you OK?** (người học: "tiếp tục cho đến hết cuốn sách"): 4 video,
43:47 — Listening · The body and health, at the pharmacy, instructions on medicines (12:30); Reading · Home remedies, giving advice, if you get stomach ache … (11:25); Speaking · Give advice (6:01); Explore Writing · take, learning collocations, emails and notes saying sorry (13:51). Phụ đề audio 3.27–3.35, 33 từ A2. File 08 mục 6.8.

**Đợt 68 (02/01/2027):** Giai đoạn 0 (English Unlimited A2) **Unit 13 · Experiences** (người học: "tiếp tục cho đến hết cuốn sách"): 4 video,
51:45 — Reading · I've never … (12:10); Listening · Great places (15:22); Speaking · Get information and recommendations (8:46); Explore Speaking · thing, your experiences, starting and finishing conversations (15:27). Phụ đề audio 3.38–3.46, 20 từ A2. File 08 mục 6.8.

**Đợt 69 (02/01/2027):** Giai đoạn 0 (English Unlimited A2) **Unit 14 · Choices** (người học: "tiếp tục cho đến hết cuốn sách"): 4 video,
50:50 — Reading · Exercising your brain (9:50); Listening · Barry Cox (15:18); Speaking · Plan a weekend break (10:27); Explore Writing · really, ways to learn languages, an email to an old friend (15:15). Phụ đề audio 3.50–3.57, 13 từ A2. File 08 mục 6.8.

**Đợt 70 (02/01/2027):** soát lại cuốn English Unlimited A2 sau khi đủ 59 video: phụ đề khớp tiếng ở cả 812 đoạn nghe (tách câu,
dựng lại 8 video), thêm bài Explore Speaking 4b còn sót ở Unit 13; lệnh `subs` cảnh báo đoạn nghe cắt giữa một câu. File 08 mục 6.10.

**Đợt 71 (02/01/2027):** làm lại 3 video Intro của English Unlimited A2 theo khuôn mới (người học: "làm lại luôn rồi tiếp tục unit khác"): 24:50, đủ bài
trên trang, hình trong sách, đáp án hiện sau, phụ đề 1.1–1.6, 7 từ A2. File 08 mục 6.8.

**Đợt 72 (02/01/2027):** làm lại 4 video Unit 1 của English Unlimited A2 theo khuôn mới (người học: "làm lại luôn rồi tiếp tục unit khác"): 45:09, đủ bài
trên trang, hình trong sách, đáp án hiện sau, phụ đề 1.7–1.19, 27 từ A2. File 08 mục 6.8.

**Đợt 73 (02/01/2027):** làm lại 4 video Unit 2 của English Unlimited A2 theo khuôn mới (người học: "làm lại luôn rồi tiếp tục unit khác"): 44:43, đủ bài
trên trang, hình trong sách, đáp án hiện sau, phụ đề 1.21–1.26, 31 từ A2. File 08 mục 6.8.

**Đợt 74 (02/01/2027):** làm lại 4 video Unit 3 của English Unlimited A2 theo khuôn mới (người học: "làm lại luôn rồi tiếp tục unit khác"): 42:44, đủ bài
trên trang, hình trong sách, đáp án hiện sau, phụ đề 1.31–1.42, 11 từ A2. File 08 mục 6.8.

**Đợt 75 (02/01/2027):** GENKI bài 4 · The First Date có **6 video đủ mọi bài tập** (58:24), thay ba tập ngắn:
- Listening (67 từ, ba hội thoại), Speaking 1–3 (ngữ pháp 1–8 và mọi bài 練習), Writing (ôn tập, ngày tháng, tả khu phố), Reading (14 chữ
  Hán, bài đọc);
- thẻ tiếng Nhật có tranh trong sách, khung đỏ ở chỗ đang nói tới; audio gốc của mọi bài luyện. Chi tiết ở file 07 mục 4.

## Tóm tắt trong năm dòng

1. **Sửa trước khi xây:** tầng đồng bộ hiện tại có lỗi trộn dữ liệu giữa người chưa đặt tên và
   mất thay đổi khi hai máy cùng ghi (B1–B3) — sửa ở Giai đoạn 0, trước khi thêm dữ liệu sách.
2. **Pipeline nhập sách** là CLI Python chạy trên máy cá nhân, mỗi bước một file kết quả (chạy
   tiếp được), AI chỉ ở bước đọc mục lục và nghe audio không tên; LangGraph bọc lại ở Giai đoạn 4.
3. **App** giữ nguyên kiến trúc một file JS thuần, thêm tab Sách và màn hình Phiên học; file sách
   nằm trong IndexedDB của trình duyệt, tiến độ đồng bộ ở tài liệu riêng.
4. **Chế độ không gói** cho phép học Target 5.0 đúng lịch từ tuần 6 ngay cả khi pipeline chưa xong.
5. **Bản quyền:** repo chỉ có code, schema, skill; `.gitignore` và CI chặn file sách từ ngày đầu.

## Việc làm ngay

1. Đọc mục 2 file 03 và chốt D1–D10 (hoặc đồng ý mặc định).
2. Báo người học đang ở tuần mấy để chọn thứ tự ở mục 3 file 03.
3. Khi có script inventory (P0-15), chạy trên máy có bộ sách và gửi kết quả — kết quả không chứa nội dung sách.
