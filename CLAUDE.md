# Quy ước repo

Lộ trình tự học IELTS General Training 3.0 → 5.5 (markdown ở gốc repo), app học một file HTML (`web/`),
và agent nhập sách (`agents/`). Kế hoạch kỹ thuật và checklist: `docs/agent-hoc-tap/`.

## Sửa app

- Sửa `web/app.template.html` hoặc `web/src/book/*`, **không** sửa `web/index.html`, `web/ielts-companion.html`
  hay `01a-giao-an-tung-ngay-giai-doan-1.md` — ba file này do build sinh ra.
- Sau mỗi lần sửa template, mã tab Sách, bất kỳ file `.md` nào hoặc `books/*/book.json`: chạy `python3 web/build.py`
  và commit cả hai bản dựng.
- JS thuần, không framework. Dữ liệu từ người dùng hoặc từ gói sách chỉ hiện bằng `textContent`.
- Thẻ từ (đợt 45): `books/<sách>/lessons/vocab.json` sinh từ cảnh `dictation` (phần 1–2) và `words` của kịch bản video
  (`cd agents && python -m lesson_video vocab ../books/<sách>`; `build` và `prune` tự ghi lại), không sửa tay. Tab Sách (đợt 46,
  người học: "từ vựng cần chia theo unit"): mỗi unit có thẻ hiện thanh "Từ vựng" trong thẻ unit — Học ngẫu nhiên (lịch ôn kiểu
  Anki ở `core.js`, 20 từ mới / ngày mỗi unit) và Xem tất cả; thẻ "Ôn từ vựng" trên trang sách gom thẻ đến hạn của mọi unit;
  trạng thái thẻ ở `vocab` của tiến độ sách (máy chủ: mỗi section một tài liệu) — file 09 mục 5.10.
- Mã chèn vào trang không được chứa chuỗi đóng thẻ `</` (build sẽ báo lỗi).

## Agent nhập sách

- Skill: `.claude/skills/book-ingest/SKILL.md`. Chạy: `cd agents && python -m book_ingest ingest ../books/<sách>`.
- Không sửa tay `book.json` / `plan.json` / `report.md`: sửa `book.yaml` hoặc quyết định trong `work/review.json`
  rồi chạy lại. Đổi model trong `schemas.py` thì chạy `python -m book_ingest schemas`.
- Lộ trình N5 (`books/Genki/`, mẫu `lessons-v1`): trang và track của từng phiên khai ở `book.yaml › refs` (trang in,
  khoảng track `K01-09..K01-23`); mỗi track phải thuộc đúng một phiên. Xem `docs/agent-hoc-tap/07-lo-trinh-n5-tieng-nhat.md`.
- Giai đoạn 0 (`books/book_english_unlimited_a2_elemetary/`, `lessons-v1`): track theo nhãn đĩa (`track: "1.{n}"`), Part 1
  khai hai lần vì trang 49 quét trùng. Xem `docs/agent-hoc-tap/08-giai-doan-0-a1-a2.md`.
- Oxford Word Skills Basic (`books/book_oxford_word_skills_basic/`, `lessons-v1`): một PDF quét khai ba lần (`course-book`,
  `answer-key`, `word-list`) vì thiếu hai trang trắng; tên bước dùng `{title}`. Xem `docs/agent-hoc-tap/09-oxford-word-skills-basic.md`.

## Video bài giảng

- Kịch bản `books/<sách>/lessons/<id>.yaml`; dựng: `cd agents && python -m lesson_video build ../books/<sách>/lessons/<id>.yaml`
  rồi chạy `python3 web/build.py`; nhiều kịch bản thì đưa vào một lệnh kèm `--jobs 4` (đọc lời nhanh gấp đôi, đợt 53). Cần
  ffmpeg và giọng Kokoro (model q8, hoặc `model.onnx` đầy đủ nhanh gấp 2,3 lần — đợt 62 — cùng file giọng ở
  `~/.cache/lesson_video/kokoro/`, xem `agents/README.md`); không có model
  thì công cụ dùng Flite (`libflite1`) — đừng commit video Flite đè video Kokoro. Dựng bản thật luôn thêm `--engine kokoro`
  (đợt 61: một file giọng tải hỏng cũng làm công cụ lặng lẽ đọc bằng Flite; giọng đủ 522 240 byte, lấy từ npm `kokoro-js`).
- Không sửa tay `lessons.json` / `.mp4`. Chữ trên màn hình ở dòng thoại, cách đọc khác (chữ cái, số, tên riêng) ở `say`.
  Bỏ một video: xóa `.yaml` rồi `python -m lesson_video prune ../books/<sách>`.
