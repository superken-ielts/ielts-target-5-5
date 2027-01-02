"""Sinh kịch bản video tiếng Nhật (cảnh `jp`) từ bản viết gọn — docs/agent-hoc-tap/07 mục 4.7 (đợt 75).

python3 books/Genki/work/scripts/gen_jp.py U04-listening [U04-speaking-1 …]   # <id>.txt cạnh file này → lessons/<id>.yaml
python3 books/Genki/work/scripts/gen_jp.py --romaji "{本|ほん}を {読|よ}みます。"   # thử romaji
python3 books/Genki/work/scripts/gen_jp.py --drill K04-09                      # mốc giây các câu luyện tập của một track

File .txt: mấy dòng đầu là id, activity, title, subtitle, title_vi, tag (YAML), rồi dòng `---`, rồi các cảnh:

    == chương | tiêu đề                       cảnh mới
    @ p116 [x0,y0,x1,y1]                      hình cắt từ trang in 116 (điểm PDF), hiện ở nửa trái thẻ
    * chữ Nhật | en | vi | box=[…] clip=[…] quiz rom=…
                                              một thẻ: furigana {漢字|かな}, \\n xuống dòng; `box` khung đỏ, `clip` vùng hình riêng,
                                              `rom=-` bỏ romaji, `rom="…"` ghi romaji khác; en / vi chỉ cần khi có câu không dịch
    E: lời // vi {p0.5}                       Emma; `lời ~~ cách đọc` khi bộ đọc đọc sai (tên người Nhật tự đổi)
    Y: = // en // vi {p1}                     Yuki (T: Takeshi) đọc cả thẻ; `=2` đọc dòng thứ hai, `=#3` đọc chữ thứ ba (đếm từ 0);
                                              hoặc ghi câu, `câu ~~ cách đọc`
    > K04-09 25.6-31.9 | en | vi {hl=1,2}     phát audio của sách
    ? K04-09#1 | hỏi | đáp | en | en | vi | vi | box=…
                                              câu luyện tập của sách (hỏi, tiếng "bíp", nghỉ, đáp): thẻ câu hỏi rồi thẻ có đáp án;
                                              câu hỏi dạng `郵便局 → …` thì đáp án thay vào `…`
    ! T Y | hỏi | đáp | en | en | vi | vi | box=…
                                              hỏi đáp bằng giọng đọc (Takeshi hỏi, Yuki đáp), nghỉ 1,8 giây để người học trả lời
    % K04-17 a-b c-d e-f | 1. | câu a | câu b | đáp án | en ×3 | vi ×3     bài so sánh hai câu rồi đổi câu (b)
    + K04-07 nhật0-nhật1 anh0-anh1 | en | vi  từ vựng: chữ kế tiếp trên thẻ — nghe tiếng Nhật, nghỉ, rồi nghe nghĩa

Dòng thoại thuộc thẻ khai ngay trên nó. {…} cuối dòng: p nghỉ thêm (giây), f0 về thẻ số 0, hl chữ tô sáng, step0.5 đọc từng chữ.
Romaji tự ghép theo kiểu GENKI; câu của Yuki / Takeshi giữ chữ Hán khi bộ đọc đọc đúng furigana, chỗ sai tự đổi sang kana. Mốc giây
của `?` lấy từ spans/<track>.json (asr_ja.py). Kịch bản .yaml là bản sinh ra: sửa .txt rồi chạy lại, không sửa tay .yaml.
"""
import itertools
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOOK = HERE.parents[1]
sys.path.insert(0, str(HERE.parents[3] / "agents"))
from lesson_video import ja  # noqa: E402

