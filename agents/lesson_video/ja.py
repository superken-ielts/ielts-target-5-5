"""Tiếng Nhật trong kịch bản: furigana, cách đọc, romaji và đối chiếu với bộ tách âm của Kokoro.

Chữ hiển thị viết furigana ngay trong câu: `わたしは {留学生|りゅうがくせい}です。` — video vẽ `りゅうがくせい`
nhỏ phía trên `留学生`. Cách đọc mong đợi của một câu lấy từ furigana; giọng Nhật của Kokoro tách âm bằng
misaki (fugashi + unidic-lite), và misaki hay đọc sai số đếm, tên nước (九時 → きゅうじ, 日本語 → にっぽんご,
ベトナム人 → ベトナムにん). Vì vậy trước khi dựng, `check` so cách misaki đọc câu thoại với furigana; lệch thì
viết câu thoại hoặc `say` bằng kana ở chỗ bị đọc sai.

Phần misaki chỉ nạp khi cần (`pip install "misaki[ja]"`); phần furigana, kana, romaji chạy không cần gì thêm.
"""
from __future__ import annotations

import re
from functools import lru_cache
from typing import Optional

RUBY = re.compile(r"\{([^{}|]*)\|([^{}|]*)\}")
SMALL = set("ァィゥェォャュョヮ")
PARTICLES = {"は": "ワ", "へ": "エ", "を": "ヲ"}  # trợ từ đọc khác chữ viết


class JaError(RuntimeError):
    pass


# ---------- ký tự ----------
def is_kanji(ch: str) -> bool:
    o = ord(ch)
    return 0x4E00 <= o <= 0x9FFF or 0x3400 <= o <= 0x4DBF or 0xF900 <= o <= 0xFAFF or ch == "々"


def is_kana(ch: str) -> bool:
    return 0x3041 <= ord(ch) <= 0x309F or 0x30A0 <= ord(ch) <= 0x30FF


def is_cjk(ch: str) -> bool:
    """Ký tự cần phông Nhật: kana, chữ Hán, dấu câu và chữ toàn khổ của Nhật, số trong vòng tròn (①)."""
    o = ord(ch)
    return (is_kana(ch) or is_kanji(ch) or 0x3000 <= o <= 0x303F or 0xFF00 <= o <= 0xFFEF or 0x31F0 <= o <= 0x31FF
            or 0x2460 <= o <= 0x24FF)


def kata(s: str) -> str:
    """Hiragana → katakana; ký tự khác giữ nguyên."""
    return "".join(chr(ord(c) + 0x60) if 0x3041 <= ord(c) <= 0x3096 else c for c in s)


def kana_only(s: str) -> str:
    """Chỉ giữ kana (đổi sang katakana): bỏ dấu câu, khoảng trắng, chữ Latin để so cách đọc."""
    return "".join(c for c in kata(s) if 0x30A1 <= ord(c) <= 0x30FA or c == "ー")  # bỏ dấu ・ (U+30FB)


# ---------- furigana ----------
def check_markup(text: str) -> list[str]:
    """Lỗi cú pháp furigana và chữ Hán chưa có furigana trong một chuỗi hiển thị."""
    problems = []
    for m in RUBY.finditer(text):
        base, reading = m.group(1), m.group(2)
        if not base.strip() or not reading.strip():
            problems.append(f"furigana trống: {m.group(0)}")
        elif any(is_kanji(c) or c.isascii() and c.isalpha() for c in reading):
            problems.append(f"furigana phải viết bằng kana: {m.group(0)}")
    rest = RUBY.sub("", text)
    if "{" in rest or "}" in rest:  # "|" đứng riêng là vạch ngăn bình thường (たべる | のむ)
        problems.append(f"furigana viết sai — dạng đúng là {{漢字|かんじ}}: {text}")
    bare = sorted({c for c in rest if is_kanji(c)}, key=rest.index)
    if bare:
        problems.append("chữ Hán chưa có furigana: " + " ".join(bare) + " — viết dạng {漢字|かんじ}")
    return problems


def segments(text: str) -> list[tuple[str, Optional[str]]]:
    """[(chữ, furigana hoặc None)] theo thứ tự trong câu."""
    out, pos = [], 0
    for m in RUBY.finditer(text):
        if m.start() > pos:
            out.append((text[pos:m.start()], None))
        out.append((m.group(1), m.group(2)))
        pos = m.end()
    if pos < len(text):
        out.append((text[pos:], None))
    return out


def plain(text: str) -> str:
    """Chữ hiển thị bỏ furigana: `{留学生|りゅうがくせい}です` → `留学生です`."""
    return RUBY.sub(r"\1", text)


