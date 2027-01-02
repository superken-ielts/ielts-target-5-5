"""Chép lời audio tiếng Nhật của GENKI: từng đoạn có tiếng kèm mốc giây — docs/agent-hoc-tap/07 mục 4.7 (đợt 75).

python3 books/Genki/work/scripts/asr_ja.py K04-09 K04-10      # ghi spans/<track>.json: [[bắt đầu, kết thúc, "lời"], …] và in ra

gen_jp.py lấy mốc giây các câu luyện tập từ đây; lời chép dùng để đối chiếu với trang sách trước khi viết kịch bản. Cần
`pip install sherpa-onnx` và model sherpa-onnx-nemo-parakeet-tdt_ctc-0.6b-ja-35000-int8 (GitHub releases của k2-fsa/sherpa-onnx, mục
asr-models, 490 MB) giải nén vào ~/.cache/lesson_video/asr/, hoặc chỉ đường bằng biến LESSON_ASR_JA.
"""
import json
import os
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
BOOK = HERE.parents[1]
sys.path.insert(0, str(HERE.parents[3] / "agents"))
from lesson_video import transcribe as tr  # noqa: E402

MODEL = Path(os.environ.get("LESSON_ASR_JA") or Path.home() / ".cache/lesson_video/asr/sherpa-onnx-nemo-parakeet-tdt_ctc-0.6b-ja-35000-int8")
RATE = 16000


def main(tracks: list[str]) -> None:
    import sherpa_onnx
    if not (MODEL / "tokens.txt").exists():
        raise SystemExit(f"không thấy model ở {MODEL} (xem đầu file)")
    rec = sherpa_onnx.OfflineRecognizer.from_nemo_ctc(model=str(MODEL / "model.int8.onnx"), tokens=str(MODEL / "tokens.txt"), num_threads=2)
    files = json.loads((BOOK / "book.json").read_text(encoding="utf-8"))["files"]
    (HERE / "spans").mkdir(exist_ok=True)
    for t in tracks:
        path = BOOK / files[t]["path"]
        raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(RATE), "-f", "f32le", "-"],
                             capture_output=True, check=True, stdin=subprocess.DEVNULL).stdout
        x, quiet = np.frombuffer(raw, dtype=np.float32), np.zeros(RATE // 2, dtype=np.float32)
        out = []
        for a, b in tr.speech_spans(tr.silences(path, "-42dB", 0.5), len(x) / RATE):
            st = rec.create_stream()     # đệm nửa giây lặng hai đầu: đoạn một chữ không bị mất âm đầu
            st.accept_waveform(RATE, np.concatenate([quiet, x[int(max(0, a - 0.15) * RATE):int((b + 0.2) * RATE)], quiet]))
            rec.decode_stream(st)
            out.append([a, b, st.result.text.strip()])
        rows = ",\n".join(json.dumps(r, ensure_ascii=False) for r in out)
        (HERE / "spans" / f"{t}.json").write_text(f"[\n{rows}\n]\n", encoding="utf-8")
        print(f"# {t} · {len(x) / RATE:.1f} giây", *(f"{a:7.2f}–{b:7.2f}  {w}" for a, b, w in out), sep="\n")


if __name__ == "__main__":
    main(sys.argv[1:])