PDF, OFFSET = "course-book", 8            # trang PDF = trang in + 8
WHO = {"E": "emma", "Y": "yuki", "T": "takeshi"}
PAUSE, LAST_PAUSE = 1.9, 0.9              # nghỉ thêm tối đa sau một câu, sau câu cuối cảnh: khoảng lặng luôn dưới 3 giây (đợt 36)
SPEAKERS = """speakers:
  emma: {name: Emma, role: guide, voice: {kokoro: bf_emma}, color: "#00A8B5", speed: 1.0}
  yuki: {name: Yuki, role: Japanese tutor, lang: ja, voice: {kokoro: jf_alpha}, color: "#F39C12", speed: 0.88}
  takeshi: {name: Takeshi, role: Japanese student, lang: ja, voice: {kokoro: jm_kumo}, color: "#8E5BD0", speed: 0.88}"""

# Tên người Nhật trong lời Emma: giọng Anh đọc sai nếu để nguyên
NAMES = {"Takeshi": "Tahkehshee", "Yuki": "Yookee", "Yamashita": "Yahmahshtah", "Yamada": "Yahmahdah", "Yamamoto": "Yahmahmohtoh",
         "Tanaka": "Tahnahkah", "Kimura": "Kihmoorah", "Yamaguchi": "Yahmahgoochee", "Sora": "Sohrah"}
# Tên riêng viết hoa trong romaji
PROPER = ("mearii", "takeshi", "yuki", "ken", "yamashita", "yamada", "yamamoto", "tanaka", "kimura", "yamaguchi", "sora", "robaato",
          "satoo", "kyooto", "tookyoo", "hiroshima", "oosaka", "yokohama", "nihon", "kankoku", "makudonarudo", "mosubaagaa")
# Romaji: từ bị bộ tách âm cắt khác cách GENKI viết
FIX = (("ore kara", "orekara"), ("Da kara", "Dakara"), ("da kara", "dakara"), ("doo shite", "dooshite"), ("kaa-san", "kaasan"),
       ("too-san", "toosan"), ("nii-san", "niisan"), ("nee-san", "neesan"), ("benkyooshi", "benkyoo shi"), ("jikanhan", "jikan han"),
       ("sakuradaigaku", "Sakura Daigaku"), ("Sakuradaigaku", "Sakura Daigaku"), ("Kooende", "Kooen de"), ("kooende", "kooen de"),
       ("Konohito", "Kono hito"))
# Số đếm: chỉ viết kana phần số, giữ chữ Hán phía sau (しちじかんはん viết liền bị đọc "shichi jikan wa n")
NUMBERS = {"{七時間半|しちじかんはん}": "しちじかん半", "{七時半|しちじはん}": "しちじ半", "{四時間半|よじかんはん}": "よじかん半",
           "{九時間半|くじかんはん}": "くじかん半", "{九時半|くじはん}": "くじ半", "{七時間|しちじかん}": "しちじかん",
           "{九時間|くじかん}": "くじかん", "{四時半|よじはん}": "よじ半"}
# Nhãn trên thẻ, không đọc và không tô sáng: 1. (1) (a) A： メアリー： → × ○ … ①
LABEL = re.compile(r"^(\(?\d+[.)]|\([a-z]\)|[A-Z][.：:]?|.*[：:]|[→×○＋+=…]+|[①-⑳]|Q\d+\.?)$")
SPLIT = re.compile(r"\s+\|(?=\s)")


