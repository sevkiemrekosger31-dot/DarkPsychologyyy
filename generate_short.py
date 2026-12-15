
import os
import json
import base64
import subprocess
from pathlib import Path

from openai import OpenAI
from PIL import Image, ImageOps

from generate_script import generate_script
from voice_engine import generate_voice
from animation_engine import render_scene


BASE = Path(__file__).resolve().parent
OUTPUT = BASE / "output"
BACKGROUNDS = OUTPUT / "backgrounds"
ANIMATIONS = OUTPUT / "animations"
MUSIC_DIR = BASE / "music"

for folder in [
    OUTPUT,
    BACKGROUNDS,
    ANIMATIONS
]:
    folder.mkdir(parents=True, exist_ok=True)


W = 1080
H = 1920
FPS = 30

IMAGE_MODEL = os.getenv(
    "IMAGE_MODEL",
    "gpt-image-2.6-flare"
)

IMAGE_QUALITY = os.getenv(
    "IMAGE_QUALITY",
    "medium"
)

client = OpenAI(
    api_key=os.environ["OPENAI_API_KEY"],
    timeout=180.0,
    max_retries=2
)


def run(*args):

    subprocess.run(
        list(map(str, args)),
        check=True
    )


def load_json(path):

    return json.loads(
        Path(path).read_text(
            encoding="utf-8"
        )
    )


def duration(path):

    result = subprocess.check_output([
        "ffprobe",
        "-v", "error",
        "-show_entries",
        "format=duration",
        "-of",
        "default=noprint_wrappers=1:nokey=1",
        str(path)
    ])

    return float(result.decode().strip())


def background_prompt(scene, script):

    return f"""
Create a beautiful cinematic 2D illustrated
background for an emotional stickman animation.

CHANNEL:
DarkPsychologyyy

STORY:
{script["topic"]}

CURRENT SCENE:
{scene["background"]}

EMOTION:
{scene["emotion"]}

CHARACTER ACTION FOR COMPOSITION:
{scene["character_action"]}

SCENE CONTEXT:
{scene["visual_prompt"]}

IMPORTANT:

Generate the environment ONLY.

Do not draw any people.
Do not draw any stick figures.
Do not draw human silhouettes.
Do not draw faces or human reflections.

The animated stickman characters will be
added separately by our animation engine.

ART DIRECTION:

Hand-drawn cinematic 2D illustration.
Beautiful atmospheric lighting.
Soft illustrated textures.
Warm cream and brown tones for comforting scenes.
Muted blue and gray tones for sad scenes.
Subtle shadows and emotional atmosphere.
Clear foreground and background separation.
Visually engaging storytelling composition.

Leave sufficient open space around the
central lower-middle area for animated
stickman characters.

Keep the perspective suitable for simple
2D character animation.

Portrait composition.
No text.
No subtitles.
No logos.
No watermarks.
No photorealism.
No 3D rendering.
"""


def generate_background(scene, script):

    scene_id = int(scene["id"])

    raw_path = BACKGROUNDS / (
        f"scene_{scene_id:03d}_raw.png"
    )

    final_path = BACKGROUNDS / (
        f"scene_{scene_id:03d}.png"
    )

    print(
        f"Generating background {scene_id}"
    )

    response = client.images.generate(
        model=IMAGE_MODEL,
        prompt=background_prompt(
            scene,
            script
        ),
        size="1024x1536",
        quality=IMAGE_QUALITY,
        n=1
    )

    image_data = response.data[0].b64_json if response.data else None

    if not image_data:

        raise RuntimeError(
            f"No image returned for scene {scene_id}"
        )

    raw_path.write_bytes(
        base64.b64decode(image_data)
    )

    image = Image.open(
        raw_path
    ).convert("RGB")

    image = ImageOps.fit(
        image,
        (W, H),
        method=Image.Resampling.LANCZOS
    )

    image.save(final_path)

    return final_path


def ass_time(seconds):

    centiseconds = max(
        0,
        round(seconds * 100)
    )

    hours, remainder = divmod(
        centiseconds,
        360000
    )

    minutes, remainder = divmod(
        remainder,
        6000
    )

    secs, cs = divmod(
        remainder,
        100
    )

    return (
        f"{hours}:{minutes:02d}:"
        f"{secs:02d}.{cs:02d}"
    )


