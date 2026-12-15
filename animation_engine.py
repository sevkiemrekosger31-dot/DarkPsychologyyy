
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
EDGE = (218, 205, 185)

BASE = Path(__file__).resolve().parent
OUTPUT = BASE / "output"
ANIMATION_DIR = OUTPUT / "animations"

ANIMATION_DIR.mkdir(parents=True, exist_ok=True)


def clamp(value, low, high):
    return max(low, min(high, value))


def wave(t, speed=1.0):
    return math.sin(t * math.pi * 2 * speed)


def smoothstep(value):
    value = clamp(value, 0, 1)
    return value * value * (3 - 2 * value)


def camera_motion(image, t, duration, camera):

    progress = smoothstep(t / max(duration, 0.1))
    camera = str(camera).lower()

    zoom = 1.0
    dx = 0
    dy = 0

    if "close" in camera:
        zoom = 1.22 + 0.10 * progress
        dy = -100

    elif "zoom out" in camera:
        zoom = 1.18 - 0.16 * progress

    elif "zoom in" in camera:
        zoom = 1.02 + 0.12 * progress

    elif "tracking" in camera or "horizontal" in camera:
        zoom = 1.12
        dx = int((progress - 0.5) * 100)

    elif "vertical" in camera:
        zoom = 1.12
        dy = int((progress - 0.5) * 100)

    elif "wide" in camera:
        zoom = 1.0

    else:
        zoom = 1.01 + 0.04 * progress

    nw = int(W * zoom)
    nh = int(H * zoom)

    if nw == W and nh == H:
        return image

    image = image.resize(
        (nw, nh),
        Image.Resampling.BICUBIC
    )

    left = clamp(
        (nw - W) // 2 + dx,
        0,
        nw - W
    )

    top = clamp(
        (nh - H) // 2 + dy,
        0,
        nh - H
    )

    return image.crop(
        (left, top, left + W, top + H)
    )


def draw_shadow(frame, x, ground, scale):

    layer = Image.new(
        "RGBA",
        frame.size,
        (0, 0, 0, 0)
    )

    draw = ImageDraw.Draw(layer)

    rx = 65 * scale
    ry = 10 * scale

    draw.ellipse(
        (
            x - rx,
            ground - ry,
            x + rx,
            ground + ry
        ),
        fill=(0, 0, 0, 85)
    )

    layer = layer.filter(
        ImageFilter.GaussianBlur(
            max(2, int(5 * scale))
        )
    )

    return Image.alpha_composite(
        frame.convert("RGBA"),
        layer
    ).convert("RGB")


