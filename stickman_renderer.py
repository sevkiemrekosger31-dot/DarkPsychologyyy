
import math

import numpy as np

from PIL import Image
from PIL import ImageDraw
from PIL import ImageOps


WIDTH = 1080
HEIGHT = 1920
FPS = 30

INK = (27, 25, 23)
SKIN = (246, 230, 204)
TEAR = (75, 165, 235)


class StickmanRenderer:

    def __init__(
        self,
        width=WIDTH,
        height=HEIGHT
    ):

        self.width = width
        self.height = height

    def create_background(
        self,
        background=None
    ):

        if background:

            image = Image.open(
                background
            ).convert("RGB")

            return ImageOps.fit(
                image,
                (self.width, self.height),
                method=Image.Resampling.LANCZOS
            )

        image = Image.new(
            "RGB",
            (self.width, self.height),
            (232, 218, 196)
        )

        draw = ImageDraw.Draw(image)

        floor_y = int(
            self.height * 0.80
        )

        draw.rectangle(
            (
                0,
                floor_y,
                self.width,
                self.height
            ),
            fill=(184, 161, 136)
        )

        draw.line(
            (
                0,
                floor_y,
                self.width,
                floor_y
            ),
            fill=(148, 126, 105),
            width=4
        )

        return image

    def prepare_motion(
        self,
        frames,
        view="auto"
    ):

        if not frames:
            raise ValueError("Empty motion")

        roots = np.array([
            frame["root"]
            for frame in frames
        ], dtype=float)

        displacement = (
            roots[-1] - roots[0]
        )

        if view == "auto":

            horizontal = np.array([
                displacement[0],
                displacement[2]
            ])

            magnitude = np.linalg.norm(
                horizontal
            )

            if magnitude > 0.001:

                axis = (
                    horizontal / magnitude
                )

            else:

                axis = np.array([
                    1.0, 0.0
                ])

        elif view == "front":

            axis = np.array([
                1.0, 0.0
            ])

        elif view == "side":

            axis = np.array([
                0.0, 1.0
            ])

        else:

            raise ValueError(
                f"Invalid view: {view}"
            )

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

        ground_samples = []

        for pose in projected:

            for name in (
                "lfoot",
                "rfoot",
                "ltoes",
                "rtoes"
            ):

                if name in pose:

                    ground_samples.append(
                        pose[name][1]
                    )

        if not ground_samples:

            raise ValueError(
                "Foot joints missing"
            )

        ground = float(
            np.percentile(
                ground_samples,
                2
            )
        )

        heights = []

        for pose in projected:

            if "head" not in pose:
                raise ValueError("Head missing")

            heights.append(
                pose["head"][1] - ground
            )

        body_height = float(
            np.percentile(heights, 95)
        )

        if body_height <= 0:

            raise ValueError(
                "Invalid body height"
            )

        scale = (
            self.height * 0.42
            / body_height
        )

        center = (
            projected[0]["root"][0]
            + projected[-1]["root"][0]
        ) / 2

        min_x = min(
            point[0]
            for pose in projected
            for point in pose.values()
        )

        max_x = max(
            point[0]
            for pose in projected
            for point in pose.values()
        )

        horizontal_span = max_x - min_x

        if horizontal_span > 0:

            fit_scale = (
                self.width * 0.76
                / horizontal_span
            )

            scale = min(
                scale,
                fit_scale
            )

        result = []

        for pose in projected:

            transformed = {}

            for name, point in pose.items():

                x = (
                    self.width * 0.50
                    + (point[0] - center)
                    * scale
                )

                y = (
                    self.height * 0.80
                    - (point[1] - ground)
                    * scale
                )

                transformed[name] = (
                    float(x),
                    float(y)
                )

            result.append(
                transformed
            )

        return {
            "frames": result,
            "scale": scale,
            "body_height": body_height,
            "character_height": body_height * scale
        }

    def draw_path(
        self,
        draw,
        points,
        width,
        color=INK
    ):

        points = [
            (round(x), round(y))
            for x, y in points
        ]

        width = max(
            2, int(width)
        )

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

    def draw_chain(
        self,
        draw,
        pose,
        names,
        width,
        color=INK
    ):

        points = [
            pose[name]
            for name in names
            if name in pose
        ]

        self.draw_path(
            draw,
            points,
            width,
            color
        )

    def draw_head(
        self,
        draw,
        center,
        radius,
        style="short_hair",
        emotion="neutral",
        facing=1,
        frame_index=0
    ):

        x, y = center

        r = radius

        outline = max(
            3,
            round(r * 0.09)
        )

        if style == "long_hair":

            draw.ellipse(
                (
                    x - r * 1.12,
                    y - r * 1.05,
                    x + r * 1.12,
                    y + r * 1.70
                ),
                fill=INK
            )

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

        if style == "short_hair":

            hair = [
                (x - r * 0.70, y - r * 0.65),
                (x - r * 0.40, y - r * 1.04),
                (x - r * 0.12, y - r * 0.83),
                (x + r * 0.15, y - r * 1.10),
                (x + r * 0.40, y - r * 0.82),
                (x + r * 0.70, y - r * 0.65)
            ]

            self.draw_path(
                draw,
                hair,
                outline
            )

        elif style == "long_hair":

            draw.arc(
                (
                    x - r,
                    y - r,
                    x + r,
                    y + r
                ),
                start=185,
                end=355,
                fill=INK,
                width=outline * 2
            )

        blink = (
            frame_index % 110
            in (0, 1, 2)
        )

        face_shift = (
            facing * r * 0.28
        )

        eye_positions = (
            [0.0]
            if abs(facing) > 0.8
            else [-0.28, 0.28]
        )

        for eye_position in eye_positions:

            ex = (
                x
                + face_shift
                + eye_position * r
            )

            ey = y - r * 0.13

            eye_width = r * 0.065

            eye_height = (
                r * 0.018
                if blink
                else r * 0.085
            )

            if emotion == "exhausted":

                eye_height *= 0.5

            draw.ellipse(
                (
                    ex - eye_width,
                    ey - eye_height,
                    ex + eye_width,
                    ey + eye_height
                ),
                fill=INK
            )

            if emotion in (
                "sad",
                "crying",
                "worried",
                "exhausted"
            ):

                self.draw_path(
                    draw,
                    [
                        (
                            ex - r * 0.10,
                            ey - r * 0.20
                        ),
                        (
                            ex + r * 0.10,
                            ey - r * 0.27
                        )
                    ],
                    max(2, outline // 2)
                )

            if emotion == "crying":

                phase = (
                    frame_index % 24
                ) / 24

                ty = (
                    ey + r * 0.15
                    + phase * r * 0.65
                )

                draw.ellipse(
                    (
                        ex - r * 0.035,
                        ty,
                        ex + r * 0.035,
                        ty + r * 0.14
                    ),
                    fill=TEAR
                )

        mx = x + face_shift

        if emotion in (
            "happy",
            "loving",
            "hopeful",
            "relieved"
        ):

            mouth = [
                (mx - r * 0.19, y + r * 0.28),
                (mx, y + r * 0.42),
                (mx + r * 0.19, y + r * 0.28)
            ]

        elif emotion in (
            "sad",
            "crying",
            "worried",
            "exhausted"
        ):

            mouth = [
                (mx - r * 0.17, y + r * 0.38),
                (mx, y + r * 0.25),
                (mx + r * 0.17, y + r * 0.38)
            ]

        else:

            mouth = [
                (mx - r * 0.15, y + r * 0.30),
                (mx + r * 0.15, y + r * 0.30)
            ]

        self.draw_path(
            draw,
            mouth,
            max(2, outline // 2)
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

        image = self.create_background(
            background
        )

        draw = ImageDraw.Draw(image)

        stroke = max(
            5,
            round(character_height * 0.017)
        )

        radius = max(
            22,
            character_height * 0.115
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

            shadow_x = sum(
                point[0]
                for point in feet
            ) / len(feet)

            shadow_y = (
                self.height * 0.80
            )

            overlay = Image.new(
                "RGBA",
                image.size,
                (0, 0, 0, 0)
            )

            shadow_draw = ImageDraw.Draw(
                overlay
            )

            shadow_draw.ellipse(
                (
                    shadow_x - radius * 1.3,
                    shadow_y - radius * 0.12,
                    shadow_x + radius * 1.3,
                    shadow_y + radius * 0.12
                ),
                fill=(0, 0, 0, 35)
            )

            image = Image.alpha_composite(
                image.convert("RGBA"),
                overlay
            ).convert("RGB")

            draw = ImageDraw.Draw(image)

        far = (
            "l" if facing >= 0 else "r"
        )

        near = (
            "r" if facing >= 0 else "l"
        )

        def leg(side, color):

            self.draw_chain(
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

        def arm(side, color):

            self.draw_chain(
                draw,
                pose,
                [
                    side + "clavicle",
                    side + "humerus",
                    side + "radius",
                    side + "wrist",
                    side + "hand"
                ],
                stroke * 0.85,
                color
            )

        far_color = (
            74, 68, 62
        )

        leg(far, far_color)
        arm(far, far_color)

        self.draw_chain(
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
            stroke * 1.10
        )

        leg(near, INK)

        head_position = pose.get(
            "head",
            root
        )

        neck_position = pose.get(
            "upperneck",
            head_position
        )

        head_center = (
            head_position[0],
            head_position[1]
            - radius * 0.30
        )

        self.draw_path(
            draw,
            [
                neck_position,
                head_center
            ],
            stroke
        )

        self.draw_head(
            draw,
            center=head_center,
            radius=radius,
            style=style,
            emotion=emotion,
            facing=facing,
            frame_index=frame_index
        )

        arm(near, INK)

        return image
