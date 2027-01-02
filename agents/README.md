# agents/ — agent nhập sách

`book_ingest` biến một bộ sách (PDF + audio) thành ba file mà app học đọc được:

| File | Nội dung |
|---|---|
| `book.json` | Sách → section → unit/review/test → hoạt động (module, trang PDF, track, trang đáp án, trang tapescript) |
| `plan.json` | 120 phiên học theo thứ tự, mỗi phiên trỏ tới hoạt động, kèm tuần dự kiến |
| `report.md` | Tóm tắt cho người đọc: file, cấu trúc, mục đã duyệt |

Agent chỉ phục vụ việc nhập sách. Thiết kế đầy đủ ở `docs/agent-hoc-tap/`.

Hai mẫu (`template` trong `book.yaml`):

| Mẫu | Sách | Cách dựng |
|---|---|---|
| `target-gt-v1` | IELTS Target 5.0 (`books/ielts_target_5_0`) | Đủ các bước ở bảng dưới: tìm trang mở đầu module bằng băng đỏ, OCR đáp án / tapescript, ghép audio theo mẫu tên, hộp duyệt |
| `lessons-v1` | GENKI I · lộ trình JLPT N5 (`books/Genki`) | Không đoán cấu trúc. Các bước học (`steps`) và chỗ trong sách của từng bước (`refs`: trang in, khoảng track `K01-09..K01-23`, trang Workbook `alt`) khai hết trong `book.yaml`. Agent chỉ quét file, cắt PDF thành đoạn theo từng bài, kiểm tra mỗi track thuộc đúng một phiên. Không có `files` thì thành lộ trình chỉ có ghi chú (`agents/book_ingest/lessons.py`, `docs/agent-hoc-tap/07-lo-trinh-n5-tieng-nhat.md` mục 3). English Unlimited A2 (`books/book_english_unlimited_a2_elemetary`, Giai đoạn 0) dùng thêm nhãn track theo đĩa `track: "1.{n}"` và một PDF khai hai lần vì trang quét trùng (file 08) |

## Chạy

```bash
cd agents
pip install -e '.[ocr,dev]'
python -m book_ingest ingest ../books/ielts_target_5_0
python -m book_ingest validate ../books/ielts_target_5_0
python -m pytest -q
```

Không cài gì cũng chạy được bằng `PYTHONPATH=agents python3 -m book_ingest …` nếu đã có
`pymupdf pyyaml pydantic mutagen`.

## Các bước

| Bước | Module | Làm gì | AI |
|---|---|---|---|
| inventory | `scan.py` | Liệt kê file, số trang, lớp chữ, độ dài audio — không in nội dung | không |
| profile | `llm.py` | Đọc trang mục lục → `book.yaml`. `manual`: Claude Code đọc ảnh; `api`: Claude qua SDK, structured output | có |
| scan | `scan.py` | sha256, file trùng, lớp chữ, độ dài audio → `work/scan.json` | không |
| structure | `structure.py` | Trang mở đầu module nhận ra bằng băng tiêu đề đỏ; kiểm tra độ lệch trang; OCR tiêu đề Answer key, Tapescript → `work/structure.json` | OCR |
| match | `audio.py` | Ghép file audio theo mẫu tên, gắn trang tapescript từng track → `work/match.json` | không |
| review | `review.py` | Gộp mục chưa chắc vào `work/review.json`, giữ quyết định cũ, dừng nếu còn mục mở | không |
| plan / pack | `templates.py`, `pipeline.py` | Áp mẫu phiên `target-gt-v1`, ghi `book.json`, `plan.json`, `report.md` | không |
| validate | `validate.py` | Schema + kiểm tra V3, V4, V5, V7, V8 | không |

## Mã thoát

`0` xong · `2` còn mục cần duyệt · `3` gói không qua kiểm tra.

## Video bài giảng — `lesson_video`

Công cụ riêng, không thuộc agent nhập sách: biến một kịch bản YAML hai người nói thành video MP4 để gắn vào
một hoạt động của sách.