# ---------- chữ của thẻ (tô sáng chỗ đang đọc) ----------
SEP = set(" \u3000\n・/|、，,—。．")  # ngăn các chữ / từ trên thẻ: あ ・ い, いぬ、ねこ, bảng chữ cách bằng dấu cách toàn khổ
PART = re.compile("[、，,・/|。．]+")    # ngăn các phần của câu đọc từng chữ một (か、き、く。) — không tính dấu cách
ROMAJI_SEP = set("·/|—,\n")


def card_tokens(text: str, markup: bool = False) -> list[str]:
    """Các chữ / từ trên thẻ theo thứ tự hiển thị, ngăn bởi dấu cách, ・, /, 、, 。: dòng `hl` của câu thoại chọn chữ
    cần tô sáng theo số thứ tự trong danh sách này. `markup`: giữ furigana `{漢字|かんじ}` (để lấy cách đọc)."""
    out, cur = [], ""
    for base, ruby in segments(text):
        if ruby:
            cur += f"{{{base}|{ruby}}}" if markup else base
            continue
        for ch in base:
            if ch in SEP:
                if cur:
                    out.append(cur)
                cur = ""
            else:
                cur += ch
    if cur:
        out.append(cur)
    return out


def romaji_seps(romaji: str) -> set[str]:
    """Romaji của thẻ chia theo chữ ở · / | — , (a · i · u); không có thì theo dấu cách (ka ki ku). Xuống dòng
    luôn ngăn hai chữ."""
    return ROMAJI_SEP if any(c in ROMAJI_SEP - {"\n"} for c in romaji) else set(" \t\n")


def romaji_tokens(romaji: str) -> list[str]:
    """Romaji chia theo chữ (romaji_seps) — khớp từng chữ của thẻ khi số phần bằng nhau."""
    seps = romaji_seps(romaji)
    out, cur = [], ""
    for ch in romaji:
        if ch in seps:
            if cur.strip():
                out.append(cur.strip())
            cur = ""
        else:
            cur += ch
    if cur.strip():
        out.append(cur.strip())
    return out


def split_parts(spoken: str) -> list[str]:
    """Câu đọc từng chữ một (`step`): `か、き、く。` → [か, き, く]; dấu câu cuối câu bỏ đi. Dấu cách không ngăn phần:
    `テレビを 見ます。` vẫn đọc liền một câu."""
    return [p for p in (x.strip(" \u3000。．.！!？?") for x in PART.split(spoken.strip())) if p]


def as_said(part: str) -> str:
    """Một phần của câu đọc từng chữ (`step`), gửi riêng cho bộ đọc. Chữ cái đứng một mình thêm 。: は không có 。 bị đọc "wa"
    như trợ từ. Từ dài hơn thì để nguyên: có 。 ở cuối, Kokoro kéo thêm một hơi nghe như có trợ từ (にほん。 → "nihon wa",
    nghe lại bằng ASR ở đợt 75)."""
    return part if len(kana_only(part)) != 1 or part[-1:] in "。．！!？?…」" else part + "。"


def reading(text: str) -> str:
    """Cách đọc theo furigana: `{留学生|りゅうがくせい}です` → `りゅうがくせいです`."""
    return RUBY.sub(r"\2", text)


# ---------- romaji (kiểu gõ phím: おう → ou, ー lặp nguyên âm, ん → n) ----------
_KANA = dict(zip(
    "アイウエオカキクケコガギグゲゴサシスセソザジズゼゾタチツテトダヂヅデドナニヌネノハヒフヘホバビブベボ"
    "パピプペポマミムメモヤユヨラリルレロワヰヱヲンヴァィゥェォャュョヮ",
    "a i u e o ka ki ku ke ko ga gi gu ge go sa shi su se so za ji zu ze zo ta chi tsu te to da ji zu de do "
    "na ni nu ne no ha hi fu he ho ba bi bu be bo pa pi pu pe po ma mi mu me mo ya yu yo ra ri ru re ro "
    "wa i e o n vu a i u e o ya yu yo wa".split()))


