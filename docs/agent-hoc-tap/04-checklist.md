# 04 — Checklist triển khai

Đánh dấu `[x]` khi task đạt đủ điều kiện "Đạt khi" và định nghĩa "xong" ở file 03 mục 1.
Dòng *Đợt 1:* dưới task ghi việc đã làm, phần còn thiếu hoặc chỗ làm khác plan; chi tiết từng file ở
[05-lich-su-thay-doi.md](05-lich-su-thay-doi.md).
Mã task dùng chung với [03-ke-hoach-trien-khai.md](03-ke-hoach-trien-khai.md); mã lỗi B1–B10
ở [01-review-code-hien-tai.md](01-review-code-hien-tai.md); schema và thuật toán ở
[02-kien-truc-va-hop-dong-du-lieu.md](02-kien-truc-va-hop-dong-du-lieu.md).

---

## Giai đoạn 0 — Chuẩn bị

### Quyết định và repo

- [ ] **P0-01** Chốt D1–D10, ghi `docs/agent-hoc-tap/decisions.md`.
  - *Đợt 1:* áp dụng mặc định D1–D3, D5–D7, D9, D10 (file 05); chưa chốt chính thức.
  - Đạt khi: mỗi quyết định có lựa chọn, lý do một dòng, điều kiện đổi hướng.
- [ ] **P0-02** Vệ sinh repo.
  - [x] `.gitignore` — *Đợt 1:* chỉ chặn rác và sản phẩm phụ của agent; **không** chặn PDF/MP3 vì sách được để trong repo theo lựa chọn của chủ repo
  - [x] Xóa `.DS_Store` khỏi git (`.DS_Store`, `books/.DS_Store`)
  - [x] `CLAUDE.md`: sửa template rồi chạy build, file nào sinh tự động, cách chạy test, nơi ghi lịch sử thay đổi
  - [x] `web/build.py` bỏ qua `docs/` để tài liệu kỹ thuật không bị nhúng vào app học
  - [ ] Bỏ đường dẫn máy cá nhân trong `web/README.md`, thay bằng đường dẫn tương đối
- [ ] **P0-03** Chặn lộ nội dung sách.
  - *Đợt 1:* không làm — sách nằm trong repo theo lựa chọn của chủ repo, kiểm tra này không còn đúng mục đích.
  - `tools/check_repo.py`: báo lỗi nếu repo có file media/zip, hoặc file > 1 MB ngoài `web/index.html`, `web/ielts-companion.html`, `web/vendor/`.
  - Đạt khi: thêm thử một file `.mp3` thì script trả mã lỗi.

### Sửa lỗi nền

- [ ] **P0-04** Sửa **B1** — `connectSync(slug)`.
  - *Đợt 1:* hoãn — yêu cầu chưa đụng code cũ. Lỗi B1 vẫn còn.
  - Chỉ đọc/ghi máy chủ khi đã có slug thật; không còn đọc/ghi `students/mac-dinh`.
  - Giữ hàm hủy `onSnapshot`; `applyProfile()` đổi slug thì hủy và đăng ký lại.
  - Bỏ tự rước `progress/main`, hoặc chỉ làm khi người dùng bấm "Nhận dữ liệu bản cũ".
  - Đạt khi: hai trình duyệt ẩn danh mở trang chưa đặt tên không thấy dữ liệu của nhau; đổi tên xong, thay đổi từ máy thứ hai vẫn về.
- [ ] **P0-05** Sửa **B2, B3** — `mergeState(local, remote)`.
  - *Đợt 1:* hoãn — tiến độ sách đã hợp nhất theo từng phiên, nhưng `S` cũ chưa sửa.
  - Map (`blocks, hours, vocab, shortDays, dayDone`) hợp theo khóa; mảng (`sessions, essays, errors, mocks`) hợp theo `id`.
  - Thêm `id` cho `errors`, `mocks` (bù `id` cho dữ liệu cũ khi đọc); "Đã xử lý" đánh dấu `done` thay vì `splice`.
  - Snapshot đến trong lúc `saveTimer` chờ thì hợp nhất, không thay thế.
  - Đạt khi: test hợp nhất trong `tests/web/` qua; thử tay ghi sổ lỗi ngoại tuyến ở máy A, tick ô ở máy B, cả hai đều còn.
- [ ] **P0-06** Sửa **B4** — đo cỡ trước khi ghi.
  - *Đợt 1:* hoãn — tiến độ sách đã nằm ở tài liệu riêng nên không làm phình `S`.
  - Cảnh báo khi JSON tiến độ ≥ 200 KiB; hiện lỗi thật khi máy chủ từ chối, không chỉ "Lưu trên máy này".
- [ ] **P0-07** Sửa **B5–B8**.
  - *Đợt 1:* hoãn — đồng hồ của tab Sách đã tính theo mốc thời gian; đồng hồ cũ chưa sửa.
  - Đồng hồ tính theo `endsAt − Date.now()` (chép chính tả, Reading, Speaking).
  - Nhập JSON: chuẩn hóa `startDate` về thứ Hai; `weekHours()` dùng `mondayOf()`.
  - Nhập JSON: đẩy `essayBodies` lên `students/<slug>/essays/<id>`.
  - Một hàm định dạng tổng giờ dùng cho cả hai chỗ.

### Nội dung tĩnh

- [ ] **P0-08** Đổi nội dung tuần 6–25 sang Target 5.0 (theo D4).
  - `W` tuần 6–25 ghi section/unit dự kiến; tuần 19 = Target Test 2, tuần 25 = Test 3, tuần 26 = Cambridge IELTS 20 GT Test 1; tuần 27–34 Trainer 2 GT (hoặc The Official Cambridge Guide) + Barron's Writing; tuần 35–40 Cambridge 20 GT + 21 GT. Bộ sách chốt và bảng lọc danh sách tổng hợp đã có ở `05-tai-lieu-mien-phi.md` mục K.
  - `phase1-days.json` tuần 6–12: block chính trỏ tới phiên Target 5.0, điểm ngữ pháp giữ làm tham khảo.
  - Cập nhật `README.md` (bỏ "chỉ dùng tài liệu miễn phí"), `00`, `01`, `02`, `05`, `06` cho khớp.
  - Tài liệu mới cho người học `09-hoc-voi-ielts-target-5.md`: 7 phiên mỗi unit, khung ngày 75′ + 30′ + 15′, xếp lớp, rút gọn, cách chọn số phiên/tuần; thêm vào `DOCMETA`, `DOCGROUPS`.
  - Chạy `python3 web/build.py`, commit hai bản dựng và `01a-…md` sinh lại.

### Spike (trang thử `web/spikes/book-spike.html`, artifact riêng tư)

- [ ] **P0-09** Dựng trang thử + **S0.1** lưu Blob vào IndexedDB, đọc `storage.estimate()`, thử `persist()`; kiểm tra lại sau 24 giờ.
  - *Đợt 1:* một phần: lưu/đọc Blob trong IndexedDB chạy trên Chromium (e2e); chưa thử iPhone, trong artifact, chưa `persist()`.
- [ ] **P0-10** **S0.2** PDF.js legacy vendor, worker từ Blob, vẽ đoạn 60 trang; đo thời gian trang đầu trên iPhone.
  - *Đợt 1:* một phần: PDF.js 4.10.38 legacy, worker file riêng, vẽ trang từ đoạn PDF qua máy chủ và từ Blob trên Chromium; chưa đo trên iPhone. Phát hiện file gốc buộc PDF.js đọc ~72 MB → cắt đoạn.
- [ ] **P0-11** **S0.3** Audio từ Blob URL: ±5 giây, tốc độ 0.75–1.25×, lặp A–B, màn hình khóa.
  - *Đợt 1:* một phần: thanh audio đủ chức năng, e2e kiểm tra phát và tua; chưa thử màn hình khóa, iPhone.
- [ ] **P0-12** **S0.4** `getUserMedia` + `MediaRecorder` trong artifact.
- [ ] **P0-13** **S0.5** `sample.json()` chấm 5 bài Writing theo schema tiêu chí.
- [ ] **P0-14** **S0.6** fflate giải nén luồng zip 150 MB không nén trên iPhone.
  - *Đợt 1:* không cần — không dùng zip.
- [x] **P0-15** **S0.7** Script inventory chạy trên máy người học (không in nội dung sách); ghi lại: lớp chữ, answer key, audio script, dạng dấu track, kiểu tên file audio.
  - *Đợt 1:* `book inventory`. Kết quả: PDF scan; có Answer key và Tapescript (cả TEST 1–3); không có Work Book, sách Test; audio tên `UnitN_listening_<bài>.mp3`.
  - Đạt khi (cả nhóm spike): bảng kết quả từng spike × từng môi trường nằm trong `decisions.md`, D1/D5 được xác nhận hoặc đổi.

### Nền test và CI

- [x] **P0-16** Khung test: `tests/web/` chạy bằng `node --test` (không cần cài gói); `agents/tests/` chạy bằng pytest (tạo ở P1-01).
  - *Đợt 1:* `node --test "tests/web/*.test.mjs"` (Node 22 cần glob) + `agents/tests/`.
- [ ] **P0-17** `.github/workflows/ci.yml`: `tools/check_repo.py`, `python3 web/build.py && git diff --exit-code`, `node --test tests/web`, pytest khi có `agents/`.

### Cổng G0

- [ ] D1–D10 đã chốt
- [ ] B1–B4 đã sửa, có test, đã thử trên hai thiết bị thật
- [ ] Kết quả 7 spike đã ghi
- [ ] `.gitignore` + `check_repo.py` + CI chạy xanh
- [ ] Nội dung tuần 6–25 đã đổi, đã đăng lại artifact

---

## Giai đoạn 1 — Agent nhập sách

### Khung

- [x] **P1-01** Dự án `agents/` bằng uv: Python 3.12, Typer, PyMuPDF, rapidfuzz, pydantic, jsonschema, anthropic; extras `[ocr]` Docling, `[audio]` faster-whisper, `[align]` WhisperX, `[review]` Streamlit; ruff + pytest; lệnh `book`.
  - *Đợt 1:* cài bằng pip hoặc uv; dùng argparse thay Typer; chưa có ruff, rapidfuzz, Docling, WhisperX.
- [x] **P1-02** `schemas.py`: `FileInfo, BookProfile, TocDraft, Book, Section, Item, Activity, Plan, Session, ReviewItem, BookProgress`; lệnh xuất JSON Schema ra `schemas/`; test báo lỗi nếu `schemas/` cũ hơn code.
  - *Đợt 1:* thêm `Chunk`; tiến độ (`BookProgress`) chỉ có ở app, chưa có model Python.
- [x] **P1-03** Fixture sách giả có lớp chữ: PyMuPDF vẽ mục lục, 3 section × 2 unit, số trang in lệch 6, trang chèn làm lệch thêm, dấu track, trang đáp án; ffmpeg tạo MP3 sine với tên lộn xộn (`Track 3 (2).mp3`, `CD 1/04.mp3`, một file trùng, một file không tên).
  - *Đợt 1:* sách giả dạng scan (băng đỏ) + OCR giả trong cache + MP3 tối thiểu tự sinh, không cần ffmpeg.
- [ ] **P1-04** Fixture biến thể: một bản scan (trang thành ảnh) và một sách "kiểu khác" (đánh số track khác, đáp án ở file riêng).
  - *Đợt 1:* chưa có fixture sách kiểu khác.

### Quét và hồ sơ

- [x] **P1-05** `book inventory <inbox>` (nâng cấp từ script P0-15).
- [x] **P1-06** `book scan` → `scan.json`: sha256, file trùng, lớp chữ theo tỷ lệ ký tự mỗi trang, `get_toc()`, thông tin ffprobe.
  - *Đợt 1:* sách scan không có mục lục nhúng nên không dùng `get_toc()`; độ dài audio bằng mutagen, dự phòng ffprobe.
  - Đạt khi: fixture ra đúng số file, phát hiện file trùng, nhận ra bản scan.
- [ ] **P1-07** Gán vai trò file theo `files.match` + chữ trang đầu; không chắc thì mục duyệt `file-role`.
  - *Đợt 1:* vai trò file khai báo thẳng bằng `path` trong book.yaml; chưa tự nhận diện.
- [x] **P1-08** `book profile` + `llm.py`.
  - *Đợt 1:* dùng chế độ manual cho Target 5.0; chế độ api có test với client giả, chưa gọi API thật.
  - Tìm trang mục lục (mục lục nhúng → tìm chữ "Contents" → hỏi người).
  - Cắt các trang đó thành PDF nhỏ, gọi SDK `anthropic` với structured outputs (`TocDraft`), model từ `BOOK_LLM_MODEL` (mặc định `claude-opus-5-5`); xử lý `stop_reason` khác bình thường.
  - Cache theo sha256 đầu vào trong `work/cache/`; lưu thô ở `work/llm/`.
  - Chế độ `--llm manual`: ghi chữ mục lục + YAML trống để Claude Code hoặc người điền.
  - Đạt khi: test dùng LLM giả (không gọi mạng) cho ra `book.yaml` đúng; chạy lại không gọi lại LLM.

### Cấu trúc và ghép audio

- [x] **P1-09** Độ lệch trang tất định (file 02 mục 4.1), ngoại lệ thành mục duyệt `page-offset`.
  - *Đợt 1:* kiểm tra bằng băng tiêu đề ở trang đầu mọi unit (sách scan), dò 0–20 nếu lệch.
- [x] **P1-10** `book structure` → `structure.json`: khoảng trang từng module, bỏ `skip_sections`; kiểm tra V1, V2, V3, V6.
  - *Đợt 1:* ranh giới module bằng băng tiêu đề; Answer key, Tapescript lập chỉ mục bằng OCR (`structure.py`).
- [ ] **P1-11** Tìm dấu track trong trang sách bằng `track_marker` → danh sách (track, trang, hoạt động).
  - *Đợt 1:* thay bằng OCR tiêu đề track trong Tapescript — 58/59 track có trang tapescript riêng.
- [ ] **P1-12** Đọc số track từ tên file và thư mục theo `audio_name_patterns`; suy theo thứ tự khi số file khớp số dấu track; rapidfuzz cho ca mờ; gán mức tin cậy (file 02 mục 4.3).
  - *Đợt 1:* một phần: ghép theo mẫu tên; chưa có suy theo thứ tự, rapidfuzz.
- [ ] **P1-13** Whisper dự phòng (extra `[audio]`) cho file không ghép được; `book match` → `match.json` + mục duyệt `track-match`, `track-unused`, `duplicate-file`.
  - *Đợt 1:* một phần: mục duyệt `track-unused`, `track-missing`, `duplicate-file` đã có; chưa có Whisper (tên audio đã chuẩn).
  - Đạt khi: fixture ghép đúng 100% file có tên chuẩn, file trùng và file không tên vào hộp duyệt.

### Duyệt

- [x] **P1-14** `book review --cli`: lần lượt từng mục, chọn phương án / nhập giá trị / bỏ qua, ghi `review.json`.
  - *Đợt 1:* `review` (từng mục), `--accept-all`, `--list`.
- [ ] **P1-15** `review_app.py` (Streamlit): ảnh trang sách (PyMuPDF render) cạnh đề xuất, `st.audio` cho track, chữ whisper, nút Đồng ý / Sửa / Bỏ qua; bảng sửa khoảng trang unit.

### Kế hoạch, đóng gói, kiểm tra

- [x] **P1-16** `templates/target_gt_v1.py` + `book plan` → `plan.json` (file 02 mục 3.4–3.5).
  - *Đợt 1:* mẫu nằm trong `templates.py`; 120 phiên, tuần 6–25.
  - Đạt khi: 120 phiên; 6 phiên/tuần từ tuần 6 cho Section 1 tuần 6–12, Section 3 kết thúc tuần 25.
- [x] **P1-17** `book pack`: cắt PDF theo đoạn ≤ 60 trang ở ranh giới section, đáp án thành đoạn riêng; đổi tên audio theo ID track; ghi `book.json`, `report.md`; zip không nén `__core`, `__S1…S3`, `__tests`.
  - *Đợt 1:* 27 đoạn theo unit, review, section (chung 1 trang ở ranh giới), không đổi tên audio, không zip.
- [x] **P1-18** `book validate <pkg>`: schema + V4, V5, V7, V8.
  - *Đợt 1:* thêm V3 cho đoạn PDF và tapescript từng track.
- [x] **P1-19** `book ingest <inbox> --work <dir>`: nối các bước, dừng ở duyệt, `--resume`, `--force <bước>`; từ chối ghi vào thư mục thuộc git repo.
  - *Đợt 1:* `--force` quét lại, chạy lại là đi tiếp; không chặn ghi vào git repo vì sách nằm trong repo.

### Skill

- [x] **P1-20** `.claude/skills/book-ingest/SKILL.md`: khi nào dùng, chuỗi lệnh, cách đọc `report.md`, cách giải mục duyệt cùng người dùng, cấm dán nội dung sách vào commit/issue; trỏ từ `CLAUDE.md`.

### Chạy thật

- [x] **P1-21** Lát cắt Unit 1 với sách thật (trên máy người học), sửa pattern trong `book.yaml`.
  - *Đợt 1:* chạy trong container cloud với sách trong repo.
- [x] **P1-22** Chạy cả Target 5.0, giải hết mục duyệt, xuất gói.
  - *Đợt 1:* 1 mục duyệt (Unit 15 có băng tiêu đề thừa) đã đồng ý gộp vào Exam practice.
- [ ] **P1-23** Kiểm tra cổng: tay 10 hoạt động ngẫu nhiên; chạy lại lần hai; fixture "kiểu khác" qua luồng.
  - *Đợt 1:* một phần: chạy lại cho kết quả giống hệt (test hồi quy); đã kiểm tra tay Unit 1, Unit 15, Review 1; chưa đủ 10 mẫu, chưa có fixture kiểu khác.

### Cổng G1

- [x] `book validate` qua: 120 phiên, mọi Listening có track, 0 mục duyệt mở
- [ ] 10/10 hoạt động kiểm tra tay đúng trang, đúng track, đúng trang đáp án
- [x] Chạy lại không gọi lại LLM, ID không đổi
- [ ] Fixture sách kiểu khác qua luồng chỉ bằng `book.yaml` riêng
- [ ] `git status` sạch nội dung sách; CI xanh

---

## Giai đoạn 2 — Phiên học trong app

### Hạ tầng

- [x] **P2-01** `build.py` nhúng `web/src/book/*.js|css` và `web/vendor/**` vào chỗ đánh dấu mới trong template, thứ tự cố định; vẫn xuất hai bản; CI kiểm tra tái lập.
  - *Đợt 1:* nhúng `src/book` + dữ liệu sách; vendor để file riêng, không nhúng; chưa có CI.
- [x] **P2-02** Vendor PDF.js (bản legacy + worker dạng chuỗi để tạo Blob worker) và fflate; `web/vendor/README.md` ghi phiên bản, nguồn, giấy phép (Apache-2.0, MIT).
  - *Đợt 1:* PDF.js 4.10.38 legacy ở `web/vendor/pdfjs/` (VERSION.txt, LICENSE), tải lười, dự phòng jsDelivr; không cần fflate.
- [ ] **P2-03** `core.js` + test `node --test`:
  - *Đợt 1:* một phần: đã có `nextSession`, `counts`, `plannedWeek`, `projectFinishWeek`, `canSkip`, `mergeProgress`, `elapsedSec`, `chunkFor`, `matchFiles` + 8 test; chưa có `applyPlacement`, `shorteningSuggestions`, `skeletonPlan`.
  - `buildQueue(plan, progress)`, `nextSession()`, `projectFinishWeek()`, `resolveChunk(book, file, page)`
  - `applyPlacement()`, `shorteningSuggestions()`, `canSkip()` (phiên lõi luôn `false`)
  - `mergeBookProgress()` theo `t`, `skeletonPlan("target-gt-v1")`
  - Đạt khi: test phủ mọi luật ở file 02 mục 5.6; test hợp đồng: ID khung trùng ID `plan.json` của fixture.

### Lưu trữ và nhập

- [x] **P2-04** `store.js`: IndexedDB `ielts-books` v1 (file 02 mục 3.9); object URL có thu hồi; `storage.estimate()`, `persist()`; mọi lệnh bọc try/catch, báo lỗi rõ khi hết chỗ.
  - *Đợt 1:* gộp trong `ui.js`; chưa gọi `persist()`.
- [ ] **P2-05** `import.js`: chọn nhiều file (zip hoặc rời), giải nén luồng, kiểm tra `schema` và tham chiếu, thanh tiến trình, nhập từng phần, thay bản cũ, xóa sách; cảnh báo khi dung lượng còn lại thấp.
  - *Đợt 1:* một phần: chọn nhiều file rời, ghép theo tên, lưu IndexedDB, xóa file đã nhập; chưa có zip, thanh tiến trình, cảnh báo dung lượng.
  - Đạt khi: nhập gói mẫu từng phần; gói sai schema bị từ chối kèm lý do; dữ liệu gói chỉ hiện bằng `textContent`.

### Lát cắt dọc Unit 1

- [x] **P2-06** Tab **Sách** thay tab Tài liệu: "Sách của tôi" (cây section → unit → phiên, trạng thái, nút Học phiên kế tiếp, cài đặt 5/6/7 phiên mỗi tuần, quản lý file) và "Tài liệu miễn phí" (`RES` như cũ).
  - *Đợt 1:* thêm tab thứ 8 **Sách**, giữ nguyên tab Tài liệu (không đụng code cũ).
- [x] **P2-07** `session.js`: khung màn hình Phiên học ngoài `renderAll()`, đầu màn hình unit · phiên n/7 · module, đồng hồ 75′ theo mốc thời gian, lưu `startedAt`, đóng mở lại vẫn đúng.
  - *Đợt 1:* lưu `acc` + `run` (mốc thời gian) trong tiến độ; nằm trong `ui.js`.
- [x] **P2-08** `pdf-view.js`: tra đoạn, vẽ trang của phiên, chỉ vẽ trang đang thấy, giới hạn canvas ~16 MP, phóng to/thu nhỏ, mở trang đáp án, giải phóng khi đóng.
  - *Đợt 1:* đọc theo đoạn PDF, vẽ một trang mỗi lần, trần 16 MP, ± phóng to, điều hướng qua ranh giới đoạn.
- [x] **P2-09** `audio-bar.js`: `<audio>` từ Blob, phát/dừng, ±5 giây, tốc độ 0.75/0.85/1/1.1/1.25 giữ cao độ, lặp A–B, danh sách track, nhớ vị trí, Media Session.
  - *Đợt 1:* kèm nút Tapescript của từng track.
