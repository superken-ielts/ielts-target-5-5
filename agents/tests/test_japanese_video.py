"""Video tiếng Nhật (lộ trình N5): furigana, romaji, cảnh `jp` ba tầng, tốc độ từng câu, đối chiếu cách đọc."""
import copy
import json
from pathlib import Path

import pytest

from lesson_video import ja, jpcard, script as sc, timeline, tts
from lesson_video.slides import H, W, Slides

JP = {
    "id": "J-1", "activity": "U01-part-a", "title": "Unit 1", "subtitle": "Part A", "tag": "TARGET N5 • 5.0",
    "gap": 0, "scene_gap": 0,
    "speakers": {
        "emma": {"name": "Emma", "role": "grammar & topic guide", "voice": {"kokoro": "bf_emma"}, "color": "#00A8B5",
                 "speed": 1.0},
        "yuki": {"name": "Yuki", "role": "Japanese tutor", "lang": "ja", "voice": {"kokoro": "jf_alpha"},
                 "color": "#F39C12", "speed": 0.88},
    },
    "scenes": [
        {"kind": "jp", "chapter": "Pattern", "heading": "Unit 1.1: Core Pattern [ X は Y です ]",
         "items": [{"jp": "X は Y です", "romaji": "X wa Y desu", "en": "'Wa' marks the topic.",
                    "vi": "Trợ từ 'は' (đọc là 'wa') đánh dấu chủ đề."}],
         "lines": [{"emma": "Our first grammar point is X wa Y des.", "pause": 0.6}]},
        {"kind": "jp", "chapter": "Shadowing", "heading": "Shadowing: Time",
         "items": [{"jp": "いま、{午前九時半|ごぜんくじはん}です。わたしは{IT|アイティー}の{会社員|かいしゃいん}です。",
                    "romaji": "Ima, gozen ku-ji han desu. Watashi wa ai-tii no kaishain desu.",
                    "en": "It is 9:30 AM now. I am an IT company employee.",
                    "vi": "Bây giờ là 9 giờ rưỡi sáng. Tôi là nhân viên công ty IT."}],
         "lines": [{"yuki": "いま、午前九時半です。わたしはITの会社員です。",
                    "say": "いま、午前くじ半です。わたしはアイティーの会社員です。", "pause": 1.8, "speed": 0.9}]},
    ],
}


def quiet(_msg):
    pass


def lesson(patch=None):
    data = copy.deepcopy(JP)
    if patch:
        patch(data)
    return sc.Lesson.model_validate(data)


# ---------- furigana, romaji (không cần misaki) ----------
def test_ruby_markup():
    text = "わたしは {留学生|りゅうがくせい}です。{IT|アイティー}"
    assert ja.plain(text) == "わたしは 留学生です。IT"
    assert ja.reading(text) == "わたしは りゅうがくせいです。アイティー"
    assert ja.segments("{持|も}ち{物|もの}") == [("持", "も"), ("ち", None), ("物", "もの")]
    assert ja.kana_only(ja.reading(text)) == "ワタシハリュウガクセイデスアイティー"
    assert ja.check_markup(text) == []
    assert "chữ Hán chưa có furigana: 何" in ja.check_markup("お{仕事|しごと}は何ですか")[0]
    assert "furigana trống" in ja.check_markup("{学生|}")[0]
    assert "phải viết bằng kana" in ja.check_markup("{学生|学生}")[0]
    assert "viết sai" in ja.check_markup("{学生|がくせい です")[0]


@pytest.mark.parametrize("kana,romaji", [
    ("りゅうがくせい", "ryuugakusei"), ("コーヒー", "koohii"), ("アイティー", "aitii"), ("ソフトウェア", "sofutowea"),
    ("いっしょ", "issho"), ("にじゅうはっさい", "nijuuhassai"), ("マッチャ", "matcha"), ("ファン", "fan"),
    ("じゃないです", "janaidesu"), ("ちょっと", "chotto"), ("べんきょう", "benkyou"), ("にっ ぽん", "nippon"),
])
def test_kana_romaji(kana, romaji):
    assert ja.kana_romaji(kana).replace(" ", "") == romaji


def test_romaji_normalisation():
    assert ja.norm_romaji("Nijuu-hassai desu. / Watashi wa ai-tii") == "nijuuhassaidesuwatashiwaaitii"
    assert ja.norm_romaji("shimbun, matcha") == ja.norm_romaji("shinbun, maccha")
    # GENKI viết romaji theo cách phát âm: gakusee, Soo desu ka, Tookyoo
    assert ja.norm_romaji("Gakusee desu. Soo desu ka.") == ja.norm_romaji("gakusei desu. sou desu ka.")
    assert ja.norm_romaji("Tōkyō") == ja.norm_romaji("Tookyoo") == ja.norm_romaji("toukyou")


