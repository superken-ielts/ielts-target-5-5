"""Dòng lệnh `python -m lesson_video`.

    python -m lesson_video check <kịch bản.yaml>…
    python -m lesson_video build <kịch bản.yaml>… [--engine auto|kokoro|flite|silent] [--speed 0.9]
                                 [--model F.onnx] [--voices THƯ_MỤC] [--out THƯ_MỤC] [--work THƯ_MỤC] [--no-cache]
                                 [--jobs 4]          # đọc trước lời của mọi kịch bản bằng 4 tiến trình rồi mới dựng

    python -m lesson_video coverage <thư mục sách> [--unit U01 …]
    python -m lesson_video vocab <thư mục sách>      # ghi lessons/vocab.json: thẻ từ cho tab Sách (ôn kiểu Anki theo module)
    python -m lesson_video prune <thư mục sách>      # xóa kịch bản .yaml rồi chạy lệnh này để gỡ video khỏi lessons.json
    python -m lesson_video transcribe <thư mục sách> 1.7 [1.20]   # chép lời audio của sách vào work/transcripts/
    python -m lesson_video phonemes <kịch bản.yaml>… [--all] [--watch từ …]   # soát cách Kokoro đọc trước khi dựng
    python -m lesson_video subs <kịch bản.yaml>… [--write] [--refresh]        # phụ đề cho đoạn nghe của sách (đợt 48)
    python -m lesson_video wordlist <thư mục sách> --unit U05 [--level A2]   # từ A2 của unit (bảng từ English Profile);
                                                                                # --level all: sách không chia cấp độ (Oxford)

`build` ghi <id>.mp4 cạnh kịch bản, cập nhật lessons.json và vocab.json; có `--out` thì chỉ ghi video vào thư mục đó
(xem thử), không đụng lessons.json. `--work` giữ lại ảnh từng khung hình và file tiếng để soát.
Tiếng từng câu được lưu ở ~/.cache/lesson_video/tts nên dựng lại chỉ đọc những câu đã đổi.
"""
from __future__ import annotations

import argparse
import json
import sys
import tempfile
from pathlib import Path

from . import coverage, prefill, script as sc, subs, timeline, tts, video, vocab
from .slides import Slides, caption_cut, scene_missing_glyphs


def _check(paths: list[str]) -> int:
    bad = 0
    for p in paths:
        lesson = sc.load(Path(p))
        problems = sc.check(lesson, sc.book_dir(Path(p)))
        for msg in problems:
            print(f"{p}: {msg}")
        bad += bool(problems)
        if not problems:
            n = sum(1 for s in lesson.scenes for ln in s.lines if ln.speaker)
            print(f"{p}: OK — {len(lesson.scenes)} cảnh, {n} câu thoại, hoạt động {lesson.activity}")
        bare = sum(1 for s in lesson.scenes if s.kind != "jp" for ln in s.lines if ln.track and not ln.sub)
        if bare:  # video mới phải hiện lời cả khi phát audio của sách (đợt 48); kịch bản cũ chưa dựng lại thì chỉ nhắc
            print(f"{p}: ⚠ {bare} đoạn nghe chưa có phụ đề `sub` — python -m lesson_video subs {p} --write")
        for msg in subs.cut_lines(lesson, sc.book_dir(Path(p))) if not problems else []:  # lời hiện mà không có tiếng (đợt 74)
            print(f"{p}: ⚠ {msg}")
        if any(s.kind == "jp" for s in lesson.scenes):   # thẻ tiếng Nhật: câu cuối bị cắt khỏi thẻ (đợt 75)
            from . import jpcard
            for msg in jpcard.overflow(lesson):
                print(f"{p}: ⚠ {msg}")
        for i, s in enumerate(lesson.scenes):  # khung lời dưới video cắt "…" câu quá dài (đợt 51): tách câu trước khi dựng
            odd = scene_missing_glyphs(s)   # ✓ ✗ ▶ … hiện thành ô vuông (đợt 53)
            if odd:
                print(f"{p}: ⚠ cảnh {i}: phông chữ của slide không có ký tự {' '.join(odd)} — viết bằng chữ")
            shut = s.unopened_answers()   # slide vẫn ghi "Think: how would you answer?" khi đang trả lời (đợt 55)
            if shut:
                print(f"{p}: ⚠ cảnh {i}: câu trả lời {', '.join(map(str, shut))} chưa mở — thêm `reveal` ở dòng trả lời")
            if s.kind in ("jp", "dictation"):
                continue
            for ln in s.lines:
                texts = [ln.text] if ln.speaker else [t for _, t in ln.sub] if ln.track else []
                for t in texts:
                    cut = caption_cut(t, ln.vi)
                    if cut:
                        print(f"{p}: ⚠ cảnh {i}: {' và '.join(cut)} dài quá khung lời, bị cắt \"…\" — tách câu: {t[:70]}")
    return 3 if bad else 0


