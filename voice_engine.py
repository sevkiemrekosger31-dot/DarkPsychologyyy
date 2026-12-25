import os
import json
import time
import subprocess
import wave
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

import requests


BASE = Path(__file__).resolve().parent
OUTPUT = BASE / "output"
VOICE_DIR = OUTPUT / "voice"

OUTPUT.mkdir(exist_ok=True)
VOICE_DIR.mkdir(exist_ok=True)

SCRIPT_FILE = OUTPUT / "script.json"

API_URL = "https://api.fish.audio/v1/tts"

MODEL = os.getenv(
    "FISH_MODEL",
    "s3-pro-free"
)

API_KEY = os.getenv("FISH_API_KEY", "")
VOICE_ID = os.getenv("FISH_VOICE_ID", "")


EMOTION_TAGS = {
    "neutral": "natural, conversational",
    "sad": "soft, sad, vulnerable",
    "crying": "tearful, trembling voice, holding back tears",
    "happy": "warm, genuinely happy, smiling",
    "exhausted": "tired, quiet, emotionally exhausted",
    "mysterious": "low voice, intimate, suspenseful",
    "loving": "gentle, affectionate, sincere",
    "worried": "concerned, hesitant, anxious",
    "hopeful": "comforting, hopeful, uplifting",
    "angry": "controlled anger, emotionally intense"
}


EMOTION_SPEED = {
    "neutral": 1.0,
    "sad": 0.94,
    "crying": 0.92,
    "happy": 1.04,
    "exhausted": 0.93,
    "mysterious": 0.95,
    "loving": 0.96,
    "worried": 1.0,
    "hopeful": 1.0,
    "angry": 1.02
}


def run(*args):

    subprocess.run(
        list(map(str, args)),
        check=True
    )


def audio_duration(path):

    result = subprocess.check_output([
        "ffprobe",
        "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        str(path)
    ])

    return float(result.decode().strip())


class FishUnavailable(RuntimeError):
    """An unavailable voice or service can use a complete local narration."""


def validate_settings():
    # Unknown model names can silently select paid synthesis. Fail closed.
    if MODEL != "s3-pro-free":
        raise RuntimeError("Only s3-pro-free is enabled for this channel")
    if not API_KEY or not VOICE_ID:
        raise RuntimeError("Missing Fish Audio credentials or narrator")


def prepare_text(scene):
    direction = EMOTION_TAGS.get(scene.get("emotion"), EMOTION_TAGS["neutral"])
    custom = scene.get("voice_direction", "").replace("[", "").replace("]", "")
    custom = " ".join(custom.split())[:180]
    if custom:
        direction += ", " + custom
    return f"[{direction}] {scene['narration'].strip()}"


def rejection(response):
    # Error messages may echo headers or unpublished text. Log fixed labels only.
    try:
        details = response.json()
    except ValueError:
        details = {}
    message = str(details.get("message", "") if isinstance(details, dict) else "").lower()
    code = response.headers.get("x-fish-error-code", "").lower()
    reason = message + " " + code
    if any(word in reason for word in ("moderation", "unsafe", "policy", "prohibited", "safety", "content_filter")):
        return "content-policy"
    if "reference not found" in reason or "reference_not_found" in reason:
        return "missing-reference"
    if any(word in reason for word in ("parse json", "invalid parameter", "unknown variant", "missing field")):
        return "request-format"
    return {401: "authentication", 402: "billing", 403: "permission", 404: "not-found",
            408: "timeout", 429: "rate-limit"}.get(response.status_code, "unavailable" if response.status_code >= 500 else "rejected")


def normalize(scene, source):
    scene_id = int(scene["id"])
    target = VOICE_DIR / f"scene_{scene_id:03d}.wav"
    pause = min(600, max(0, int(scene.get("pause_after_ms", 150)))) / 1000
    run("ffmpeg", "-nostdin", "-y", "-v", "error", "-xerror", "-i", source,
        "-af", f"loudnorm=I=-16:TP=-1.5:LRA=11,apad=pad_dur={pause}",
        "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le", target)
    with wave.open(str(target), "rb") as track:
        frames = track.getnframes()
        rate = track.getframerate()
        samples = np.frombuffer(track.readframes(frames), dtype="<i2")
    if frames < rate * (pause + .18) or samples.std() < 100:
        raise ValueError("Silent or truncated speech")
    return {"scene_id": scene_id, "emotion": scene.get("emotion", "neutral"),
            "narration": scene["narration"], "audio_file": str(target.relative_to(BASE)),
            "duration_seconds": frames / rate}


