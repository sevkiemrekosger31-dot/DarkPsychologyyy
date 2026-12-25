"""Local CPU narration for a whole episode. No credentials or remote TTS."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import wave


RELEASE = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.1/"
FILES = {
    "kokoro-v1.0.onnx": "beb0d1848dee9a49da392cc3df26958d46cfa35d321edf434f52949153f0df3a",
    "voices-v1.0.bin": "bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d",
}


def synthesize(lines, folder):
    """Use a clean, disposable environment. Keep NumPy 2 out of the video pipeline."""
    env = {k: os.environ[k] for k in ("PATH", "LD_LIBRARY_PATH") if k in os.environ}
    env.update(HOME=str(folder), LANG="C.UTF-8", OMP_NUM_THREADS="2", OPENBLAS_NUM_THREADS="1")
    def execute(*args, data=None, timeout=180):
        subprocess.run(args, cwd=folder, check=True, timeout=timeout, env=env,
                       input=data, text=True)

    execute(sys.executable, "-I", "-m", "venv", "speech")
    python = folder / "speech/bin/python"
    execute(python, "-I", "-m", "pip", "--isolated", "install", "-q",
            "--no-cache-dir", "--only-binary=:all:", "kokoro-onnx==0.6.1")
    for name, expected in FILES.items():
        execute("curl", "--proto", "=https", "--proto-redir", "=https",
                "--fail", "--silent", "--show-error", "--location", "--retry", "2",
                "--max-time", "90", "--output", name, RELEASE + name, timeout=300)
        with (folder / name).open("rb") as f:
            if hashlib.file_digest(f, "sha256").hexdigest() != expected:
                raise RuntimeError("Local speech asset integrity check failed")
    execute(python, "-I", str(Path(__file__).resolve()), data=json.dumps(lines), timeout=240)


def speak():
    import numpy as np
    from kokoro_onnx import Kokoro

    model = Kokoro("kokoro-v1.0.onnx", "voices-v1.0.bin")
    for i, (text, speed) in enumerate(json.load(sys.stdin)):
        audio, rate = model.create(text, voice="am_michael", lang="en-us", speed=.94 * speed)
        if len(audio) < rate * .18 or not np.isfinite(audio).all() or audio.std() < .002:
            raise RuntimeError(f"Invalid local speech at scene {i + 1}")
        with wave.open(f"{i}.wav", "wb") as out:
            out.setparams((1, 2, int(rate), 0, "NONE", ""))
            out.writeframes((np.clip(audio, -1, 1) * 32767).astype("<i2").tobytes())


if __name__ == "__main__":
    speak()
