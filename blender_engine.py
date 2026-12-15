
import bpy
import math

from mathutils import Vector

FPS = 30
WIDTH = 1080
HEIGHT = 1920

INK = (0.025, 0.022, 0.020, 1)
SKIN = (0.95, 0.87, 0.73, 1)
WHITE = (1, 1, 1, 1)
TEAR = (0.18, 0.55, 0.95, 1)


def clamp(value, low, high):
    return max(low, min(high, value))


def smoothstep(value):
    value = clamp(value, 0, 1)
    return value * value * (3 - 2 * value)


def lerp(a, b, t):
    return a + (b - a) * t


def material(name, color):

    mat = bpy.data.materials.new(name)
    mat.use_nodes = True

    nodes = mat.node_tree.nodes
    nodes.clear()

    emission = nodes.new("ShaderNodeEmission")
    emission.inputs["Color"].default_value = color
    emission.inputs["Strength"].default_value = 1

    output = nodes.new("ShaderNodeOutputMaterial")

    mat.node_tree.links.new(
        emission.outputs[0],
        output.inputs["Surface"]
    )

    mat.diffuse_color = color

    return mat


def setup_scene():

    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)

    scene = bpy.context.scene

    if bpy.app.version >= (4, 2, 0):
        scene.render.engine = "BLENDER_EEVEE_NEXT"
    else:
        scene.render.engine = "BLENDER_EEVEE"

    scene.render.resolution_x = WIDTH
    scene.render.resolution_y = HEIGHT
    scene.render.resolution_percentage = 100
    scene.render.fps = FPS

    scene.view_settings.view_transform = "Standard"

    scene.world = bpy.data.worlds.new("World")
    scene.world.use_nodes = True

    scene.world.node_tree.nodes[
        "Background"
    ].inputs[0].default_value = (
        0.65, 0.59, 0.50, 1
    )

    bpy.ops.object.camera_add(
        location=(0, 0, 20)
    )

    camera = bpy.context.object
    camera.name = "MainCamera"

    camera.rotation_euler = (0, 0, 0)

    camera.data.type = "ORTHO"
    camera.data.ortho_scale = 12

    scene.camera = camera

    scene.render.image_settings.file_format = "PNG"
    scene.render.film_transparent = False

    print("Blender:", bpy.app.version_string)
    print("Engine:", scene.render.engine)

    return scene


def disk(
    name,
    radius,
    mat,
    location=(0, 0, 0)
):

    bpy.ops.mesh.primitive_circle_add(
        vertices=64,
        radius=radius,
        fill_type="NGON",
        location=location
    )

    obj = bpy.context.object
    obj.name = name

    obj.data.materials.append(mat)

    return obj


def line(name, points, thickness, mat):

    curve = bpy.data.curves.new(
        name,
        type="CURVE"
    )

    curve.dimensions = "3D"
    curve.resolution_u = 16
    curve.bevel_depth = thickness
    curve.bevel_resolution = 4
    curve.use_fill_caps = True

    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)

    for point, coordinates in zip(
        spline.points,
        points
    ):
        point.co = (*coordinates, 1)

    obj = bpy.data.objects.new(name, curve)

    bpy.context.collection.objects.link(obj)

    obj.data.materials.append(mat)

    return obj


def empty(name):

    obj = bpy.data.objects.new(name, None)

    bpy.context.collection.objects.link(obj)

    return obj


def set_line(obj, points, frame=None):

    spline = obj.data.splines[0]

    for point, coordinates in zip(
        spline.points,
        points
    ):

        point.co = (*coordinates, 1)

        if frame is not None:

            point.keyframe_insert(
                data_path="co",
                frame=frame
            )


def key_location(obj, location, frame):

    obj.location = location

    obj.keyframe_insert(
        data_path="location",
        frame=frame
    )


def key_scale(obj, scale, frame):

    obj.scale = scale

    obj.keyframe_insert(
        data_path="scale",
        frame=frame
    )


def key_rotation(obj, rotation, frame):

    obj.rotation_euler = rotation

    obj.keyframe_insert(
        data_path="rotation_euler",
        frame=frame
    )


def solve_joint(
    start,
    target,
    length_a,
    length_b,
    bend=1
):

    start = Vector(start)
    target = Vector(target)

    delta = target - start
    distance = delta.length

    if distance < 0.0001:

        direction = Vector((0, -1))
        distance = 0.0001

    else:

        direction = delta.normalized()

    distance = clamp(
        distance,
        abs(length_a - length_b) + 0.0001,
        length_a + length_b - 0.0001
    )

    end = start + direction * distance

    along = (
        length_a ** 2
        - length_b ** 2
        + distance ** 2
    ) / (2 * distance)

    height = math.sqrt(
        max(
            0,
            length_a ** 2 - along ** 2
        )
    )

    perpendicular = Vector((
        -direction.y,
        direction.x
    ))

    joint = (
        start
        + direction * along
        + perpendicular * height * bend
    )

    return tuple(joint), tuple(end)


