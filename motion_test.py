
import json
import shutil
import subprocess

from pathlib import Path

from motion_library import get_motion
from stickman_renderer import StickmanRenderer


BASE = Path(__file__).resolve().parent

OUTPUT = BASE / "output"
FRAMES = OUTPUT / "motion_frames"
CLIPS = OUTPUT / "motion_clips"

WIDTH = 1080
HEIGHT = 1920
FPS = 30

TEST_MOTIONS = [
    {
        "name": "walk_normal",
        "style": "short_hair",
        "emotion": "neutral"
    },
    {
        "name": "walk_variant_01",
        "style": "short_hair",
        "emotion": "exhausted"
    },
    {
        "name": "walk_variant_02",
        "style": "long_hair",
        "emotion": "worried"
    }
]


def run_command(command):

    print(" ".join(map(str, command)))

    subprocess.run(
        command,
        check=True
    )


def prepare_directories():

    OUTPUT.mkdir(
        parents=True,
        exist_ok=True
    )

    for directory in (FRAMES, CLIPS):

        if directory.exists():

            shutil.rmtree(directory)

        directory.mkdir(
            parents=True,
            exist_ok=True
        )


def validate_motion(motion):

    frames = motion.get("frames", [])

    if not frames:

        raise ValueError(
            "Motion has no frames"
        )

    required = [
        "root",
        "head",
        "thorax",
        "lhumerus",
        "rhumerus",
        "lradius",
        "rradius",
        "lfemur",
        "rfemur",
        "ltibia",
        "rtibia",
        "lfoot",
        "rfoot"
    ]

    for index, frame in enumerate(frames):

        missing = [
            name
            for name in required
            if name not in frame
        ]

        if missing:

            raise ValueError(
                f"Frame {index}: "
                f"missing joints {missing}"
            )

    return frames


def render_motion(config, renderer):

    name = config["name"]

    print("=" * 60)
    print(f"Rendering motion: {name}")
    print("=" * 60)

    motion = get_motion(name)

    if motion["fps"] != FPS:

        raise ValueError(
            f"Unexpected FPS: {motion['fps']}"
        )

    frames = validate_motion(motion)

    prepared = renderer.prepare_motion(
        frames,
        view="auto"
    )

    poses = prepared["frames"]

    character_height = prepared[
        "character_height"
    ]

    frame_directory = FRAMES / name

    frame_directory.mkdir(
        parents=True,
        exist_ok=True
    )

    for index, pose in enumerate(poses):

        image = renderer.render_frame(
            pose=pose,
            character_height=character_height,
            background=None,
            style=config["style"],
            emotion=config["emotion"],
            facing=1,
            frame_index=index
        )

        frame_path = (
            frame_directory
            / f"frame_{index:06d}.png"
        )

        image.save(
            frame_path,
            compress_level=1
        )

        if index % 30 == 0:

            print(
                f"Frame {index + 1}"
                f"/{len(poses)}"
            )

    clip_path = CLIPS / f"{name}.mp4"

    run_command([
        "ffmpeg",
        "-y",
        "-hide_banner",
        "-loglevel", "error",
        "-framerate", str(FPS),
        "-start_number", "0",
        "-i",
        str(
            frame_directory
            / "frame_%06d.png"
        ),
        "-c:v", "libx264",
        "-preset", "fast",
        "-crf", "18",
        "-pix_fmt", "yuv420p",
        "-movflags", "+faststart",
        str(clip_path)
    ])

    if not clip_path.exists():

        raise RuntimeError(
            f"Video not created: {name}"
        )

    shutil.rmtree(frame_directory)

    return {
        "name": name,
        "path": str(clip_path),
        "frames": len(poses),
        "duration": len(poses) / FPS,
        "character_height": character_height,
        "style": config["style"],
        "emotion": config["emotion"]
    }


def combine_clips(clips):

    concat_path = (
        OUTPUT / "motion_concat.txt"
    )

    lines = []

    for clip in clips:

        path = Path(
            clip["path"]
        ).resolve()

        lines.append(
            f"file '{path.as_posix()}'"
        )

    concat_path.write_text(
        "\n".join(lines),
        encoding="utf-8"
    )

    final_video = (
        OUTPUT / "motion_v5_test.mp4"
    )

    run_command([
        "ffmpeg",
        "-y",
        "-hide_banner",
        "-loglevel", "error",
        "-f", "concat",
        "-safe", "0",
        "-i", str(concat_path),
        "-c", "copy",
        "-movflags", "+faststart",
        str(final_video)
    ])

    return final_video


def inspect_video(video):

    result = subprocess.run(
        [
            "ffprobe",
            "-v", "error",
            "-show_format",
            "-show_streams",
            "-of", "json",
            str(video)
        ],
        capture_output=True,
        text=True,
        check=True
    )

    information = json.loads(
        result.stdout
    )

    video_stream = next(
        stream
        for stream in information["streams"]
        if stream["codec_type"] == "video"
    )

    if video_stream["width"] != WIDTH:

        raise ValueError(
            "Invalid video width"
        )

    if video_stream["height"] != HEIGHT:

        raise ValueError(
            "Invalid video height"
        )

    return information


def main():

    print("=" * 60)
    print("DarkPsychologyyy V5 Motion Test")
    print("Real Human Motion Capture")
    print("=" * 60)

    prepare_directories()

    renderer = StickmanRenderer(
        width=WIDTH,
        height=HEIGHT
    )

    clips = []

    for config in TEST_MOTIONS:

        clip = render_motion(
            config,
            renderer
        )

        clips.append(clip)

    final_video = combine_clips(clips)

    information = inspect_video(
        final_video
    )

    report = {
        "version": "5.0",
        "source": "CMU Motion Capture",
        "resolution": [
            WIDTH,
            HEIGHT
        ],
        "fps": FPS,
        "motion_count": len(clips),
        "total_duration": sum(
            clip["duration"]
            for clip in clips
        ),
        "motions": clips,
        "video_information": information
    }

    report_path = (
        OUTPUT / "motion_test_report.json"
    )

    report_path.write_text(
        json.dumps(
            report,
            indent=2
        ),
        encoding="utf-8"
    )

    print("=" * 60)
    print("V5 MOTION TEST COMPLETED")
    print(f"Video: {final_video}")
    print(f"Motions: {len(clips)}")
    print(
        f"Duration: "
        f"{report['total_duration']:.2f}s"
    )
    print("=" * 60)


if __name__ == "__main__":

    main()
