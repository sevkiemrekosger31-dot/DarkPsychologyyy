
import os
import json
import math
import base64
import hashlib
import subprocess

from pathlib import Path

from openai import OpenAI
from PIL import Image, ImageOps, ImageDraw

from generate_script import generate_script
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


def build_location_map(script):

    locations = {}

    for scene in script["scenes"]:

        location_id = scene["location_id"]
        location = locations.setdefault(location_id, {
            "background": scene["background"],
            "props": set(),
            "times": set(),
            "scene_ids": [],
        })
        location["props"].update(scene.get("procedural_props", []))
        location["times"].add(scene.get("time_of_day", "day"))
        location["scene_ids"].append(scene["id"])

    return locations


def background_prompt(location_id, location, script):
    props = ", ".join(sorted(location["props"])) or "none"
    lighting = (
        "Use soft neutral light, no visible sun, moon or strong directional "
        "shadows. The same set will be color graded locally for different times."
        if len(location["times"]) > 1
        else "Use natural " + next(iter(location["times"])) + " lighting."
    )

    return f"""
Create a premium cinematic hand-drawn
2D illustrated environment for an emotional
stick figure animated short film.

STORY CONTEXT:
{script["topic"]}

PHYSICAL LOCATION:
{location_id}
{location["background"]}

{lighting}
Create one full, stable establishing view suitable for all shots in this
location. Keep distinctive architectural details in the visible middle
distance. The animation engine handles reframing and character movement.

ABSOLUTE REQUIREMENTS:

Draw the environment ONLY.

No humans.
No stick figures.
No human silhouettes.
No human faces.
No human reflections.
No human shadows.
No text.
No subtitles.
No letters.
No logos.
No watermarks.

All characters are drawn separately
by a procedural 2D animation engine.

PROCEDURAL INTERACTIVE OBJECTS:

{props}

These objects are drawn separately
by the animation engine when required.

Do not draw duplicate versions of these
objects in the foreground.

If a chair is listed, leave clear floor
space for the procedural chair.

If a desk is listed, leave clear floor
space for the procedural desk.

If a door is listed, leave an empty
unobstructed wall and floor area.

If a phone is listed, do not draw a phone.

GROUND AND PERSPECTIVE:

Create a clearly visible continuous
horizontal floor or ground plane.

Keep the full band from 70% to 82% down from the top walkable
for characters entering, interacting or crossing the shot.

The floor must extend continuously
toward the bottom of the image.

Keep the central foreground unobstructed.

Avoid furniture between 12% and 88%
of the image width in the foreground.

Use frontal or gentle perspective.

No overhead angles.
No extreme low angles.
No tilted horizons.
No steep slopes.
No stairs.
No floating platforms.

The animation engine performs its own
camera zoom, tracking and close-ups.

Even for emotional close-up scenes,
generate a complete environment with
a usable floor plane.

ART DIRECTION:

Premium cinematic 2D illustration.

Deeply layered painted backgrounds in the tradition of hand-painted animated drama.
Clear depth from the floor to objects near the far wall to the world outside.
Design the architecture for an intimate close shot as well as a wide view.
Rich materials, indirect bounce lighting, fine texture and saturated accents.
Warm practical lights against deep peacock shadows. Surround a clear central
acting area with beautifully crafted detail near the edges. Strong depth.

Atmospheric lighting.

Soft environmental shadows.

Emotional visual storytelling.

Use warm amber and cream colors
for comforting environments.

Use muted blue and gray colors
for emotionally difficult environments.

Use visual contrast to support
the emotional development of the story.

Avoid excessively dark foregrounds.

Keep dark stick figure outlines readable.

Include meaningful environmental details
without overcrowding the scene.

Make each scene visually engaging.

Portrait vertical composition.

The final video uses a 9:16 crop.

Keep important details away from
the outer left and right edges.

No photorealism.
No 3D rendering.
"""


