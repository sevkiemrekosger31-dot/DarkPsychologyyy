
import math
import random
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageOps

W = 1080
H = 1920
FPS = 30

INK = (34, 30, 28)
CREAM = (250, 239, 218)
EDGE = (220, 208, 190)

BASE = Path(__file__).resolve().parent
OUTPUT = BASE / "output"
ANIMATION_DIR = OUTPUT / "animations"

ANIMATION_DIR.mkdir(parents=True, exist_ok=True)


def clamp(v, a, b):
    return max(a, min(b, v))


def smooth(v):
    v = clamp(v, 0, 1)
    return v * v * (3 - 2 * v)


def wave(t, speed=1):
    return math.sin(t * math.pi * 2 * speed)


def lerp(a, b, t):
    return a + (b - a) * t


def normalize_action(action):

    action = str(action).lower()

    aliases = [
        ("phone", "phone"),
        ("door", "door"),
        ("hug", "hugging"),
        ("hold", "holding hands"),
        ("walk", "walking"),
        ("run", "walking"),
        ("work", "working"),
        ("writ", "working"),
        ("desk", "working"),
        ("sit", "sitting"),
        ("cry", "crying"),
        ("wip", "crying"),
        ("argu", "arguing"),
        ("point", "arguing"),
        ("comfort", "comforting"),
        ("reach", "comforting"),
        ("lower", "lowering the head"),
        ("smil", "smiling")
    ]

    for keyword, result in aliases:
        if keyword in action:
            return result

    return "standing"


def camera_motion(
    image,
    t,
    duration,
    camera,
    focus_x=0.5,
    focus_y=0.5
):

    p = smooth(t / max(duration, 0.1))
    camera = str(camera).lower()

    zoom = 1.0

    if "face" in camera or "close" in camera:
        zoom = 1.85 + 0.20 * p

    elif "zoom out" in camera:
        zoom = 1.20 - 0.20 * p

    elif "zoom in" in camera:
        zoom = 1.02 + 0.15 * p

    elif "tracking" in camera:
        zoom = 1.08

    elif "vertical" in camera:
        zoom = 1.10
        focus_y += (p - 0.5) * 0.08

    elif "wide" in camera or "static" in camera:
        return image

    else:
        zoom = 1.02 + 0.04 * p

    nw = round(W * zoom)
    nh = round(H * zoom)

    image = image.resize(
        (nw, nh),
        Image.Resampling.BICUBIC
    )

    left = clamp(
        round(focus_x * nw - W / 2),
        0,
        nw - W
    )

    top = clamp(
        round(focus_y * nh - H / 2),
        0,
        nh - H
    )

    return image.crop(
        (left, top, left + W, top + H)
    )


def shadow(draw, x, ground, scale):

    draw.ellipse(
        (
            x - 65 * scale,
            ground - 8 * scale,
            x + 65 * scale,
            ground + 8 * scale
        ),
        fill=(0, 0, 0, 45)
    )


def draw_chair(draw, x, ground, scale, facing):

    s = scale
    seat_y = ground - 95 * s

    back_x = x - 48 * s * facing
    front_x = x + 60 * s * facing

    left = min(back_x, front_x)
    right = max(back_x, front_x)

    wood = (128, 93, 68)
    dark = (75, 55, 43)

    width = max(4, int(8 * s))

    draw.line(
        (
            back_x,
            seat_y - 115 * s,
            back_x,
            ground
        ),
        fill=dark,
        width=width
    )

    draw.line(
        (
            front_x,
            seat_y,
            front_x,
            ground
        ),
        fill=dark,
        width=width
    )

    draw.rounded_rectangle(
        (
            left - 8 * s,
            seat_y - 8 * s,
            right + 8 * s,
            seat_y + 8 * s
        ),
        radius=max(2, int(5 * s)),
        fill=wood,
        outline=dark,
        width=3
    )

    draw.rounded_rectangle(
        (
            back_x - 10 * s,
            seat_y - 115 * s,
            back_x + 10 * s,
            seat_y - 35 * s
        ),
        radius=5,
        fill=wood,
        outline=dark,
        width=3
    )