```bash
cd agents
python -m lesson_video check ../books/ielts_target_5_0/lessons/*.yaml
python -m lesson_video build ../books/ielts_target_5_0/lessons/U01-speaking-1.yaml
python -m lesson_video build ../books/ielts_target_5_0/lessons/U08-*.yaml --jobs 4   # nhiều video: đọc trước lời bằng 4 tiến trình
python -m lesson_video build <kịch bản> --engine silent --out /tmp/xem-thu --work /tmp/khung   # xem bố cục nhanh, không giọng
python -m lesson_video coverage ../books/ielts_target_5_0 --unit U01   # phần nào của unit đã có video, phần nào chưa
python -m lesson_video prune ../books/Genki   # bỏ khỏi lessons.json (và xóa .mp4) những video không còn kịch bản
python -m lesson_video transcribe ../books/book_english_unlimited_a2_elemetary 1.7 1.20   # chép lời audio của sách
python -m lesson_video subs ../books/ielts_target_5_0/lessons/U05-listening-2.yaml --write  # phụ đề cho đoạn nghe `track`
python -m lesson_video phonemes ../books/book_english_unlimited_a2_elemetary/lessons/U02-*.yaml   # soát cách Kokoro đọc
python -m lesson_video wordlist ../books/book_english_unlimited_a2_elemetary --unit U05   # từ A2 của unit cho cảnh `words`
python -m lesson_video vocab ../books/book_oxford_word_skills_basic   # ghi lessons/vocab.json: thẻ từ cho tab Sách
```

`check` đọc kịch bản, báo lỗi, và đánh ⚠ những chỗ hình hoặc lời sẽ hỏng khi dựng: đoạn nghe chưa có phụ đề `sub` (đợt 48), câu dài
quá khung lời bị cắt "…" (đợt 51), ký tự mà phông của slide không có nên hiện thành ô vuông — ✓ ✗ ▶ (đợt 53), câu trả lời của
cảnh `qa` không dòng nào mở (`reveal`, đợt 55).

`vocab` gom thẻ từ (tiếng Anh, nghĩa, câu ví dụ, từ loại) từ cảnh `dictation` (phần 1 "Từ trong sách", phần 2 "Từ thêm";
phần 3 là câu nên bỏ) và cảnh `words` của mọi kịch bản, theo unit, ghi `books/<sách>/lessons/vocab.json` cho thẻ từ kiểu Anki
của tab Sách. `build` và `prune` tự ghi lại; không sửa tay file này (`docs/agent-hoc-tap/09-oxford-word-skills-basic.md` mục 5.10).

`transcribe` dùng cho sách không in lời bài nghe. Lệnh chép lời từng track bằng Parakeet TDT 0.6B v2 qua sherpa-onnx
(`pip install -e '.[asr]'`; model tải từ GitHub releases của k2-fsa/sherpa-onnx, mục asr-models, giải nén vào
`~/.cache/lesson_video/asr/`). Kết quả ghi vào `books/<sách>/work/transcripts/<track>.txt` và `.json`; file `.json` có mốc
từng từ, dùng làm `start` / `end` của dòng `track`.

`subs` (đợt 48) thêm phụ đề `sub` cho mọi dòng `track` viết trên một dòng của kịch bản: lúc phát audio của sách, thanh phụ
đề hiện nhãn track và câu đang nói. Câu lấy từ phụ đề đã soát của sách `books/<sách>/work/subs.json`
(`{"<track>": [[giây trong file, "lời"], …]}`, cả file nghe) — các câu nằm trong `start`…`end` của dòng; track chưa soát
thì in bản nháp từ lời chép `work/transcripts/<track>.json` (soát với Tapescript rồi ghi vào `subs.json`). Không có
`--write` thì chỉ in; `--refresh` viết lại cả `sub` đã có sau khi sửa `subs.json`. Không sửa tay `sub`: test đòi `sub`
khớp `subs.json` và mọi dòng `track` từ Unit 4 có `sub`. `check` in ⚠ cho đoạn nghe chưa có phụ đề; `check` (đợt
74) và `subs` in ⚠ khi đoạn nghe cắt giữa một câu phụ đề (chữ hiện mà không có tiếng) hoặc hết giữa từ cuối: kéo dài đoạn
hoặc tách câu trong `subs.json`.

