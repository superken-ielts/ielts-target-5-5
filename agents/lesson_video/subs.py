"""Phụ đề cho đoạn nghe của sách: dòng `track` có `sub` = các câu [giây trong file, "lời"] hiện ở thanh phụ đề đúng lúc câu
đó bắt đầu (đợt 48, người học: "ko được ẩn transcript luôn show transcript của người nói kể cả audio nói cũng phải show
transcript ra luôn").

    python -m lesson_video subs ../books/<sách>/lessons/<id>.yaml                  # in phụ đề cho mọi đoạn nghe chưa có `sub`
    python -m lesson_video subs ../books/<sách>/lessons/<id>.yaml --write          # ghi vào kịch bản
    python -m lesson_video subs ../books/<sách>/lessons/<id>.yaml --write --refresh  # viết lại sau khi sửa work/subs.json

Nguồn là phụ đề đã soát của sách `work/subs.json` = {track: [[giây trong file, "lời"], …]} cho cả file nghe; mỗi dòng
`{track: …}` lấy các câu nằm trong đoạn `start`…`end` của nó (`select`). Track chưa có trong `work/subs.json` thì soạn bản
nháp từ lời chép tự động `work/transcripts/<track>.json` (lệnh `transcribe`): mỗi câu một mốc (giây của từ đầu tiên, sớm
hơn LEAD giây), câu dài chia ở dấu phẩy, nghỉ dài thì sang câu mới. Bản nháp chỉ để soát: sửa chữ theo Tapescript / trang
sách (tên riêng, số, từ nghe nhầm), ghi vào `work/subs.json`, rồi chạy lại với `--write --refresh`. Không sửa tay `sub`
trong kịch bản — test đòi `sub` khớp `work/subs.json`. Đoạn cắt giữa một câu phụ đề (chữ hiện mà không có tiếng, đợt 70) hoặc
giữa từ cuối (đợt 72) thì lệnh báo ⚠: kéo dài đoạn hoặc tách câu. `--write` giữ nguyên dòng `{track: …}`, chỉ thêm `sub: [` và mỗi câu
một dòng.
"""
from __future__ import annotations

import json
import math
import re
import subprocess
from array import array
from pathlib import Path
from typing import Optional

LEAD = 0.15        # hiện câu sớm hơn tiếng một chút
MAX_CHARS = 110    # câu dài hơn thì chia ở dấu phẩy / chỗ nghỉ
MAX_WORDS = 22
BREAK_GAP = 1.2    # nghỉ từ chừng này giây giữa hai từ thì sang câu mới
MERGE_GAP = 1.0    # hai mẩu ngắn cách nhau ít hơn chừng này giây …
MERGE_CHARS = 45   # … mà gộp lại không quá chừng này ký tự thì hiện chung một câu
_END = re.compile(r"[.?!…]['\")\]]*$")
_ABBR = {"mr.", "mrs.", "ms.", "dr.", "st.", "e.g.", "i.e.", "etc.", "a.m.", "p.m."}


# Bộ chép đọc từng đoạn ≤ 18 giây nên từ đầu đoạn hay bị viết hoa giữa câu ("Of course, You must…"): hạ chữ thường
# những từ chức năng này khi từ trước chưa hết câu.
_LOWER = set("""a an the and but or so because if when while then than that this these those there it its you your we
our they their he his she her him them me my us what which who where why how to of in on at for with from by as not
do does did is are was were be been have has had can could will would should must just also very really""".split())


def words_of(transcript: dict) -> list[tuple[float, float, str]]:
    """Mọi từ của một file chép: (giây bắt đầu, giây kết thúc ước lượng, từ) — kết thúc = đầu từ sau hoặc hết đoạn."""
    out: list[tuple[float, float, str]] = []
    for seg in transcript.get("segments", []):
        ws = [(float(t), str(w)) for t, w in seg.get("words", []) if str(w).strip()]
        for k, (t, w) in enumerate(ws):
            nxt = ws[k + 1][0] if k + 1 < len(ws) else float(seg.get("end", t + 0.4))
            if k == 0 and out and not _END.search(out[-1][2]) and w[:1].isupper() and w.lower().strip(",.?!") in _LOWER:
                w = w[:1].lower() + w[1:]
            out.append((t, max(t, nxt), w))
    return out


