import copy
import dataclasses
import json
import os
import re
import shutil
from pathlib import Path

import pytest
import yaml
from pydantic import ValidationError

from lesson_video import cli, ja, script as sc, timeline, tts, video
from lesson_video.slides import H, W, Slides

ROOT = Path(__file__).resolve().parents[2]
REAL = ROOT / "books" / "ielts_target_5_0"

LESSON = {
    "id": "T-1", "activity": "U01-speaking-vocab", "title": "Unit 1", "subtitle": "Speaking 1", "tag": "UNIT 1",
    "speakers": {"a": {"name": "Ann", "role": "teacher", "voice": "slt"},
                 "b": {"name": "Ben", "role": "student", "voice": "rms", "color": "#1F5FAD"}},
    "scenes": [
        {"kind": "title", "chapter": "Intro", "lines": [{"a": "Hello."}, {"b": "Hi!", "vi": "Chào!"}]},
        {"kind": "pairs", "chapter": "Match",
         "items": [{"n": 1, "q": "Where are you from?", "answer": "b"}, {"n": 2, "q": "How old are you?", "answer": "a"}],
         "options": [{"k": "a", "text": "I'm 24."}, {"k": "b", "text": "From Hue."}],
         "lines": [{"a": "Match.", "focus": 0}, {"wait": 2.5, "note": "Try"}, {"b": "One is b.", "reveal": 1},
                   {"b": "Two is a.", "focus": 1, "reveal": [2]}]},
        {"kind": "qa", "items": [{"q": "Where are you from?", "a": "From Hue.", "by": "a", "ask": "b", "phrases": ["I'm from…"]}],
         "lines": [{"b": "Where are you from?", "focus": 0}, {"a": "From Hue.", "reveal": 0}]},
        {"kind": "practice", "chapter": "Your turn", "items": [{"q": "Where are you from?", "hint": "I'm from…"}],
         "lines": [{"a": "Where are you from?", "focus": 0}, {"wait": 3}]},
    ],
}


def quiet(_msg):
    pass


def mini_book(tmp_path: Path) -> Path:
    bdir = tmp_path / "book"
    (bdir / "lessons").mkdir(parents=True)
    book = {"files": {}, "sections": [{"items": [{"id": "U01", "activities": [{"id": "U01-speaking-vocab"}]}]}]}
    (bdir / "book.json").write_text(json.dumps(book), encoding="utf-8")
    return bdir


def test_lines_are_normalised():
    lesson = sc.Lesson.model_validate(copy.deepcopy(LESSON))
    ln = lesson.scenes[1].lines
    assert (ln[2].speaker, ln[2].text, ln[2].reveal) == ("b", "One is b.", ["1"])
    assert ln[1].speaker is None and ln[1].wait == 2.5
    assert lesson.scenes[0].lines[1].vi == "Chào!"
    assert [c for _, c in lesson.chapters()] == ["Intro", "Match", "Your turn"]
    data = copy.deepcopy(LESSON)
    sc.Lesson.model_validate(data)
    assert data == LESSON                                              # không sửa dữ liệu đầu vào
    assert sc.Lesson.model_validate(lesson.model_dump()) == lesson     # dạng chuẩn đọc lại được


@pytest.mark.parametrize("patch", [
    lambda d: d["scenes"][0]["lines"].append({"zed": "who?"}),                       # người nói lạ
    lambda d: d["scenes"][0]["lines"].append({"a": "x", "b": "y"}),                   # hai người một dòng
    lambda d: d["scenes"][1]["lines"].append({"a": "x", "reveal": 9}),                # reveal không có mục
    lambda d: d["scenes"][1]["lines"].append({"a": "x", "focus": 5}),                 # focus ngoài số mục
    lambda d: d["scenes"][1]["items"][0].pop("answer"),                               # mục thiếu khóa
    lambda d: d["scenes"][2]["items"][0].update(by="zed"),                            # vai không có thật
    lambda d: d["scenes"][2]["items"][0].pop("by"),                                   # thẻ ghi Ben (mặc định) nhưng Ann trả lời
    lambda d: d["speakers"]["a"].update(color="red"),                                 # màu sai dạng
])
def test_bad_scripts_are_rejected(patch):
    data = copy.deepcopy(LESSON)
    patch(data)
    with pytest.raises((ValidationError, ValueError)):
        sc.Lesson.model_validate(data)


def test_timeline_is_contiguous_and_keeps_state():
    lesson = sc.Lesson.model_validate(copy.deepcopy(LESSON))
    tl = timeline.build(lesson, tts.Silent(), say=quiet)
    assert tl.frames[0].start == 0
    for a, b in zip(tl.frames, tl.frames[1:]):
        assert abs(a.start + a.dur - b.start) < 1e-6
    assert abs(sum(f.dur for f in tl.frames) - tl.total) < 1e-6
    pairs = [f for f in tl.frames if f.scene == 1]
    # đếm ngược 2,5 giây: 3 (0,5 s), 2, 1
    cd = [(f.countdown, round(f.dur, 2)) for f in pairs if f.countdown]
    assert cd == [(3, 0.5), (2, 1.0), (1, 1.0)]
    assert all(f.focus == 0 for f in pairs[:4])                    # focus giữ trong lúc đếm ngược
    assert [sorted(f.revealed) for f in pairs[-2:]] == [["1"], ["1", "2"]]
    assert tl.frames[-1].revealed == frozenset()                   # cảnh mới thì đáp án đóng lại
    times = [t for t, _ in tl.chapters]
    assert times[0] == 0 and times == sorted(times) and len(times) == 3


def test_header_shows_the_book_title(tmp_path):
    bdir = mini_book(tmp_path)
    assert Slides(sc.Lesson.model_validate(copy.deepcopy(LESSON)), bdir).book_title == ""
    book = json.loads((bdir / "book.json").read_text(encoding="utf-8"))
    (bdir / "book.json").write_text(json.dumps(dict(book, title="English Unlimited A2 Elementary")), encoding="utf-8")
    assert Slides(sc.Lesson.model_validate(copy.deepcopy(LESSON)), bdir).book_title == "English Unlimited A2 Elementary"


def test_slides_render_every_kind(tmp_path):
    bdir = mini_book(tmp_path)
    lesson = sc.Lesson.model_validate(copy.deepcopy(LESSON))
    tl = timeline.build(lesson, tts.Silent(), say=quiet)
    slides = Slides(lesson, bdir)
    for fr in tl.frames:
        img = slides.render(fr, fr.start / tl.total)
        assert img.size == (W, H)