# ---------- romaji ----------
def _chunk(chunk: str) -> str:
    """Một cụm viết liền (`{月曜日|げつようび}に`) → `getsuyoobi ni`: trợ từ, です, ごろ, ぐらい tách ra; さん, 先生 nối bằng gạch."""
    plain, read = ja.plain(chunk), ja.kata(ja.reading(chunk))
    if not ja.kana_only(read):
        return chunk if re.search(r"[A-Za-z0-9]", chunk) else ""
    toks, tail = ja.tokens(plain), []
    while toks:
        surf, _, pos, _ = toks[-1]
        if not all(ja.is_kana(c) for c in surf):
            break
        prev = toks[-2] if len(toks) > 1 else None
        noun_de = surf == "で" and prev and prev[2] in ("名詞", "代名詞")
        te_form = surf in ("て", "で") and prev and prev[2] == "動詞"
        if prev and (pos == "助詞" or noun_de or surf in ("ごろ", "ぐらい")) and not te_form:
            tail.insert(0, ja.PARTICLES.get(surf, ja.kata(surf)))
            toks.pop()
            read = read[:-len(surf)]
        elif prev and surf in ("です", "でし", "だ", "だっ", "でしょう") and not (surf == "でし" and prev[0] == "ん"):
            tail.insert(0, ja.kata(surf))
            toks.pop()
            read = read[:-len(surf)]
        elif surf == "ない" and len(toks) > 2 and prev[0] == "じゃ":
            tail.insert(0, "ジャナイ")
            del toks[-2:]
            read = read[:-4]
        elif surf == "た" and len(toks) > 2 and prev[0] in ("でし", "なかっ") and toks[-3][0] != "ん":   # でした, じゃなかった
            group = "タ"
            toks.pop()
            read = read[:-1]
            while toks and toks[-1][0] in ("でし", "なかっ", "じゃ", "では"):
                part = toks.pop()[0]
                group, read = ja.kata(part) + group, read[:-len(part)]
            tail.insert(0, group)
        else:
            break

    def rom(k: str) -> str:
        r = ja.kana_romaji(k).replace("nanyou", "nan'you")
        return r if r == "omou" else r.replace("ou", "oo").replace("ei", "ee")     # GENKI viết theo cách phát âm
    head, title = ja.kana_only(read), ""
    for h in ("サン", "センセイ"):
        if head.endswith(h) and len(head) > len(h) and head != "タクサン":
            head, title = head[:-len(h)], "-" + rom(h)
    return " ".join(([rom(head) + title] if head else []) + [{"ワ": "wa", "エ": "e", "ヲ": "o"}.get(t) or rom(t) for t in tail])


def romaji(jp: str) -> str:
    out = []
    for line in jp.split("\n"):
        line = re.sub(r"([。、？！…])(?=[^\s。、？！…」』）)])", r"\1 ", line)
        words, start = [], True
        for m in re.finditer(r"(?:\{[^{}]*\}|[^\s])+", line):
            w = m.group(0)
            if re.fullmatch(r"\((\d+|[a-z])\)|\(?[0-9A-Za-z]+[.)]|[—→・/＋+=×○]|[①-⑨]", w):
                words.append({"・": "·", "＋": "+"}.get(w, w))
                start = True
                continue
            lead = re.match(r"^[「『（(…]+", w)
            pre = {"「": '"', "（": "(", "(": "(", "…": "…"}.get(lead.group(0)[0], "") if lead else ""
            w = w[lead.end():] if lead else w
            name = re.match(r"^([A-Za-z]|[ぁ-んァ-ヶー]+|\{[^{}]*\}(?:さん)?)[：:]", w)        # "A：", "メアリー："
            if name:
                n = name.group(1)
                words.append((n if re.match("[A-Za-z]", n) else _chunk(n).capitalize()) + ":")
                w, start = w[name.end():], True
                if not w:
                    continue
            end = re.search(r"[。、？！?!」』）)…]+$", w)
            r = _chunk(w[:end.start()] if end else w)
            if start and r:
                r, start = r[0].upper() + r[1:], False
            marks = ""
            for c in end.group(0) if end else "":
                marks += {"。": ".", "、": ",", "？": "?", "！": "!", "」": '"', "』": '"', "）": ")"}.get(c, c)
                start = start or c in "。？！?!"
            words.append(pre + r + marks)
        s = re.sub(r"(gatsu)(?=[a-z])", r"\1 ", " ".join(x for x in words if x))
        for n in PROPER:
            s = re.sub(rf"\b{n}\b", n.capitalize(), s)
        for a, b in FIX:
            s = s.replace(a, b)
        out.append(s)
    return "\n".join(out)