def curved_points(a, b, c, z, count=9):

    a = Vector(a)
    b = Vector(b)
    c = Vector(c)

    result = []

    for index in range(count):

        t = index / (count - 1)

        p = (
            (1 - t) ** 2 * a
            + 2 * (1 - t) * t * b
            + t ** 2 * c
        )

        result.append(
            (p.x, p.y, z)
        )

    return result


def rounded_joint_points(a, b, c, z):

    a = Vector(a)
    b = Vector(b)
    c = Vector(c)

    before = b.lerp(a, 0.16)
    after = b.lerp(c, 0.16)

    middle = (
        before * 0.25
        + b * 0.50
        + after * 0.25
    )

    return [
        (*a, z),
        (*before, z),
        (*middle, z),
        (*after, z),
        (*c, z)
    ]


class Stickman:

    def __init__(
        self,
        name,
        style="short_hair",
        scale=1.0
    ):

        self.name = name
        self.style = style

        self.ink = material(
            name + "_Ink",
            INK
        )

        self.skin = material(
            name + "_Skin",
            SKIN
        )

        self.tear_material = material(
            name + "_Tears",
            TEAR
        )

        self.shadow_material = material(
            name + "_Shadow",
            (0.23, 0.18, 0.14, 1)
        )

        self.root = empty(
            name + "_Root"
        )

        self.root.scale = (
            scale, scale, scale
        )

        self.head_root = empty(
            name + "_HeadControl"
        )

        self.head_root.parent = self.root

        self.shadow = disk(
            name + "_Shadow",
            1,
            self.shadow_material
        )

        self.shadow.parent = self.root

        self.shadow.location = (
            0, -0.02, -0.18
        )

        self.shadow.scale = (
            0.48, 0.065, 1
        )

        self.body = self.make_line(
            "Body", 5, 0.068
        )

        self.left_arm = self.make_line(
            "LeftArm", 5, 0.060
        )

        self.right_arm = self.make_line(
            "RightArm", 5, 0.060
        )

        self.left_leg = self.make_line(
            "LeftLeg", 6, 0.065
        )

        self.right_leg = self.make_line(
            "RightLeg", 6, 0.065
        )

        self.hands = []

        for index in range(2):

            hand = disk(
                name + "_Hand",
                0.080,
                self.ink
            )

            hand.parent = self.root

            self.hands.append(hand)

        self.head_outline = disk(
            name + "_HeadOutline",
            0.49,
            self.ink
        )

        self.head_outline.parent = self.head_root
        self.head_outline.location.z = 0.10

        self.head = disk(
            name + "_Head",
            0.432,
            self.skin
        )

        self.head.parent = self.head_root
        self.head.location.z = 0.12

        self.eyes = []

        for side in (-1, 1):

            eye = disk(
                name + "_Eye",
                0.044,
                self.ink
            )

            eye.parent = self.head_root

            eye.location = (
                side * 0.14,
                0.065,
                0.16
            )

            self.eyes.append(eye)

        self.eyebrows = []

        for side in (-1, 1):

            brow = line(
                name + "_Eyebrow",
                [(0, 0, 0)] * 9,
                0.018,
                self.ink
            )

            brow.parent = self.head_root

            self.eyebrows.append(brow)

        self.mouth = line(
            name + "_Mouth",
            [(0, 0, 0)] * 9,
            0.022,
            self.ink
        )

        self.mouth.parent = self.head_root

        self.nose = line(
            name + "_Nose",
            [(0, 0, 0)] * 3,
            0.018,
            self.ink
        )

        self.nose.parent = self.head_root

        self.tears = []

        for side in (-1, 1):

            tear = disk(
                name + "_Tear",
                0.028,
                self.tear_material
            )

            tear.parent = self.head_root

            tear.location = (
                side * 0.14,
                -0.05,
                0.20
            )

            tear.scale = (0, 0, 0)

            self.tears.append(tear)

        self.create_hair()

    def make_line(
        self,
        name,
        count,
        thickness
    ):

        obj = line(
            self.name + "_" + name,
            [(0, 0, 0)] * count,
            thickness,
            self.ink
        )

        obj.parent = self.root

        return obj

    def create_hair(self):

        if self.style == "classic":
            return

        if self.style == "short_hair":

            points = [
                (-0.34, 0.27, 0.18),
                (-0.23, 0.43, 0.18),
                (-0.10, 0.37, 0.18),
                (0.04, 0.48, 0.18),
                (0.16, 0.38, 0.18),
                (0.30, 0.32, 0.18)
            ]

            hair = line(
                self.name + "_Hair",
                points,
                0.040,
                self.ink
            )

            hair.parent = self.head_root

        elif self.style == "long_hair":

            for side in (-1, 1):

                points = [
                    (0, 0.43, 0.18),
                    (side * 0.34, 0.30, 0.18),
                    (side * 0.46, 0.02, 0.18),
                    (side * 0.49, -0.30, 0.18),
                    (side * 0.45, -0.55, 0.18),
                    (side * 0.36, -0.68, 0.18)
                ]

                hair = line(
                    self.name + "_Hair",
                    points,
                    0.050,
                    self.ink
                )

                hair.parent = self.head_root

    def expression(
        self,
        emotion,
        frame,
        facing=0,
        blink=False,
        tear_phase=0,
        talking=0.0
    ):

        emotion = emotion.lower()

        facing = clamp(
            float(facing),
            -1,
            1
        )

        profile = abs(facing)

        face_shift = facing * 0.16

        mouth_center = -0.15
        mouth_edge = -0.15

        if emotion in (
            "happy",
            "loving",
            "hopeful",
            "relieved",
            "smiling"
        ):

            mouth_center = -0.25
            mouth_edge = -0.11

        elif emotion in (
            "sad",
            "crying",
            "worried",
            "exhausted"
        ):

            mouth_center = -0.08
            mouth_edge = -0.19

        elif emotion == "angry":

            mouth_center = -0.12
            mouth_edge = -0.18

        mouth_center -= (
            clamp(talking, 0, 1) * 0.07
        )

        mouth_width = lerp(
            0.13, 0.075, profile
        )

        set_line(
            self.mouth,
            curved_points(
                (
                    face_shift - mouth_width,
                    mouth_edge
                ),
                (
                    face_shift,
                    mouth_center
                ),
                (
                    face_shift + mouth_width,
                    mouth_edge
                ),
                0.21
            ),
            frame
        )

        for index, eye in enumerate(
            self.eyes
        ):

            side = -1 if index == 0 else 1

            eye_x = (
                side * lerp(0.14, 0.07, profile)
                + face_shift
            )

            eye_height = 1.0

            if emotion == "exhausted":
                eye_height = 0.40

            elif emotion == "sad":
                eye_height = 0.70

            elif emotion == "worried":
                eye_height = 1.15

            if blink:
                eye_height = 0.08

            far_eye = (
                facing * side < 0
            )

            visibility = (
                1 - profile
                if far_eye
                else 1
            )

            key_location(
                eye,
                (eye_x, 0.065, 0.22),
                frame
            )

            key_scale(
                eye,
                (
                    visibility,
                    eye_height * visibility,
                    visibility
                ),
                frame
            )

            brow = self.eyebrows[index]

            slope = 0

            if emotion in (
                "sad",
                "crying",
                "worried"
            ):

                slope = -side * 0.055

            elif emotion == "angry":

                slope = side * 0.055

            brow_width = 0.065 * visibility

            set_line(
                brow,
                curved_points(
                    (
                        eye_x - brow_width,
                        0.18 - slope
                    ),
                    (
                        eye_x,
                        0.20
                    ),
                    (
                        eye_x + brow_width,
                        0.18 + slope
                    ),
                    0.22
                ),
                frame
            )

            key_scale(
                brow,
                (
                    1,
                    1,
                    1
                ) if visibility > 0.01 else (
                    0, 0, 0
                ),
                frame
            )

        nose_x = facing * 0.23

        set_line(
            self.nose,
            [
                (nose_x, 0.035, 0.22),
                (
                    nose_x + facing * 0.10,
                    -0.035,
                    0.22
                ),
                (nose_x, -0.065, 0.22)
            ],
            frame
        )

        key_scale(
            self.nose,
            (1, 1, 1) if profile > 0.15
            else (0, 0, 0),
            frame
        )

        for index, tear in enumerate(
            self.tears
        ):

            side = -1 if index == 0 else 1

            far_eye = facing * side < 0

            visible = (
                emotion == "crying"
                and not (
                    far_eye and profile > 0.8
                )
            )

            if visible:

                phase = (
                    tear_phase + index * 0.45
                ) % 1.0

                key_location(
                    tear,
                    (
                        side * lerp(
                            0.14, 0.07, profile
                        ) + face_shift,
                        -0.02 - phase * 0.39,
                        0.24
                    ),
                    frame
                )

                key_scale(
                    tear,
                    (0.8, 1.5, 1),
                    frame
                )

            else:

                key_scale(
                    tear,
                    (0, 0, 0),
                    frame
                )

    def pose(
        self,
        frame,
        position=(0, -3.5),
        hip=(0, 1.55),
        shoulder=(0, 2.65),
        left_hand=(-0.55, 1.65),
        right_hand=(0.55, 1.65),
        left_foot=(-0.23, 0.07),
        right_foot=(0.23, 0.07),
        head_tilt=0,
        emotion="neutral",
        facing=0,
        blink=False,
        tear_phase=0,
        talking=0.0,
        arms_front=False
    ):

        facing = clamp(
            float(facing),
            -1,
            1
        )

        profile = abs(facing)

        key_location(
            self.root,
            (
                position[0],
                position[1],
                0
            ),
            frame
        )

        hip = Vector(hip)
        shoulder = Vector(shoulder)

        set_line(
            self.body,
            curved_points(
                hip,
                hip.lerp(shoulder, 0.55),
                shoulder,
                0.05,
                count=5
            ),
            frame
        )

        for index, side, hand, arm in (
            (
                0, -1,
                left_hand,
                self.left_arm
            ),
            (
                1, 1,
                right_hand,
                self.right_arm
            )
        ):

            shoulder_width = lerp(
                0.16, 0.055, profile
            )

            start = (
                shoulder.x
                + side * shoulder_width,
                shoulder.y - 0.08
            )

            if profile > 0.5:

                bend = (
                    -1 if facing > 0
                    else 1
                )

            else:

                bend = side

            elbow, end = solve_joint(
                start,
                hand,
                0.65,
                0.65,
                bend=bend
            )

            near_arm = (
                side * facing >= 0
            )

            if arms_front:

                z = 0.62 if near_arm else 0.48

            else:

                z = 0.16 if near_arm else -0.08

            set_line(
                arm,
                rounded_joint_points(
                    start,
                    elbow,
                    end,
                    z
                ),
                frame
            )

            key_location(
                self.hands[index],
                (*end, z + 0.015),
                frame
            )

        for side, foot, leg in (
            (
                -1,
                left_foot,
                self.left_leg
            ),
            (
                1,
                right_foot,
                self.right_leg
            )
        ):

            hip_width = lerp(
                0.13, 0.045, profile
            )

            start = (
                hip.x + side * hip_width,
                hip.y
            )

            foot = (
                foot[0],
                max(0.07, foot[1])
            )

            if profile > 0.5:

                bend = (
                    1 if facing > 0
                    else -1
                )

            else:

                bend = -side

            knee, ankle = solve_joint(
                start,
                foot,
                0.84,
                0.84,
                bend=bend
            )

            toe_direction = (
                facing
                if profile > 0.3
                else side
            )

            toe = (
                ankle[0]
                + toe_direction * 0.19,
                ankle[1]
            )

            near_leg = (
                side * facing >= 0
            )

            z = (
                0.045
                if near_leg
                else -0.04
            )

            points = rounded_joint_points(
                start,
                knee,
                ankle,
                z
            )

            points.append(
                (*toe, z)
            )

            set_line(
                leg,
                points,
                frame
            )

        head_position = (
            shoulder.x + facing * 0.025,
            shoulder.y + 0.48,
            0.08
        )

        key_location(
            self.head_root,
            head_position,
            frame
        )

        key_rotation(
            self.head_root,
            (
                0,
                0,
                math.radians(head_tilt)
            ),
            frame
        )

        self.expression(
            emotion=emotion,
            frame=frame,
            facing=facing,
            blink=blink,
            tear_phase=tear_phase,
            talking=talking
        )