`wordlist` đọc bảng từ English Profile đi kèm sách (`*Wordlist.xls`: từ, từ loại, cấp độ A1–B2, nghĩa, unit), in các từ
của unit ở cấp độ chọn (`--level`, mặc định A2) thành dòng YAML để chép vào cảnh `words` cuối video, và báo từ nào chưa
có trong cảnh `words` của các kịch bản `lessons/<unit>-*.yaml`. Lần đầu cần `pip install -e '.[wordlist]'` (xlrd đọc
file .xls); kết quả lưu ở `books/<sách>/work/wordlist.json`, từ đó lệnh và test chỉ đọc file JSON.

Quy trình đầy đủ, bảng cách đọc `say` và kế hoạch các unit tiếp theo: `docs/agent-hoc-tap/06-video-bai-giang.md`.

Cần `pymupdf pyyaml pydantic pillow numpy` (`pip install -e '.[video]'`) và `ffmpeg`. Giọng đọc (đều miễn phí, offline):

| Bộ đọc | Cài | Giọng trong kịch bản Unit 1 |
|---|---|---|
| **Kokoro-82M** (mặc định, Apache-2.0) | `pip install -e '.[kokoro]'`; tải từ Hugging Face `onnx-community/Kokoro-82M-v1.0-ONNX` file `onnx/model_quantized.onnx` (bản nén q8, ~92 MB) và các file giọng `voices/<giọng>.bin` (~0,5 MB mỗi giọng), đặt vào `~/.cache/lesson_video/kokoro/` (giọng trong thư mục `voices/`) hoặc chỉ đường bằng `--model`, `--voices` / biến `KOKORO_MODEL`, `KOKORO_VOICES` | Emma `af_heart` (nữ, Mỹ), Tom `am_michael` (nam, Mỹ) |
| Flite (dự phòng, nghe máy) | Ubuntu/Debian `sudo apt install libflite1`, macOS `brew install flite` | Emma `slt`, Tom `rms` |

Máy nào chặn Hugging Face thì lấy cùng các file đó từ npm:
- **Model:** gói `kokoro-q8-shards@1.0.0`, ghép 6 mảnh thành `model_quantized.onnx`.
- **Giọng:** thư mục `voices/` của gói `kokoro-js@1.2.1` (54 giọng, có `bf_emma`, `jf_alpha`).

**Dựng nhanh hơn:** file `onnx/model.onnx` cùng kho (bản đầy đủ, 326 MB) đọc nhanh hơn bản q8 khoảng 2,3 lần trên CPU có
AVX-512, giọng như nhau (đo ở đợt 62: 9,6 giây so với 21,7 giây cho 16 giây tiếng). Có cả hai file trong thư mục thì chỉ rõ bằng
`--model ~/.cache/lesson_video/kokoro/model.onnx`. Bộ nhớ đệm lời đọc tách theo model, đổi model thì mọi câu đọc lại từ đầu.

**Video tiếng Nhật (lộ trình N5).** Người nói khai `lang: ja` với giọng Kokoro `jf_*` / `jm_*` (Yuki `jf_alpha`), cần
thêm hai thứ:
- `misaki[ja]` — bộ tách âm tiếng Nhật Kokoro dùng khi huấn luyện:
  `uv pip install --system --break-system-packages "misaki[ja]==0.7.4"` hoặc `pip install -e '.[ja]'`. Trên Debian,
  `pip` thường lỗi khi dựng `unidic-lite`; dùng `uv`.
- Phông Noto Sans CJK: `sudo apt install fonts-noto-cjk`; trên macOS dùng Hiragino.