# ---------- lời đọc ----------
def _sound(x: str) -> str:
    """Romaji bỏ ranh giới từ và độ dài nguyên âm, để so lời bộ đọc đọc với romaji của thẻ (taitee + ichi = taitei ichi)."""
    x = re.sub(r"m(?=[bpm])", "n", re.sub(r"[^a-z]", "", x.lower()).replace("tch", "cch"))
    x = re.sub(r"([aiueo])\1+", r"\1", x).replace("ei", "e").replace("ou", "o")
    return re.sub(r"([aiueo])\1+", r"\1", x)


def line_tokens(jp: str, n: int = 0) -> list[int]:
    """Số thứ tự các chữ của dòng thứ `n` trên thẻ (0 = cả thẻ), bỏ nhãn."""
    out, k = [], 0
    for i, ln in enumerate(jp.split("\n")):
        for t in ja.card_tokens(ln):
            if n in (0, i + 1) and not LABEL.match(t):
                out.append(k)
            k += 1
    return out


def speak(jp: str, n: int = 0) -> str:
    """Lời đọc của thẻ (hoặc dòng thứ `n`): giữ chữ Hán khi bộ đọc đọc đúng furigana, chữ nào sai thì viết kana."""
    line = jp.split("\n")[n - 1] if n else jp
    if "・" in line:                                       # danh sách từ: mỗi từ một phần
        return "・".join(speak(t) for t in ja.card_tokens(line, markup=True) if not LABEL.match(ja.plain(t)))
    words = [w for w in re.sub("[—／]", " ", line).split() if not LABEL.match(w)]
    want = ja.kana_only(ja.reading("".join(words)))

    def good(ws: list[str]) -> bool:
        t = "".join(map(ja.plain, ws))
        return (ja.kana_only(ja.spoken_reading(t)) == want and _sound(ja.spoken_romaji(t)) == _sound(romaji(" ".join(words)))
                and ja._skeleton(ja.phoneme_romaji(ja.phonemes(t))) == ja._skeleton(ja.spoken_romaji(t)))
    if good(words):
        return "".join(map(ja.plain, words))
    numbers = [re.sub(r"\{[^{}]*\}", lambda m: NUMBERS.get(m.group(0), m.group(0)), w) for w in words]
    if good(numbers):
        return "".join(map(ja.plain, numbers))
    spots = [(i, m.start(), m.end()) for i, w in enumerate(words) for m in ja.RUBY.finditer(w)]
    for size in range(1, len(spots) + 1):                  # đổi ít chữ nhất sang kana cho tới khi đọc đúng
        for combo in itertools.islice(itertools.combinations(spots, size), 400):
            ws = list(words)
            for i, a, b in sorted(combo, key=lambda x: (x[0], -x[1])):
                ws[i] = ws[i][:a] + ja.reading(ws[i][a:b]) + ws[i][b:]
            if good(ws):
                return "".join(map(ja.plain, ws))
    print("  ⚠ chưa tìm được cách viết đọc đúng, ghi `~~`:", "".join(words))
    return ja.reading("".join(words))


# ---------- audio của sách ----------
def drill(track: str) -> list[tuple[float, float, float]]:
    """Các câu luyện tập của một track: (bắt đầu câu hỏi, bắt đầu câu trả lời, hết câu trả lời), tách theo tiếng "bíp" (đoạn rất ngắn)
    và khoảng nghỉ từ 1,7 giây trước số thứ tự của câu sau."""
    sp = json.loads((HERE / "spans" / f"{track}.json").read_text(encoding="utf-8"))
    out, prev = [], 0
    for c in [i for i, (a, b, w) in enumerate(sp) if b - a <= 0.25 and w.strip("。、!") in ("あっ", "あ", "っ", "アッ", "")]:
        k = c + 1
        while k + 1 < len(sp) and sp[k + 1][0] - sp[k][1] < 1.7:
            k += 1
        i = c - 1
        while i > prev and sp[i][0] - sp[i - 1][1] < 1.7:
            i -= 1
        out.append((sp[i + 1][0] if i + 1 < c else sp[i][0], sp[c + 1][0], sp[k][1]))
        prev = k + 1
    return out


