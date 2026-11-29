"""Speak each line of a vo_jobs/*.json file to vo_out/<job>/NN.wav (for timed voiceovers on existing videos)."""
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import voice
job = Path(sys.argv[1]); spec = json.loads(job.read_text())
out = Path("vo_out") / job.stem; out.mkdir(parents=True, exist_ok=True)
tmp = Path("build/tts"); tmp.mkdir(parents=True, exist_ok=True)
import time
for i, (t, text) in enumerate(spec["lines"]):
    if (out / f"{i:02d}.wav").exists():
        continue
    time.sleep(7)  # stay under the free-tier requests-per-minute limit
    f = voice.speak_any(text, spec["voice"], tmp / f"{i:02d}")
    dst = out / f"{i:02d}.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(f), "-ar", "48000", "-ac", "1", str(dst)], check=True)
    print("OK", dst, t, text[:50])