def escape_ass(text):

    return (
        text
        .replace("\\", "/")
        .replace("{", "(")
        .replace("}", ")")
        .replace("\n", " ")
    )


def generate_subtitles(voice_metadata):

    subtitle_path = OUTPUT / "captions.ass"

    header = """
[Script Info]
Title: DarkPsychologyyy
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,DejaVu Sans,65,&H00FFFFFF,&H0000DFFF,&H00141414,&H00000000,-1,0,0,0,100,100,0,0,1,5,2,2,110,110,420,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""".strip()

    events = []

    for segment in voice_metadata["segments"]:

        words = segment["narration"].split()

        if not words:
            continue

        start = float(segment["start"])
        end = float(segment["end"])

        segment_duration = end - start

        groups = [
            words[i:i + 4]
            for i in range(0, len(words), 4)
        ]

        word_duration = (
            segment_duration / len(words)
        )

        cursor = start

        for group_index, group in enumerate(groups):

            group_duration = (
                len(group) * word_duration
            )

            group_end = min(
                end,
                cursor + group_duration
            )

            if group_index == len(groups) - 1:
                group_end = end

            if group_end <= cursor:
                continue

            for word_index in range(len(group)):

                word_start = (
                    cursor
                    + word_index * word_duration
                )

                word_end = min(
                    group_end,
                    word_start + word_duration
                )

                if word_end <= word_start:
                    continue

                caption_words = []

                for i, word in enumerate(group):

                    safe_word = escape_ass(word)

                    if i == word_index:

                        caption_words.append(
                            r"{\c&H0000DFFF&}"
                            + safe_word
                            + r"{\c&H00FFFFFF&}"
                        )

                    else:

                        caption_words.append(
                            safe_word
                        )

                caption = " ".join(
                    caption_words
                )

                events.append(
                    "Dialogue: 0,"
                    f"{ass_time(word_start)},"
                    f"{ass_time(word_end)},"
                    "Default,,0,0,0,,"
                    f"{caption}"
                )

            cursor = group_end

    subtitle_path.write_text(
        header + "\n" + "\n".join(events),
        encoding="utf-8"
    )

    print("Subtitles generated")

    return subtitle_path


def concatenate_scenes(scene_paths):

    concat_path = OUTPUT / "video_concat.txt"

    lines = []

    for path in scene_paths:

        absolute_path = Path(path).resolve()

        lines.append(
            f"file '{absolute_path.as_posix()}'"
        )

    concat_path.write_text(
        "\n".join(lines),
        encoding="utf-8"
    )

    result = OUTPUT / "animation.mp4"

    run(
        "ffmpeg",
        "-y",
        "-loglevel", "error",
        "-f", "concat",
        "-safe", "0",
        "-i", concat_path,
        "-c:v", "copy",
        result
    )

    return result


def select_music(script):

    mood = script.get(
        "music_mood",
        "emotional_piano"
    )

    for extension in [
        ".mp3",
        ".wav",
        ".m4a"
    ]:

        candidate = MUSIC_DIR / (
            mood + extension
        )

        if candidate.exists():
            return candidate

    print(
        "No licensed music file found. "
        "Rendering with narration only."
    )

    return None


def render_final_video(
    animation,
    narration,
    subtitles,
    script,
    config
):

    final_video = OUTPUT / "short.mp4"

    total_duration = duration(
        narration
    )

    music = select_music(script)

    subtitle_filter = (
        f"ass={subtitles.relative_to(BASE).as_posix()}"
    )

    video_filter = (
        "[0:v]"
        "tpad=stop_mode=clone:"
        f"stop_duration={total_duration},"
        f"{subtitle_filter}[v]"
    )

    command = [
        "ffmpeg",
        "-y",
        "-loglevel", "error",
        "-i", str(animation),
        "-i", str(narration)
    ]

    if music:

        volume = float(
            config.get("music", {}).get(
                "volume",
                0.08
            )
        )

        fade_start = max(
            0,
            total_duration - 2
        )

        command.extend([
            "-stream_loop", "-1",
            "-i", str(music)
        ])

        audio_filter = (
            f"[2:a]volume={volume},"
            f"atrim=duration={total_duration},"
            "afade=t=in:st=0:d=1,"
            f"afade=t=out:st={fade_start}:d=2"
            "[music];"
            "[1:a][music]"
            "amix=inputs=2:"
            "duration=first:"
            "normalize=0,"
            "alimiter=limit=0.95[a]"
        )

        command.extend([
            "-filter_complex",
            video_filter + ";" + audio_filter,
            "-map", "[v]",
            "-map", "[a]"
        ])

    else:

        command.extend([
            "-filter_complex",
            video_filter,
            "-map", "[v]",
            "-map", "1:a:0"
        ])

    command.extend([
        "-t", str(total_duration),
        "-c:v", "libx264",
        "-preset", "fast",
        "-crf", "18",
        "-pix_fmt", "yuv420p",
        "-r", str(FPS),
        "-c:a", "aac",
        "-b:a", "192k",
        "-ar", "48000",
        "-movflags", "+faststart",
        str(final_video)
    ])

    subprocess.run(
        command,
        check=True,
        cwd=BASE
    )

    return final_video