class FishTrack:
    def __init__(self):
        self.simple = False

    def scene(self, scene):
        scene_id = int(scene["id"])
        text = scene["narration"].strip()
        if not text:
            raise ValueError("Missing narration")
        headers = {"Authorization": f"Bearer {API_KEY}", "model": "s3-pro-free"}
        raw = VOICE_DIR / f"scene_{scene_id:03d}.mp3"
        for attempt in range(1, 4):
            payload = {"reference_id": VOICE_ID.strip(), "format": "mp3", "text": text}
            if not self.simple:
                payload.update(text=prepare_text(scene), mp3_bitrate=192, language="en",
                               prosody={"speed": EMOTION_SPEED.get(scene.get("emotion"), 1.0), "volume": 0})
            try:
                response = requests.post(API_URL, headers=headers, json=payload,
                                         timeout=(15, 90), allow_redirects=False)
            except requests.RequestException:
                reason = "transport"
            else:
                status = response.status_code
                if status == 200:
                    reason = "invalid-audio"
                    if len(response.content) >= 500 and "json" not in response.headers.get("Content-Type", ""):
                        raw.write_bytes(response.content)
                        try:
                            return normalize(scene, raw)
                        except (subprocess.CalledProcessError, ValueError):
                            pass
                else:
                    reason = rejection(response)
                    print(f"Fish scene {scene_id}: HTTP {status} ({reason})")
                    if reason == "content-policy" or status == 403:
                        raise RuntimeError("Fish denied the request. Review before publishing.")
                    if reason == "missing-reference":
                        raise FishUnavailable(reason)
                    if status in (400, 422) and not self.simple and attempt < 3:
                        # A single corrected request, same narrator and dialogue.
                        self.simple = True
                        print("Using plain narration on the free model")
                        continue
                    if status not in (408, 429) and not 500 <= status < 600:
                        raise FishUnavailable(reason)
            print(f"Fish scene {scene_id}: attempt {attempt} failed ({reason})")
            if attempt < 3:
                time.sleep(5 * attempt)
        raise FishUnavailable(reason)


def narrate(scenes):
    track = FishTrack()
    segments = []
    try:
        for scene in scenes:
            segment = track.scene(scene)
            segments.append(segment)
            print(f"Fish scene {segment['scene_id']} ready: {segment['duration_seconds']:.2f}s")
            time.sleep(1)
    except FishUnavailable as exc:
        # Never stitch two narrators together, even if Fish failed near the end.
        print(f"Fish unavailable ({exc}). Rendering the entire story locally.")
        from local_voice import synthesize
        lines = [(s["narration"], EMOTION_SPEED.get(s.get("emotion"), 1.0)) for s in scenes]
        with TemporaryDirectory() as folder:
            synthesize(lines, Path(folder))
            segments = [normalize(scene, Path(folder) / f"{i}.wav")
                        for i, scene in enumerate(scenes)]
        return "local", "kokoro-v1.0-am_michael", segments
    return "fish_audio", MODEL, segments


def combine_audio(segments):

    concat_file = VOICE_DIR / "concat.txt"

    lines = []

    for segment in segments:

        audio_path = (
            BASE / segment["audio_file"]
        ).resolve()

        lines.append(
            f"file '{audio_path.as_posix()}'"
        )

    concat_file.write_text(
        "\n".join(lines),
        encoding="utf-8"
    )

    final_audio = OUTPUT / "narration.wav"

    run(
        "ffmpeg",
        "-y",
        "-loglevel", "error",
        "-f", "concat",
        "-safe", "0",
        "-i", concat_file,
        "-c:a", "pcm_s16le",
        final_audio
    )

    return final_audio


def generate_voice():

    validate_settings()

    if not SCRIPT_FILE.exists():
        raise FileNotFoundError(
            "output/script.json not found. "
            "Run generate_script.py first."
        )

    script = json.loads(
        SCRIPT_FILE.read_text(
            encoding="utf-8"
        )
    )

    scenes = script["scenes"]


    print("=" * 50)
    print("DarkPsychologyyy Voice Engine")
    print(f"Model: {MODEL}")
    print(f"Scenes: {len(scenes)}")
    print("=" * 50)

    provider, model, segments = narrate(scenes)
    print(f"Narration complete: {provider} / {model} / {len(segments)} scenes")
    current_time = 0.0
    for segment in segments:
        segment["start"] = round(current_time, 3)
        current_time += segment["duration_seconds"]
        segment["end"] = round(current_time, 3)
        segment["duration_seconds"] = round(segment["duration_seconds"], 3)

    final_audio = combine_audio(
        segments
    )

    total_duration = audio_duration(
        final_audio
    )

    if abs(total_duration - current_time) > .002:
        raise RuntimeError("Narration and scene durations differ")

    metadata = {
        "provider": provider,
        "model": model,
        "audio_file": str(
            final_audio.relative_to(BASE)
        ),
        "duration_seconds": round(
            total_duration,
            3
        ),
        "segments": segments
    }

    metadata_file = (
        OUTPUT / "voice_metadata.json"
    )

    metadata_file.write_text(
        json.dumps(
            metadata,
            ensure_ascii=False,
            indent=2
        ),
        encoding="utf-8"
    )

    print("=" * 50)
    print("Voice generation completed")
    print(
        f"Total duration: "
        f"{total_duration:.2f}s"
    )
    print(f"Audio: {final_audio}")
    print(f"Metadata: {metadata_file}")

    if not 45 <= total_duration <= 60:
        print(
            "WARNING: Narration is outside "
            "the target duration of 45-60 seconds."
        )

    print("=" * 50)

    return metadata


if __name__ == "__main__":
    generate_voice()