def create_floor(y=-3.5):

    mat = material(
        "FloorMaterial",
        (0.37, 0.30, 0.24, 1)
    )

    bpy.ops.mesh.primitive_plane_add(
        size=2,
        location=(0, y - 4, -0.5)
    )

    floor = bpy.context.object

    floor.name = "Floor"

    floor.scale = (
        10, 4, 1
    )

    floor.data.materials.append(mat)

    return floor


def create_chair(
    name,
    x,
    y=-3.5
):

    mat = material(
        name + "_Material",
        (0.20, 0.14, 0.10, 1)
    )

    segments = [
        [
            (x - 0.48, y + 0.90, -0.10),
            (x + 0.48, y + 0.90, -0.10)
        ],
        [
            (x - 0.40, y, -0.10),
            (x - 0.40, y + 0.90, -0.10)
        ],
        [
            (x + 0.40, y, -0.10),
            (x + 0.40, y + 0.90, -0.10)
        ],
        [
            (x - 0.48, y + 0.90, -0.10),
            (x - 0.48, y + 2.0, -0.10)
        ]
    ]

    parts = []

    for index, points in enumerate(
        segments
    ):

        parts.append(
            line(
                name + str(index),
                points,
                0.075,
                mat
            )
        )

    return parts


def configure_render(
    output_path,
    start_frame=1,
    end_frame=480
):

    scene = bpy.context.scene

    scene.frame_start = start_frame
    scene.frame_end = end_frame

    scene.render.filepath = output_path

    scene.render.image_settings.file_format = "PNG"

    return scene
