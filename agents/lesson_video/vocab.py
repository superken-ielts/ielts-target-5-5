"""Bộ thẻ từ vựng của sách cho tab Sách (ôn kiểu Anki theo từng module / section).

    python -m lesson_video vocab <thư mục sách>

Gom thẻ từ các kịch bản video `books/<sách>/lessons/*.yaml`:
  - cảnh `dictation` (video nghe – viết Oxford Word Skills Basic): phần 1 "Từ trong sách" → thẻ loại "b", phần 2
    "Từ thêm theo chủ đề" → loại "x"; phần 3 "Câu giao tiếp" là câu, không phải từ, nên không lấy;
  - cảnh `words` (từ A2 cuối video Giai đoạn 0): mỗi mục một thẻ loại "b"; nghĩa "sức khỏe — health problems" tách
    thành nghĩa và câu / cụm ví dụ.
Mỗi thẻ: [tiếng Anh, nghĩa tiếng Việt, câu ví dụ, từ loại, loại]. Thẻ gắn với unit (mục trong book.json) của video;
trong một unit, chữ tiếng Anh trùng nhau thì giữ thẻ đầu tiên. Ghi `lessons/vocab.json`; `build` tự ghi lại sau khi cập
nhật lessons.json, `prune` cũng vậy. Không sửa tay file này — sửa kịch bản (hoặc dữ liệu sinh kịch bản) rồi chạy lại.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

import yaml

from . import script as sc

FILE = "vocab.json"
NOTE = "Sinh bằng: python -m lesson_video vocab <thư mục sách> (build tự cập nhật). Không sửa tay."
PARTS = {"1.": "b", "2.": "x"}   # chương của cảnh dictation → loại thẻ; chương khác (3. Câu giao tiếp) bỏ qua
HAS_CARDS = re.compile(r"kind:\s*['\"]?(dictation|words)\b")   # lọc nhanh trước khi đọc yaml (đọc cả trăm kịch bản chậm)
LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)


def norm(text: str) -> str:
    """Khóa so trùng: chữ thường, gộp khoảng trắng."""
    return re.sub(r"\s+", " ", str(text)).strip().lower()


def cards_of(raw: dict) -> list[list[str]]:
    """Thẻ của một kịch bản (đã đọc bằng yaml), theo thứ tự trong video."""
    out: list[list[str]] = []
    part = ""
    for scene in raw.get("scenes") or []:
        part = scene.get("chapter") or part
        kind = scene.get("kind")
        if kind == "dictation":
            k = next((v for p, v in PARTS.items() if part.startswith(p)), None)
            if not k:
                continue
            for it in scene.get("items") or []:
                out.append([str(it.get("answer", "")), str(it.get("vi", "")), str(it.get("ex", "")),
                            str(it.get("pos", "")), k])
        elif kind == "words":
            for it in scene.get("items") or []:
                vi, _, ex = str(it.get("vi", "")).partition(" — ")
                out.append([str(it.get("w", "")), vi.strip(), ex.strip(), str(it.get("pos", "")), "b"])
    return [c for c in out if c[0].strip() and c[1].strip()]


def collect(book_dir: Path) -> dict[str, list[list[str]]]:
    """{mã unit: [thẻ…]} theo thứ tự unit trong book.json; unit không có thẻ thì không có khóa."""
    book_dir = Path(book_dir)
    book = json.loads((book_dir / "book.json").read_text(encoding="utf-8"))
    by_item: dict[str, list[list[str]]] = {}
    for path in sorted((book_dir / "lessons").glob("*.yaml")):
        text = path.read_text(encoding="utf-8")
        if not HAS_CARDS.search(text):
            continue
        raw = yaml.load(text, Loader=LOADER) or {}
        cards = cards_of(raw)
        if not cards:
            continue
        item = sc.find_item(book, raw.get("activity", ""))
        if not item:
            continue
        by_item.setdefault(item["id"], []).extend(cards)
    out: dict[str, list[list[str]]] = {}
    for sec in book.get("sections", []):
        for it in sec.get("items", []):
            seen, rows = set(), []
            for c in by_item.get(it["id"], []):
                if norm(c[0]) not in seen:
                    seen.add(norm(c[0]))
                    rows.append(c)
            if rows:
                out[it["id"]] = rows
    return out


def dumps(items: dict[str, list[list[str]]]) -> str:
    """JSON một thẻ một dòng (diff dễ đọc); build.py nhúng vào trang dạng nén."""
    head = json.dumps({"schema": "book-vocab/1", "note": NOTE}, ensure_ascii=False)[:-1]
    units = [f" {json.dumps(k)}: [\n" + ",\n".join("  " + json.dumps(c, ensure_ascii=False) for c in rows) + "\n ]"
             for k, rows in items.items()]
    return head + ', "items": {\n' + ",\n".join(units) + "\n}}\n"


def write(book_dir: Path) -> Path | None:
    """Ghi lessons/vocab.json; sách không có thẻ nào thì không có file (xóa file cũ nếu còn). Trả về đường dẫn đã ghi."""
    book_dir = Path(book_dir)
    path = book_dir / "lessons" / FILE
    items = collect(book_dir)
    if not items:
        path.unlink(missing_ok=True)
        return None
    text = dumps(items)
    if not path.exists() or path.read_text(encoding="utf-8") != text:
        path.write_text(text, encoding="utf-8")
    return path


def run(book_dir: Path) -> int:
    path = write(book_dir)
    if not path:
        print("không có thẻ từ nào (cần cảnh dictation hoặc words trong lessons/*.yaml)")
        return 0
    items = json.loads(path.read_text(encoding="utf-8"))["items"]
    n = sum(len(v) for v in items.values())
    print(f"{path}: {n} thẻ, {len(items)} unit")
    return 0