def create_metadata(script):

    hashtags = script.get(
        "hashtags",
        []
    )

    if "#Shorts" not in hashtags:
        hashtags.append("#Shorts")

    description = (
        script["description"].strip()
        + "\n\n"
        + " ".join(hashtags)
    )

    metadata = {
        "title": script["title"][:100],
        "description": description[:5000],
        "tags": script.get("tags", []),
        "categoryId": "27",
        "defaultLanguage": "en",
        "defaultAudioLanguage": "en",
        "privacyStatus": "private",
        "selfDeclaredMadeForKids": False
    }

    metadata_path = OUTPUT / "metadata.json"

    metadata_path.write_text(
        json.dumps(
            metadata,
            ensure_ascii=False,
            indent=2
        ),
        encoding="utf-8"
    )

    return metadata_path


def main():

    print("=" * 60)
    print("DarkPsychologyyy Production Engine")
    print("=" * 60)

    config = load_json(
        BASE / "channel_config.json"
    )

    print(f"Checking image model: {IMAGE_MODEL}")
    client.models.retrieve(IMAGE_MODEL)

    # STEP 1: Generate original script.
    print("STEP 1: Script generation")

    script = generate_script()

    # STEP 2: Generate emotional narration.
    print("STEP 2: Fish Audio narration")

    voice_metadata = generate_voice()

    narration_duration = float(
        voice_metadata["duration_seconds"]
    )

    if not 35 <= narration_duration <= 75:

        raise RuntimeError(
            "Narration duration is outside "
            f"the acceptable range: "
            f"{narration_duration:.2f}s"
        )

    segments = {
        int(segment["scene_id"]): segment
        for segment in voice_metadata["segments"]
    }

    scene_paths = []

    # STEP 3: Generate backgrounds and animation.
    print("STEP 3: Stickman animation")

    for scene in script["scenes"]:

        scene_id = int(scene["id"])

        segment = segments[scene_id]

        scene_duration = (
            float(segment["end"])
            - float(segment["start"])
        )

        background = generate_background(
            scene,
            script
        )

        scene_path = ANIMATIONS / (
            f"scene_{scene_id:03d}.mp4"
        )

        render_scene(
            scene=scene,
            background_path=background,
            duration=scene_duration,
            output_path=scene_path
        )

        scene_paths.append(scene_path)

    # STEP 4: Combine all animated scenes.
    print("STEP 4: Combining animation")

    animation = concatenate_scenes(
        scene_paths
    )

    # STEP 5: Generate animated captions.
    print("STEP 5: Subtitles")

    subtitles = generate_subtitles(
        voice_metadata
    )

    # STEP 6: Final video rendering.
    print("STEP 6: Final rendering")

    narration = BASE / (
        voice_metadata["audio_file"]
    )

    final_video = render_final_video(
        animation=animation,
        narration=narration,
        subtitles=subtitles,
        script=script,
        config=config
    )

    # STEP 7: YouTube metadata.
    print("STEP 7: YouTube metadata")

    metadata = create_metadata(script)

    final_duration = duration(final_video)

    print("=" * 60)
    print("VIDEO PRODUCTION COMPLETED")
    print(f"Title: {script['title']}")
    print(f"Topic: {script['topic']}")
    print(f"Scenes: {len(scene_paths)}")
    print(f"Duration: {final_duration:.2f}s")
    print(f"Video: {final_video}")
    print(f"Metadata: {metadata}")
    print("=" * 60)


if __name__ == "__main__":
    main()