Chữ Nhật viết furigana `{漢字|かな}`. Lệnh `check` so cách đọc của misaki với furigana, so `romaji`, chặn chữ Latin
trong câu Nhật, in ⚠ khi chữ cao hơn thẻ (đợt 75). Cảnh `jp` có `image` thì hình cắt từ trang sách nằm ở nửa trái thẻ; từng thẻ có
`box` (khung đỏ) hoặc `clip` (riêng một vùng của trang). Chỗ bộ đọc sai (九時 → きゅうじ) thì viết `say` bằng kana. Tốc độ đặt riêng được: `speed` của người
nói hoặc của từng dòng.

`--engine auto` (mặc định) dùng Kokoro khi tìm thấy model và giọng, không thì Flite. Dựng video thật thì ghi rõ
`--engine kokoro`: một file giọng hỏng trong `voices/` (đợt 61: Hugging Face giới hạn lượt tải, file chỉ còn 191 byte báo lỗi)
cũng khiến `auto` chuyển sang Flite; mỗi file giọng đúng là 522 240 byte. Giọng khai theo bộ đọc:
`voice: {kokoro: af_heart, flite: slt}`. Giọng Kokoro tiếng Anh: `af_*`, `am_*` (Mỹ), `bf_*`, `bm_*` (Anh); giọng `b*`
được tách âm kiểu Anh. `--speed 0.9` (mặc định) đọc chậm hơn bình thường 10%. Tiếng từng câu lưu ở
`~/.cache/lesson_video/tts/` theo (bộ đọc, giọng, chữ), nên sửa vài câu rồi dựng lại chỉ đọc lại những câu đó.

Chữ cái, tên riêng hay bị đọc sai: viết cách đọc vào `say`, kiểm tra được với cả hai bộ đọc — chữ "A" viết `eigh` (cả khi đứng riêng giữa câu: `Eigh G V`, `Speaker eigh`; `phonemes`
đánh ⚠ từ đợt 52),
"IELTS" viết `eye-elts`, Huế `Whey`, Đà Lạt `Dah Lot`, Hồ Chí Minh `Ho Chee Min`.