- Slide mở đầu chỉ ghi tên và vai người nói, không ghi bộ đọc / giọng (đợt 47, người học: "video bỏ những từ Kokoro
  af_heart ... trên video"); dòng chữ dưới video trong app cũng không (`BookCore.lessonMeta`). Video dựng trước đợt 47
  còn dòng này ở slide mở đầu cho tới khi dựng lại.
- Làm video mới: theo quy trình và bảng độ phủ ở `docs/agent-hoc-tap/06-video-bai-giang.md`; xong thì cập nhật bảng đó
  (`python -m lesson_video coverage ../books/<sách> --unit U0x`). Video tiếng Nhật (GENKI): quy trình và bảng độ phủ ở
  file 07 mục 4; cần `misaki[ja]` và phông Noto Sans CJK; từ bài 4 (đợt 75) đủ mọi bài tập, có tranh trong sách (`image`, `box`,
  `clip` ở cảnh `jp`), kịch bản sinh từ `books/Genki/work/scripts/<id>.txt` bằng `gen_jp.py` — sửa `.txt` rồi sinh lại, không sửa tay
  `.yaml` (file 07 mục 4.5, 4.7). Video Giai đoạn 0 (English Unlimited A2): sổ tay từng unit
  ở file 08 mục 6; lời bài nghe chép sẵn ở `work/transcripts/` (`python -m lesson_video transcribe`). Trước khi dựng,
  soát cách đọc bằng `python -m lesson_video phonemes <kịch bản>` (⚠ = lỗi đã gặp, sửa bằng `say`; chữ cái A đứng riêng
  giữa câu — "A G V", "Speaker A" — viết `Eigh`, đợt 52). Người nói chỉ khác một chữ cái: `badge` = chữ trong hình tròn.
- IELTS Target 5.0: 4 video luyện nói thêm mỗi unit (Unit 1–3 đã có) theo khuôn, hồ sơ nhân vật Tom / Emma và danh sách
  chủ đề ở file 06 mục 9. Cảnh "Đến lượt bạn" (`practice`) không dùng `wait`: người học tự tạm dừng video. Từ Unit 5 (đợt
  35), video sách IELTS cũng theo khuôn đáp án hiện sau của Giai đoạn 0 (làm trước, rồi hiện tất cả đáp án và đọc lại;
  test kiểm bằng `_check_answers_after`) — file 06 mục 8.1; Unit 6 (đợt 51, 11 video) ở mục 3c, 8.2; Unit 7 (đợt 52) ở
  mục 3d, 8.3; Unit 8 (đợt 53) ở mục 3e, 8.4; Unit 9 (đợt 54, 12 video) ở mục 3f, 8.5; Unit 10 (đợt 55,
  13 video) ở mục 3g, 8.6; Unit 11 (đợt 56, 13 video) ở mục 3h, 8.7; Unit 12 (đợt 57, 18 video) ở mục 3i, 8.8; Unit 13 (đợt 58,
  17 video) ở mục 3j, 8.9; Unit 14 (đợt 59, 19 video) ở mục 3k, 8.10; Unit 15 (đợt 60,
  28 video) ở mục 3l, 8.11.
  `U03-speaking-1` làm lại theo khuôn này ở đợt 47 (người học: khung cụm từ bài 1B không hiện trong video): khung trong
  sách mà bài tập dùng (cụm từ, gợi ý) phải hiện trên hình — file 06 mục 3.
- Lời luôn hiện (đợt 48, người học: "ko được ẩn transcript … kể cả audio nói cũng phải show transcript", "chỉ tạo lại video
  của unit 4 và về sau thôi"): bỏ `hide_text` ("Listen carefully…"; kịch bản còn dòng này thì báo lỗi); mọi dòng `track` có
  `sub` = phụ đề từng câu, soát ở `books/<sách>/work/subs.json` rồi `python -m lesson_video subs <kịch bản> --write`
  (`--refresh` sau khi sửa `subs.json`; không sửa tay `sub`). Lệnh `subs`, `check` báo ⚠ khi đoạn nghe cắt giữa một câu phụ đề — chữ
  hiện mà không có tiếng (đợt 70) — hoặc hết giữa từ cuối (đợt 72): kéo dài đoạn hoặc tách câu. Test chặn từ Unit 4, English Unlimited A2 mọi unit
  (đợt 74); video IELTS Unit 1–3 chưa dựng lại — file 06 mục 7, file 08 mục 6.10.
- Khung lời dưới video chỉ có 3 dòng (2 nếu có `vi`): câu dài hơn bị cắt "…" — `check` báo ⚠ "dài quá khung lời" (đợt 51),
  tách câu trước khi dựng; test chặn từ Unit 6 — file 06 mục 7. `check` cũng báo ⚠ ký tự phông của slide không có (✓ ✗ ▶ hiện
  thành ô vuông, đợt 53): viết bằng chữ; và câu trả lời của cảnh `qa` chưa mở (đợt 55): thêm `reveal` ở dòng trả lời.
  Câu bảo "Pause the video and …" phải đứng ở cảnh hiện đủ bài cần làm (câu hỏi, câu điền, từ để chọn; đợt 55) — file 06 mục 7.
- Từ Unit 4 (đợt 31), video sách IELTS Target 5.0 và Giai đoạn 0 có hình trong sách ở mọi video, như Oxford Word Skills
  Basic: cảnh `figure` / `image` kèm `box` (khung đỏ), trang nhiều chữ cắt thành dải — file 06 mục 8, file 09 mục 5.3a.
  Thẻ đề, quảng cáo in nghiêng: `image.rotate` (độ, theo chiều kim đồng hồ; `clip`, `box` tính trên trang đã xoay; đợt 56).
- Giai đoạn 0 từ Unit 3 (Unit 5 đợt 32; Unit 6–14 đợt 61–69, đủ sách; Unit 3–4 làm lại đợt 34, người học: "ko bỏ bài và đáp án hiển thị ra sau"): đáp
  án hiện tất cả một lần sau khi làm / đọc / nghe xong (dòng `reveal` đầu tiên mở mọi đáp án, đứng sau `track` để làm hay
  kiểm tra; sau đó chỉ nghe lại từng câu để nhắc, `track` có `focus`), rồi đọc lại đáp án — không để đáp án chỉ lướt qua
  vài giây; không dán nhãn đáp án lên hình lúc đang đọc; cuối mỗi video là cảnh `words` — từ A2 của bài theo bảng từ
  English Profile của sách (`python -m lesson_video wordlist ../books/<sách> --unit U0x`; lần đầu cần xlrd), bốn video của
  unit cùng nhau đủ mọi từ (test kiểm, thêm unit mới vào `A2_ANSWERS_AFTER`) — file 08 mục 6.7, 6.9.
- Video sách phải đủ mọi bài tập trên trang của phiên (đợt 33, người học: "nếu video dưới 10 phút không đủ cover bài trong
  sách thì tăng thêm cho đủ"): 5–10 phút là mức thường, bài cần dài hơn thì video dài hơn; không bỏ bài tập, bài nghe,
  luyện phát âm hay đóng vai để ép dưới 10 phút. Chỉ bỏ bài cần trang không có trong bản quét, ghi ở đầu kịch bản.
  Trước khi dựng, đối chiếu danh sách bài tập của trang sách với kịch bản (file 08 mục 6.1, 6.4).
- Oxford Word Skills Basic: mỗi unit một video 7–10 phút, không `wait` / `echo`, 1–2 phần nói theo chủ đề; khuôn, bảng `say`
  và độ phủ ở file 09 mục 5 (Unit 1–80 đã có, đủ sách; đợt 37 người học: "ko sửa cái cũ"). Phiên Review (đợt 50, người học:
  "làm luôn video của các phiên review"): video `T0n-review-<module>` chữa đủ bài trên các trang Review, 7–15 phút, mỗi phiên
  một video (Language sáu trang: hai video theo unit), `box` nhiều đoạn cho từ rẽ góc trong ô chữ — file 09 mục 5.11. Unit khó (đầu kịch bản ghi `UNIT KHÓ`) tới
  15 phút: thêm ôn tập và luyện nói chung. Đủ mọi bài tập trên trang; câu cuối cảnh `practice` `pause: 1.0`. Mỗi unit có ít nhất một cảnh dùng hình trong sách: cảnh `figure` (khung đỏ theo `box`), `bullets` / `blanks`
  có `image` — file 09 mục 5.3a.
- Khoảng lặng (đợt 36, người học: "video ko nên có pause quá 3 giây nếu có ko có càng tốt"): video mới không có khoảng lặng từ
  3 giây trở lên, tốt nhất là không có. Không dùng `wait`; `pause` + `gap` (+ `scene_gap` ở cuối cảnh) dưới 3 giây (cộng thêm
  khoảng 0,2 giây đuôi lặng của giọng đọc); người học tự tạm dừng. Đo: `taskset -c 0 ffmpeg -nostdin -i <video>.mp4 -vn -af silencedetect=noise=-45dB:d=3 -f null -` (`-vn`: chỉ giải mã tiếng, nhanh gấp 9; `taskset`: một lõi, nhanh gấp 4, đợt 56). Video cũ còn vi phạm: file 04 P2-71.
- Oxford Word Skills Basic, video nghe – viết (đợt 36): mỗi unit thêm `<id>-dictation` khoảng 10 phút (test 9–11), cùng phiên,
  chạy liền, cảnh `dictation`; đủ mọi mục Word list của unit (`work/wordlist.json`; `python -m lesson_video wordlist
  ../books/book_oxford_word_skills_basic --unit U0x --level all` ra 0), thêm từ và câu giao tiếp theo chủ đề. Kịch bản sinh từ
  `work/dictation/units_*.py` bằng `python3 books/book_oxford_word_skills_basic/work/dictation/gen_dictation.py U0x` — sửa
  dữ liệu rồi sinh lại, không sửa tay .yaml — file 09 mục 5.9.

## Kiểm tra trước khi commit

```bash
python3 web/build.py && git diff --stat                 # bản dựng phải khớp nguồn
cd agents && python -m pytest -q && cd ..                 # agent (kể cả hồi quy trên sách thật)
node --test "tests/web/*.test.mjs"                        # hàm thuần của tab Sách
node tests/web/book.e2e.mjs                               # đầu-cuối, cần Playwright
```

## Ghi lại thay đổi

Mỗi đợt triển khai: tick `docs/agent-hoc-tap/04-checklist.md` và ghi chi tiết thêm/sửa/xóa vào
`docs/agent-hoc-tap/05-lich-su-thay-doi.md`.