def load_words(book_dir: Path, track: str) -> Optional[list[tuple[float, float, str]]]:
    p = Path(book_dir) / "work" / "transcripts" / f"{track}.json"
    if not p.exists():
        return None
    return words_of(json.loads(p.read_text(encoding="utf-8")))


def _split_long(chunk: list[tuple[float, float, str]]) -> list[list[tuple[float, float, str]]]:
    """Câu quá dài cho thanh phụ đề: chia ở dấu phẩy gần giữa nhất, không có thì chia đôi theo số từ."""
    text = " ".join(w for _, _, w in chunk)
    if len(text) <= MAX_CHARS and len(chunk) <= MAX_WORDS:
        return [chunk]
    commas = [k for k, (_, _, w) in enumerate(chunk[:-1]) if w.endswith((",", ";", ":", "–", "-"))]
    mid = len(chunk) / 2
    cut = min(commas, key=lambda k: abs(k + 1 - mid)) + 1 if commas else int(mid)
    cut = min(max(cut, 1), len(chunk) - 1)
    return _split_long(chunk[:cut]) + _split_long(chunk[cut:])


def draft(words: list[tuple[float, float, str]], start: float, end: Optional[float]) -> list[list]:
    """Phụ đề nháp cho đoạn [start, end) của file: [[giây, "câu"], …]; giây tính từ đầu file như `start` / `end`."""
    sel = [w for w in words if w[0] >= start - 0.05 and (end is None or w[0] < end - 0.05)]
    chunks: list[list[tuple[float, float, str]]] = []
    cur: list[tuple[float, float, str]] = []
    for k, w in enumerate(sel):
        if cur and w[0] - cur[-1][1] >= BREAK_GAP:
            chunks.append(cur)
            cur = []
        cur.append(w)
        if _END.search(w[2]) and w[2].lower() not in _ABBR:
            chunks.append(cur)
            cur = []
    if cur:
        chunks.append(cur)
    merged: list[list[tuple[float, float, str]]] = []  # mẩu ngắn sát nhau ("Irregular." "Seven." "Made.") gộp một câu
    for ch in chunks:
        if (merged and ch[0][0] - merged[-1][-1][1] < MERGE_GAP
                and len(" ".join(w for _, _, w in merged[-1] + ch)) <= MERGE_CHARS):
            merged[-1] = merged[-1] + ch
        else:
            merged.append(ch)
    chunks = merged
    out: list[list] = []
    for ch in chunks:
        for part in _split_long(ch):
            t = max(start, round(part[0][0] - LEAD, 1))
            if out and t <= out[-1][0]:
                t = round(out[-1][0] + 0.1, 1)
            text = re.sub(r"(?<=[a-z])(?=\d)|(?<=\d)(?=[A-Z][a-z])", " ", " ".join(w for _, _, w in part).strip())
            if not out or _END.search(out[-1][1]):  # đầu câu thì viết hoa; phần sau của câu dài giữ nguyên
                text = text[:1].upper() + text[1:]
            out.append([t, text])
    return out


def _q(s: str) -> str:
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def render(cues: list[list], indent: int) -> str:
    """Phần thêm vào cuối dòng `{track: …}`: `, sub: [` rồi mỗi câu một dòng, đóng bằng `]}`."""
    pad = " " * (indent + 4)
    body = ",\n".join(f"{pad}[{t:g}, {_q(text)}]" for t, text in cues)
    return ", sub: [\n" + body + "]}"


_TRACK_LINE = re.compile(r"^(?P<ind>\s*)- \{(?P<body>track: .*)\}\s*$")
_SUB_OPEN = re.compile(r"^(?P<ind>\s*)- \{(?P<body>track: .*), sub: \[\s*$")


def load_reviewed(book_dir: Path) -> dict[str, list]:
    """Phụ đề đã soát của cả sách: `work/subs.json` = {track: [[giây, "lời"], …]} (cả file nghe, giây tính từ đầu file)."""
    p = Path(book_dir) / "work" / "subs.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def select(cues: list[list], start: float, end: Optional[float], carry: float = 3.0) -> list[list]:
    """Các câu của một đoạn [start, end): câu bắt đầu trong đoạn (sớm hơn `start` tối đa 0,3 giây, không sát `end` dưới 0,4
    giây — câu đó chỉ lóe lên), cộng câu đang nói dở lúc
    đoạn bắt đầu nếu câu đó mới bắt đầu chưa quá `carry` giây và câu đầu trong đoạn không bắt đầu ngay. Giây không nhỏ hơn
    `start`."""
    inside = [c for c in cues if start - 0.3 <= c[0] and (end is None or c[0] < end - 0.4)]  # câu sát cuối đoạn thì bỏ
    before = [c for c in cues if c[0] < start - 0.3]
    if before and start - before[-1][0] <= carry and (not inside or inside[0][0] > start + 0.6):
        inside = [before[-1]] + inside
    out: list[list] = []
    for t, text in inside:
        t = max(round(float(t), 2), start)
        if out and t <= out[-1][0]:
            t = round(out[-1][0] + 0.05, 2)
        out.append([t, text])
    return out