| Bước | Module | Làm gì |
|---|---|---|
| kịch bản | `script.py` | Đọc và kiểm tra YAML: người nói (`badge` = chữ trong hình tròn, mặc định chữ cái đầu của tên — "Speaker A" → `badge: A`, đợt 52), cảnh (`title`, `bullets`, `vocab`, `match` (`image.grid: 4` xếp dải tranh thành lưới 2×2; `image.rotate: 3` xoay trang in nghiêng 3 độ theo chiều kim đồng hồ, `clip` / `box` tính trên trang đã xoay — đợt 56), `pairs`, `qa`, `compare`, `errors`, `practice`, `jp` = thẻ ba tầng cho câu tiếng Nhật — một hoặc nhiều mục, mỗi mục `jp` (furigana `{漢字|かな}`, `\n` = xuống dòng bắt buộc cho bảng chữ), `romaji`, `en`, `vi`; dòng thoại chọn mục bằng `focus`, `quiz: true` = thẻ đề không kiểm cách đọc; tầng 2–3 hiện đúng câu đang nói (lời người nói tiếng Anh + `vi`, hoặc `en` + `vi` của câu tiếng Nhật / file nghe), `hl` = chữ trên thẻ được tô sáng (số thứ tự, danh sách, `all`), `step` (dòng hoặc cả bài) = đọc từng chữ một, chữ đang đọc sáng lên — câu tiếng Nhật đọc từng phần ngăn bởi 、。・, file nghe tách theo khoảng lặng, `order` = sắp xếp thứ tự (`label: ""` khi mục không có chữ cái), `blanks` = nghe – chép vào ô trống (mục có `q` chứa `___` thì là câu điền từ, `hint` = từ gốc), `mcq` = trắc nghiệm a/b/c (`keys: [1, 2, 3]` để đổi nhãn), `passage` = bài đọc trên màn hình kèm phụ đề (dòng thoại `mark: [cụm từ]` tô vàng chỗ cần dò), `timing` = chia thời gian, `letter` = thư mẫu cả trang (lời dẫn, lời nhận xét không có trong thư thì hiện ở khung lời, trang thư thu lại — đợt 56); mục `body: false` không tính vào số từ, `shadow` = nghe – nhắc lại: câu mẫu chữ to theo màu người nói `by`, kèm `vi`, `tip`), dòng thoại (`say` = cách đọc khác chữ hiển thị, `vi` = phụ đề tiếng Việt, `focus`, `reveal`, `wait` = đếm ngược để người học tự nói (cảnh `practice` không có `wait` / `echo` thì người học tự tạm dừng: slide hiện cả danh sách câu hỏi kèm gợi ý và dải "Pause the video", câu đang đọc được tô), `echo: true` = sau câu có khoảng lặng đếm ngược dài theo câu để người học nhắc lại (shadowing), `read: <người nói>` = đọc nguyên một đoạn thư); trường cảnh `roles` (vai trong cảnh, ví dụ lễ tân / khách) và `words` (số từ của thư chia hai trang) — `hide_text` (giấu lời bài nghe) bỏ ở đợt 48, kịch bản còn dòng này thì báo lỗi; dòng `track: <mã file audio trong book.json>` (+ `start`, `end`, `note`, `sub` = phụ đề `[[giây trong file, "lời"], …]`, lệnh `subs`) phát file nghe của sách ngay trong video; đối chiếu `activity` với `book.json` |
| giọng đọc | `tts.py` | Kokoro qua `kokoro-onnx`; Flite qua `ctypes`; `silent` để thử nhanh và để test |
| dòng thời gian | `timeline.py` | Đọc từng câu, chuẩn hóa âm lượng các giọng, ghép thành một dải tiếng; đoạn `track` cắt file nghe của sách bằng ffmpeg rồi ghép vào cùng dải; mỗi câu một khung hình, đếm ngược mỗi giây một khung; chương theo cảnh. Cảnh `jp` có `step`: câu tiếng Nhật đọc từng phần (mỗi phần một khung, nghỉ `step` giây), file nghe tách theo khoảng lặng (`speech_spans`, mỗi đoạn có tiếng một chữ, chỗ nghỉ giãn ra ≥ `step`) |
| độ phủ | `coverage.py` | Bảng phần nào của unit đã có video, phần nào chưa, kịch bản chưa dựng (lệnh `coverage`) |
| thẻ từ | `vocab.py` | Gom thẻ từ của cảnh `dictation` / `words` theo unit → `lessons/vocab.json` cho tab Sách (lệnh `vocab`; `build`, `prune` tự gọi) |
| slide | `slides.py` | Pillow vẽ 1280×720: thanh đầu, nội dung theo kiểu cảnh (ảnh cắt từ trang sách cho bài nối tranh), phụ đề người nói, thanh tiến độ |
| video | `video.py` | Chuẩn độ to lời nói (-16 LUFS) ở một lệnh ffmpeg riêng, rồi ghép ảnh + tiếng → H.264/AAC có chương; ghi `books/<sách>/lessons/lessons.json` (id, hoạt động, unit, thời lượng, chương, giọng) |
| tiếng Nhật | `ja.py`, `jpcard.py` | Furigana, cách đọc, romaji, gọi misaki (âm ghép đọc riêng như みょ đưa thẳng âm vị); chữ của thẻ để tô sáng (`card_tokens`, `romaji_tokens`); vẽ cảnh `jp` (chữ trộn CJK + Latin, furigana, ngắt dòng có kinsoku, nền cam chữ đang đọc / xanh nhạt chữ vừa đọc, vòng đếm ngược) |

Sửa kịch bản `.yaml` rồi chạy lại `build`; không sửa tay `lessons.json`, `vocab.json` hay file `.mp4`. Thêm video mới: viết
`books/<sách>/lessons/<id>.yaml` với `activity` là id hoạt động trong `book.json`, chạy `build`, rồi `python3 web/build.py`.
Bỏ một video: xóa `.yaml`, chạy `prune`, rồi `python3 web/build.py`.