def draw_desk(draw, x, ground, scale, facing):

    s = scale

    center = x + 110 * s * facing
    y = ground - 175 * s

    left = center - 100 * s
    right = center + 100 * s

    wood = (139, 103, 76)
    dark = (75, 55, 43)

    width = max(5, int(9 * s))

    for leg in (left + 12 * s, right - 12 * s):

        draw.line(
            (leg, y, leg, ground),
            fill=dark,
            width=width
        )

    draw.rounded_rectangle(
        (
            left,
            y - 7 * s,
            right,
            y + 9 * s
        ),
        radius=6,
        fill=wood,
        outline=dark,
        width=3
    )

    # Notebook.

    draw.rectangle(
        (
            center - 35 * s,
            y - 8 * s,
            center + 35 * s,
            y - 2 * s
        ),
        fill=(244, 236, 215),
        outline=dark,
        width=2
    )


def draw_door(draw, x, ground, scale, progress):

    s = scale
    width = 155 * s
    height = 440 * s

    left = x - width / 2
    top = ground - height

    draw.rectangle(
        (left, top, left + width, ground),
        fill=(65, 48, 39),
        outline=INK,
        width=8
    )

    opening = smooth(progress)

    panel_width = width * (
        1 - 0.80 * opening
    )

    draw.polygon(
        [
            (left, top),
            (left + panel_width, top + 20 * opening),
            (
                left + panel_width,
                ground - 20 * opening
            ),
            (left, ground)
        ],
        fill=(153, 112, 79),
        outline=INK
    )

    knob_x = left + panel_width * 0.85
    knob_y = ground - height * 0.48

    draw.ellipse(
        (
            knob_x - 6 * s,
            knob_y - 6 * s,
            knob_x + 6 * s,
            knob_y + 6 * s
        ),
        fill=(225, 188, 102),
        outline=INK,
        width=2
    )

    return knob_x, knob_y