- [ ] **P2-10** `answer-sheet.js` + `addError()`: ô theo `questions` (mặc định 10, sửa được), tự chấm ✓/✗, câu sai vào sổ lỗi kèm `ref`, điểm vào `logSession(…, {src:"book", ref})`; chấm tự động khi có đáp án số hóa (P3-11).
  - *Đợt 1:* một phần: ô ghi lỗi nhanh vào sổ lỗi của app; chưa có phiếu trả lời theo câu.

### Writing, Speaking, kết thúc phiên

- [ ] **P2-11** Tách `gradeWriting({text, type, context})` từ `buildPrompt()`/`gRun`; dùng `sample.json()` (giữ regex làm dự phòng); phiên 4 soạn bài + đếm từ + đồng hồ 20/40; phiên 5 hiện bài phiên 4 + nhận xét + ô viết lại; bài lưu `S.essays` kèm `ref`; nhãn "tham khảo".
- [ ] **P2-12** Speaking trong phiên: dùng lại đồng hồ 1 + 2 phút; ghi âm khi có `getUserMedia` (bản ghi chỉ ở IndexedDB), không có thì hướng dẫn dùng app ghi âm; ghi số giây và số lần dừng.
- [x] **P2-13** Kết thúc phiên: phút (từ đồng hồ, sửa được), ô "Cộng vào giờ học hôm nay" bật sẵn và cập nhật ngay ô Số giờ, điểm, ghi chú; "Hoàn thành" và "Lưu dở".
  - *Đợt 1:* cộng phút vào `S.hours` hôm nay rồi vẽ lại app.

### Nối vào app

- [ ] **P2-14** `todayBlocks()` chế độ sách (file 02 mục 5.4): 75′ + 30′ + 15′, ngày bận 30′ + 15′ + 15′, ngày có phiên Speaking đổi 30′ nói thành ôn sổ lỗi, Chủ nhật giữ nguyên; block Target có nút Mở phiên và tự tick.
  - *Đợt 1:* hoãn — không đụng `todayBlocks()` cũ.
  - Đạt khi: không có sách thì `todayBlocks()` trả đúng như cũ (test so sánh).
- [ ] **P2-15** Lộ trình: tuần 6–25 hiện unit dự kiến từ hàng đợi.
  - *Đợt 1:* hoãn — không đụng tab cũ.
- [ ] **P2-16** Tiến độ: thẻ Target 5.0 (phiên xong/tổng, từng section, tổng phút, tuần dự kiến xong theo màu, xếp lớp); Target Test vào bảng thi thử; sổ lỗi hiện `ref`; xuất/nhập JSON `schema: 3` có `books`; "Xóa toàn bộ tiến độ" và "Xóa hẳn học viên" xử lý cả tài liệu sách (dựa trên `S.books`).
  - *Đợt 1:* một phần: thẻ tiến độ, dự báo tuần xong nằm trong tab Sách; tab Tiến độ, xuất JSON, nút xóa chưa nối.
- [ ] **P2-21** Luyện tập: thẻ "Bài trong sách tuần này"; lịch sử hiện buổi từ sách kèm nhãn.
  - *Đợt 1:* hoãn — không đụng tab cũ.

### Luật học

- [ ] **P2-17** Xếp lớp: đề nghị trước mỗi section, Review lên đầu, ≥ 80% chọn unit có câu sai, bỏ 4 phiên không lõi của unit còn lại, < 80% Review quay về cuối section; hoàn tác được.
- [ ] **P2-18** Rút gọn: dự báo > tuần 30 thì gợi ý; luật a (bỏ Work Book khi Consolidation ≥ 80%), luật b (gộp Review); người học xác nhận từng luật; phiên lõi không bao giờ bị bỏ.
  - *Đợt 1:* một phần: dự báo tuần xong + cảnh báo khi quá tuần 30; chưa có luật a, b.

### Đồng bộ và lối tắt

- [ ] **P2-19** Tiến độ sách ở `students/<slug>/books/<bookId>` + `…/answers/<sessionId>`; `connectSync()` đăng ký thêm; hợp nhất theo `t`; không ghi vào `roster`; bản tự host lưu cục bộ.
  - *Đợt 1:* một phần: `students/<slug>/books/<id>`, hợp nhất theo `t` khi mở tab Sách, ghi sau 900 ms, không ghi `roster`; chưa có `answers/`, chưa nghe `onSnapshot`.
  - Đạt khi: hai máy cùng học, mỗi máy xong một phiên lúc ngoại tuyến, nối mạng lại thấy đủ cả hai.
- [ ] **P2-20** Chế độ không gói: bật trong tab Sách, dùng `skeletonPlan()`; mọi thứ trừ trang sách và audio đều chạy; nhập gói sau giữ nguyên tiến độ.

### Kiểm thử, tài liệu, đăng lại

- [x] **P2-22** Playwright trên `web/index.html` với gói mẫu tổng hợp: luồng nhập → học → kết thúc → Hôm nay tick → xuất JSON; và luồng không có sách như cũ.
  - *Đợt 1:* dùng sách thật thay gói tổng hợp; 8 bước, gồm kiểm tra các tab cũ vẫn chạy.
- [ ] **P2-23** Thử trên thiết bị: iPhone Safari (claude.ai, app Claude, cài ra màn hình chính), Android Chrome, máy tính; một đoạn PDF 60 trang không làm tải lại trang.
  - *Đợt 1:* mới chạy Chromium khổ 390 px.
- [ ] **P2-24** Cập nhật `web/README.md` (tab Sách, nơi lưu file, cách nhập gói, giữ gói gốc) và `09-hoc-voi-ielts-target-5.md`.
  - *Đợt 1:* một phần: đã cập nhật `web/README.md`; chưa có file 09.
- [ ] **P2-25** Đăng lại artifact, giữ capability đang có (`db`, `sample`, `downloads`); kiểm tra đồng bộ tiến độ sách bằng hai thiết bị.
  - *Đợt 1:* bản dựng đã sẵn sàng; cần chủ tài khoản đăng lại.
- [ ] **P2-26** Dùng thật 1–2 tuần, ghi lỗi và xử lý.

### Bổ sung theo yêu cầu

- [x] **P2-27** Xem checklist và lịch sử triển khai ngay trong app.
  - *Đợt 2:* `docs/agent-hoc-tap/*.md` nhúng vào tab Kế hoạch (nhóm "Agent học tập — checklist và kế hoạch"); link tương đối giữa các tài liệu bấm được; thẻ "Agent nhập sách" ở tab Sách đếm task đã xong theo giai đoạn và mở thẳng checklist, lịch sử.
- [x] **P2-28** Menu Sách mở **danh sách sách**: tên, vai trò và tuần trong lộ trình, trình độ (band, CEFR), nội dung, thời lượng, số tuần/tháng học xong theo nhịp 5–7 phiên/tuần, bắt đầu khi nào, mục tiêu, tiến độ; sách trong lộ trình chưa nhập vẫn hiện kèm hướng dẫn nhập.
  - *Đợt 2:* `book.yaml › info` → `book.json › info` (agent, schema `BookInfo`); `books/catalog.json` cho 5 sách của lộ trình (mục K file 05).
- [x] **P2-29** **Chi tiết sách**: mọi section, unit, review, test kèm trang in, số phiên, chấm tiến độ và nút Học; chọn học bất kỳ unit nào — phiên kế tiếp đi theo unit đó tới khi xong rồi tự quay về thứ tự lộ trình (nút "Quay về theo lộ trình").
  - *Đợt 2:* `focus` trong cài đặt tiến độ sách; `focusOf`, `entrySession`, `itemCounts`, `duration` trong `core.js` có test.
- [x] **P2-30** Công cụ dựng **video bài giảng** `agents/lesson_video` (tách khỏi agent nhập sách): kịch bản YAML hai người nói → giọng đọc miễn phí chạy offline → slide 1280×720 có phụ đề Anh/Việt, đếm ngược cho phần tự nói, ảnh cắt từ trang sách → MP4 H.264/AAC có chương + `books/<sách>/lessons/lessons.json`.
  - *Đợt 3:* giọng Flite (CMU, `slt` nữ / `rms` nam) qua `ctypes`; kiểm tra cách Flite tách từ để sửa chỗ đọc sai bằng `say` (chữ cái "A", "IELTS", tên địa danh Việt Nam); 14 test pytest (kể cả hồi quy trên kịch bản đã commit).
- [x] **P2-31** Video **Unit 1 · Speaking 1** (8:06, 8 chương) và **Speaking 2** (6:56, 9 chương): từ mới, bài A nối tranh / nối câu, bài B–C câu trả lời mẫu, Grammar check, phát âm, lỗi thường gặp, phần "Đến lượt bạn" có đếm ngược. Gắn vào hoạt động Unit 1 · Speaking & Vocabulary: nút trên thẻ Unit 1, trình phát trong phiên học, nút nhảy theo chương.
  - *Đợt 3:* `lessonsOf`, `lessonSession`, `chapterAt` trong `core.js` có test; e2e mở video từ thẻ Unit 1 và kiểm tra máy chủ trả từng đoạn (tua được).
- [x] **P2-32** Giọng đọc tự nhiên hơn: **Kokoro-82M** (Apache-2.0, bản nén q8 ~92 MB, mỗi giọng ~0,5 MB) thay Flite; dựng lại hai video Unit 1 với Emma `af_heart` (nữ) và Tom `am_michael` (nam), đều giọng Mỹ — cặp người dùng chọn từ video mẫu 4 cặp.
  - *Đợt 4:* bộ đọc `kokoro` (kokoro-onnx, giọng `b*` tách âm kiểu Anh), `--engine auto` (Kokoro nếu có model, không thì Flite), giọng khai theo bộ đọc, bộ nhớ tiếng từng câu; cách đọc trong `say` kiểm tra với cả hai bộ đọc. Model lấy từ gói npm `kokoro-q8-shards` (Hugging Face bị chặn trong môi trường cloud) theo lựa chọn của người dùng.
- [ ] **P2-33** Video cho các unit và kỹ năng còn lại (viết thêm kịch bản `books/<sách>/lessons/*.yaml`).
  - *Đợt 5:* xong Unit 1 Writing 1 và Writing 2 (P2-34); còn Unit 1 Reading, Listening và các unit khác.
  - *Đợt 6:* xong Unit 1 Writing 3 (P2-35).
  - *Đợt 7:* xong Unit 1 Vocabulary 1–3 (P2-37); Unit 1 còn Listening, Reading, Consolidation & Exam practice.
  - *Đợt 9:* xong Unit 1 Consolidation và Exam practice (P2-39). Unit 1 còn Listening (chờ kiểu cảnh phát track của sách) và Reading; kế hoạch Unit 2 ở [06-video-bai-giang.md](06-video-bai-giang.md) mục 6 (P2-40).
  - *Đợt 10:* xong **toàn bộ Unit 2** — 12 video cho 6 phần có trang sách (P2-41). Unit 1 còn Listening và Reading (nay làm được: có dòng `track` và cảnh `passage`); kế hoạch Unit 3 ở [06-video-bai-giang.md](06-video-bai-giang.md) mục 7.
  - *Đợt 11:* xong Unit 1 Listening và Reading (P2-42) — **Unit 1 và Unit 2 đủ video cho mọi phần có trang trong Course Book** (25 video). Còn: Unit 3 trở đi (kế hoạch ở file 06 mục 7).
  - *Đợt 12:* xong **toàn bộ Unit 3** — 11 video (P2-43). Unit 1–3 đủ video cho mọi phần có trang trong Course Book (36 video). Còn: Unit 4 trở đi (kế hoạch ở file 06 mục 8).
  - *Đợt 24:* thêm 4 video luyện nói Unit 2 (P2-55). IELTS Target 5.0 có 44 video: 36 video theo trang sách và 8 video luyện nói thêm (Unit 1, Unit 2). Từ nay cảnh "Đến lượt bạn" không đếm ngược (file 06 mục 6).
  - *Đợt 25:* thêm 4 video luyện nói Unit 3 (P2-56). IELTS Target 5.0 có 48 video: 36 video theo trang sách và 12 video luyện nói thêm (Unit 1–3).
  - *Đợt 31:* xong **toàn bộ Unit 4** — 11 video có hình trong sách (P2-65). IELTS Target 5.0 có 59 video.
  - *Đợt 35:* xong **toàn bộ Unit 5** — 11 video (1:16:34), có hình trong sách, đáp án hiện sau (P2-69). IELTS Target 5.0 có 70 video: 58 video theo trang sách và 12 video luyện nói thêm (Unit 1–3). Còn: Unit 6 trở đi (kế hoạch ở file 06 mục 8.2), 4 video luyện nói thêm mỗi unit từ Unit 4 (P2-57).
  - *Đợt 51:* Unit 6 · Place, đưa lên `main` từng phần (P2-86): đủ 11 video, mọi phần có trang trong Course Book.
  - *Đợt 52:* Unit 7 · Movement, đưa lên `main` từng phần (P2-87): đủ 11 video, mọi phần có trang trong Course Book.
  - *Đợt 53:* Unit 8 · Time, đưa lên `main` từng phần (P2-88): đủ 11 video, mọi phần có trang trong Course Book.
  - *Đợt 54:* Unit 9 · Money, đưa lên `main` từng phần (P2-90): đủ 12 video, mọi phần có trang trong Course Book.
  - *Đợt 55:* Unit 10 · Feelings, đưa lên `main` từng phần (P2-91): đủ 13 video, mọi phần có trang trong Course Book — hết các unit của Section 2.
  - *Đợt 56:* Unit 11 · Health, đưa lên `main` từng phần (P2-92): đủ 13 video, mọi phần có trang trong Course Book.
  - *Đợt 57:* Unit 12 · Nature, đưa lên `main` từng phần (P2-94): đủ 18 video, mọi phần có trang trong Course Book.
  - *Đợt 58:* Unit 13 · Construction, đưa lên `main` từng phần (P2-95): đủ 17 video, mọi phần có trang trong Course Book.
  - *Đợt 59:* Unit 14 · Technology, đưa lên `main` từng phần (P2-96): đủ 19 video, mọi phần có trang trong Course Book.
  - *Đợt 60:* Unit 15 · Society, đưa lên `main` từng phần (P2-97): đủ 28 video, mọi phần có trang trong Course Book.
- [x] **P2-34** Video **Unit 1 · Writing 1** (organizing your writing) và **Writing 2** (types of letter / starting and ending letters), mỗi video kết thúc bằng một **thư mẫu đọc thành tiếng** (Writing 1: thư thân mật 160 từ đi qua đủ 6 bước; Writing 2: thư trang trọng hỏi thông tin 154 từ). Gắn vào hoạt động Unit 1 · Writing (phiên 4 và 5).
  - *Đợt 5:* thêm kiểu cảnh `order` (sắp xếp các bước), `timing` (chia 20 phút), `letter` (thư mẫu cả trang, đoạn đang đọc tô màu, ghi chú lề, đếm từ) và dòng `read`; cảnh `pairs` cho phép hai dòng chữ.
- [x] **P2-35** Video **Unit 1 · Writing 3** (organizing points in a personal letter): giải bài A (chọn ý), B (đọc thư của Bruno, sắp xếp 9 ý theo thứ tự xuất hiện), C (điền lời chào, lời kết), cách Bruno chia đoạn, **thư mẫu của Lan 156 từ** cùng dạng đề, và cách làm bài viết Workbook trang 6.
  - *Đợt 6:* Workbook **không có** trong bộ sách đã nhập (`book.yaml › missing: work-book`) nên chưa giải được đề Workbook trang 6; video chỉ hướng dẫn cách làm. Cần ảnh trang 6 hoặc file Workbook để làm video giải đề (P2-36).
- [x] **P2-37** Video **Unit 1 · Vocabulary 1–3** (members of your family, stages of life, key words to speak): nghe – chép 10 từ (đáp án theo Tapescript Track 3), phát âm /ʌ/, gắn tranh và sắp xếp các giai đoạn cuộc đời, 6 từ khóa với câu trả lời mẫu, lỗi hay gặp, thêm ví dụ (dạng từ, câu trả lời mẫu "Tell me about your family"). Thẻ unit nay là **mục lục video theo từng phần** (Speaking & Vocabulary: Speaking 1 · Speaking 2 · Vocabulary 1–3; Writing: Writing 1 · 2 · 3).
  - *Đợt 7:* kiểu cảnh `blanks` (nghe – chép, ô trống mở dần, mẹo chính tả), `order` có `label`; `groupLessons` trong `core.js`.
- [x] **P2-38** Nút **phóng to / thu nhỏ** của trình xem trang sách hoạt động: 8 mức 50%–300% (100% = vừa bề ngang khung), nút giữa hiện mức đang dùng và bấm để về vừa khung, phím `+` `-` `0`; mức phóng giữ khi lật trang.
  - *Đợt 8:* lỗi cũ: mức nhỏ nhất là 100% nên nút − không làm gì; trên màn hình độ nét cao (dpr 2) nút + kẹt sau một lần vì cỡ hiển thị bị gắn với trần điểm ảnh của canvas. Nay cỡ hiển thị theo mức phóng, chỉ độ phân giải ảnh có trần; đổi cỡ ngay bằng CSS rồi vẽ lại vào canvas mới (không chớp trắng), giữ điểm giữa khung nhìn.
- [x] **P2-39** Video **Unit 1 · Consolidation** (Speaking A–C về Phần 1 bài thi Nói, Vocabulary A–C: từ gia đình, dạng từ, trọng âm theo Track 8, sửa 8 lỗi) và **Exam practice** tách hai video: **Listening** (điền ghi chú 1–4, trắc nghiệm 5–7, bản đồ 8–9; Emma đóng lễ tân, Tom đóng khách, đọc lại Track 9 theo Tapescript vì bộ sách không có file nghe này) và **Reading** (đọc lướt chọn chủ đề, Emma đọc bài, từ khóa, nối câu với đoạn A–E, mẹo dạng bài). Thẻ Unit 1 có 9 video trong 4 phần, xếp theo thứ tự trong sách.
  - *Đợt 9:* kiểu cảnh `mcq` (trắc nghiệm, `keys` cho nhãn 1/2/3), `blanks` dạng câu điền từ (`q` chứa `___`, `hint` = từ gốc), trường cảnh `hide_text` (bài nghe không lộ lời thoại) và `roles` (vai trong cảnh); `groupLessons(lessons, order)` xếp phần theo `book.json`.
- [x] **P2-40** **Hồ sơ video bài giảng** làm căn cứ cho Unit 2: [06-video-bai-giang.md](06-video-bai-giang.md) — bảng độ phủ Unit 1 (phần nào có video, phần nào chưa và vì sao), lịch sử 9 video, quy trình làm một video, danh mục kiểu cảnh, bảng cách đọc `say`, lỗi đã gặp, kế hoạch Unit 2 theo từng phần; lệnh `python -m lesson_video coverage` in lại bảng độ phủ.
- [x] **P2-41** Video **Unit 2 · Learning** — 12 video, mọi phần có trang sách: Speaking & Vocabulary (Vocabulary 1 & Speaking 1; Speaking 2 & Vocabulary 2), **Listening** (numbers; months, ordinals, dates; Listening 2 — phát file nghe của sách Track 15–22), **Reading** (scanning; practise scanning), Writing (1 & 2; 3 & 4 kèm thư phàn nàn hoàn chỉnh), Consolidation, Exam practice (Reading; Writing kèm thư mẫu Answer key). Thẻ Unit 2 hiện 12 video trong 6 phần theo thứ tự sách.
  - *Đợt 10:* công cụ thêm dòng `track` (+ `start`, `end`) phát file MP3 của sách trong video, cảnh `passage` (bài đọc kèm phụ đề, `mark` tô vàng từ khóa khi dò tìm), `words` cho thư chia hai trang, người nói thứ ba (Mai `af_bella`), câu điền từ dài tự thu nhỏ, đáp án ✓/✗ trong cảnh `match`. Hồ sơ [06-video-bai-giang.md](06-video-bai-giang.md) cập nhật bảng độ phủ Unit 2, lịch sử 21 video, kế hoạch Unit 3.
- [x] **P2-42** Video **Unit 1 · Listening** (Listening 1: đoán loại thông tin, phát Track 5 rồi phát lại từng câu để chữa; Listening 2: phiếu nhân viên Esco Engineering, phát Track 7, đáp án theo Answer key) và **Unit 1 · Reading** (Reading 1: skimming — nối 6 văn bản với nguồn và mục đích; Reading 2: practise skimming — theo Answer key, từ vựng trong ngữ cảnh). Thẻ Unit 1 có 13 video trong 6 phần.
  - *Đợt 11:* phát lại từng câu của một track bằng `start` / `end` (mốc lấy bằng ffmpeg silencedetect); ô gợi ý của câu điền từ nới rộng cho gợi ý dài; hồ sơ 06 ghi phạm vi chỉ Course Book.
- [x] **P2-43** Video **Unit 3 · Work** — 11 video, mọi phần có trang sách: Speaking & Vocabulary (Speaking 1 & Vocabulary 1; Speaking 2 — Phần 2 bài thi Nói, bài nói mẫu 2 phút), Listening (gist — phát Track 31–32; Listening 2 — phát Track 33, phát lại từng đoạn), Reading (scanning for paraphrased language; job advertisements), Writing (register; letter of application kèm thư mẫu Answer key), Consolidation, Exam practice (Listening — Track 37 đọc lại bằng bốn giọng; Reading). Thẻ Unit 3 có 11 video trong 6 phần.
  - *Đợt 12:* `image.grid` (dải tranh → lưới 2×2), phương án `mcq` hai dòng, `passage` dài thu gọn đoạn không đang giảng (chữ ≥ 19), `mark` tô qua chỗ ngắt dòng, giọng thứ tư (Jerry `am_liam`).
- [x] **P2-36** ~~Video giải bài tập Workbook (Unit 1 trang 6, Unit 2 trang 8, …)~~ — **bỏ** (đợt 11): bộ sách không có Workbook; người dùng chốt chỉ làm video cho Course Book.
- [x] **P2-44** **Nghe / xem lặp lại** trong tab Sách để nghe đi nghe lại một bài trong thời gian dài.
  - Hàng *Lặp lại* trên thanh audio và trên danh sách video của mỗi hoạt động có ba chế độ: Tắt, lặp bài này, lặp cả danh sách.
  - Audio sang track sau tự phát tiếp, kể cả khi màn hình khóa.
  - Hẹn giờ dừng 15 phút – 3 giờ.
  - Đếm số lượt đã nghe hết, thời gian nghe lần này và cả ngày.
  - Đoạn A–B cho cả video.
  - Nút *Lặp chương này* cho video.
  - Phát một bài thì bài khác dừng.
  - Nút bài trước / bài sau trên màn hình khóa.
  - *Đợt 13:* hàm thuần `nextOnEnd`, `sleepLeft`, `addListen`, `chapterRange`, `fmtHms` trong `core.js` kèm test; thêm một bước e2e.
