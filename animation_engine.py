
import math
import random
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageOps


W = 1080
H = 1920
FPS = 30

INK = (34, 30, 28)
HEAD = (250, 239, 218)

BASE = Path(__file__).resolve().parent
OUTPUT = BASE / "output"
ANIMATION_DIR = OUTPUT / "animations"

ANIMATION_DIR.mkdir(parents=True, exist_ok=True)


def run(*args):
    subprocess.run(
        list(map(str, args)),
        check=True
    )


def wave(t, speed=1.0):
    return math.sin(t * math.pi * 2 * speed)


def camera_motion(image, t, duration, camera):

    progress = min(1.0, t / max(duration, 0.1))
    smooth = progress * progress * (3 - 2 * progress)

    camera = camera.lower()

    zoom = 1.05
    dx = 0
    dy = 0

    if "zoom out" in camera:
        zoom = 1.12 - 0.07 * smooth

    elif "zoom in" in camera or "close" in camera:
        zoom = 1.03 + 0.09 * smooth

    elif "horizontal" in camera or "tracking" in camera:
        zoom = 1.12
        dx = int((smooth - 0.5) * 85)

    elif "vertical" in camera:
        zoom = 1.10
        dy = int((smooth - 0.5) * 100)

    else:
        zoom = 1.04 + 0.04 * smooth

    nw = int(W * zoom)
    nh = int(H * zoom)

    resized = image.resize(
        (nw, nh),
        Image.Resampling.BICUBIC
    )

    left = max(0, min(nw - W, (nw - W) // 2 + dx))
    top = max(0, min(nh - H, (nh - H) // 2 + dy))

    return resized.crop(
        (left, top, left + W, top + H)
    )


def draw_stickman(
    draw,
    x,
    y,
    scale,
    t,
    expression="neutral",
    action="standing",
    phase=0.0
):

    expression = expression.lower()
    action = action.lower()

    walking = any(
        word in action
        for word in ["walk", "run"]
    )

    sitting = any(
        word in action
        for word in ["sit", "desk", "working"]
    )

    hugging = "hug" in action
    crying = "cry" in action or "cry" in expression
    sad = expression in {
        "sad", "crying", "exhausted", "lonely"
    }

    stride = wave(t + phase, 1.6) if walking else 0

    breathing = wave(t + phase, 0.35) * 4
    body_bob = abs(stride) * 12 if walking else breathing

    def point(px, py):
        return (
            int(x + px * scale),
            int(y + (py + body_bob) * scale)
        )

    width = max(3, int(10 * scale))

    def line(points):
        draw.line(
            [point(px, py) for px, py in points],
            fill=INK,
            width=width,
            joint="curve"
        )

    def ellipse(box, fill, outline=None, stroke=1):
        p1 = point(box[0], box[1])
        p2 = point(box[2], box[3])

        draw.ellipse(
            (*p1, *p2),
            fill=fill,
            outline=outline,
            width=max(1, int(stroke * scale))
        )

    head_y = 10 if sad else 0

    if "lower" in action:
        head_y += 12 * min(1, t)

    shoulder = 80
    hip = 205

    # Thin stick figure torso.
    line([
        (0, shoulder),
        (0, hip)
    ])

    # Animated legs.
    if sitting:

        line([
            (0, hip),
            (65, hip + 10),
            (70, hip + 100)
        ])

        line([
            (0, hip),
            (-55, hip + 15),
            (-45, hip + 100)
        ])

    else:

        line([
            (0, hip),
            (-35 + stride * 38, 275),
            (-45 + stride * 65, 355)
        ])

        line([
            (0, hip),
            (35 - stride * 38, 275),
            (45 - stride * 65, 355)
        ])

    # Animated arms.
    gesture = wave(t + phase, 0.7) * 9

    if hugging:

        line([
            (0, shoulder),
            (55, 110),
            (105, 85)
        ])

        line([
            (0, shoulder),
            (45, 145),
            (105, 125)
        ])

    elif crying or "wip" in action:

        line([
            (0, shoulder),
            (-55, 130),
            (-20, 20)
        ])

        line([
            (0, shoulder),
            (45, 145),
            (35, 190)
        ])

    elif sitting:

        line([
            (0, shoulder),
            (-50, 140),
            (-15, 175 + gesture)
        ])

        line([
            (0, shoulder),
            (50, 140),
            (85, 175 - gesture)
        ])

    else:

        line([
            (0, shoulder),
            (-45 + stride * 25, 135),
            (-55 + stride * 40, 195 + gesture)
        ])

        line([
            (0, shoulder),
            (45 - stride * 25, 135),
            (55 - stride * 40, 195 - gesture)
        ])

    # Round cream-colored head.
    ellipse(
        (-65, -65 + head_y, 65, 65 + head_y),
        HEAD,
        INK,
        7
    )

    # Natural blinking.
    blink = ((t + phase) % 3.8) < 0.12

    if blink:

        line([
            (-29, -9 + head_y),
            (-13, -9 + head_y)
        ])

        line([
            (13, -9 + head_y),
            (29, -9 + head_y)
        ])

    else:

        ellipse(
            (-27, -17 + head_y, -15, 0 + head_y),
            INK
        )

        ellipse(
            (15, -17 + head_y, 27, 0 + head_y),
            INK
        )

    # Eyebrows.
    if sad or crying:

        line([
            (-34, -25 + head_y),
            (-13, -34 + head_y)
        ])

        line([
            (13, -34 + head_y),
            (34, -25 + head_y)
        ])

    elif expression == "angry":

        line([
            (-34, -34 + head_y),
            (-13, -25 + head_y)
        ])

        line([
            (13, -25 + head_y),
            (34, -34 + head_y)
        ])

    # Emotional mouth expressions.
    mouth_box = (
        *point(-24, 8 + head_y),
        *point(24, 39 + head_y)
    )

    if expression in {
        "happy", "loving", "hopeful", "relieved"
    }:

        draw.arc(
            mouth_box,
            0,
            180,
            fill=INK,
            width=max(2, int(5 * scale))
        )

    elif sad or crying:

        draw.arc(
            mouth_box,
            180,
            360,
            fill=INK,
            width=max(2, int(5 * scale))
        )

    else:

        line([
            (-15, 27 + head_y),
            (15, 27 + head_y)
        ])

    # Animated tears.
    if crying:

        for side in [-1, 1]:

            tear_y = 5 + ((t * 35) % 45)

            ellipse(
                (
                    side * 22 - 4,
                    tear_y + head_y,
                    side * 22 + 4,
                    tear_y + head_y + 12
                ),
                (110, 170, 210)
            )


def environment_layer(frame, t, motion):

    motion = motion.lower()

    overlay = Image.new(
        "RGBA",
        frame.size,
        (0, 0, 0, 0)
    )

    draw = ImageDraw.Draw(overlay)

    if "rain" in motion:

        rng = random.Random(42)

        for _ in range(90):

            x = rng.randrange(W)
            start_y = rng.randrange(H)

            y = int((start_y + t * 650) % H)

            draw.line(
                (x, y, x - 12, y + 35),
                fill=(180, 210, 235, 65),
                width=2
            )

    elif any(
        word in motion
        for word in ["particle", "dust", "light"]
    ):

        rng = random.Random(27)

        for _ in range(25):

            x = rng.randrange(W)
            start_y = rng.randrange(H)

            y = int((start_y - t * 18) % H)

            opacity = int(
                25 + 20 * abs(wave(t + x, 0.3))
            )

            draw.ellipse(
                (x, y, x + 5, y + 5),
                fill=(255, 218, 160, opacity)
            )

    return Image.alpha_composite(
        frame.convert("RGBA"),
        overlay
    ).convert("RGB")


def render_scene(
    scene,
    background_path,
    duration,
    output_path=None
):

    scene_id = int(scene["id"])

    if output_path is None:

        output_path = ANIMATION_DIR / (
            f"scene_{scene_id:03d}.mp4"
        )

    output_path = Path(output_path)
    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    background = Image.open(
        background_path
    ).convert("RGB")

    background = ImageOps.fit(
        background,
        (W, H),
        method=Image.Resampling.LANCZOS
    )

    expression = scene.get(
        "expression",
        "neutral"
    )

    action = scene.get(
        "character_action",
        "standing"
    )

    camera = scene.get(
        "camera",
        "slow zoom in"
    )

    motion = scene.get(
        "environment_motion",
        ""
    )

    # Optional scene layout supplied by the renderer.
    characters = scene.get("characters")

    if not characters:

        characters = [{
            "x": 0.50,
            "y": 0.43,
            "scale": 1.65,
            "expression": expression,
            "action": action
        }]

        if "hug" in action.lower():

            characters[0]["x"] = 0.40

            characters.append({
                "x": 0.60,
                "y": 0.43,
                "scale": 1.55,
                "expression": "loving",
                "action": "hugging"
            })

    frame_count = max(
        1,
        round(duration * FPS)
    )

    command = [
        "ffmpeg",
        "-y",
        "-loglevel", "error",
        "-f", "rawvideo",
        "-pix_fmt", "rgb24",
        "-s", f"{W}x{H}",
        "-r", str(FPS),
        "-i", "-",
        "-an",
        "-c:v", "libx264",
        "-preset", "fast",
        "-crf", "19",
        "-pix_fmt", "yuv420p",
        str(output_path)
    ]

    process = subprocess.Popen(
        command,
        stdin=subprocess.PIPE
    )

    print(
        f"Animating scene {scene_id}: "
        f"{duration:.2f}s"
    )

    try:

        for index in range(frame_count):

            t = index / FPS

            frame = background.copy()

            draw = ImageDraw.Draw(frame)

            for char_index, character in enumerate(
                characters
            ):

                x = W * character.get("x", 0.5)
                y = H * character.get("y", 0.43)

                scale = character.get(
                    "scale",
                    1.65
                )

                char_action = character.get(
                    "action",
                    action
                )

                if "walk" in char_action.lower():

                    progress = index / max(
                        1,
                        frame_count - 1
                    )

                    x += (progress - 0.5) * 150

                draw_stickman(
                    draw=draw,
                    x=x,
                    y=y,
                    scale=scale,
                    t=t,
                    expression=character.get(
                        "expression",
                        expression
                    ),
                    action=char_action,
                    phase=char_index * 0.7
                )

            frame = environment_layer(
                frame,
                t,
                motion
            )

            frame = camera_motion(
                frame,
                t,
                duration,
                camera
            )

            process.stdin.write(
                frame.tobytes()
            )

    finally:

        if process.stdin:
            process.stdin.close()

        return_code = process.wait()

    if return_code != 0:

        raise RuntimeError(
            f"Animation failed: scene {scene_id}"
        )

    if not output_path.exists():

        raise RuntimeError(
            f"Missing animation: {output_path}"
        )

    print(
        f"Animation completed: {output_path}"
    )

    return output_path