def draw_stickman(
    draw,
    x,
    ground,
    scale,
    t,
    expression="neutral",
    action="standing",
    phase=0.0,
    facing=1,
    head_color=HEAD,
    partner_x=None
):

    expression = str(expression).lower()
    action = str(action).lower()

    walking = any(
        word in action
        for word in ["walk", "run"]
    )

    sitting = any(
        word in action
        for word in ["sit", "desk", "working"]
    )

    hugging = "hug" in action

    crying = (
        "cry" in action
        or "cry" in expression
        or "tear" in action
    )

    arguing = any(
        word in action
        for word in [
            "argu", "point", "confront",
            "accus", "shout"
        ]
    )

    reaching = any(
        word in action
        for word in [
            "reach", "open", "hold",
            "touch", "comfort"
        ]
    )

    sad = expression in {
        "sad", "crying", "exhausted",
        "lonely", "worried"
    }

    happy = expression in {
        "happy", "loving", "hopeful",
        "relieved", "smiling"
    }

    stride = (
        wave(t + phase, 1.4)
        if walking else 0
    )

    breathing = wave(
        t + phase, 0.38
    ) * 3

    gesture = wave(
        t + phase, 0.8
    ) * 8

    hip_y = -150
    shoulder_y = -275
    head_y = -350

    if sitting:
        hip_y = -95
        shoulder_y = -220
        head_y = -295

    hip_y += breathing
    shoulder_y += breathing
    head_y += breathing

    lean = 0

    if sad:
        lean = 10 * facing
        head_y += 12

    if "lower" in action:
        lean += 15 * smoothstep(t)
        head_y += 10 * smoothstep(t)

    if walking:
        head_y -= abs(stride) * 5
        shoulder_y -= abs(stride) * 5

    def point(px, py):
        return (
            int(x + px * scale),
            int(ground + py * scale)
        )

    width = max(4, int(11 * scale))

    def line(points, thickness=None, color=INK):

        pts = [
            point(px, py)
            for px, py in points
        ]

        stroke = (
            width if thickness is None
            else max(2, int(thickness * scale))
        )

        if color == INK:
            draw.line(
                pts,
                fill=EDGE,
                width=stroke + max(2, int(3 * scale)),
                joint="curve"
            )

        draw.line(
            pts,
            fill=color,
            width=stroke,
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

    # Legs: ground-relative coordinates.
    # Breathing never changes foot height.

    if sitting:

        line([
            (0, hip_y),
            (55 * facing, -90),
            (65 * facing, 0)
        ])

        line([
            (-10, hip_y),
            (25 * facing, -75),
            (15 * facing, 0)
        ])

        foot_left = 15 * facing
        foot_right = 65 * facing

    elif walking:

        foot_left = -35 + stride * 52
        foot_right = 35 - stride * 52

        lift_left = max(0, stride) * 30
        lift_right = max(0, -stride) * 30

        line([
            (0, hip_y),
            (-25 + stride * 28, -75),
            (foot_left, -lift_left)
        ])

        line([
            (0, hip_y),
            (25 - stride * 28, -75),
            (foot_right, -lift_right)
        ])

        line([
            (foot_left, -lift_left),
            (foot_left + 16 * facing, -lift_left)
        ], 8)

        line([
            (foot_right, -lift_right),
            (foot_right + 16 * facing, -lift_right)
        ], 8)

    else:

        foot_left = -43
        foot_right = 43

        line([
            (0, hip_y),
            (-32, -75),
            (foot_left, 0)
        ])

        line([
            (0, hip_y),
            (32, -75),
            (foot_right, 0)
        ])

    if not walking:

        line([
            (foot_left, 0),
            (foot_left + 15 * facing, 0)
        ], 8)

        line([
            (foot_right, 0),
            (foot_right + 15 * facing, 0)
        ], 8)

    # Torso and neck.

    line([
        (0, hip_y),
        (lean, shoulder_y),
        (lean, head_y + 55)
    ])

    # Arms.

    if hugging:

        reach = 100

        if partner_x is not None:
            reach = clamp(
                abs(partner_x - x) / scale * 0.7,
                65,
                150
            )

        line([
            (lean, shoulder_y),
            (55 * facing, shoulder_y + 25),
            (reach * facing, shoulder_y + 5)
        ])

        line([
            (lean, shoulder_y),
            (40 * facing, shoulder_y + 65),
            (reach * facing, shoulder_y + 50)
        ])

    elif crying:

        line([
            (lean, shoulder_y),
            (-55, shoulder_y + 35),
            (-22, head_y + 15 + gesture)
        ])

        line([
            (lean, shoulder_y),
            (55, shoulder_y + 35),
            (22, head_y + 20 - gesture)
        ])

    elif arguing:

        line([
            (lean, shoulder_y),
            (55 * facing, shoulder_y + 25),
            (
                (115 + gesture) * facing,
                shoulder_y - 15
            )
        ])

        line([
            (lean, shoulder_y),
            (-45 * facing, shoulder_y + 55),
            (-30 * facing, hip_y - 15)
        ])

    elif reaching:

        line([
            (lean, shoulder_y),
            (55 * facing, shoulder_y + 35),
            (
                (95 + gesture) * facing,
                shoulder_y + 20
            )
        ])

        line([
            (lean, shoulder_y),
            (-40 * facing, shoulder_y + 55),
            (-45 * facing, hip_y - 10)
        ])

    elif sitting:

        line([
            (lean, shoulder_y),
            (-45, shoulder_y + 65),
            (15, hip_y - 20 + gesture)
        ])

        line([
            (lean, shoulder_y),
            (50, shoulder_y + 65),
            (65, hip_y - 20 - gesture)
        ])

    else:

        line([
            (lean, shoulder_y),
            (-45 + stride * 20, shoulder_y + 60),
            (-55 + stride * 40, hip_y - 10 + gesture)
        ])

        line([
            (lean, shoulder_y),
            (45 - stride * 20, shoulder_y + 60),
            (55 - stride * 40, hip_y - 10 - gesture)
        ])

    # Head.

    ellipse(
        (
            lean - 65,
            head_y - 65,
            lean + 65,
            head_y + 65
        ),
        head_color,
        INK,
        8
    )

    blink = (
        (t + phase + 1.2) % 3.8
    ) < 0.13

    eye_shift = facing * 4

    for side in [-1, 1]:

        eye_x = (
            lean + side * 22 + eye_shift
        )

        if blink:

            line([
                (eye_x - 8, head_y - 8),
                (eye_x + 8, head_y - 8)
            ], 4)

        else:

            ellipse(
                (
                    eye_x - 6,
                    head_y - 17,
                    eye_x + 6,
                    head_y + 1
                ),
                INK
            )

    # Eyebrows.

    if sad or crying:

        line([
            (lean - 35, head_y - 25),
            (lean - 12, head_y - 36)
        ], 5)

        line([
            (lean + 12, head_y - 36),
            (lean + 35, head_y - 25)
        ], 5)

    elif expression == "angry":

        line([
            (lean - 35, head_y - 36),
            (lean - 12, head_y - 25)
        ], 5)

        line([
            (lean + 12, head_y - 25),
            (lean + 35, head_y - 36)
        ], 5)

    # Mouth.

    mouth_box = (
        *point(lean - 24, head_y + 8),
        *point(lean + 24, head_y + 39)
    )

    if happy:

        draw.arc(
            mouth_box,
            0,
            180,
            fill=INK,
            width=max(3, int(6 * scale))
        )

    elif sad or crying:

        draw.arc(
            mouth_box,
            180,
            360,
            fill=INK,
            width=max(3, int(6 * scale))
        )

    elif arguing:

        ellipse(
            (
                lean - 15,
                head_y + 15,
                lean + 15,
                head_y + 28 + abs(gesture)
            ),
            INK
        )

    else:

        line([
            (lean - 15, head_y + 25),
            (lean + 15, head_y + 25)
        ], 5)

    # Animated tears.

    if crying:

        for side in [-1, 1]:

            tear_y = (
                head_y + 5
                + ((t * 45 + side * 9) % 55)
            )

            tear_x = lean + side * 23

            ellipse(
                (
                    tear_x - 4,
                    tear_y,
                    tear_x + 4,
                    tear_y + 13
                ),
                (110, 175, 220)
            )


def environment_layer(frame, t, motion):

    motion = str(motion).lower()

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

            y = int(
                (start_y + t * 650) % H
            )

            draw.line(
                (x, y, x - 12, y + 35),
                fill=(180, 210, 235, 65),
                width=2
            )

    elif any(
        word in motion
        for word in [
            "particle", "dust", "light"
        ]
    ):

        rng = random.Random(27)

        for _ in range(25):

            x = rng.randrange(W)
            start_y = rng.randrange(H)

            y = int(
                (start_y - t * 18) % H
            )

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


def get_characters(scene):

    action = str(
        scene.get("character_action", "standing")
    ).lower()

    expression = scene.get(
        "expression",
        "neutral"
    )

    ground = clamp(
        float(scene.get("ground_y", 0.76)),
        0.48,
        0.92
    )

    supplied = scene.get("characters")

    if isinstance(supplied, list) and supplied:

        result = []

        for index, character in enumerate(supplied[:3]):

            if not isinstance(character, dict):
                continue

            result.append({
                "x": clamp(
                    float(character.get("x", 0.5)),
                    0.15,
                    0.85
                ),
                "ground_y": clamp(
                    float(character.get("ground_y", ground)),
                    0.48,
                    0.92
                ),
                "scale": clamp(
                    float(character.get("scale", 1.65)),
                    0.65,
                    2.1
                ),
                "expression": character.get(
                    "expression", expression
                ),
                "action": character.get(
                    "action", action
                ),
                "facing": (
                    -1 if character.get("facing") == -1
                    else 1
                )
            })

        if result:
            return result

    context = (
        action + " "
        + str(scene.get("background", ""))
    ).lower()

    interaction = any(
        word in context
        for word in [
            "hug", "argu", "couple",
            "confront", "holding hands",
            "comforting", "talking to",
            "partner", "wife", "husband"
        ]
    )

    if interaction:

        hugging = "hug" in action

        return [
            {
                "x": 0.41 if hugging else 0.32,
                "ground_y": ground,
                "scale": 1.50,
                "expression": expression,
                "action": action,
                "facing": 1
            },
            {
                "x": 0.59 if hugging else 0.68,
                "ground_y": ground,
                "scale": 1.50,
                "expression": (
                    "loving" if hugging
                    else "worried"
                ),
                "action": (
                    "hugging" if hugging
                    else "standing"
                ),
                "facing": -1
            }
        ]

    return [{
        "x": 0.5,
        "ground_y": ground,
        "scale": 1.65,
        "expression": expression,
        "action": action,
        "facing": 1
    }]


def render_scene(
    scene,
    background_path,
    duration,
    output_path=None
):

    scene_id = int(scene["id"])

    duration = float(duration)

    if not math.isfinite(duration) or duration <= 0:
        raise ValueError(
            f"Invalid duration for scene {scene_id}"
        )

    if output_path is None:

        output_path = ANIMATION_DIR / (
            f"scene_{scene_id:03d}.mp4"
        )

    output_path = Path(output_path)

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with Image.open(background_path) as source:

        background = ImageOps.fit(
            source.convert("RGB"),
            (W, H),
            method=Image.Resampling.LANCZOS
        )

    characters = get_characters(scene)

    camera = scene.get(
        "camera",
        "slow zoom in"
    )

    motion = scene.get(
        "environment_motion",
        ""
    )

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
        f"Animating V2 scene {scene_id}: "
        f"{duration:.2f}s, "
        f"{len(characters)} character(s)"
    )

    try:

        for index in range(frame_count):

            t = index / FPS

            progress = (
                index / max(1, frame_count - 1)
            )

            frame = background.copy()

            positions = []

            for character in characters:

                x = W * character["x"]
                ground = H * character["ground_y"]

                action = str(
                    character["action"]
                ).lower()

                facing = character["facing"]

                if "walk" in action or "run" in action:

                    x += (
                        (progress - 0.5)
                        * 220
                        * facing
                    )

                x = clamp(
                    x,
                    W * 0.13,
                    W * 0.87
                )

                positions.append(
                    (x, ground)
                )

            # Draw contact shadows before characters.

            for char_index, character in enumerate(
                characters
            ):

                x, ground = positions[char_index]

                frame = draw_shadow(
                    frame,
                    x,
                    ground,
                    character["scale"]
                )

            draw = ImageDraw.Draw(frame)

            # Draw distant characters first.

            order = sorted(
                range(len(characters)),
                key=lambda i: positions[i][1]
            )

            for char_index in order:

                character = characters[char_index]

                x, ground = positions[char_index]

                partner_x = None

                if len(characters) == 2:

                    partner_x = positions[
                        1 - char_index
                    ][0]

                draw_stickman(
                    draw=draw,
                    x=x,
                    ground=ground,
                    scale=character["scale"],
                    t=t,
                    expression=character["expression"],
                    action=character["action"],
                    phase=char_index * 0.7,
                    facing=character["facing"],
                    partner_x=partner_x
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

    if (
        not output_path.exists()
        or output_path.stat().st_size == 0
    ):

        raise RuntimeError(
            f"Missing animation: {output_path}"
        )

    print(
        f"Animation V2 completed: {output_path}"
    )

    return output_path