def unheard(cues: list[list], words: list[tuple[float, float, str]], start: float, end: Optional[float]) -> list[str]:
    """Chữ phụ đề hiện trong đoạn [start, end) mà tiếng nằm ngoài đoạn (đợt 70): đoạn cắt giữa một câu phụ đề thì người học
    đọc thấy lời không nghe được. So với mốc từng từ của lời chép; mẩu một từ ("Anyway,", "One.") thì bỏ qua."""
    def norm(t: str) -> list[str]:
        return re.sub(r"[^a-z0-9]+", " ", t.lower().replace("'", "")).split()
    shown = {text for _, text in select(cues, start, end)}
    out: list[str] = []
    for k, (t, text) in enumerate(cues):
        nxt = cues[k + 1][0] if k + 1 < len(cues) else float("inf")
        if text not in shown or nxt <= start or (end is not None and t >= end):
            continue
        own = [w for w in words if t - 0.1 <= w[0] < nxt - 0.05]
        for part in ([w for w in own if w[0] < start - LEAD], [w for w in own if end is not None and w[0] >= end - 0.08]):
            lost = " ".join(w for _, _, w in part)
            if len(norm(lost)) >= 2 and sum(w in norm(text) for w in norm(lost)) >= 0.6 * len(norm(lost)):
                out.append(lost)
            elif len(norm(lost)) == 1 and part[0] is own[-1] and norm(lost) == norm(text)[-1:] and end is not None:
                out.append(lost)   # mất đúng từ cuối câu ("… just say hello", đợt 72)
    return out


def clipped_word(words: list[tuple[float, float, str]], end: Optional[float]) -> Optional[str]:
    """Từ đang nói dở lúc đoạn nghe hết (`end` rơi vào giữa từ cuối trước một chỗ nghỉ), theo mốc của lời chép; mốc hết từ
    hay trễ hơn tiếng thật nên phải đối chiếu với `still_loud`."""
    last = [w for w in words if end is not None and w[0] < end - 0.08][-1:]
    after = [w for w in words if last and w[0] > last[0][0]]
    return last[0][2] if last and end < last[0][1] - 0.2 and (not after or after[0][0] > last[0][1] + 0.05) else None