def draw_stickman(
    draw,
    x,
    ground,
    scale,
    t,
    duration,
    expression="neutral",
    action="standing",
    phase=0,
    facing=1,
    style="classic",
    partner=None,
    end_expression=None,
    door_handle=None
):

    action = normalize_action(action)
    expression = str(expression).lower()

    p = smooth(t / max(duration, 0.1))

    if end_expression and p > 0.65:
        expression = str(end_expression).lower()

    sad = expression in {
        "sad", "crying", "exhausted",
        "lonely", "worried"
    }

    happy = expression in {
        "happy", "loving", "hopeful",
        "relieved", "smiling"
    }

    crying = (
        action == "crying"
        or expression == "crying"
    )

    sitting = action in {
        "sitting", "working"
    }

    walking = action == "walking"

    breath = wave(t + phase, 0.4) * 3
    gesture = wave(t + phase, 0.8) * 7

    stride = (
        wave(t + phase, 1.3)
        if walking else 0
    )

    hip = -95 if sitting else -150
    shoulder = hip - 125 + breath
    head = shoulder - 75

    lean = 0

    if sad:
        lean = 10 * facing
        head += 10

    if action == "lowering the head":
        lean += 15 * p * facing
        head += 18 * p

    if walking:
        shoulder -= abs(stride) * 5
        head -= abs(stride) * 5

    def pt(px, py):

        return (
            int(x + px * scale),
            int(ground + py * scale)
        )

    def line(points, thickness=10, color=INK):

        coords = [
            pt(px, py)
            for px, py in points
        ]

        width = max(
            2,
            int(thickness * scale)
        )

        if color == INK:

            draw.line(
                coords,
                fill=EDGE,
                width=width + max(2, int(2 * scale)),
                joint="curve"
            )

        draw.line(
            coords,
            fill=color,
            width=width,
            joint="curve"
        )

    def ellipse(box, fill, outline=None, width=1):

        a = pt(box[0], box[1])
        b = pt(box[2], box[3])

        draw.ellipse(
            (*a, *b),
            fill=fill,
            outline=outline,
            width=max(1, int(width * scale))
        )

    # Grounded legs.

    if sitting:

        for offset in (-12, 12):

            knee = (55 + offset) * facing
            foot = (65 + offset) * facing

            line([
                (offset, hip),
                (knee, -90),
                (foot, 0)
            ])

            line([
                (foot, 0),
                (foot + 15 * facing, 0)
            ], 8)

    else:

        for side in (-1, 1):

            swing = stride * side

            foot_x = (
                side * 35
                + swing * 45
            )

            lift = (
                max(0, swing) * 25
                if walking else 0
            )

            line([
                (0, hip),
                (
                    side * 25 + swing * 25,
                    -75
                ),
                (foot_x, -lift)
            ])

            line([
                (foot_x, -lift),
                (
                    foot_x + 16 * facing,
                    -lift
                )
            ], 8)

    # Body.

    line([
        (0, hip),
        (lean, shoulder),
        (lean, head + 55)
    ], 11)

    # Arm poses.

    if action == "hugging" and partner:

        partner_x, partner_ground, partner_scale = partner

        target_x = (
            partner_x - x
        ) / scale

        target_y = (
            partner_ground
            - 275 * partner_scale
            - ground
        ) / scale

        reach = smooth(p * 2)

        hand_x = lerp(
            45 * facing,
            target_x * 0.80,
            reach
        )

        line([
            (lean, shoulder),
            (55 * facing, shoulder + 30),
            (hand_x, target_y + 20)
        ])

        line([
            (lean, shoulder),
            (45 * facing, shoulder + 70),
            (hand_x, target_y + 70)
        ])

    elif action == "holding hands" and partner:

        partner_x, _, _ = partner

        hand_x = (
            partner_x - x
        ) / scale / 2

        line([
            (lean, shoulder),
            (45 * facing, shoulder + 65),
            (hand_x, hip - 10)
        ])

        line([
            (lean, shoulder),
            (-40 * facing, shoulder + 65),
            (-45 * facing, hip)
        ])

    elif crying:

        line([
            (lean, shoulder),
            (-50, shoulder + 30),
            (-23, head + 15 + gesture)
        ])

        line([
            (lean, shoulder),
            (50, shoulder + 30),
            (23, head + 15 - gesture)
        ])

    elif action == "phone":

        hand_x = 45 * facing
        hand_y = shoulder - 35

        line([
            (lean, shoulder),
            (70 * facing, shoulder + 60),
            (hand_x, hand_y)
        ])

        a = pt(hand_x - 12, hand_y - 23)
        b = pt(hand_x + 12, hand_y + 20)

        draw.rounded_rectangle(
            (*a, *b),
            radius=5,
            fill=(45, 48, 53),
            outline=INK,
            width=3
        )

        line([
            (lean, shoulder),
            (-40 * facing, shoulder + 60),
            (-45 * facing, hip)
        ])

    elif action == "door" and door_handle:

        hx = (door_handle[0] - x) / scale
        hy = (door_handle[1] - ground) / scale

        line([
            (lean, shoulder),
            (hx * 0.55, shoulder + 30),
            (hx, hy)
        ])

        line([
            (lean, shoulder),
            (-40 * facing, shoulder + 60),
            (-45 * facing, hip)
        ])

    elif action == "working":

        line([
            (lean, shoulder),
            (50 * facing, shoulder + 50),
            (
                (110 + gesture) * facing,
                -180
            )
        ])

        line([
            (lean, shoulder),
            (30 * facing, shoulder + 65),
            (80 * facing, -175)
        ])

    elif action in {
        "arguing", "comforting"
    }:

        reach = (
            110 if action == "arguing"
            else 90
        )

        line([
            (lean, shoulder),
            (50 * facing, shoulder + 30),
            (
                (reach + gesture) * facing,
                shoulder + 15
            )
        ])

        line([
            (lean, shoulder),
            (-40 * facing, shoulder + 65),
            (-45 * facing, hip)
        ])

    else:

        for side in (-1, 1):

            swing = stride * side

            line([
                (lean, shoulder),
                (
                    side * 45 + swing * 20,
                    shoulder + 60
                ),
                (
                    side * 50 + swing * 35,
                    hip - 10 + gesture
                )
            ])

    # Character identity.

    style = str(style).lower()

    hair = style in {
        "long_hair", "woman",
        "female", "character_b"
    }

    if hair:

        ellipse(
            (
                lean - 72,
                head - 70,
                lean + 72,
                head + 92
            ),
            (77, 52, 40),
            INK,
            5
        )

    ellipse(
        (
            lean - 65,
            head - 65,
            lean + 65,
            head + 65
        ),
        CREAM,
        INK,
        7
    )

    if style in {
        "short_hair", "man",
        "male", "character_a"
    }:

        line([
            (lean - 27, head - 58),
            (lean - 10, head - 75),
            (lean + 5, head - 60),
            (lean + 20, head - 72)
        ], 6)

    if hair:

        line([
            (lean - 55, head - 30),
            (lean - 35, head - 57),
            (lean + 5, head - 62),
            (lean + 42, head - 38)
        ], 8, (77, 52, 40))

    # Eyes and blinking.

    blink = (
        (t + phase + 1.1) % 3.7
    ) < 0.13

    for side in (-1, 1):

        eye_x = (
            lean + side * 22
            + facing * 4
        )

        if blink:

            line([
                (eye_x - 7, head - 8),
                (eye_x + 7, head - 8)
            ], 4)

        else:

            ellipse(
                (
                    eye_x - 6,
                    head - 17,
                    eye_x + 6,
                    head + 1
                ),
                INK
            )

    # Eyebrows.

    if sad or crying:

        line([
            (lean - 35, head - 25),
            (lean - 12, head - 36)
        ], 5)

        line([
            (lean + 12, head - 36),
            (lean + 35, head - 25)
        ], 5)

    elif expression == "angry":

        line([
            (lean - 35, head - 36),
            (lean - 12, head - 25)
        ], 5)

        line([
            (lean + 12, head - 25),
            (lean + 35, head - 36)
        ], 5)

    # Mouth.

    mouth_box = (
        *pt(lean - 24, head + 8),
        *pt(lean + 24, head + 39)
    )

    if happy:

        draw.arc(
            mouth_box,
            0,
            180,
            fill=INK,
            width=max(3, int(5 * scale))
        )

    elif sad or crying:

        draw.arc(
            mouth_box,
            180,
            360,
            fill=INK,
            width=max(3, int(5 * scale))
        )

    elif action == "arguing":

        ellipse(
            (
                lean - 14,
                head + 14,
                lean + 14,
                head + 27 + abs(gesture)
            ),
            INK
        )

    else:

        line([
            (lean - 15, head + 25),
            (lean + 15, head + 25)
        ], 5)

    # Tears.

    if crying:

        for side in (-1, 1):

            tear_y = (
                head + 5
                + ((t * 42 + side * 9) % 50)
            )

            tear_x = lean + side * 22

            ellipse(
                (
                    tear_x - 4,
                    tear_y,
                    tear_x + 4,
                    tear_y + 13
                ),
                (105, 170, 215)
            )