- [x] **P2-45** **4 video luyện nói thêm Unit 1 · Life** (`U01-speaking-practice`, `-2`, `-3`, `-4`), làm theo yêu cầu người học, không theo trang sách.
  - Tom và Emma hỏi đáp qua lại: gia đình, nơi ở, tuổi thơ, thời gian rảnh, việc học, các giai đoạn cuộc đời, lễ Tết, bạn bè, tương lai, sinh hoạt hằng ngày, tên gọi, ảnh.
  - 4 buổi thi thử Speaking, Tom và Emma thay nhau làm giám khảo. Có thẻ đề và ghi chú Phần 2, 5 bài nói mẫu hiện chữ theo đoạn, câu hỏi Phần 3.
  - Không có khoảng lặng chờ: người học tự tạm dừng video để trả lời.
  - Gắn vào phần Speaking & Vocabulary: Unit 1 có 17 video.
  - *Đợt 14:* công cụ thêm cảnh `shadow` và dòng `echo: true` (khoảng lặng đếm ngược để nhắc lại). Bản đầu của video dùng hai tính năng này; người học muốn tự tạm dừng nên bản cuối bỏ, công cụ vẫn giữ.
  - *Đợt 14:* cảnh `letter` có `roles` thì nhãn ghi "đang nói".
- [x] **P2-46** **Lộ trình tiếng Nhật JLPT N5 với GENKI I (3rd Edition)** trong tab Sách: [07-lo-trinh-n5-tieng-nhat.md](07-lo-trinh-n5-tieng-nhat.md).
  - `books/catalog.json` có `courses` (`ielts`, `ja-n5`); màn danh sách gom sách theo lộ trình, trình độ "JLPT N5 · CEFR A1", nhịp 3–5 phiên/tuần lấy từ `plan.rules.paceOptions`.
  - Mẫu `lessons-v1` của agent nhập sách: các bước học, chỗ trong sách của từng bước (`refs`: trang in, khoảng track `K01-09..K01-23`, trang Workbook) khai hết trong `book.yaml`. Agent quét file, cắt PDF thành đoạn theo bài, kiểm tra mỗi track thuộc đúng một phiên.
  - `books/Genki/`: Unit 0 (hệ chữ, chào hỏi) + 12 bài × 6 phiên (Hội thoại & từ vựng, Part A ngữ pháp, Part B luyện tập, Part C ôn tập & nói – viết, Đọc – viết, Workbook) + 4 phiên ôn thi N5 = 78 phiên, 20 tuần; 286 track, 51 đoạn PDF. Ranh giới từng phần dò bằng OCR + soát bằng mắt.
  - *Đợt 15:* sửa nút "Tapescript của track" vẫn hiện khi track không có tapescript (`.btn[hidden]`).
- [x] **P2-47** **Đánh giá bản thiết kế "Genki I × IELTS Target 5.0" và 15 video bài 1–5** (Part A ngữ pháp, Part B mẫu câu, Part C chủ đề IELTS; 9:20).
  - Sửa số thứ tự điểm ngữ pháp theo mục lục sách, 日本の本 → 日本語の本, đoạn văn 7 câu, tốc độ Part C 0.90.
  - `lesson_video` đọc tiếng Nhật: cảnh `jp` ba tầng (furigana, romaji, tiếng Anh, tiếng Việt + Hán-Việt), giọng `jf_alpha` qua `misaki[ja]`, tốc độ theo người nói / từng câu; lệnh `check` so cách đọc với furigana và romaji.
  - *Đợt 15:* sửa video dài hơn tiếng khi chỉ có vài khung hình (`loudnorm` chạy ở bước riêng).
  - *Đợt 16:* 9 tập của bài 1–3 được thay bằng bốn video kỹ năng mỗi bài (P2-49); còn 6 tập của bài 4–5.
- [ ] **P2-48** Video N5 bài 5–12 theo mục 4.5 file 07: mỗi bài có video cho mọi bài tập của bốn phiên (Listening, Speaking 1–3, Writing, Reading), tranh trong sách, audio gốc; bài 5 thay ba tập ngắn hiện có. Bài 4 xong ở đợt 75 (P2-113).
  - *Đợt 16:* đổi kế hoạch cũ (tập 2–4 phút, `echo`, bỏ romaji) sang khung bốn kỹ năng đã làm cho bài 1–3 (P2-49).
- [x] **P2-49** **GENKI bài 1–3: bốn video kỹ năng 5–10 phút mỗi bài** (12 video, 1:24:22), thay 9 tập 27–43 giây của bản thiết kế.
  - Speaking gắn vào Part B, Writing vào Part C, Listening vào Hội thoại & từ vựng (audio hội thoại gốc K0u-01…04), Reading vào Đọc – viết (bài tập 読み書き với track Y). Làm Speaking và Writing trước theo yêu cầu người học.
  - Ngữ pháp của Part A giảng trong Speaking và Writing; ghi chú từng phiên của bài 1–3 trong `book.yaml` nói video có gì.
  - Cảnh `jp`: nhiều thẻ chọn bằng `focus` (số `k/n` trên thanh tiêu đề), dòng `track` phát file nghe của sách (nhãn "BOOK AUDIO"), thẻ đề `quiz: true`; lệnh `check` kiểm cách đọc theo từng thẻ.
  - Lệnh `prune`: bỏ khỏi `lessons.json` và xóa `.mp4` của video không còn kịch bản. GENKI còn 18 video.
  - Ngắt dòng của thẻ: vạch ngăn `|` `/` `・` trước `—` (không tách cặp), số thứ tự đi cùng phần sau, không dòng nào bắt đầu bằng vạch ngăn, dòng Latin đầy, tránh dòng cuối chỉ còn vài chữ.
  - Test: hồi quy "video GENKI khớp `lessons.json`", `prune`, cảnh nhiều thẻ + audio sách, kiểm cách đọc theo thẻ; e2e: Unit 1 có 4 video Listening → Reading dài 5–10 phút, nút Speaking mở phiên Part B.
- [x] **P2-50** **GENKI Unit 0: năm video để học không cần mở sách** (5 video, 34:09), theo yêu cầu người học chưa biết gì tiếng Nhật.
  - Phiên Hệ chữ: Hiragana 1 (46 chữ cơ bản, mẹo phát âm cho người Việt, chữ dễ nhầm, chữ in khác chữ viết tay, nghe – viết chữ cái, đọc từ đầu tiên), Hiragana 2 (゛゜, âm ghép ゃゅょ, っ, trường âm, ん, cao độ), Katakana & chữ Hán (bảng chữ, chữ dễ nhầm, ー, âm ngoại lai, từ vay mượn, tên tiếng Việt, bốn kiểu chữ Hán, âm On / Kun).
  - Phiên Chào hỏi & số đếm: Greetings (câu chào theo tình huống, cúi chào, 10 tình huống đố, tự giới thiệu), Numbers (0–100 như cách đếm tiếng Việt, ba bài luyện của sách, nghe – viết số dễ nhầm).
  - Phát audio gốc JWS-01 … JWS-13, K00-01, K00-02 trên thẻ có bảng chữ tương ứng; ghi chú phiên Unit 0 trỏ tới video.
  - `jpcard`: `\n` là xuống dòng bắt buộc, nên bảng chữ hiện mỗi hàng một dòng, hai hoặc ba cột như trong sách.
- [x] **P2-51** **Giai đoạn 0 · English Unlimited A2 Elementary trong tab Sách** (trước tuần 1, cho người học lại từ đầu hoặc dưới band 3.0): [08-giai-doan-0-a1-a2.md](08-giai-doan-0-a1-a2.md).
  - 79 phiên, 16 tuần ở nhịp 5 phiên/tuần:
    - Intro 2 phiên;
    - 14 unit × 5 phiên: Bài 1, Bài 2, Target activity, Explore Speaking / Writing, Look again;
    - một phiên ôn Achievement test sau Unit 4, 9, 14;
    - 4 phiên đề mẫu A2 Key để quyết định sang Giai đoạn 1.
  - Mỗi phiên mở đúng trang Coursebook, các track của phần đó và trang Teacher's Book có đáp án; 171 track, 32 đoạn PDF.
  - Track theo nhãn in trong sách (CD1 `Track No07.mp3` → 1.7). Track nào thuộc trang nào dò bằng OCR nhãn cam trên trang Coursebook, đối chiếu với "play recording X.Y" trong Teacher's Book: khớp 171/171.
  - `books/catalog.json`: thẻ A1 Starter (chờ Coursebook đầy đủ) và A2 đứng trước IELTS Target 5.0 trong nhóm IELTS.
  - Mẫu `lessons-v1`:
    - thư mục audio khai `track: "1.{n}"` khi mỗi đĩa đánh số lại từ 1;
    - một PDF khai hai lần (hai id, khác `page_offset`) khi giữa sách có trang quét trùng;
    - ghi chú bước dùng được mọi trường của mục;
    - báo cáo ghi đúng dấu khi độ lệch trang âm.
  - Test: nhãn track theo đĩa, PDF khai hai lần, định dạng `track` sai; hồi quy gói A2 thật (hợp lệ, chạy lại ra y hệt); e2e: thứ tự thẻ Giai đoạn 0, phiên Unit 6 mở trang in 50 qua đoạn `course-book-u6`, track 2.15–2.18.