# ---------- đọc .txt, ghi .yaml ----------
def _flags(s: str) -> tuple[str, dict]:
    one = r"(?:[pf]-?[\d.]+|hl=[\w,]+|step[\d.]+)"
    m = re.search(rf"\s*\{{({one}(?:\s+{one})*)\}}\s*$", s)
    f: dict = {}
    for x in m.group(1).split() if m else []:
        if x.startswith("hl="):
            f["hl"] = x[3:]
        elif x.startswith("step"):
            f["step"] = float(x[4:])
        else:
            f[x[0]] = int(x[1:]) if x[0] == "f" else float(x[1:])
    return (s[:m.start()] if m else s).strip(), f


def _options(s: str) -> dict:
    o = {}
    for m in re.finditer(r'(box|clip|rom|label)=(\[(?:[^\[\]]|\[[^\[\]]*\])*\]|"[^"]*"|\S+)|\b(quiz)\b', s or ""):
        o[m.group(3) or m.group(1)] = True if m.group(3) else m.group(2)
    return o


def _hl(tokens) -> str:
    return ",".join(map(str, tokens))


class Scene:
    def __init__(self, chapter: str, heading: str):
        self.chapter, self.heading, self.image = chapter, heading, ""
        self.cards: list[dict] = []
        self.lines: list[dict] = []
        self.at, self.words = None, {}          # thẻ đang hiện, số từ vựng đã đọc trên mỗi thẻ

    @property
    def k(self) -> int:
        return len(self.cards) - 1

    def card(self, jp: str, en: str = "", vi: str = "", **o) -> str:
        jp = re.sub(r" *\n *", "\n", jp.replace("\\n", "\n").strip())
        r = str(o.pop("rom", "")).strip('"').replace("\\n", "\n")
        rom = None if r == "-" or o.get("quiz") and not r else r or romaji(jp)
        self.cards.append({"jp": jp, "quiz": o.get("quiz"), "romaji": rom, "en": en, "vi": vi, **{k: o[k] for k in ("box", "clip", "label") if k in o}})
        return jp

    def line(self, d: dict, f: dict) -> None:
        k = f.get("f", self.k)
        if k != self.at and (k or self.at is not None):
            d["focus"] = k
        self.at = k
        if "hl" in f:
            d["hl"] = f["hl"] if f["hl"] == "all" else [int(x) for x in f["hl"].split(",")]
        if "step" in f:
            d["step"] = f["step"]
        if f.get("p"):
            d["pause"] = f["p"]
        self.lines.append(d)


def _clip(track: str, start: float, end: float, en: str = "", vi: str = "") -> dict:
    return {"track": track, "start": round(max(0.0, start), 2), "end": round(end, 2), **({"en": en} if en else {}), **({"vi": vi} if vi else {})}