def generate_background(location_id, location, script):
    prompt = background_prompt(location_id, location, script)
    cache_key = hashlib.sha256(
        (prompt + IMAGE_MODEL + IMAGE_QUALITY + "1024x1536").encode("utf-8")
    ).hexdigest()[:20]
    final_path = BACKGROUNDS / f"location_{cache_key}.png"

    if final_path.is_file():

        try:

            with Image.open(final_path) as image:
                image.verify()

            print(f"Cached background: {location_id}")
            return final_path

        except (OSError, SyntaxError):
            final_path.unlink(missing_ok=True)

    print(f"Generating background: {location_id} for scenes {location['scene_ids']}")
    response = get_client().images.generate(
        model=IMAGE_MODEL,
        prompt=prompt,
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
            f"No image returned for location {location_id}"
        )

    raw_path = BACKGROUNDS / (
        f"raw_{cache_key}.png"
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

    raw_path.unlink(missing_ok=True)

    print(
        f"Unique background saved: {final_path.name}"
    )

    return final_path


def prepare_backgrounds(script, locations):
    # Allocate once per location, including non-consecutive returns.
    paths = {}
    for key, location in locations.items():
        paths[key] = generate_background(key, location, script)
        if not paths[key].is_file():
            raise RuntimeError(f"Missing background for {key}")
    scene_paths = {
        scene["id"]: paths[scene["location_id"]] for scene in script["scenes"]
    }
    if len(scene_paths) != len(script["scenes"]):
        raise RuntimeError("Duplicate scene ID")
    return scene_paths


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
Title: DarkPsychologyyy V5.3
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,DejaVu Sans,58,&H00FFFFFF,&H0000DFFF,&H00141414,&H00000000,-1,0,0,0,100,100,0,0,1,5,2,2,100,170,330,1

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

        word_duration = (
            segment_duration / len(words)
        )

        groups = [
            words[i:i + 3]
            for i in range(0, len(words), 3)
        ]

        cursor = start

        for group_index, group in enumerate(groups):

            group_end = min(
                end,
                cursor + len(group) * word_duration
            )

            if group_index == len(groups) - 1:
                group_end = end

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

                caption = " ".join(caption_words)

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

    print("V5.3 subtitles generated")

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
        "No licensed music found. "
        "Rendering with narration only."
    )

    return None


