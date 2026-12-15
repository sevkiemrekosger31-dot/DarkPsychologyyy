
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

    print("Blender version:", bpy.app.version_string)
    print("Render engine:", scene.render.engine)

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

    return scene


def disk(name, radius, mat, location=(0, 0, 0)):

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


def smoothstep(value):

    value = max(0.0, min(1.0, value))

    return value * value * (3 - 2 * value)


def lerp(a, b, t):

    return a + (b - a) * t


def solve_joint(
    start,
    target,
    length_a,
    length_b,
    bend=1
):

    start = Vector(start)
    target = Vector(target)

    direction = target - start

    distance = direction.length

    if distance < 0.0001:

        direction = Vector((0, -1))
        distance = 0.0001

    else:

        direction.normalize()

    distance = max(
        abs(length_a - length_b) + 0.0001,
        min(
            length_a + length_b - 0.0001,
            distance
        )
    )

    end = start + direction * distance

    along = (
        length_a ** 2
        - length_b ** 2
        + distance ** 2
    ) / (2 * distance)

    height = math.sqrt(
        max(0, length_a ** 2 - along ** 2)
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
            name + "_Ink", INK
        )

        self.skin = material(
            name + "_Skin", SKIN
        )

        self.tear_material = material(
            name + "_Tears", TEAR
        )

        self.root = empty(name + "_Root")

        self.root.scale = (
            scale, scale, scale
        )

        self.head_root = empty(
            name + "_HeadControl"
        )

        self.head_root.parent = self.root

        self.body = self.make_line(
            "Body", 3, 0.075
        )

        self.left_arm = self.make_line(
            "LeftArm", 3, 0.065
        )

        self.right_arm = self.make_line(
            "RightArm", 3, 0.065
        )

        self.left_leg = self.make_line(
            "LeftLeg", 4, 0.070
        )

        self.right_leg = self.make_line(
            "RightLeg", 4, 0.070
        )

        self.head_outline = disk(
            name + "_HeadOutline",
            0.49,
            self.ink
        )

        self.head_outline.parent = self.head_root
        self.head_outline.location.z = 0.10

        self.head = disk(
            name + "_Head",
            0.425,
            self.skin
        )

        self.head.parent = self.head_root
        self.head.location.z = 0.12

        self.eyes = []

        for side in (-1, 1):

            eye = disk(
                name + "_Eye",
                0.045,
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
                [
                    (side * 0.14 - 0.06, 0.18, 0.17),
                    (side * 0.14 + 0.06, 0.18, 0.17)
                ],
                0.018,
                self.ink
            )

            brow.parent = self.head_root

            self.eyebrows.append(brow)

        self.mouth = line(
            name + "_Mouth",
            [
                (-0.12, -0.15, 0.17),
                (0, -0.15, 0.17),
                (0.12, -0.15, 0.17)
            ],
            0.025,
            self.ink
        )

        self.mouth.parent = self.head_root

        self.tears = []

        for side in (-1, 1):

            tear = disk(
                name + "_Tear",
                0.035,
                self.tear_material
            )

            tear.parent = self.head_root

            tear.location = (
                side * 0.14,
                -0.05,
                0.18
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
                (-0.23, 0.44, 0.18),
                (-0.10, 0.37, 0.18),
                (0.04, 0.48, 0.18),
                (0.16, 0.38, 0.18),
                (0.30, 0.32, 0.18)
            ]

            hair = line(
                self.name + "_Hair",
                points,
                0.045,
                self.ink
            )

            hair.parent = self.head_root

        elif self.style == "long_hair":

            for side in (-1, 1):

                hair = line(
                    self.name + "_Hair",
                    [
                        (0, 0.43, 0.18),
                        (side * 0.35, 0.30, 0.18),
                        (side * 0.46, -0.05, 0.18),
                        (side * 0.47, -0.45, 0.18),
                        (side * 0.39, -0.65, 0.18)
                    ],
                    0.055,
                    self.ink
                )

                hair.parent = self.head_root

    def expression(
        self,
        emotion,
        frame,
        facing=0,
        blink=False,
        tear_phase=0
    ):

        emotion = emotion.lower()

        mouth_center = -0.15
        mouth_edge = -0.15

        if emotion in (
            "happy",
            "loving",
            "hopeful",
            "relieved"
        ):

            mouth_center = -0.23
            mouth_edge = -0.12

        elif emotion in (
            "sad",
            "crying",
            "worried",
            "exhausted"
        ):

            mouth_center = -0.10
            mouth_edge = -0.20

        set_line(
            self.mouth,
            [
                (-0.12 + facing * 0.04, mouth_edge, 0.17),
                (facing * 0.04, mouth_center, 0.17),
                (0.12 + facing * 0.04, mouth_edge, 0.17)
            ],
            frame
        )

        for index, eye in enumerate(self.eyes):

            side = -1 if index == 0 else 1

            key_location(
                eye,
                (
                    side * 0.14 + facing * 0.07,
                    0.065,
                    0.16
                ),
                frame
            )

            eye_height = 1.0

            if emotion == "exhausted":
                eye_height = 0.45

            if emotion == "sad":
                eye_height = 0.75

            if blink:
                eye_height = 0.08

            key_scale(
                eye,
                (1, eye_height, 1),
                frame
            )

        for index, brow in enumerate(
            self.eyebrows
        ):

            side = -1 if index == 0 else 1

            x = side * 0.14 + facing * 0.05

            slope = 0

            if emotion in (
                "sad",
                "crying",
                "worried"
            ):

                slope = -side * 0.05

            elif emotion == "angry":

                slope = side * 0.05

            set_line(
                brow,
                [
                    (x - 0.065, 0.18 - slope, 0.17),
                    (x + 0.065, 0.18 + slope, 0.17)
                ],
                frame
            )

        for index, tear in enumerate(
            self.tears
        ):

            side = -1 if index == 0 else 1

            if emotion == "crying":

                phase = (
                    tear_phase + index * 0.4
                ) % 1.0

                key_location(
                    tear,
                    (
                        side * 0.14,
                        -0.02 - phase * 0.42,
                        0.19
                    ),
                    frame
                )

                key_scale(
                    tear,
                    (0.75, 1.5, 1),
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
        left_foot=(-0.23, 0.05),
        right_foot=(0.23, 0.05),
        head_tilt=0,
        emotion="neutral",
        facing=0,
        blink=False,
        tear_phase=0
    ):

        key_location(
            self.root,
            (position[0], position[1], 0),
            frame
        )

        hip = Vector(hip)
        shoulder = Vector(shoulder)

        chest = hip.lerp(
            shoulder,
            0.55
        )

        set_line(
            self.body,
            [
                (*hip, 0.03),
                (*chest, 0.03),
                (*shoulder, 0.03)
            ],
            frame
        )

        for side, hand, arm in (
            (-1, left_hand, self.left_arm),
            (1, right_hand, self.right_arm)
        ):

            start = (
                shoulder.x + side * 0.12,
                shoulder.y - 0.08
            )

            elbow, end = solve_joint(
                start,
                hand,
                0.65,
                0.65,
                bend=side
            )

            set_line(
                arm,
                [
                    (*start, 0.05),
                    (*elbow, 0.05),
                    (*end, 0.05)
                ],
                frame
            )

        for side, foot, leg in (
            (-1, left_foot, self.left_leg),
            (1, right_foot, self.right_leg)
        ):

            start = (
                hip.x + side * 0.09,
                hip.y
            )

            knee, ankle = solve_joint(
                start,
                foot,
                0.82,
                0.82,
                bend=-side
            )

            toe = (
                ankle[0] + (
                    facing * 0.20
                    if facing
                    else side * 0.15
                ),
                ankle[1]
            )

            set_line(
                leg,
                [
                    (*start, 0.02),
                    (*knee, 0.02),
                    (*ankle, 0.02),
                    (*toe, 0.02)
                ],
                frame
            )

        key_location(
            self.head_root,
            (
                shoulder.x,
                shoulder.y + 0.48,
                0.08
            ),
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
            tear_phase=tear_phase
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

    floor.scale = (10, 4, 1)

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

    parts = []

    segments = [
        [(x - 0.48, y + 0.90, -0.10),
         (x + 0.48, y + 0.90, -0.10)],

        [(x - 0.40, y, -0.10),
         (x - 0.40, y + 0.90, -0.10)],

        [(x + 0.40, y, -0.10),
         (x + 0.40, y + 0.90, -0.10)],

        [(x - 0.48, y + 0.90, -0.10),
         (x - 0.48, y + 2.0, -0.10)]
    ]

    for index, points in enumerate(segments):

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