def environment_layer(frame, t, motion):

    motion = str(motion).lower()

    if motion in {"none", "", "static"}:
        return frame

    overlay = Image.new(
        "RGBA",
        frame.size,
        (0, 0, 0, 0)
    )

    draw = ImageDraw.Draw(overlay)

    rng = random.Random(42)

    if "rain" in motion:

        for _ in range(85):

            x = rng.randrange(W)

            y = int(
                (rng.randrange(H) + t * 650) % H
            )

            draw.line(
                (x, y, x - 12, y + 35),
                fill=(180, 210, 235, 65),
                width=2
            )

    elif any(
        word in motion
        for word in ("dust", "particle", "light")
    ):

        for _ in range(25):

            x = rng.randrange(W)

            y = int(
                (rng.randrange(H) - t * 18) % H
            )

            draw.ellipse(
                (x, y, x + 5, y + 5),
                fill=(255, 218, 160, 45)
            )

    return Image.alpha_composite(
        frame.convert("RGBA"),
        overlay
    ).convert("RGB")


def get_characters(scene):

    supplied = scene.get("characters")

    ground = clamp(
        float(scene.get("ground_y", 0.76)),
        0.65,
        0.85
    )

    if not isinstance(supplied, list) or not supplied:

        supplied = [{
            "x": 0.5,
            "ground_y": ground,
            "scale": 1.6,
            "expression": scene.get(
                "expression", "neutral"
            ),
            "action": scene.get(
                "character_action", "standing"
            ),
            "facing": 1
        }]

    result = []

    for index, char in enumerate(supplied[:3]):

        if not isinstance(char, dict):
            continue

        result.append({
            "x": clamp(
                float(char.get("x", 0.5)),
                0.18,
                0.82
            ),
            "ground_y": clamp(
                float(char.get("ground_y", ground)),
                0.65,
                0.85
            ),
            "scale": clamp(
                float(char.get("scale", 1.6)),
                0.85,
                1.75
            ),
            "expression": char.get(
                "expression", "neutral"
            ),
            "end_expression": char.get(
                "end_expression"
            ),
            "action": normalize_action(
                char.get("action", "standing")
            ),
            "facing": (
                -1
                if char.get("facing") == -1
                else 1
            ),
            "style": char.get(
                "style",
                "classic"
            )
        })

    if not result:
        raise ValueError("No valid characters")

    if len(result) == 2:

        if all(
            c["action"] == "walking"
            for c in result
        ):

            direction = result[0]["facing"]

            for c in result:
                c["facing"] = direction

        elif any(
            c["action"] == "hugging"
            for c in result
        ):

            result.sort(key=lambda c: c["x"])

            result[0]["x"] = 0.41
            result[1]["x"] = 0.59

            result[0]["facing"] = 1
            result[1]["facing"] = -1

            for c in result:
                c["action"] = "hugging"

    return result