def _statement(sc: Scene, raw: str) -> None:
    """Một dòng của file .txt (trừ `==`) → thẻ và câu thoại của cảnh."""
    mark, body = raw[:2], raw[2:] + " "
    parts = [x.strip() for x in SPLIT.split(body)]
    if mark == "@ ":
        m = re.match(r"p(\d+) (\[[^\]]*\])", body)
        sc.image = f"{{pdf: {PDF}, page: {int(m.group(1)) + OFFSET}, clip: {m.group(2)}}}"
    elif mark == "* ":
        parts += [""] * (4 - len(parts))
        sc.card(*parts[:3], **_options(parts[3]))
    elif mark == "! ":
        a, b = (WHO[x] for x in parts[0].split())
        q, ans, qe, ae, qv, av = parts[1:7]
        pic = _options(parts[7]) if len(parts) > 7 else {}
        jp = sc.card(q, **pic)
        sc.line({a: speak(jp), "en": qe, "vi": qv}, {"hl": _hl(line_tokens(jp)), "p": 1.8})
        full, n = sc.card(jp + "\n— " + ans, **pic), jp.count("\n") + 1
        answer = [k for i in range(n + 1, full.count("\n") + 2) for k in line_tokens(full, i)]
        sc.line({b: speak(ans.replace("\\n", "\n")), "en": ae, "vi": av}, {"hl": _hl(answer), "p": 0.8})
    elif mark == "? ":
        track, n = parts[0].split("#")
        q0, a0, a1 = drill(track)[int(n) - 1]
        q, ans, qe, ae, qv, av = parts[1:7]
        pic = _options(parts[7]) if len(parts) > 7 else {}
        jp = sc.card(q, **pic)
        sc.line(_clip(track, q0 - 0.12, a0 - 0.15, qe, qv), {"hl": _hl(line_tokens(jp))})
        full = sc.card(q.replace("→ …", "→ " + ans) if "→ …" in q else q + "\n— " + ans, **pic)
        total = len(ja.card_tokens(full))
        sc.line(_clip(track, a0 - 0.15, a1 + 0.25, ae, av), {"hl": _hl(range(total - len(ja.card_tokens(ans)), total)), "p": 0.5})
    elif mark == "% ":
        track, *times = parts[0].split()
        (a0, a1), (b0, b1), (c0, c1) = (map(float, t.split("-")) for t in times)
        both = f"{parts[1]} (a) {parts[2]}\n(b) {parts[3]}"
        jp = sc.card(both)
        sc.line(_clip(track, a0 - 0.12, a1 + 0.3, parts[5], parts[8]), {"hl": _hl(line_tokens(jp, 1))})
        sc.line(_clip(track, b0 - 0.12, c0 - 0.15, parts[6], parts[9]), {"hl": _hl(line_tokens(jp, 2))})
        jp = sc.card(both + "\n→ " + parts[4])
        sc.line(_clip(track, c0 - 0.15, c1 + 0.25, parts[7], parts[10]), {"hl": _hl(line_tokens(jp, 3)), "p": 0.5})
    elif mark == "+ ":
        track, *times = parts[0].split()
        (j0, _), (e0, e1) = (map(float, t.split("-")) for t in times)
        k = sc.words[sc.k] = sc.words.get(sc.k, -1) + 1
        sc.line(_clip(track, j0 - 0.15, e0 - 0.12), {"hl": str(k)})
        sc.line(_clip(track, e0 - 0.12, e1 + 0.2, parts[1], parts[2]), {"hl": str(k), "p": 0.25})
    elif mark == "> ":
        text, f = _flags(body)
        parts = [x.strip() for x in SPLIT.split(text + " ")] + ["", ""]
        m = re.match(r"(\S+)(?:\s+([\d.]+)-([\d.]+))?$", parts[0])
        d = {"track": m.group(1)}
        if m.group(2):
            d.update(start=float(m.group(2)), end=float(m.group(3)))
        d.update({k: v for k, v in (("en", parts[1]), ("vi", parts[2])) if v})
        jp = sc.cards[f.get("f", sc.k)]["jp"]
        if "hl" not in f and len(line_tokens(jp)) < len(ja.card_tokens(jp)):     # không tô nhãn người nói, số câu
            f["hl"] = _hl(line_tokens(jp))
        sc.line(d, f)
    elif raw[0] in WHO and raw[1:3] == ": ":
        text, f = _flags(raw[3:])
        fields = [x.strip() for x in re.split(r"\s+//\s+", text + " ")]
        text, _, say = (x.strip() for x in fields[0].partition(" ~~ "))
        who = WHO[raw[0]]
        if who == "emma":
            if len(fields) < 2:
                raise SystemExit(f"thiếu bản dịch tiếng Việt: {text}")
            say = say or text
            for a, b in NAMES.items():
                say = re.sub(rf"\b{a}\b", b, say)
            say = re.sub(r"\b([Ee]xercise|[Mm]ap|[Ss]tudent) A\b", r"\1 Eigh", say)          # chữ cái A, không phải mạo từ
            say = re.sub(r"\b([Uu])se\b(?! of)", lambda m: "Yooz" if m.group(1) == "U" else "yooz", say).replace(" uses ", " yoozes ")
            sc.line({who: text, **({"say": say} if say != text else {}), "vi": fields[1]}, f)
            return
        jp = sc.cards[f.get("f", sc.k)]["jp"]
        m = re.fullmatch(r"=(#?)(\d*)", text)
        if m and m.group(1):                                # =#3: riêng chữ thứ ba
            text, f["hl"] = speak(ja.card_tokens(jp, markup=True)[int(m.group(2))]), m.group(2)
        elif m:
            n = int(m.group(2) or 0)
            text, tokens = speak(jp, n), line_tokens(jp, n)
            if "hl" not in f and (n or len(tokens) < len(ja.card_tokens(jp))):
                f["hl"] = _hl(tokens)
        fields += ["", ""]
        sc.line({who: text, **({"say": say} if say else {}), **{k: v for k, v in (("en", fields[1]), ("vi", fields[2])) if v}}, f)
    else:
        raise SystemExit(f"dòng lạ: {raw}")