- [ ] **P2-52** English Unlimited A1 Starter cho người bắt đầu từ con số 0: bộ tài liệu cũ (Teacher's Book, 2 CD, Teacher's Pack, Coursebook bản mẫu Unit 3 và 9) đã gỡ khỏi repo ngày 26/10; có đủ Coursebook, Teacher's Book và audio thì nhập như A2.
- [x] **P2-53** Video bài giảng Giai đoạn 0 (A2), làm như GENKI:
  - giảng tiếng Anh, chữ tiếng Việt trên màn hình, phát audio gốc, mỗi video 5–10 phút;
  - Intro và Unit 1–3 trước; Speaking và Writing trước, rồi Listening và Reading;
  - lời bài nghe phải chép lại từ audio (Coursebook thiếu phần Scripts).
  - *Đợt 19:* **Intro — 3 video (19:24)**: `U00-introductions` (Speaking · Introduce yourself), `U00-letters-numbers` (Listening · Letters, numbers and addresses), `U00-personal-info` (Grammar · Personal information, my / your, can); phát audio gốc 1.1–1.6.
    - Lệnh `lesson_video transcribe` (Parakeet TDT 0.6B v2 qua sherpa-onnx): chép lời 52 track của CD1 vào `work/transcripts/`, có mốc từng từ để cắt audio theo câu.
    - Thanh đầu video ghi tên sách lấy từ `book.json` (trước đây luôn là "IELTS Target 5.0").
    - Sổ tay làm video từng unit: file 08 mục 6 (bộ video mỗi unit, giọng, nguồn, quy trình, quy ước kịch bản, bảng `say`, lỗi đã gặp, độ phủ).
    - Test: tên sách trên thanh đầu, các hàm thuần của `transcribe`; hồi quy "video A2 khớp `lessons.json`"; e2e: unit Intro có ba video 5–10 phút, nút Grammar mở phiên Intro 2.
  - *Đợt 20:* **Unit 1 — 4 video (26:33)**: `U01-lesson-1` (Listening · Nice to meet you: people you know, 's, am / is / are), `U01-lesson-2` (Reading · Life's work: jobs, was / were), `U01-target` (Speaking · Talk about someone you know well), `U01-explore` (Explore Speaking · OK, greetings, Sorry, can you say that again?); phát audio gốc 1.7–1.19.
    - Sổ tay file 08 mục 6: thêm cách đọc `lives` / `live` (động từ), năm, ngày tháng, tên riêng Unit 2; lỗi nhãn tranh bị cắt khi dùng `grid`; dựng theo hàng đợi đúng thứ tự.
    - E2E: thẻ A2 có 7 video; Unit 1 có bốn nút video 5–10 phút theo thứ tự phiên (Listening, Reading, Speaking, Explore).
  - *Đợt 21:* **Unit 2 — 4 video (27:51)**: `U02-lesson-1` (Listening · I miss my friends: offers, requests, a / an / some), `U02-lesson-2` (Reading · Sofasurfing: present simple, interests and wants), `U02-target` (Speaking · Take care of a guest), `U02-explore` (Explore Writing · in, an email to ask for something); phát audio gốc 1.21–1.26 (1.27 thiếu: cắt câu từ 1.26).
    - Sổ tay file 08 mục 6.5: cách thay track thiếu; commit trong `git worktree` khi hàng đợi dựng còn chạy.
    - Lệnh `lesson_video phonemes`: soát cách Kokoro đọc, ⚠ ba lỗi đã gặp (động từ use, live, read). Sửa `use` → `yooz` ở 13 câu; dựng lại `U00-personal-info`, `U01-target`.
    - E2E: thẻ A2 có 11 video; Intro, Unit 1, Unit 2 có nút video 5–10 phút theo thứ tự phiên.
  - *Đợt 22:* **Unit 3 — 4 video (27:44)**: `U03-lesson-1` (Reading · Happiness is …: free time, pronouns, don't / doesn't), `U03-lesson-2` (Listening · Do you like New Year? always / often, do / does questions), `U03-target` (Speaking · Invite someone out), `U03-explore` (Explore Speaking · go, conversation topics, phone messages); phát audio gốc 1.31–1.42 (1.33, 1.36, 1.39 thiếu: xem sổ tay mục 6.5). Xong phần đã hẹn: Intro và Unit 1–3, 15 video.
    - E2E: thẻ A2 có 15 video; Unit 3 có bốn nút video theo thứ tự phiên (Reading, Listening, Speaking, Explore).
  - *Đợt 31:* **Unit 4 — 4 video (32:45), có hình trong sách** (P2-65): `U04-lesson-1` (Reading · Technology firsts), `U04-lesson-2` (Listening · Sang-mi's business trip), `U04-target` (Speaking · Talk about an important event), `U04-explore` (Explore Writing · have, an email giving news); phát audio gốc 1.45–1.53 (1.51 thiếu: Emma đọc, chấm trọng âm xem trên hình).
    - E2E: thẻ A2 có 19 video; Unit 4 có bốn nút video theo thứ tự phiên (Reading, Listening, Speaking, Explore).
  - *Đợt 32:* **Unit 5 — 4 video (33:05), đáp án hiện sau khi đọc / nghe xong, bảng từ A2 cuối mỗi video** (P2-66): `U05-lesson-1` (Reading · I live here but I work 800 km away), `U05-lesson-2` (Listening · House-sitting), `U05-target` (Speaking · Rent a room), `U05-explore` (Explore Speaking · on, personal space, showing interest); phát audio gốc 2.1–2.10 (CD2 chép lời 2.1–2.14).
    - E2E: thẻ A2 có 23 video; Unit 5 có bốn nút video theo thứ tự phiên (Reading, Listening, Speaking, Explore).
  - *Đợt 33:* **Unit 5 làm đủ mọi bài trong sách — 4 video (45:30)** (P2-67): `U05-lesson-1` 9:40, `U05-lesson-2` 16:35 (thêm audio 2.6 và bảy bài đã bỏ để giữ dưới 10 phút), `U05-target` 7:33, `U05-explore` 11:43; sửa cách đọc "Ho Chi Minh City" ở `U04-target`.
    - E2E: nhãn video từ 10 phút trở lên; Unit 5 có video 16:35.
  - *Đợt 34:* **Unit 3–4 làm lại — 8 video (1:26:13), đủ mọi bài, đáp án hiện sau, bảng từ A2** (P2-68): Unit 3 43:22 (`U03-lesson-1` 10:57, `U03-lesson-2` 11:42, `U03-target` 5:47, `U03-explore` 14:57), Unit 4 42:50 (`U04-lesson-1` 13:18, `U04-lesson-2` 13:56, `U04-target` 6:32, `U04-explore` 9:04); phát mọi audio có trong bộ CD của bốn bài (1.33, 1.36, 1.39, 1.51 không có file).
    - E2E: thẻ A2 vẫn có 23 video; Unit 3, Unit 4 mỗi unit bốn nút video theo thứ tự phiên, nhãn từ 5 phút trở lên.
  - *Đợt 61:* **Unit 6 — 4 video (52:05)** (P2-98): `U06-lesson-1` (Listening · Shopping), `U06-lesson-2` (Reading · Weird fruit and veg), `U06-target` (Speaking · Order a meal), `U06-explore` (Explore Writing · this / that / these / those, a dictionary, short messages); phát audio gốc 2.15–2.20 có phụ đề từng câu (CD2 chép lời tới 2.22).
    - E2E: thẻ A2 có 27 video; Unit 6 có bốn nút video theo thứ tự phiên (Listening, Reading, Speaking, Explore).
  - *Đợt 62:* **Unit 7 — 4 video (51:12)** (P2-99): `U07-lesson-1` (Reading · So what do you do all day? jobs, study subjects, how you spend your time), `U07-lesson-2` (Listening · I'm just watching the news), `U07-target` (Speaking · Explain what you do), `U07-explore` (Explore Speaking · of, different workplaces, saying you're not sure about facts and numbers); phát audio gốc 2.23–2.32 có phụ đề từng câu.
    - E2E: thẻ A2 có 31 video; Unit 7 có bốn nút video theo thứ tự phiên (Reading, Listening, Speaking, Explore).
  - *Đợt 63:* **Unit 8 — 4 video (47:55)** (P2-100): `U08-lesson-1` (Listening · Family and friends), `U08-lesson-2` (Reading · Fashion sense), `U08-target` (Speaking · Describe someone you admire), `U08-explore` (Explore Writing · like, reading phonemic script, a web posting giving your opinion); phát audio gốc 2.35–2.44 có phụ đề từng câu.
    - E2E: thẻ A2 có 35 video; Unit 8 có bốn nút video theo thứ tự phiên (Listening, Reading, Speaking, Explore).
  - *Đợt 64:* **Unit 9 — 4 video (53:54)** (P2-101): `U09-lesson-1` (Listening · How do you get there? transport, getting information, sentence stress), `U09-lesson-2` (Reading · King of the road), `U09-target` (Speaking · Buy a ticket), `U09-explore` (Explore Speaking · get, transport culture, checking and correcting information); phát audio gốc 2.47–2.55 có phụ đề từng câu.
    - E2E: thẻ A2 có 39 video; Unit 9 có bốn nút video theo thứ tự phiên (Listening, Reading, Speaking, Explore).
  - *Đợt 65:* **Unit 10 — 4 video (46:51)** (P2-102): `U10-lesson-1` (Reading · World cinema), `U10-lesson-2` (Listening · What are you doing tonight? texts, a phone call, future arrangements), `U10-target` (Speaking · Arrange a film night), `U10-explore` (Explore Writing · about, vowel symbols, invitations, replies and thank-you notes); phát audio gốc 3.1–3.10 có phụ đề từng câu.
    - E2E: thẻ A2 có 43 video; Unit 10 có bốn nút video theo thứ tự phiên (Reading, Listening, Speaking, Explore).
  - *Đợt 66:* **Unit 11 — 4 video (46:31)** (P2-103): `U11-lesson-1` (Listening · At the airport), `U11-lesson-2` (Reading · A traveller's tale), `U11-target` (Speaking · Describe a journey), `U11-explore` (Explore Speaking · at, saying sorry, keeping a conversation going); phát audio gốc 3.14–3.23 có phụ đề từng câu.
    - E2E: thẻ A2 có 47 video; Unit 11 có bốn nút video theo thứ tự phiên (Listening, Reading, Speaking, Explore).
  - *Đợt 67:* **Unit 12 — 4 video (43:47)** (P2-104): `U12-lesson-1` (Listening · The body and health, at the pharmacy, instructions on medicines), `U12-lesson-2` (Reading · Home remedies, giving advice, if you get stomach ache …), `U12-target` (Speaking · Give advice), `U12-explore` (Explore Writing · take, learning collocations, emails and notes saying sorry); phát audio gốc 3.27–3.35 có phụ đề từng câu.
    - E2E: thẻ A2 có 51 video; Unit 12 có bốn nút video theo thứ tự phiên (Listening, Reading, Speaking, Explore).
  - *Đợt 68:* **Unit 13 — 4 video (51:45)** (P2-105): `U13-lesson-1` (Reading · I've never …), `U13-lesson-2` (Listening · Great places), `U13-target` (Speaking · Get information and recommendations), `U13-explore` (Explore Speaking · thing, your experiences, starting and finishing conversations); phát audio gốc 3.38–3.46 có phụ đề từng câu.
    - E2E: thẻ A2 có 55 video; Unit 13 có bốn nút video theo thứ tự phiên (Reading, Listening, Speaking, Explore).
  - *Đợt 69:* **Unit 14 — 4 video (50:50)** (P2-106): `U14-lesson-1` (Reading · Exercising your brain), `U14-lesson-2` (Listening · Barry Cox), `U14-target` (Speaking · Plan a weekend break), `U14-explore` (Explore Writing · really, ways to learn languages, an email to an old friend); phát audio gốc 3.50–3.57 có phụ đề từng câu.
    - E2E: thẻ A2 có 59 video; Unit 14 có bốn nút video theo thứ tự phiên (Reading, Listening, Speaking, Explore).
  - **Đủ sách (đợt 69):** Intro và Unit 1–14, 59 video, 10 giờ 51 phút; riêng đợt 62–69 (Unit 7–14) 32 video, 6 giờ 33 phút. Trang Look again không có video riêng (file 08 mục 6.1). Intro và Unit 1–2 (11 video) còn theo khuôn cũ: chưa có bảng từ A2, rất ít hình trong sách, chưa có phụ đề audio; Unit 3 (4 video) chỉ thiếu phụ đề audio. Làm lại từ đợt 71 (P2-109 trở đi).
- [x] **P2-54** **GENKI Unit 0 làm lại: 19 video ngắn, chữ sáng theo chỗ đang đọc** (19 video, 1:10:43), theo góp ý của người học: chữ trên màn hình không khớp lời Emma, giọng Nhật đọc mà không có lời dịch, học quá nhanh, cả đoạn hiện một lúc nên không biết đang đọc tới đâu, không nói bài học để làm gì. Chi tiết: file 07 mục 4.
  - 19 video 2–5 phút thay 5 video 6–8 phút: Start here (Unit 0 học gì, để làm gì, cách xem video), Hiragana 1–9 (nguyên âm, từng cặp hàng, luyện tập, ゛゜, âm ghép, っ và trường âm), Katakana 1–4 (hàng ア–ホ, hàng マ–ン và cả bảng, dấu và ー, từ mượn và chữ Hán), Greetings 1–3 (câu chào, tạm biệt – ở nhà – bữa ăn – gặp lần đầu, luyện 10 tình huống), Numbers 1–2. Mỗi video mở đầu bằng "học gì, để làm gì".
  - Cảnh `jp`: tầng 2–3 hiện đúng câu đang nói (lời Emma + bản dịch tiếng Việt; câu tiếng Nhật và audio sách + nghĩa tiếng Anh, tiếng Việt); chữ đang đọc nền cam, chữ vừa đọc nền xanh nhạt, romaji sáng theo; `wait` / `echo` có nhãn YOUR TURN và vòng đếm ngược.
  - Dòng thoại mới: `en`, `hl`, `step` (và `step` của bài). Câu tiếng Nhật nhiều phần đọc từng phần; audio của sách tách theo khoảng lặng, chỗ nghỉ giãn ra. Mốc thời gian audio JWS / K00 lấy bằng ASR (file 07 mục 4.6).
  - Nhịp chậm hơn: Emma 0.9, Yuki / Takeshi 0.78, nghỉ 0.8 giây giữa hai câu; mỗi chữ cái Yuki đọc riêng rồi chờ người học nhắc lại.
  - Đọc đúng: âm ghép đọc riêng (みょ, りょ, ぎょ) đưa thẳng âm vị cho Kokoro; `check` so từng phần của câu đọc từng phần, báo chữ cái đọc riêng bị đọc như trợ từ (へ → "e") và số đoạn audio khác số chữ được tô.
  - Test: chữ của thẻ / romaji / các phần của câu, `reading_plan`, đọc từng chữ trong `timeline`, tách audio theo khoảng lặng (file wav giả), tầng 2–3 theo câu, vẽ tô sáng và đếm ngược, kiểm cách đọc từng phần, âm vị âm ghép; e2e: thẻ GENKI có 37 video, Unit 0 có 19 nút video 2–5 phút theo thứ tự.
- [x] **P2-55** **4 video luyện nói thêm Unit 2 · Learning, bỏ đếm ngược ở "Đến lượt bạn"** (đợt 24), theo yêu cầu người học. Chi tiết và khuôn cho các unit sau: [06-video-bai-giang.md](06-video-bai-giang.md) mục 2 và 9.
  - Bốn video `U02-speaking-practice`, `-2`, `-3`, `-4` theo khuôn Unit 1 (P2-45). Tom và Emma hỏi đáp qua lại 62 câu về thời đi học, môn học, thầy cô, học ngoại ngữ, kỹ năng mới, thi cử, cách học, đại học, học với công nghệ.
  - 4 buổi thi thử Speaking, Tom và Emma thay nhau làm giám khảo. Phần 2 có 5 bài nói mẫu: thầy giáo giúp mình, học lái xe, kỳ thi quan trọng (hai người cùng thẻ), khóa học muốn theo.
  - Không có khoảng lặng chờ. Gắn vào phần Speaking & Vocabulary: Unit 2 có 16 video.
  - Cả 7 cảnh "Đến lượt bạn" của Unit 2 không còn đếm ngược (trước đây 5–15 giây mỗi câu). Emma nhắc tạm dừng video rồi đọc hết câu hỏi. Đã dựng lại `U02-speaking-1`, `-2`, `U02-consolidation`, `U02-reading-1`, `U02-listening-2`, sửa luôn 8 câu "use" bị đọc thành /juːs/.
  - Công cụ: cảnh `practice` không có `wait` / `echo` thì vẽ cả danh sách câu hỏi kèm gợi ý, dải "Pause the video and answer out loud", tô câu đang đọc (`Scene.self_paced`).
  - Hồ sơ cho các unit sau (file 06 mục 9): khuôn 4 video, quy ước viết, hồ sơ nhân vật Tom / Emma, chủ đề và thẻ đề đã dùng, gợi ý Unit 3–4, các bước.
  - Test: cảnh `practice` tự tạm dừng (không đếm ngược, tô đúng hàng); hồi quy "cảnh practice của Unit 2 không đếm ngược, Unit 1–2 mỗi unit 4 video luyện nói không có khoảng lặng chờ". Node: nhóm Speaking & Vocabulary của Unit 2 có 6 video đúng thứ tự. E2E: Unit 2 có 16 video, nút Speaking practice 1 mở phiên Speaking & Vocabulary với 6 video đúng thứ tự.
- [x] **P2-56** **4 video luyện nói thêm Unit 3 · Work, bỏ đếm ngược ở "Đến lượt bạn" của Unit 3** (đợt 25), theo yêu cầu người học. Chi tiết: [06-video-bai-giang.md](06-video-bai-giang.md) mục 3 và 9.
  - Bốn video `U03-speaking-practice`, `-2`, `-3`, `-4` theo khuôn file 06 mục 9. Tom và Emma hỏi đáp qua lại 62 câu về việc làm thêm, công việc mơ ước, đồng nghiệp và sếp, xin việc và phỏng vấn, giờ làm và đi làm, làm việc ở nhà, kỹ năng và phẩm chất, nghề nghiệp ở Việt Nam và ở Anh.
  - 4 buổi thi thử Speaking, Tom và Emma thay nhau làm giám khảo. Phần 2 có 5 bài nói mẫu: việc làm thêm, anh trai có nghề thú vị, công việc muốn làm (hai người cùng thẻ), buổi phỏng vấn thực tập.
  - Không có khoảng lặng chờ. Gắn vào phần Speaking & Vocabulary: Unit 3 có 15 video.
  - Cả 3 cảnh "Đến lượt bạn" của Unit 3 không còn đếm ngược (trước đây 30–60 giây): Speaking 1B, Speaking 2C, Consolidation E. Emma nói rõ cần chuẩn bị và nói bao lâu rồi để người học tự tạm dừng. Đã dựng lại `U03-speaking-1`, `-2`, `U03-consolidation`.
  - Sửa cho khớp hồ sơ nhân vật: nghề của bố, mẹ, chị Tom (`U03-speaking-2` bài A) và nghề Tom muốn làm (`U03-speaking-1` bài 1D).
  - Hồ sơ nhân vật thêm phần công việc; bảng chủ đề, thẻ đề đã dùng thêm Unit 3 (file 06 mục 9.4–9.6).
  - Test: hồi quy "cảnh practice của Unit 2–3 không đếm ngược, Unit 1–3 mỗi unit 4 video luyện nói". Node: nhóm Speaking & Vocabulary của Unit 3 có 6 video đúng thứ tự. E2E: Unit 3 có 15 video, nút Speaking practice 4 mở phiên Speaking & Vocabulary với 6 video đúng thứ tự.
- [ ] **P2-57** Video luyện nói thêm cho Unit 4 trở đi, theo khuôn file 06 mục 9 (gợi ý Unit 4 ở mục 9.6). Muốn thì bỏ thêm đếm ngược ở "Đến lượt bạn" của Unit 1 (Speaking 1–2, Consolidation).
  - *Đợt 31:* video sách Unit 4 đã đủ (P2-65); 4 video luyện nói thêm Unit 4 vẫn chưa làm.
- [x] **P2-58** **Oxford Word Skills Basic trong tab Sách, video Unit 1–7** (đợt 26), theo yêu cầu người học. Đây là sách từ vựng A1–A2 học song song với giáo trình chính; mỗi video 7–10 phút, không đếm ngược, có 1–2 phần luyện nói theo chủ đề của unit. Chi tiết: [09-oxford-word-skills-basic.md](09-oxford-word-skills-basic.md).
  - **92 phiên 30 phút**, 19 tuần ở nhịp 5 phiên/tuần:
    - Starter unit;
    - 80 unit, mỗi unit một phiên;
    - 11 phiên Review, mỗi module một phiên.
  - Mỗi phiên mở đúng trang sách và trang Answer key của unit; 122 đoạn PDF.
  - Bản quét thiếu hai trang trắng (tr. 204, 236), nên một PDF khai ba lần: `course-book`, `answer-key`, `word-list`. Độ lệch dò bằng OCR chân trang (đọc được số ở 244/254 trang). Trang Answer key của từng unit dò bằng OCR tiêu đề "Unit N".
  - `books/catalog.json`: thẻ đứng sau English Unlimited A2, trước IELTS Target 5.0. Ghi chú nhóm IELTS nói cách học song song.
  - Mẫu `lessons-v1`: tên bước dùng được `{title}`, `{no}`… như ghi chú, nên mỗi phiên mang tên chủ đề ("Unit 1 · Numbers · từ vựng, bài tập, nói").
  - **7 video Unit 1–7** (module Basic English), mỗi video:
    - từ vựng của trang sách, chữa bài theo Answer key;
    - "Nghe và viết";
    - Nói 1: Tom và Emma hỏi đáp;
    - Nói 2: đến lượt bạn, tự tạm dừng;
    - tổng kết.

    Không có `wait` / `echo`. Phần thêm ngoài sách chọn theo IELTS:
    - đoán đồ vật qua mô tả, như khi quên từ lúc thi nói;
    - đoán loại từ cần điền;
    - nghe đánh vần tên;
    - chủ đề Part 1 "Bags", "Pens and writing".
  - Answer key in nhầm Unit 6 bài 2 (đảo 4↔5, 8↔9): video đưa đáp án đúng, file 09 mục 3.3 ghi lại.
  - Lệnh `phonemes` đánh ⚠ động từ "close" (/kloʊs/ → `cloze`). Đã sửa `U03-exam-listening` của IELTS Target 5.0 (Track 37) và dựng lại.
  - Test:
    - gói sách thật hợp lệ, chạy lại ra y hệt (tên phiên có chủ đề, ba lần khai PDF, nút Answer key, Unit 72 có bảng động từ bất quy tắc);
    - tên bước có chỗ thay sai bị từ chối;
    - video khớp `lessons.json`; mỗi video 7–10 phút, không `wait` / `echo`, có `qa` và `practice` tự tạm dừng;
    - `phonemes` bắt "close";
    - e2e: thứ tự menu Sách, thẻ 92 phiên × 30 phút, Unit 1–7 mỗi unit một video 7–10 phút, thẻ unit một trang ghi "Trang 21" (không phải "21–21"), phiên Unit 6 mở trang in 21 (PDF 22) và Answer key tr. 206.
- [x] **P2-59** Video Oxford Word Skills Basic từ Unit 8 (module People) trở đi, theo khuôn file 09 mục 5. Làm thêm video cho phiên Review nếu người học cần.
  - *Đợt 29:* xong module People, Unit 8–16 (P2-63). Còn Unit 17 trở đi; kế hoạch module Everyday life ở file 09 mục 5.8.
  - *Đợt 30:* Unit 1–7 thêm hình trong sách (P2-64); Unit 17 trở đi cũng phải có ít nhất một cảnh có hình (test kiểm).
  - *Đợt 36:* mỗi unit 1–16 thêm một video nghe – viết 10 phút (P2-70). Unit 17 trở đi mỗi unit hai video: bài giảng (file 09
    mục 5) và nghe – viết (mục 5.9).
  - *Đợt 37:* xong module Everyday life, Unit 17–23 — 14 video (P2-72). Còn Unit 24 trở đi; module Food and drink ở cuối file 09
    mục 5.8.
  - *Đợt 38:* xong module Food and drink, Unit 24–28 — 10 video (P2-73). Còn Unit 29 trở đi; module Getting around ở cuối file 09
    mục 5.8.
  - *Đợt 39:* xong module Getting around, Unit 29–33 — 10 video (P2-74). Còn Unit 34 trở đi; module Places ở cuối file 09 mục 5.8.
  - *Đợt 40:* xong module Places, Unit 34–41 — 16 video (P2-75). Còn Unit 42 trở đi; module Study and work ở cuối file 09 mục 5.8.
  - *Đợt 41:* xong module Study and work, Unit 42–47 — 12 video (P2-76). Còn Unit 48 trở đi; module Hobbies and interests ở cuối file 09 mục 5.8.
  - *Đợt 42:* module Hobbies and interests, đưa lên `main` từng unit — xong Unit 48–53 (12 video, P2-77). Còn Unit 54 trở đi; module Holidays ở cuối file 09 mục 5.8.
  - *Đợt 43:* module Holidays, đưa lên `main` từng unit — xong Unit 54–59 (12 video, P2-78). Còn Unit 60 trở đi; module Social English ở cuối file 09 mục 5.8.
  - *Đợt 44:* module Social English, đưa lên `main` từng unit — xong Unit 60–69 (20 video, P2-79). Còn Unit 70 trở đi; module Language ở cuối file 09 mục 5.8.
  - *Đợt 49:* module Language, đưa lên `main` từng unit — xong Unit 70–80 (22 video, P2-84). Đủ video Unit 1–80 (160 video);
    phiên Review chưa có video — làm nếu người học cần.
  - *Đợt 50:* người học yêu cầu video cho các phiên Review (P2-85, file 09 mục 5.11).
- [x] **P2-60** **GENKI Unit 0: gom thành bảy video 7–10 phút, bỏ đếm ngược** (đợt 27, 7 video, 1:00:10), theo yêu cầu người học. Chi tiết: file 07 mục 4.1, 4.4.
  - 19 video 2,5–5 phút của đợt 23 gom thành 7 video theo thứ tự học: Hiragana 1 (Unit 0 học gì, cách xem video, ba loại chữ, nguyên âm, hàng か さ), Hiragana 2 (hàng た → ん, cả bảng), Hiragana 3 (luyện tập, ゛゜, ゃゅょ), Hiragana 4 & Katakana 1 (っ, trường âm, bảng katakana), Katakana 2 (chữ dễ nhầm, dấu và ー, từ mượn, chữ Hán), Greetings, Numbers.
  - Không còn `wait` / `echo`: nhắc lại trong khoảng nghỉ sau mỗi chữ hoặc đọc cùng Yuki; câu đố nghỉ 3 giây (nghe – viết 2,5 giây) rồi tới đáp án, Emma nhắc "Pause the video if you need more time"; viết tay, tự giới thiệu, đếm 1–20 thì tự tạm dừng video.
  - Giữ nguyên tô sáng chữ đang đọc, lời dịch từng câu, nhịp chậm, audio gốc; mỗi video mở đầu bằng "học gì, để làm gì", mỗi phần mở bằng câu dẫn "Next: …".
  - Test: Unit 0 có 7 video 7–10 phút, không `wait` / `echo`; e2e: thẻ GENKI có 25 video, Unit 0 có 7 nút theo thứ tự (Hiragana × 4, Katakana, Greetings, Numbers), mỗi video 7–10 phút.
- [ ] **P2-61** Video GENKI bài 1–3 và 5 theo kiểu Unit 0 và bài 4 (đợt 75: đủ bài tập, lời dịch từng câu) (tầng 2–3 theo câu đang nói, tô sáng chỗ đang đọc, 7–10 phút, không đếm ngược) nếu người học cần; bài 6–12 làm theo kế hoạch ở file 07 mục 4.5.
- [x] **P2-62** **Giao diện trải hết bề ngang trên màn hình rộng** (đợt 28), theo yêu cầu người học: trước đây nội dung chỉ nằm trong cột 700px ở giữa, bên phải bỏ trống.
  - Từ 900px trở lên (menu nằm dọc bên trái): header và nội dung trải hết bề ngang bên phải menu, lề hai bên 28px. Dưới 900px (điện thoại) giữ nguyên.
  - Video bài giảng rộng bằng khung nhưng không cao quá màn hình (`width: min(100%, (100vh − 190px) × 16/9)`), căn giữa.
  - E2E: ở khung 1440×900, `main` bắt đầu ngay sau menu và chạm mép phải, header rộng hơn 1100px, video Unit 6 (Oxford Word Skills Basic) rộng hơn 900px mà vẫn thấp hơn màn hình.
- [x] **P2-63** **Oxford Word Skills Basic module People: 9 video Unit 8–16, hình trong sách, unit khó tới 15 phút** (đợt 29, 1:22:54), theo yêu cầu người học: làm tiếp Unit 8–16; topic nào khó thì kéo video tới 15 phút để ôn tập và luyện nói chung; đưa hình trong sách vào bài giảng. Chi tiết: [09-oxford-word-skills-basic.md](09-oxford-word-skills-basic.md) mục 5.
  - 5 unit thường 7:10–8:12; 4 unit khó (My family, Describing people, Character, Feelings) 10:10–11:57: sau phần sách có ôn tập (sửa lỗi người Việt hay mắc, câu đố) và luyện nói chung (thẻ đề Part 2, bài nói mẫu của Tom và của Emma, người học tự nói, 3–4 câu thảo luận kiểu Part 3).
  - Cảnh `figure` mới: hình lớn cắt từ trang sách, mỗi mục có `box` (vùng trên hình) và `label`; dòng thoại `focus` vào mục nào thì khung đỏ hiện đúng vùng đó. `bullets` và câu điền từ `blanks` cũng nhận `image` (hình bên trái). `check` báo lỗi khi `image` / `box` khai sai.
  - Hình dùng ở cả 9 unit (32 cảnh): hội thoại lễ tân, phiếu mẫu, sơ đồ gia đình, 24 tranh động từ, tranh mặt và cơ thể, bảng tóc – mắt, bảng tuổi, bảng tính từ, đoạn văn có Glossary, tranh cảm xúc, khung Spotlight.
  - Hồ sơ nhân vật thêm gia đình, ngoại hình, tính cách của Tom và Emma (file 09 mục 5.7); sửa cho khớp video IELTS cũ (Khoa học y ở Hà Nội).
  - Test: `figure` và hình bên trái vẽ khung đỏ đúng vùng của mục đang nói (soát điểm ảnh), `image` / `box` sai bị từ chối; mỗi video Oxford 7–10 phút, unit khó (đánh dấu `UNIT KHÓ`) tới 15 phút và có bài nói mẫu, Unit 8–16 có hình; e2e: thẻ sách 16 video, Unit 1–16 mỗi unit một nút video đúng độ dài.
- [x] **P2-64** **Hình trong sách cho Unit 1–7 của Oxford Word Skills Basic** (đợt 30), nối tiếp P2-63: nay cả 16 video đều có hình. Chi tiết: [09-oxford-word-skills-basic.md](09-oxford-word-skills-basic.md) mục 5.3a, 5.7.
  - 16 cảnh có hình, khung đỏ theo chỗ đang giảng: bảng số, đồng hồ, bảng giờ trong ngày, bảng ngày – tháng, ảnh bốn mùa, bảng quốc tịch, bản đồ Anh và Ireland, bản đồ châu Âu (bài 3 Unit 4), tranh lớp học, câu có nhãn loại từ, bảng hỏi – đáp về từ.
  - Nội dung bài giảng giữ nguyên. Unit 3 tách cảnh "Thứ, tháng, mùa" thành bảng và ảnh bốn mùa; câu ở cảnh `figure` thêm nghĩa tiếng Việt (`vi`) vì cảnh này không còn danh sách từ.
  - Dựng lại 7 video, vẫn 7–8 phút. Test: mọi unit Oxford (1–16) có ít nhất một cảnh có hình.
- [x] **P2-65** **Video Unit 4 có hình trong sách: IELTS Target 5.0 (11 video) và Giai đoạn 0 · English Unlimited A2 (4 video)** (đợt 31), theo yêu cầu người học: "apply giống cho unit tiếp theo của sách IELTS Target 5.0 và sách A2". Chi tiết: [06-video-bai-giang.md](06-video-bai-giang.md) mục 3a, 4, 8; [08-giai-doan-0-a1-a2.md](08-giai-doan-0-a1-a2.md) mục 6.
  - IELTS Unit 4 · Achievements: đủ sáu phần có trang trong Course Book (Speaking & Vocabulary 2, Listening 2, Reading 2, Writing 2, Consolidation, Exam practice 2). Phát Track 41, 43 (mốc theo lời chép bằng `transcribe`); Track 39, 40, 44, 46 không có file nên các giọng đọc lại Tapescript.
  - A2 Unit 4 · Changes: bài 4.1, 4.2, Target activity, Explore, như Unit 1–3.
  - Mọi video có hình cắt từ trang sách (ảnh, bài đọc, Tapescript, Answer key, email), khung đỏ theo chỗ đang giảng, nhãn đỏ thường là đáp án. Trang nhiều chữ cắt thành dải cho chữ đủ to.
  - Test: video Unit 4 của hai sách có cảnh hình với `box`, không `wait` / `echo`; độ phủ Unit 1–4 của IELTS; e2e: Unit 4 IELTS có 11 nút video và nút Exam practice mở đúng phiên, thẻ A2 có 19 video.
  - Còn: 4 video luyện nói thêm Unit 4 (P2-57).
- [x] **P2-66** **Giai đoạn 0 Unit 5: đáp án hiện một lần sau khi đọc / nghe xong, bảng từ A2 cuối mỗi video** (đợt 32, 4 video, 33:05), theo yêu cầu người học: "tiếp tục unit tiếp theo cho sách A2 nhưng cần improve hiển thị đáp án tất cả sau khi đọc xong bài nếu có, hiện tại đa số hiển thị đáp án chung ngay lúc đọc" và "cuối mỗi video cần hiển thị hết từ vựng cho level A2 được sách sử dụng". Chi tiết: [08-giai-doan-0-a1-a2.md](08-giai-doan-0-a1-a2.md) mục 6.8, 6.9.
  - Unit 5 · Your space: bài 5.1, 5.2, Target activity, Explore, có hình trong sách như Unit 4. Câu hỏi hiện trước, phát bài nghe / đọc bài xong mới hiện tất cả đáp án một lần ("Here are all the answers.").
  - Cảnh mới `words`: lưới tối đa 18 ô (từ, từ loại, nghĩa tiếng Việt), ô đang đọc viền đỏ. Lệnh mới `lesson_video wordlist`: đọc bảng từ English Profile của sách (`*Wordlist.xls` → `work/wordlist.json`), in từ A2 của unit và báo từ chưa có trong cảnh `words`. Bốn video Unit 5 hiện đủ 59 từ A2 (28 + 16 + 8 + 7).
  - Test: cảnh `words` (tối đa 18 ô, thiếu nghĩa bị từ chối, viền đỏ theo từ đang đọc); `wordlist` (gộp nghĩa, báo từ còn thiếu, lệnh CLI); hồi quy Unit 5 (đáp án mở một lần sau mọi `track`, bảng từ ở cuối, đủ 59 từ, có hình với `box`, không `wait` / `echo`, dưới 10 phút); e2e thẻ A2 có 23 video, Unit 5 bốn nút.
  - Còn: Intro và Unit 1–4 (19 video) chưa có bảng từ và vẫn mở đáp án theo từng câu; làm lại nếu người học muốn.
- [x] **P2-67** **Video đủ mọi bài tập trong sách, dài hơn 10 phút khi cần** (đợt 33, Giai đoạn 0 Unit 5: 4 video, 45:30), theo yêu cầu người học: "nếu video dưới 10 phút không đủ cover bài trong sách thì tăng thêm cho đủ". Chi tiết: [08-giai-doan-0-a1-a2.md](08-giai-doan-0-a1-a2.md) mục 6.1, 6.4, 6.8.
  - Unit 5 làm lại cho đủ: bài 5.1 thêm Reading 5, Writing 3; bài 5.2 thêm Vocabulary 2c, Speaking 4, câu hỏi Listening 1, nghe lại 3b, Pronunciation 6 (audio 2.6 cả bài, rồi từng câu để luyện nói theo), Writing 7a, đóng vai 8; Target thêm 5c (đổi vai); Explore thêm Keyword 2b, Across cultures 3, Explore Speaking 1a, 2c (đọc lời thoại trên trang sách, khung đỏ ở câu tô xanh), 5a–b. Không làm được: Speaking 3b (lời bài nghe tr. 151) và Across cultures 4 (câu đố tr. 124), vì bản quét thiếu hai trang này.
  - Quy tắc mới: 5–10 phút là mức thường, không bỏ bài để giữ dưới 10 phút; trước khi dựng, đối chiếu danh sách bài tập của trang sách với kịch bản (CLAUDE.md; file 08 mục 6.1, 6.4).
  - Lệnh `phonemes` báo ⚠ "Ho Chi Minh" (Kokoro đọc Chi là /kaɪ/): sửa `say: Ho Chee Min` ở `U04-target` (A2), `U05-lesson-1`, `U05-explore` và IELTS `U04-speaking-2`, dựng lại hai video đã có (`U04-target` 6:22, IELTS `U04-speaking-2` 7:04).
  - Đoạn cắt từ bài nghe: đo mức âm ở điểm đầu / cuối và dời vào khoảng lặng (2.5 bài 3b; 2.7 bài 4 của Target bắt đầu giữa chữ "Sure").
  - Test: hồi quy Unit 5 phát đủ audio 2.1–2.10 và bài 5.2 dài hơn 10 phút; `phonemes` báo Ho Chi Minh; e2e nhận nhãn video từ 10 phút trở lên.
  - Còn: Intro và Unit 1–4 của Giai đoạn 0 chưa soát bài nào bị bỏ để giữ dưới 10 phút.
- [x] **P2-68** **Giai đoạn 0 Unit 3–4 làm lại: đủ mọi bài trong sách, đáp án hiện sau, bảng từ A2** (đợt 34, 8 video, 1:26:13), theo yêu cầu người học: "fix lại cho unit 3 và unit 4 luôn nhé ko bỏ bài và đáp án hiển thị ra sau nhé". Chi tiết: [08-giai-doan-0-a1-a2.md](08-giai-doan-0-a1-a2.md) mục 6.7–6.9.
  - Soát từng bài tập trang 26–32 (Unit 3) và 34–40 (Unit 4) với tám kịch bản: viết lại sáu, sửa `U03-target` và `U04-target`. Thêm các bài còn thiếu. Unit 3: Reading 1 (nối tranh A–D), Reading 2, Vocabulary 5a–b, Writing 6b, Grammar 2b, Keyword 1b–c, 2b–c, Across cultures 1, Explore Speaking 1, 2b, 4a–c, hội thoại 2 của bài 5a. Unit 4: Reading 4, Grammar 1b, Pronunciation 7c, câu hỏi Speaking 4a, Keyword 2a, 3, Independent learning 1, Explore Writing 2c, 3c. Không làm được: Speaking 3b của bài 3.1 (lời bài nghe tr. 149, bản quét thiếu trang).
  - Đáp án: làm trước (tạm dừng video), đọc / nghe xong mới hiện tất cả một lần. Bỏ nhãn đáp án dán trên bài báo, tranh, email lúc đang đọc (bản đợt 31). Các bài trước đây mở đáp án từng câu nay mở một lần. Bài thêm dấu câu làm trên hình trang sách rồi mới hiện câu đúng.
  - Bảng từ A2 cuối mỗi video: Unit 3 có 11 từ (4 + 2 + 3 + 2), Unit 4 có 31 (9 + 9 + 6 + 7). Unit 3 nay có hình trong sách ở cả bốn video.
  - Dựng lại 8 video: Unit 3 27:44 → 43:22, Unit 4 32:45 → 42:50.
  - Đáp án không lướt qua: 11 cảnh chỉ có "Here are all the answers." (đáp án hiện chưa tới 3 giây) nay đọc lại từng đáp án, khung đỏ theo mục; gồm cả `U05-explore` (Keyword 2a), dựng lại (11:59).
  - Lệnh `phonemes` báo ⚠ chữ Việt có dấu trong câu tiếng Anh (Kokoro đánh vần từng chữ cái): sửa câu "tầng mười" ở `U05-lesson-1`, dựng lại (9:35). Đoạn cắt 1.34, 1.38 dời vào khoảng lặng; tên Chin-Mae đọc `Chin-May`.
  - Test: hồi quy A2 thành test tham số cho Unit 3, 4, 5. Mỗi unit kiểm: đáp án mở một lần; bài nghe để làm / kiểm tra đứng trước, sau đó chỉ nghe lại từng câu để nhắc; bảng từ ở cuối; đủ từ A2 của unit; có hình với `box`; không `wait` / `echo`; video từ 5 phút; đủ audio có trong bộ CD; đáp án không chỉ lướt qua ở cuối cảnh. `phonemes` báo chữ Việt có dấu.
  - Còn: Intro và Unit 1–2 (11 video) chưa làm theo khuôn này.
- [x] **P2-69** **IELTS Target 5.0 Unit 5 · Thoughts: 11 video, hình trong sách, đáp án hiện sau** (đợt 35, 1:16:34), theo yêu cầu người học: "ielts làm tiếp unit 5 xong rồi commit push lên main". Chi tiết: [06-video-bai-giang.md](06-video-bai-giang.md) mục 3b, 4, 8.1.
  - Đủ sáu phần có trang trong Course Book (sách in tr. 58–69), mọi bài tập trên trang: Speaking & Vocabulary 2, Listening 2, Reading 2, Writing 2, Consolidation, Exam practice 2 (Listening, Reading).
  - Khuôn của Giai đoạn 0: làm trước (tạm dừng video), nghe / đọc xong mới hiện tất cả đáp án một lần, rồi đọc lại từng đáp án; không dán nhãn đáp án lên hình lúc đọc. Mọi video có hình cắt từ trang sách (ảnh, sơ đồ, bài đọc, bài luận viết tay, nhận xét của giám khảo, sơ đồ tư duy), khung đỏ theo chỗ đang giảng.
  - Phát Track 52–54 (mốc theo lời chép bằng `transcribe`, cắt ở khoảng lặng; Track 54 chia hai phần cho câu 1–6 và 7–14). Track 48–51, 55, 56 không có file: các giọng đọc lại Tapescript; bài nói Exam practice dùng giọng giảng viên `bf_isabella`.
  - Test: video Unit 5 đủ 11, có hình với `box`, không `wait` / `echo`, từ 5 phút, đáp án hiện sau (dùng chung `_check_answers_after` với test A2), phát đủ ba file nghe; độ phủ Unit 1–5; e2e: Unit 5 có 11 nút video sáu nhóm, từ 5 phút, nút Exam practice: Listening mở đúng phiên.
  - Còn: 4 video luyện nói thêm Unit 4–5 (P2-57); Unit 6 trở đi (file 06 mục 8.2).
- [x] **P2-70** **Oxford Word Skills Basic: mỗi unit thêm một video nghe – viết 10 phút** (đợt 36, 16 video, 2:42:38), theo yêu cầu người học: "mỗi chủ đề thêm 1 video luyện nghe 10 phút ko đứt quãng tôi tự pause lại để viết theo từ vựng câu theo chủ đề phải bao gồm các từ vựng trong sách thuộc chủ đề trong sách rồi tìm thêm các từ vựng câu hay giao tiếp". Chi tiết: [09-oxford-word-skills-basic.md](09-oxford-word-skills-basic.md) mục 5.9.
  - Video `<id>-dictation` cùng phiên với video bài giảng của unit, chạy liền khoảng 10 phút, không đếm ngược, không có khoảng lặng (người học: "video ko nên có pause quá 3 giây nếu có ko có càng tốt"); người học tự tạm dừng để viết. Ba phần: từ trong sách (Emma đọc, mỗi từ hai lần rồi câu ví dụ hai lần), từ thêm theo chủ đề (Tom), câu giao tiếp (mỗi câu hai lần, hai người đọc xen kẽ). Đáp án hiện khi sang mục sau.
  - Word list cuối sách (tr. 237–254) OCR hai lần bằng rapidocr, soát tay → `work/wordlist.json` (433 mục Unit 1–16). Mỗi video đủ mọi mục Word list của unit và từ trên trang unit mà Word list không có (số, giờ, thứ, tháng…): `wordlist --level all` ra "chưa hiện: 0" ở cả 16 unit.
  - Công cụ: cảnh `dictation` (tối đa 6 dòng; chưa mở thì chỉ có vạch kẻ, phụ đề không lộ lời đọc), `wordlist --level all` cho sách không chia cấp độ, bộ sinh kịch bản `work/dictation/gen_dictation.py` từ dữ liệu `units_*.py`.
  - Test: cảnh `dictation` (ẩn tới khi mở, phụ đề không có lời, quá 6 dòng / trùng số bị từ chối, `wordlist --level all`); hồi quy 16 video (9–11 phút, không `wait` / `echo` / `pause`, ffmpeg không thấy khoảng lặng từ 3 giây, đủ ba phần, mỗi cảnh ít nhất 3 mục, số mục liền 1…N, đáp án chỉ hiện sau khi đọc, đủ mục Word list); e2e: thẻ sách 32 video, mỗi unit hai nút (bài giảng, nghe – viết 9–10 phút), phiên Unit 6 có hai video.
- [ ] **P2-71** **Bỏ khoảng lặng từ 3 giây ở video cũ** (người học, đợt 36: "video ko nên có pause quá 3 giây nếu có ko có càng tốt"). Đo bằng ffmpeg `silencedetect` (−45 dB, từ 3 giây), đợt 36:
  - IELTS Target 5.0 Unit 1–3: 36 video còn đếm ngược `wait` (khoảng lặng tới 15 giây); Unit 5: 3 video có khoảng lặng 3,0–4,2 giây (trong file nghe của sách hoặc chỗ chuyển cảnh).
  - English Unlimited A2 Unit 3–5: 8 video, 3,1–5,4 giây.
  - GENKI: cả 25 video, 3,2–6,4 giây (`pause` 3 giây ở Unit 0, khoảng lặng trong file nghe).
  - Oxford Word Skills Basic (16 video bài giảng và 16 video nghe – viết): không có.
  - Cách sửa: bỏ `wait`, cắt `pause` để `pause` + `gap` (+ `scene_gap` ở cuối cảnh) dưới 3 giây, cắt bớt khoảng lặng dài trong đoạn file nghe; dựng lại.
  - Đợt 37: người học "ko sửa cái cũ" — giữ nguyên, chỉ video mới tuân theo quy tắc.
  - Đợt 47: `U03-speaking-1` làm lại theo yêu cầu người học (P2-82) — hết `wait`, đo không còn khoảng lặng từ 3 giây; IELTS Unit 1–3 còn 35 video có đếm ngược.
  - Đợt 48: dựng lại 17 video Unit 4–5 (P2-83), âm thanh không đổi nên khoảng lặng như bản cũ: IELTS `U05-speaking-1` (1, 3,0 giây), `U05-listening-1` (3, 3,1–4,2 giây); A2 `U04-lesson-1` (12), `U04-lesson-2` (9), `U05-explore` (4), `U05-lesson-1` (9), `U05-lesson-2` (18), 3,0–5,4 giây. Chưa sửa ("ko sửa cái cũ").
  - Đợt 71–74: English Unlimited A2 làm lại Intro, Unit 1–3 (người học: "làm lại luôn") và sửa năm video Unit 4–5: cả 59 video không còn khoảng lặng từ 3 giây.
- [x] **P2-72** **Oxford Word Skills Basic module Everyday life: 7 video bài giảng và 7 video nghe – viết, Unit 17–23** (đợt 37, bài giảng 1:07:37, nghe – viết 1:06:58), theo yêu cầu người học: "ko sửa cái cũ, tiếp tục làm video bài học unit 17-23 của oxford". Chi tiết: [09-oxford-word-skills-basic.md](09-oxford-word-skills-basic.md) mục 5.7, 5.9.
  - Bài giảng theo khuôn file 09 mục 5: đủ mọi bài tập trong sách (tr. 46–60), hình trong sách ở mọi video (tranh, bảng, đoạn văn, hội thoại — khung theo tranh hoặc theo dòng), không đếm ngược. Unit khó 17 My routine, 19 Buying clothes, 22 Illness (10–15 phút): ôn tập, Part 2 (favourite day of the week, the last time you bought some clothes, a time when you were ill), thảo luận; Unit 22 có email xin nghỉ ốm (thư GT Task 1).
  - Thêm ngoài sách cho unit thường: mặc gì khi…, đọc giá tiền và nghe – viết giá, câu ở chợ, nhiệt độ và dự báo, đọc nhãn thuốc, đóng vai mua đồ / ở hiệu thuốc.
  - Không khoảng lặng từ 3 giây: câu cuối cảnh tự trả lời `pause` 1,0 (đo bản dựng: dài nhất khoảng 2,4 giây ở bài giảng); dựng lại Unit 17, 18 sau khi đổi.
  - Word list Unit 17–23 (246 mục) thêm vào `work/wordlist.json`; OCR sót get dressed, red; ba mục in số unit cũ xếp theo trang thật. Video nghe – viết đủ mọi mục ("chưa hiện: 0").
  - Answer key in lệch (file 09 mục 3.3): Unit 17 bài 3 (8 câu trả lời cho 6 câu hỏi), Unit 22 bài 1 (câu 10 trùng câu 8).
  - Test: unit khó U17, U19, U22; video từ Unit 17 có `pause` + `gap` + `scene_gap` dưới 3 giây; hồi quy nghe – viết cả 23 unit; e2e: thẻ sách 46 video, Unit 1–23 mỗi unit hai nút.
- [x] **P2-73** **Oxford Word Skills Basic module Food and drink: 5 video bài giảng và 5 video nghe – viết, Unit 24–28** (đợt 38, bài giảng 48:22, nghe – viết 50:14), theo yêu cầu người học: "tạo các video của phần tiếp theo sách oxford xong rồi commit push main luôn". Chi tiết: [09-oxford-word-skills-basic.md](09-oxford-word-skills-basic.md) mục 5.7, 5.9.
  - Bài giảng theo khuôn file 09 mục 5: đủ mọi bài tập trong sách (tr. 65–74, Answer key tr. 210–211), hình trong sách ở mọi video (bảng animal → meat, hàng tranh trái cây và rau, đồ đựng, bàn ăn, thực đơn, hội thoại — khung theo tranh hoặc theo dòng), không đếm ngược. Unit khó 26 Buying food, 28 In a restaurant (10–15 phút): đóng vai (mua thực phẩm, gọi món), ôn tập, Part 2 (a shop or market where you often buy food, a restaurant that you enjoyed going to), thảo luận; Unit 28 có đặt bàn qua điện thoại.
  - Thêm ngoài sách cho unit thường: món Việt bằng tiếng Anh, tả một món ăn, a chicken / some chicken, trái cây Việt Nam, câu đố vị, đồ uống quán Việt, cỡ ly và yêu cầu riêng, câu hay dùng ở quán, đóng vai gọi đồ.
  - Không khoảng lặng từ 3 giây: câu cuối cảnh tự trả lời `pause` 1,0 (như đợt 37). Đo bản dựng: bài giảng dài nhất 2,35–2,48 giây, nghe – viết 2,01–2,08 giây (cuối video).
  - Word list Unit 24–28 (184 mục) thêm vào `work/wordlist.json` (nay 863 mục); video nghe – viết đủ mọi mục ("chưa hiện: 0").
  - Cách đọc: soát cả 184 mục Word list bằng bộ tách âm của Kokoro (đều đúng); sửa `say` Vũng Tàu (`Voong Tau`), bỏ `why-fy` (Wi-Fi vốn đọc đúng) và dựng lại Unit 27.
  - Test: unit khó U26, U28; hồi quy nghe – viết cả 28 unit; e2e: thẻ sách 56 video, Unit 1–28 mỗi unit hai nút.
- [x] **P2-74** **Oxford Word Skills Basic module Getting around: 5 video bài giảng và 5 video nghe – viết, Unit 29–33** (đợt 39, bài giảng 48:26, nghe – viết 50:21), theo yêu cầu người học: "tiếp tục module tiếp theo", rồi "xong rồi commit push lên main". Chi tiết: [09-oxford-word-skills-basic.md](09-oxford-word-skills-basic.md) mục 5.7, 5.9.
  - Bài giảng theo khuôn file 09 mục 5: đủ mọi bài tập trong sách (tr. 78–86, Answer key tr. 211–212), hình trong sách ở mọi video (bản đồ tuyến xe buýt, bảng hỏi – đáp, tranh ga tàu, bảng giờ tàu, sơ đồ chỉ đường, tranh khu phố, bảng biển báo — khung theo tranh hoặc theo dòng), không đếm ngược. Unit khó 30 Trains, 32 Roads and traffic (10–15 phút): ôn tập (lỗi hay gặp, tự kiểm tra tranh), Part 2 (a journey that you remember, a place in your city where there is often a lot of traffic), thảo luận; Unit 30 có đóng vai mua vé và thông báo ở nhà ga.
  - Thêm ngoài sách cho unit thường: đi lại ở Việt Nam, câu khi bị lạc, chỉ đường ở thành phố Việt Nam, giới từ chỉ vị trí cho bài bản đồ IELTS Listening, biển báo tiếng Việt → tiếng Anh, thông báo và câu True / False kiểu IELTS General Training Reading, đóng vai chỉ đường.
  - Bài tự kiểm tra nhìn bản đồ / tranh: đáp án hiện thành nhãn trên hình khi Tom trả lời (file 09 mục 5.3a).
  - Không khoảng lặng từ 3 giây: câu cuối cảnh tự trả lời `pause` 1,0. Đo bản dựng: bài giảng dài nhất 2,39–2,45 giây, nghe – viết 2,0–2,1 giây (cuối video).
  - Word list Unit 29–33 (127 mục) thêm vào `work/wordlist.json` (nay 990 mục); năm mục in số bản thảo cũ xếp theo trang thật; video nghe – viết đủ mọi mục ("chưa hiện: 0").
  - Test: unit khó U30, U32; hồi quy nghe – viết cả 33 unit; e2e: thẻ sách 66 video, Unit 1–33 mỗi unit hai nút.
- [x] **P2-75** **Oxford Word Skills Basic module Places: 8 video bài giảng và 8 video nghe – viết, Unit 34–41** (đợt 40, bài giảng 1:17:38, nghe – viết 1:17:29), theo yêu cầu người học: "tiếp tục module tiếp theo của oxford". Chi tiết: [09-oxford-word-skills-basic.md](09-oxford-word-skills-basic.md) mục 5.7, 5.9.
  - Bài giảng theo khuôn file 09 mục 5: đủ mọi bài tập trong sách (tr. 90–104, Answer key tr. 212–214), hình trong sách ở mọi video (bản đồ Brazil, tranh công trình, bảng sự thật và ý kiến, tranh trang trại, bảng cửa hàng, tranh tòa nhà, sơ đồ nhà, tranh bếp và việc nhà, tranh phòng ngủ, phòng tắm, phòng khách — khung theo tranh hoặc theo dòng), không đếm ngược. Unit khó 35 My town, 38 My home, 39 The kitchen (10–15 phút): ôn tập (lỗi hay gặp, tự kiểm tra tranh), Part 2 (your hometown, a home you like, a time when you cooked a meal for other people), thảo luận.
  - Thêm ngoài sách cho unit thường: Việt Nam bằng tiếng Anh (thủ đô, sông, núi, nơi nổi tiếng), nông thôn Việt Nam, mua sắm ở Việt Nam, sự cố trong phòng (câu cho thư phàn nàn GT Task 1), giới từ tả vị trí trong phòng, phòng khách Việt Nam, bài nói mẫu tả phòng khách.
  - Answer key in lệch Unit 36 bài 1 câu 2 (ghi T, tranh cho thấy F): video nói rõ, ghi ở file 09 mục 3.3.
  - Không khoảng lặng từ 3 giây: câu cuối cảnh tự trả lời `pause` 1,0. Đo bản dựng: bài giảng dài nhất 2,36–2,43 giây, nghe – viết 2,02–2,11 giây.
  - Word list Unit 34–41 (271 mục) thêm vào `work/wordlist.json` (nay 1261 mục); OCR sót *enormous*, thêm tay; video nghe – viết đủ mọi mục ("chưa hiện: 0").
  - Cảnh `blanks`: mỗi câu đúng một chỗ trống (Unit 36, 39 sửa rồi dựng lại); `slides.py` lùi cột câu theo nhãn số dài như "10a.".
  - Test: unit khó U35, U38, U39; nhãn số dài không dính vào câu; hồi quy nghe – viết cả 41 unit; e2e: thẻ sách 82 video, Unit 1–41 mỗi unit hai nút.
- [x] **P2-76** **Oxford Word Skills Basic module Study and work: 6 video bài giảng và 6 video nghe – viết, Unit 42–47** (đợt 41, bài giảng 1:03:57, nghe – viết 1:00:01), theo yêu cầu người học: "tiếp tục module tiếp theo của sách oxford basic", rồi "xong rồi commit push main". Chi tiết: [09-oxford-word-skills-basic.md](09-oxford-word-skills-basic.md) mục 5.7, 5.9.
  - Bài giảng theo khuôn file 09 mục 5: đủ mọi bài tập trong sách (tr. 109–121, Answer key tr. 214–216), hình trong sách ở mọi video (tranh môn học, sơ đồ hệ thống giáo dục, lời kể, bảng điểm, bảng ngành học – người, 15 tranh nghề, bảng tình trạng công việc, tranh văn phòng, tranh máy tính, biểu tượng, màn hình email, bảng câu hỏi về internet — khung theo tranh hoặc theo dòng), không đếm ngược. Unit khó 42 My school, 43 University, 45 Describing a job (10–15 phút): ôn tập (lỗi hay gặp), Part 2 (a subject you enjoyed at school, a course you have taken, a job you would like to do in the future), thảo luận.
  - Thêm ngoài sách: họ từ -ist / -er / -ian và trọng âm (Unit 43), thêm nghề hay gặp ở Việt Nam (Unit 44), câu tả công việc kiểu IELTS (Unit 45), máy tính ngày nay và phím tắt (Unit 46), câu viết email cho GT Writing Task 1 và internet ngày nay (Unit 47); Nghe và viết ở Unit 44, 47.
  - Bài tự kiểm tra nhìn tranh (môn học, ngành học – người, nghề, máy tính, biểu tượng): cắt bỏ dải tên dưới hình, đáp án hiện thành nhãn khi Tom trả lời.
  - Không khoảng lặng từ 3 giây: câu cuối cảnh tự trả lời `pause` 1,0. Đo bản dựng: bài giảng dài nhất 2,38–2,42 giây, nghe – viết 2,00–2,08 giây.
  - Word list Unit 42–47 (235 mục) thêm vào `work/wordlist.json` (nay 1496 mục); OCR sót năm mục (computer science, get a grade, ICT, PE, print something out), thêm tay; video nghe – viết đủ mọi mục ("chưa hiện: 0").
  - Test: unit khó U42, U43, U45; hồi quy nghe – viết cả 47 unit; e2e: thẻ sách 94 video, Unit 1–47 mỗi unit hai nút.
- [x] **P2-77** **Oxford Word Skills Basic module Hobbies and interests: bài giảng và nghe – viết Unit 48–53, đưa lên `main` từng unit** (đợt 42; xong Unit 48–53: bài giảng 1:06:52, nghe – viết 57:49), theo yêu cầu người học: "tiếp tục module tiếp theo xong tới đâu commit push main tới đó". Chi tiết: [09-oxford-word-skills-basic.md](09-oxford-word-skills-basic.md) mục 5.7, 5.9.
  - Bài giảng theo khuôn file 09 mục 5, đủ mọi bài tập trong sách, hình trong sách ở mọi video: Unit 48 Likes and dislikes (unit khó, 11:58); Unit 49 Sport (unit khó, 11:49); Unit 50 Free time (unit khó, 12:13); Unit 51 Music (7:52); Unit 52 Films (unit khó, 10:46); Unit 53 The media (unit khó, 12:14).
  - Unit 48: thêm câu nói thích / không thích kiểu IELTS, ôn tập lỗi hay gặp (interesting / interested, like very much…), Part 2 "something you enjoy doing in your free time" với bài mẫu của Tom và Emma, thảo luận kiểu Part 3.
  - Không khoảng lặng từ 3 giây: câu cuối cảnh tự trả lời `pause` 1,0. Đo bản dựng: bài giảng dài nhất 2,39–2,43 giây, nghe – viết 2,03–2,08 giây.
  - Word list Unit 48–53 (191 mục) thêm vào `work/wordlist.json` (nay 1687 mục), không sót mục nào; video nghe – viết đủ mọi mục ("chưa hiện: 0").
  - Test: unit khó U48, U49, U50, U52, U53; e2e: thẻ sách 106 video, Unit 1–53 mỗi unit hai nút.
- [x] **P2-78** **Oxford Word Skills Basic module Holidays: bài giảng và nghe – viết Unit 54–59, đưa lên `main` từng unit** (đợt 43; xong Unit 54–59: bài giảng 1:01:25, nghe – viết 58:04), theo yêu cầu người học: "tiếp tục, xong tới đâu push tới đó". Chi tiết: [09-oxford-word-skills-basic.md](09-oxford-word-skills-basic.md) mục 5.7, 5.9.
  - Bài giảng theo khuôn file 09 mục 5, đủ mọi bài tập trong sách, hình trong sách ở mọi video: Unit 54 Arranging a holiday (8:12); Unit 55 Booking a hotel room (unit khó, 12:23); Unit 56 At the airport (unit khó, 12:02); Unit 57 Beach holidays (7:57); Unit 58 Sightseeing holidays (8:11); Unit 59 The bank and post office (unit khó, 12:40).
  - Không khoảng lặng từ 3 giây: câu cuối cảnh tự trả lời `pause` 1,0. Đo bản dựng: bài giảng dài nhất 2,39–2,50 giây, nghe – viết 2,03–2,08 giây.
  - Word list Unit 54–59 (172 mục) thêm vào `work/wordlist.json` (nay 1859 mục), không sót mục nào; video nghe – viết đủ mọi mục ("chưa hiện: 0").
  - Test: unit khó U55, U56, U59; e2e: thẻ sách 118 video, Unit 1–59 mỗi unit hai nút.
- [x] **P2-79** **Oxford Word Skills Basic module Social English: bài giảng và nghe – viết Unit 60–69, đưa lên `main` từng unit** (đợt 44; xong Unit 60–69: bài giảng 1:35:28, nghe – viết 1:36:14), theo yêu cầu người học: "tiếp tục xong tới đâu commit push main tới đó". Chi tiết: [09-oxford-word-skills-basic.md](09-oxford-word-skills-basic.md) mục 5.7, 5.9.
  - Bài giảng theo khuôn file 09 mục 5, đủ mọi bài tập trong sách, hình trong sách ở mọi video: Unit 60 Meeting people (unit khó, 11:10); Unit 61 Special greetings (7:33); Unit 62 Asking for information (unit khó, 10:41); Unit 63 Asking for things (unit khó, 12:37); Unit 64 Invitations (7:45); Unit 65 Suggestions (7:14); Unit 66 Offers (unit khó, 11:12); Unit 67 Saying sorry (7:38); Unit 68 Opinions (7:27); Unit 69 Using the phone (unit khó, 12:10).
  - Không khoảng lặng từ 3 giây: câu cuối cảnh tự trả lời `pause` 1,0. Đo bản dựng: bài giảng dài nhất 2,36–2,48 giây, nghe – viết 2,02–2,08 giây.
  - Word list Unit 60–69 (225 mục) thêm vào `work/wordlist.json` (nay 2084 mục); OCR sót *disagree*, thêm tay; bốn mục in số bản thảo cũ (file 09 mục 3.3); video nghe – viết đủ mọi mục ("chưa hiện: 0").
  - Test: unit khó U60, U62, U63, U66, U69; e2e: thẻ sách 138 video, Unit 1–69 mỗi unit hai nút.
- [x] **P2-80** **Thẻ từ vựng kiểu Anki cho mỗi module trong tab Sách: Học ngẫu nhiên và Xem tất cả** (đợt 45), theo yêu cầu người học: "cập nhật UI mỗi module có nút show random từng vựng để học or show all luôn, cơ chế hoạt động sẽ giống như anki". Chi tiết: [09-oxford-word-skills-basic.md](09-oxford-word-skills-basic.md) mục 5.10.
  - Thẻ lấy từ kịch bản video: lệnh mới `python -m lesson_video vocab <sách>` ghi `lessons/vocab.json` (cảnh `dictation` phần 1 "Từ trong sách" và phần 2 "Từ thêm", cảnh `words` cuối video Giai đoạn 0); `build` và `prune` tự ghi lại; `web/build.py` nhúng vào trang. Oxford Word Skills Basic: 3254 thẻ, 69 unit (10 module, 227–445 từ một module); English Unlimited A2: 101 thẻ (hai chặng).
  - Mỗi module có thẻ hiện thanh "Từ vựng · N từ" (số mới / đang học / đến hạn) với hai nút: **Học ngẫu nhiên** (thẻ đến hạn + tối đa 20 từ mới mỗi ngày, trộn ngẫu nhiên; lật thẻ, chấm Lại / Khó / Được / Dễ, nút ghi khoảng ôn kế tiếp) và **Xem tất cả** (danh sách theo unit, trạng thái từng thẻ, ẩn nghĩa để tự kiểm tra, học tất cả trộn ngẫu nhiên). Có 🔊 đọc từ và câu ví dụ, phím tắt cách / Enter, 1–4.
  - Lịch ôn như Anki mặc định: bước học 1 và 10 phút, tốt nghiệp 1 ngày (Dễ 4 ngày); hệ số dễ ban đầu 250 % — Khó: khoảng × 1,2, hệ số −15 điểm %; Được: khoảng × hệ số; Dễ: khoảng × hệ số × 1,3, hệ số +15 điểm %; quên: học lại 10 phút, hệ số −20 điểm % (thấp nhất 130 %), khoảng ôn về 1 ngày. Trạng thái từng thẻ lưu trong tiến độ sách (`vocab`); trên máy chủ mỗi module một tài liệu `students/<slug>/books/<id>/vocab/<module>` (mỗi tài liệu `db` tối đa 256 KiB, cả bộ Oxford học hết khoảng 440 KB), hợp nhất theo `t` từng thẻ, chỉ ghi tài liệu đổi.
  - Test: `vocab` gom thẻ đúng (bỏ trùng, bỏ phần 3 câu giao tiếp), file đã commit khớp kịch bản; node: lịch ôn, đến hạn, bộ thẻ module, lượt học, hợp nhất; e2e: 10 thanh Oxford, Social English 426 từ, chấm thẻ lưu vào tiến độ, xem tất cả 426 dòng, ẩn nghĩa; với `db` giả: tiến độ sách không chứa thẻ, chấm một thẻ chỉ ghi tài liệu của module đó, mở lại tab Sách trong 5 phút không đọc lại.
- [x] **P2-81** **Thẻ từ chia theo unit, không gộp theo module** (đợt 46), theo yêu cầu người học: "từ vựng cần chia theo unit đang group lại theo module". Chi tiết: [09-oxford-word-skills-basic.md](09-oxford-word-skills-basic.md) mục 5.10.
  - Mỗi unit một bộ thẻ (`BookCore.unitDeck`): thanh "Từ vựng · N từ" (mới / đang học / đến hạn, Học ngẫu nhiên, Xem tất cả) nằm trong thẻ unit, dưới hàng video. Oxford 40–56 từ một unit (Unit 60: 46 từ); English Unlimited A2: Unit 3–5. Bỏ thanh gộp theo module.
  - Xem tất cả của một unit chia hai nhóm "Từ trong sách" và "Từ thêm theo chủ đề"; nút "← Danh sách unit" quay về đúng thẻ unit.
  - Thẻ "Ôn từ vựng" dưới "Phiên kế tiếp": số từ đã học ở bao nhiêu unit, nút **Ôn thẻ đến hạn** gom thẻ đến hạn và thẻ đang học của mọi unit (`BookCore.bookDeck`, không có từ mới), như bộ thẻ cha trong Anki.
  - Mã thẻ `<unit>:<chữ>` giữ nguyên nên thẻ đã học không mất lịch ôn; tài liệu trên máy chủ vẫn mỗi section một tài liệu (10 lần đọc thay vì 69).
  - Test: node — bộ thẻ unit, ôn tập gom mọi unit, mọi unit Oxford có video nghe – viết đều có bộ thẻ đúng số từ của `vocab.json`; e2e — 69 thanh trong thẻ unit, không còn thanh module, Unit 60 46 từ (30 + 16), quay về đúng unit, Ôn thẻ đến hạn không có từ mới, đồng bộ với `db` giả.
- [x] **P2-82** **Làm lại video `U03-speaking-1` (khung cụm từ Speaking 1B), bỏ tên bộ đọc / giọng trên video** (đợt 47), theo yêu cầu người học: "review lại unit 3 speaking 1 trong video ko show box này" và "video bỏ những từ Kokoro af_heart..... trên video đi nữa". Chi tiết: [06-video-bai-giang.md](06-video-bai-giang.md) mục 3, 4.
  - Khung cụm từ bài 1B (sách tr. 34) hiện ở hai cảnh hình: lúc Emma giảng (khung đỏ theo lời dẫn và từng cụm, rồi cả khung) và lúc "Đến lượt bạn" (cùng bốn ảnh, để người học tạm dừng mà vẫn thấy ảnh và cụm từ).
  - Làm lại cả video theo khuôn Unit 5: hình trong sách ở mọi bài (bốn ảnh 1A, Vocabulary 1A–B, 1C, bài 1D và Exam tip, sáu câu 1E, khung Watch out), đáp án hiện sau, không đếm ngược (`wait`), khoảng lặng dưới 3 giây. Thêm phần còn thiếu: câu dùng từ điển của Exam tip, câu 4 bài 1E đủ "Not everyone could do it.", "Đến lượt bạn" cho bài 1D. Lời của Tom khớp hồ sơ nhân vật (lớn lên ở Đà Lạt, làm thêm ở quán cà phê, chị là y tá, chú là phi công).
  - Slide mở đầu không còn dòng "Kokoro af_heart" dưới tên người nói (`Slides` bỏ `voice_label`); dòng chữ dưới video trong app chỉ ghi độ dài và người nói (`BookCore.lessonMeta`). lessons.json vẫn ghi `engine`, `voices`. 255 video cũ còn dòng này ở slide mở đầu cho tới khi dựng lại.
  - Ô "Spelling tip" của cảnh `blanks` (ô trống không có câu) cao vừa một dòng, không kéo tới đáy khung khi chỉ có một hàng ô.
  - Test: `test_ielts_u03_speaking_1_shows_the_phrase_box` (khung cụm từ ở hai cảnh, hình đủ các bài, đáp án hiện sau, ffmpeg không có khoảng lặng từ 3 giây), `test_title_slide_names_speakers_without_engine_or_voice`; node — `lessonMeta` không ghi bộ đọc / giọng.
- [x] **P2-83** **Lời luôn hiện trên video, phụ đề khi phát audio của sách; dựng lại video từ Unit 4** (đợt 48), theo yêu cầu người học: "ko được ẩn transcript luôn show transcript của người nói kể cả audio nói cũng phải show transcript ra luôn … (bỏ listen carefully)", "chỉ tạo lại video của unit 4 và về sau thôi". Chi tiết: [06-video-bai-giang.md](06-video-bai-giang.md) đầu file, mục 5–7; [08-giai-doan-0-a1-a2.md](08-giai-doan-0-a1-a2.md) mục 6.10.
  - Bỏ trường cảnh `hide_text` ("Listen carefully…"): kịch bản còn dòng này thì báo lỗi. Xóa ở 9 kịch bản IELTS; dựng lại 6 video Unit 4–5 (`U04-speaking-1`, `U04-writing-1`, `U04-consolidation`, `U05-speaking-1`, `U05-speaking-2`, `U05-exam-listening`). Unit 1–3 không dựng lại.
  - Dòng `track` có `sub` = phụ đề từng câu (giây trong file, lời): thanh phụ đề hiện nhãn track và câu đang nói. Lệnh `lesson_video subs` lấy câu từ phụ đề đã soát `work/subs.json` (IELTS 5 track, 137 câu theo Tapescript; A2 18 track, 236 câu), track chưa soát thì in bản nháp từ lời chép; `check` nhắc đoạn nghe chưa có phụ đề.
  - Dựng lại 11 video có audio của sách: IELTS `U04-listening-1`, `-2`, `U05-listening-1`, `-2`; A2 `U04-lesson-1`, `U04-lesson-2`, `U04-target`, `U05-lesson-1`, `U05-lesson-2`, `U05-target`, `U05-explore`. Thời lượng như cũ.
  - Mục xử lý lỗi cho video từ Unit 4 (file 06 mục 7): giấu lời khi nghe, phát audio mà thanh phụ đề chỉ có nhãn track, khung trong sách mà bài tập dùng không hiện (lỗi đợt 47). Soát Unit 4–5 IELTS: các khung đều đã có.
  - Test: `test_hidden_captions_are_gone`, `test_book_audio_shows_the_line_being_said`, `test_bad_subtitles_are_rejected`, `test_subs_tool_drafts_selects_and_fills`, `test_unit4_on_book_audio_always_shows_the_words` (mọi dòng `track` từ Unit 4 có `sub` khớp `work/subs.json`), cảnh `jp` từ chối `sub`.
  - Còn: video Unit 1–3 chưa dựng lại (3 video còn giấu lời, 21 video phát audio chưa có phụ đề).
- [x] **P2-84** **Oxford Word Skills Basic module Language: bài giảng và nghe – viết Unit 70–80, đưa lên `main` từng unit** (đợt 49, 22 video; bài giảng 1:53:29, nghe – viết 1:48:51), theo yêu cầu người học: "complete module cuối của sách oxford basic xong rồi commit push main luôn". Chi tiết: [09-oxford-word-skills-basic.md](09-oxford-word-skills-basic.md) mục 5.7, 5.9.
  - Bài giảng theo khuôn file 09 mục 5, đủ mọi bài tập trong sách, hình trong sách ở mọi video: Unit 70 Common adjectives (9:09), **71 Common adverbs** (12:04), **72 Irregular verbs** (11:50), **73 Phrasal verbs** (10:42), 74 Prepositions of time (8:28), **75 Time words and phrases** (11:24), **76 Prepositions of place and movement** (10:48), 77 Link words (1) (8:19), **78 Link words (2)** (11:29), **79 'have' and 'have got'** (10:56), 80 'get' (8:20) — unit khó (in đậm): ôn tập lỗi hay gặp, Part 2.
  - Không khoảng lặng từ 3 giây: câu cuối cảnh tự trả lời `pause` 1,0. Đo bản dựng: bài giảng dài nhất 2,36–2,45 giây, nghe – viết 2,01–2,06 giây.
  - Word list Unit 70–80 (166 mục) thêm vào `work/wordlist.json` (nay 2250 mục, hết Word list), không sót mục nào; video nghe – viết đủ mọi mục ("chưa hiện: 0").
  - Thẻ từ: Unit 70 có 44 từ (30 + 14), Unit 71 có 43 (25 + 18), Unit 72 có 47 (29 + 18), Unit 73 có 43 (25 + 18), Unit 74 có 45 (27 + 18), Unit 75 có 44 (26 + 18), Unit 76 có 45 (27 + 18), Unit 77 có 43 (25 + 18), Unit 78 có 43 (25 + 18), Unit 79 có 44 (26 + 18), Unit 80 có 44 (26 + 18); `vocab.json` 3739 thẻ, 80 unit.
  - Test: unit khó 71–73, 75, 76, 78, 79 trong test pytest; e2e — thẻ sách 160 video, Unit 1–80 mỗi unit hai nút, 80 thanh từ vựng, 3739 từ.
- [x] **P2-85** **Oxford Word Skills Basic: video cho 11 phiên Review, đưa lên `main` từng đợt nhỏ** (đợt 50, 12 video), theo yêu cầu người học: "làm luôn video của các phiên review, xong rồi commit push luôn". Chi tiết: [09-oxford-word-skills-basic.md](09-oxford-word-skills-basic.md) mục 5.11.
  - Mỗi video chữa đủ mọi bài trên các trang Review của module theo Answer key to review units (tr. 225–234): Emma đọc đề và ví dụ, người học tạm dừng làm, Tom đọc đáp án theo nhóm. Ô chữ, lưới chữ, câu đố, tranh dùng hình trong sách, khung đỏ đúng ô của từng từ. Cuối video: Tom ↔ Emma hỏi đáp bằng từ của cả module, "Đến lượt bạn", tổng kết (unit nào sai từ hai câu thì xem lại video của unit đó). Video ngắn thêm "Nghe và viết" 6–8 câu. Mỗi phiên một video, 7–15 phút (Places 4 trang, 14 bài: 11:37); riêng Language (6 trang, 21 bài) hai video theo unit.
  - Công cụ: `box` của mục hình nhận danh sách khung — từ rẽ góc trong ô chữ, nhóm từ rải rác, hai vật ở hai tranh; nhãn ở đoạn đầu.
  - Đã lên `main`: T1 Basic English (8:15), T2 People (11:10), T3 Everyday life (9:22), T4 Food and drink (7:17), T5 Getting around (7:05), T6 Places (11:37), T7 Study and work (8:54), T8 Hobbies and interests (9:50), T9 Holidays (8:11), T10 Social English (9:21), T11 Language: Unit 70–75 (10:00) và Unit 76–80 (8:44). Đủ 11 phiên.
  - Test: `box` nhiều đoạn (khung đỏ ở mọi đoạn, khung sai bị từ chối); video Review — id và phiên, 7–15 phút, không `wait` / `echo`, ffmpeg không thấy khoảng lặng từ 3 giây, có `qa` / `practice` / tổng kết, ít nhất hai cảnh có hình, chương "Unit n" khớp phụ đề "Units a–b · pages x–y" và trang của phiên, các video của một phiên đủ mọi unit của module; e2e — nút video trên thẻ Review.

- [x] **P2-86** **IELTS Target 5.0 Unit 6 · Place: 11 video, hình trong sách, đáp án hiện sau, đưa lên `main` từng phần** (đợt 51), theo yêu cầu người học: "tiếp tục video cho ielts 5 book unit tiếp theo, xong rồi push main luôn". Chi tiết: [06-video-bai-giang.md](06-video-bai-giang.md) mục 3c, 4, 8.2.
  - Đã lên `main`: `U06-speaking-1` (9:36), `U06-speaking-2` (9:49), `U06-listening-1` (11:42), `U06-listening-2` (13:03); `U06-reading-1` (10:35), `U06-reading-2` (7:24), `U06-writing-1` (5:36), `U06-writing-2` (7:24); `U06-consolidation` (9:35), `U06-exam-listening-1` (9:52), `U06-exam-listening-2` (7:58) — mọi bài tập trên sách in tr. 74–85, tổng 1:42:36, không có khoảng lặng từ 3 giây.
  - Phát Track 61 theo ba đoạn và Track 66 hai phần, phụ đề từng câu (`work/subs.json`: U06-L1A, L1B, L1C, L1D, L2A, L3A); Track 59, 60, 67–70 không có file: các giọng đọc lại (Track 59 và 67 bốn người nói, Track 69 ba người, Track 70 giảng viên).
  - Công cụ: `check` báo câu dài bị cắt "…" ở khung lời dưới video (`slides.caption_cut`); slide mở đầu từ 5 người nói dùng thẻ dọc gọn.
  - Test: video Unit 6 (có hình với `box`, không `wait` / `echo`, khoảng lặng dưới 3 giây, từ 5 phút, đáp án hiện sau, mọi dòng `track` có `sub`, không câu nào bị cắt); slide mở đầu bảy người nói; e2e — thẻ Unit 6 đủ sáu phần, nút Exam practice: Listening mở phiên Consolidation & Exam practice.
  - Đáp án Consolidation và Exam practice suy ra theo Tapescript (Answer key không có); chỗ bài nghe không khớp (thủ đô Thổ Nhĩ Kỳ, vị trí nhà bếp) video nói rõ.

- [x] **P2-87** **IELTS Target 5.0 Unit 7 · Movement: 11 video, hình trong sách, đáp án hiện sau, đưa lên `main` từng phần** (đợt 52), theo yêu cầu người học: "tiếp tục xong rồi push luôn". Chi tiết: [06-video-bai-giang.md](06-video-bai-giang.md) mục 3d, 4, 8.3.
  - Đã lên `main`: `U07-speaking-1` (8:27), `U07-speaking-2` (14:01), `U07-listening-1` (11:43), `U07-listening-2` (13:06); `U07-reading-1` (8:35), `U07-reading-2` (12:42); `U07-writing-1` (7:12), `U07-writing-2` (5:28), `U07-consolidation` (7:55), `U07-exam-reading-1` (8:14), `U07-exam-reading-2` (6:08) — mọi bài tập trên sách in tr. 86–97, tổng 1:43:31, không có khoảng lặng từ 3 giây.
  - Phát Track 76 và 78 có phụ đề từng câu (`work/subs.json`: U07-L1C, L1D, L3A, L3C), lời dẫn và bài nói hai dòng `track` để không có 3 giây lặng; Track 73–75 không có file: Emma và năm người nói A–E đọc lại.
  - Công cụ: `phonemes` đánh ⚠ chữ cái A đứng riêng giữa câu ("A G V", "Speaker A" — Kokoro đọc /ɐ/); người nói có `badge` = chữ trong hình tròn.
  - Test: chữ trong hình tròn theo `badge`; `phonemes` bắt chữ cái A; video Unit 7 (có hình với `box`, không `wait` / `echo`, khoảng lặng dưới 3 giây, từ 5 phút, Kokoro, đáp án hiện sau, mọi dòng `track` có `sub`, không câu nào bị cắt, không câu nào còn ⚠ ở `phonemes`, năm người nói có `badge` A–E); e2e — thẻ Unit 7 đủ sáu phần, nút Reading 2 mở phiên Reading, nút Exam practice: Reading 2 mở phiên Consolidation & Exam practice.
  - Answer key in sai câu 3 Listening 3C ("allowed to" → not allowed) — video nói rõ; Exam practice, Writing, Consolidation và phần lớn Speaking không có trong Answer key — đáp án suy ra, ghi ở đầu kịch bản.

- [x] **P2-88** **IELTS Target 5.0 Unit 8 · Time: 11 video, hình trong sách, đáp án hiện sau, đưa lên `main` từng phần** (đợt 53), theo yêu cầu người học: "tiếp tục unit 8". Chi tiết: [06-video-bai-giang.md](06-video-bai-giang.md) mục 3e, 4, 8.4.
  - Đã lên `main`: `U08-speaking-1` (9:17), `U08-speaking-2` (12:04), `U08-listening-1` (10:13), `U08-listening-2` (11:35), `U08-reading-1` (11:10), `U08-reading-2` (8:04), `U08-writing-1` (7:01), `U08-writing-2` (6:15), `U08-consolidation` (8:27), `U08-exam-writing-1` (6:06), `U08-exam-writing-2` (5:22) — mọi bài tập trên sách in tr. 98–109, tổng 1:35:35, không có khoảng lặng từ 3 giây.
  - Phát Track 84, 85, 86 có phụ đề từng câu (`work/subs.json`: U08-L1C, L2A, L2pro); Track 81–83, 87–88 không có file: Emma, giám khảo và bốn học viên đọc lại.
  - Công cụ: `check` đánh ⚠ ký tự mà phông của slide không có (✓ ✗ hiện thành ô vuông); `phonemes` đánh ⚠ "Mm" đọc thành em-em và động từ record đọc như danh từ.
  - Test: hàm soát chung `_check_ielts_unit_videos` cho Unit 7–8 (có hình với `box`, không `wait` / `echo`, khoảng lặng dưới 3 giây, từ 5 phút, Kokoro, đáp án hiện sau, `sub` ở mọi `track`, không câu bị cắt, không ký tự thiếu phông, không ⚠ cách đọc); giám khảo và học viên có `badge` Ex, 1–4; `check` bắt ký tự thiếu phông; `phonemes` bắt Mm, record; e2e — thẻ Unit 8.
  - Answer key chỉ có Listening 2A, Reading 3B và thư mẫu Exam practice — phần còn lại suy ra, ghi ở đầu kịch bản; câu 11 Listening 2A key in incident, video nói rõ event cũng đúng.
- [ ] **P2-89** Hai lỗi nhỏ ở video cũ, phát hiện ở đợt 53. **Ô vuông** (ký tự thiếu phông, `check` báo ⚠) ở bảy video: IELTS `U01-consolidation` (cảnh 3), `U02-writing-1` (cảnh 6); English Unlimited A2 `U03-lesson-1` (cảnh 18, đã sửa ở đợt 74); Oxford Word Skills Basic `U09-form-dictation` (cảnh 4), `U24-meat-fish` (cảnh 6), `U30-trains` (cảnh 9), `U79-have-have-got` (cảnh 9). **Đọc sai** (`phonemes` báo ⚠): "Mm" thành em-em ở IELTS `U04-consolidation` (hai câu), `U05-speaking-1`, `U06-exam-listening-1` và Oxford Word Skills Basic `U52-films`; "record your answers" ở IELTS `U01-speaking-1`. Chưa sửa vì người học dặn "ko sửa cái cũ"; khi nào dựng lại video đó thì sửa luôn.

- [x] **P2-90** **IELTS Target 5.0 Unit 9 · Money: 12 video, hình trong sách, đáp án hiện sau, đưa lên `main` từng phần** (đợt 54), theo yêu cầu người học: "tiếp tục unit 9, xong tới đâu push main tới đó". Chi tiết: [06-video-bai-giang.md](06-video-bai-giang.md) mục 3f, 4, 8.5.
  - Đã lên `main`: `U09-speaking-1` (9:53), `U09-speaking-2` (8:44), `U09-listening-1` (10:39), `U09-listening-2` (6:59), `U09-listening-3` (11:35), `U09-reading-1` (10:37), `U09-reading-2` (11:09), `U09-writing-1` (7:35), `U09-writing-2` (6:42), `U09-consolidation` (7:44), `U09-exam-listening-1` (11:00), `U09-exam-listening-2` (7:40) — mọi bài tập trên sách in tr. 110–121, tổng 1:50:18, không có khoảng lặng từ 3 giây.
  - Phát Track 92–96 có phụ đề từng câu (`work/subs.json`: U09-L1B, L1C, L1E, L2A, L2B); Track 90, 91, 97–99 không có file: các giọng đọc lại Tapescript.
  - Listening 2 chia hai video theo hai bài nghe (gộp lại dài hơn 16 phút).
  - Test: `test_ielts_unit9_videos_book_pictures_and_answers_after` dùng hàm soát chung của Unit 7–8, thêm đo khoảng lặng bằng ffmpeg và danh sách file nghe; e2e — thẻ Unit 9.
  - Công cụ: `phonemes` không báo nhầm danh từ lives (save lives, their lives); slide mở đầu thu chữ tên dài cho vừa thẻ.
  - Answer key chỉ có Listening 2B và Reading 2C — phần còn lại suy ra, ghi ở đầu kịch bản.

- [x] **P2-91** **IELTS Target 5.0 Unit 10 · Feelings: 13 video, hình trong sách, đáp án hiện sau, đưa lên `main` từng phần** (đợt 55), theo yêu cầu người học: "tiếp tục" (sau Unit 9). Chi tiết: [06-video-bai-giang.md](06-video-bai-giang.md) mục 3g, 4, 8.6.
  - Đã lên `main`: `U10-speaking-1` (8:21), `U10-speaking-2` (8:30), `U10-speaking-3` (6:31), `U10-listening-1` (11:47), `U10-listening-2` (10:28), `U10-listening-3` (13:00), `U10-reading-1` (10:32), `U10-reading-2` (8:58), `U10-writing-1` (8:20), `U10-writing-2` (8:35), `U10-consolidation` (9:49), `U10-exam-reading-1` (7:28), `U10-exam-reading-2` (5:49) — mọi bài tập trên sách in tr. 122–133, tổng 1:58:07, không có khoảng lặng từ 3 giây.
  - Phát Track 106–110 có phụ đề từng câu (`work/subs.json`: U10-L1B, L1D, L2A, L3A, L3B); Track 101–104 và 111–114 không có file: các giọng đọc lại Tapescript.
  - Test: `test_ielts_unit10_videos_book_pictures_and_answers_after` dùng hàm soát chung của Unit 7–9 (cả đo khoảng lặng bằng ffmpeg); e2e — thẻ Unit 10.
  - Answer key chỉ có Listening 3B và Reading 3C — phần còn lại suy ra, ghi ở đầu kịch bản.
  - Công cụ: `phonemes` không báo nhầm tính từ close (a close friend, close to); `check` báo ⚠ câu trả lời của cảnh `qa` chưa mở (thiếu `reveal`).

- [x] **P2-92** **IELTS Target 5.0 Unit 11 · Health: 13 video, hình trong sách, đáp án hiện sau, đưa lên `main` từng phần** (đợt 56), theo yêu cầu người học: "Làm Unit 11". Chi tiết: [06-video-bai-giang.md](06-video-bai-giang.md) mục 3h, 4, 8.7.
  - Đã lên `main`: `U11-speaking-1` (7:22), `U11-speaking-2` (8:00), `U11-speaking-3` (7:41), `U11-listening-1` (9:19), `U11-listening-2` (9:09), `U11-reading-1` (7:51), `U11-reading-2` (8:29), `U11-writing-1` (6:28), `U11-writing-2` (6:48), `U11-consolidation-1` (8:49), `U11-consolidation-2` (6:42), `U11-exam-writing-1` (8:10), `U11-exam-writing-2` (7:16) — mọi bài tập trên sách in tr. 138–149, tổng 1:42:04, không có khoảng lặng từ 3 giây.
  - Phát Track 121, 122 có phụ đề từng câu (`work/subs.json`: U11-L1B, L2A); Track 120, 123, 124 không có file: các giọng đọc lại Tapescript.
  - Test: `test_ielts_unit11_videos_book_pictures_and_answers_after` dùng hàm soát chung của Unit 7–10 (cả đo khoảng lặng bằng ffmpeg); e2e — thẻ Unit 11.
  - Answer key chỉ có Listening 2A, Reading 3C và bài mẫu Writing F — phần còn lại suy ra, ghi ở đầu kịch bản.
  - Công cụ: `image.rotate` xoay thẳng trang in nghiêng (có test); slide mở đầu thu chữ cả tên một từ dài; cảnh `letter` hiện lời dẫn, lời nhận xét ở khung lời (có test); câu hỏi hai dòng của cảnh `qa` nằm giữa ô.

- [ ] **P2-93** **Phụ đề cho lời dẫn, lời nhận xét ở cảnh `letter` của video cũ** (thấy ở đợt 56; người học, đợt 48: "ko được ẩn transcript luôn show transcript của người nói"). Công cụ đã sửa, video mới có đủ; 64 video dựng trước đó còn thiếu chữ ở vài câu dẫn, câu nhận xét (phần lớn một câu mỗi cảnh; đoạn thư, bài nói mẫu thì vẫn có chữ), chưa dựng lại ("ko sửa cái cũ"):
  - IELTS Target 5.0, 8 video (24 câu): `U03-speaking-1`, `U03-writing-2`, `U04-speaking-1`, `U04-speaking-2`, `U06-speaking-2`, `U09-speaking-2`, `U10-speaking-3`, `U10-writing-2`.
  - English Unlimited A2, 14 video (42 câu): Unit 1 `explore`, `target`; Unit 2 `explore`, `lesson-1`, `lesson-2`, `target`; Unit 3 `explore`, `lesson-1`, `target`; Unit 4 `explore`, `target`; Unit 5 `explore`, `lesson-1`, `lesson-2`.
  - Oxford Word Skills Basic, 42 video (85 câu): phần Part 2 mẫu của các unit khó từ Unit 11 (phần lớn chỉ một câu dẫn "Can you start speaking now, please?").
  - Cách sửa: chỉ cần dựng lại, kịch bản không đổi.
  - Thấy thêm ở đợt 57: `U04-listening-1` có một dòng phụ đề dài hơn đoạn băng phát lại (cảnh nghe lại, "but starting up a business …"); tách dòng khi dựng lại.

- [x] **P2-94** **IELTS Target 5.0 Unit 12 · Nature: 18 video, hình trong sách, đáp án hiện sau, đưa lên `main` từng phần** (đợt 57), theo yêu cầu người học: "Làm Unit 12". Chi tiết: [06-video-bai-giang.md](06-video-bai-giang.md) mục 3i, 4, 8.8.
  - Đã lên `main`: `U12-speaking-1` (7:29), `U12-speaking-2` (6:33), `U12-speaking-3` (7:57), `U12-listening-1` (9:54), `U12-listening-2` (11:35), `U12-listening-3` (7:57), `U12-listening-4` (9:29), `U12-reading-1` (6:51), `U12-reading-2` (7:45), `U12-reading-3` (7:57), `U12-writing-1` (6:48), `U12-writing-2` (7:37), `U12-writing-3` (7:19), `U12-consolidation-1` (6:58), `U12-consolidation-2` (6:56), `U12-exam-listening-1` (7:34), `U12-exam-listening-2` (7:12), `U12-exam-listening-3` (7:03) — mọi bài tập trên sách in tr. 150–161, tổng 2:20:53, không có khoảng lặng từ 3 giây.
  - Phát Track 128–133 có phụ đề từng câu (`work/subs.json`: U12-L1B, L1C, L2B, L2C, L4A, L4B); Track 126, 127, 134–138 không có file: các giọng đọc lại Tapescript.
  - Test: `test_ielts_unit12_videos_book_pictures_and_answers_after` dùng hàm soát chung của Unit 7–11 (cả đo khoảng lặng bằng ffmpeg); e2e — thẻ Unit 12.
  - Answer key chỉ có Listening 4B, Reading 3 và bài mẫu Writing 3D — phần còn lại suy ra, ghi ở đầu kịch bản.
  - Công cụ: cảnh `match` và `pairs` chừa đủ chỗ cho số hai chữ số (có test).

- [x] **P2-95** **IELTS Target 5.0 Unit 13 · Construction: 17 video, hình trong sách, đáp án hiện sau, đưa lên `main` từng phần** (đợt 58), theo yêu cầu người học: "tiếp tục" (sau Unit 12). Chi tiết: [06-video-bai-giang.md](06-video-bai-giang.md) mục 3j, 4, 8.9.
  - Đã lên `main`: `U13-speaking-1` (6:15), `U13-speaking-2` (5:28), `U13-speaking-3` (5:12), `U13-speaking-4` (7:03), `U13-listening-1` (5:07), `U13-listening-2` (8:40), `U13-listening-3` (10:17), `U13-reading-1` (7:40), `U13-reading-2` (9:36), `U13-reading-3` (6:25), `U13-writing-1` (5:53), `U13-writing-2` (6:35), `U13-writing-3` (8:03), `U13-consolidation-1` (6:00), `U13-consolidation-2` (5:16), `U13-exam-reading-1` (7:52), `U13-exam-reading-2` (6:27) — mọi bài tập trên sách in tr. 162–173, tổng 1:57:49, không có khoảng lặng từ 3 giây.
  - Phát Track 143, 144 có phụ đề từng câu (`work/subs.json`: U13-L2B, U13-L3B); Track 140–142, 145 không có file: các giọng đọc lại Tapescript.
  - Test: `test_ielts_unit13_videos_book_pictures_and_answers_after` dùng hàm soát chung của Unit 7–12 (cả đo khoảng lặng bằng ffmpeg, phụ đề so với bản chép lời); e2e — thẻ Unit 13.
  - Answer key chỉ có Listening 3B, Reading 3B và Writing 3A–C — phần còn lại suy ra, ghi ở đầu kịch bản.

- [x] **P2-96** **IELTS Target 5.0 Unit 14 · Technology: 19 video, hình trong sách, đáp án hiện sau, đưa lên `main` từng phần** (đợt 59), theo yêu cầu người học: "Làm Unit 14". Chi tiết: [06-video-bai-giang.md](06-video-bai-giang.md) mục 3k, 4, 8.10.
  - Đã lên `main`: `U14-speaking-1` (6:05), `U14-speaking-2` (5:14), `U14-speaking-3` (5:03), `U14-speaking-4` (7:36), `U14-listening-1` (5:18), `U14-listening-2` (7:41), `U14-listening-3` (9:18), `U14-listening-4` (8:33), `U14-reading-1` (6:31), `U14-reading-2` (6:56), `U14-reading-3` (7:19), `U14-reading-4` (5:25), `U14-writing-1` (6:35), `U14-writing-2` (6:17), `U14-writing-3` (5:28), `U14-consolidation-1` (5:18), `U14-consolidation-2` (5:25), `U14-exam-writing-1` (5:37), `U14-exam-writing-2` (5:22) — mọi bài tập trên sách in tr. 174–185, tổng 2:01:02, không có khoảng lặng từ 3 giây.
  - Phát Track 150–152 có phụ đề từng câu (`work/subs.json`: U14-L1D, U14-L1E, U14-L2A); Track 147–149 không có file: các giọng đọc lại Tapescript.
  - Test: `test_ielts_unit14_videos_book_pictures_and_answers_after` dùng hàm soát chung của Unit 7–13 (cả đo khoảng lặng bằng ffmpeg, phụ đề so với bản chép lời); e2e — thẻ Unit 14.
  - Answer key có Listening 2A, Reading 3A–B, Writing 2C và bài mẫu Exam practice — phần còn lại suy ra, ghi ở đầu kịch bản.

- [x] **P2-97** **IELTS Target 5.0 Unit 15 · Society: 28 video, hình trong sách, đáp án hiện sau, đưa lên `main` từng phần** (đợt 60), theo yêu cầu người học: "tiếp tục". Chi tiết: [06-video-bai-giang.md](06-video-bai-giang.md) mục 3l, 4, 8.11.
  - Đã lên `main`: `U15-speaking-1` (6:26), `U15-speaking-2` (5:26), `U15-speaking-3` (5:31), `U15-speaking-4` (5:41), `U15-speaking-5` (6:26), `U15-listening-1` (8:58), `U15-listening-2` (5:24), `U15-listening-3` (6:45), `U15-listening-4` (6:37), `U15-listening-5` (6:44), `U15-reading-1` (5:20), `U15-reading-2` (6:29), `U15-reading-3` (5:51), `U15-reading-4` (5:13), `U15-reading-5` (5:14), `U15-writing-1` (5:05), `U15-writing-2` (5:37), `U15-writing-3` (5:32), `U15-writing-4` (5:51), `U15-consolidation-1` (5:07), `U15-consolidation-2` (5:05), `U15-consolidation-3` (5:16), `U15-exam-listening-1` (5:58), `U15-exam-listening-2` (6:11), `U15-exam-reading-1` (7:02), `U15-exam-reading-2` (5:10), `U15-exam-writing-1` (5:22), `U15-exam-writing-2` (6:30) — mọi bài tập trên sách in tr. 186–199, tổng 2:45:50, không có khoảng lặng từ 3 giây.
  - Phát Track 157–159 có phụ đề từng câu (`work/subs.json`: U15-L1B, U15-L2B, U15-L3A; 158, 159 chỉ có lời đề); Track 155, 156, 160 không có file: các giọng đọc lại Tapescript.
  - Test: `test_ielts_unit15_videos_book_pictures_and_answers_after` dùng hàm soát chung của Unit 7–14 (cả đo khoảng lặng bằng ffmpeg, phụ đề so với bản chép lời); e2e — thẻ Unit 15.
  - Answer key có Listening 3A, Reading 3A, Writing 3B và bài mẫu Exam practice Writing — phần còn lại suy ra, ghi ở đầu kịch bản.
  - Mười lăm unit phần General Training của IELTS Target 5.0 đều đã có video theo trang sách. Còn: ba phiên Review (sách in tr. 70–73, 134–137, 200–203) và video luyện nói thêm Unit 4–15 (P2-57).
- [x] **P2-98** **Giai đoạn 0 (English Unlimited A2) Unit 6 · What would you like?: 4 video, đủ mọi bài, hình trong sách, đáp án hiện sau, bảng từ A2** (đợt 61), theo yêu cầu người học: "làm video tiếp theo sách unlimited". Chi tiết: [08-giai-doan-0-a1-a2.md](08-giai-doan-0-a1-a2.md) mục 6.6–6.10.
  - `U06-lesson-1` 18:18; `U06-lesson-2` 12:50; `U06-target` 8:38; `U06-explore` 12:18; tổng 52:05.
  - Phát audio gốc 2.15–2.20 có phụ đề từng câu (`work/subs.json`, 104 câu); 44 từ A2 của unit chia cho bốn video.
  - Test: thêm `U06` vào `A2_ANSWERS_AFTER` (đáp án mở một lần sau khi nghe / đọc, đủ audio của bốn bài, đủ 44 từ), đòi giọng Kokoro, `check` không ⚠, không khoảng lặng từ 3 giây; e2e — thẻ A2 27 video, Unit 6 bốn nút.
  - Không làm được vì bản quét thiếu trang: lời bài nghe tr. 152–153, mục từ match tr. 146. Còn: Unit 7–14 chưa có video; Intro và Unit 1–2 còn theo khuôn cũ.
- [x] **P2-99** **Giai đoạn 0 (English Unlimited A2) Unit 7 · Work-life balance: 4 video, đủ mọi bài, hình trong sách, đáp án hiện sau, bảng từ A2** (đợt 62), theo yêu cầu người học: "tiếp tục cho đến hết cuốn sách". Chi tiết: [08-giai-doan-0-a1-a2.md](08-giai-doan-0-a1-a2.md) mục 6.6–6.10.
  - `U07-lesson-1` 15:28; `U07-lesson-2` 13:09; `U07-target` 8:50; `U07-explore` 13:46; tổng 51:12.
  - Phát audio gốc 2.23–2.32 có phụ đề từng câu (`work/subs.json`, 120 câu); 32 từ A2 của unit chia cho bốn video.
  - Test: thêm `U07` vào `A2_ANSWERS_AFTER`; e2e — thẻ A2 31 video, Unit 7 bốn nút.
  - Không làm được hoặc làm khác sách: bài báo về Dagmara ở tr. 125 (Mai kể lại theo Teacher's Book và mục Notice so tr. 65); tranh bài Grammar 3 ở tr. 125, 129 (thay bằng hai ảnh Dean tr. 60); người gọi thứ tư trong 2.26 là "his daughter" theo trang sách, Teacher's Book ghi "his son".
- [x] **P2-100** **Giai đoạn 0 (English Unlimited A2) Unit 8 · What's she like?: 4 video, đủ mọi bài, hình trong sách, đáp án hiện sau, bảng từ A2** (đợt 63), theo yêu cầu người học: "tiếp tục cho đến hết cuốn sách". Chi tiết: [08-giai-doan-0-a1-a2.md](08-giai-doan-0-a1-a2.md) mục 6.6–6.10.
  - `U08-lesson-1` 14:21; `U08-lesson-2` 11:12; `U08-target` 10:28; `U08-explore` 11:55; tổng 47:55.
  - Phát audio gốc 2.35–2.44 có phụ đề từng câu (`work/subs.json`, 108 câu); 18 từ A2 của unit chia cho bốn video.
  - Test: thêm `U08` vào `A2_ANSWERS_AFTER`; e2e — thẻ A2 35 video, Unit 8 bốn nút.
  - Không làm được hoặc làm khác sách: bài của Ed Smith ở tr. 126 (Mai kể lại theo Teacher's Book); lời ghi tr. 153–154 (nghe lại từng đoạn để kiểm tra); bảng âm tr. 160 và từ điển tr. 146 (dùng từ điển của người học); câu b của bài 3a tr. 70 xếp nhóm 2 theo audio 2.41, Teacher's Book in nhóm 3.
- [x] **P2-101** **Giai đoạn 0 (English Unlimited A2) Unit 9 · Getting around: 4 video, đủ mọi bài, hình trong sách, đáp án hiện sau, bảng từ A2** (đợt 64), theo yêu cầu người học: "tiếp tục cho đến hết cuốn sách". Chi tiết: [08-giai-doan-0-a1-a2.md](08-giai-doan-0-a1-a2.md) mục 6.6–6.10.
  - `U09-lesson-1` 16:06; `U09-lesson-2` 11:28; `U09-target` 8:45; `U09-explore` 17:34; tổng 53:54.
  - Phát audio gốc 2.47–2.55 có phụ đề từng câu (`work/subs.json`, 160 câu); 32 từ A2 của unit chia cho bốn video.
  - Test: thêm `U09` vào `A2_ANSWERS_AFTER`; e2e — thẻ A2 39 video, Unit 9 bốn nút.
  - Không làm được hoặc làm khác sách: lời ghi tr. 154–155 (trọng âm và /ə/ của hội thoại 1, hai từ nhấn mạnh trong 2.55 suy ra từ audio); thẻ đóng vai tr. 127, 129 (thay bằng hội thoại mới giữa Mai và Tom); Grammar reference tr. 138; bài nghe 2a tr. 74 in nhầm số audio 2.49, đúng là 2.48.
- [x] **P2-102** **Giai đoạn 0 (English Unlimited A2) Unit 10 · Getting together: 4 video, đủ mọi bài, hình trong sách, đáp án hiện sau, bảng từ A2** (đợt 65), theo yêu cầu người học: "tiếp tục cho đến hết cuốn sách". Chi tiết: [08-giai-doan-0-a1-a2.md](08-giai-doan-0-a1-a2.md) mục 6.6–6.10.
  - `U10-lesson-1` 13:24; `U10-lesson-2` 11:20; `U10-target` 7:08; `U10-explore` 15:00; tổng 46:51.
  - Phát audio gốc 3.1–3.10 có phụ đề từng câu (`work/subs.json`, 152 câu); 14 từ A2 của unit chia cho bốn video.
  - Test: thêm `U10` vào `A2_ANSWERS_AFTER`; e2e — thẻ A2 43 video, Unit 10 bốn nút.
  - Không làm được hoặc làm khác sách: lời ghi tr. 155 (nghe lại để kiểm tra); đáp án bài từ cùng nguyên âm tr. 127 (suy ra từ phiên âm từ điển); Grammar reference tr. 139; một câu nói nhanh trong đoạn phim hài của 3.1 nghe không rõ (phụ đề ghi dấu …).
- [x] **P2-103** **Giai đoạn 0 (English Unlimited A2) Unit 11 · Journeys: 4 video, đủ mọi bài, hình trong sách, đáp án hiện sau, bảng từ A2** (đợt 66), theo yêu cầu người học: "tiếp tục cho đến hết cuốn sách". Chi tiết: [08-giai-doan-0-a1-a2.md](08-giai-doan-0-a1-a2.md) mục 6.6–6.10.
  - `U11-lesson-1` 13:50; `U11-lesson-2` 13:29; `U11-target` 9:01; `U11-explore` 10:11; tổng 46:31.
  - Phát audio gốc 3.14–3.23 có phụ đề từng câu (`work/subs.json`, 174 câu); 20 từ A2 của unit chia cho bốn video.
  - Test: thêm `U11` vào `A2_ANSWERS_AFTER`; e2e — thẻ A2 47 video, Unit 11 bốn nút.
  - Không làm được hoặc làm khác sách: thẻ vai B, C tr. 128, 130 (thay bằng hội thoại giữa Mai, Emma và Tom); truyện của Jack tr. 128 (nghe audio 3.20); Grammar reference tr. 140; câu 5 bài nghe 1b theo audio là 11.55 (Teacher's Book ghi 12.15).
- [x] **P2-104** **Giai đoạn 0 (English Unlimited A2) Unit 12 · Are you OK?: 4 video, đủ mọi bài, hình trong sách, đáp án hiện sau, bảng từ A2** (đợt 67), theo yêu cầu người học: "tiếp tục cho đến hết cuốn sách". Chi tiết: [08-giai-doan-0-a1-a2.md](08-giai-doan-0-a1-a2.md) mục 6.6–6.10.
  - `U12-lesson-1` 12:30; `U12-lesson-2` 11:25; `U12-target` 6:01; `U12-explore` 13:51; tổng 43:47.
  - Phát audio gốc 3.27–3.35 có phụ đề từng câu (`work/subs.json`, 90 câu); 33 từ A2 của unit chia cho bốn video.
  - Test: thêm `U12` vào `A2_ANSWERS_AFTER`; e2e — thẻ A2 51 video, Unit 12 bốn nút.
  - Không làm được hoặc làm khác sách: Vocabulary reference tr. 147 và Grammar reference tr. 140 (bảng từ cơ thể tự soạn); lời ghi tr. 157 (ba đoạn 3.34 ghi Speaker 1–4 vì không biết tên ứng với giọng nào); câu đố 5 theo audio là "more than half a kilo" (Teacher's Book ghi "half a kilo").
- [x] **P2-105** **Giai đoạn 0 (English Unlimited A2) Unit 13 · Experiences: 4 video, đủ mọi bài, hình trong sách, đáp án hiện sau, bảng từ A2** (đợt 68), theo yêu cầu người học: "tiếp tục cho đến hết cuốn sách". Chi tiết: [08-giai-doan-0-a1-a2.md](08-giai-doan-0-a1-a2.md) mục 6.6–6.10.
  - `U13-lesson-1` 12:10; `U13-lesson-2` 15:22; `U13-target` 8:46; `U13-explore` 15:27; tổng 51:45.
  - Phát audio gốc 3.38–3.46 có phụ đề từng câu (`work/subs.json`, 199 câu); 20 từ A2 của unit chia cho bốn video.
  - Test: thêm `U13` vào `A2_ANSWERS_AFTER`; e2e — thẻ A2 55 video, Unit 13 bốn nút.
  - Không làm được hoặc làm khác sách: bài về Taj Mahal tr. 127 (Mai kể ngắn hai con số 1631 và 20,000; bỏ "25 million" vì không rõ sách nói về gì); Vocabulary reference tr. 147, Grammar reference tr. 141, bảng động từ tr. 160 (nghĩa từ và phân từ tự soạn); lời ghi tr. 157–158.
- [x] **P2-106** **Giai đoạn 0 (English Unlimited A2) Unit 14 · Choices: 4 video, đủ mọi bài, hình trong sách, đáp án hiện sau, bảng từ A2** (đợt 69), theo yêu cầu người học: "tiếp tục cho đến hết cuốn sách". Chi tiết: [08-giai-doan-0-a1-a2.md](08-giai-doan-0-a1-a2.md) mục 6.6–6.10.
  - `U14-lesson-1` 9:50; `U14-lesson-2` 15:18; `U14-target` 10:27; `U14-explore` 15:15; tổng 50:50.
  - Phát audio gốc 3.50–3.57 có phụ đề từng câu (`work/subs.json`, 131 câu); 13 từ A2 của unit chia cho bốn video.
  - Test: thêm `U14` vào `A2_ANSWERS_AFTER`; e2e — thẻ A2 59 video, Unit 14 bốn nút.
  - Không làm được hoặc làm khác sách: trang web bản đầy đủ tr. 130 cho bài 4–6 của Target activity (dùng tám mục ngắn ở tr. 118); Grammar reference tr. 142, lời ghi tr. 159; Teacher's Book không in đáp án trọng âm – nối âm của Pronunciation 4 (đánh dấu theo audio 3.51); câu 2 của 3.51 không có "No," như sách in.
- [x] **P2-107** **Phụ đề khớp tiếng ở mọi đoạn nghe của English Unlimited A2** (đợt 70; người học, đợt 48: "ko được ẩn transcript luôn show transcript của người nói"). Nghe lại video cuối của sách thấy phụ đề hiện một câu mà đoạn nghe đã cắt; quét 812 đoạn nghe có phụ đề: còn 10 đoạn ở 8 video.
  - Tách câu trong `work/subs.json` (2.5, 2.6, 2.17, 2.26, 2.30, 2.36, 2.40, 3.6, 3.40), dựng lại `U05-lesson-2`, `U06-lesson-1`, `U07-explore`, `U07-lesson-2`, `U08-lesson-1`, `U08-target`, `U10-target`, `U13-lesson-2`.
  - Lệnh `subs` báo ⚠ khi đoạn nghe cắt giữa một câu phụ đề (`subs.unheard`, `subs.cut_lines`); test của A2 chặn từ Unit 4.
  - Soát lại số bài trên trang với video Unit 7–14: `U13-explore` còn thiếu Explore Speaking 4b (nói câu 1–10 và trả lời), đã thêm (16:01).
- [x] **P2-108** (đợt 74: bốn video, thêm `U12-listening-3`; `check` đã có cảnh báo) Ba đoạn nghe của IELTS Target 5.0 cũng hiện thừa vài chữ phụ đề lúc bắt đầu hoặc kết thúc đoạn: `U04-listening-1` (cảnh 6), `U12-listening-2` (cảnh 13), `U12-listening-4` (cảnh 5). Tách câu trong `work/subs.json` của sách rồi dựng lại ba video. Xong thì đưa cảnh báo `subs.cut_lines` vào lệnh `check` cho mọi sách.
- [x] **P2-109** **Giai đoạn 0 (English Unlimited A2) Intro: làm lại 3 video theo khuôn mới** (đợt 71), theo yêu cầu người học: "làm lại luôn rồi tiếp tục unit khác". Chi tiết: [08-giai-doan-0-a1-a2.md](08-giai-doan-0-a1-a2.md) mục 6.8.
  - `U00-introductions` 6:59; `U00-letters-numbers` 10:43; `U00-personal-info` 7:08; tổng 24:50 (bản cũ 19:24).
  - Đủ mọi bài trên trang 7–9 và phiếu tr. 122, hình trong sách ở mọi video, đáp án hiện sau, phụ đề audio 1.1–1.6, 7 từ A2; không có khoảng lặng từ 3 giây.
  - Test: thêm `U00` vào `A2_ANSWERS_AFTER` (ba video, `A2_PARTS`); phụ đề audio, `check`, `subs` và khoảng lặng kiểm cả Intro (`A2_NOT_REDONE` giữ các unit chưa làm lại)
  - Không làm được hoặc làm khác sách: lời ghi tr. 148 (bài Listening 1b nghe lại từng ô thay cho đọc lời ghi), Grammar reference tr. 131 (cách dùng can tự soạn).
- [x] **P2-110** **Giai đoạn 0 (English Unlimited A2) Unit 1: làm lại 4 video theo khuôn mới** (đợt 72), theo yêu cầu người học: "làm lại luôn rồi tiếp tục unit khác". Chi tiết: [08-giai-doan-0-a1-a2.md](08-giai-doan-0-a1-a2.md) mục 6.8.
  - `U01-lesson-1` 11:34; `U01-lesson-2` 10:41; `U01-target` 9:03; `U01-explore` 13:51; tổng 45:09 (bản cũ 26:33).
  - Đủ mọi bài trên trang 10–16, hình trong sách ở mọi video, đáp án hiện sau, phụ đề audio 1.7–1.19, 27 từ A2; không có khoảng lặng từ 3 giây.
  - Test: `U01` vào `A2_ANSWERS_AFTER` (13 track, 27 từ A2), bỏ khỏi `A2_NOT_REDONE`; `subs.clipped_word`, `subs.still_loud` và từ cuối câu bị mất
  - Không làm được hoặc làm khác sách: bảng nghề tr. 145 (Vocabulary 6: bảy nghề tự chọn, có ba nghề trong bảng từ A2), Grammar reference tr. 132–133.
- [x] **P2-111** **Giai đoạn 0 (English Unlimited A2) Unit 2: làm lại 4 video theo khuôn mới** (đợt 73), theo yêu cầu người học: "làm lại luôn rồi tiếp tục unit khác". Chi tiết: [08-giai-doan-0-a1-a2.md](08-giai-doan-0-a1-a2.md) mục 6.8.
  - `U02-lesson-1` 15:40; `U02-lesson-2` 10:46; `U02-target` 7:21; `U02-explore` 10:56; tổng 44:43 (bản cũ 27:51).
  - Đủ mọi bài trên trang 18–24, hình trong sách ở mọi video, đáp án hiện sau, phụ đề audio 1.21–1.26, 31 từ A2; không có khoảng lặng từ 3 giây.
  - Test: `U02` vào `A2_ANSWERS_AFTER` (6 track, 31 từ A2), bỏ khỏi `A2_NOT_REDONE`
  - Không làm được hoặc làm khác sách: lời ghi tr. 149 (bài Listening 4c đọc theo lời chép từ audio), track 1.27 (bài 3b nghe lại đúng năm đoạn đó của 1.26), các trang 131–160 mà câu đố tr. 23 hỏi tới, Grammar reference tr. 133–134.
- [x] **P2-112** **Giai đoạn 0 (English Unlimited A2) Unit 3: làm lại 4 video theo khuôn mới** (đợt 74), theo yêu cầu người học: "làm lại luôn rồi tiếp tục unit khác". Chi tiết: [08-giai-doan-0-a1-a2.md](08-giai-doan-0-a1-a2.md) mục 6.8.
  - `U03-lesson-1` 10:55; `U03-lesson-2` 11:15; `U03-target` 5:48; `U03-explore` 14:47; tổng 42:44 (bản cũ 43:22).
  - Phụ đề audio 1.31–1.42, đoạn nghe có khoảng lặng dài tách theo câu, đề bài viết đứng trước bài mẫu, sửa khung hình và ký tự. Dựng lại thêm năm video Unit 4–5 của sách này còn khoảng lặng từ 3 giây (`U04-lesson-1`, `U04-lesson-2`, `U05-lesson-1`, `U05-lesson-2`, `U05-explore`) và bốn video IELTS có phụ đề lệch tiếng (P2-108). Từ đợt này cả 59 video của sách theo cùng một khuôn: có phụ đề audio, không có khoảng lặng từ 3 giây.
  - Test: bỏ `A2_NOT_REDONE`: mọi unit của A2 phải qua `check` không ⚠ và không có khoảng lặng từ 3 giây; `subs.cut_lines` kiểm mọi sách từ Unit 4; `check` báo đoạn nghe cắt giữa câu
  - Không làm được hoặc làm khác sách: lời bài nghe tr. 149 (Speaking 3b của bài 3.1), track 1.33, 1.36, 1.39 không có trong bộ CD.
- [x] **P2-113** **GENKI bài 4 · The First Date: 6 video, đủ mọi bài tập** (đợt 75), theo yêu cầu người học: "làm lại luôn rồi tiếp tục unit khác". Chi tiết: [07-lo-trinh-n5-tieng-nhat.md](07-lo-trinh-n5-tieng-nhat.md) mục 4.1, 4.5, 4.7.
  - `U04-listening` 11:15; `U04-speaking-1` 11:48; `U04-speaking-2` 12:27; `U04-speaking-3` 8:36; `U04-writing` 7:51; `U04-reading` 6:27; tổng 58:24. Thay ba tập ngắn `EP_04_01`–`EP_04_03` (1:55).
  - Đủ bài luyện I-A … VII-C (tr. 115–126), ngữ pháp 1–8, 67 từ mới, ba hội thoại, 表現ノート, Useful Expressions, Culture Notes, bài 読み書き tr. 308–311; audio gốc K04-01 … K04-19, Y04 (trừ K04-08, bảng từ đọc ngược Anh → Nhật).
  - Cảnh `jp` có hình trong sách (`image`, `box`, `clip` theo từng thẻ); `check` báo ⚠ thẻ có chữ cao hơn khung; bộ sinh kịch bản `books/Genki/work/scripts/gen_jp.py` (romaji, cách đọc, mốc giây câu luyện tập tự động).
  - `check` so cả âm vị gửi cho giọng đọc (ハツカ đọc thành "hakka"); từ đọc riêng không thêm 。 (nghe như có trợ từ).
  - Test: đủ bài tập, đủ track, lời dịch từng câu, không khoảng lặng từ 3 giây, kịch bản khớp bản nguồn; e2e: thẻ GENKI có 28 video, Unit 4 có sáu nút theo thứ tự.
- [ ] **P2-114** Dựng lại 7 video Unit 0 của GENKI (không đổi kịch bản): từ đọc riêng trong bảng chữ có 。 ở cuối nên nghe như thêm trợ từ; công cụ đã sửa ở đợt 75.

### Cổng G2

- [ ] Học trọn 7 phiên một unit chỉ trong app trên iPhone
- [ ] Đồng bộ hai máy, học song song không mất phiên
- [ ] Hôm nay, Tiến độ, Sổ lỗi tự cập nhật; giờ học không cộng hai lần
- [ ] Tải lại khi mất mạng vẫn còn sách và tiến độ
- [ ] App không có sách như cũ (e2e)
- [ ] Đã dùng thật 1–2 tuần

---

## Giai đoạn 3 — AI chữa bài và thẻ từ

- [ ] **P3-01** `book align` (extra `[align]`): tách audio script theo track, WhisperX căn từng từ → `align/<track>.json` trong gói riêng tư; kiểm tra mẫu 5 track.
- [ ] **P3-02** Bảng script trong phiên: tô câu đang phát, chạm để tua, chế độ chép chính tả (ẩn chữ, gõ, so khác), shadowing (lặp câu N lần, có khoảng nghỉ).
- [ ] **P3-03** Chữa Writing v2: band descriptors công khai + bộ bài mẫu có điểm để hiệu chỉnh, JSON có lỗi kèm vị trí → đề xuất đưa vào sổ lỗi, đường xu hướng; script đo chênh lệch trên 10 bài mẫu.
- [ ] **P3-04** Thẻ từ FSRS (ts-fsrs vendor): thêm từ từ block 15′ (cụm từ + câu ví dụ tự đặt), hàng ôn đến hạn trong Hôm nay, đồng bộ ở tài liệu riêng có đo cỡ, xuất CSV cho Anki.
  - *Đợt 45:* đã có thẻ từ của sách theo module, lịch ôn kiểu Anki (SM-2) trong tab Sách, đồng bộ mỗi module một tài liệu riêng (P2-80); đợt 46 chia bộ thẻ theo unit, có lượt ôn thẻ đến hạn của mọi unit (P2-81). Còn: FSRS, thêm từ tự đặt, hàng ôn trong Hôm nay, xuất CSV.
- [ ] **P3-05** Bản tự host thành PWA: manifest, service worker giữ vỏ app, cài ra màn hình chính; hướng dẫn iOS; cân nhắc OPFS.
- [ ] **P3-06** Backend FastAPI (tự host): `/grade/writing`, `/speaking/assess`; key chỉ ở server; token đơn giản cho từng học viên; CORS, giới hạn tần suất; hướng dẫn triển khai.
- [ ] **P3-07** Speaking: ghi âm ở bản tự host → Azure Pronunciation Assessment (đọc theo câu mẫu và nói tự do) + nhận xét LLM; artifact hiện "chỉ có ở bản tự host".
- [ ] **P3-08** Langfuse (tự host hoặc project riêng tư) cho pipeline và backend: từng bước, token, chi phí.
- [ ] **P3-09** Nhập **Cambridge IELTS 20 GT** bằng mẫu phiên `cambridge-test-v1` (đề → Listening, Reading, Writing, Speaking, chấm) — trước tuần 26.
- [ ] **P3-10** Nhập **IELTS Trainer 2 GT** (`trainer-gt-v1`) — hoặc The Official Cambridge Guide nếu chọn phương án thay thế — và Barron's Writing for IELTS (mẫu theo chương), trước tuần 27.
- [ ] **P3-11** Đáp án số hóa: bước `book answers` đọc trang đáp án thành `answers.json` (riêng tư, có duyệt); app nạp vào store `answers`, phiếu trả lời chấm tự động.

### Cổng G3

- [ ] Nhận xét Writing có nhãn tham khảo; chênh lệch trung vị ≤ 1 band trên 10 bài mẫu
- [ ] Thẻ từ đến hạn hiện mỗi ngày, đồng bộ hai máy
- [ ] Langfuse hiện chi phí từng lần chạy
- [ ] Cambridge 20 GT nhập được không sửa code lõi

---

## Giai đoạn 4 — Thêm agent khác

- [ ] **P4-01** Tầng công cụ MCP (FastMCP) từ code đã có: `doc` (chữ trang, ảnh trang, OCR), `audio` (probe, nghe đoạn đầu, căn thời gian).
- [ ] **P4-02** Bọc `book_ingest` vào LangGraph: mỗi bước một node, `interrupt()` ở bước duyệt, checkpointer SQLite trong `work/`; test gói ra giống hệt đường CLI.
- [ ] **P4-03** Hộp duyệt chung: một app Streamlit đọc `review.json` của mọi agent.
- [ ] **P4-04** Langfuse cho mọi graph.
- [ ] **P4-05** Agent phân tích Excel: chạy pandas/DuckDB trong môi trường cách ly, trả bảng + biểu đồ + nhận xét; duyệt số liệu trước khi dùng.
- [ ] **P4-06** Agent quét techpack: dùng lại công cụ `doc`; schema BOM và bảng thông số; luật kiểm tra (thiếu size, sai định dạng dung sai) viết bằng code; duyệt các mục vi phạm.
- [ ] **P4-07** Agent học công nghệ mới: tra cứu web (chạy song song), xuất `book.json` + `plan.json`; duyệt danh sách nguồn; app hiện như một cuốn sách.

### Cổng G4

- [ ] Mỗi agent là một graph riêng, dùng chung công cụ MCP và `review.json`
- [ ] Agent sách qua graph cho ra gói giống đường CLI

---

## Việc treo theo quyết định

- [ ] **X-01** (D7) Chuyển dữ liệu cá nhân sang `data/users/<id>/` + capability `user` + `rules` cho `db`, có bước chuyển dữ liệu cũ — khi có người học khác dùng chung trang.
- [ ] **X-02** (D5) OPFS cho file sách — nếu IndexedDB thiếu dung lượng.
- [ ] **X-03** (D6) wavesurfer.js — nếu cần chọn đoạn A–B trên sóng âm.
