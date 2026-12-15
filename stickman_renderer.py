
import math
import numpy as np

from PIL import Image, ImageDraw, ImageOps


WIDTH = 1080
HEIGHT = 1920
FPS = 30

INK = (30, 28, 27)
FAR_INK = (91, 83, 76)
SKIN = (255, 244, 225)
HAIR_MALE = (47, 35, 29)
HAIR_FEMALE = (67, 42, 30)
TEAR = (77, 165, 226)


class StickmanRenderer:

    def __init__(self, width=WIDTH, height=HEIGHT):

        self.width = width
        self.height = height
        self.background_cache = {}

    def create_background(self, background=None):

        key = str(background)

        if key in self.background_cache:
            return self.background_cache[key].copy()

        if background:

            image = Image.open(background).convert("RGB")

            image = ImageOps.fit(
                image,
                (self.width, self.height),
                method=Image.Resampling.LANCZOS
            )

        else:

            image = Image.new(
                "RGB",
                (self.width, self.height)
            )

            draw = ImageDraw.Draw(image)

            floor = int(self.height * 0.80)

            for y in range(floor):

                t = y / max(1, floor)

                color = (
                    int(253 - 26 * t),
                    int(244 - 31 * t),
                    int(230 - 35 * t)
                )

                draw.line(
                    [(0, y), (self.width, y)],
                    fill=color
                )

            draw.rectangle(
                (0, floor, self.width, self.height),
                fill=(194, 178, 158)
            )

            draw.line(
                (0, floor, self.width, floor),
                fill=(159, 143, 125),
                width=4
            )

        self.background_cache[key] = image

        return image.copy()

    def prepare_motion(self, frames, view="auto"):

        if not frames:
            raise ValueError("Empty motion")

        roots = np.asarray(
            [frame["root"] for frame in frames],
            dtype=float
        )

        displacement = roots[-1] - roots[0]

        if view == "auto":

            axis = np.array([
                displacement[0],
                displacement[2]
            ])

            magnitude = np.linalg.norm(axis)

            if magnitude > 0.001:
                axis /= magnitude
            else:
                axis = np.array([1.0, 0.0])

        elif view == "front":

            axis = np.array([1.0, 0.0])

        elif view == "side":

            axis = np.array([0.0, 1.0])

        else:

            raise ValueError(f"Invalid view: {view}")

        projected = []

        for frame in frames:

            pose = {}

            for name, coordinates in frame.items():

                x, y, z = coordinates

                pose[name] = np.array([
                    x * axis[0] + z * axis[1],
                    y
                ], dtype=float)

            projected.append(pose)

        foot_heights = [
            pose[name][1]
            for pose in projected
            for name in (
                "lfoot",
                "rfoot",
                "ltoes",
                "rtoes"
            )
            if name in pose
        ]

        if not foot_heights:
            raise ValueError("Missing foot joints")

        ground = float(
            np.percentile(foot_heights, 2)
        )

        heights = [
            pose["head"][1] - ground
            for pose in projected
        ]

        body_height = float(
            np.percentile(heights, 95)
        )

        if not np.isfinite(body_height) or body_height <= 0:
            raise ValueError("Invalid body height")

        target_height = self.height * 0.49

        scale = target_height / body_height

        root_x = np.array([
            pose["root"][0]
            for pose in projected
        ])

        padded = np.pad(
            root_x,
            (8, 8),
            mode="edge"
        )

        camera = np.convolve(
            padded,
            np.ones(17) / 17,
            mode="valid"
        )

        result = []

        for index, pose in enumerate(projected):

            camera_x = camera[index]

            transformed = {}

            for name, point in pose.items():

                x = (
                    self.width * 0.47
                    + (point[0] - camera_x) * scale
                )

                y = (
                    self.height * 0.80
                    - (point[1] - ground) * scale
                )

                transformed[name] = (
                    float(x),
                    float(y)
                )

            result.append(transformed)

        return {
            "frames": result,
            "scale": scale,
            "body_height": body_height,
            "character_height": target_height
        }

    @staticmethod
    def path(draw, points, width, color=INK):

        points = [
            (round(x), round(y))
            for x, y in points
        ]

        width = max(2, round(width))

        if len(points) < 2:
            return

        draw.line(
            points,
            fill=color,
            width=width,
            joint="curve"
        )

        radius = width / 2

        for x, y in points:

            draw.ellipse(
                (
                    x - radius,
                    y - radius,
                    x + radius,
                    y + radius
                ),
                fill=color
            )

    def chain(self, draw, pose, names, width, color=INK):

        points = [
            pose[name]
            for name in names
            if name in pose
        ]

        self.path(
            draw,
            points,
            width,
            color
        )

    @staticmethod
    def curve(points, count=24):

        p0, p1, p2 = [
            np.array(p, dtype=float)
            for p in points
        ]

        result = []

        for i in range(count + 1):

            t = i / count

            point = (
                (1 - t) ** 2 * p0
                + 2 * (1 - t) * t * p1
                + t ** 2 * p2
            )

            result.append(tuple(point))

        return result

    def draw_head(
        self,
        draw,
        center,
        radius,
        style,
        emotion,
        facing,
        frame_index
    ):

        x, y = center
        r = radius

        outline = max(4, round(r * 0.085))

        female = style in (
            "long_hair",
            "female",
            "woman"
        )

        direction = 1 if facing >= 0 else -1

        def p(px, py):

            return (
                x + px * r,
                y + py * r
            )

        def oval(left, top, right, bottom, color):

            draw.ellipse(
                (
                    x + left * r,
                    y + top * r,
                    x + right * r,
                    y + bottom * r
                ),
                fill=color
            )

        # FEMALE HAIR - BACK LAYER

        if female:

            sway = math.sin(
                frame_index * 0.14
            ) * 0.045

            oval(
                -1.13, -1.14,
                1.13, 1.48,
                HAIR_FEMALE
            )

            draw.polygon(
                [
                    p(-0.99, -0.25),
                    p(-1.12 + sway, 1.20),
                    p(-0.85 + sway, 1.62),
                    p(-0.48, 0.75),
                    p(-0.55, -0.25)
                ],
                fill=HAIR_FEMALE
            )

            draw.polygon(
                [
                    p(0.99, -0.25),
                    p(1.12 + sway, 1.20),
                    p(0.85 + sway, 1.62),
                    p(0.48, 0.75),
                    p(0.55, -0.25)
                ],
                fill=HAIR_FEMALE
            )

        # ROUND STICKMAN FACE

        draw.ellipse(
            (
                x - r,
                y - r,
                x + r,
                y + r
            ),
            fill=SKIN,
            outline=INK,
            width=outline
        )

        # MALE HAIR - SHORT SIDE PART

        if not female:

            draw.polygon(
                [
                    p(-0.94, -0.30),
                    p(-1.00, -0.65),
                    p(-0.75, -1.02),
                    p(-0.38, -1.16),
                    p(0.02, -1.08),
                    p(0.40, -1.19),
                    p(0.78, -0.99),
                    p(0.99, -0.60),
                    p(0.90, -0.25),
                    p(0.68, -0.52),
                    p(0.35, -0.66),
                    p(-0.12, -0.53),
                    p(-0.50, -0.40),
                    p(-0.76, -0.48)
                ],
                fill=HAIR_MALE
            )

            self.path(
                draw,
                self.curve([
                    p(-0.68, -0.78),
                    p(-0.12, -1.12),
                    p(0.50, -0.83)
                ]),
                outline * 0.45,
                (103, 77, 58)
            )

        # FEMALE HAIR - FRONT LAYER

        else:

            draw.polygon(
                [
                    p(-1.00, -0.15),
                    p(-1.04, -0.72),
                    p(-0.75, -1.02),
                    p(-0.30, -1.14),
                    p(0.23, -1.10),
                    p(0.73, -0.92),
                    p(1.03, -0.55),
                    p(0.95, 0.02),
                    p(0.66, -0.34),
                    p(0.30, -0.61),
                    p(-0.10, -0.75),
                    p(-0.50, -0.46),
                    p(-0.80, -0.10)
                ],
                fill=HAIR_FEMALE
            )

            for side in (-1, 1):

                self.path(
                    draw,
                    self.curve([
                        p(side * 0.87, -0.25),
                        p(side * 1.05, 0.55),
                        p(side * 0.84, 1.35)
                    ]),
                    outline * 0.45,
                    (112, 76, 49)
                )

        # FACIAL EXPRESSIONS

        emotion = str(emotion).lower()

        sad = emotion in (
            "sad",
            "crying",
            "worried",
            "exhausted"
        )

        happy = emotion in (
            "happy",
            "hopeful",
            "loving",
            "relieved",
            "smiling"
        )

        angry = emotion in (
            "angry",
            "frustrated"
        )

        surprised = emotion in (
            "surprised",
            "shocked"
        )

        blink = frame_index % 113 in (
            57, 58, 59
        )

        shift = direction * 0.10

        # ALWAYS TWO EYES

        for side in (-1, 1):

            ex = shift + side * 0.29
            ey = -0.06

            ew = 0.082

            eh = 0.115

            if emotion == "exhausted":
                eh = 0.065

            if surprised:
                eh = 0.145

            if side != direction:
                ew *= 0.90

            if blink:

                self.path(
                    draw,
                    [
                        p(ex - 0.09, ey),
                        p(ex + 0.09, ey)
                    ],
                    outline * 0.65
                )

            else:

                oval(
                    ex - ew,
                    ey - eh,
                    ex + ew,
                    ey + eh,
                    INK
                )

                oval(
                    ex - 0.025,
                    ey - 0.065,
                    ex + 0.015,
                    ey - 0.025,
                    (255, 255, 255)
                )

            # FEMALE EYELASHES

            if female:

                outer = ex + side * 0.075

                for j in range(2):

                    self.path(
                        draw,
                        [
                            p(
                                outer,
                                ey - 0.035 - j * 0.045
                            ),
                            p(
                                outer + side * 0.09,
                                ey - 0.11 - j * 0.045
                            )
                        ],
                        outline * 0.38
                    )

            # EYEBROWS

            if sad:

                brow = [
                    p(ex - 0.14, -0.28 - side * 0.07),
                    p(ex, -0.35),
                    p(ex + 0.14, -0.28 + side * 0.07)
                ]

            elif angry:

                brow = [
                    p(ex - 0.14, -0.31 + side * 0.08),
                    p(ex + 0.14, -0.31 - side * 0.08)
                ]

            else:

                brow = self.curve([
                    p(ex - 0.14, -0.28),
                    p(ex, -0.40),
                    p(ex + 0.14, -0.28)
                ])

            self.path(
                draw,
                brow,
                outline * 0.55
            )

            # ANIMATED TEARS

            if emotion == "crying":

                phase = (
                    (frame_index + (side + 1) * 5) % 28
                ) / 28

                ty = 0.12 + phase * 0.52

                oval(
                    ex - 0.035,
                    ty,
                    ex + 0.035,
                    ty + 0.14,
                    TEAR
                )

        # SMALL NOSE

        self.path(
            draw,
            [
                p(shift, 0.08),
                p(shift + direction * 0.055, 0.19)
            ],
            outline * 0.35,
            (159, 124, 96)
        )

        # MOUTH

        mx = shift

        if happy:

            mouth = self.curve([
                p(mx - 0.26, 0.30),
                p(mx, 0.62),
                p(mx + 0.26, 0.30)
            ])

        elif sad:

            mouth = self.curve([
                p(mx - 0.23, 0.47),
                p(mx, 0.16),
                p(mx + 0.23, 0.47)
            ])

        elif surprised:

            oval(
                mx - 0.105,
                0.25,
                mx + 0.105,
                0.47,
                INK
            )

            mouth = []

        elif angry:

            mouth = [
                p(mx - 0.21, 0.38),
                p(mx + 0.21, 0.32)
            ]

        else:

            mouth = self.curve([
                p(mx - 0.17, 0.34),
                p(mx, 0.37),
                p(mx + 0.17, 0.34)
            ])

        if mouth:

            self.path(
                draw,
                mouth,
                outline * 0.60
            )

        # SUBTLE CHEEK DETAILS

        if female or happy:

            for side in (-1, 1):

                cx = shift + side * 0.54

                oval(
                    cx - 0.09,
                    0.16,
                    cx + 0.09,
                    0.23,
                    (239, 193, 172)
                )

    def render_frame(
        self,
        pose,
        character_height,
        background=None,
        style="short_hair",
        emotion="neutral",
        facing=1,
        frame_index=0
    ):

        image = self.create_background(background)

        # SUPERSAMPLED CHARACTER LAYER

        ss = 2

        layer = Image.new(
            "RGBA",
            (
                self.width * ss,
                self.height * ss
            ),
            (0, 0, 0, 0)
        )

        draw = ImageDraw.Draw(layer)

        pose = {
            name: (x * ss, y * ss)
            for name, (x, y) in pose.items()
        }

        h = character_height * ss

        stroke = max(
            8 * ss,
            round(h * 0.020)
        )

        radius = max(
            35 * ss,
            h * 0.105
        )

        root = pose["root"]

        feet = [
            pose[name]
            for name in (
                "lfoot",
                "rfoot",
                "ltoes",
                "rtoes"
            )
            if name in pose
        ]

        if feet:

            sx = sum(
                point[0] for point in feet
            ) / len(feet)

            sy = self.height * ss * 0.80

            draw.ellipse(
                (
                    sx - radius * 1.7,
                    sy - radius * 0.10,
                    sx + radius * 1.7,
                    sy + radius * 0.10
                ),
                fill=(0, 0, 0, 30)
            )

        far = "l" if facing >= 0 else "r"
        near = "r" if facing >= 0 else "l"

        def draw_leg(side, color):

            self.chain(
                draw,
                pose,
                [
                    "root",
                    side + "hipjoint",
                    side + "femur",
                    side + "tibia",
                    side + "foot",
                    side + "toes"
                ],
                stroke,
                color
            )

        def draw_arm(side, color):

            self.chain(
                draw,
                pose,
                [
                    side + "clavicle",
                    side + "humerus",
                    side + "radius",
                    side + "wrist",
                    side + "hand"
                ],
                stroke * 0.82,
                color
            )

            hand = pose.get(side + "hand")

            if hand is not None:

                hx, hy = hand
                hr = stroke * 0.58

                draw.ellipse(
                    (
                        hx - hr,
                        hy - hr,
                        hx + hr,
                        hy + hr
                    ),
                    fill=color
                )

        # BACK LIMBS

        draw_leg(far, FAR_INK)
        draw_arm(far, FAR_INK)

        # BODY

        self.chain(
            draw,
            pose,
            [
                "root",
                "lowerback",
                "upperback",
                "thorax",
                "lowerneck",
                "upperneck"
            ],
            stroke * 1.12
        )

        # FRONT LEG

        draw_leg(near, INK)

        head = pose.get("head", root)

        neck = pose.get(
            "upperneck",
            head
        )

        head_center = (
            head[0],
            head[1] - radius * 0.27
        )

        self.path(
            draw,
            [neck, head_center],
            stroke
        )

        # HEAD AND HAIR

        self.draw_head(
            draw=draw,
            center=head_center,
            radius=radius,
            style=style,
            emotion=emotion,
            facing=facing,
            frame_index=frame_index
        )

        # FRONT ARM

        draw_arm(near, INK)

        # SMOOTH EDGES

        layer = layer.resize(
            (self.width, self.height),
            Image.Resampling.LANCZOS
        )

        result = Image.alpha_composite(
            image.convert("RGBA"),
            layer
        )

        return result.convert("RGB")