def _yaml(head: str, scenes: list[Scene]) -> str:
    q = lambda s: json.dumps(s, ensure_ascii=False)
    out = [head.rstrip(), SPEAKERS, "", "scenes:"]
    for sc in scenes:
        out += ["  - kind: jp", f"    chapter: {q(sc.chapter)}", f"    heading: {q(sc.heading)}"]
        if sc.image:
            out.append(f"    image: {sc.image}")
        out.append("    items:")
        for c in sc.cards:
            out.append(f"      - jp: {q(c['jp'])}")
            if c["quiz"]:
                out.append("        quiz: true")
            out += [f"        {k}: {q(c[k])}" for k in ("romaji", "en", "vi") if c[k]]
            out += [f"        {k}: {c[k]}" for k in ("box", "clip", "label") if k in c]
        out.append("    lines:")
        for n, d in enumerate(sc.lines):
            if "pause" in d:
                d["pause"] = min(d["pause"], LAST_PAUSE if n == len(sc.lines) - 1 else PAUSE)
            for i, (k, v) in enumerate(d.items()):
                s = f"{v:g}" if isinstance(v, float) else json.dumps(v, ensure_ascii=False)
                out.append(("        " if i else "      - ") + f"{k}: {s}")
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def generate(source: Path) -> str:
    head, body = source.read_text(encoding="utf-8").split("\n---\n", 1)
    scenes: list[Scene] = []
    for raw in body.split("\n"):
        raw = raw.rstrip()
        if not raw or raw.startswith("#"):
            continue
        if raw.startswith("== "):
            chapter, _, heading = raw[3:].partition(" | ")
            scenes.append(Scene(chapter.strip(), (heading or chapter).strip()))
        else:
            _statement(scenes[-1], raw)
    return _yaml(head, scenes)


if __name__ == "__main__":
    args = sys.argv[1:]
    if args[:1] == ["--romaji"]:
        print("\n".join(map(romaji, args[1:])))
    elif args[:1] == ["--drill"]:
        for t in args[1:]:
            print(t, *(f"{i + 1}: {a:.2f} / {b:.2f}–{c:.2f}" for i, (a, b, c) in enumerate(drill(t))), sep="\n  ")
    else:
        for vid in args or sorted(p.stem for p in HERE.glob("*.txt")):
            (BOOK / "lessons" / f"{vid}.yaml").write_text(generate(HERE / f"{vid}.txt"), encoding="utf-8")
            print("đã ghi", f"lessons/{vid}.yaml")