def render_scene(
    scene,
    background_path,
    duration,
    output_path=None
):

    scene_id = int(scene["id"])
    duration = float(duration)

    if not math.isfinite(duration) or duration <= 0:
        raise ValueError("Invalid scene duration")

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
        "camera", "wide shot"
    )

    motion = scene.get(
        "environment_motion", "none"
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
        f"V3 scene {scene_id}: "
        f"{duration:.2f}s, "
        f"{len(characters)} characters"
    )

    try:

        for index in range(frame_count):

            t = index / FPS

            p = index / max(
                1,
                frame_count - 1
            )

            frame = background.copy()

            positions = []

            for char in characters:

                x = W * char["x"]
                ground = H * char["ground_y"]
                scale = char["scale"]
                action = char["action"]
                facing = char["facing"]

                if action == "walking":

                    x += (
                        (p - 0.5)
                        * 220
                        * facing
                    )

                elif action == "hugging":

                    x -= (
                        (1 - smooth(p * 2))
                        * 45
                        * facing
                    )

                x = clamp(
                    x,
                    W * 0.14,
                    W * 0.86
                )

                positions.append(
                    (x, ground, scale)
                )

            # Contact shadows.

            overlay = Image.new(
                "RGBA",
                (W, H),
                (0, 0, 0, 0)
            )

            shadow_draw = ImageDraw.Draw(
                overlay
            )

            for x, ground, scale in positions:

                shadow(
                    shadow_draw,
                    x,
                    ground,
                    scale
                )

            frame = Image.alpha_composite(
                frame.convert("RGBA"),
                overlay
            ).convert("RGB")

            draw = ImageDraw.Draw(frame)

            door_handles = {}

            # Props behind characters.

            for i, char in enumerate(characters):

                x, ground, scale = positions[i]

                action = char["action"]
                facing = char["facing"]

                if action in {
                    "sitting", "working"
                }:

                    draw_chair(
                        draw,
                        x,
                        ground,
                        scale,
                        facing
                    )

                elif action == "door":

                    door_handles[i] = draw_door(
                        draw,
                        x + 130 * scale * facing,
                        ground,
                        scale,
                        p
                    )

            order = sorted(
                range(len(characters)),
                key=lambda i: positions[i][1]
            )

            for i in order:

                char = characters[i]

                x, ground, scale = positions[i]

                partner = None

                if len(characters) == 2:
                    partner = positions[1 - i]

                draw_stickman(
                    draw=draw,
                    x=x,
                    ground=ground,
                    scale=scale,
                    t=t,
                    duration=duration,
                    expression=char["expression"],
                    action=char["action"],
                    phase=i * 0.7,
                    facing=char["facing"],
                    style=char["style"],
                    partner=partner,
                    end_expression=char["end_expression"],
                    door_handle=door_handles.get(i)
                )

                if char["action"] == "working":

                    draw_desk(
                        draw,
                        x,
                        ground,
                        scale,
                        char["facing"]
                    )

            frame = environment_layer(
                frame,
                t,
                motion
            )

            focus_x = sum(
                pos[0]
                for pos in positions
            ) / len(positions) / W

            focus_y = 0.5

            if "close" in camera.lower() or "face" in camera.lower():

                focus_index = int(
                    scene.get("focus_character", 0)
                )

                focus_index = clamp(
                    focus_index,
                    0,
                    len(positions) - 1
                )

                fx, fy, fs = positions[focus_index]

                seated = characters[focus_index]["action"] in {
                    "sitting", "working"
                }

                head_height = (
                    295 if seated else 350
                )

                focus_x = fx / W

                focus_y = (
                    fy - head_height * fs
                ) / H

            frame = camera_motion(
                frame,
                t,
                duration,
                camera,
                focus_x,
                focus_y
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
        f"V3 animation completed: {output_path}"
    )

    return output_path