def still_loud(audio: Path, t: float, below: float = 25.0) -> bool:
    """File nghe còn tiếng nói ngay sau giây `t`: 0,08 giây sau đó không nhỏ hơn mức nói to của file quá `below` dB."""
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(audio), "-vn", "-ac", "1", "-ar", "8000", "-f",
                          "s16le", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout
    pcm = array("h", raw[:len(raw) // 2 * 2])
    level = [20 * math.log10(math.sqrt(sum(v * v for v in pcm[k:k + 160]) / 160) + 1) for k in range(0, len(pcm) - 159, 160)]
    k = round(t / 0.02)
    return bool(level[k:k + 4]) and min(level[k:k + 4]) > sorted(level)[int(len(level) * 0.95)] - below


def cut_lines(lesson, book_dir: Path) -> list[str]:
    """Các đoạn nghe của kịch bản có phụ đề thừa chữ (`unheard`) hoặc hết giữa một từ (`clipped_word`), mỗi đoạn một dòng nhắc."""
    reviewed = load_reviewed(book_dir)
    if not any(ln.sub and ln.track in reviewed for scene in lesson.scenes for ln in scene.lines):
        return []   # không có đoạn nghe nào có phụ đề đã soát: khỏi đọc book.json (`check` gọi cho mọi kịch bản, đợt 74)
    files = json.loads((Path(book_dir) / "book.json").read_text(encoding="utf-8"))["files"]
    out: list[str] = []
    for i, scene in enumerate(lesson.scenes):
        for ln in scene.lines:
            words = load_words(book_dir, ln.track) if ln.track and ln.sub and ln.track in reviewed else None
            for lost in unheard(reviewed[ln.track], words, ln.start or 0.0, ln.end) if words else []:
                out.append(f"cảnh {i} · {ln.track} {ln.start or 0:g}–{ln.end if ln.end is not None else 'hết'}: "
                           f"phụ đề hiện \"{lost}\" mà đoạn nghe không có — đổi start / end, hoặc tách câu trong work/subs.json")
            half = clipped_word(words, ln.end) if words else None
            if half and ln.track in files and still_loud(Path(book_dir) / files[ln.track]["path"], ln.end):
                out.append(f"cảnh {i} · {ln.track} {ln.start or 0:g}–{ln.end:g}: đoạn nghe hết giữa từ \"{half}\" — lùi end ra sau")
    return out


def fill(text: str, book_dir: Path, refresh: bool = False) -> tuple[str, list[str]]:
    """Thêm `sub` vào mọi dòng `{track: …}` viết trên một dòng chưa có `sub`: lấy từ phụ đề đã soát (`work/subs.json`) nếu
    có track đó, không thì soạn nháp từ lời chép tự động. `refresh`: viết lại cả `sub` đã có của các track trong
    `work/subs.json` (sau khi sửa phụ đề đã soát). Trả về (kịch bản mới, ghi chú)."""
    import yaml
    reviewed = load_reviewed(book_dir)
    notes: list[str] = []
    cache: dict[str, Optional[list]] = {}
    out_lines: list[str] = []
    lines = text.split("\n")
    k = 0
    while k < len(lines):
        raw = lines[k]
        k += 1
        m = _TRACK_LINE.match(raw)
        if m and "sub:" in m.group("body"):
            m = None
        mo = _SUB_OPEN.match(raw)
        if mo:
            if not refresh:
                out_lines.append(raw)
                continue
            block = [raw]
            while k < len(lines) and not block[-1].rstrip().endswith("]]}"):
                block.append(lines[k])
                k += 1
            item = yaml.safe_load("{" + mo.group("body") + "}")
            if str(item["track"]) not in reviewed:
                out_lines += block
                continue
            raw = mo.group("ind") + "- {" + mo.group("body") + "}"
            m = _TRACK_LINE.match(raw)
        if not m:
            out_lines.append(raw)
            continue
        item = yaml.safe_load("{" + m.group("body") + "}")
        track, start, end = str(item["track"]), float(item.get("start", 0) or 0), item.get("end")
        where = f"{track} {start:g}–{end if end is not None else 'hết'}"
        if track in reviewed:
            cues, kind = select(reviewed[track], start, end), "đã soát"
        else:
            if track not in cache:
                cache[track] = load_words(book_dir, track)
            if cache[track] is None:
                notes.append(f"{where}: chưa có work/transcripts/{track}.json — chạy `python -m lesson_video transcribe` trước")
                out_lines.append(raw)
                continue
            cues, kind = draft(cache[track], start, end), "NHÁP — soát với sách rồi sửa"
        if not cues:
            notes.append(f"{where}: không có câu nào")
            out_lines.append(raw)
            continue
        out_lines.append(raw.rstrip()[:-1] + render(cues, len(m.group("ind"))))
        notes.append(f"{where}: {len(cues)} câu ({kind})")
    return "\n".join(out_lines), notes


def main(paths: list[str], write: bool = False, refresh: bool = False) -> int:
    from . import script as sc
    bad = 0
    for p in paths:
        path = Path(p)
        new, notes = fill(path.read_text(encoding="utf-8"), sc.book_dir(path), refresh=refresh)
        print(f"{path}:")
        for n in notes:
            print("  " + n)
        if not notes:
            print("  không có đoạn nghe nào cần phụ đề")
        if write and new != path.read_text(encoding="utf-8"):
            path.write_text(new, encoding="utf-8")
            try:
                sc.load(path)
            except Exception as e:  # noqa: BLE001 — báo rồi để người viết sửa
                print(f"  ⚠ kịch bản sau khi ghi không hợp lệ: {e}")
                bad += 1
            else:
                print("  đã ghi")
        elif not write:
            print(new if len(paths) == 1 else "")
        for c in cut_lines(sc.load(path), sc.book_dir(path)) if not bad else []:
            print("  ⚠ " + c)
    return 1 if bad else 0