def kana_romaji(k: str) -> str:
    """Katakana/hiragana → romaji. Hai chữ ghép (キャ, ティ, ウェ…) ghép theo phụ âm của chữ trước."""
    k = kata(k)
    out: list[str] = []
    gem = False
    for i, ch in enumerate(k):
        if ch == " ":  # ranh giới từ: giữ để dễ đọc, không cắt âm ngắt ッ của từ trước
            out.append(" ")
            continue
        if ch == "ッ":
            gem = True
            continue
        if ch == "ー":
            prev = next((r for r in reversed(out) if r.strip()), "")
            if prev:
                out.append(prev[-1])
            continue
        r = _KANA.get(ch)
        if r is None:
            out.append("")
            continue
        if ch in SMALL and out and out[-1].strip() and i and k[i - 1] not in SMALL and k[i - 1] not in "ッ ":
            prev = out.pop()
            stem = "w" if prev == "u" else prev[:-1]
            if r in ("ya", "yu", "yo") and not stem.endswith(("sh", "ch", "j")):
                stem += "y"
                r = r[1:]
            elif r.startswith("y"):
                r = r[1:]
            r = stem + r
        if gem:
            r = ("t" if r.startswith("ch") else r[0]) + r
            gem = False
        out.append(r)
    return "".join(out)


def norm_romaji(s: str) -> str:
    """So romaji không phân biệt hoa thường, dấu cách, gạch nối; tch = cch, m trước b/p/m = n; ei = ee và
    ou = oo (GENKI viết theo cách phát âm: gakusee, sensee, Soo desu ka)."""
    s = re.sub(r"[^a-z]", "", s.lower().replace("ā", "aa").replace("ī", "ii").replace("ū", "uu")
               .replace("ē", "ee").replace("ō", "oo"))
    s = s.replace("tch", "cch").replace("ei", "ee").replace("ou", "oo")
    return re.sub(r"m(?=[bpm])", "n", s)


# ---------- misaki (bộ tách âm của Kokoro) ----------
@lru_cache(maxsize=1)
def _g2p():
    try:
        from misaki import ja
    except ImportError:
        raise JaError('Chưa cài bộ tách âm tiếng Nhật: pip install "misaki[ja]" (xem agents/README.md)') from None
    return ja.JAG2P()


def available() -> bool:
    try:
        _g2p()
        return True
    except JaError:
        return False


# Âm ghép (きゃ, みょ…) đọc riêng: misaki đọc tách nhiều âm thành hai nhịp (みょ → mi-yo) dù viết hiragana hay katakana,
# nên đưa thẳng âm vị cho Kokoro — phụ âm mềm + nguyên âm, đúng dạng misaki dùng cho những âm nó đọc đúng (きょ → kʲo).
_SOLO_C = dict(zip("キシチニヒミリギジビピ", ["kʲ", "ɕ", "ʨ", "ɲ", "ç", "mʲ", "ɾʲ", "ɡʲ", "ʥ", "bʲ", "pʲ"]))
_SOLO_V = {"ャ": "a", "ュ": "ɨ", "ョ": "o"}
_END = "。．.！!？?、"


def _solo(text: str) -> Optional[str]:
    """Kana của một âm ghép đọc riêng (`みょ。` → ミョ), không thì None."""
    k = kata(text.strip().rstrip(_END))
    return k if len(k) == 2 and k[0] in _SOLO_C and k[1] in _SOLO_V else None


def phonemes(text: str) -> str:
    """Chuỗi âm vị misaki cho Kokoro (giọng jf_*, jm_*)."""
    k = _solo(text)
    if k:
        return _SOLO_C[k[0]] + _SOLO_V[k[1]] + ("." if text.strip()[-1:] in _END else "")
    return _g2p()(text)


def tokens(text: str) -> list[tuple[str, str, str, str]]:
    """[(chữ, cách đọc katakana, từ loại, cách phát âm)] theo cách misaki tách câu (cùng bước chuẩn hóa với lúc
    đọc)."""
    g = _g2p()
    out = []
    for w in g.tagger(g._normalize_text(text)):
        pron = getattr(w.feature, "pron", None) or ""
        kana = getattr(w.feature, "kana", None) or pron or w.surface
        out.append((w.surface, kata(kana), getattr(w.feature, "pos1", "") or "", kata(pron)))
    return out


def spoken_reading(text: str) -> str:
    return "".join(k for _, k, *_ in tokens(text))


def _said(kana: str, pron: str) -> str:
    """は / へ cuối một từ cố định đọc là wa / e (こんにちは, こんばんは): lấy theo cách phát âm."""
    if kana[-1:] in ("ハ", "ヘ") and pron[-1:] == {"ハ": "ワ", "ヘ": "エ"}[kana[-1]]:
        return kana[:-1] + pron[-1]
    return kana