# ---------- cảnh jp ----------
def test_jp_scene_validates():
    les = lesson()
    assert les.speakers["yuki"].lang == "ja" and les.speakers["emma"].lang == "en"
    ln = les.scenes[1].lines[0]
    assert (ln.speed, ln.pause, ln.spoken) == (0.9, 1.8, JP["scenes"][1]["lines"][0]["say"])


@pytest.mark.parametrize("patch,msg", [
    (lambda d: d["scenes"][0]["items"].append({"jp": "何です"}), "thẻ 1: chữ Hán chưa có furigana: 何"),
    # thẻ đố (quiz) được để chữ Hán không furigana, thẻ thường thì không
    (lambda d: d["scenes"][0]["items"].extend([{"jp": "六百円", "quiz": True}, {"jp": "何"}]), "thẻ 2: chữ Hán chưa có furigana"),
    (lambda d: d["scenes"][0]["lines"].append({"emma": "This one.", "hl": 4}), r"`hl` \[4\] vượt số chữ của thẻ 0 \(4 chữ"),
    (lambda d: d["scenes"][0]["lines"].append({"emma": "This one.", "hl": [0, -1]}), "số thứ tự chữ trên thẻ"),
    (lambda d: d["scenes"][0]["lines"].append({"wait": 2, "step": 0.5}), "chỉ dùng cho câu thoại hoặc file nghe"),
    (lambda d: d["scenes"][0]["lines"].append({"emma": "Next.", "focus": 1}), "focus 1 ngoài số mục"),
    (lambda d: d["scenes"][1]["items"][0].update(jp="{午前|ごぜん}九時です"), "chưa có furigana: 九 時"),
    (lambda d: d["scenes"][1]["lines"][0].pop("say"), "chữ Latin hoặc chữ số"),
    (lambda d: d["speakers"]["yuki"].update(voice={"kokoro": "af_heart"}), "không phải giọng Nhật"),
    (lambda d: d["scenes"][0]["lines"].append({"wait": 1, "speed": 0.8}), "chỉ dùng cho câu thoại"),
    # cảnh jp: câu của file nghe hiện ở thẻ / dòng en-vi, phụ đề `sub` (đợt 48) chưa dùng ở đây
    (lambda d: d["scenes"][0]["lines"].append({"track": "K01-01", "sub": [[0, "x"]]}), "chưa dùng `sub`"),
])
def test_bad_jp_scripts_are_rejected(patch, msg):
    with pytest.raises(ValueError, match=msg):
        lesson(patch)