def prepare_narration(
    narration,
    narration_duration
):

    speed_factor = 1.0

    if narration_duration > 58:

        # Preserve emotional delivery for ordinary clips; use a modest
        # additional adjustment only when needed for the workflow limit.
        speed_factor = max(
            min(1.12, narration_duration / 56.0),
            min(1.35, narration_duration / 85.0)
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

    total_duration = duration(narration)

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

    path = BACKGROUNDS / "v3_test.png"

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


def test_character(
    x,
    action,
    expression,
    style,
    facing=1,
    end_expression=None
):

    return {
        "x": x,
        "ground_y": 0.76,
        "scale": 1.60,
        "expression": expression,
        "end_expression": (
            end_expression or expression
        ),
        "action": action,
        "facing": facing,
        "style": style
    }


def animation_test():

    print(
        "Running API-free V5.3 animation test"
    )

    background = create_test_background()

    scenes = [
        {
            "id": 1,
            "ground_y": 0.76,
            "camera": "wide shot",
            "environment_motion": "none",
            "characters": [
                test_character(
                    0.35,
                    "working",
                    "exhausted",
                    "short_hair"
                )
            ]
        },
        {
            "id": 2,
            "ground_y": 0.76,
            "camera": "face close up",
            "focus_character": 0,
            "environment_motion": "none",
            "characters": [
                test_character(
                    0.50,
                    "phone",
                    "worried",
                    "long_hair"
                )
            ]
        },
        {
            "id": 3,
            "ground_y": 0.76,
            "camera": "wide shot",
            "environment_motion": "none",
            "characters": [
                test_character(
                    0.35,
                    "door",
                    "exhausted",
                    "short_hair",
                    end_expression="happy"
                )
            ]
        },
        {
            "id": 4,
            "ground_y": 0.76,
            "camera": "horizontal tracking",
            "environment_motion": "none",
            "characters": [
                test_character(
                    0.32,
                    "walking",
                    "happy",
                    "short_hair"
                ),
                test_character(
                    0.62,
                    "walking",
                    "loving",
                    "long_hair"
                )
            ]
        },
        {
            "id": 5,
            "ground_y": 0.76,
            "camera": "wide shot",
            "environment_motion": "none",
            "characters": [
                test_character(
                    0.41,
                    "hugging",
                    "loving",
                    "short_hair",
                    1
                ),
                test_character(
                    0.59,
                    "hugging",
                    "hopeful",
                    "long_hair",
                    -1
                )
            ]
        }
    ]

    paths = []

    for scene in scenes:

        path = ANIMATIONS / (
            f"v3_test_{scene['id']:03d}.mp4"
        )

        render_scene(
            scene=scene,
            background_path=background,
            duration=3.0,
            output_path=path
        )

        paths.append(path)

    animation = concatenate_scenes(paths)

    test_video = OUTPUT / "animation_test.mp4"

    run(
        "ffmpeg",
        "-y",
        "-loglevel", "error",
        "-i", animation,
        "-c:v", "copy",
        "-movflags", "+faststart",
        test_video
    )

    print(
        f"V5.3 test completed: {test_video}"
    )


def validate_audio_segments(
    script,
    voice_metadata
):

    segments = {}

    previous_start = -1.0

    for segment in voice_metadata["segments"]:

        scene_id = int(segment["scene_id"])

        start = float(segment["start"])
        end = float(segment["end"])

        if (
            not math.isfinite(start)
            or not math.isfinite(end)
            or start < 0
            or end <= start
            or start < previous_start
        ):

            raise RuntimeError(
                f"Invalid audio timing: {scene_id}"
            )

        if scene_id in segments:

            raise RuntimeError(
                f"Duplicate audio segment: {scene_id}"
            )

        segments[scene_id] = segment

        previous_start = start

    for scene in script["scenes"]:

        scene_id = int(scene["id"])

        if scene_id not in segments:

            raise RuntimeError(
                f"Missing audio for scene {scene_id}"
            )

    return segments


def main():

    print("=" * 60)
    print("DarkPsychologyyy Production Engine V5.3")
    print("=" * 60)

    # Prepare local CMU motion files before any paid API calls.
    from motion_library import get_motion
    run("python", BASE / "download_motions.py")
    for name in ("walk_normal", "walk_variant_01", "walk_variant_02"):
        motion = get_motion(name)
        if motion.get("fps") != FPS or not motion.get("frames"):
            raise RuntimeError(f"Invalid motion cache: {name}")
    print("V5.3 local motion cache ready")

    if TEST_MODE:

        if os.getenv(
            "AUTO_PUBLISH", ""
        ).lower() == "true":

            raise RuntimeError(
                "Disable AUTO_PUBLISH before testing"
            )

        animation_test()
        return

    from voice_engine import generate_voice

    config = load_json(
        BASE / "channel_config.json"
    )

    print(
        f"Checking image model: {IMAGE_MODEL}"
    )

    get_client().models.retrieve(
        IMAGE_MODEL
    )

    # STEP 1: Generate story and cast.

    print(
        "STEP 1: V5.3 script generation"
    )

    script = generate_script()

    scenes = script["scenes"]

    if not 15 <= len(scenes) <= 18:

        raise RuntimeError(
            f"Invalid scene count: {len(scenes)}"
        )

    locations = build_location_map(script)

    print(
        f"Scenes: {len(scenes)}"
    )

    print(
        f"Unique locations: {len(locations)}"
    )

    print(
        f"Required unique backgrounds: {len(locations)}"
    )

    # STEP 2: Generate emotional narration.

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

    narration_duration = duration(narration)

    if (
        not math.isfinite(narration_duration)
        or narration_duration <= 0
    ):

        raise RuntimeError(
            "Narration duration outside "
            "acceptable range: "
            f"{narration_duration:.2f}s"
        )

    narration, speed_factor = prepare_narration(
        narration,
        narration_duration
    )

    total_duration = duration(narration)

    if not 25 <= total_duration <= 89:
        raise RuntimeError(
            f"Adjusted narration is {total_duration:.2f}s; "
            "outside the workflow video duration range. "
            "A shorter or longer script is required; audio was not cut."
        )

    segments = validate_audio_segments(
        script,
        voice_metadata
    )

    # STEP 3: Keep the complete scene sequence, sharing physical sets.
    print("STEP 3: Location backgrounds")
    scene_backgrounds = prepare_backgrounds(script, locations)
    unique_backgrounds = set(scene_backgrounds.values())
    print(f"Backgrounds ready: {len(unique_backgrounds)} for {len(scenes)} scenes")

    # STEP 4: Animate characters and props.

    print(
        "STEP 4: V5.3 character animation"
    )

    scene_paths = []

    cumulative_frames = 0

    for index, scene in enumerate(scenes):

        scene_id = int(scene["id"])

        if index + 1 < len(scenes):

            next_id = int(
                scenes[index + 1]["id"]
            )

            target_end = (
                float(
                    segments[next_id]["start"]
                )
                / speed_factor
            )

        else:

            target_end = total_duration

        target_frames = max(
            cumulative_frames + 1,
            round(target_end * FPS)
        )

        scene_frames = (
            target_frames - cumulative_frames
        )

        scene_duration = scene_frames / FPS

        cumulative_frames = target_frames

        background = scene_backgrounds[scene_id]

        scene_path = ANIMATIONS / (
            f"scene_{scene_id:03d}.mp4"
        )

        print(
            f"Scene {scene_id}: "
            f"{scene_duration:.2f}s | "
            f"Location: {scene['location_id']} | "
            f"Props: {scene.get('procedural_props', [])}"
        )

        # Only grade a set locally if the story visits it at different times.
        render_scene(
            scene=scene,
            background_path=background,
            grade_time=len(locations[scene["location_id"]]["times"]) > 1,
            duration=scene_duration,
            output_path=scene_path
        )

        scene_paths.append(scene_path)

    # STEP 5: Combine scenes.

    print(
        "STEP 5: Combining animation"
    )

    animation = concatenate_scenes(
        scene_paths
    )

    # STEP 6: Generate subtitles.

    print(
        "STEP 6: Animated subtitles"
    )

    subtitles = generate_subtitles(
        voice_metadata,
        speed_factor
    )

    # STEP 7: Render final video.

    print(
        "STEP 7: Final video rendering"
    )

    final_video = render_final_video(
        animation=animation,
        narration=narration,
        subtitles=subtitles,
        script=script,
        config=config
    )

    # STEP 8: Create YouTube metadata.

    print(
        "STEP 8: YouTube metadata"
    )

    metadata = create_metadata(script)

    final_duration = duration(final_video)

    production_report = {
        "version": "5.3",
        "title": script["title"],
        "topic": script["topic"],
        "scenes": len(scene_paths),
        "locations": len(locations),
        "background_reuses": len(scenes) - len(unique_backgrounds),
        "location_scenes": {key: loc["scene_ids"] for key, loc in locations.items()},
        "unique_backgrounds": len(
            unique_backgrounds
        ),
        "duration_seconds": round(
            final_duration,
            2
        ),
        "voice_speed_factor": round(
            speed_factor,
            4
        ),
        "image_model": IMAGE_MODEL,
        "image_quality": IMAGE_QUALITY
    }

    (OUTPUT / "production_report.json").write_text(
        json.dumps(
            production_report,
            indent=2
        ),
        encoding="utf-8"
    )

    print("=" * 60)
    print("V5.3 VIDEO PRODUCTION COMPLETED")
    print(f"Title: {script['title']}")
    print(f"Topic: {script['topic']}")
    print(f"Scenes: {len(scene_paths)}")
    print(f"Unique locations: {len(locations)}")
    print(
        f"Unique backgrounds: "
        f"{len(unique_backgrounds)}"
    )
    print(f"Duration: {final_duration:.2f}s")
    print(f"Video: {final_video}")
    print(f"Metadata: {metadata}")
    print("=" * 60)


if __name__ == "__main__":

    main()