def spoken_romaji(text: str) -> str:
    """Romaji của câu thoại theo cách misaki đọc; trợ từ は, へ, を viết wa, e, o. Ghép cả câu rồi mới đổi,
    vì っ có thể bị tách sang từ khác (はっさい → は / っ / さい)."""
    if _solo(text):  # âm ghép đọc riêng: âm vị đưa thẳng cho Kokoro (phonemes)
        return kana_romaji(_solo(text))
    parts = [PARTICLES[s] if pos == "助詞" and s in PARTICLES else _said(kana, pron)
             for s, kana, pos, pron in tokens(text)]
    return " ".join(kana_romaji(" ".join(kana_only(x) for x in parts if kana_only(x))).split())


_SOUND = {"ɕ": "sh", "ʥ": "j", "ʨ": "ch", "ʦ": "ts", "ɸ": "f", "ç": "h", "ɡ": "g", "ɴ": "n", "ŋ": "n", "ɲ": "n", "ɾ": "r", "j": "y",
          "β": "w", "ɯ": "u", "ɨ": "u", "ʣ": "z", "ʑ": "j"}


def phoneme_romaji(ph: str) -> str:
    """Romaji của chuỗi âm vị misaki — đúng cái Kokoro sẽ phát âm, không phải cách đọc ghi trong từ điển."""
    out, double = "", False
    for i, c in enumerate(ph):
        nxt = ph[i + 1:i + 2]
        if c == "ː":
            out += out[-1:]
        elif c == "ʔ":                                   # っ
            double = True
        elif c == "ʲ":
            out += "" if nxt == "i" else "y"
        elif c in _SOUND or c.isalpha():
            r = _SOUND.get(c, c) + ("y" if c in "ɲç" and nxt and nxt in "aɯɨoe" else "")
            if double and r not in "aiueo":
                r, double = r[0] + r, False
            out += r
    return out


def _skeleton(romaji: str) -> str:
    """Phụ âm và nguyên âm đầu của mỗi chuỗi nguyên âm: đủ để bắt ハツカ đọc "hakka" mà không báo nhầm vì ranh giới từ, âm dài."""
    s = re.sub(r"m(?=[bpm])", "n", re.sub(r"[^a-z]", "", romaji.lower()).replace("tch", "cch").replace("fuo", "fo"))
    return re.sub(r"([aiueo])[aiueo]+", r"\1", s)


def diff(expected: str, got: str) -> str:
    """Chỉ chỗ lệch đầu tiên giữa hai chuỗi kana."""
    i = next((k for k, (a, b) in enumerate(zip(expected, got)) if a != b), min(len(expected), len(got)))
    lo = max(0, i - 4)
    return f"furigana …{expected[lo:i + 6]}… ≠ bộ đọc …{got[lo:i + 6]}…"


def check_line(display: str, spoken: str, romaji: str = "") -> list[str]:
    """Câu thoại tiếng Nhật `spoken` có được đọc đúng như furigana của `display` (và khớp `romaji`) không."""
    problems = []
    letter = kana_only(reading(display))
    if len(letter) == 1 or len(letter) == 2 and letter[1] in "ャュョ":
        # một chữ cái (hay âm ghép) đọc riêng: bộ đọc có thể coi へ là trợ từ (đọc "e") dù cách viết kana vẫn khớp
        a, b = kana_romaji(letter), spoken_romaji(spoken)
        if norm_romaji(a) != norm_romaji(b):
            problems.append(f"chữ {plain(display)} đọc riêng bị đọc là '{b}' thay vì '{a}' → viết bằng katakana trong"
                            f" `say` ({kata(letter)})")
            romaji = ""  # đã báo ở trên
    want = kana_only(reading(display))
    toks = tokens(spoken)
    got = kana_only("".join(k for _, k, *_ in toks))
    if want != got:
        detail = " ".join(f"{s}({k})" for s, k, *_ in toks if any(is_kanji(c) for c in s))
        problems.append(f"bộ đọc không đọc như furigana: {diff(want, got)}"
                        + (f" — misaki đọc chữ Hán: {detail}" if detail else "")
                        + " → viết chỗ đó bằng kana trong `say`")
    if romaji:
        a, b = norm_romaji(romaji), norm_romaji(spoken_romaji(spoken))
        if a != b:
            problems.append(f"romaji không khớp cách đọc: '{romaji}' — cách đọc là '{spoken_romaji(spoken)}'")
    heard = "" if _solo(spoken) else phoneme_romaji(phonemes(spoken))
    if heard and _skeleton(heard) != _skeleton(spoken_romaji(spoken)):   # từ điển đọc đúng mà âm vị sai (ハツカ → "hakka", đợt 75)
        problems.append(f"bộ đọc phát âm '{heard}', không phải '{spoken_romaji(spoken)}' → viết cách khác trong `say`")
    return problems
