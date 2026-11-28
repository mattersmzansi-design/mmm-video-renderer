"""Reads one paragraph in several voices so the owner can pick by ear. Writes samples/voice-test/*.mp3."""
import subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import voice

TEXT = ("Is South Africa Africa's richest country? It can be first, or sixth. It depends on what you measure. "
        "On the number of dollar millionaires, South Africa leads by a wide margin, with forty-eight thousand two hundred. "
        "But on average income per person, it is sixth, behind Seychelles and Mauritius. "
        "No single country wins every round.")
VOICES = [
    ("gemini-charon", {"engine": "gemini", "name": "Charon"}),
    ("gemini-sadaltager", {"engine": "gemini", "name": "Sadaltager"}),
    ("gemini-rasalgethi", {"engine": "gemini", "name": "Rasalgethi"}),
    ("gemini-kore", {"engine": "gemini", "name": "Kore"}),
    ("gemini-gacrux", {"engine": "gemini", "name": "Gacrux"}),
    ("gemini-sulafat", {"engine": "gemini", "name": "Sulafat"}),
    ("gemini-charon-sa-accent", {"engine": "gemini", "name": "Charon",
        "style": voice.DEFAULT_STYLE + " Speak with a natural South African English accent."}),
    ("kokoro-bf_emma-current", {"engine": "kokoro", "name": "bf_emma", "speed": 1.0, "lang": "en-gb"}),
]
out = Path("samples/voice-test"); out.mkdir(parents=True, exist_ok=True)
tmp = Path("build/vt"); tmp.mkdir(parents=True, exist_ok=True)
for i, (name, cfg) in enumerate(VOICES, 1):
    try:
        f = voice.speak_any(TEXT, cfg, tmp / name)
        dst = out / f"{i:02d}-{name}.mp3"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(f), "-ac", "1", "-b:a", "128k", str(dst)], check=True)
        print("OK", dst)
    except Exception as e:
        print("FAIL", name, e)
