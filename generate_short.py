
import os
import json
import math
import base64
import subprocess
from pathlib import Path

from openai import OpenAI
from PIL import Image, ImageOps, ImageDraw

from generate_script import generate_script
from voice_engine import generate_voice
from animation_engine import render_scene


BASE = Path(__file__).resolve().parent
OUTPUT = BASE / "output"
BACKGROUNDS = OUTPUT / "backgrounds"
ANIMATIONS = OUTPUT / "animations"
MUSIC_DIR = BASE / "music"

for folder in (OUTPUT, BACKGROUNDS, ANIMATIONS):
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

TEST_MODE = os.getenv(
    "ANIMATION_TEST",
    "false"
).lower() == "true"

client = None


def get_client():

    global client

    if client is None:

        client = OpenAI(
            api_key=os.environ["OPENAI_API_KEY"],
            timeout=180.0,
            max_retries=2
        )

    return client


def run(*args):

    subprocess.run(
        list(map(str, args)),
        check=True,
        cwd=BASE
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

    return float(
        result.decode().strip()
    )


def background_prompt(scene, script):

    ground = float(
        scene.get("ground_y", 0.76)
    )

    characters = scene.get(
        "characters",
        []
    )

    layout = []

    for index, character in enumerate(
        characters,
        start=1
    ):

        x = round(
            float(character.get("x", 0.5)) * 100
        )

        y = round(
            float(
                character.get("ground_y", ground)
            ) * 100
        )

        layout.append(
            f"Character {index}: "
            f"horizontal position {x}%, "
            f"foot contact at {y}% "
            "of image height."
        )

    layout_text = "\n".join(layout)

    return f"""
Create an exceptional cinematic hand-drawn
2D illustrated background for an emotional
stick figure animated short film.

CHANNEL:
DarkPsychologyyy

STORY:
{script["topic"]}

CURRENT ENVIRONMENT:
{scene["background"]}

EMOTIONAL ATMOSPHERE:
{scene["emotion"]}

ADDITIONAL CONTEXT:
{scene["visual_prompt"]}

CHARACTER PLACEMENT GUIDE:
{layout_text}

These positions are composition guides only.

DO NOT draw the characters.

ABSOLUTE REQUIREMENTS:

Environment only.

No people.
No stick figures.
No human silhouettes.
No faces.
No human reflections.
No human shadows.
No text.
No letters.
No logos.
No watermarks.

GROUND AND PERSPECTIVE:

Create a continuous visible floor or ground
plane across the lower half of the image.

The animated characters will stand with
their feet approximately {ground * 100:.0f}%
down from the top of the image.

This location MUST be on a walkable floor.

Keep the foreground between 18% and 82%
of image width clear of furniture and obstacles.

The floor must extend below the foot contact
line toward the bottom of the image.

Do not place the foot contact line on a wall,
table, sofa, bed, staircase or floating platform.

Use simple frontal or gentle perspective.

Do not use overhead camera angles.
Do not use extreme low camera angles.
Do not use tilted horizons.

Furniture may appear in the background
or at the edges of the composition.

ART DIRECTION:

Premium hand-drawn cinematic 2D illustration.

Beautiful atmospheric lighting.

Soft illustrated textures.

Subtle environmental details.

Strong emotional atmosphere.

Warm amber and cream lighting for love,
comfort, safety and hope.

Muted blue and gray lighting for sadness,
isolation and emotional exhaustion.

Maintain readable contrast.

Keep the character area visually clean.

Do not make the foreground completely black.

Use visual storytelling through the environment.

The scene should feel like a frame from
a thoughtful animated short film.

Portrait vertical composition.

Keep important objects away from the edges.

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
        f"Generating V2 background {scene_id}"
    )

    response = get_client().images.generate(
        model=IMAGE_MODEL,
        prompt=background_prompt(
            scene,
            script
        ),
        size="1024x1536",
        quality=IMAGE_QUALITY,
        n=1
    )

    image_data = (
        response.data[0].b64_json
        if response.data
        else None
    )

    if not image_data:

        raise RuntimeError(
            f"No image returned for scene {scene_id}"
        )

    raw_path.write_bytes(
        base64.b64decode(image_data)
    )

    with Image.open(raw_path) as source:

        image = ImageOps.fit(
            source.convert("RGB"),
            (W, H),
            method=Image.Resampling.LANCZOS,
            centering=(0.5, 0.5)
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
        str(text)
        .replace("\\", "/")
        .replace("{", "(")
        .replace("}", ")")
        .replace("\n", " ")
    )


def generate_subtitles(
    voice_metadata,
    speed_factor=1.0
):

    subtitle_path = OUTPUT / "captions.ass"

    header = """
[Script Info]
Title: DarkPsychologyyy V2
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,DejaVu Sans,58,&H00FFFFFF,&H0000DFFF,&H00141414,&H00000000,-1,0,0,0,100,100,0,0,1,5,2,2,100,160,300,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""".strip()

    events = []

    for segment in voice_metadata["segments"]:

        words = segment["narration"].split()

        if not words:
            continue

        start = (
            float(segment["start"])
            / speed_factor
        )

        end = (
            float(segment["end"])
            / speed_factor
        )

        segment_duration = end - start

        if segment_duration <= 0:
            continue

        groups = [
            words[i:i + 3]
            for i in range(0, len(words), 3)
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

    print(
        "V2 subtitles generated"
    )

    return subtitle_path


def concatenate_scenes(scene_paths):

    if not scene_paths:

        raise RuntimeError(
            "No animated scenes available"
        )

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

    for extension in (
        ".mp3",
        ".wav",
        ".m4a"
    ):

        candidate = MUSIC_DIR / (
            mood + extension
        )

        if candidate.is_file():
            return candidate

    print(
        "No licensed music file found. "
        "Rendering with narration only."
    )

    return None


def prepare_narration(
    narration,
    narration_duration
):

    speed_factor = 1.0

    # Preserve the emotional voice.
    # Avoid aggressive speed changes.

    if narration_duration > 58:

        speed_factor = min(
            1.12,
            narration_duration / 56.0
        )

    if speed_factor <= 1.001:

        return narration, 1.0

    adjusted_path = (
        OUTPUT / "narration_adjusted.wav"
    )

    run(
        "ffmpeg",
        "-y",
        "-loglevel", "error",
        "-i", narration,
        "-af", f"atempo={speed_factor:.6f}",
        "-c:a", "pcm_s16le",
        "-ar", "48000",
        adjusted_path
    )

    actual_duration = duration(
        adjusted_path
    )

    if actual_duration <= 0:

        raise RuntimeError(
            "Adjusted narration is empty"
        )

    actual_factor = (
        narration_duration / actual_duration
    )

    print(
        f"Narration adjusted: "
        f"{narration_duration:.2f}s "
        f"to {actual_duration:.2f}s"
    )

    return adjusted_path, actual_factor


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
        "stop_duration=1,"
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

        volume = max(
            0.0,
            min(0.15, volume)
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

    if (
        not final_video.exists()
        or final_video.stat().st_size == 0
    ):

        raise RuntimeError(
            "Final video was not created"
        )

    return final_video


def create_metadata(script):

    hashtags = list(
        script.get("hashtags", [])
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


def create_test_background():

    path = (
        BACKGROUNDS / "animation_test.png"
    )

    image = Image.new(
        "RGB",
        (W, H),
        (190, 178, 160)
    )

    draw = ImageDraw.Draw(image)

    draw.rectangle(
        (0, 1100, W, H),
        fill=(133, 115, 98)
    )

    draw.line(
        (0, 1100, W, 1100),
        fill=(90, 75, 60),
        width=8
    )

    draw.rectangle(
        (110, 180, 420, 750),
        fill=(93, 120, 140),
        outline=(75, 65, 55),
        width=15
    )

    draw.line(
        (265, 180, 265, 750),
        fill=(75, 65, 55),
        width=10
    )

    draw.line(
        (110, 465, 420, 465),
        fill=(75, 65, 55),
        width=10
    )

    image.save(path)

    return path


def animation_test():

    print(
        "Running API-free animation test"
    )

    background = create_test_background()

    scenes = [
        {
            "id": 1,
            "ground_y": 0.76,
            "camera": "wide shot",
            "environment_motion": "none",
            "expression": "exhausted",
            "character_action": "walking",
            "characters": [
                {
                    "x": 0.45,
                    "ground_y": 0.76,
                    "scale": 1.6,
                    "expression": "exhausted",
                    "action": "walking",
                    "facing": 1
                }
            ]
        },
        {
            "id": 2,
            "ground_y": 0.76,
            "camera": "slow zoom in",
            "environment_motion": "none",
            "expression": "sad",
            "character_action": "crying",
            "characters": [
                {
                    "x": 0.5,
                    "ground_y": 0.76,
                    "scale": 1.6,
                    "expression": "sad",
                    "action": "crying",
                    "facing": 1
                }
            ]
        },
        {
            "id": 3,
            "ground_y": 0.76,
            "camera": "wide shot",
            "environment_motion": "none",
            "expression": "loving",
            "character_action": "hugging",
            "characters": [
                {
                    "x": 0.41,
                    "ground_y": 0.76,
                    "scale": 1.6,
                    "expression": "loving",
                    "action": "hugging",
                    "facing": 1
                },
                {
                    "x": 0.59,
                    "ground_y": 0.76,
                    "scale": 1.55,
                    "expression": "hopeful",
                    "action": "hugging",
                    "facing": -1
                }
            ]
        }
    ]

    paths = []

    for scene in scenes:

        path = ANIMATIONS / (
            f"test_{scene['id']:03d}.mp4"
        )

        render_scene(
            scene=scene,
            background_path=background,
            duration=3.3,
            output_path=path
        )

        paths.append(path)

    animation = concatenate_scenes(paths)

    test_video = OUTPUT / "short.mp4"

    run(
        "ffmpeg",
        "-y",
        "-loglevel", "error",
        "-i", animation,
        "-c:v", "copy",
        "-movflags", "+faststart",
        test_video
    )

    script = {
        "title": "Animation V2 Test - Do Not Publish",
        "topic": "Local animation quality test",
        "description": "Internal animation test.",
        "hashtags": [],
        "tags": [],
        "scenes": scenes
    }

    create_metadata(script)

    (OUTPUT / "script.json").write_text(
        json.dumps(script, indent=2),
        encoding="utf-8"
    )

    print(
        f"Test completed: {test_video}"
    )


def main():

    print("=" * 60)
    print("DarkPsychologyyy Production Engine V2")
    print("=" * 60)

    if TEST_MODE:

        if os.getenv("AUTO_PUBLISH", "").lower() == "true":

            raise RuntimeError(
                "Disable AUTO_PUBLISH before testing"
            )

        animation_test()
        return

    config = load_json(
        BASE / "channel_config.json"
    )

    print(
        f"Checking image model: {IMAGE_MODEL}"
    )

    get_client().models.retrieve(
        IMAGE_MODEL
    )

    # STEP 1: Generate original story.

    print(
        "STEP 1: V2 script generation"
    )

    script = generate_script()

    # STEP 2: Emotional Fish Audio narration.

    print(
        "STEP 2: Fish Audio narration"
    )

    voice_metadata = generate_voice()

    narration = BASE / (
        voice_metadata["audio_file"]
    )

    if not narration.is_file():

        raise RuntimeError(
            "Narration file not found"
        )

    narration_duration = duration(
        narration
    )

    if (
        not math.isfinite(narration_duration)
        or not 30 <= narration_duration <= 85
    ):

        raise RuntimeError(
            "Narration duration is outside "
            "the acceptable range: "
            f"{narration_duration:.2f}s"
        )

    narration, speed_factor = prepare_narration(
        narration,
        narration_duration
    )

    total_duration = duration(
        narration
    )

    segments = {
        int(segment["scene_id"]): segment
        for segment in voice_metadata["segments"]
    }

    for scene in script["scenes"]:

        scene_id = int(scene["id"])

        if scene_id not in segments:

            raise RuntimeError(
                f"Missing audio for scene {scene_id}"
            )

        segment = segments[scene_id]

        segment_duration = (
            float(segment["end"])
            - float(segment["start"])
        )

        if (
            not math.isfinite(segment_duration)
            or segment_duration <= 0
        ):

            raise RuntimeError(
                f"Invalid audio duration: {scene_id}"
            )

    scene_paths = []

    # STEP 3: Generate backgrounds and animation.

    print(
        "STEP 3: V2 grounded stickman animation"
    )

    cumulative_frames = 0
    cumulative_duration = 0.0

    for index, scene in enumerate(
        script["scenes"]
    ):

        scene_id = int(scene["id"])

        segment = segments[scene_id]

        if index + 1 < len(script["scenes"]):

            next_id = int(
                script["scenes"][index + 1]["id"]
            )

            target_end = (
                float(segments[next_id]["start"])
                / speed_factor
            )

        else:

            target_end = total_duration

        target_end = max(
            cumulative_duration + 1 / FPS,
            target_end
        )

        target_frames = max(
            cumulative_frames + 1,
            round(target_end * FPS)
        )

        scene_frames = (
            target_frames - cumulative_frames
        )

        scene_duration = (
            scene_frames / FPS
        )

        cumulative_frames = target_frames
        cumulative_duration = (
            cumulative_frames / FPS
        )

        print(
            f"Scene {scene_id}: "
            f"{scene_duration:.2f}s, "
            f"{len(scene.get('characters', []))} characters"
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

        scene_paths.append(
            scene_path
        )

    # STEP 4: Combine animated scenes.

    print(
        "STEP 4: Combining animation"
    )

    animation = concatenate_scenes(
        scene_paths
    )

    # STEP 5: Animated subtitles.

    print(
        "STEP 5: V2 subtitles"
    )

    subtitles = generate_subtitles(
        voice_metadata,
        speed_factor
    )

    # STEP 6: Final video rendering.

    print(
        "STEP 6: Final rendering"
    )

    final_video = render_final_video(
        animation=animation,
        narration=narration,
        subtitles=subtitles,
        script=script,
        config=config
    )

    # STEP 7: YouTube metadata.

    print(
        "STEP 7: YouTube metadata"
    )

    metadata = create_metadata(script)

    final_duration = duration(
        final_video
    )

    print("=" * 60)
    print("V2 VIDEO PRODUCTION COMPLETED")
    print(f"Title: {script['title']}")
    print(f"Topic: {script['topic']}")
    print(f"Scenes: {len(scene_paths)}")
    print(f"Duration: {final_duration:.2f}s")
    print(f"Video: {final_video}")
    print(f"Metadata: {metadata}")
    print("=" * 60)


if __name__ == "__main__":

    main()