def _build(args) -> int:
    engine = tts.get(args.engine, speed=args.speed, model=args.model, voices=args.voices)
    cache = None if args.no_cache else Path(args.cache)
    print(f"bộ đọc: {engine.name} ({engine.tag})")
    if args.jobs > 1 and cache and engine.name == "kokoro":
        todo = [(sc.load(Path(p).resolve()), sc.book_dir(Path(p).resolve())) for p in args.lessons]
        problems = [f"{p}: {m}" for p, (lesson, bdir) in zip(args.lessons, todo) for m in sc.check(lesson, bdir)]
        if problems:  # báo ngay, đừng để đọc xong hai mươi phút mới biết kịch bản cuối bị lỗi
            print("\n".join(problems))
            return 3
        prefill.run(todo, engine, cache, args.jobs, args.model, args.voices)
    for p in args.lessons:
        path = Path(p).resolve()
        lesson = sc.load(path)
        bdir = sc.book_dir(path)
        problems = sc.check(lesson, bdir)
        if problems:
            print("\n".join(f"{p}: {m}" for m in problems))
            return 3
        print(f"{lesson.id}: đọc lời thoại ({engine.name})")
        tl = timeline.build(lesson, engine, cache_dir=cache, book_dir=bdir)
        voices = {k: engine.describe(s.voice_for(engine.name)) for k, s in lesson.speakers.items()}
        slides = Slides(lesson, bdir)
        out = (Path(args.out).resolve() if args.out else path.parent) / f"{lesson.id}.mp4"
        with tempfile.TemporaryDirectory(prefix="lesson-") as tmp:
            work = Path(args.work).resolve() / lesson.id if args.work else Path(tmp)
            video.encode(lesson, tl, slides, out, work)
        got = video.probe(out)
        if got and abs(got - tl.total) > 1.0:
            print(f"{lesson.id}: video dài {got:.1f}s, lệch so với lời thoại {tl.total:.1f}s", file=sys.stderr)
            return 3
        mins, secs = divmod(int(round(tl.total)), 60)
        print(f"{lesson.id}: {out} — {mins}:{secs:02d}, {out.stat().st_size / 1e6:.1f} MB, {len(tl.chapters)} chương")
        if not args.out:
            book = json.loads((bdir / "book.json").read_text(encoding="utf-8"))
            entry = video.manifest_entry(lesson, sc.find_item(book, lesson.activity), tl, out, voices, engine.name)
            print(f"  cập nhật {video.write_manifest(path.parent, entry)}")
            deck = vocab.write(bdir)
            if deck:
                print(f"  cập nhật {deck}")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="lesson_video", description="Dựng video bài giảng từ kịch bản YAML")
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check", help="kiểm tra kịch bản với book.json")
    c.add_argument("lessons", nargs="+")
    b = sub.add_parser("build", help="đọc lời, vẽ slide, ghép video")
    b.add_argument("lessons", nargs="+")
    b.add_argument("--engine", default="auto", choices=["auto", "kokoro", "flite", "silent"],
                   help="auto = kokoro nếu tìm thấy model, không thì flite")
    b.add_argument("--speed", type=float, default=0.9, help="tốc độ đọc (1.0 = bình thường; 0.9 chậm hơn cho người mới)")
    b.add_argument("--model", help="file model Kokoro .onnx (mặc định: biến KOKORO_MODEL hoặc ~/.cache/lesson_video/kokoro/*.onnx)")
    b.add_argument("--voices", help="thư mục giọng Kokoro *.bin hoặc file .npz (mặc định: KOKORO_VOICES hoặc …/kokoro/voices)")
    b.add_argument("--cache", default=str(tts.HOME / "tts"), help="thư mục lưu tiếng từng câu")
    b.add_argument("--no-cache", action="store_true", help="không dùng bộ nhớ tiếng đã đọc")
    b.add_argument("--jobs", type=int, default=1, help="đọc trước lời thoại bằng N tiến trình Kokoro (máy 4 lõi: 4, nhanh gấp đôi)")
    b.add_argument("--out", help="ghi video vào thư mục này, không cập nhật lessons.json")
    b.add_argument("--work", help="giữ khung hình và file tiếng ở thư mục này")
    r = sub.add_parser("prune", help="bỏ khỏi lessons.json (và xóa file .mp4) video không còn kịch bản .yaml")
    r.add_argument("book", help="thư mục sách (có lessons/)")
    u = sub.add_parser("subs", help="phụ đề cho đoạn nghe (`track` + `sub`): từ work/subs.json đã soát, không thì nháp từ lời chép")
    u.add_argument("lessons", nargs="+")
    u.add_argument("--write", action="store_true", help="ghi vào kịch bản (không có thì chỉ in)")
    u.add_argument("--refresh", action="store_true", help="viết lại cả `sub` đã có của các track trong work/subs.json")
    t = sub.add_parser("transcribe", help="chép lời audio của sách (Parakeet qua sherpa-onnx) vào work/transcripts/")
    t.add_argument("book", help="thư mục sách (có book.json)")
    t.add_argument("first", help="mã track đầu, ví dụ 1.7")
    t.add_argument("last", nargs="?", help="mã track cuối (bỏ trống = chỉ một track)")
    t.add_argument("--model", help="thư mục model (mặc định: LESSON_ASR_MODEL hoặc ~/.cache/lesson_video/asr/<model>)")
    f = sub.add_parser("phonemes", help="phiên âm Kokoro các câu dễ đọc sai (tên riêng, số, từ đồng tự) để soát trước khi dựng")
    f.add_argument("lessons", nargs="+")
    f.add_argument("--all", action="store_true", help="in mọi câu tiếng Anh")
    f.add_argument("--watch", nargs="*", default=[], help="thêm từ cần soát")
    w = sub.add_parser("wordlist", help="từ của unit theo cấp độ English Profile (bảng từ của sách), từ nào chưa hiện ở cảnh words")
    w.add_argument("book", help="thư mục sách (có bảng từ *Wordlist.xls hoặc work/wordlist.json)")
    w.add_argument("--unit", required=True, help="unit, ví dụ U05 (Intro = U00)")
    w.add_argument("--level", default="A2", help="cấp độ English Profile: A1, A2, B1… (mặc định A2); all = mọi từ của unit")
    d = sub.add_parser("vocab", help="ghi lessons/vocab.json: thẻ từ (cảnh dictation, words) cho tab Sách")
    d.add_argument("book", help="thư mục sách (có book.json và lessons/)")
    v = sub.add_parser("coverage", help="bảng phần nào của unit đã có video, phần nào chưa")
    v.add_argument("book", help="thư mục sách (có book.json)")
    v.add_argument("--unit", action="append", help="chỉ in unit này (lặp lại được), ví dụ --unit U01")
    args = ap.parse_args(argv)
    if args.cmd == "prune":
        gone = video.prune_manifest(Path(args.book) / "lessons")
        print(f"đã bỏ {len(gone)} video không còn kịch bản" + (": " + ", ".join(gone) if gone else ""))
        vocab.write(Path(args.book))
        return 0
    if args.cmd == "vocab":
        return vocab.run(Path(args.book))
    if args.cmd == "subs":
        from . import subs
        return subs.main(args.lessons, write=args.write, refresh=args.refresh)
    if args.cmd == "transcribe":
        from . import transcribe
        try:
            transcribe.run(Path(args.book), args.first, args.last, args.model)
        except transcribe.ASRError as e:
            print(e, file=sys.stderr)
            return 2
        return 0
    if args.cmd == "phonemes":
        from . import phonemes
        try:
            return phonemes.run(args.lessons, args.all, args.watch)
        except ImportError:
            print("Chưa cài kokoro-onnx: pip install -e '.[kokoro]'", file=sys.stderr)
            return 2
    if args.cmd == "wordlist":
        from . import wordlist
        try:
            return wordlist.run(Path(args.book), args.unit, args.level)
        except wordlist.WordlistError as e:
            print(e, file=sys.stderr)
            return 2
    if args.cmd == "coverage":
        print(coverage.to_markdown(coverage.coverage(Path(args.book), args.unit)))
        return 0
    try:
        return _check(args.lessons) if args.cmd == "check" else _build(args)
    except tts.TTSError as e:
        print(e, file=sys.stderr)
        return 2