def test_title_slide_names_speakers_without_engine_or_voice(tmp_path):
    """Người học (đợt 47): "video bỏ những từ Kokoro af_heart ... trên video đi" — thẻ người nói ở slide mở đầu chỉ có tên
    và vai, không còn dòng bộ đọc / giọng ("Kokoro af_heart"); bộ đọc và giọng chỉ ghi trong lessons.json."""
    import inspect
    from lesson_video.slides import C, _hex
    lesson = sc.Lesson.model_validate(copy.deepcopy(LESSON))
    tl = timeline.build(lesson, tts.Silent(), say=quiet)
    assert list(inspect.signature(Slides).parameters) == ["lesson", "bdir"]
    im = Slides(lesson, mini_book(tmp_path)).render(next(f for f in tl.frames if f.speaker and f.scene == 0), 0)
    card, n = _hex(C["card"]), len(lesson.speakers)
    cw = min(420, (W - 120 - 30 * (n - 1)) // n)
    for i in range(n):   # dòng thứ ba của thẻ, dưới tên và vai (trước đây ghi bộ đọc và giọng): chỉ còn nền thẻ
        x = 60 + i * (cw + 30)
        assert all(im.getpixel((xx, yy)) == card for xx in range(x + 134, x + cw - 12, 2) for yy in range(468, 504, 2)), i


def test_title_slide_fits_many_speakers(tmp_path):
    """Đợt 51 (Unit 6 IELTS, bảy giọng ở U06-speaking-1): thẻ người nói hẹp thì tên không tràn sang thẻ sau — khe giữa
    hai thẻ chỉ có màu nền; tới 4 người nói bố cục cũ giữ nguyên (test trên)."""
    from lesson_video.slides import C, _hex
    data = copy.deepcopy(LESSON)
    for k, name in zip("cdefg", ["Mohammed", "Cinzia", "Gulay", "Ubaid", "Estate agent"]):
        data["speakers"][k] = {"name": name, "role": "speaker", "voice": "rms"}
    lesson = sc.Lesson.model_validate(data)
    tl = timeline.build(lesson, tts.Silent(), say=quiet)
    im = Slides(lesson, mini_book(tmp_path)).render(next(f for f in tl.frames if f.speaker and f.scene == 0), 0)
    n, bg, card = 7, _hex(C["bg"]), _hex(C["card"])
    cw = min(420, (W - 120 - 30 * (n - 1)) // n)
    assert cw < 240
    for i in range(n):
        x = 60 + i * (cw + 30)
        assert any(im.getpixel((xx, yy)) != card for xx in range(x + 10, x + cw - 10, 2) for yy in range(455, 480, 2)), i
        if i < n - 1:   # khe giữa thẻ i và thẻ i + 1
            assert all(im.getpixel((xx, yy)) == bg for xx in range(x + cw + 6, x + cw + 25, 2) for yy in range(370, 512, 3)), i


@pytest.mark.parametrize("name,role", [("Brian Sinclair", "financial adviser"), ("Recording", "Track 120")])
def test_title_slide_shrinks_a_long_name(tmp_path, name, role):
    """Đợt 54 (U09-exam-listening-1, bốn người nói, "Brian Sinclair"): tên và vai dài thu chữ cho vừa thẻ, không tràn qua
    viền; tên ngắn vẽ như cũ (cỡ 30). Đợt 56 (U11-speaking-2, "Recording"): cả tên chỉ một từ, không gãy dòng được."""
    from lesson_video.slides import C, _hex
    data = copy.deepcopy(LESSON)
    for k, who, job in (("c", "Mai", "student"), ("d", name, role)):
        data["speakers"][k] = {"name": who, "role": job, "voice": "rms"}
    lesson = sc.Lesson.model_validate(data)
    tl = timeline.build(lesson, tts.Silent(), say=quiet)
    im = Slides(lesson, mini_book(tmp_path)).render(next(f for f in tl.frames if f.speaker and f.scene == 0), 0)
    n, bg, card = 4, _hex(C["bg"]), _hex(C["card"])
    cw = min(420, (W - 120 - 30 * (n - 1)) // n)
    x = 60 + 3 * (cw + 30)
    assert cw >= 240 and any(im.getpixel((xx, yy)) != card for xx in range(x + 134, x + cw - 8) for yy in range(400, 436))
    assert all(im.getpixel((xx, yy)) == card for xx in range(x + cw - 10, x + cw - 3) for yy in range(385, 500))   # mép trong thẻ
    assert all(im.getpixel((xx, yy)) == bg for xx in range(x + cw + 4, W - 4, 2) for yy in range(370, 512, 3))     # ngoài thẻ


def test_speaker_badge_is_the_avatar_letter(tmp_path):
    """Đợt 52 (U07-speaking-2, năm người nói A–E đọc lại Tapescript): `badge` là chữ trong hình tròn của người nói —
    "Speaker A" có badge A vẽ như người tên Anna, không phải chữ S như mọi "Speaker …"; badge tối đa hai ký tự."""
    from PIL import Image, ImageDraw
    bdir = mini_book(tmp_path)

    def avatar(**sp):
        data = copy.deepcopy(LESSON)
        data["speakers"]["b"] = {"role": "speaker", "voice": "rms", "color": "#6A4C93", **sp}
        im = Image.new("RGB", (80, 80), "#FFFFFF")
        Slides(sc.Lesson.model_validate(data), bdir)._avatar(ImageDraw.Draw(im), 40, 40, 30, "b")
        return im.tobytes()
    assert avatar(name="Speaker A", badge="A") == avatar(name="Anna") != avatar(name="Speaker A")
    assert avatar(name="Speaker E", badge="e") == avatar(name="Emma")
    data = copy.deepcopy(LESSON)
    data["speakers"]["b"]["badge"] = "ABC"
    with pytest.raises((ValidationError, ValueError)):
        sc.Lesson.model_validate(data)


@pytest.mark.skipif(not shutil.which("ffmpeg"), reason="cần ffmpeg")
def test_build_writes_video_and_manifest(tmp_path):
    bdir = mini_book(tmp_path)
    path = bdir / "lessons" / "T-1.yaml"
    path.write_text(yaml.safe_dump(LESSON, allow_unicode=True), encoding="utf-8")
    assert cli.main(["build", str(path), "--engine", "silent"]) == 0
    assert cli.main(["build", str(path), "--engine", "silent"]) == 0   # chạy lại không nhân đôi mục
    data = json.loads((bdir / "lessons" / "lessons.json").read_text(encoding="utf-8"))
    assert [x["id"] for x in data["lessons"]] == ["T-1"]
    entry = data["lessons"][0]
    assert (entry["item"], entry["file"], entry["label"]) == ("U01", "lessons/T-1.mp4", "Speaking 1")
    assert [c["title"] for c in entry["chapters"]] == ["Intro", "Match", "Your turn"]
    mp4 = bdir / entry["file"]
    assert mp4.stat().st_size == entry["bytes"]
    if shutil.which("ffprobe"):
        assert abs(video.probe(mp4) - entry["duration"]) < 0.5


def test_check_reports_missing_activity(tmp_path):
    bdir = mini_book(tmp_path)
    data = copy.deepcopy(LESSON)
    data["activity"] = "U99-nothing"
    assert any("U99-nothing" in m for m in sc.check(sc.Lesson.model_validate(data), bdir))


def _flite():
    try:
        return tts.Flite()
    except tts.TTSError:
        return None


@pytest.mark.skipif(_flite() is None, reason="chưa cài Flite (libflite1)")
def test_flite_two_voices():
    eng = _flite()
    a, ra = eng.synth("Where are you from?", "slt")
    b, rb = eng.synth("Where are you from?", "rms")
    assert ra == rb == 16000
    assert len(a) > 0.5 * ra and abs(a.astype(int)).max() > 1000
    assert len(a) != len(b) or (a != b).any()                       # hai giọng khác nhau
    with pytest.raises(tts.TTSError):
        eng.synth("Hello", "nobody")


GENKI = ROOT / "books" / "Genki"
EU_A2 = ROOT / "books" / "book_english_unlimited_a2_elemetary"
OWS = ROOT / "books" / "book_oxford_word_skills_basic"


@pytest.mark.parametrize("bdir", [
    pytest.param(REAL, marks=pytest.mark.skipif(not (REAL / "lessons" / "lessons.json").exists(),
                                                reason="chưa có video bài giảng")),
    pytest.param(GENKI, marks=pytest.mark.skipif(not (GENKI / "lessons" / "lessons.json").exists() or not ja.available(),
                                                 reason="chưa có video N5 hoặc chưa cài misaki[ja]")),
    pytest.param(EU_A2, marks=pytest.mark.skipif(not (EU_A2 / "lessons" / "lessons.json").exists(),
                                                 reason="chưa có video Giai đoạn 0")),
    pytest.param(OWS, marks=pytest.mark.skipif(not (OWS / "lessons" / "lessons.json").exists(),
                                               reason="chưa có video Oxford Word Skills Basic")),
], ids=["ielts", "genki", "eu-a2", "ows"])
def test_committed_lessons_match_manifest(bdir):
    """Kịch bản đã commit hợp lệ, khớp lessons.json và file video có thật (hồi quy trên sách thật)."""
    data = json.loads((bdir / "lessons" / "lessons.json").read_text(encoding="utf-8"))
    by_id = {x["id"]: x for x in data["lessons"]}
    scripts = sorted((bdir / "lessons").glob("*.yaml"))
    assert len(scripts) == len(by_id) >= 2
    for path in scripts:
        lesson = sc.load(path)
        assert sc.check(lesson, bdir) == []
        entry = by_id[lesson.id]
        assert entry["activity"] == lesson.activity and entry["source"] == f"lessons/{path.name}"
        assert [c["title"] for c in entry["chapters"]] == [c for _, c in lesson.chapters()]
        assert (bdir / entry["file"]).stat().st_size == entry["bytes"]
        label = {"kokoro": "Kokoro", "flite": "Flite"}[entry["engine"]]
        assert len(entry["voices"]) == len(lesson.speakers) and all(label in v for v in entry["voices"])
        for sp in lesson.speakers.values():   # kịch bản khai giọng cho bộ đọc đã dùng
            sp.voice_for(entry["engine"])


def test_prune_drops_videos_without_script(tmp_path):
    lessons = tmp_path / "book" / "lessons"
    lessons.mkdir(parents=True)
    for name in ("keep.yaml", "keep.mp4", "old.mp4"):
        (lessons / name).write_text("x", encoding="utf-8")
    rows = [{"id": i, "activity": "U01-a", "source": f"lessons/{i}.yaml", "file": f"lessons/{i}.mp4"} for i in ("keep", "old")]
    (lessons / "lessons.json").write_text(json.dumps({"schema": "lessons/1", "lessons": rows}), encoding="utf-8")
    assert video.prune_manifest(lessons) == ["old"]
    assert [x["id"] for x in json.loads((lessons / "lessons.json").read_text())["lessons"]] == ["keep"]
    assert (lessons / "keep.mp4").exists() and not (lessons / "old.mp4").exists()
    assert video.prune_manifest(lessons) == []                         # chạy lại không đổi gì


def test_voice_per_engine():
    data = copy.deepcopy(LESSON)
    data["speakers"]["a"]["voice"] = {"kokoro": "bf_emma", "flite": "slt"}
    lesson = sc.Lesson.model_validate(data)
    sp = lesson.speakers["a"]
    assert (sp.voice_for("kokoro"), sp.voice_for("flite"), sp.voice_for("silent")) == ("bf_emma", "slt", "bf_emma")
    assert lesson.speakers["b"].voice_for("kokoro") == "rms"           # một giọng chung cho mọi bộ đọc
    data["speakers"]["a"]["voice"] = {"kokoro": "bf_emma"}
    lesson = sc.Lesson.model_validate(data)

    class OnlyFlite(tts.Silent):
        name, tag = "flite", "x"
    with pytest.raises(tts.TTSError, match="chưa khai báo giọng cho bộ đọc flite"):
        timeline.build(lesson, OnlyFlite(), say=quiet)                 # báo lỗi trước khi đọc câu nào


class Counting(tts.Silent):
    name, tag = "count", "count:1"

    def __init__(self):
        self.calls = 0

    def synth(self, text, voice):
        self.calls += 1
        return super().synth(text, voice)


def test_cache_only_reads_changed_lines(tmp_path):
    lesson = sc.Lesson.model_validate(copy.deepcopy(LESSON))
    n = len({(sp.voice, ln.spoken) for s in lesson.scenes for ln in s.lines if ln.speaker
             for sp in [lesson.speakers[ln.speaker]]})
    eng = Counting()
    first = timeline.build(lesson, eng, say=quiet, cache_dir=tmp_path)
    assert eng.calls == n
    eng2 = Counting()
    again = timeline.build(lesson, eng2, say=quiet, cache_dir=tmp_path)
    assert eng2.calls == 0 and (again.audio == first.audio).all()
    data = copy.deepcopy(LESSON)
    data["scenes"][0]["lines"][0]["a"] = "Hello again."
    eng3 = Counting()
    timeline.build(sc.Lesson.model_validate(data), eng3, say=quiet, cache_dir=tmp_path)
    assert eng3.calls == 1


def test_kokoro_needs_model(tmp_path, monkeypatch):
    monkeypatch.setattr(tts, "KOKORO_HOME", tmp_path / "none")
    monkeypatch.delenv("KOKORO_MODEL", raising=False)
    monkeypatch.delenv("KOKORO_VOICES", raising=False)
    assert tts.kokoro_files() == (None, None)
    with pytest.raises(tts.TTSError, match="model_quantized.onnx"):
        tts.get("kokoro")
    if _flite() is not None:
        assert tts.get("auto").name == "flite"


def test_load_voices_from_folder_and_npz(tmp_path):
    import numpy as np
    vdir = tmp_path / "voices"
    vdir.mkdir()
    np.zeros((510, 256), np.float32).tofile(vdir / "bf_emma.bin")
    np.ones((510, 256), np.float32).tofile(vdir / "am_michael.bin")
    got = tts.load_voices(vdir)
    assert sorted(got) == ["am_michael", "bf_emma"] and got["bf_emma"].shape == (510, 1, 256)
    np.savez(tmp_path / "v.npz", **got)
    assert sorted(tts.load_voices(tmp_path / "v.npz")) == ["am_michael", "bf_emma"]
    (vdir / "broken.bin").write_bytes(b"abc")
    with pytest.raises(tts.TTSError):
        tts.load_voices(vdir)


def _has_kokoro() -> bool:
    try:
        import kokoro_onnx  # noqa: F401
    except ImportError:
        return False
    return all(tts.kokoro_files())


def test_prefill_reads_what_the_build_will_read(tmp_path):
    """Đợt 53: `build --jobs 4` đọc trước lời bằng nhiều tiến trình một luồng. Danh sách câu phải đúng những câu bản dựng sẽ
    đọc (câu trùng một lần, đúng thứ tự), ghi cùng khóa bộ nhớ, nên dựng sau đó không phải đọc lại câu nào."""
    from lesson_video import prefill

    class Fake(tts.Silent):
        name, tag = "kokoro", "fake:1"

        def __init__(self):
            self.calls = []

        def synth(self, text, voice, speed=None):
            self.calls.append((voice, text, speed))
            return super().synth(text, voice, speed)
    data = copy.deepcopy(LESSON)
    data["speakers"]["b"]["speed"] = 0.8
    lesson = sc.Lesson.model_validate(data)
    todo = prefill.missing([(lesson, None), (lesson, None)], "kokoro", "fake:1", tmp_path)
    assert todo == [("slt", "Hello.", None), ("rms", "Hi!", 0.8), ("slt", "Match.", None), ("rms", "One is b.", 0.8),
                    ("rms", "Two is a.", 0.8), ("rms", "Where are you from?", 0.8), ("slt", "From Hue.", None),
                    ("slt", "Where are you from?", None)]
    reader = Fake()
    assert prefill.store(reader, tmp_path, todo[0]) > 0
    assert prefill.missing([(lesson, None)], "kokoro", "fake:1", tmp_path) == todo[1:]      # chạy lại: chỉ đọc câu còn thiếu
    for t in todo[1:]:
        prefill.store(reader, tmp_path, t)
    assert reader.calls == todo and not list(tmp_path.rglob(".*.npz"))                      # không để lại file tạm
    builder = Fake()
    timeline.build(lesson, builder, say=quiet, cache_dir=tmp_path)
    assert builder.calls == []
    assert prefill.run([(lesson, None)], builder, tmp_path, jobs=4, say=quiet) == 0         # đủ rồi: không mở tiến trình nào


@pytest.mark.skipif(not _has_kokoro(), reason="chưa có model Kokoro (xem agents/README.md)")
def test_kokoro_reads_english_voices():
    eng = tts.Kokoro(*tts.kokoro_files())
    a, rate = eng.synth("Where are you from?", "bf_emma")
    assert rate == 24000 and len(a) > 0.5 * rate and abs(a.astype(int)).max() > 1000
    with pytest.raises(tts.TTSError):
        eng.check("zf_xiaobei")      # không phải giọng tiếng Anh, hoặc không có


WRITING = {
    "id": "W-1", "activity": "U01-speaking-vocab", "title": "Unit 1", "subtitle": "Writing 1", "tag": "UNIT 1",
    "speakers": {"a": {"name": "Ann", "role": "teacher", "voice": "slt"},
                 "b": {"name": "Ben", "role": "student", "voice": "rms"}},
    "scenes": [
        {"kind": "order", "chapter": "Order",
         "items": [{"k": "a", "text": "Note down ideas.", "pos": 2}, {"k": "b", "text": "Check.", "pos": 3},
                   {"k": "c", "text": "Read the question.", "pos": 1}],
         "lines": [{"a": "Put them in order."}, {"wait": 2}, {"b": "First, c.", "focus": 2, "reveal": "c"},
                   {"a": "Then a and b.", "reveal": ["a", "b"]}]},
        {"kind": "timing", "chapter": "Time",
         "items": [{"label": "Plan", "minutes": 6, "vi": "Lập dàn ý"}, {"label": "Write", "minutes": 11},
                   {"label": "Check", "minutes": 3}],
         "lines": [{"a": "Six minutes to plan.", "focus": 0, "reveal": 0}, {"a": "Eleven to write.", "focus": 1, "reveal": 1}]},
        {"kind": "letter", "chapter": "Letter",
         "items": [{"text": "Dear Sir/Madam,", "say": "Dear Sir or Madam,", "note": "Opening", "body": False},
                   {"text": "I am writing to ask about your course.", "note": "Reason"},
                   {"text": "Yours faithfully,\nMai Tran", "body": False}],
         "lines": [{"read": "a", "focus": 0}, {"read": "b", "focus": 1}, {"read": "a", "focus": 2}]},
    ],
}


def test_writing_kinds_validate_and_render(tmp_path):
    lesson = sc.Lesson.model_validate(copy.deepcopy(WRITING))
    letter = lesson.scenes[2]
    assert [(ln.speaker, ln.text) for ln in letter.lines] == [
        ("a", "Dear Sir/Madam,"), ("b", "I am writing to ask about your course."), ("a", "Yours faithfully,\nMai Tran")]
    assert letter.lines[0].spoken == "Dear Sir or Madam,"            # `say` của đoạn thư dùng khi đọc
    assert lesson.scenes[0].reveal_keys() == {"a", "b", "c"}
    tl = timeline.build(lesson, tts.Silent(), say=quiet)
    order = [f for f in tl.frames if f.scene == 0]
    assert sorted(order[-1].revealed) == ["a", "b", "c"]
    slides = Slides(lesson, mini_book(tmp_path))
    for fr in tl.frames:
        assert slides.render(fr, fr.start / tl.total).size == (W, H)


@pytest.mark.parametrize("patch", [
    lambda d: d["scenes"][0]["items"][1].update(pos=2),                              # pos trùng
    lambda d: d["scenes"][1]["lines"].append({"read": "a", "focus": 0}),             # read ngoài cảnh letter
    lambda d: d["scenes"][2]["lines"].append({"read": "a"}),                         # read thiếu focus
    lambda d: d["scenes"][2]["lines"].append({"read": "zed", "focus": 1}),           # người đọc lạ
    lambda d: d["scenes"][2]["lines"].append({"wait": 3}),                           # letter không có đếm ngược
    lambda d: d["scenes"][1]["items"][0].pop("minutes"),                             # timing thiếu số phút
])
def test_bad_writing_scripts_are_rejected(patch):
    data = copy.deepcopy(WRITING)
    patch(data)
    with pytest.raises((ValidationError, ValueError)):
        sc.Lesson.model_validate(data)


def test_blanks_and_unlabelled_order(tmp_path):
    data = copy.deepcopy(WRITING)
    data["scenes"] = [
        {"kind": "blanks", "chapter": "Dictation",
         "items": [{"n": i, "answer": w, "tip": "t"} for i, w in enumerate(["father", "mother", "son"], 1)],
         "lines": [{"a": "Number one: father.", "focus": 0}, {"wait": 2}, {"b": "One: father.", "reveal": 1},
                   {"b": "Two and three.", "focus": 2, "reveal": [2, 3]}]},
        {"kind": "order", "items": [{"k": "birth", "label": "", "text": "birth", "pos": 1},
                                    {"k": "death", "label": "", "text": "death", "pos": 2}],
         "lines": [{"a": "Birth, then death.", "focus": 0, "reveal": ["birth", "death"]}]},
    ]
    lesson = sc.Lesson.model_validate(data)
    assert lesson.scenes[0].reveal_keys() == {"1", "2", "3"}
    tl = timeline.build(lesson, tts.Silent(), say=quiet)
    assert sorted(tl.frames[-2].revealed) == ["1", "2", "3"]
    slides = Slides(lesson, mini_book(tmp_path))
    for fr in tl.frames:
        assert slides.render(fr, fr.start / tl.total).size == (W, H)
    data["scenes"][0]["lines"].append({"a": "x", "reveal": 9})
    with pytest.raises((ValidationError, ValueError)):
        sc.Lesson.model_validate(data)


EXAM = {
    "id": "E-1", "activity": "U01-speaking-vocab", "title": "Unit 1", "subtitle": "Exam practice", "tag": "UNIT 1",
    "speakers": WRITING["speakers"],
    "scenes": [
        {"kind": "blanks", "chapter": "Listen", "roles": {"a": "receptionist", "b": "guest"},
         "items": [{"n": 1, "q": "Name of guest: Charles ___", "answer": "Hunt", "tip": "H-U-N-T"},
                   {"n": 2, "q": "One of my uncles has got ten ___.", "answer": "children", "hint": "child"}],
         "lines": [{"a": "Good evening."}, {"b": "That's Charles Hunt."}, {"wait": 2}]},
        {"kind": "blanks", "chapter": "Answers",
         "items": [{"n": 1, "q": "Name of guest: Charles ___", "answer": "Hunt", "tip": "H-U-N-T"}],
         "lines": [{"b": "Hunt.", "focus": 0, "reveal": 1}]},
        {"kind": "mcq", "chapter": "Choose",
         "items": [{"n": 5, "q": "Why is the guest travelling?", "options": ["on holiday", "on business"], "answer": "b"},
                   {"n": "A", "q": "Which subject?", "keys": [1, 2, 3], "options": ["x", "y", "z"], "answer": 3}],
         "lines": [{"a": "Number five?", "focus": 0}, {"b": "On business.", "reveal": 5}, {"b": "Three.", "focus": 1, "reveal": "A"}]},
    ],
}


def test_exam_kinds_validate_and_render(tmp_path):
    lesson = sc.Lesson.model_validate(copy.deepcopy(EXAM))
    assert lesson.scenes[0].roles == {"a": "receptionist", "b": "guest"}
    assert lesson.scenes[2].reveal_keys() == {"5", "A"}
    assert sc.mcq_keys(lesson.scenes[2].items[1]) == ["1", "2", "3"]
    tl = timeline.build(lesson, tts.Silent(), say=quiet)
    assert sorted(tl.frames[-1].revealed) == ["5", "A"]
    slides = Slides(lesson, mini_book(tmp_path))
    for fr in tl.frames:
        assert slides.render(fr, fr.start / tl.total).size == (W, H)


@pytest.mark.parametrize("patch", [
    lambda d: d["scenes"][2]["items"][0].update(answer="c"),                         # đáp án ngoài a, b
    lambda d: d["scenes"][2]["items"][1].update(answer="c"),                         # đáp án ngoài keys
    lambda d: d["scenes"][2]["items"][1].update(keys=[1, 2]),                        # thiếu nhãn
    lambda d: d["scenes"][2]["items"][0].pop("options"),                             # mcq thiếu phương án
    lambda d: d["scenes"][0].update(roles={"zed": "guest"}),                         # vai cho người lạ
    lambda d: d["scenes"][1]["lines"].append({"b": "x", "reveal": 2}),               # mở ô không có
])
def test_bad_exam_scripts_are_rejected(patch):
    data = copy.deepcopy(EXAM)
    patch(data)
    with pytest.raises((ValidationError, ValueError)):
        sc.Lesson.model_validate(data)


def test_coverage_lists_parts_with_and_without_video(tmp_path):
    from lesson_video import coverage
    bdir = mini_book(tmp_path)
    book = json.loads((bdir / "book.json").read_text(encoding="utf-8"))
    book["sections"][0]["items"][0]["activities"].append({"id": "U01-writing", "title": "Unit 1 · Writing", "printedPages": [17, 18]})
    book["sections"][0]["items"].append({"id": "U02", "activities": [{"id": "U02-reading"}]})
    (bdir / "book.json").write_text(json.dumps(book), encoding="utf-8")
    entry = {"id": "T-1", "activity": "U01-speaking-vocab", "label": "Speaking 1", "duration": 75.4, "chapters": [{"t": 0, "title": "a"}]}
    video.write_manifest(bdir / "lessons", entry)
    (bdir / "lessons" / "W-1.yaml").write_text("id: W-1\nactivity: U01-writing\n", encoding="utf-8")
    units = coverage.coverage(bdir, ["U01"])
    assert [u["item"] for u in units] == ["U01"]
    parts = units[0]["parts"]
    assert [p["activity"] for p in parts] == ["U01-speaking-vocab", "U01-writing"]
    assert [v["id"] for v in parts[0]["videos"]] == ["T-1"] and parts[1]["drafts"] == ["W-1"]
    md = coverage.to_markdown(units)
    assert "1/2 phần có video, 1 video, 1:15" in md and "kịch bản chưa dựng: W-1" in md and "sách tr. 17–18" in md
    assert len(coverage.coverage(bdir)) == 2
    assert cli.main(["coverage", str(bdir), "--unit", "U02"]) == 0


@pytest.mark.skipif(not (REAL / "lessons" / "lessons.json").exists(), reason="chưa có video bài giảng")
def test_unit1_5_video_coverage():
    """Unit 1–5: mọi phần có trang trong Course Book đều có video; phiên ôn unit thì không (docs/agent-hoc-tap/06)."""
    from lesson_video import coverage
    for unit in coverage.coverage(REAL, ["U01", "U02", "U03", "U04", "U05"]):
        have = {p["activity"].split("-", 1)[1]: [v["id"] for v in p["videos"]] for p in unit["parts"]}
        assert not have["unit-review"], unit["item"]
        for part in ("speaking-vocab", "listening", "reading", "writing", "consolidation", "exam-practice"):
            assert have[part], f"{unit['item']} {part}"


@pytest.mark.skipif(not (REAL / "lessons" / "lessons.json").exists(), reason="chưa có video bài giảng")
def test_your_turn_has_no_countdown_and_units_have_speaking_practice():
    """Người học yêu cầu: "Đến lượt bạn" không bắt chờ đếm ngược — Emma nhắc tạm dừng video rồi đọc hết câu hỏi (Unit 2:
    đợt 24, Unit 3: đợt 25); Unit 1–3 mỗi unit có 4 video luyện nói thêm, không có khoảng lặng chờ nào
    (docs/agent-hoc-tap/06 mục 9)."""
    for path in sorted((REAL / "lessons").glob("U0[23]-*.yaml")):
        for scene in sc.load(path).scenes:
            if scene.kind == "practice":
                assert scene.self_paced, f"{path.name}: {scene.heading}"
    built = {x["id"]: x for x in json.loads((REAL / "lessons" / "lessons.json").read_text(encoding="utf-8"))["lessons"]}
    for unit in ("U01", "U02", "U03"):
        for vid in [f"{unit}-speaking-practice"] + [f"{unit}-speaking-practice-{k}" for k in (2, 3, 4)]:
            lesson = sc.load(REAL / "lessons" / f"{vid}.yaml")
            assert built[vid]["activity"] == lesson.activity == f"{unit}-speaking-vocab"
            assert not any(ln.wait or ln.echo for s in lesson.scenes for ln in s.lines), vid


@pytest.mark.skipif(not (REAL / "lessons" / "lessons.json").exists() or not (EU_A2 / "lessons" / "lessons.json").exists(),
                    reason="chưa có video bài giảng")
def test_unit4_videos_use_book_pictures_without_countdown():
    """Người học yêu cầu (đợt 31): làm unit tiếp theo của IELTS Target 5.0 và Giai đoạn 0 (English Unlimited A2) giống sách
    Oxford Word Skills Basic — mỗi video có hình cắt từ trang sách và khung đỏ chỉ chỗ đang giảng (cảnh có `image`, mục có
    `box`), không đếm ngược (không `wait` / `echo`) — docs/agent-hoc-tap/06 mục 8, 08 mục 6."""
    ielts = [p for p in sorted((REAL / "lessons").glob("U04-*.yaml")) if "speaking-practice" not in p.stem]
    a2 = sorted((EU_A2 / "lessons").glob("U04-*.yaml"))
    assert len(ielts) == 11 and [p.stem for p in a2] == ["U04-explore", "U04-lesson-1", "U04-lesson-2", "U04-target"]
    for path in ielts + a2:
        lesson = sc.load(path)
        assert any(it.get("box") for s in lesson.scenes if s.image for it in s.items), path.name
        assert not any(ln.wait or ln.echo for s in lesson.scenes for ln in s.lines), path.name
        assert all(s.self_paced for s in lesson.scenes if s.kind == "practice"), path.name


@pytest.mark.skipif(not (REAL / "lessons" / "lessons.json").exists(), reason="chưa có video bài giảng")
def test_ielts_unit5_videos_book_pictures_and_answers_after():
    """Người học yêu cầu (đợt 35): "ielts làm tiếp unit 5". 11 video cho sáu phần có trang trong Course Book (như Unit 4), mọi
    video có hình trong sách với khung đỏ, không đếm ngược; theo khuôn đáp án hiện sau của Giai đoạn 0 (đợt 32–34): làm trước,
    nghe / đọc xong mới hiện tất cả đáp án một lần rồi đọc lại; phát đủ ba file nghe có trong bộ (Track 52–54); video từ
    5 phút — docs/agent-hoc-tap/06 mục 3b, 8.1."""
    built = {x["id"]: x for x in json.loads((REAL / "lessons" / "lessons.json").read_text(encoding="utf-8"))["lessons"]}
    paths = sorted((REAL / "lessons").glob("U05-*.yaml"))
    assert [p.stem for p in paths] == ["U05-consolidation", "U05-exam-listening", "U05-exam-reading", "U05-listening-1",
                                       "U05-listening-2", "U05-reading-1", "U05-reading-2", "U05-speaking-1", "U05-speaking-2",
                                       "U05-writing-1", "U05-writing-2"]
    tracks = set()
    for path in paths:
        lesson = sc.load(path)
        assert any(it.get("box") for s in lesson.scenes if s.image for it in s.items), lesson.id
        assert not any(ln.wait or ln.echo for s in lesson.scenes for ln in s.lines), lesson.id
        assert all(s.self_paced for s in lesson.scenes if s.kind == "practice"), lesson.id
        assert built[lesson.id]["duration"] >= 5 * 60, lesson.id
        _check_answers_after(lesson)
        tracks |= {ln.track for s in lesson.scenes for ln in s.lines if ln.track}
    assert tracks == {"U05-L1B", "U05-L1C", "U05-L2A"}


U06_VIDEOS = ["U06-consolidation", "U06-exam-listening-1", "U06-exam-listening-2", "U06-listening-1", "U06-listening-2",
              "U06-reading-1", "U06-reading-2", "U06-speaking-1", "U06-speaking-2", "U06-writing-1", "U06-writing-2"]


@pytest.mark.skipif(not (REAL / "lessons" / "lessons.json").exists(), reason="chưa có video bài giảng")
def test_ielts_unit6_videos_book_pictures_and_answers_after():
    """Người học (đợt 51): "tiếp tục video cho ielts 5 book unit tiếp theo, xong rồi push main luôn". Unit 6 · Place theo
    khuôn Unit 5: 11 video cho sáu phần có trang, hình trong sách có khung đỏ ở mọi video, đáp án hiện sau, không đếm ngược,
    khoảng lặng dưới 3 giây; phát đủ sáu file nghe có trong bộ (Track 61–66), mọi dòng `track` có phụ đề; không câu nào dài
    quá khung lời (bị cắt "…" — đợt 51 thêm cảnh báo ở lệnh check); video từ 5 phút — docs/agent-hoc-tap/06 mục 3c, 8.2."""
    from lesson_video.slides import caption_cut
    built = {x["id"]: x for x in json.loads((REAL / "lessons" / "lessons.json").read_text(encoding="utf-8"))["lessons"]}
    paths = sorted((REAL / "lessons").glob("U06-*.yaml"))
    stems = [p.stem for p in paths]
    assert stems == U06_VIDEOS
    tracks = set()
    for path in paths:
        lesson = sc.load(path)
        assert any(it.get("box") for s in lesson.scenes if s.image for it in s.items), lesson.id
        assert not any(ln.wait or ln.echo for s in lesson.scenes for ln in s.lines), lesson.id
        assert all(s.self_paced for s in lesson.scenes if s.kind == "practice"), lesson.id
        assert all((ln.pause or 0) + lesson.gap + lesson.scene_gap < 3.0 for s in lesson.scenes for ln in s.lines), lesson.id
        assert built[lesson.id]["duration"] >= 5 * 60, lesson.id
        _check_answers_after(lesson)
        for s in lesson.scenes:
            for ln in s.lines:
                assert not ln.track or ln.sub, (lesson.id, ln.track)
                for t in [ln.text] if ln.speaker else [t for _, t in ln.sub]:
                    assert not caption_cut(t, ln.vi), (lesson.id, t[:50])
        tracks |= {ln.track for s in lesson.scenes for ln in s.lines if ln.track}
    assert tracks == {"U06-L1A", "U06-L1B", "U06-L1C", "U06-L1D", "U06-L2A", "U06-L3A"}


def _long_silences(files: dict[str, Path], workers: int = 4) -> dict[str, list]:
    """Video còn khoảng lặng từ 3 giây (đo bằng ffmpeg), đo nhiều video cùng lúc: 80 video nghe – viết 10 phút đo lần lượt
    mất hơn 5 phút (đợt 53). Máy không có ffmpeg thì bỏ qua."""
    from concurrent.futures import ThreadPoolExecutor
    from lesson_video import transcribe
    if not shutil.which("ffmpeg"):
        return {}
    with ThreadPoolExecutor(min(workers, os.cpu_count() or 1)) as pool:
        found = pool.map(lambda f: transcribe.silences(f, noise="-45dB", dur=3.0), files.values())
        return {vid: gaps for vid, gaps in zip(files, found) if gaps}


U07_VIDEOS = ["U07-consolidation", "U07-exam-reading-1", "U07-exam-reading-2", "U07-listening-1", "U07-listening-2",
              "U07-reading-1", "U07-reading-2", "U07-speaking-1", "U07-speaking-2", "U07-writing-1", "U07-writing-2"]


@pytest.mark.skipif(not (REAL / "lessons" / "lessons.json").exists(), reason="chưa có video bài giảng")
def test_ielts_unit7_videos_book_pictures_and_answers_after():
    """Người học (đợt 52): "tiếp tục xong rồi push luôn" — Unit 7 · Movement theo khuôn Unit 6: 11 video, hình trong sách có
    khung đỏ ở mọi video, đáp án hiện sau, không đếm ngược, khoảng lặng dưới 3 giây, không câu nào bị cắt "…"; phát đủ bốn
    file nghe có trong bộ (Track 76–79), mọi dòng `track` có phụ đề; năm người nói A–E đọc lại Tapescript Track 74–75 (không
    có file nghe) mang chữ A–E trong hình tròn (`badge`); không câu nào còn ⚠ ở lệnh phonemes (chữ cái A đọc như mạo từ,
    use, Ho Chi Minh …); video từ 5 phút — docs/agent-hoc-tap/06 mục 3d, 8.3."""
    stems, tracks = _check_ielts_unit_videos("U07")
    assert stems == U07_VIDEOS
    assert tracks == {"U07-L1C", "U07-L1D", "U07-L3A", "U07-L3C"}
    speakers = sc.load(REAL / "lessons" / "U07-speaking-2.yaml").speakers
    assert [(speakers[k].name, speakers[k].badge) for k in ("sa", "sb", "sc", "sd", "se")] == \
        [(f"Speaker {c}", c) for c in "ABCDE"]


def _check_ielts_unit_videos(unit: str) -> tuple[list[str], set[str]]:
    """Luật chung cho mọi video sách của một unit IELTS Target 5.0 từ Unit 7 (đợt 52–60): hình trong sách có khung đỏ, đáp án
    hiện sau, không đếm ngược, khoảng lặng dưới 3 giây, từ 5 phút, giọng Kokoro, bài nghe có phụ đề, không câu nào bị cắt "…",
    không ký tự thiếu phông, không ⚠ cách đọc. Trả về danh sách video và các file nghe đã phát."""
    from lesson_video.slides import caption_cut, scene_missing_glyphs
    try:
        from lesson_video import phonemes as ph
        g2p = ph.tokenizer()
    except ImportError:   # chưa cài kokoro-onnx: bỏ phần soát cách đọc
        g2p = None
    built = {x["id"]: x for x in json.loads((REAL / "lessons" / "lessons.json").read_text(encoding="utf-8"))["lessons"]}
    paths = sorted((REAL / "lessons").glob(f"{unit}-*.yaml"))
    tracks = set()
    for path in paths:
        lesson = sc.load(path)
        assert any(it.get("box") for s in lesson.scenes if s.image for it in s.items), lesson.id
        assert not any(ln.wait or ln.echo for s in lesson.scenes for ln in s.lines), lesson.id
        assert all(s.self_paced for s in lesson.scenes if s.kind == "practice"), lesson.id
        assert all((ln.pause or 0) + lesson.gap + lesson.scene_gap < 3.0 for s in lesson.scenes for ln in s.lines), lesson.id
        assert built[lesson.id]["duration"] >= 5 * 60, lesson.id
        assert built[lesson.id]["engine"] == "kokoro", lesson.id
        _check_answers_after(lesson)
        for s in lesson.scenes:
            assert not scene_missing_glyphs(s), (lesson.id, s.heading, scene_missing_glyphs(s))
            assert not s.unopened_answers(), (lesson.id, s.heading, s.unopened_answers())
            for ln in s.lines:
                assert not ln.track or ln.sub, (lesson.id, ln.track)
                for t in [ln.text] if ln.speaker else [t for _, t in ln.sub]:
                    assert not caption_cut(t, ln.vi), (lesson.id, t[:50])
        if g2p:
            assert not [r.text for r in ph.review(lesson, g2p) if r.warnings], lesson.id
        tracks |= {ln.track for s in lesson.scenes for ln in s.lines if ln.track}
    return [p.stem for p in paths], tracks


U08_VIDEOS = ["U08-consolidation", "U08-exam-writing-1", "U08-exam-writing-2", "U08-listening-1", "U08-listening-2",
              "U08-reading-1", "U08-reading-2", "U08-speaking-1", "U08-speaking-2", "U08-writing-1", "U08-writing-2"]


@pytest.mark.skipif(not (REAL / "lessons" / "lessons.json").exists(), reason="chưa có video bài giảng")
def test_ielts_unit8_videos_book_pictures_and_answers_after():
    """Người học (đợt 53): "tiếp tục unit 8" — Unit 8 · Time theo khuôn Unit 7. Exam practice của unit này chỉ có phần Viết nên
    hai video cuối là U08-exam-writing-1 (đề, ý) và -2 (viết thư). Phát đủ ba file nghe có trong bộ (Track 84–86); Track 82
    và 87 không có file nghe: giám khảo và bốn học viên đọc lại đúng Tapescript, hình tròn ghi Ex, 1–4 (`badge`) —
    docs/agent-hoc-tap/06 mục 3e, 8.4."""
    stems, tracks = _check_ielts_unit_videos("U08")
    assert _long_silences({v: REAL / "lessons" / f"{v}.mp4" for v in stems}) == {}
    assert stems == U08_VIDEOS
    assert tracks == {"U08-L1C", "U08-L2A", "U08-L2pro"}
    for vid in ("U08-speaking-2", "U08-consolidation"):
        speakers = sc.load(REAL / "lessons" / f"{vid}.yaml").speakers
        assert [speakers[k].badge for k in ("ex", "s1", "s2", "s3", "s4")] == ["Ex", "1", "2", "3", "4"], vid


U09_VIDEOS = ["U09-consolidation", "U09-exam-listening-1", "U09-exam-listening-2", "U09-listening-1", "U09-listening-2",
              "U09-listening-3", "U09-reading-1", "U09-reading-2", "U09-speaking-1", "U09-speaking-2", "U09-writing-1",
              "U09-writing-2"]


@pytest.mark.skipif(not (REAL / "lessons" / "lessons.json").exists(), reason="chưa có video bài giảng")
def test_ielts_unit9_videos_book_pictures_and_answers_after():
    """Người học (đợt 54): "tiếp tục unit 9, xong tới đâu push main tới đó" — Unit 9 · Money theo khuôn Unit 8. Listening 2 chia
    hai video theo hai bài nghe (2A: Track 95, 2B: Track 96) vì gộp lại dài hơn 16 phút. Phát đủ năm file nghe có trong bộ
    (Track 92–96); Track 90, 91, 97–99 không có file nên các giọng đọc lại Tapescript — docs/agent-hoc-tap/06 mục 3f, 8.5."""
    stems, tracks = _check_ielts_unit_videos("U09")
    assert _long_silences({v: REAL / "lessons" / f"{v}.mp4" for v in stems}) == {}
    assert stems == U09_VIDEOS
    assert tracks == {"U09-L1B", "U09-L1C", "U09-L1E", "U09-L2A", "U09-L2B"}
    speakers = sc.load(REAL / "lessons" / "U09-consolidation.yaml").speakers
    assert [speakers[k].badge for k in ("m1", "w1", "m2", "w2", "m3")] == ["M1", "W1", "M2", "W2", "M3"]


U10_VIDEOS = ["U10-consolidation", "U10-exam-reading-1", "U10-exam-reading-2", "U10-listening-1", "U10-listening-2",
              "U10-listening-3", "U10-reading-1", "U10-reading-2", "U10-speaking-1", "U10-speaking-2", "U10-speaking-3",
              "U10-writing-1", "U10-writing-2"]


@pytest.mark.skipif(not (REAL / "lessons" / "lessons.json").exists(), reason="chưa có video bài giảng")
def test_ielts_unit10_videos_book_pictures_and_answers_after():
    """Người học (đợt 55): "tiếp tục" sau Unit 9 — Unit 10 · Feelings theo khuôn Unit 9, đưa lên main từng phần. Phát đủ năm
    file nghe có trong bộ (Track 106–110); Track 101–104 và 111–114 không có file nên các giọng đọc lại Tapescript. Exam
    practice của unit này là phần Đọc — docs/agent-hoc-tap/06 mục 3g, 8.6."""
    stems, tracks = _check_ielts_unit_videos("U10")
    assert _long_silences({v: REAL / "lessons" / f"{v}.mp4" for v in stems}) == {}
    assert stems == U10_VIDEOS
    assert tracks == {"U10-L1B", "U10-L1D", "U10-L2A", "U10-L3A", "U10-L3B"}
    speakers = sc.load(REAL / "lessons" / "U10-speaking-2.yaml").speakers
    assert [speakers[k].badge for k in ("ex", "s1", "s2")] == ["Ex", "1", "2"]


U11_VIDEOS = ["U11-consolidation-1", "U11-consolidation-2", "U11-exam-writing-1", "U11-exam-writing-2", "U11-listening-1",
              "U11-listening-2", "U11-reading-1", "U11-reading-2", "U11-speaking-1", "U11-speaking-2", "U11-speaking-3",
              "U11-writing-1", "U11-writing-2"]


@pytest.mark.skipif(not (REAL / "lessons" / "lessons.json").exists(), reason="chưa có video bài giảng")
def test_ielts_unit11_videos_book_pictures_and_answers_after():
    """Người học (đợt 56): "Làm Unit 11" — Unit 11 · Health theo khuôn Unit 10, đưa lên main từng phần. Phát đủ hai file nghe
    có trong bộ (Track 121, 122); Track 120, 123, 124 không có file nên các giọng đọc lại Tapescript. Exam practice của unit
    này là phần Viết — docs/agent-hoc-tap/06 mục 3h, 8.7."""
    stems, tracks = _check_ielts_unit_videos("U11")
    assert _long_silences({v: REAL / "lessons" / f"{v}.mp4" for v in stems}) == {}
    assert stems == U11_VIDEOS
    assert tracks == {"U11-L1B", "U11-L2A"}
    ads = [s.image for s in sc.load(REAL / "lessons" / "U11-reading-2.yaml").scenes if s.image and s.image.page == 144 and s.image.rotate]
    assert ads and all(im.rotate == 3 for im in ads)   # quảng cáo FEELGOOD in nghiêng 3 độ
    speakers = sc.load(REAL / "lessons" / "U11-consolidation-1.yaml").speakers
    assert [speakers[k].badge for k in ("ex", "s1")] == ["Ex", "S"]


U12_VIDEOS = ["U12-consolidation-1", "U12-consolidation-2", "U12-exam-listening-1", "U12-exam-listening-2",
              "U12-exam-listening-3", "U12-listening-1", "U12-listening-2", "U12-listening-3", "U12-listening-4",
              "U12-reading-1", "U12-reading-2", "U12-reading-3", "U12-speaking-1", "U12-speaking-2", "U12-speaking-3",
              "U12-writing-1", "U12-writing-2", "U12-writing-3"]


def _subs_longer_than_audio(stems) -> list[str]:
    """Dòng phụ đề có chữ mà đoạn băng phát lại dừng trước khi đọc tới (đợt 57: ba dòng gộp hai câu, video chỉ phát lại câu đầu):
    so số từ của dòng với số từ nghe được trong khoảng giờ đó, theo bản chép lời tự động ở `work/transcripts/`."""
    words, out = {}, []
    for vid in stems:
        for i, scene in enumerate(sc.load(REAL / "lessons" / f"{vid}.yaml").scenes):
            for ln in scene.lines:
                src = REAL / "work" / "transcripts" / f"{ln.track}.json"
                if not (ln.track and ln.sub and src.exists()):
                    continue
                if ln.track not in words:
                    words[ln.track] = [w[0] for seg in json.loads(src.read_text(encoding="utf-8"))["segments"] for w in seg["words"]]
                end = ln.end or 1e9
                for k, (t, text) in enumerate(ln.sub):
                    until = min(end, ln.sub[k + 1][0]) if k + 1 < len(ln.sub) else end
                    said = re.sub(r"^[A-Z][\w ]{0,20}: ", "", text)
                    want = len(re.findall(r"[A-Za-z0-9’']+", said))
                    if want >= 6 and sum(t - 0.4 <= w < until for w in words[ln.track]) < 0.65 * want:
                        out.append(f"{vid} cảnh {i}: {text}")
    return out


@pytest.mark.skipif(not (REAL / "lessons" / "lessons.json").exists(), reason="chưa có video bài giảng")
def test_ielts_unit12_videos_book_pictures_and_answers_after():
    """Người học (đợt 57): "Làm Unit 12" — Unit 12 · Nature theo khuôn Unit 11, đưa lên main từng phần. Phát đủ sáu file nghe
    có trong bộ (Track 128–133); Track 126, 127, 134–138 không có file nên các giọng đọc lại Tapescript —
    docs/agent-hoc-tap/06 mục 3i, 8.8."""
    stems, tracks = _check_ielts_unit_videos("U12")
    assert _long_silences({v: REAL / "lessons" / f"{v}.mp4" for v in stems}) == {}
    assert _subs_longer_than_audio(stems) == []
    assert stems == U12_VIDEOS
    assert tracks == {"U12-L1B", "U12-L1C", "U12-L2B", "U12-L2C", "U12-L4A", "U12-L4B"}
    speakers = sc.load(REAL / "lessons" / "U12-writing-2.yaml").speakers
    assert [speakers[k].badge for k in ("tea", "one", "two", "three", "four")] == ["TE", "1", "2", "3", "4"]


U13_VIDEOS = ["U13-consolidation-1", "U13-consolidation-2", "U13-exam-reading-1", "U13-exam-reading-2", "U13-listening-1",
              "U13-listening-2", "U13-listening-3", "U13-reading-1", "U13-reading-2", "U13-reading-3", "U13-speaking-1",
              "U13-speaking-2", "U13-speaking-3", "U13-speaking-4", "U13-writing-1", "U13-writing-2", "U13-writing-3"]


@pytest.mark.skipif(not (REAL / "lessons" / "lessons.json").exists(), reason="chưa có video bài giảng")
def test_ielts_unit13_videos_book_pictures_and_answers_after():
    """Người học (đợt 58): "tiếp tục" sau Unit 12 — Unit 13 · Construction theo khuôn Unit 12, đưa lên main từng phần. Phát đủ hai
    file nghe có trong bộ (Track 143, 144); Track 140–142, 145 không có file nên các giọng đọc lại Tapescript —
    docs/agent-hoc-tap/06 mục 3j, 8.9."""
    stems, tracks = _check_ielts_unit_videos("U13")
    assert _long_silences({v: REAL / "lessons" / f"{v}.mp4" for v in stems}) == {}
    assert _subs_longer_than_audio(stems) == []
    assert stems == U13_VIDEOS
    assert tracks == {"U13-L2B", "U13-L3B"}
    speakers = sc.load(REAL / "lessons" / "U13-speaking-4.yaml").speakers
    assert [speakers[k].badge for k in ("one", "two", "three", "four")] == ["1", "2", "3", "4"]
    cards = [s.image.rotate for s in sc.load(REAL / "lessons" / "U13-listening-1.yaml").scenes if s.image and s.image.rotate]
    assert set(cards) == {3, -2}   # hai thẻ đề nghiêng hai hướng, xoay cho chữ nằm ngang


U14_VIDEOS = ["U14-consolidation-1", "U14-consolidation-2", "U14-exam-writing-1", "U14-exam-writing-2", "U14-listening-1",
              "U14-listening-2", "U14-listening-3", "U14-listening-4", "U14-reading-1", "U14-reading-2", "U14-reading-3",
              "U14-reading-4", "U14-speaking-1", "U14-speaking-2", "U14-speaking-3", "U14-speaking-4", "U14-writing-1",
              "U14-writing-2", "U14-writing-3"]


@pytest.mark.skipif(not (REAL / "lessons" / "lessons.json").exists(), reason="chưa có video bài giảng")
def test_ielts_unit14_videos_book_pictures_and_answers_after():
    """Người học (đợt 59): "Làm Unit 14" — Unit 14 · Technology theo khuôn Unit trước, đưa lên main từng phần. Phát đủ ba file nghe có
    trong bộ (Track 150–152); Track 147–149 không có file nên các giọng đọc lại Tapescript — docs/agent-hoc-tap/06 mục 3k, 8.10."""
    stems, tracks = _check_ielts_unit_videos("U14")
    assert _long_silences({v: REAL / "lessons" / f"{v}.mp4" for v in stems}) == {}
    assert _subs_longer_than_audio(stems) == []
    assert stems == U14_VIDEOS
    assert tracks == {"U14-L1D", "U14-L1E", "U14-L2A"}
    speakers = sc.load(REAL / "lessons" / "U14-speaking-4.yaml").speakers
    assert [speakers[k].badge for k in ("one", "two", "three", "four")] == ["1", "2", "3", "4"]
    picks = next(s for s in sc.load(REAL / "lessons" / "U14-listening-3.yaml").scenes if s.kind == "match")
    assert [i["n"] for i in picks.items if i["answer"] == "✓"] == ["B", "C", "D", "E", "G"]   # Answer key tr. 272


U15_VIDEOS = ["U15-consolidation-1", "U15-consolidation-2", "U15-consolidation-3", "U15-exam-listening-1",
              "U15-exam-listening-2", "U15-exam-reading-1", "U15-exam-reading-2", "U15-exam-writing-1",
              "U15-exam-writing-2", "U15-listening-1", "U15-listening-2", "U15-listening-3", "U15-listening-4",
              "U15-listening-5", "U15-reading-1", "U15-reading-2", "U15-reading-3", "U15-reading-4", "U15-reading-5",
              "U15-speaking-1", "U15-speaking-2", "U15-speaking-3", "U15-speaking-4", "U15-speaking-5", "U15-writing-1",
              "U15-writing-2", "U15-writing-3", "U15-writing-4"]


@pytest.mark.skipif(not (REAL / "lessons" / "lessons.json").exists(), reason="chưa có video bài giảng")
def test_ielts_unit15_videos_book_pictures_and_answers_after():
    """Người học (đợt 60): "tiếp tục" (sau Unit 14) — Unit 15 · Society theo khuôn Unit trước, đưa lên main từng phần. Phát đủ ba file nghe
    có trong bộ (Track 157–159; 158, 159 chỉ có lời đề); Track 155, 156, 160 không có file nên các giọng đọc lại Tapescript —
    docs/agent-hoc-tap/06 mục 3l, 8.11."""
    stems, tracks = _check_ielts_unit_videos("U15")
    assert _long_silences({v: REAL / "lessons" / f"{v}.mp4" for v in stems}) == {}
    assert _subs_longer_than_audio(stems) == []
    assert stems == U15_VIDEOS
    assert tracks == {"U15-L1B", "U15-L2B", "U15-L3A"}
    speakers = sc.load(REAL / "lessons" / "U15-speaking-5.yaml").speakers
    assert [speakers[k].badge for k in ("exam", "one", "two")] == ["E", "1", "2"]
    picks = next(s for s in sc.load(REAL / "lessons" / "U15-listening-5.yaml").scenes if s.kind == "match")
    assert [i["n"] for i in picks.items if i["answer"] == "✓"] == ["A", "C"]   # Answer key tr. 273
    letter = [i["answer"] for v in ("U15-writing-3", "U15-writing-4") for s in sc.load(REAL / "lessons" / f"{v}.yaml").scenes
              if s.kind == "blanks" and s.heading.startswith("Numbers") for i in s.items]
    assert letter == list("ebigpnklus")   # mười câu của thư mẫu, Answer key tr. 273


def test_check_warns_about_glyphs_missing_from_the_slide_font():
    """Đợt 53, U08-listening-1: ✓ ✗ viết trong cảnh bullets hiện thành ô vuông vì Liberation Sans không có hai ký tự này."""
    from lesson_video.slides import missing_glyphs, scene_missing_glyphs
    assert missing_glyphs("Đúng ✓, sai ✗ — ▶") == "✓✗▶"
    assert missing_glyphs("Ghi nhớ: century /ˈsentʃəri/ → thế kỷ · “…” – ậ ữ ợ ẵ £ °C") == ""
    scene = sc.Scene(kind="bullets", heading="Summary", items=[{"en": "of temples ✓", "vi": "hai từ", "say": "✗"}],
                     lines=[{"speaker": "emma", "text": "Two words."}])
    assert scene_missing_glyphs(scene) == "✓"
    # đáp án ✓ / ✗ của cảnh match vẽ bằng phông có ký hiệu (đợt 59, U14-listening-3): không báo; ✓ ở chỗ khác của cảnh vẫn báo
    pick = dict(kind="match", heading="Answers", image={"pdf": "course-book", "page": 1, "clip": (0, 0, 9, 9)}, lines=[{"speaker": "emma", "text": "A."}])
    assert scene_missing_glyphs(sc.Scene(**pick, items=[{"n": "A", "q": "toys", "answer": "✗"}])) == ""
    assert scene_missing_glyphs(sc.Scene(**pick, items=[{"n": "A", "q": "toys ✓", "answer": "✗"}])) == "✓"


def test_check_warns_about_answers_that_never_open(tmp_path, monkeypatch, capsys):
    """Đợt 55: cảnh qa quên `reveal` thì slide vẫn ghi "Think: how would you answer?" lúc người nói đang trả lời — `check` báo ⚠."""
    from lesson_video import cli
    d = json.loads(json.dumps(LESSON))
    d["scenes"] = [{"kind": "qa", "items": [{"q": "How are you?", "a": "I'm fine."}, {"q": "And today?", "a": "Great!"}],
                    "lines": [{"a": "How are you?", "focus": 0}, {"b": "I'm fine.", "reveal": 0},
                              {"a": "And today?", "focus": 1}, {"b": "Great!"}]}]
    assert sc.Lesson.model_validate(d).scenes[0].unopened_answers() == [2]
    (tmp_path / "x.yaml").write_text(json.dumps(d), encoding="utf-8")
    monkeypatch.setattr(sc, "check", lambda *a: [])
    monkeypatch.setattr(sc, "book_dir", lambda p: tmp_path)
    cli._check([str(tmp_path / "x.yaml")])
    assert "cảnh 0: câu trả lời 2 chưa mở" in capsys.readouterr().out
    d["scenes"][0]["lines"][3]["reveal"] = 1
    assert sc.Lesson.model_validate(d).scenes[0].unopened_answers() == []
    assert sc.Scene(kind="bullets", items=[{"en": "x"}], lines=[{"speaker": "a", "text": "Hi."}]).unopened_answers() == []


@pytest.mark.skipif(not (REAL / "lessons" / "lessons.json").exists(), reason="chưa có video bài giảng")
def test_ielts_u03_speaking_1_shows_the_phrase_box():
    """Người học (đợt 47): "review lại unit 3 speaking 1 trong video ko show box này" — khung cụm từ của Speaking 1B (sách in
    tr. 34, trang PDF 35) hiện trong video: một cảnh hình đóng khung đỏ từng cụm khi Emma giảng, một cảnh "Đến lượt bạn"
    có cả bốn ảnh và khung cụm từ. Video làm lại theo khuôn Unit 5: hình trong sách ở mọi bài (đủ Exam tip, khung Watch out),
    đáp án hiện sau, không đếm ngược, đo bằng ffmpeg không có khoảng lặng từ 3 giây — docs/agent-hoc-tap/06 mục 3."""
    from lesson_video import transcribe
    built = {x["id"]: x for x in json.loads((REAL / "lessons" / "lessons.json").read_text(encoding="utf-8"))["lessons"]}
    lesson = sc.load(REAL / "lessons" / "U03-speaking-1.yaml")
    figs = [s for s in lesson.scenes if s.kind == "figure"]

    def shows(s, page, r):   # hình của cảnh chứa trọn vùng r (điểm PDF) của trang page
        c = s.image.clip
        return s.image.page == page and c[0] <= r[0] and c[1] <= r[1] and c[2] >= r[2] and c[3] >= r[3]
    phrase_box, photos = (79, 389, 425, 443), (59, 220, 530, 351)
    with_box = [s for s in figs if shows(s, 35, phrase_box)]
    assert len(with_box) == 2
    assert len(with_box[0].items) == 7 and all(it.get("box") for it in with_box[0].items)   # lời dẫn, năm cụm, cả khung
    assert shows(with_box[1], 35, photos) and with_box[1].heading.startswith("Your turn")
    for page, r in ((35, (58, 479, 376, 497)), (35, (79, 581.5, 240, 650)), (35, (50, 680, 439, 719)),   # 1A, 1C, Exam tip
                    (36, (80, 84.5, 410, 181.5)), (36, (413, 59, 566, 139))):                           # 1E, Watch out
        assert any(shows(s, page, r) for s in figs), (page, r)
    assert not any(ln.wait or ln.echo for s in lesson.scenes for ln in s.lines)
    assert all((ln.pause or 0) + lesson.gap + lesson.scene_gap < 3.0 for s in lesson.scenes for ln in s.lines)
    assert all(s.self_paced for s in lesson.scenes if s.kind == "practice")
    _check_answers_after(lesson)
    assert built[lesson.id]["engine"] == "kokoro"
    if shutil.which("ffmpeg"):
        assert transcribe.silences(REAL / built[lesson.id]["file"], noise="-45dB", dur=3.0) == []


def _check_answers_after(lesson):
    """Khuôn "đáp án hiện sau" (đợt 32–35): dòng `reveal` đầu tiên của cảnh bài tập mở mọi đáp án; sau đó audio chỉ phát lại
    từng câu để nhắc (`track` có `focus`); đáp án không lướt qua — sau "Here are all the answers." còn dòng đọc lại / nhắc tạm
    dừng, hoặc cảnh kế tiếp hiện lại đủ đáp án (bảng compare, hội thoại, hình giải thích)."""
    for k, s in enumerate(lesson.scenes):
        if s.kind not in ("blanks", "match", "pairs", "mcq"):
            continue
        shown = [i for i, ln in enumerate(s.lines) if ln.reveal]
        if not shown:
            continue   # câu hỏi đọc trước, đáp án ở cảnh sau bài đọc / bài nghe
        assert {str(x) for x in s.lines[shown[0]].reveal} == s.reveal_keys(), (lesson.id, s.heading)
        assert all(ln.focus is not None for ln in s.lines[shown[0]:] if ln.track), (lesson.id, s.heading)
        nxt = lesson.scenes[k + 1].kind if k + 1 < len(lesson.scenes) else ""
        assert len(s.lines) > shown[0] + 1 or nxt in ("compare", "letter", "figure", "bullets", "vocab"), (lesson.id, s.heading)


# Giai đoạn 0, unit làm theo khuôn "đáp án hiện sau" → (audio của bốn bài học, số từ A2 của unit trong bảng từ của sách).
# Bộ CD thiếu 1.33, 1.36, 1.39, 1.51 (book.json › missing); 1.43–1.44, 1.54–1.56, 2.11–2.14 thuộc Look again.
A2_PARTS = {"U00": ("introductions", "letters-numbers", "personal-info")}   # Intro có ba video
A2_ANSWERS_AFTER = {
    "U00": ({"1.1", "1.2", "1.3", "1.4", "1.5", "1.6"}, 7),   # Intro: ba video, đợt 71
    "U01": ({"1.7", "1.8", "1.9", "1.10", "1.11", "1.12", "1.13", "1.14", "1.15", "1.16", "1.17", "1.18", "1.19"}, 27),   # làm lại ở đợt 72
    "U02": ({"1.21", "1.22", "1.23", "1.24", "1.25", "1.26"}, 31),   # CD thiếu 1.27; làm lại ở đợt 73
    "U03": ({"1.31", "1.32", "1.34", "1.35", "1.37", "1.38", "1.40", "1.41", "1.42"}, 11),
    "U04": ({"1.45", "1.46", "1.47", "1.48", "1.49", "1.50", "1.52", "1.53"}, 31),
    "U05": ({f"2.{n}" for n in range(1, 11)}, 59),
    "U06": ({f"2.{n}" for n in range(15, 21)}, 44),   # 2.21–2.22 thuộc trang Look again, không có video
    "U07": ({"2.23", "2.24", "2.25", "2.26", "2.27", "2.28", "2.29", "2.30", "2.31", "2.32"}, 32),   # 2.33–2.34 thuộc trang Look again
    "U08": ({"2.35", "2.36", "2.37", "2.38", "2.39", "2.40", "2.41", "2.42", "2.43", "2.44"}, 18),
    "U09": ({"2.47", "2.48", "2.49", "2.50", "2.51", "2.52", "2.53", "2.54", "2.55"}, 32),   # 2.45–2.46, 2.56–2.57 thuộc trang Look again
    "U10": ({"3.1", "3.2", "3.3", "3.4", "3.5", "3.6", "3.7", "3.8", "3.9", "3.10"}, 14),   # 3.11–3.13 thuộc trang Look again
    "U11": ({"3.14", "3.15", "3.16", "3.17", "3.18", "3.19", "3.20", "3.21", "3.22", "3.23"}, 20),   # 3.24–3.26 thuộc trang Look again
    "U12": ({"3.27", "3.28", "3.29", "3.30", "3.31", "3.32", "3.33", "3.34", "3.35"}, 33),   # 3.36–3.37 thuộc trang Look again
    "U13": ({"3.38", "3.39", "3.40", "3.41", "3.42", "3.43", "3.44", "3.45", "3.46"}, 20),   # 3.47–3.49 thuộc trang Look again
    "U14": ({"3.50", "3.51", "3.52", "3.53", "3.54", "3.55", "3.56", "3.57"}, 13),   # 3.58–3.61 thuộc trang Look again
}


@pytest.mark.skipif(not (EU_A2 / "lessons" / "lessons.json").exists(), reason="chưa có video Giai đoạn 0")
@pytest.mark.parametrize("unit", sorted(A2_ANSWERS_AFTER))
def test_a2_answers_after_reading_and_a2_words_at_end(unit, capsys):
    """Người học yêu cầu (đợt 32), Giai đoạn 0 từ Unit 5: đáp án hiện tất cả một lần sau khi đọc / nghe xong (dòng `reveal`
    đầu tiên của cảnh bài tập mở mọi đáp án; mọi bài nghe để làm / kiểm tra đứng trước nó — sau đó audio chỉ phát lại từng
    câu để nhắc lại, tức dòng `track` có `focus`), cuối mỗi video là cảnh `words` — bốn video của unit cùng nhau hiện hết
    từ A2 của unit trong bảng từ English Profile của sách — docs/agent-hoc-tap/08 mục 6.9.
    Đợt 33: không bỏ bài để giữ dưới 10 phút — video dài hơn khi bài cần (bài 5.2 hơn 15 phút), mọi audio có trong bộ CD
    của bốn bài học đều được phát. Đợt 34 (người học: "fix lại cho unit 3 và unit 4 luôn nhé ko bỏ bài và đáp án hiển thị
    ra sau nhé"): Unit 3–4 làm lại theo cùng khuôn; đáp án không chỉ lướt qua vài giây ở cuối cảnh."""
    from lesson_video import subs, wordlist
    built = {x["id"]: x for x in json.loads((EU_A2 / "lessons" / "lessons.json").read_text(encoding="utf-8"))["lessons"]}
    paths = sorted((EU_A2 / "lessons").glob(f"{unit}-*.yaml"))
    assert [p.stem for p in paths] == [f"{unit}-{part}" for part in A2_PARTS.get(unit, ("explore", "lesson-1", "lesson-2", "target"))]
    tracks = set()
    for path in paths:
        lesson = sc.load(path)
        kinds = [s.kind for s in lesson.scenes]
        assert "words" in kinds and set(kinds[kinds.index("words"):]) == {"words"}, lesson.id   # bảng từ ở cuối
        _check_answers_after(lesson)
        assert any(it.get("box") for s in lesson.scenes if s.image for it in s.items), lesson.id
        assert not any(ln.wait or ln.echo for s in lesson.scenes for ln in s.lines), lesson.id
        assert built[lesson.id]["duration"] >= 5 * 60, lesson.id   # không giới hạn trên (đợt 33)
        assert built[lesson.id]["engine"] == "kokoro", lesson.id   # file giọng hỏng thì công cụ đọc bằng Flite (đợt 61)
        assert subs.cut_lines(lesson, EU_A2) == [], lesson.id      # phụ đề không hiện câu mà đoạn nghe đã cắt (đợt 70)
        tracks |= {ln.track for s in lesson.scenes for ln in s.lines if ln.track}
    want_tracks, n_words = A2_ANSWERS_AFTER[unit]
    assert tracks == want_tracks                                          # đủ audio của bốn bài học
    assert len(wordlist.unit_words(wordlist.load(EU_A2), unit)) == n_words
    assert wordlist.missing(EU_A2, unit) == []
    if unit == "U05":
        assert built["U05-lesson-2"]["duration"] > 10 * 60                 # bài 5.2 không bị cắt cho vừa 10 phút
    # đợt 61: như video sách IELTS từ Unit 6 — lệnh check không báo ⚠, không có khoảng lặng từ 3 giây; mọi unit từ đợt 74
    assert cli.main(["check", *map(str, paths)]) == 0 and "⚠" not in capsys.readouterr().out
    assert _long_silences({p.stem: p.with_suffix(".mp4") for p in paths}) == {}


def test_words_scene_and_wordlist(tmp_path):
    """Bảng từ cuối video (đợt 32): cảnh `words` tối đa 18 ô, ô đang đọc có viền đỏ; lệnh `wordlist` gộp các nghĩa của một
    từ thành một ô và báo từ của unit chưa có trong cảnh `words` nào."""
    from lesson_video import wordlist
    from lesson_video.slides import BOTTOM, C, TOP, _hex
    data = copy.deepcopy(WRITING)
    data["scenes"] = [{"kind": "words", "items": [{"w": "ceiling", "pos": "n", "vi": "trần nhà"},
                                                  {"w": "Oh no!", "pos": "phr", "vi": "Ôi không!"},
                                                  {"w": "on", "pos": "prep", "vi": "trên; vào"}],
                       "lines": [{"a": "ceiling", "focus": 0}, {"a": "Oh no!", "focus": 1}]}]
    lesson = sc.Lesson.model_validate(data)
    tl = timeline.build(lesson, tts.Silent(), say=quiet)
    slides = Slides(lesson, mini_book(tmp_path))
    shot = {fr.focus: slides.render(fr, fr.start / tl.total) for fr in tl.frames if fr.speaker}
    red, rh = _hex(C["red"]), min(78, (BOTTOM - TOP + 14) / 3)   # ba từ: một cột, mỗi ô cao rh − 14

    def reds(im, i):
        y0 = int(TOP + i * rh)
        return sum(im.getpixel((x, y)) == red for x in range(56, W - 56, 2) for y in range(y0 - 2, int(y0 + rh - 12)))
    assert reds(shot[0], 0) > 100 and reds(shot[0], 1) == 0 and reds(shot[1], 1) > 100 and reds(shot[1], 2) == 0
    for bad in ([{"w": "x", "vi": "y"}] * (sc.WORDS_MAX + 1), [{"w": "x"}]):   # quá 18 ô; thiếu nghĩa
        data["scenes"] = [{"kind": "words", "items": bad, "lines": [{"a": "x"}]}]
        with pytest.raises((ValidationError, ValueError)):
            sc.Lesson.model_validate(data)

    bdir = tmp_path / "wl"
    (bdir / "work").mkdir(parents=True)
    rows = [("U05", "on", "preposition", "A2"), ("U05", "on", "preposition", "A2"), ("U05", "on", "adverb", "A2"),
            ("U05", "Oh no!", "phrase", "A2"), ("U05", "quiet", "adjective", "A1"), ("U04", "lake", "noun", "A2")]
    entries = [{"unit": u, "w": w, "pos": p, "level": lv, "def": "", "ex": ""} for u, w, p, lv in rows]
    (bdir / wordlist.CACHE).write_text(json.dumps({"source": "x.xls", "entries": entries}), encoding="utf-8")
    got = wordlist.unit_words(wordlist.load(bdir), "U05")
    assert [(w["w"], w["pos"]) for w in got] == [("on", "prep, adv"), ("Oh no!", "phr")]
    (bdir / "lessons").mkdir()
    (bdir / "lessons" / "U05-a.yaml").write_text(yaml.safe_dump(
        {"id": "U05-a", "scenes": [{"kind": "words", "items": [{"w": "oh no", "vi": "x"}]}]}), encoding="utf-8")
    assert wordlist.missing(bdir, "U05") == ["on"]
    out = []
    assert wordlist.run(bdir, "U05", say=out.append) == 0 and out[-1] == "chưa hiện: 1 — on"
    assert cli.main(["wordlist", str(bdir), "--unit", "U05"]) == 0
    assert [wordlist.unit_code(x) for x in ("Unit 05", "unit 12", "Intro unit")] == ["U05", "U12", "U00"]
    with pytest.raises(wordlist.WordlistError):
        wordlist.load(tmp_path / "no-book")


def test_dictation_scene_hides_answers_until_read(tmp_path):
    """Nghe – viết liền mạch (đợt 36): cảnh `dictation` tối đa 6 dòng có số; dòng chưa `reveal` chỉ có vạch kẻ, mở ra mới
    hiện đáp án; phụ đề không bao giờ lộ lời đang đọc; `wordlist --level all` (sách không chia cấp độ như Oxford) tính mục
    Word list theo `w` của từng dòng, không có `w` thì theo chính `answer`."""
    from lesson_video import wordlist
    from lesson_video.slides import BOTTOM, C, TOP, _hex
    data = copy.deepcopy(WRITING)
    items = [{"n": 1, "answer": "quarter past", "vi": "quá mười lăm", "ex": "It's quarter past four.", "w": ["quarter"]},
             {"n": 2, "answer": "midnight", "vi": "nửa đêm", "ex": "The party ends at midnight."}]
    data["scenes"] = [{"kind": "dictation", "heading": "Dictation 1", "items": items,
                       "lines": [{"a": "One. quarter past. quarter past. It's quarter past four.", "focus": 0, "pause": 1.5},
                                 {"a": "Two. midnight. midnight. The party ends at midnight.", "focus": 1, "reveal": [1]},
                                 {"a": "Check your answers.", "focus": 1, "reveal": [2]}]}]
    lesson = sc.Lesson.model_validate(data)
    assert lesson.scenes[0].reveal_keys() == {"1", "2"}
    tl = timeline.build(lesson, tts.Silent(), say=quiet)
    slides = Slides(lesson, mini_book(tmp_path))
    shots = [slides.render(fr, fr.start / tl.total) for fr in tl.frames if fr.speaker]
    ink, rh = _hex(C["ink"]), min(86, (BOTTOM - TOP + 10) / 2)

    def inked(im, box):
        x0, y0, x1, y1 = (int(v) for v in box)
        return sum(im.getpixel((x, y)) == ink for x in range(x0, x1, 2) for y in range(y0, y1))
    row = [(132, TOP + i * rh + 4, W - 82, TOP + (i + 1) * rh - 14) for i in range(2)]
    assert len(shots) == 3
    assert inked(shots[0], row[0]) == 0 and inked(shots[0], row[1]) == 0          # đang đọc mục 1: chưa lộ đáp án
    assert inked(shots[1], row[0]) > 50 and inked(shots[1], row[1]) == 0           # sang mục 2: mở mục 1
    assert inked(shots[2], row[1]) > 50                                            # câu cuối cảnh: mở mục 2
    assert all(inked(im, (146, 595, W - 66, 700)) == 0 for im in shots)            # phụ đề không có lời thoại
    for bad in ([dict(items[0], n=k) for k in range(sc.DICT_MAX + 1)], [items[0], dict(items[1], n=1)], [{"n": 1}]):
        data["scenes"][0]["items"] = bad                                           # quá 6 dòng; trùng số; thiếu answer
        with pytest.raises((ValidationError, ValueError)):
            sc.Lesson.model_validate(data)

    bdir = tmp_path / "ows"
    (bdir / "work").mkdir(parents=True)
    entries = [{"unit": "U02", "w": w, "pos": "", "level": "", "def": "", "ex": ""} for w in ("quarter", "midnight", "nearly")]
    (bdir / wordlist.CACHE).write_text(json.dumps({"source": "Word list", "entries": entries}), encoding="utf-8")
    (bdir / "lessons").mkdir()
    (bdir / "lessons" / "U02-time-dictation.yaml").write_text(yaml.safe_dump(
        {"id": "U02-time-dictation", "scenes": [{"kind": "dictation", "items": items}]}), encoding="utf-8")
    assert wordlist.missing(bdir, "U02") == []                                     # không có cấp độ A2 nào
    assert wordlist.missing(bdir, "U02", level=None) == wordlist.missing(bdir, "U02", level="all") == ["nearly"]
    out = []
    assert wordlist.run(bdir, "U02", level="all", say=out.append) == 0 and out[-1] == "chưa hiện: 1 — nearly"
    assert cli.main(["wordlist", str(bdir), "--unit", "U02", "--level", "all"]) == 0


@pytest.mark.skipif(not (OWS / "lessons" / "lessons.json").exists(), reason="chưa có video Oxford Word Skills Basic")
def test_word_skills_videos_are_7_to_10_minutes_without_countdown():
    """Người học yêu cầu (đợt 26): mỗi unit Oxford Word Skills Basic một video 7–10 phút, không đếm ngược (không `wait` /
    `echo`, người học tự tạm dừng), có 1–2 phần nói theo chủ đề: Tom và Emma hỏi đáp (`qa`) và "Đến lượt bạn"
    (`practice` tự tạm dừng) — docs/agent-hoc-tap/09 mục 5. Đợt 29: unit khó (đầu kịch bản ghi "UNIT KHÓ") được dài
    tới 15 phút để ôn tập và luyện nói chung (có bài nói mẫu Part 2 — cảnh `letter`). Hình trong sách (cảnh có `image`):
    module People từ đợt 29, Basic English (Unit 1–7) từ đợt 30 — mọi unit đều có. Video nghe – viết (đợt 36) có test riêng.
    Đợt 37: module Everyday life (Unit 17–23), unit khó 17, 19, 22; đợt 38: Food and drink (Unit 24–28), unit khó 26, 28;
    đợt 39: Getting around (Unit 29–33), unit khó 30, 32;
    đợt 40: Places (Unit 34–41), unit khó 35, 38, 39;
    đợt 41: Study and work (Unit 42–47), unit khó 42, 43, 45;
    đợt 42: Hobbies and interests (Unit 48–53), unit khó 48, 49, 50, 52, 53;
    đợt 43: Holidays (Unit 54–59), unit khó 55, 56, 59;
    đợt 44: Social English (Unit 60–69), unit khó 60, 62, 63, 66, 69;
    đợt 49: Language (Unit 70–80, từng unit: Unit 70–80), unit khó 71, 72, 73, 75, 76, 78, 79;
    câu cuối cảnh `practice` nghỉ tối đa 1 giây để khoảng lặng (pause + gap + scene_gap) dưới 3 giây — người học: "video ko
    nên có pause quá 3 giây"."""
    built = {x["id"]: x for x in json.loads((OWS / "lessons" / "lessons.json").read_text(encoding="utf-8"))["lessons"]}
    scripts = sorted(p for p in (OWS / "lessons").glob("U*.yaml") if not p.stem.endswith("-dictation"))
    assert [p.name[:3] for p in scripts][:16] == [f"U{n:02d}" for n in range(1, 17)]   # Basic English và People đủ 16 unit
    hard = []
    for path in scripts:
        lesson = sc.load(path)
        is_hard = "UNIT KHÓ" in path.read_text(encoding="utf-8").split("\nid:")[0]
        hard += [lesson.id[:3]] if is_hard else []
        assert lesson.activity == f"{lesson.id[:3]}-words", lesson.id
        top = 15 if is_hard else 10
        assert 7 * 60 <= built[lesson.id]["duration"] <= top * 60, (lesson.id, built[lesson.id]["duration"])
        assert not any(ln.wait or ln.echo for s in lesson.scenes for ln in s.lines), lesson.id
        kinds = [s.kind for s in lesson.scenes]
        assert "qa" in kinds and "practice" in kinds, lesson.id
        assert all(s.self_paced for s in lesson.scenes if s.kind == "practice"), lesson.id
        if is_hard:
            assert built[lesson.id]["duration"] > 10 * 60 and "letter" in kinds, lesson.id   # ôn tập + Part 2 mẫu
        assert any(s.image for s in lesson.scenes), lesson.id                                # hình trong sách
        if lesson.id[:3] >= "U17":                                                           # video từ đợt 37
            assert all((ln.pause or 0) + lesson.gap + lesson.scene_gap < 3.0 for s in lesson.scenes for ln in s.lines), lesson.id
    assert hard == ["U10", "U13", "U14", "U16", "U17", "U19", "U22", "U26", "U28", "U30", "U32", "U35", "U38", "U39",
                    "U42", "U43", "U45", "U48", "U49", "U50", "U52", "U53", "U55", "U56", "U59",
                    "U60", "U62", "U63", "U66", "U69",
                    "U71", "U72", "U73", "U75", "U76", "U78", "U79"]


@pytest.mark.skipif(not (OWS / "lessons" / "lessons.json").exists(), reason="chưa có video Oxford Word Skills Basic")
def test_word_skills_dictation_videos_cover_the_word_list():
    """Người học yêu cầu (đợt 36): "mỗi chủ đề thêm 1 video luyện nghe 10 phút ko đứt quãng tôi tự pause lại để viết theo từ
    vựng câu theo chủ đề phải bao gồm các từ vựng trong sách thuộc chủ đề trong sách rồi tìm thêm các từ vựng câu hay giao
    tiếp". Mỗi unit một video nghe – viết `<id video unit>-dictation` cùng phiên, 9–11 phút, chạy liền (không `wait` /
    `echo`); ba phần: từ trong sách (đủ mọi mục Word list của unit — `work/wordlist.json`), từ thêm theo chủ đề, câu giao
    tiếp; số mục chạy liền 1…N; đáp án chỉ hiện sau khi đã đọc và cuối cảnh thì hiện đủ — docs/agent-hoc-tap/09 mục 5.9.
    Người học (cũng đợt 36): "video ko nên có pause quá 3 giây nếu có ko có càng tốt" — không dòng nào có `pause`, và đo
    bằng ffmpeg thì video không có khoảng lặng nào từ 3 giây trở lên."""
    from lesson_video import wordlist
    built = {x["id"]: x for x in json.loads((OWS / "lessons" / "lessons.json").read_text(encoding="utf-8"))["lessons"]}
    paths = {p.stem: p for p in (OWS / "lessons").glob("U*.yaml")}
    units = sorted(k for k in paths if not k.endswith("-dictation"))
    assert sorted(k for k in paths if k.endswith("-dictation")) == [k + "-dictation" for k in units]
    assert [k[:3] for k in units][:16] == [f"U{n:02d}" for n in range(1, 17)]
    assert _long_silences({k: OWS / built[k + "-dictation"]["file"] for k in units}) == {}
    for unit_id in units:
        lesson, vid = sc.load(paths[unit_id + "-dictation"]), unit_id + "-dictation"
        assert lesson.activity == sc.load(paths[unit_id]).activity, vid
        assert 9 * 60 <= built[vid]["duration"] <= 11 * 60, (vid, built[vid]["duration"])
        assert not any(ln.wait or ln.echo or ln.pause for s in lesson.scenes for ln in s.lines), vid
        assert lesson.gap + lesson.scene_gap <= 1.0, vid                                  # chỉ còn khoảng ngắt tự nhiên
        assert [c for _, c in lesson.chapters()] == ["Giới thiệu", "1. Từ trong sách", "2. Từ thêm theo chủ đề",
                                                     "3. Câu giao tiếp", "Sau khi nghe – viết"], vid
        part, size, counts = "", {}, {}
        for s in lesson.scenes:
            part = s.chapter or part
            if s.kind == "dictation":
                size[part] = size.get(part, 0) + len(s.items)
                counts.setdefault(part, []).append(len(s.items))
                read, shown = {}, {}
                for i, ln in enumerate(s.lines):
                    if ln.focus is not None:
                        read.setdefault(str(s.items[ln.focus]["n"]), i)
                    for k in ln.reveal or []:
                        shown.setdefault(str(k), i)
                assert set(shown) == s.reveal_keys(), (vid, s.heading)
                assert all(read[k] < shown[k] for k in shown), (vid, s.heading)   # đọc trước, hiện sau
        assert size["1. Từ trong sách"] >= 20 and size["2. Từ thêm theo chủ đề"] >= 10, (vid, size)
        assert size["3. Câu giao tiếp"] >= 14, (vid, size)
        assert all(n >= 3 for c in counts.values() for n in c), (vid, counts)            # không có cảnh gần trống
        nums =[it["n"] for s in lesson.scenes if s.kind == "dictation" for it in s.items]
        assert nums == list(range(1, len(nums) + 1)), vid
        assert wordlist.missing(OWS, unit_id[:3], level="all") == [], vid


@pytest.mark.skipif(not (OWS / "lessons" / "lessons.json").exists(), reason="chưa có video Oxford Word Skills Basic")
def test_word_skills_review_videos_cover_every_unit_of_the_module():
    """Người học yêu cầu (đợt 50): "làm luôn video của các phiên review". Mỗi phiên Review cuối module (T1–T11) có video
    chữa đủ mọi bài trên các trang Review: id `T0n-review-…`, cùng phiên `Tn-review`, 7–15 phút, không `wait` / `echo`,
    khoảng lặng dưới 3 giây (đo bằng ffmpeg: không có khoảng lặng nào từ 3 giây); mỗi bài một chương "Unit n: …", phụ đề
    "Units a–b · pages x–y" khớp chương và nằm trong trang của phiên; các video của một phiên cùng nhau đủ mọi unit của
    module (Language sáu trang: hai video theo unit); có hình trong sách (ô chữ, tranh — khung đỏ, từ rẽ góc thì khung
    nhiều đoạn); cuối video Tom ↔ Emma hỏi đáp (`qa`), "Đến lượt bạn" (`practice`) và tổng kết —
    docs/agent-hoc-tap/09 mục 5.11."""
    built = {x["id"]: x for x in json.loads((OWS / "lessons" / "lessons.json").read_text(encoding="utf-8"))["lessons"]}
    book = json.loads((OWS / "book.json").read_text(encoding="utf-8"))
    module_units, review_pages = {}, {}
    for sec in book["sections"]:
        units = {it["no"] for it in sec["items"] if it["kind"] == "unit"}
        for it in sec["items"]:
            if it["kind"] == "test":
                module_units[it["activities"][0]["id"]] = units
                review_pages[it["activities"][0]["id"]] = it["activities"][0]["printedPages"]
    assert len(module_units) == 11
    scripts = sorted((OWS / "lessons").glob("T*.yaml"))
    assert scripts, "chưa có video Review"
    assert _long_silences({p.stem: OWS / built[p.stem]["file"] for p in scripts}) == {}
    covered = {}
    for path in scripts:
        lesson = sc.load(path)
        assert re.fullmatch(r"T\d\d-review-[a-z0-9-]+", lesson.id), lesson.id
        assert lesson.activity == f"T{int(lesson.id[1:3])}-review", lesson.id
        assert 7 * 60 <= built[lesson.id]["duration"] <= 15 * 60, (lesson.id, built[lesson.id]["duration"])
        assert not any(ln.wait or ln.echo for s in lesson.scenes for ln in s.lines), lesson.id
        assert all((ln.pause or 0) + lesson.gap + lesson.scene_gap < 3.0 for s in lesson.scenes for ln in s.lines), lesson.id
        kinds = [s.kind for s in lesson.scenes]
        assert kinds[0] == "title" and kinds[-3:] == ["qa", "practice", "bullets"], lesson.id
        assert all(s.self_paced for s in lesson.scenes if s.kind == "practice"), lesson.id
        assert sum(1 for s in lesson.scenes if s.image) >= 2, lesson.id                     # hình trong sách
        units = {int(m[1]) for _, c in lesson.chapters() if (m := re.match(r"Unit (\d+): ", c))}
        m = re.fullmatch(r"Units (\d+)–(\d+) · pages (\d+)–(\d+)", lesson.subtitle)
        assert m and units == set(range(int(m[1]), int(m[2]) + 1)), (lesson.id, lesson.subtitle, sorted(units))
        lo, hi = review_pages[lesson.activity]
        assert lo <= int(m[3]) < int(m[4]) <= hi, (lesson.id, lesson.subtitle, (lo, hi))
        covered.setdefault(lesson.activity, set()).update(units)
    for act, units in covered.items():
        assert units == module_units[act], (act, sorted(module_units[act] - units))


@pytest.mark.skipif(not (GENKI / "lessons" / "lessons.json").exists(), reason="chưa có video N5")
def test_genki_unit0_videos_are_7_to_10_minutes_without_countdown():
    """Người học yêu cầu (đợt 27): Unit 0 của GENKI gom thành 7 video 7–10 phút, không đếm ngược (không `wait` / `echo`:
    Emma nhắc tạm dừng video khi cần) — docs/agent-hoc-tap/07 mục 4."""
    built = {x["id"]: x for x in json.loads((GENKI / "lessons" / "lessons.json").read_text(encoding="utf-8"))["lessons"]}
    lessons = [sc.load(p) for p in sorted((GENKI / "lessons").glob("U00-*.yaml"))]
    assert [x.activity for x in lessons] == ["U00-kana"] * 5 + ["U00-greetings"] * 2
    for lesson in lessons:
        assert 7 * 60 <= built[lesson.id]["duration"] <= 10 * 60, (lesson.id, built[lesson.id]["duration"])
        assert not any(ln.wait or ln.echo for s in lesson.scenes for ln in s.lines), lesson.id


# Bài GENKI làm theo khuôn đợt 75 → (video của bài, bài tập trên trang sách phải có trong tiêu đề cảnh, track không dùng)
GENKI_UNITS = {
    "U04": (["listening", "speaking-1", "speaking-2", "speaking-3", "writing", "reading"],
            "Dialogue I, Dialogue II, Dialogue III, I-A, I-B, I-C, I-D, II-A, II-B, II-C, III-A, III-B, III-C, IV-A, IV-B, IV-C, IV-D, "
            "IV-E, V-A, V-B, VI-A, VI-B, VII-A, VII-B, VII-C, Grammar 1, Grammar 2, Grammar 3, Grammar 4, Grammar 5, Grammar 6, "
            "Grammar 7, Grammar 8, Expression Notes, Culture Notes, Useful Expressions, Let's Find Out",
            {"K04-08"}),          # bảng từ đọc ngược (Anh → Nhật): cùng 67 từ với K04-07, để người học tự đố bằng nút audio
}


@pytest.mark.skipif(not ja.available(), reason="chưa cài misaki[ja]")
@pytest.mark.parametrize("unit", GENKI_UNITS)
def test_genki_lesson_has_every_exercise_with_pictures_and_translations(unit, capsys):
    """Đợt 75: từ bài 4, video GENKI đủ mọi bài tập của phiên (đợt 33, người học: "không đủ cover bài trong sách thì tăng thêm cho
    đủ"), phát đủ audio của sách, tranh trong sách có khung đỏ, câu nào cũng có lời dịch, không đếm ngược, không có khoảng lặng từ
    3 giây; kịch bản .yaml khớp bản nguồn `work/scripts/<id>.txt` — docs/agent-hoc-tap/07 mục 4.5, 4.7."""
    import importlib.util
    from lesson_video import cli, jpcard
    names, exercises, unused = GENKI_UNITS[unit]
    paths = [GENKI / "lessons" / f"{unit}-{n}.yaml" for n in names]
    assert sorted((GENKI / "lessons").glob(f"{unit}-*.yaml")) == sorted(paths) and not list((GENKI / "lessons").glob(f"EP_{unit[1:]}_*"))
    lessons = [sc.load(p) for p in paths]
    book = json.loads((GENKI / "book.json").read_text(encoding="utf-8"))
    acts = {a["id"]: a for s in book["sections"] for it in s["items"] for a in it["activities"]}
    steps = {f"{unit}-{s}" for s in ("words", "part-b", "part-c", "read-write")}
    assert {x.activity for x in lessons} == steps
    assert {ln.track for x in lessons for s in x.scenes for ln in s.lines if ln.track} == {t for a in steps for t in acts[a]["tracks"]} - unused
    headings = " | ".join(s.heading for x in lessons for s in x.scenes)
    for name in exercises.split(", "):
        assert re.search(rf"(?<![IV-]){re.escape(name)}(?![\w-])", headings), name
    for x in lessons:
        assert jpcard.overflow(x) == [], x.id
        pictures = [s for s in x.scenes if s.image]                                                         # tranh trong sách ở mọi video
        assert pictures and (x.id.endswith("listening") or any(it.get("box") or it.get("clip") for s in pictures for it in s.items)), x.id
        for s in x.scenes:
            k = 0
            for ln in s.lines:
                k = k if ln.focus is None else ln.focus
                it = s.items[k]
                assert not ln.wait and not ln.echo, x.id
                assert ln.vi or it.get("vi"), (x.id, s.heading, ln.text or ln.track)
                assert ln.en or it.get("en") or x.speakers.get(ln.speaker or "yuki").lang == "en", (x.id, s.heading, ln.text or ln.track)
    assert cli.main(["check", *map(str, paths)]) == 0 and "⚠" not in capsys.readouterr().out
    assert _long_silences({p.stem: p.with_suffix(".mp4") for p in paths}) == {}
    spec = importlib.util.spec_from_file_location("gen_jp", GENKI / "work" / "scripts" / "gen_jp.py")
    gen = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gen)
    for p in paths:
        assert gen.generate(gen.HERE / f"{p.stem}.txt") == p.read_text(encoding="utf-8"), p.name   # sửa .txt rồi sinh lại, không sửa tay .yaml


SELF_PACED = {
    "id": "T-6", "activity": "U01-speaking-vocab", "title": "Unit 2", "subtitle": "Speaking 1", "tag": "UNIT 2",
    "speakers": LESSON["speakers"],
    "scenes": [
        {"kind": "practice", "chapter": "Your turn", "heading": "Your turn",
         "items": [{"q": "What was your favourite subject?", "hint": "My favourite subject was…"},
                   {"q": "Did you have to wear a uniform?"}],
         "lines": [{"a": "Pause the video, and answer these questions."},
                   {"a": "What was your favourite subject?", "focus": 0, "pause": 0.5},
                   {"a": "Did you have to wear a uniform?", "focus": 1, "pause": 1.5}]},
    ],
}


def test_blank_sentences_leave_room_for_long_number_labels():
    """Đợt 40: nhãn "10a." dính vào chữ đầu câu ("10a.Heat the soup…"). Nhãn một – hai ký tự giữ cột câu ở L + 52 như cũ;
    nhãn dài hơn thì cả cột câu lùi theo nhãn dài nhất, cách nhãn ít nhất 8 điểm ảnh."""
    from PIL import Image, ImageDraw
    from lesson_video.slides import font, text_col
    d = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    assert text_col(d, [{"n": 9}, {"n": 12}, {"n": "2a"}], 52) == 52 + 52
    long = text_col(d, [{"n": 9}, {"n": "10a"}, {"n": "10b"}], 52)
    assert long >= 52 + 14 + d.textlength("10a.", font=font("bold", 22)) + 8


def test_match_leaves_room_for_two_digit_numbers():
    """Đợt 57 (`U12-speaking-1`, mười câu nối với năm ảnh): nhãn "10." dính vào chữ đầu câu. Dưới mười mục thì cột câu vẫn ở
    x0 + 78 như cũ; có nhãn hai chữ số thì cả cột câu lùi, cách nhãn ít nhất 8 điểm ảnh."""
    from PIL import Image, ImageDraw
    from lesson_video.slides import font, match_col, pairs_col
    d = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    assert match_col(d, [{"n": k} for k in range(1, 10)], 806) == 806 + 78
    ten = match_col(d, [{"n": k} for k in range(1, 11)], 806)
    assert ten > 806 + 78 and ten >= int(806 + 50 + d.textlength("10.", font=font("bold", 21)) + 8)
    assert pairs_col(d, [{"n": k} for k in range(1, 10)]) == 98                         # cảnh `pairs` cũng vậy
    assert pairs_col(d, [{"n": k} for k in range(11, 17)]) >= int(66 + d.textlength("14.", font=font("bold", 21)) + 8) > 98


def test_roman_numeral_option_labels_do_not_touch_the_text():
    """Đợt 60 (`U15-exam-reading-1`, mười tiêu đề i–x): nhãn "viii." dính vào chữ đầu tiêu đề. Nhãn một chữ cái thì cột chữ vẫn
    cách đầu nhãn 30 điểm ảnh như cũ (kể cả M, W); có nhãn dài hơn thì cả cột chữ lùi, cách nhãn ít nhất 8 điểm ảnh."""
    from PIL import Image, ImageDraw
    from lesson_video.slides import font, option_dx
    d = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    assert option_dx(d, [{"k": k} for k in "abcdefghijklmnopqrstuvwxyzMW"]) == 30
    roman = option_dx(d, [{"k": k} for k in ("i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x")])
    assert roman >= int(d.textlength("viii.", font=font("bold", 21)) + 8) > 30


def test_match_with_thirteen_items_keeps_the_circles_apart():
    """Đợt 59 (`U14-speaking-1`, mười ba đồ điện nối với tranh): hàng thấp hơn 38 điểm ảnh thì hình tròn, chữ thu lại cho vừa hàng
    và mỗi mục một dòng; tới mười mục thì giữ cỡ cũ để video đã dựng không đổi."""
    from lesson_video.slides import BOTTOM, TOP, match_fit
    assert match_fit(66) == match_fit((BOTTOM - TOP) / 10) == (36, 21, 21, 21)
    for n in (11, 12, 13, 14):
        rh = int((BOTTOM - TOP) / n)
        dia, answer, label, text = match_fit(rh)
        assert dia <= rh - 3 and 14 <= answer <= label == text <= rh * 0.65, (n, rh, dia, text)


def test_practice_without_wait_is_self_paced(tmp_path):
    """"Đến lượt bạn" không có `wait`: không đếm ngược; slide hiện cả danh sách câu và tô câu đang đọc (đợt 24)."""
    from lesson_video.slides import C, _hex
    lesson = sc.Lesson.model_validate(copy.deepcopy(SELF_PACED))
    assert lesson.scenes[0].self_paced
    assert not sc.Lesson.model_validate(copy.deepcopy(LESSON)).scenes[3].self_paced    # có `wait` → đếm ngược như cũ
    tl = timeline.build(lesson, tts.Silent(), say=quiet)
    assert all(f.countdown is None for f in tl.frames)
    assert [f.focus for f in tl.frames] == [None, 0, 1]
    assert tl.frames[2].dur > tl.frames[1].dur > 0                                     # `pause` giữ khung lâu hơn
    slides = Slides(lesson, mini_book(tmp_path))
    pics = [slides.render(fr, fr.start / tl.total) for fr in tl.frames]
    assert all(p.size == (W, H) for p in pics)
    row1 = (W - 70, 216 + 84 + 40)   # giữa hàng thứ hai của danh sách (2 câu → mỗi hàng cao 84)
    assert pics[2].getpixel(row1) == _hex(C["soft"]) and pics[1].getpixel(row1) == _hex(C["bg"])


def _wav(path: Path, seconds: float, rate: int = 16000):
    import wave
    import numpy as np
    t = np.arange(int(seconds * rate)) / rate
    data = (np.sin(2 * np.pi * 440 * t) * 8000).astype(np.int16)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(data.tobytes())


READING = {
    "id": "R-1", "activity": "U01-speaking-vocab", "title": "Unit 2", "subtitle": "Reading 1", "tag": "UNIT 2",
    "speakers": WRITING["speakers"],
    "scenes": [
        {"kind": "passage", "chapter": "Scan",
         "items": [{"label": "1", "text": "You need a licence, which costs £38."},
                   {"label": "2", "text": "The test lasts about 40 minutes.", "note": "the test"}],
         "lines": [{"a": "How much?", "focus": 0, "mark": "£38"}, {"wait": 1}, {"b": "Still the same part."},
                   {"a": "How long?", "focus": 1, "mark": ["40 minutes"]}, {"b": "Another line, same part.", "focus": 1}]},
        {"kind": "blanks", "chapter": "Listen",
         "items": [{"n": 1, "answer": "18"}],
         "lines": [{"a": "Listen."}, {"track": "T-1", "note": "Track 1", "start": 0.2, "end": 1.0},
                   {"b": "Eighteen.", "reveal": 1}]},
    ],
}


def _reading_book(tmp_path: Path) -> Path:
    bdir = mini_book(tmp_path)
    _wav(bdir / "t1.wav", 1.5)
    book = json.loads((bdir / "book.json").read_text(encoding="utf-8"))
    book["files"]["T-1"] = {"kind": "audio", "path": "t1.wav", "durationSec": 1.5}
    (bdir / "book.json").write_text(json.dumps(book), encoding="utf-8")
    return bdir


def test_passage_marks_and_book_tracks(tmp_path):
    bdir = _reading_book(tmp_path)
    lesson = sc.Lesson.model_validate(copy.deepcopy(READING))
    assert sc.check(lesson, bdir) == []
    tl = timeline.build(lesson, tts.Silent(), say=quiet, book_dir=bdir)
    marks = [f.mark for f in tl.frames if f.scene == 0]
    assert marks[:3] == [("£38",), ("£38",), ("£38",)]          # giữ qua khoảng lặng và câu không đổi đoạn
    assert marks[3:] == [("40 minutes",), ("40 minutes",)]       # đổi đoạn thì thay cụm tô vàng
    audio = [f for f in tl.frames if f.audio]
    assert [f.audio for f in audio] == ["T-1"] and audio[0].note == "Track 1"
    assert 0.75 < audio[0].dur - lesson.gap < 0.85                 # chỉ phát đoạn 0,2–1,0 giây
    slides = Slides(lesson, bdir)
    for fr in tl.frames:
        assert slides.render(fr, fr.start / tl.total).size == (W, H)
    with pytest.raises(tts.TTSError):                              # thiếu thư mục sách thì báo rõ
        timeline.build(lesson, tts.Silent(), say=quiet)


def test_check_reports_bad_tracks(tmp_path):
    bdir = _reading_book(tmp_path)
    data = copy.deepcopy(READING)
    data["scenes"][1]["lines"][1].update(track="T-9")
    assert any("T-9" in p for p in sc.check(sc.Lesson.model_validate(data), bdir))
    data["scenes"][1]["lines"][1].update(track="T-1", end=9.0)
    assert any("1.5" in p for p in sc.check(sc.Lesson.model_validate(data), bdir))
    (bdir / "t1.wav").unlink()
    data["scenes"][1]["lines"][1].update(end=1.0)
    assert any("t1.wav" in p for p in sc.check(sc.Lesson.model_validate(data), bdir))


@pytest.mark.parametrize("patch", [
    lambda d: d["scenes"][1]["lines"].append({"a": "x", "mark": "18"}),            # mark ngoài cảnh passage
    lambda d: d["scenes"][1]["lines"].append({"a": "x", "track": "T-1"}),          # vừa nói vừa phát
    lambda d: d["scenes"][1]["lines"].append({"track": "T-1", "start": 2, "end": 1}),  # end trước start
    lambda d: d["scenes"][1]["lines"].append({"b": "x", "start": 1}),              # start không kèm track
    lambda d: d["scenes"][0]["items"][0].pop("text"),                              # passage thiếu chữ
])
def test_bad_reading_scripts_are_rejected(patch):
    data = copy.deepcopy(READING)
    patch(data)
    with pytest.raises((ValidationError, ValueError)):
        sc.Lesson.model_validate(data)


def test_hidden_captions_are_gone():
    """`hide_text` ("Listen carefully…", lời ẩn khỏi thanh phụ đề) bỏ từ đợt 48 (người học: "ko được ẩn transcript luôn show
    transcript của người nói"): kịch bản còn dòng này thì báo lỗi rõ, không âm thầm bỏ qua."""
    data = copy.deepcopy(EXAM)
    data["scenes"][0]["hide_text"] = True
    with pytest.raises(ValueError, match="hide_text"):
        sc.Lesson.model_validate(data)


SUBBED = {"track": "T-1", "note": "Track 1", "start": 0.2, "end": 1.4,
          "sub": [[0.2, "Hello, I'd like a ticket."], [0.8, "Eighteen, please."]]}


def _subbed(line: dict) -> dict:
    data = copy.deepcopy(READING)
    data["scenes"][1]["lines"][1] = line
    return data


def test_book_audio_shows_the_line_being_said(tmp_path):
    """Đợt 48 (người học: "kể cả audio nói cũng phải show transcript ra luôn"): đoạn nghe có `sub` hiện từng câu ở thanh
    phụ đề, đổi đúng giây câu đó bắt đầu; câu đầu hiện từ đầu đoạn, câu cuối tới hết đoạn."""
    bdir = _reading_book(tmp_path)
    lesson = sc.Lesson.model_validate(_subbed(copy.deepcopy(SUBBED)))
    assert sc.check(lesson, bdir) == []
    tl = timeline.build(lesson, tts.Silent(), say=quiet, book_dir=bdir)
    audio = [f for f in tl.frames if f.audio]
    assert [(f.text, f.note) for f in audio] == [("Hello, I'd like a ticket.", "Track 1"), ("Eighteen, please.", "Track 1")]
    assert abs(audio[0].dur - 0.6) < 0.01                      # 0,2 → 0,8
    assert abs(audio[1].dur - (0.6 + lesson.gap)) < 0.01         # 0,8 → 1,4, rồi chỗ nghỉ sau câu
    assert abs(sum(f.dur for f in tl.frames) - tl.total) < 1e-6
    slides = Slides(lesson, bdir)
    box = (40, 562, W - 40, 704)                                  # thanh phụ đề
    said = [slides.render(f, 0.5).crop(box).tobytes() for f in audio]
    bare = slides.render(dataclasses.replace(audio[0], text=""), 0.5).crop(box).tobytes()   # kiểu cũ: chỉ nhãn track
    assert said[0] != said[1] and bare not in said


@pytest.mark.parametrize("patch,msg", [
    (lambda ln: ln.update(sub=[[0.2, "a"], [0.2, "b"]]), "tăng dần"),
    (lambda ln: ln.update(sub=[[0.1, "a"]]), "nằm trong đoạn"),                    # trước `start`
    (lambda ln: ln.update(sub=[[0.2, "a"], [1.4, "b"]]), "nằm trong đoạn"),        # từ `end` trở đi
    (lambda ln: ln.update(sub=[[0.2, " "]]), "trống"),
    (lambda ln: ln.clear() or ln.update(b="Eighteen.", sub=[[0.2, "a"]]), "chỉ dùng cho đoạn nghe"),
])
def test_bad_subtitles_are_rejected(patch, msg):
    line = copy.deepcopy(SUBBED)
    patch(line)
    with pytest.raises(ValueError, match=msg):
        sc.Lesson.model_validate(_subbed(line))


def test_subs_tool_drafts_selects_and_fills(tmp_path):
    from lesson_video import subs
    words = [(0.55, 0.8, "Hello."), (1.0, 1.3, "How"), (1.3, 1.5, "are"), (1.5, 1.9, "you?"),
             (4.05, 4.3, "Fine,"), (4.3, 4.6, "thanks.")]
    assert subs.draft(words, 0.0, None) == [[0.4, "Hello. How are you?"], [3.9, "Fine, thanks."]]  # mẩu ngắn sát nhau gộp
    assert subs.draft(words, 3.0, None) == [[3.9, "Fine, thanks."]]
    assert subs.draft([(0.55, 0.9, "until1956,"), (1.0, 1.3, "the"), (1.3, 1.6, "house.")], 0, None) == [
        [0.4, "Until 1956, the house."]]                                               # số dính chữ thì tách
    long = ("we looked at the top view of the brain and the parts it is made of, "
            "and now we are going to look at a much more complex diagram of the centre").split()
    cues = subs.draft([(10 + k * 0.3, 10.25 + k * 0.3, w) for k, w in enumerate(long)], 10.0, None)
    assert [c[1][:7] for c in cues] == ["We look", "and now"] and cues[0][1].endswith("made of,")  # câu dài chia ở dấu phẩy
    # lời chép chia đoạn giữa câu: từ chức năng đầu đoạn sau viết thường lại
    got = subs.words_of({"segments": [{"end": 2.0, "words": [[0.55, "Of"], [0.8, "course,"]]},
                                      {"end": 4.0, "words": [[2.5, "You"], [2.8, "must."]]}]})
    assert [w for _, _, w in got] == ["Of", "course,", "you", "must."]

    cues = [[0.0, "A."], [2.0, "B."], [5.0, "C."], [9.0, "D."]]
    assert subs.select(cues, 2.0, 8.0) == [[2.0, "B."], [5.0, "C."]]
    assert subs.select(cues, 3.0, 8.0) == [[3.0, "B."], [5.0, "C."]]   # câu đang nói dở lúc đoạn bắt đầu
    assert subs.select(cues, 6.0, 9.2) == [[6.0, "C."]]                # D sát cuối đoạn (chỉ lóe lên): bỏ
    assert subs.select(cues, 9.5, None) == [[9.5, "D."]]
    # đoạn cắt giữa một câu phụ đề (đợt 70): chữ hiện mà không có tiếng; tách câu thì hết, mẩu một từ thì bỏ qua
    said = [(1.0, 1.4, "They're"), (1.4, 1.8, "simple."), (3.0, 3.3, "So"), (3.3, 3.6, "they"), (3.6, 4.0, "help.")]
    whole = [[0.9, "Greg: They're simple. So they help."], [5.0, "Paula: OK."]]
    assert subs.unheard(whole, said, 0.9, 2.5) == ["So they help."] and subs.unheard(whole, said, 0.9, 4.6) == []
    assert subs.unheard(whole, said, 2.9, 4.6) == ["They're simple."]
    assert subs.unheard([[0.9, "Greg: They're simple."], [2.9, "Greg: So they help."]], said, 0.9, 2.5) == []
    assert subs.unheard(whole, said, 1.4, 4.6) == []                    # chỉ thiếu một từ đầu câu
    # mất đúng từ cuối câu, hoặc đoạn nghe hết giữa từ cuối trước chỗ nghỉ (đợt 72)
    assert subs.unheard(whole, said, 0.9, 3.5) == ["help."]
    assert [subs.clipped_word(said, t) for t in (1.5, 1.9, 3.35, 3.75, 3.95, None)] == ["simple.", None, None, "help.", None, None]

    bdir = mini_book(tmp_path)
    (bdir / "work" / "transcripts").mkdir(parents=True)
    (bdir / "work" / "subs.json").write_text(json.dumps({"T-1": cues}), encoding="utf-8")
    text = "scenes:\n  - kind: blanks\n    lines:\n      - {track: T-1, note: Track 1, start: 2, end: 8}\n      - {b: Done.}\n"
    new, notes = subs.fill(text, bdir)
    assert notes == ["T-1 2–8: 2 câu (đã soát)"]
    lines = yaml.safe_load(new)["scenes"][0]["lines"]
    assert lines == [{"track": "T-1", "note": "Track 1", "start": 2, "end": 8, "sub": [[2.0, "B."], [5.0, "C."]]},
                     {"b": "Done."}]
    assert subs.fill(new, bdir)[0] == new                               # đã có `sub` thì để nguyên
    (bdir / "work" / "subs.json").write_text(json.dumps({"T-1": [[2.0, "B!"], [5.0, "C!"]]}), encoding="utf-8")
    again = yaml.safe_load(subs.fill(new, bdir, refresh=True)[0])["scenes"][0]["lines"]
    assert again[0]["sub"] == [[2.0, "B!"], [5.0, "C!"]] and again[1] == {"b": "Done."}
    # track chưa soát: bản nháp từ lời chép; chưa chép thì nhắc chạy transcribe
    (bdir / "work" / "transcripts" / "T-2.json").write_text(json.dumps({"segments": [
        {"end": 2.0, "words": [[0.55, "Of"], [0.8, "course,"]]}, {"end": 4.0, "words": [[2.5, "You"], [2.8, "must."]]}]}),
        encoding="utf-8")
    new, notes = subs.fill("    - {track: T-2}\n    - {track: T-3}", bdir)
    assert "NHÁP" in notes[0] and "transcribe" in notes[1]
    assert yaml.safe_load(new) == [{"track": "T-2", "sub": [[0.4, "Of course, you must."]]}, {"track": "T-3"}]


@pytest.mark.skipif(not shutil.which("ffmpeg"), reason="cần ffmpeg")
def test_still_loud_hears_speech_after_the_end_of_a_clip(tmp_path):
    """Mốc hết từ trong lời chép hay trễ hơn tiếng thật: đoạn nghe chỉ bị coi là cắt giữa từ khi ngay sau `end` file còn to."""
    import math
    import wave
    from lesson_video import subs
    p = tmp_path / "a.wav"
    with wave.open(str(p), "wb") as w:
        w.setparams((1, 2, 8000, 0, "NONE", ""))
        for k in range(16000):
            w.writeframesraw(int(9000 * math.sin(k * 0.4) if k < 8000 else 0).to_bytes(2, "little", signed=True))
    assert subs.still_loud(p, 0.5) and not subs.still_loud(p, 1.1) and not subs.still_loud(p, 2.5)


def test_unit4_on_book_audio_always_shows_the_words():
    """Đợt 48: video từ Unit 4 trở đi không còn đoạn nghe nào chỉ hiện nhãn track — mọi dòng `track` (trừ cảnh jp, nơi câu
    hiện ở thẻ) có `sub`, và `sub` khớp phụ đề đã soát `work/subs.json` của sách (sửa ở đó rồi chạy
    `python -m lesson_video subs <kịch bản> --write --refresh`). Unit 1–3 của IELTS chưa dựng lại (người học: "chỉ tạo lại
    video của unit 4 và về sau thôi"); English Unlimited A2 đủ mọi unit (đợt 74). Đoạn nghe không cắt giữa câu phụ đề, không
    hết giữa từ cuối (`cut_lines`)."""
    from lesson_video import subs
    seen = 0
    for bdir in sorted(p for p in (ROOT / "books").iterdir() if (p / "lessons").is_dir()):
        reviewed = subs.load_reviewed(bdir)
        for path in sorted((bdir / "lessons").glob("U*.yaml")):
            if int(re.match(r"U(\d+)", path.stem).group(1)) < 4 and bdir != EU_A2:
                continue   # English Unlimited A2: Intro và Unit 1–3 đã làm lại (đợt 71–74)
            lesson = sc.load(path)
            assert subs.cut_lines(lesson, bdir) == [], f"{bdir.name}/{path.name}"
            for scene in lesson.scenes:
                for ln in scene.lines:
                    if not ln.track or scene.kind == "jp":
                        continue
                    seen += 1
                    where = f"{bdir.name}/{path.name}: đoạn nghe {ln.track} {ln.start}–{ln.end}"
                    assert ln.sub, f"{where} chưa có phụ đề `sub` — python -m lesson_video subs {path} --write"
                    assert ln.track in reviewed, f"{where}: chưa có trong work/subs.json"
                    want = subs.select(reviewed[ln.track], ln.start, ln.end)
                    assert [[t, x] for t, x in ln.sub] == want, f"{where}: `sub` khác work/subs.json — chạy subs --write --refresh"
    assert seen >= 70


def test_split_letter_keeps_total_word_count(tmp_path):
    data = copy.deepcopy(WRITING)
    data["scenes"][2]["words"] = 167
    lesson = sc.Lesson.model_validate(data)
    assert lesson.scenes[2].words == 167 and lesson.scenes[0].words is None
    tl = timeline.build(lesson, tts.Silent(), say=quiet)
    slides = Slides(lesson, mini_book(tmp_path))
    assert slides.render(tl.frames[-1], 1.0).size == (W, H)


def test_image_grid_mcq_wrap_and_long_passage(tmp_path):
    """Dải 4 tranh xếp thành lưới 2×2; phương án dài xuống dòng; bài đọc dài thu gọn đoạn khác, tô cụm từ qua dòng."""
    import pymupdf
    bdir = mini_book(tmp_path)
    doc = pymupdf.open()
    page = doc.new_page(width=400, height=200)
    for k in range(4):
        page.draw_rect(pymupdf.Rect(k * 100, 0, k * 100 + 90, 100), color=(0, 0, 0), fill=(k / 4, 0.5, 0.5))
    doc.save(bdir / "cb.pdf")
    book = json.loads((bdir / "book.json").read_text(encoding="utf-8"))
    book["files"]["course-book"] = {"kind": "pdf", "path": "cb.pdf", "pages": 1}
    (bdir / "book.json").write_text(json.dumps(book), encoding="utf-8")
    long = " ".join(["Some people think this job is boring and repetitive, but it is the best job I ever had."] * 6)
    data = copy.deepcopy(WRITING)
    data["scenes"] = [
        {"kind": "match", "image": {"pdf": "course-book", "page": 1, "clip": [0, 0, 400, 100], "grid": 4},
         "items": [{"n": "a", "q": "photo a", "answer": "1"}], "lines": [{"a": "Photo a.", "reveal": "a"}]},
        {"kind": "mcq", "items": [{"n": 12, "q": "The woman…", "answer": "c",
                                   "options": ["is very interested.", "is not at all interested.",
                                               "doesn't understand what the man wants at all, because he talks too fast."]}],
         "lines": [{"a": "Twelve.", "focus": 0, "reveal": 12}]},
        {"kind": "passage", "items": [{"label": L, "text": long} for L in "ABCD"],
         "lines": [{"a": "Text B.", "focus": 1, "mark": "boring and repetitive, but it is the best job I ever had. Some people"}]},
    ]
    lesson = sc.Lesson.model_validate(data)
    assert lesson.scenes[0].image.grid == 4
    slides = Slides(lesson, bdir)
    pic = slides.images[0]
    assert pic.height > pic.width * 0.6                  # 4 tranh nằm ngang → lưới 2 hàng, gần vuông
    tl = timeline.build(lesson, tts.Silent(), say=quiet)
    for fr in tl.frames:
        assert slides.render(fr, fr.start / tl.total).size == (W, H)
    data["scenes"][0]["image"]["grid"] = 9               # tối đa 6 tranh
    with pytest.raises((ValidationError, ValueError)):
        sc.Lesson.model_validate(data)



def test_letter_scene_shows_the_words_spoken_beside_the_letter(tmp_path):
    """Đợt 56 (U11-consolidation-1): câu dẫn, câu nhận xét trong cảnh letter không phải chữ trong thư nên phải hiện ở khung lời
    (đợt 48, người học: "ko được ẩn transcript"), trang thư thu lại nhường chỗ; lúc đọc thư thì thư dùng cả chiều cao như cũ."""
    from lesson_video.slides import C, beside_letter
    data = copy.deepcopy(WRITING)
    data["scenes"] = [{"kind": "letter", "items": [{"text": "Dear Sam,"}, {"text": "It was a good day at the beach with my sister."}],
                       "lines": [{"a": "Now listen to the letter."}, {"read": "b", "focus": 0}, {"read": "b", "focus": 1},
                                 {"a": "Good."}, {"b": "It was a good day at the beach."}]}]
    lesson = sc.Lesson.model_validate(data)
    slides = Slides(lesson, mini_book(tmp_path))
    tl = timeline.build(lesson, tts.Silent(), say=quiet)
    spoken = {fr.text: fr for fr in tl.frames if fr.text}
    assert [beside_letter(lesson.scenes[0], fr) for fr in spoken.values()] == [True, False, False, True, False]
    rgb = lambda c: tuple(int(c[k:k + 2], 16) for k in (1, 3, 5))
    for fr in spoken.values():
        img, beside = slides.render(fr, 0.5), beside_letter(lesson.scenes[0], fr)
        bar = lesson.speakers[fr.speaker].color if beside else C["bg"]          # vạch màu người nói bên trái khung lời
        assert img.getpixel((44, 633)) == rgb(bar), fr.text
        assert img.getpixel((470, 690)) == rgb(C["card"] if beside else "#FFFDF8"), fr.text   # khung lời / trang thư


def test_image_rotate_levels_tilted_printing(tmp_path):
    """Thẻ, quảng cáo in nghiêng (đợt 56: FEELGOOD tr. 143, thẻ đề tr. 147): `rotate` xoay cả trang quanh tâm trang nên dòng chữ
    nằm ngang, `clip` tính trên trang đã xoay; không ghi thì vẽ như cũ."""
    import math

    import pymupdf
    bdir = mini_book(tmp_path)
    doc = pymupdf.open()
    dx, dy = 150 * math.cos(math.radians(3)), 150 * math.sin(math.radians(3))
    page = doc.new_page(width=400, height=200)
    page.draw_line((200 - dx, 100 + dy), (200 + dx, 100 - dy), color=(0, 0, 0), width=2)   # dốc lên về bên phải 3 độ
    doc.save(bdir / "cb.pdf")
    book = json.loads((bdir / "book.json").read_text(encoding="utf-8"))
    book["files"]["course-book"] = {"kind": "pdf", "path": "cb.pdf", "pages": 1}
    (bdir / "book.json").write_text(json.dumps(book), encoding="utf-8")
    data = copy.deepcopy(WRITING)

    def picture(**turn):
        data["scenes"] = [{"kind": "figure", "image": {"pdf": "course-book", "page": 1, "clip": [60, 85, 340, 115], **turn},
                           "lines": [{"a": "Look at the card."}]}]
        return Slides(sc.Lesson.model_validate(data), bdir).images[0].convert("L")

    def middle(im, x):   # dòng giữa của nét kẻ ở cột x
        rows = [y for y in range(im.height) if im.getpixel((x, y)) < 128]
        return sum(rows) / len(rows)

    flat, level = picture(), picture(rotate=3)
    assert abs(flat.width - level.width) <= 2 and abs(flat.height - level.height) <= 1   # cùng vùng cắt, chỉ khác cách làm tròn
    assert middle(flat, 60) - middle(flat, 718) > 30
    assert abs(middle(level, 60) - middle(level, 718)) < 1.5 and abs(middle(level, 389) - 41.5) < 1.5
    assert picture(rotate=0).tobytes() == flat.tobytes()
    with pytest.raises((ValidationError, ValueError)):
        picture(rotate=50)


def test_figure_and_side_pictures_frame_the_focused_box(tmp_path):
    """Hình trong sách (đợt 29): cảnh figure vẽ hình lớn, bullets / câu điền từ đặt hình bên trái; mục đang nói có `box`
    thì đóng khung đỏ đúng vùng đó trên hình (điểm PDF như `clip`)."""
    import pymupdf
    from lesson_video.slides import BOTTOM, C, TOP, _hex
    bdir = mini_book(tmp_path)
    doc = pymupdf.open()
    page = doc.new_page(width=400, height=300)
    page.draw_rect(pymupdf.Rect(50, 50, 150, 150), color=(0, 0, 1), fill=(0, 0, 1))
    page.draw_rect(pymupdf.Rect(250, 150, 350, 250), color=(0, 0.6, 0), fill=(0, 0.6, 0))
    doc.save(bdir / "cb.pdf")
    book = json.loads((bdir / "book.json").read_text(encoding="utf-8"))
    book["files"]["course-book"] = {"kind": "pdf", "path": "cb.pdf", "pages": 1}
    (bdir / "book.json").write_text(json.dumps(book), encoding="utf-8")
    img = {"pdf": "course-book", "page": 1, "clip": [0, 0, 400, 300]}
    data = copy.deepcopy(WRITING)
    data["scenes"] = [
        {"kind": "figure", "heading": "Family tree", "image": img,
         "items": [{"box": [50, 50, 150, 150], "label": "uncle"}, {"box": [250, 150, 350, 250]}],
         "lines": [{"a": "This is Paul.", "focus": 0}, {"a": "And Jane.", "focus": 1}]},
        {"kind": "bullets", "image": img, "items": [{"en": "uncle", "vi": "chú, bác, cậu", "box": [50, 50, 150, 150]}],
         "lines": [{"a": "Uncle.", "focus": 0}]},
        {"kind": "blanks", "image": img, "items": [{"n": 1, "q": "Paul is Luke's ___.", "answer": "uncle"}],
         "lines": [{"a": "Paul is Luke's uncle.", "focus": 0, "reveal": 1}]},
    ]
    lesson = sc.Lesson.model_validate(data)
    slides = Slides(lesson, bdir)
    assert set(slides.images) == {0, 1, 2}
    tl = timeline.build(lesson, tts.Silent(), say=quiet)
    shot = {(fr.scene, fr.focus): slides.render(fr, fr.start / tl.total) for fr in tl.frames if fr.speaker}
    assert all(im.size == (W, H) for im in shot.values())
    pic, red = slides.images[0], _hex(C["red"])
    s = min((W - 120) / pic.width, (BOTTOM - 4 - TOP) / pic.height)
    w, h = int(pic.width * s), int(pic.height * s)
    px, py, k = int(60 + (W - 120 - w) / 2), int(TOP + (BOTTOM - 4 - TOP - h) / 2), 200 / 72 * s
    box0 = [int(px + 50 * k) - 3, int(py + 50 * k) - 3, int(px + 150 * k) + 3, int(py + 150 * k) + 3]

    def reds(im):
        return sum(im.getpixel((x, y)) == red for x in range(box0[0], box0[2]) for y in range(box0[1], box0[3]))
    assert reds(shot[(0, 0)]) > 300 and reds(shot[(0, 1)]) == 0          # khung chỉ hiện khi đang nói tới mục đó
    # đợt 50: `box` là danh sách khung (từ rẽ góc trong ô chữ) → vẽ mọi đoạn, mỗi đoạn đúng chỗ
    data["scenes"] = [{"kind": "figure", "image": img, "items": [{"box": [[50, 50, 150, 150], [250, 150, 350, 250]], "label": "date of birth"}],
                       "lines": [{"a": "Date of birth.", "focus": 0}]}]
    two = sc.Lesson.model_validate(data)
    s2 = Slides(two, bdir)
    fr2 = next(fr for fr in timeline.build(two, tts.Silent(), say=quiet).frames if fr.speaker)
    im2 = s2.render(fr2, 0.5)
    box1 = [int(px + 250 * k) - 3, int(py + 150 * k) - 3, int(px + 350 * k) + 3, int(py + 250 * k) + 3]
    assert reds(im2) > 300
    assert sum(im2.getpixel((x, y)) == red for x in range(box1[0], box1[2]) for y in range(box1[1], box1[3])) > 300
    assert sc.box_rects([1, 2, 3, 4]) == [[1, 2, 3, 4]] and len(sc.box_rects([[1, 2, 3, 4], [5, 6, 7, 8]])) == 2
    L = 52 + int(pic.width * min(560 / pic.width, (BOTTOM - 4 - TOP) / pic.height)) + 22
    assert shot[(1, 0)].getpixel((L + 30, TOP + 26)) == red                # số thứ tự của danh sách nằm bên phải hình
    for bad in ({"kind": "figure", "items": [], "lines": [{"a": "x"}]},                       # figure cần image
                {"kind": "qa", "image": img, "items": [{"q": "a", "a": "b"}], "lines": [{"a": "x"}]},
                {"kind": "blanks", "image": img, "items": [{"n": 1, "answer": "uncle"}], "lines": [{"a": "x"}]},
                {"kind": "figure", "image": {**img, "grid": 2}, "items": [{"box": [0, 0, 10, 10]}], "lines": [{"a": "x"}]},
                {"kind": "figure", "image": img, "items": [{"box": [50, 50, 10, 10]}], "lines": [{"a": "x"}]},
                {"kind": "figure", "image": img, "items": [{"box": [[0, 0, 10, 10], [5, 5, 1, 1]]}], "lines": [{"a": "x"}]}):
        data["scenes"] = [bad]
        with pytest.raises((ValidationError, ValueError)):
            sc.Lesson.model_validate(data)

SHADOW = {
    "id": "T-5", "activity": "U01-speaking-vocab", "title": "Unit 1", "subtitle": "More practice",
    "speakers": LESSON["speakers"],
    "scenes": [
        {"kind": "shadow", "chapter": "Repeat", "heading": "Listen and repeat",
         "items": [{"text": "There are five of us: my parents, my sister and me.", "by": "b", "vi": "Nhà tôi có năm người.",
                    "tip": "five of us → /faɪvəvʌs/"},
                   {"text": "My family is big."}],
         "lines": [{"a": "Repeat after Ben."},
                   {"b": "There are five of us: my parents, my sister and me.", "focus": 0, "echo": True},
                   {"a": "My family is big.", "focus": 1, "echo": True, "note": "Say it!"}]},
        {"kind": "letter", "roles": {"b": "candidate"}, "items": [{"text": "I'd like to talk about my grandfather."}],
         "lines": [{"read": "b", "focus": 0}]},
    ],
}


def test_echo_leaves_room_to_repeat_and_shadow_renders(tmp_path):
    """`echo`: sau câu mẫu là khoảng lặng đếm ngược dài theo câu (≈ 1,3 lần + 1 giây) để người học nhắc lại."""
    lesson = sc.Lesson.model_validate(copy.deepcopy(SHADOW))
    assert lesson.scenes[0].lines[1].echo and not lesson.scenes[0].lines[0].echo
    tl = timeline.build(lesson, tts.Silent(), say=quiet)
    for a, b in zip(tl.frames, tl.frames[1:]):
        assert abs(a.start + a.dur - b.start) < 1e-6
    k = next(i for i, f in enumerate(tl.frames) if f.speaker == "b" and f.scene == 0)
    said = 0.4 + 0.06 * len(SHADOW["scenes"][0]["items"][0]["text"])        # câu đọc bằng bộ đọc im lặng dài bao nhiêu
    rest = tl.frames[k + 1:]
    cd = [f for f in rest[:next(i for i, f in enumerate(rest) if f.countdown is None)]]
    assert [f.countdown for f in cd] == list(range(timeline.echo_seconds(said), 0, -1))
    assert timeline.echo_seconds(said) == 6 and timeline.echo_seconds(0.5) == 3     # tối thiểu 3 giây
    assert abs(sum(f.dur for f in cd) - 6) < 1e-6
    assert all(f.focus == 0 and f.note == "Your turn — repeat after Ben" and "Ben" in f.vi for f in cd)
    assert any(f.countdown and f.note == "Say it!" for f in tl.frames)                # ghi chú riêng thay câu mặc định
    slides = Slides(lesson, mini_book(tmp_path))
    for fr in tl.frames:                                                          # danh sách câu, câu đang luyện, đếm ngược, bài nói có vai
        assert slides.render(fr, fr.start / tl.total).size == (W, H)


@pytest.mark.parametrize("patch", [
    lambda d: d["scenes"][0]["lines"].append({"wait": 2, "echo": True}),            # echo chỉ cho câu thoại
    lambda d: d["scenes"][1]["lines"][0].update(echo=True),                          # thư / bài nói không có chỗ đếm ngược
    lambda d: d["scenes"][0]["items"][1].pop("text"),                                # câu mẫu thiếu chữ
    lambda d: d["scenes"][0]["items"][0].update(by="zed"),                           # người nói không có thật
])
def test_bad_shadow_scripts_are_rejected(patch):
    data = copy.deepcopy(SHADOW)
    patch(data)
    with pytest.raises((ValidationError, ValueError)):
        sc.Lesson.model_validate(data)


def test_transcribe_segments_and_words():
    """Chép lời: phần có tiếng nằm giữa các khoảng lặng, gộp thành đoạn ≤ 18 giây; mảnh từ ghép thành từ có mốc."""
    from lesson_video import transcribe as tr
    spans = tr.speech_spans([(0.0, 1.3), (2.0, 2.1), (5.0, 7.5)], duration=9.0)
    assert spans == [[1.3, 2.0], [2.1, 5.0], [7.5, 9.0]]          # mẩu 0,1 giây ở 2.0–2.1 không phải tiếng
    assert tr.group(spans) == [[1.3, 5.0], [7.5, 9.0]]           # nghỉ 2,5 giây thì tách đoạn
    assert tr.group([[0, 10], [10.5, 20]], max_len=18) == [[0, 10], [10.5, 20]]
    assert tr.words(["▁Hello", ",", "▁Agat", "a", "."], [0.0, 0.4, 1.0, 1.3, 1.5], offset=20.0) == [
        [20.0, "Hello,"], [21.0, "Agata."]]
    book = {"files": {"cb": {"kind": "pdf"}, "1.1": {"kind": "audio"}, "1.2": {"kind": "audio"}, "1.10": {"kind": "audio"}}}
    assert tr.track_ids(book, "1.1", "1.10") == ["1.1", "1.2", "1.10"] and tr.track_ids(book, "1.2") == ["1.2"]
    with pytest.raises(tr.ASRError):
        tr.track_ids(book, "1.10", "1.1")



def test_phoneme_review_flags_known_misreadings():
    """Soát cách đọc: chọn câu có số, tên riêng, từ đồng tự; cảnh báo lỗi đã gặp (động từ use đọc /juːs/, Ho Chi Minh,
    chữ Việt có dấu bị đánh vần từng chữ cái, chữ cái A giữa câu đọc như mạo từ — đợt 52; Mm đọc thành em-em, động từ record
    đọc như danh từ — đợt 53). Danh từ lives (save lives, their lives) đọc /laɪvz/ là đúng, không báo (đợt 54)."""
    from lesson_video import phonemes as ph
    data = copy.deepcopy(LESSON)
    data["scenes"] = [{"kind": "title", "chapter": "Intro", "lines": [
        {"a": "Use these words."},                                          # use (động từ) bị đọc /juːs/ → ⚠
        {"a": "Can I use your phone?"},                                     # /juːz/: đúng
        {"b": "My mother lives in Hue.", "say": "My mother livz in Whey."},  # đã sửa bằng `say`
        {"b": "Hello there."},                                              # không có gì cần soát
        {"a": "Room 12, please."},                                          # số
        {"b": "When do shops close?"},                                      # close (động từ) bị đọc /kloʊs/ → ⚠ (đợt 26)
        {"a": "I live in Ho Chi Minh City."},                               # Chi đọc /kaɪ/ → ⚠ (đợt 33)
        {"b": "We say tầng mười."},                                         # chữ Việt có dấu bị đánh vần → ⚠ (đợt 34)
        {"b": "We love Tết.", "say": "We love Tet."},                         # đã sửa bằng `say`: soát (tên riêng), không ⚠
        {"a": "The AGV is fast.", "say": "The A G V is fast."},             # chữ cái A đọc /ɐ/ như mạo từ → ⚠ (đợt 52)
        {"b": "BAA runs it.", "say": "B Eigh Eigh runs it."},               # đã sửa bằng `say`
        {"a": "Mm, I think both."},                                         # đánh vần em-em → ⚠ (đợt 53)
        {"b": "Mm, I think both.", "say": "Hmm, I think both."},            # đã sửa bằng `say`: không cần soát
        {"a": "People record their history."},                              # record (động từ) đọc như danh từ → ⚠ (đợt 53)
        {"b": "It was a new world record."},                                # danh từ: đúng
        {"a": "Nurses save lives."},                                        # danh từ (số nhiều của life): đúng (đợt 54)
        {"b": "He lives alone."},                                           # lives (động từ) đọc /laɪvz/ → ⚠
        {"a": "A close friend helped me."},                                 # close (tính từ) đọc /kloʊs/: đúng (đợt 55)
        {"b": "The storm is close, and it's close enough."},                # hai tính từ: đúng (đợt 57)
        {"a": "The last step is close the lid."},                           # is + close + tân ngữ: vẫn là động từ → ⚠
        {"b": "It changed the lives of many people."},                      # danh từ: đúng (đợt 58)
        {"a": "It changed people's working lives."},                        # danh từ, có tính từ đứng trước: đúng (đợt 59)
        {"b": "They won, but it was very close."},                          # tính từ sau very: đúng (đợt 59)
        {"a": "Do not open the door during use."},                          # danh từ (cả "the use of"): đúng (đợt 59)
    ]}]
    lesson = sc.Lesson.model_validate(data)
    fake = {"Use these words.": "jˈuːs ðiːz wˈɜːdz.", "Can I use your phone?": "kæn aɪ jˈuːz jʊɹ fˈoʊn?",
            "My mother livz in Whey.": "maɪ mˈʌðɚ lˈɪvz ɪn wˈeɪ.", "Room 12, please.": "ɹˈuːm twˈɛlv, plˈiːz.",
            "When do shops close?": "wˌɛn dˈuː ʃˈɑːps klˈoʊs?", "I live in Ho Chi Minh City.": "aɪ lˈɪv ɪn hˈoʊ kˈaɪ mˈɪn sˈɪɾi.",
            "We say tầng mười.": "wiː sˈeɪ tˌiːlˌɛɾɚwˌʌnˈiː.", "We love Tet.": "wiː lˈʌv tˈɛt.",
            "The A G V is fast.": "ðɪ ɐ dʒˈiː vˈiː ɪz fˈæst.", "B Eigh Eigh runs it.": "bˈiː ˈeɪ ˈeɪ ɹˈʌnz ɪt.",
            "Mm, I think both.": "ˌɛmˈɛm, aɪ θˈɪŋk bˈoʊθ.", "People record their history.": "pˈiːpəl ɹˈɛkɚd ðɛɹ hˈɪstɚɹi.",
            "It was a new world record.": "ɪt wʌz ɐ nˈuː wˈɜːld ɹˈɛkɚd.", "Nurses save lives.": "nˈɜːsᵻz sˈeɪv lˈaɪvz.",
            "He lives alone.": "hiː lˈaɪvz ɐlˈoʊn.", "A close friend helped me.": "ɐ klˈoʊs fɹˈɛnd hˈɛlpt mˌiː.",
            "The storm is close, and it's close enough.": "ðə stˈɔːɹm ɪz klˈoʊs, ænd ɪts klˈoʊs ɪnˈʌf.",
            "The last step is close the lid.": "ðə lˈæst stˈɛp ɪz klˈoʊs ðə lˈɪd.",
            "It changed the lives of many people.": "ɪt tʃˈeɪndʒd ðə lˈaɪvz ʌv mˈɛni pˈiːpəl.",
            "It changed people's working lives.": "ɪt tʃˈeɪndʒd pˈiːpəlz wˈɜːkɪŋ lˈaɪvz.",
            "They won, but it was very close.": "ðeɪ wˈʌn, bˌʌt ɪt wʌz vˈɛɹi klˈoʊs.",
            "Do not open the door during use.": "duː nˌɑːt ˈoʊpən ðə dˈoːɹ dˈʊɹɹɪŋ jˈuːs."}
    rows = list(ph.review(lesson, lambda text, lang: fake[text]))
    assert [r.text for r in rows] == ["Use these words.", "Can I use your phone?", "My mother livz in Whey.", "Room 12, please.",
                                      "When do shops close?", "I live in Ho Chi Minh City.", "We say tầng mười.", "We love Tet.",
                                      "The A G V is fast.", "B Eigh Eigh runs it.", "Mm, I think both.",
                                      "People record their history.", "It was a new world record.", "Nurses save lives.",
                                      "He lives alone.", "A close friend helped me.",
                                      "The storm is close, and it's close enough.", "The last step is close the lid.",
                                      "It changed the lives of many people.", "It changed people's working lives.",
                                      "They won, but it was very close.", "Do not open the door during use."]
    assert [bool(r.warnings) for r in rows] == [True, False, False, False, True, True, True, False, True, False, True, True, False,
                                                False, True, False, False, True, False, False, False, False]
    assert "yooz" in rows[0].warnings[0] and "cloze" in rows[4].warnings[0] and "Ho Chee Min" in rows[5].warnings[0]
    assert "chữ Việt" in rows[6].warnings[0] and "Eigh" in rows[8].warnings[0]
    assert "Hmm" in rows[10].warnings[0] and "re-cord" in rows[11].warnings[0]
    assert len(list(ph.review(lesson, lambda text, lang: fake.get(text, ""), every=True))) == 24


def test_vocab_cards_from_dictation_and_words(tmp_path):
    """Thẻ từ cho tab Sách (đợt 45): cảnh dictation phần 1 → loại "b", phần 2 → "x", phần 3 (câu) bỏ qua; cảnh words tách
    "nghĩa — ví dụ"; gắn theo unit của hoạt động, theo thứ tự book.json; trùng chữ trong một unit giữ thẻ đầu; vocab.json
    một thẻ một dòng, ghi lại không đổi gì, sách hết thẻ thì xóa file."""
    from lesson_video import vocab
    bdir = tmp_path / "book"
    (bdir / "lessons").mkdir(parents=True)
    book = {"files": {}, "sections": [{"id": "M1", "items": [{"id": "U01", "activities": [{"id": "U01-words"}]},
                                                             {"id": "U02", "activities": [{"id": "U02-a"}]}]}]}
    (bdir / "book.json").write_text(json.dumps(book), encoding="utf-8")
    row = lambda n, a, vi, ex="": {"n": n, "answer": a, "vi": vi, "ex": ex}
    dictation = {"id": "U01-d", "activity": "U01-words", "scenes": [
        {"kind": "title", "chapter": "Giới thiệu"},
        {"kind": "dictation", "chapter": "1. Từ trong sách", "items": [row(1, "invite", "mời", "I'd like to invite you."),
                                                                     row(2, "Invite", "mời (lặp)")]},
        {"kind": "dictation", "items": [row(3, "busy", "bận", "I'm busy.")]},          # cùng phần 1 (không có chapter)
        {"kind": "dictation", "chapter": "2. Từ thêm theo chủ đề", "items": [row(4, "guest", "khách")]},
        {"kind": "dictation", "chapter": "3. Câu giao tiếp", "items": [row(5, "See you!", "Hẹn gặp lại!")]}]}
    words = {"id": "U02-w", "activity": "U02-a", "scenes": [
        {"kind": "words", "chapter": "Từ vựng A2 của bài", "items": [{"w": "health", "pos": "n", "vi": "sức khỏe — health problems"},
                                                                    {"w": "polite", "pos": "adj", "vi": "lịch sự"}]}]}
    for name, data in (("U02-w.yaml", words), ("U01-d.yaml", dictation)):
        (bdir / "lessons" / name).write_text(yaml.safe_dump(data, allow_unicode=True), encoding="utf-8")
    assert vocab.collect(bdir) == {
        "U01": [["invite", "mời", "I'd like to invite you.", "", "b"], ["busy", "bận", "I'm busy.", "", "b"],
                ["guest", "khách", "", "", "x"]],
        "U02": [["health", "sức khỏe", "health problems", "n", "b"], ["polite", "lịch sự", "", "adj", "b"]]}
    assert cli.main(["vocab", str(bdir)]) == 0
    path = bdir / "lessons" / "vocab.json"
    text = path.read_text(encoding="utf-8")
    assert json.loads(text)["items"] == vocab.collect(bdir) and len(text.splitlines()) == 1 + 2 + 3 + 2 + 2 + 1
    mtime = path.stat().st_mtime_ns
    vocab.write(bdir)
    assert path.stat().st_mtime_ns == mtime                                      # không đổi thì không ghi lại
    for name in ("U01-d.yaml", "U02-w.yaml"):
        (bdir / "lessons" / name).unlink()
    assert vocab.write(bdir) is None and not path.exists()


@pytest.mark.parametrize("bdir,has", [(OWS, True), (EU_A2, True), (REAL, False), (GENKI, False)],
                         ids=["ows", "eu-a2", "ielts", "genki"])
def test_committed_vocab_matches_scripts(bdir, has):
    """lessons/vocab.json đã commit đúng bằng bản sinh lại từ kịch bản (build tự cập nhật; quên thì chạy
    python -m lesson_video vocab <thư mục sách>)."""
    from lesson_video import vocab
    path = bdir / "lessons" / vocab.FILE
    items = vocab.collect(bdir)
    assert bool(items) == has == path.exists()
    if has:
        assert path.read_text(encoding="utf-8") == vocab.dumps(items)
        assert all(c[0] and c[1] and c[4] in ("b", "x") for rows in items.values() for c in rows)
