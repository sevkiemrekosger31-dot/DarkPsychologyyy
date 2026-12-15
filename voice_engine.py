
import os
import json
import time
import subprocess
from pathlib import Path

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


def validate_settings():

    if not API_KEY:
        raise RuntimeError(
            "Missing FISH_API_KEY"
        )

    if not VOICE_ID:
        raise RuntimeError(
            "Missing FISH_VOICE_ID"
        )

    allowed_models = {
        "s3-pro-free",
        "s3-pro",
        "drama-3"
    }

    if MODEL not in allowed_models:
        raise RuntimeError(
            f"Unsupported Fish Audio model: {MODEL}"
        )


def prepare_text(scene):

    narration = scene["narration"].strip()

    emotion = scene.get(
        "emotion",
        "neutral"
    )

    direction = EMOTION_TAGS.get(
        emotion,
        EMOTION_TAGS["neutral"]
    )

    custom_direction = scene.get(
        "voice_direction",
        ""
    ).strip()

    custom_direction = (
        custom_direction
        .replace("[", "")
        .replace("]", "")
        [:180]
    )

    if custom_direction:
        direction += f", {custom_direction}"

    return f"[{direction}] {narration}"


def generate_scene_voice(scene):

    scene_id = int(scene["id"])

    raw_file = VOICE_DIR / (
        f"scene_{scene_id:03d}.mp3"
    )

    final_file = VOICE_DIR / (
        f"scene_{scene_id:03d}.wav"
    )

    emotion = scene.get(
        "emotion",
        "neutral"
    )

    text = prepare_text(scene)

    speed = EMOTION_SPEED.get(
        emotion,
        1.0
    )

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
        "model": MODEL
    }

    payload = {
        "text": text,
        "reference_id": VOICE_ID,
        "format": "mp3",
        "mp3_bitrate": 192,
        "language": "en",
        "prosody": {
            "speed": speed,
            "volume": 0
        }
    }

    print(
        f"Scene {scene_id} | "
        f"Emotion: {emotion}"
    )

    last_error = None

    for attempt in range(1, 4):

        try:

            response = requests.post(
                API_URL,
                headers=headers,
                json=payload,
                timeout=(20, 180)
            )

            if response.status_code in {
                400, 401, 402, 403, 404, 422
            }:
                raise ValueError(
                    f"Fish Audio rejected request: "
                    f"{response.status_code}"
                )

            response.raise_for_status()

            if len(response.content) < 500:
                raise RuntimeError(
                    "Empty or invalid audio"
                )

            raw_file.write_bytes(
                response.content
            )

            pause_ms = int(
                scene.get("pause_after_ms", 150)
            )

            pause_ms = max(
                0,
                min(pause_ms, 600)
            )

            pause_seconds = pause_ms / 1000

            run(
                "ffmpeg",
                "-y",
                "-loglevel", "error",
                "-i", raw_file,
                "-af",
                (
                    "loudnorm=I=-16:TP=-1.5:LRA=11,"
                    f"apad=pad_dur={pause_seconds}"
                ),
                "-ar", "48000",
                "-ac", "1",
                "-c:a", "pcm_s16le",
                final_file
            )

            duration = audio_duration(
                final_file
            )

            if duration <= 0:
                raise RuntimeError(
                    "Invalid audio duration"
                )

            print(
                f"Scene {scene_id} completed: "
                f"{duration:.2f}s"
            )

            return {
                "scene_id": scene_id,
                "emotion": emotion,
                "narration": scene["narration"],
                "audio_file": str(
                    final_file.relative_to(BASE)
                ),
                "duration_seconds": round(
                    duration,
                    3
                )
            }

        except ValueError:
            raise

        except Exception as error:

            last_error = error

            print(
                f"Scene {scene_id}: "
                f"attempt {attempt} failed"
            )

            if attempt < 3:
                time.sleep(5 * attempt)

    raise RuntimeError(
        f"Voice generation failed for "
        f"scene {scene_id}: {last_error}"
    )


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

    segments = []
    current_time = 0.0

    print("=" * 50)
    print("DarkPsychologyyy Voice Engine")
    print(f"Model: {MODEL}")
    print(f"Scenes: {len(scenes)}")
    print("=" * 50)

    for scene in scenes:

        segment = generate_scene_voice(
            scene
        )

        segment["start"] = round(
            current_time,
            3
        )

        current_time += segment[
            "duration_seconds"
        ]

        segment["end"] = round(
            current_time,
            3
        )

        segments.append(segment)

        time.sleep(1)

    final_audio = combine_audio(
        segments
    )

    total_duration = audio_duration(
        final_audio
    )

    metadata = {
        "provider": "fish_audio",
        "model": MODEL,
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
