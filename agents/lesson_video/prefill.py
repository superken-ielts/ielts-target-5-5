"""Đọc trước lời thoại bằng nhiều tiến trình: `python -m lesson_video build <kịch bản>… --jobs 4` (đợt 53).

Một tiến trình Kokoro để ONNX tự chọn số luồng dùng không hết các lõi: máy 4 lõi, hai bản dựng song song đọc được khoảng 0,6×
thời gian thật. Bốn tiến trình, mỗi tiến trình một luồng, đọc được khoảng 1,35×. Tiếng ghi vào cùng bộ nhớ `--cache`, cùng khóa
(`timeline.cache_path`), nên sau đó `build` chỉ còn ghép và mã hóa. Dừng giữa chừng thì chạy lại, chỉ đọc những câu còn thiếu.
"""
from __future__ import annotations

import multiprocessing
import os
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Callable, Iterable, Optional

import numpy as np

from . import timeline, tts

_ENGINE = None          # bộ đọc của tiến trình con
Task = tuple[str, str, Optional[float]]   # giọng, chữ sẽ đọc, tốc độ riêng của câu


class _Recorder:
    """Bộ đọc giả: chạy `timeline.build` để biết bản dựng sẽ đọc những câu nào."""

    def __init__(self, name: str):
        self.name, self.calls = name, []

    def check(self, voice: str) -> None:
        pass

    def synth(self, text: str, voice: str, speed: Optional[float] = None) -> tuple[np.ndarray, int]:
        self.calls.append((voice, text, speed))
        return np.zeros(240, dtype=np.int16), 24000


def missing(lessons: Iterable[tuple], name: str, tag: str, cache_dir: Path) -> list[Task]:
    """Các câu của `lessons` (cặp kịch bản, thư mục sách) chưa có trong bộ nhớ tiếng, mỗi câu một lần, đúng thứ tự."""
    todo: dict[Task, None] = {}
    for lesson, bdir in lessons:
        rec = _Recorder(name)
        timeline.build(lesson, rec, say=lambda *_: None, cache_dir=None, book_dir=bdir)
        todo.update(dict.fromkeys(rec.calls))
    return [t for t in todo if not timeline.cache_path(cache_dir, tag, *t).exists()]


def _start(speed: float, model: Optional[str], voices: Optional[str]) -> None:
    global _ENGINE
    _ENGINE = tts.get("kokoro", speed=speed, model=model, voices=voices, threads=1)


def store(engine, cache_dir: Path, task: Task) -> float:
    """Đọc một câu rồi ghi vào bộ nhớ (ghi file tạm rồi đổi tên: bản dựng khác không bao giờ đọc phải file dở). Trả về số giây."""
    voice, text, speed = task
    path = timeline.cache_path(cache_dir, engine.tag, voice, text, speed)
    data, rate = engine.synth(text, voice) if speed is None else engine.synth(text, voice, speed=speed)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.stem}.{os.getpid()}.npz")
    np.savez(tmp, data=data, rate=rate)
    tmp.replace(path)
    return len(data) / rate


def _read(args: tuple[Path, Task]) -> float:
    return store(_ENGINE, *args)


def run(lessons: Iterable[tuple], engine, cache_dir: Path, jobs: int, model: Optional[str] = None,
        voices: Optional[str] = None, say: Callable[[str], None] = print) -> int:
    """Đọc trước mọi câu còn thiếu bằng `jobs` tiến trình một luồng. Trả về số câu đã đọc."""
    todo = missing(lessons, engine.name, engine.tag, cache_dir)
    if not todo:
        return 0
    say(f"đọc trước {len(todo)} câu bằng {min(jobs, len(todo))} tiến trình")
    # spawn: tiến trình cha đã mở phiên ONNX nhiều luồng, fork lúc này có thể treo
    with ProcessPoolExecutor(min(jobs, len(todo)), mp_context=multiprocessing.get_context("spawn"),
                             initializer=_start, initargs=(engine.speed, model, voices)) as pool:
        for i, _ in enumerate(pool.map(_read, [(Path(cache_dir), t) for t in todo]), 1):
            if i % 20 == 0 or i == len(todo):
                say(f"  đọc trước {i}/{len(todo)} câu")
    return len(todo)
