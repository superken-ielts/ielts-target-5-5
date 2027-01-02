"""Kịch bản bài giảng: đọc file YAML, kiểm tra, chuẩn hóa câu thoại.

Mỗi cảnh (scene) là một kiểu slide; mỗi dòng trong `lines` là một câu thoại của một người nói
(khóa là mã người nói, ví dụ `emma: "Hello"`) hoặc một khoảng lặng có đếm ngược (`wait: 8`) để người
học tự nói. `focus` chọn mục đang nói tới, `reveal` mở dần đáp án; cả hai giữ nguyên tới dòng sau.

Người nói `lang: ja` đọc tiếng Nhật (giọng Kokoro jf_*, jm_*). Chữ Nhật hiển thị viết furigana ngay trong câu:
`{留学生|りゅうがくせい}` (xem ja.py); `check` so cách bộ đọc đọc câu thoại với furigana.
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Literal, Optional, Union

import yaml
from pydantic import BaseModel, ConfigDict, Field, ValidationError, field_validator, model_validator

from . import ja

Kind = Literal["title", "bullets", "vocab", "match", "pairs", "qa", "compare", "errors", "practice",
               "order", "timing", "letter", "blanks", "mcq", "passage", "shadow", "jp", "figure", "words", "dictation"]

# Cảnh có hình cắt từ trang sách (`image`): match (hình + cột đáp án), figure (hình lớn), bullets, blanks câu điền từ và
# jp (hình bên trái, nội dung bên phải)
IMAGE_KINDS = ("match", "figure", "bullets", "blanks", "jp")
WORDS_MAX = 18   # cảnh words: 3 cột × 6 hàng
DICT_MAX = 6     # cảnh dictation: 6 dòng

# Khóa bắt buộc của từng mục theo kiểu cảnh
ITEM_KEYS: dict[str, tuple[str, ...]] = {
    "title": (),
    "bullets": ("en",),
    "vocab": ("w", "vi", "ex"),
    "match": ("n", "q", "answer"),
    "pairs": ("n", "q", "answer"),
    "qa": ("q", "a"),
    "compare": ("title", "lines"),
    "errors": ("wrong", "right"),
    "practice": ("q",),                 # "Đến lượt bạn": có `wait` thì từng câu một kèm đếm ngược; không có `wait` / `echo`
                                        # thì người học tự tạm dừng: cả danh sách câu (+ `hint`) và dải nhắc "Pause the video"
    "order": ("k", "text", "pos"),      # sắp xếp: mỗi mục có vị trí đúng `pos`
    "timing": ("label", "minutes"),     # chia thời gian: thanh ngang theo số phút
    "letter": ("text",),                # thư mẫu: mỗi mục một đoạn; `note` ghi chú lề, `body: false` không đếm từ
    "blanks": ("n", "answer"),          # ô trống số n, mở ra thì hiện `answer` (+ `tip`); có `q` chứa ___ thì là câu điền từ, `hint` = từ gốc
    "mcq": ("n", "q", "options", "answer"),  # trắc nghiệm: `options` là danh sách, `answer` là a, b, c… hoặc một nhãn trong `keys`
    "passage": ("text",),               # bài đọc trên màn hình (có phụ đề): mỗi mục một đoạn, `label` đầu đoạn; dòng thoại `mark` tô từ khóa
    "shadow": ("text",),                # nghe – nhắc lại: mỗi mục một câu mẫu chữ to; `by` người nói (màu), `vi` nghĩa, `tip` mẹo phát âm
    "figure": (),                       # hình lớn cắt từ trang sách (`image`); mục (nếu có) mang `box` [x0, y0, x1, y1] = vùng
                                        # trên hình (điểm PDF như `clip`) đóng khung đỏ khi dòng thoại `focus` vào, `label` = nhãn;
                                        # `box` là danh sách khung thì vẽ mọi đoạn (từ rẽ góc trong ô chữ), nhãn ở đoạn đầu
    "words": ("w", "vi"),               # bảng từ cuối video (đợt 32): lưới 3 cột, mỗi ô một từ `w`, từ loại `pos`, nghĩa `vi`;
                                        # dòng thoại `focus` vào từ đang đọc; tối đa WORDS_MAX từ một cảnh
    "dictation": ("n", "answer"),       # nghe – viết liền mạch (đợt 36): mỗi dòng một mục số `n`, ẩn tới khi `reveal`, rồi hiện
                                        # `answer` (từ / cụm / câu), `pos`, nghĩa `vi`, câu ví dụ `ex`; `w` = mục của Word list
                                        # (chuỗi hoặc danh sách) mà dòng này phủ — lệnh wordlist dùng để soát đủ từ của unit;
                                        # phụ đề luôn ẩn lời (không lộ chữ trước khi người học viết); tối đa DICT_MAX dòng
    "jp": ("jp",),                      # thẻ ba tầng (video N5): `jp` chữ Nhật có furigana, `romaji`, `en` giải thích, `vi` nghĩa;
                                        # "\n" trong `jp` / `romaji` là xuống dòng bắt buộc (bảng chữ: mỗi hàng một dòng);
                                        # nhiều thẻ thì dòng thoại chọn thẻ đang hiện bằng `focus`; `quiz: true` = thẻ đố
                                        # nghe / đọc (câu Nhật đọc lên nhưng chưa hiện chữ, hoặc chữ Hán chưa có furigana; không đối chiếu);
                                        # cảnh có `image` thì hình sách ở nửa trái thẻ trắng (đợt 75): `box` / `label` như figure, `clip`
                                        # = vùng trang hiện riêng cho thẻ đó (mỗi câu một tranh), thiếu thì cả hình của cảnh
}
# `read: <người nói>` (chỉ trong cảnh letter): người đó đọc nguyên đoạn `focus` của thư
# `echo: true` (câu thoại): sau câu là khoảng lặng đếm ngược dài theo câu để người học nhắc lại (shadowing)
# `speed` (câu thoại): tốc độ đọc riêng của câu này (mặc định: `speed` của người nói, rồi tới --speed của lệnh build)
# Cảnh jp — hai tầng dưới thẻ hiện đúng câu đang nói: câu tiếng Anh của người nói (`vi` = tiếng Việt của câu đó);
# câu tiếng Nhật / file nghe thì `en`, `vi` là nghĩa tiếng Anh, tiếng Việt của câu (thiếu thì lấy `en`, `vi` của thẻ).
# `hl` tô sáng chữ trên thẻ: số thứ tự chữ (xem ja.card_tokens), danh sách số, hoặc `all`. Câu tiếng Nhật, file nghe
# mặc định tô cả thẻ; `step` (hoặc `step` của bài) > 0 thì câu tiếng Nhật nhiều chữ (か、き、く) đọc từng chữ một, nghỉ
# `step` giây giữa hai chữ, chữ đang đọc sáng lên; file nghe thì tách theo khoảng lặng và giãn ra như vậy.
# `sub` (đoạn nghe `track`): phụ đề — các câu [giây trong file, "lời"], mỗi câu hiện ở thanh phụ đề từ giây đó tới câu sau
# (đợt 48, người học: "kể cả audio nói cũng phải show transcript ra luôn"). Soạn bằng `python -m lesson_video subs`.
LINE_FIELDS = {"say", "vi", "focus", "reveal", "wait", "pause", "note", "read", "mark", "track", "start", "end", "echo",
               "speed", "en", "hl", "step", "sub"}


class _M(BaseModel):
    model_config = ConfigDict(extra="forbid")


class Speaker(_M):
    name: str
    role: str = ""
    voice: Union[str, dict[str, str]]   # một giọng, hoặc giọng theo bộ đọc: {kokoro: bf_emma, flite: slt}
    color: str = "#C8102E"
    badge: str = Field("", max_length=2)  # chữ trong hình tròn; mặc định chữ cái đầu của tên (đợt 52: "Speaker A" → A)
    lang: Literal["en", "ja"] = "en"    # ja: đọc tiếng Nhật (giọng Kokoro jf_*, jm_*)
    speed: Optional[float] = Field(None, ge=0.5, le=2.0)  # tốc độ riêng của người nói (mặc định --speed của lệnh build)

    @field_validator("voice")
    @classmethod
    def _voice(cls, v):
        if not v:
            raise ValueError("thiếu giọng đọc")
        return v

    def voice_for(self, engine: str) -> str:
        if isinstance(self.voice, str):
            return self.voice
        if engine in self.voice:
            return self.voice[engine]
        if engine == "silent":
            return next(iter(self.voice.values()))
        raise ValueError(f"{self.name}: chưa khai báo giọng cho bộ đọc {engine} (có: {', '.join(self.voice)})")

    @field_validator("color")
    @classmethod
    def _hex(cls, v: str) -> str:
        if not re.fullmatch(r"#[0-9A-Fa-f]{6}", v):
            raise ValueError(f"màu phải dạng #RRGGBB: {v}")
        return v


class ImageRef(_M):
    pdf: str
    page: int = Field(ge=1)
    clip: tuple[float, float, float, float]
    grid: int = Field(1, ge=1, le=6)  # dải ảnh nằm ngang gồm `grid` tranh bằng nhau → xếp lại thành 2 hàng cho to hơn
    # chữ in nghiêng trên trang (thẻ, quảng cáo): xoay cả trang quanh tâm trang bằng ngần ấy độ theo chiều kim đồng hồ cho
    # dòng chữ nằm ngang; `clip` và `box` tính theo điểm PDF trên trang đã xoay
    rotate: float = Field(0, ge=-45, le=45)


class Line(_M):
    speaker: Optional[str] = None
    text: str = ""
    say: Optional[str] = None
    vi: str = ""
    focus: Optional[int] = None
    reveal: list[str] = []
    wait: float = Field(0, ge=0, le=60)
    pause: float = Field(0, ge=0, le=10)
    note: str = ""
    mark: list[str] = []  # cảnh passage: cụm từ tô vàng trong đoạn `focus` (giữ tới khi đổi đoạn)
    track: str = ""       # phát file nghe của sách (mã file audio trong book.json), từ giây `start` tới `end`
    start: float = Field(0, ge=0)
    end: Optional[float] = None
    echo: bool = False    # câu thoại: thêm khoảng lặng đếm ngược (dài theo câu) để người học nhắc lại
    speed: Optional[float] = Field(None, ge=0.5, le=2.0)
    en: str = ""          # cảnh jp: nghĩa tiếng Anh của câu tiếng Nhật / file nghe
    hl: Union[Literal["all"], list[int], None] = None   # cảnh jp: chữ trên thẻ được tô sáng (số thứ tự, hoặc all)
    step: Optional[float] = Field(None, ge=0, le=5)     # cảnh jp: nghỉ giữa hai chữ khi đọc từng chữ (0 = đọc liền)
    sub: list[tuple[float, str]] = []                   # đoạn nghe: phụ đề [[giây trong file, "lời"], …] (đợt 48)

    @field_validator("hl", mode="before")
    @classmethod
    def _hl(cls, v):
        if v is None or v == "all":
            return v
        if isinstance(v, int) and not isinstance(v, bool):
            return [v]
        if isinstance(v, list) and v and all(isinstance(x, int) and not isinstance(x, bool) and x >= 0 for x in v):
            return v
        raise ValueError(f"`hl` là số thứ tự chữ trên thẻ (từ 0), danh sách số, hoặc all: {v!r}")

    @field_validator("reveal", "mark", mode="before")
    @classmethod
    def _list(cls, v):
        if v is None:
            return []
        return [str(x) for x in (v if isinstance(v, list) else [v])]

    @model_validator(mode="after")
    def _kind(self):
        if sum(map(bool, (self.speaker, self.wait, self.track))) != 1:
            raise ValueError("mỗi dòng là một câu thoại (khóa = mã người nói), một khoảng lặng `wait` hoặc một đoạn nghe `track`")
        if (self.start or self.end is not None) and not self.track:
            raise ValueError("`start` / `end` chỉ dùng với `track`")
        if self.end is not None and self.end <= self.start:
            raise ValueError(f"đoạn nghe {self.track}: `end` phải lớn hơn `start`")
        if self.speaker and not self.text.strip():
            raise ValueError(f"câu thoại của {self.speaker} trống")
        if self.echo and not self.speaker:
            raise ValueError("`echo` (chừa chỗ nhắc lại) chỉ dùng cho câu thoại")
        if self.speed is not None and not self.speaker:
            raise ValueError("`speed` chỉ dùng cho câu thoại")
        if self.step is not None and not (self.speaker or self.track):
            raise ValueError("`step` chỉ dùng cho câu thoại hoặc file nghe")
        if self.sub:
            if not self.track:
                raise ValueError("`sub` (phụ đề) chỉ dùng cho đoạn nghe `track`")
            ts = [t for t, _ in self.sub]
            if any(b <= a for a, b in zip(ts, ts[1:])):
                raise ValueError(f"đoạn nghe {self.track}: giây của `sub` phải tăng dần ({ts})")
            if ts[0] < self.start - 0.01 or (self.end is not None and ts[-1] >= self.end):
                raise ValueError(f"đoạn nghe {self.track} ({self.start}–{self.end}): câu phụ đề phải nằm trong đoạn ({ts[0]}…{ts[-1]})")
            if any(not text.strip() for _, text in self.sub):
                raise ValueError(f"đoạn nghe {self.track}: có câu phụ đề trống")
        return self

    @property
    def spoken(self) -> str:
        return self.say or self.text


def mcq_keys(it: dict) -> list[str]:
    """Nhãn phương án của một câu trắc nghiệm: `keys` nếu có (ví dụ [1, 2, 3]), không thì a, b, c…"""
    if it.get("keys"):
        return [str(k) for k in it["keys"]]
    return [chr(97 + i) for i in range(len(it["options"]))]


class Scene(_M):
    kind: Kind
    chapter: str = ""
    heading: str = ""
    heading_vi: str = ""
    items: list[dict] = []
    options: list[dict] = []
    image: Optional[ImageRef] = None
    roles: dict[str, str] = {}  # vai trong cảnh này, ví dụ {emma: receptionist} khi đóng bài nghe
    words: Optional[int] = None  # letter chia hai trang: số từ của cả lá thư (mặc định đếm các đoạn trong cảnh)
    lines: list[Line]

    @model_validator(mode="before")
    @classmethod
    def _no_hidden_text(cls, data):
        # Lời thoại luôn hiện ở thanh phụ đề (đợt 48, người học: "ko được ẩn transcript luôn show transcript của người
        # nói"): bỏ `hide_text` ("Listen carefully…"). Bài nghe muốn người học làm trước thì nhắc tạm dừng video trước khi
        # nghe và hiện đáp án sau (khuôn đáp án hiện sau, file 06 mục 8.1).
        if isinstance(data, dict) and "hide_text" in data:
            raise ValueError("`hide_text` đã bỏ từ đợt 48: lời thoại luôn hiện ở thanh phụ đề — xóa dòng `hide_text`")
        return data

    @model_validator(mode="after")
    def _items(self):
        need = ITEM_KEYS[self.kind]
        for i, it in enumerate(self.items):
            miss = [k for k in need if k not in it]
            if miss:
                raise ValueError(f"cảnh {self.kind}: mục {i} thiếu {', '.join(miss)}")
        if need and not self.items:
            raise ValueError(f"cảnh {self.kind} cần `items`")
        if self.kind == "pairs" and not self.options:
            raise ValueError("cảnh pairs cần `options` (cột đáp án a, b, c…)")
        if self.kind in ("match", "figure") and not self.image:
            raise ValueError(f"cảnh {self.kind} cần `image`")
        if self.image and self.kind not in IMAGE_KINDS:
            raise ValueError(f"`image` chỉ dùng trong cảnh {', '.join(IMAGE_KINDS)} (không dùng trong {self.kind})")
        if self.kind == "blanks" and self.image and not any(it.get("q") for it in self.items):
            raise ValueError("cảnh blanks có `image` phải là câu điền từ (mục có `q`)")
        for it in self.items:
            if "clip" in it:   # cảnh jp: mỗi thẻ một vùng riêng của trang
                c = it["clip"]
                if self.kind != "jp" or not self.image or self.image.grid > 1:
                    raise ValueError("`clip` của mục chỉ dùng trong cảnh jp có `image` một tranh (grid 1)")
                if not (isinstance(c, (list, tuple)) and len(c) == 4 and all(isinstance(v, (int, float)) for v in c)
                        and c[0] < c[2] and c[1] < c[3]):
                    raise ValueError(f"`clip` phải là [x0, y0, x1, y1] (điểm PDF): {c}")
            if "box" not in it:
                continue
            if not self.image or self.image.grid > 1:
                raise ValueError("`box` (khung trên hình) cần `image` một tranh (grid 1)")
            for b in box_rects(it["box"]):
                if not (isinstance(b, (list, tuple)) and len(b) == 4 and all(isinstance(v, (int, float)) for v in b)
                        and b[0] < b[2] and b[1] < b[3]):
                    raise ValueError(f"`box` phải là [x0, y0, x1, y1] (điểm PDF như `clip`) hoặc danh sách các khung đó: {b}")
        if self.kind == "dictation":
            if len(self.items) > DICT_MAX:
                raise ValueError(f"cảnh dictation: tối đa {DICT_MAX} mục một cảnh, có {len(self.items)} — chia thành nhiều cảnh")
            nums = [str(it["n"]) for it in self.items]
            if len(set(nums)) != len(nums):
                raise ValueError(f"cảnh dictation: số `n` bị trùng ({', '.join(nums)})")
        if self.kind == "words" and len(self.items) > WORDS_MAX:
            raise ValueError(f"cảnh words: tối đa {WORDS_MAX} từ một cảnh (3 cột × 6 hàng), có {len(self.items)} — chia thành nhiều cảnh")
        if self.kind == "order" and sorted(int(it["pos"]) for it in self.items) != list(range(1, len(self.items) + 1)):
            raise ValueError("cảnh order: `pos` phải là 1…n, mỗi số một lần")
        if self.kind == "mcq":
            for it in self.items:
                letters = mcq_keys(it)
                if len(letters) != len(it["options"]):
                    raise ValueError(f"cảnh mcq: câu {it['n']} có {len(it['options'])} phương án nhưng {len(letters)} nhãn `keys`")
                if str(it["answer"]) not in letters:
                    raise ValueError(f"cảnh mcq: đáp án '{it['answer']}' của câu {it['n']} không thuộc {letters}")
        if self.kind != "passage" and any(ln.mark for ln in self.lines):
            raise ValueError("`mark` (tô từ khóa) chỉ dùng trong cảnh passage")
        if self.kind != "jp" and any(ln.hl is not None or ln.en or ln.step is not None for ln in self.lines):
            raise ValueError("`hl`, `en`, `step` chỉ dùng trong cảnh jp")
        if self.kind == "letter" and any(ln.wait or ln.echo for ln in self.lines):
            raise ValueError("cảnh letter không có khoảng lặng `wait` / `echo` (không có chỗ hiện đếm ngược)")
        if self.kind == "jp" and any(ln.sub for ln in self.lines):
            raise ValueError("cảnh jp: file nghe hiện câu ở `en` / `vi` dưới thẻ, chưa dùng `sub`")
        if self.kind == "jp":
            for k, it in enumerate(self.items):
                if it.get("quiz"):  # thẻ đố: được để chữ Hán không furigana (bài đọc giá tiền, chữ Hán)
                    continue
                bad = ja.check_markup(str(it["jp"]))
                if bad:
                    raise ValueError("cảnh jp" + (f", thẻ {k}" if len(self.items) > 1 else "") + ": " + "; ".join(bad))
            focus = 0
            for ln in self.lines:
                if ln.focus is not None and 0 <= ln.focus < len(self.items):
                    focus = ln.focus
                if isinstance(ln.hl, list):
                    n = len(ja.card_tokens(str(self.items[focus]["jp"])))
                    if max(ln.hl) >= n:
                        raise ValueError(f"cảnh jp: `hl` {ln.hl} vượt số chữ của thẻ {focus} ({n} chữ, đếm từ 0)")
        if not self.lines:
            raise ValueError("cảnh không có câu thoại nào")
        keys = self.reveal_keys()
        for ln in self.lines:
            if ln.focus is not None and not 0 <= ln.focus < max(len(self.items), 1):
                raise ValueError(f"focus {ln.focus} ngoài số mục ({len(self.items)})")
            bad = [r for r in ln.reveal if r not in keys]
            if bad:
                raise ValueError(f"reveal không khớp mục nào: {bad}")
        return self

    @property
    def self_paced(self) -> bool:
        """Cảnh practice không có khoảng lặng `wait` / `echo`: người học tự tạm dừng video để trả lời, không bị bắt
        chờ đếm ngược. Slide hiện cả danh sách câu hỏi và dải nhắc tạm dừng; câu đang đọc được tô (đợt 24)."""
        return self.kind == "practice" and not any(ln.wait or ln.echo for ln in self.lines)

    def reveal_keys(self) -> set[str]:
        if self.kind in ("match", "pairs", "blanks", "mcq", "dictation"):
            return {str(it["n"]) for it in self.items}
        if self.kind == "order":
            return {str(it["k"]) for it in self.items}
        return {str(i) for i in range(len(self.items))}

    def unopened_answers(self) -> list[int]:
        """Cảnh qa: các mục (đếm từ 1) không dòng nào `reveal` — slide cứ ghi "Think: how would you answer?" trong lúc
        người nói đang trả lời (đợt 55)."""
        if self.kind != "qa":
            return []
        got = {r for ln in self.lines for r in ln.reveal}
        return [i + 1 for i in range(len(self.items)) if str(i) not in got]


class Lesson(_M):
    id: str = Field(pattern=r"^[A-Za-z0-9_.-]+$")
    activity: str
    title: str
    title_vi: str = ""
    tag: str = ""
    subtitle: str = ""
    speakers: dict[str, Speaker]
    gap: float = Field(0.45, ge=0, le=3)
    scene_gap: float = Field(0.8, ge=0, le=5)
    step: Optional[float] = Field(None, ge=0, le=5)   # cảnh jp: đọc từng chữ, nghỉ `step` giây giữa hai chữ (câu tự đặt `step` thì theo câu)
    scenes: list[Scene]

    @model_validator(mode="before")
    @classmethod
    def _lines(cls, data):
        """`- emma: "Hello"` → {"speaker": "emma", "text": "Hello"}."""
        if not isinstance(data, dict):
            return data
        data = dict(data)  # không sửa dữ liệu của người gọi
        known = set((data.get("speakers") or {}).keys())
        scenes = []
        for sc in data.get("scenes") or []:
            if not isinstance(sc, dict):
                scenes.append(sc)
                continue
            sc, out = dict(sc), []
            for ln in sc.get("lines") or []:
                if not isinstance(ln, dict):
                    raise ValueError(f"dòng thoại phải là bảng khóa–giá trị: {ln!r}")
                if "speaker" in ln or "text" in ln:  # đã ở dạng chuẩn (ví dụ từ model_dump)
                    out.append(dict(ln))
                    continue
                if "read" in ln:  # đọc nguyên một đoạn thư: chữ và cách đọc lấy từ mục `focus`
                    items = sc.get("items") or []
                    i = ln.get("focus")
                    if sc.get("kind") != "letter" or not isinstance(i, int) or not 0 <= i < len(items):
                        raise ValueError(f"`read` chỉ dùng trong cảnh letter, kèm `focus` là số thứ tự đoạn: {ln!r}")
                    if ln["read"] not in known:
                        raise ValueError(f"người nói chưa khai báo trong speakers: {ln['read']}")
                    row = {k: v for k, v in ln.items() if k in LINE_FIELDS and k != "read"}
                    row["speaker"], row["text"] = ln["read"], str(items[i]["text"])
                    if items[i].get("say") and "say" not in row:
                        row["say"] = str(items[i]["say"])
                    out.append(row)
                    continue
                who = [k for k in ln if k not in LINE_FIELDS]
                if len(who) > 1:
                    raise ValueError(f"một dòng chỉ có một người nói: {who}")
                if who and who[0] not in known:
                    raise ValueError(f"người nói chưa khai báo trong speakers: {who[0]}")
                row = {k: v for k, v in ln.items() if k in LINE_FIELDS}
                if who:
                    row["speaker"], row["text"] = who[0], str(ln[who[0]])
                out.append(row)
            sc["lines"] = out
            scenes.append(sc)
        if "scenes" in data:
            data["scenes"] = scenes
        return data

    @model_validator(mode="after")
    def _roles(self):
        for key, sp in self.speakers.items():
            if sp.lang != "ja":
                continue
            for v in ([sp.voice] if isinstance(sp.voice, str) else list(sp.voice.values())):
                if not v.startswith(("jf_", "jm_")):
                    raise ValueError(f"{sp.name} đọc tiếng Nhật (lang: ja) nhưng giọng '{v}' không phải giọng Nhật jf_*, jm_*")
        for sc in self.scenes:
            for ln in sc.lines:
                sp = self.speakers.get(ln.speaker or "")
                if sp and sp.lang == "ja" and re.search(r"[A-Za-z0-9]", ln.spoken):
                    raise ValueError(f"câu tiếng Nhật của {sp.name} có chữ Latin hoặc chữ số: {ln.spoken!r}"
                                     " — viết cách đọc bằng kana (ví dụ IT → アイティー) trong `say`")
            bad = [k for k in sc.roles if k not in self.speakers]
            if bad:
                raise ValueError(f"`roles` có người nói chưa khai báo: {', '.join(bad)}")
            for it in sc.items:
                for k in ("ask", "by"):
                    if k in it and it[k] not in self.speakers:
                        raise ValueError(f"`{k}: {it[k]}` không phải người nói đã khai báo")
            if sc.kind == "qa":  # thẻ trả lời ghi tên `by` (mặc định người nói cuối trong speakers): phải khớp người đọc
                last = list(self.speakers)[-1]
                for ln in sc.lines:
                    for r in ln.reveal:
                        by = sc.items[int(r)].get("by") or last
                        if ln.speaker and ln.speaker != by:
                            raise ValueError(f"cảnh qa: câu trả lời mục {r} do {ln.speaker} đọc nhưng thẻ ghi {by}"
                                             f" — thêm `by: {ln.speaker}` (và `ask`) cho mục đó")
        return self

    def chapters(self) -> list[tuple[int, str]]:
        return [(i, sc.chapter) for i, sc in enumerate(self.scenes) if sc.chapter]


LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)   # bản C đọc nhanh gấp 10, kết quả như bản Python (đợt 55)


def load(path: Path) -> Lesson:
    raw = yaml.load(Path(path).read_text(encoding="utf-8"), Loader=LOADER)
    try:
        return Lesson.model_validate(raw)
    except ValidationError as e:
        raise SystemExit(f"{path}: kịch bản không hợp lệ\n{e}") from None


def box_rects(box) -> list:
    """`box` của mục hình: một khung [x0, y0, x1, y1] hoặc danh sách khung (đợt 50: từ rẽ góc trong ô chữ như date of birth
    — xuống rồi sang ngang — đóng nhiều đoạn khung, nhãn ở đoạn đầu)."""
    if isinstance(box, (list, tuple)) and box and all(isinstance(b, (list, tuple)) for b in box):
        return list(box)
    return [box]


def book_dir(path: Path) -> Path:
    """Kịch bản nằm ở books/<sách>/lessons/ → thư mục sách là cha của lessons/."""
    return Path(path).resolve().parent.parent


def find_item(book: dict, activity: str) -> Optional[dict]:
    for sec in book.get("sections", []):
        for it in sec.get("items", []):
            if any(a.get("id") == activity for a in it.get("activities", [])):
                return it
    return None


def reading_plan(lesson: Lesson, sc: Scene, ln: Line, focus: int) -> tuple[list[int], list[str]]:
    """Cảnh jp: (số thứ tự các chữ trên thẻ được tô sáng, theo thứ tự đọc; các phần đọc riêng từng chữ).

    Câu tiếng Nhật, file nghe mặc định tô cả thẻ (thẻ đố thì không); câu tiếng Anh chỉ tô khi có `hl`. Có `step`
    (của câu, không thì của bài) và câu tiếng Nhật chia được thành nhiều phần (か、き、く) thì mỗi phần đọc riêng."""
    it = sc.items[focus] if sc.items else {}
    n = len(ja.card_tokens(str(it.get("jp", ""))))
    sp = lesson.speakers.get(ln.speaker or "")
    native = bool(ln.track) or bool(sp and sp.lang == "ja")
    if isinstance(ln.hl, list):
        seq = list(ln.hl)
    elif ln.hl == "all" or (native and ln.hl is None and not it.get("quiz")):
        seq = list(range(n))
    else:
        seq = []
    step = ln.step if ln.step is not None else (lesson.step or 0)
    parts: list[str] = []
    if step and sp and sp.lang == "ja" and len(seq) > 1:
        p = ja.split_parts(ln.spoken)
        if len(p) > 1:
            parts = p
    return seq, parts


def check_japanese(lesson: Lesson) -> list[str]:
    """Cảnh jp có câu thoại tiếng Nhật: bộ đọc phải đọc đúng như furigana, romaji khớp cách đọc (cần misaki).

    Mỗi thẻ so với các câu tiếng Nhật đọc lúc thẻ đó đang hiện (`focus`): mỗi câu đọc trọn thẻ (đọc lại nhiều lần
    cũng được), hoặc các câu ghép lại thành thẻ."""
    problems: list[str] = []
    for i, sc in enumerate(lesson.scenes):
        if sc.kind != "jp":
            continue
        by_card: dict[int, list[str]] = {}
        focus = 0
        for ln in sc.lines:
            if ln.focus is not None:
                focus = ln.focus
            if not (ln.speaker and lesson.speakers[ln.speaker].lang == "ja"):
                continue
            it = sc.items[focus]
            seq, parts = reading_plan(lesson, sc, ln, focus)
            if not it.get("quiz") and (parts or isinstance(ln.hl, list)):
                # đọc từng chữ, hoặc vài chữ trên thẻ: mỗi phần so với đúng chữ đó (như lúc dựng: thêm 。 cuối phần)
                toks = ja.card_tokens(str(it["jp"]), markup=True)
                roms = ja.romaji_tokens(str(it.get("romaji") or ""))
                where = f"cảnh {i}" + (f", thẻ {focus}" if len(sc.items) > 1 else "")
                if parts and len(parts) != len(seq):
                    problems.append(f"{where}: đọc từng chữ nhưng câu có {len(parts)} phần còn thẻ tô {len(seq)} chữ"
                                    f" — sửa câu, `hl`, hoặc đặt `step: 0` để đọc liền: {ln.spoken!r}")
                    continue
                pairs = list(zip(parts, seq)) if parts else [("".join(ja.split_parts(ln.spoken)) or ln.spoken, None)]
                for part, j in pairs:
                    want = toks[j] if j is not None else "".join(toks[k] for k in ln.hl)
                    idx = [j] if j is not None else ln.hl
                    romaji = " ".join(roms[k] for k in idx) if len(roms) == len(toks) else ""
                    try:
                        problems += [f"{where}, chữ {idx}: {m}" for m in ja.check_line(want, ja.as_said(part), romaji)]
                    except ja.JaError as e:
                        return [str(e)]
                continue
            by_card.setdefault(focus, []).append(ln.spoken)
        for k, spoken in by_card.items():
            it = sc.items[k]
            if it.get("quiz"):  # thẻ đố nghe: chữ chưa hiện, thẻ đáp án ngay sau đọc lại câu đó và được đối chiếu
                continue
            where = f"cảnh {i}" + (f", thẻ {k}" if len(sc.items) > 1 else "")
            text, romaji = str(it["jp"]), str(it.get("romaji") or "")
            try:
                if len(spoken) > 1 and not any(ja.check_line(text, s, romaji) for s in spoken):
                    continue
                problems += [f"{where}: {m}" for m in ja.check_line(text, "".join(spoken), romaji)]
            except ja.JaError as e:
                return [str(e)]
    return problems


def check(lesson: Lesson, bdir: Path) -> list[str]:
    """Đối chiếu kịch bản với book.json của sách: hoạt động có thật, trang ảnh nằm trong file; câu tiếng Nhật
    đọc đúng furigana."""
    problems: list[str] = check_japanese(lesson)
    bj = bdir / "book.json"
    if not bj.exists():
        return [f"không thấy {bj} — chạy agent nhập sách trước"]
    book = json.loads(bj.read_text(encoding="utf-8"))
    if not find_item(book, lesson.activity):
        problems.append(f"hoạt động {lesson.activity} không có trong book.json")
    for i, sc in enumerate(lesson.scenes):
        focus = 0
        for ln in sc.lines:
            focus = ln.focus if ln.focus is not None else focus
            if not ln.track:
                continue
            f = book.get("files", {}).get(ln.track)
            if not f or f.get("kind") != "audio":
                problems.append(f"cảnh {i}: không có file nghe '{ln.track}' trong book.json")
            elif not (bdir / f["path"]).exists():
                problems.append(f"cảnh {i}: thiếu file {f['path']}")
            elif ln.end is not None and f.get("durationSec") and ln.end > f["durationSec"] + 0.5:
                problems.append(f"cảnh {i}: {ln.track} chỉ dài {f['durationSec']:.1f} giây (end = {ln.end})")
            elif sc.kind == "jp":
                seq, _ = reading_plan(lesson, sc, ln, focus)
                step = ln.step if ln.step is not None else (lesson.step or 0)
                if step and len(seq) > 1:  # tô từng chữ theo khoảng lặng: số đoạn có tiếng phải bằng số chữ
                    from .timeline import track_spans
                    n = len(track_spans(bdir / f["path"], ln.start, ln.end))
                    if n != len(seq):
                        problems.append(f"cảnh {i}: {ln.track} ({ln.start}–{ln.end or 'hết'}) có {n} đoạn có tiếng nhưng"
                                        f" thẻ tô {len(seq)} chữ — chỉnh start / end, `hl`, hoặc đặt `step: 0` để tô"
                                        " cả thẻ")
        if not sc.image:
            continue
        f = book.get("files", {}).get(sc.image.pdf)
        if not f or f.get("kind") != "pdf":
            problems.append(f"cảnh {i}: không có file PDF '{sc.image.pdf}' trong book.json")
        elif sc.image.page > f.get("pages", 0):
            problems.append(f"cảnh {i}: trang {sc.image.page} vượt số trang của {sc.image.pdf}")
    return problems