def test_jp_scene_renders(tmp_path):
    les = lesson()
    tl = timeline.build(les, tts.Silent(), say=quiet)
    sl = Slides(les, tmp_path)
    for fr in tl.frames:
        img = sl.render(fr, 0.5)
        assert img.size == (W, H)
        assert img.getpixel((5, 5)) == (0x0F, 0x25, 0x37)             # nền navy
        assert img.getpixel((W // 2, 112)) == (0xFA, 0xFC, 0xFE)      # thẻ trắng tầng 1
        assert img.getpixel((60, 705)) == (0xF3, 0x9C, 0x12)          # thanh tiến độ màu cam


def _wrap(text: str, size: int = 46, limit: float = jpcard.TEXT_W) -> list[str]:
    from PIL import Image, ImageDraw
    return ["".join(u.base for u in line) for line in jpcard.layout(ImageDraw.Draw(Image.new("RGB", (8, 8))), text, size, limit).lines]


def test_card_line_breaks():
    # cặp nối bằng — không bị tách khi còn vạch ngăn mạnh hơn (・ / |); vạch ngăn không đứng đầu hay cuối dòng
    pairs = _wrap("マレーシア — クアラルンプール ・ オランダ — アムステルダム ・ アメリカ — ワシントン{DC|ディーシー}")
    assert len(pairs) > 1 and all(line.count("—") == line.count("・") + 1 for line in pairs)
    for text in ("たなか ・ やまもと ・ さくま ・ たかはし ・ もりかわ ・ くまもと ・ おかやま ・ もりおか ・ よこはま",
                 "メアリー：はじめまして。メアリー・ハートです。 / アリゾナだいがくの がくせいです。にねんせいです。"):
        lines = _wrap(text, 41)
        assert len(lines) > 1 and not any(line[0] in "・/" or line[-1] in "・/ " for line in lines)
    # "\n" là xuống dòng bắt buộc: bảng chữ mỗi hàng một dòng, kể cả khi cả bảng vừa một dòng
    assert _wrap("あ い う え お\nか き く け こ") == ["あ い う え お", "か き く け こ"]
    # số thứ tự đi cùng mục của nó
    lines = _wrap("1. いちこ 2. たんこ 3. さふとん 4. かいこくしん 5. たんほほ 6. かんへき")
    assert len(lines) == 2 and lines[1].startswith(("4. ", "5. ", "6. "))
    # chữ Latin ngắt theo từ, mỗi dòng đầy tới khi từ đầu dòng sau không vừa nữa
    from PIL import Image, ImageDraw
    d = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    words = "This line is long enough to need a second line at this size, and maybe a third one too".split()
    lines = _wrap(" ".join(words), 23, 300)
    assert len(lines) > 2 and " ".join(lines).split() == words
    assert all(jpcard.width(d, a + " " + b.split()[0], 23) > 300 for a, b in zip(lines, lines[1:]))


def test_fit_avoids_a_short_last_line():
    from PIL import Image, ImageDraw
    d = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    text = "わたしは にほんじんじゃないです。ベトナムじんです。"
    assert len(jpcard.layout(d, text, 46, jpcard.TEXT_W).lines) == 2       # ở cỡ 46 chỉ "す。" rơi xuống dòng
    b = jpcard.fit(d, text, range(46, 21, -1), jpcard.TEXT_W, 200)
    assert len(b.lines) == 1 and 40 <= b.size < 46


needs_misaki_lazy = pytest.mark.skipif(not ja.available(), reason='chưa cài misaki[ja] (pip install "misaki[ja]")')

CARDS = {
    "kind": "jp", "chapter": "Dialogue", "heading": "Dialogue I",
    "items": [{"jp": "こんにちは。", "romaji": "Konnichiwa.", "en": "Hello."},
              {"jp": "{学生|がくせい}ですか。", "romaji": "Gakusei desu ka.", "en": "Are you a student?"}],
    "lines": [{"track": "K01-01", "end": 1.0, "note": "会話 I · Dialogue I"},
              {"yuki": "こんにちは。", "pause": 0.3},
              {"yuki": "学生ですか。", "focus": 1},
              {"yuki": "学生ですか。", "speed": 0.8}],
}


def book_with_track(tmp_path: Path) -> Path:
    """Thư mục sách tối thiểu có hoạt động U01-part-a và một file nghe K01-01 (2 giây im lặng)."""
    import wave
    bdir = tmp_path / "book"
    (bdir / "audio").mkdir(parents=True)
    with wave.open(str(bdir / "audio" / "K01_01.wav"), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(8000)
        w.writeframes(b"\x00\x00" * 16000)
    book = {"files": {"K01-01": {"kind": "audio", "path": "audio/K01_01.wav", "durationSec": 2.0}},
            "sections": [{"items": [{"id": "U01", "activities": [{"id": "U01-part-a"}]}]}]}
    (bdir / "book.json").write_text(json.dumps(book), encoding="utf-8")
    return bdir


def test_jp_scene_with_cards_and_book_audio(tmp_path):
    les = lesson(lambda d: d["scenes"].append(copy.deepcopy(CARDS)))
    bdir = book_with_track(tmp_path)
    tl = timeline.build(les, tts.Silent(), say=quiet, book_dir=bdir)
    frames = [fr for fr in tl.frames if fr.scene == 2]
    assert [(fr.audio, fr.speaker, fr.focus) for fr in frames] == [
        ("K01-01", None, None), ("", "yuki", None), ("", "yuki", 1), ("", "yuki", 1)]
    assert abs(frames[0].dur - 1.0) < 0.01                             # đoạn nghe cắt tới giây `end`
    sl = Slides(les, tmp_path)
    audio, card2 = sl.render(frames[0], 0.5), sl.render(frames[2], 0.5)
    assert audio.getpixel((70, 103 + 30)) == (0x00, 0xA8, 0xB5)        # nhãn file nghe màu teal ở góc thẻ
    assert card2.getpixel((70, 103 + 30)) == (0xF3, 0x9C, 0x12)        # nhãn người nói (màu của Yuki)
    assert audio.tobytes() != card2.tobytes()
    assert sc.check(les, bdir) == [] if ja.available() else True


@needs_misaki_lazy
def test_reading_check_is_per_card():
    les = lesson(lambda d: d["scenes"].append(copy.deepcopy(CARDS)))
    assert sc.check_japanese(les) == []                                # thẻ 1 đọc hai lần: mỗi lần trọn thẻ
    bad = copy.deepcopy(CARDS)
    bad["lines"][2]["yuki"] = "先生ですか。"
    msgs = sc.check_japanese(lesson(lambda d: d["scenes"].append(bad)))
    assert msgs and all(m.startswith("cảnh 2, thẻ 1:") for m in msgs)
    bad["items"][1]["quiz"] = True                                     # thẻ đố nghe: không đối chiếu
    assert sc.check_japanese(lesson(lambda d: d["scenes"].append(bad))) == []


class Speedy(tts.Silent):
    name = "silent"   # giọng khai cho kokoro; bộ đọc silent dùng giọng đầu tiên

    def __init__(self):
        self.calls = []

    def synth(self, text, voice, speed=None):
        self.calls.append((voice, speed))
        return super().synth(text, voice, speed)


def test_line_and_speaker_speed():
    les = lesson()
    eng = Speedy()
    timeline.build(les, eng, say=quiet)
    # câu của Emma: tốc độ người nói 1.0; câu của Yuki: tốc độ riêng của câu 0.9 (thắng tốc độ người nói 0.88)
    assert eng.calls == [("bf_emma", 1.0), ("jf_alpha", 0.9)]
    a, _ = tts.Silent().synth("x" * 50, "v")
    b, _ = tts.Silent().synth("x" * 50, "v", speed=0.5)
    assert len(b) == 2 * len(a)


class FakeKokoro(Speedy):
    name, tag = "kokoro", "fake-kokoro:1"


def test_speed_is_part_of_cache_key(tmp_path):
    timeline.build(lesson(), FakeKokoro(), say=quiet, cache_dir=tmp_path)
    eng = FakeKokoro()
    timeline.build(lesson(), eng, say=quiet, cache_dir=tmp_path)
    assert eng.calls == []                                             # đọc lại từ bộ nhớ tiếng
    eng = FakeKokoro()
    timeline.build(lesson(lambda d: d["scenes"][1]["lines"][0].update(speed=1.1)), eng, say=quiet, cache_dir=tmp_path)
    assert eng.calls == [("jf_alpha", 1.1)]                            # chỉ câu đổi tốc độ phải đọc lại


# ---------- đối chiếu cách đọc với misaki ----------
needs_misaki = pytest.mark.skipif(not ja.available(), reason='chưa cài misaki[ja] (pip install "misaki[ja]")')


@needs_misaki
def test_reading_check_catches_misreadings():
    assert sc.check_japanese(lesson()) == []
    # misaki đọc 九時 là きゅうじ, 日本語 là にっぽんご: thiếu `say` thì bị chặn, có chỉ chữ Hán đọc sai
    bad = lesson(lambda d: d["scenes"][1]["lines"][0].update(say="いま、午前九時半です。わたしはアイティーの会社員です。"))
    msgs = sc.check_japanese(bad)
    assert len(msgs) == 2 and "九(キュウ)" in msgs[0] and "romaji không khớp" in msgs[1]
    assert ja.check_line("{日本語|にほんご}です", "日本語です")
    assert ja.check_line("{日本語|にほんご}です", "にほんごです") == []
    assert ja.check_line("こんにちは。", "こんにちは。", "Konnichiwa.") == []    # は cuối từ cố định đọc là wa
    # romaji sai (ku-ji ≠ kyuu-ji) cũng bị chặn
    wrong = lesson(lambda d: d["scenes"][1]["items"][0].update(romaji="Ima, gozen kyuu-ji han desu. Watashi wa ai-tii no kaishain desu."))
    assert any("romaji không khớp" in m for m in sc.check_japanese(wrong))


def _has_kokoro_ja() -> bool:
    try:
        import kokoro_onnx  # noqa: F401
    except ImportError:
        return False
    m, v = tts.kokoro_files()
    return bool(m and v and ja.available()) and "jf_alpha" in tts.load_voices(v)


@pytest.mark.skipif(not _has_kokoro_ja(), reason="chưa có Kokoro + giọng jf_alpha + misaki[ja]")
def test_kokoro_reads_japanese():
    eng = tts.Kokoro(*tts.kokoro_files())
    a, rate = eng.synth("わたしは学生です。", "jf_alpha", speed=0.88)
    b, _ = eng.synth("わたしは学生です。", "jf_alpha", speed=1.2)
    assert rate == 24000 and len(a) > 0.8 * rate and abs(a.astype(int)).max() > 1000
    assert len(b) < len(a)                                             # đọc nhanh hơn thì ngắn hơn


def test_check_reports_japanese_problems_with_book(tmp_path):
    bdir = tmp_path / "book"
    (bdir / "lessons").mkdir(parents=True)
    book = {"files": {}, "sections": [{"items": [{"id": "U01", "activities": [{"id": "U01-part-a"}]}]}]}
    (bdir / "book.json").write_text(json.dumps(book), encoding="utf-8")
    probs = sc.check(lesson(), bdir)
    if ja.available():
        assert probs == []
    else:                                                              # không có misaki thì báo cần cài
        assert len(probs) == 1 and "misaki" in probs[0]


# ---------- đọc từng chữ, tô sáng chỗ đang đọc, tầng 2–3 theo câu đang nói ----------
KROW = {"kind": "jp", "heading": "The K row",
        "items": [{"jp": "か き く け こ", "romaji": "ka ki ku ke ko", "en": "The K row.", "vi": "Hàng K."},
                  {"jp": "① ？", "quiz": True, "en": "Listen and write.", "vi": "Nghe và viết."}],
        "lines": [{"emma": "The first letter is ka.", "vi": "Chữ đầu tiên là ka.", "hl": 0},
                  {"yuki": "か、き、く、け、こ。", "en": "ka, ki, ku, ke, ko", "step": 0.5, "echo": True},
                  {"yuki": "かきくけこ。", "step": 0},
                  {"yuki": "き。", "focus": 1}]}


def test_card_tokens_and_parts():
    assert ja.card_tokens("あ　い　う\nか き") == ["あ", "い", "う", "か", "き"]   # bảng chữ: dấu cách toàn khổ, xuống dòng
    assert ja.card_tokens("テレビを {見|み}ます。") == ["テレビを", "見ます"]
    assert ja.card_tokens("テレビを {見|み}ます。", markup=True) == ["テレビを", "{見|み}ます"]
    assert ja.card_tokens("ぬ ・ め / る ・ ろ") == ["ぬ", "め", "る", "ろ"]
    assert ja.romaji_tokens("nu · me / ru · ro") == ["nu", "me", "ru", "ro"]
    assert ja.romaji_tokens("ka ki ku") == ["ka", "ki", "ku"]
    assert ja.romaji_tokens("a i u\nka ki") == ["a", "i", "u", "ka", "ki"]                # bảng nhiều hàng
    assert ja.romaji_tokens("Hajimemashite. · Yuki desu.") == ["Hajimemashite.", "Yuki desu."]
    assert ja.split_parts("か、き、く。") == ["か", "き", "く"]
    assert ja.split_parts("テレビを 見ます。") == ["テレビを 見ます"]               # dấu cách không chia câu
    assert ja.as_said("は") == "は。"                                            # は đứng riêng không có 。 bị đọc "wa"


def test_reading_plan():
    les = lesson(lambda d: d["scenes"].append(copy.deepcopy(KROW)))
    scene = les.scenes[2]
    plan = [sc.reading_plan(les, scene, ln, f) for ln, f in zip(scene.lines, [0, 0, 0, 1])]
    assert plan[0] == ([0], [])                                  # người nói tiếng Anh: chỉ tô chữ ghi ở `hl`
    assert plan[1] == ([0, 1, 2, 3, 4], list("かきくけこ"))       # có `step`: đọc từng chữ
    assert plan[2] == ([0, 1, 2, 3, 4], [])                      # step: 0 → đọc liền, tô cả thẻ
    assert plan[3] == ([], [])                                   # thẻ đố: không tô (không lộ đáp án)


class Texts(tts.Silent):
    def __init__(self):
        self.texts = []

    def synth(self, text, voice, speed=None):
        self.texts.append(text)
        return super().synth(text, voice, speed)


def test_step_reading_lights_one_letter_at_a_time():
    les = lesson(lambda d: d["scenes"].append(copy.deepcopy(KROW)))
    eng = Texts()
    tl = timeline.build(les, eng, say=quiet)
    frames = [fr for fr in tl.frames if fr.scene == 2]
    emma, row = frames[0], frames[1:6]
    assert (emma.hl, emma.done, emma.text, emma.vi) == ((0,), (), "The first letter is ka.", "Chữ đầu tiên là ka.")
    assert [(fr.hl, fr.done) for fr in row] == [((k,), tuple(range(k))) for k in range(5)]
    assert all(fr.en == "ka, ki, ku, ke, ko" for fr in row)
    assert eng.texts[-6:] == ["か。", "き。", "く。", "け。", "こ。", "かきくけこ。"]   # mỗi chữ đọc riêng, thêm 。
    part, rate = tts.Silent().synth("か。", "v", speed=0.88)
    assert abs(row[0].dur - (len(part) / rate + 0.5)) < 0.01          # nghỉ `step` giây sau mỗi chữ
    echo = [fr for fr in frames if fr.countdown is not None]
    assert echo and all(fr.hl == (0, 1, 2, 3, 4) for fr in echo)      # lượt nhắc lại: cả hàng vừa đọc sáng lên
    whole, quiz = frames[len(row) + 1 + len(echo):]
    assert (whole.hl, whole.done, quiz.hl) == ((0, 1, 2, 3, 4), (), ())


def test_captions_follow_the_line_being_said():
    les = lesson(lambda d: d["scenes"].append(copy.deepcopy(KROW)))
    card, quiz = les.scenes[2].items
    cap = lambda it, **kw: jpcard.captions(les, it, kw.get("speaker"), kw.get("text", ""), kw.get("en", ""),
                                           kw.get("vi", ""), kw.get("note", ""), kw.get("waiting", False))
    assert cap(card, speaker="emma", text="Hi.", vi="Chào.") == (("EMMA SAYS", "Hi."), ("DỊCH LỜI EMMA", "Chào."))
    assert cap(card, speaker="emma", text="Hi.")[1] == (jpcard.LABEL_VI, "Hàng K.")      # thiếu `vi`: chữ của thẻ
    assert cap(card, speaker="yuki", en="ka", vi="ca") == (("ENGLISH", "ka"), ("TIẾNG VIỆT", "ca"))
    assert cap(quiz, speaker="yuki") == ((jpcard.LABEL_EN, "Listen and write."), (jpcard.LABEL_VI, "Nghe và viết."))
    assert cap(card, waiting=True, note="Say it.", vi="Nói.") == (("YOUR TURN", "Say it."), ("LƯỢT CỦA BẠN", "Nói."))


def test_highlight_and_countdown_render(tmp_path):
    les = lesson(lambda d: d["scenes"].append(copy.deepcopy(KROW)))
    tl = timeline.build(les, tts.Silent(), say=quiet)
    frames = [fr for fr in tl.frames if fr.scene == 2]
    sl = Slides(les, tmp_path)

    def count(img, hexcolor):
        import numpy as np
        rgb = [int(hexcolor[k:k + 2], 16) for k in (1, 3, 5)]
        return int(np.all(np.asarray(img) == rgb, axis=-1).sum())

    third = sl.render(frames[3], 0.5)                                   # chữ く đang đọc, か き vừa đọc xong
    plain = sl.render(timeline.Frame(2, 0, frozenset(), "yuki", "", ""), 0.5)
    assert count(third, jpcard.P["now"]) > 1000 and count(third, jpcard.P["done"]) > 2000
    assert count(plain, jpcard.P["now"]) == count(plain, jpcard.P["done"]) == 0
    echo = next(fr for fr in frames if fr.countdown is not None)
    img = sl.render(echo, 0.5)
    assert img.getpixel((jpcard.TIER1[2] - 70, jpcard.TIER1[1] + 39)) == (0xF3, 0x9C, 0x12)   # vòng đếm ngược màu cam


def book_with_tones(tmp_path: Path, tones: int) -> Path:
    """Sách tối thiểu có file nghe K01-01 đọc `tones` chữ: mỗi chữ 0,3 giây tiếng, nghỉ 0,4 giây."""
    import wave
    import numpy as np
    bdir = book_with_track(tmp_path)
    rate = 8000
    beep = (8000 * np.sin(np.arange(int(0.3 * rate)) * 2 * np.pi * 440 / rate)).astype(np.int16)
    gap = np.zeros(int(0.4 * rate), dtype=np.int16)
    data = np.concatenate([np.zeros(int(0.2 * rate), dtype=np.int16)] + [np.concatenate([beep, gap])] * tones)
    with wave.open(str(bdir / "audio" / "K01_01.wav"), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(data.tobytes())
    return bdir


def test_book_audio_sweeps_letter_by_letter(tmp_path):
    bdir = book_with_tones(tmp_path, 3)
    scene = {"kind": "jp", "heading": "Vowels", "items": [{"jp": "あ い う", "en": "a i u"}],
             "lines": [{"track": "K01-01", "step": 1.0, "en": "a, i, u", "vi": "a, i, u"}]}
    les = lesson(lambda d: d["scenes"].append(scene))
    assert [round(a, 2) for a, _ in timeline.track_spans(bdir / "audio" / "K01_01.wav")] == [0.2, 0.9, 1.6]
    frames = [fr for fr in timeline.build(les, tts.Silent(), say=quiet, book_dir=bdir).frames if fr.scene == 2]
    assert [(fr.hl, fr.done, fr.audio, fr.en) for fr in frames] == [
        ((0,), (), "K01-01", "a, i, u"), ((1,), (0,), "K01-01", "a, i, u"), ((2,), (0, 1), "K01-01", "a, i, u")]
    # chữ sau sáng lên 0,15 giây trước tiếng; nghỉ 0,4 giây giãn ra thành `step` = 1 giây
    assert abs(frames[0].dur - (0.75 + 0.6)) < 0.03 and abs(frames[1].dur - (0.7 + 0.6)) < 0.03
    assert sc.check(les, bdir) == [] if ja.available() else True
    scene["items"][0]["jp"] = "あ い う え"                              # 4 chữ mà file chỉ có 3 đoạn có tiếng
    probs = [m for m in sc.check(lesson(lambda d: d["scenes"].append(scene)), bdir) if "đoạn có tiếng" in m]
    assert len(probs) == 1 and "có 3 đoạn có tiếng nhưng thẻ tô 4 chữ" in probs[0]
    frames = [fr for fr in timeline.build(lesson(lambda d: d["scenes"].append(scene)), tts.Silent(), say=quiet,
                                          book_dir=bdir).frames if fr.scene == 2]
    assert [fr.hl for fr in frames] == [(0, 1, 2, 3)]                  # không khớp thì tô cả thẻ một lượt


@needs_misaki_lazy
def test_step_reading_is_checked_letter_by_letter():
    row = {"kind": "jp", "heading": "H row", "items": [{"jp": "は ひ ふ へ ほ", "romaji": "ha hi fu he ho"}],
           "lines": [{"yuki": "は、ひ、ふ、へ、ほ。", "step": 0.8}]}
    msgs = sc.check_japanese(lesson(lambda d: d["scenes"].append(copy.deepcopy(row))))
    assert len(msgs) == 1 and "chữ [3]" in msgs[0] and "bị đọc là 'e'" in msgs[0]   # へ đứng riêng bị đọc như trợ từ
    row["lines"][0]["say"] = "ハ、ヒ、フ、ヘ、ホ。"
    assert sc.check_japanese(lesson(lambda d: d["scenes"].append(copy.deepcopy(row)))) == []
    row["lines"][0]["say"] = "ハ、ヒ、フ、ヘ。"                          # thiếu một chữ: số phần ≠ số chữ trên thẻ
    msgs = sc.check_japanese(lesson(lambda d: d["scenes"].append(copy.deepcopy(row))))
    assert len(msgs) == 1 and "câu có 4 phần còn thẻ tô 5 chữ" in msgs[0]


def test_contracted_sounds_said_alone():
    # misaki đọc tách みょ → mi-yo dù viết kiểu gì: âm ghép đọc riêng được đưa thẳng âm vị cho Kokoro
    assert ja.phonemes("みょ。") == "mʲo." and ja.phonemes("リョ") == "ɾʲo" and ja.phonemes("きゃ、") == "kʲa."
    assert ja.spoken_romaji("ぎょ。") == "gyo"
    if ja.available():
        assert ja.check_line("みょ", "みょ。", "myo") == []
        assert ja.phonemes("みょうじ。") != "mʲo."                       # chỉ khi cả câu là một âm ghép


# ---------- hình trong sách ở nửa trái thẻ (đợt 75) ----------
def _book_with_page(tmp_path):
    """Sách giả một trang: nền trắng, ô vuông xanh ở (100, 100)–(200, 200), ô vàng ở (300, 300)–(400, 400)."""
    import pymupdf
    bdir = tmp_path / "book"
    (bdir / "lessons").mkdir(parents=True)
    doc = pymupdf.open()
    page = doc.new_page(width=600, height=800)
    page.draw_rect((100, 100, 200, 200), color=(0, 0, 1), fill=(0, 0, 1))
    page.draw_rect((300, 300, 400, 400), color=(1, 1, 0), fill=(1, 1, 0))
    doc.save(bdir / "book.pdf")
    (bdir / "book.json").write_text(json.dumps({"title": "GENKI", "files": {"course-book": {"kind": "pdf", "path": "book.pdf", "pages": 1}},
                                                "sections": []}), encoding="utf-8")
    return bdir


def _with_picture(**scene):
    def patch(d):
        d["scenes"] = [{"kind": "jp", "heading": "Practice I-A · What can you see?",
                        "image": {"pdf": "course-book", "page": 1, "clip": [50, 50, 450, 450]},
                        "items": [{"jp": "{銀行|ぎんこう}が あります。", "romaji": "Ginkoo ga arimasu.", "box": [100, 100, 200, 200]},
                                  {"jp": "{病院|びょういん}が あります。", "romaji": "Byooin ga arimasu.", "clip": [290, 290, 410, 410]}],
                        "lines": [{"emma": "Look at the town.", "vi": "Nhìn thành phố."},
                                  {"yuki": "病院があります。", "focus": 1, "en": "There is a hospital.", "vi": "Có bệnh viện."}], **scene}]
    return patch


def test_jp_card_shows_a_book_picture_beside_the_words(tmp_path):
    """Bài luyện của GENKI dựa vào tranh (khu phố, bản đồ, lịch): hình ở nửa trái thẻ trắng, khung đỏ theo `box` của thẻ, chữ
    Nhật ở nửa phải; thẻ có `clip` thì hiện riêng vùng đó của trang."""
    les = lesson(_with_picture())
    slides = Slides(les, _book_with_page(tmp_path))
    assert set(slides.images) == {0} and set(slides.card_images) == {(0, 1)}

    def frame(focus, speaker, text, **kw):
        return slides.render(timeline.Frame(0, focus, frozenset(), speaker, text, "Nhìn.", **kw), 0.2).convert("RGB")
    half = jpcard.X0 + jpcard.PIC_W - 20
    first, second = frame(None, "emma", "Look at the town."), frame(1, "yuki", "病院があります。", en="There is a hospital.", hl=(0, 1))

    def count(img, ok, x0=0, x1=W):
        return sum(n for n, p in img.crop((x0, 90, x1, 470)).getcolors(1 << 20) if ok(p))
    blue, yellow = (lambda p: p[2] > 200 and p[0] < 60 and p[1] < 60), (lambda p: p[0] > 200 and p[1] > 200 and p[2] < 60)
    red = lambda p: p[0] > 180 and p[1] < 60 and p[2] < 80
    ink = lambda p: p == (0x0F, 0x25, 0x37)
    assert count(first, blue, 0, half) > 2000 and count(first, yellow, 0, half) > 2000          # cả hình của cảnh
    assert count(first, red, 0, half) > 200 and count(first, red, half) == 0                    # khung đỏ quanh ngân hàng, thẻ đầu chưa cần focus
    assert count(second, blue) == 0 and count(second, yellow, 0, half) > 20000                  # thẻ 2: riêng vùng `clip`, to hơn
    assert count(first, ink, half + 20) > 300 and count(second, ink, half + 20) > 300           # chữ Nhật ở nửa phải
    it = les.scenes[0].items[0]
    t1, t2, t3, jb, rb = jpcard.tiers(_draw(), it, pic=True)
    assert t1[3] > jpcard.TIER1[3] and t1[3] < t2[1] < t2[3] < t3[1] < t3[3] <= H               # thẻ trắng cao hơn để hình to
    assert all(sum(u.w for u in line) <= jpcard.TEXT_W - jpcard.PIC_W for line in jb.lines)


def _draw():
    from PIL import Image, ImageDraw
    return ImageDraw.Draw(Image.new("RGB", (8, 8)))


@pytest.mark.parametrize("patch", [
    {"image": None},                                                                            # clip / box mà cảnh không có hình
    {"items": [{"jp": "あ", "clip": [10, 10, 5, 20]}], "lines": [{"emma": "A."}]},              # vùng ngược
    {"items": [{"jp": "あ", "clip": "trái"}], "lines": [{"emma": "A."}]},
])
def test_jp_picture_regions_are_checked(patch):
    with pytest.raises(ValueError):
        lesson(_with_picture(**patch))


def test_card_clip_is_only_for_japanese_cards():
    def patch(d):
        d["scenes"] = [{"kind": "figure", "image": {"pdf": "course-book", "page": 1, "clip": [0, 0, 9, 9]},
                        "items": [{"clip": [0, 0, 5, 5]}], "lines": [{"emma": "A."}]}]
    with pytest.raises(ValueError, match="`clip` của mục"):
        lesson(patch)


def test_answer_dash_stays_with_its_sentence_and_tall_cards_are_reported():
    """"— " đầu dòng trả lời không đứng riêng một dòng khi câu dài; thẻ quá nhiều dòng thì `overflow` báo (lệnh `check` in ⚠)."""
    long = "5. {水曜日|すいようび}に {何|なに}が ありますか。\n— {中国語|ちゅうごくご}の クラスと {英語|えいご}の クラスと コンピューターの クラスが あります。"
    lines = jpcard.layout(_draw(), long, 30, jpcard.TEXT_W - jpcard.PIC_W).lines
    texts = ["".join(u.base for u in line) for line in lines]
    assert not any(t.strip() in ("", "—") for t in texts) and any(t.startswith("— ") for t in texts)

    def cards(n, **kw):
        def patch(d):
            q = "\n".join(f"{k + 1}. {{土曜日|どようび}}に どこに {{行|い}}きましたか。" for k in range(n))
            d["scenes"] = [{"kind": "jp", "items": [{"jp": q, **kw}], "lines": [{"emma": "Read the questions."}]}]
        return lesson(patch)
    assert jpcard.overflow(cards(3, romaji="a\nb\nc")) == []
    assert jpcard.overflow(cards(5)) == []                                  # bỏ romaji thì năm câu vừa thẻ
    assert "cảnh 0, thẻ 0" in jpcard.overflow(cards(8))[0]


@needs_misaki
def test_check_hears_what_the_voice_will_really_say():
    """Từ điển của misaki đọc ハツカ là "hatsuka" nhưng âm vị gửi cho Kokoro là "hakka": so cả âm vị, không chỉ cách đọc (đợt 75)."""
    assert ja.phoneme_romaji("haʦɨka") == "hatsuka" and ja.phoneme_romaji("iʔpaiɕa") == "ippaisha" and ja.phoneme_romaji("ɲoː") == "nyoo"
    assert ja.check_line("{二十日|はつか}", "二十日", "Hatsuka") == []
    assert any("phát âm 'hakka'" in m for m in ja.check_line("{二十日|はつか}", "ハツカ", "Hatsuka"))
    for text in ("はい、します。たいてい一時間ぐらいします。", "ミン、アン、ドゥック、ラン、フオン。", "きのう日本人の友だちに会いました。"):
        assert ja._skeleton(ja.phoneme_romaji(ja.phonemes(text))) == ja._skeleton(ja.spoken_romaji(text)), text


def test_words_read_alone_have_no_full_stop():
    """Chữ cái đứng riêng cần 。 (は không bị đọc "wa"); từ dài hơn thì không: có 。 giọng đọc kéo thêm một hơi ở cuối (đợt 75)."""
    assert [ja.as_said(x) for x in ("は", "へ", "にほん", "水曜日", "行きますか？", "か。")] == ["は。", "へ。", "にほん", "水曜日", "行きますか？", "か。"]
