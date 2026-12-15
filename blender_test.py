
import bpy
import sys

from pathlib import Path

BASE = Path(__file__).resolve().parent

sys.path.insert(0, str(BASE))

from blender_engine import (
    setup_scene,
    Stickman,
    create_floor,
    create_chair,
    configure_render,
    material,
    line
)

from blender_motions import (
    walk,
    idle,
    sit_down,
    seated_crying,
    stand_up,
    hug
)

OUTPUT = BASE / "output" / "blender_frames"

OUTPUT.mkdir(
    parents=True,
    exist_ok=True
)

FPS = 30
GROUND = -3.5


def rectangle(
    name,
    x,
    y,
    width,
    height,
    color,
    z=-0.8
):

    mat = material(
        name + "_Material",
        color
    )

    bpy.ops.mesh.primitive_plane_add(
        size=2,
        location=(x, y, z)
    )

    obj = bpy.context.object

    obj.name = name

    obj.scale = (
        width / 2,
        height / 2,
        1
    )

    obj.data.materials.append(mat)

    return obj


def create_room():

    rectangle(
        "Wall",
        0,
        1.5,
        18,
        18,
        (0.68, 0.57, 0.43, 1)
    )

    create_floor(GROUND)

    rectangle(
        "WindowFrame",
        -1.8,
        2.4,
        2.1,
        2.8,
        (0.16, 0.12, 0.09, 1),
        -0.7
    )

    rectangle(
        "WindowGlass",
        -1.8,
        2.4,
        1.85,
        2.55,
        (0.24, 0.40, 0.53, 1),
        -0.6
    )

    window_mat = material(
        "WindowBars",
        (0.16, 0.12, 0.09, 1)
    )

    line(
        "WindowVertical",
        [
            (-1.8, 1.12, -0.5),
            (-1.8, 3.68, -0.5)
        ],
        0.045,
        window_mat
    )

    line(
        "WindowHorizontal",
        [
            (-2.72, 2.4, -0.5),
            (-0.88, 2.4, -0.5)
        ],
        0.045,
        window_mat
    )

    rectangle(
        "Rug",
        0,
        GROUND - 0.45,
        5.4,
        0.75,
        (0.42, 0.27, 0.19, 1),
        -0.3
    )

    create_chair(
        "Chair",
        x=-0.8,
        y=GROUND
    )


def set_visibility(
    character,
    visible,
    frame
):

    objects = [
        character.root
    ] + list(
        character.root.children_recursive
    )

    for obj in objects:

        obj.hide_render = not visible

        obj.keyframe_insert(
            data_path="hide_render",
            frame=frame
        )


def camera_key(
    camera,
    frame,
    x=0,
    y=0,
    zoom=8
):

    camera.location = (
        x,
        y,
        20
    )

    camera.data.ortho_scale = zoom

    camera.keyframe_insert(
        data_path="location",
        frame=frame
    )

    camera.data.keyframe_insert(
        data_path="ortho_scale",
        frame=frame
    )


def smooth_camera(camera):

    for owner in (camera, camera.data):

        animation = owner.animation_data

        if not animation:
            continue

        action = animation.action

        if not action:
            continue

        for curve in getattr(
            action, "fcurves", []
        ):

            for key in curve.keyframe_points:

                key.interpolation = "BEZIER"

                key.handle_left_type = (
                    "AUTO_CLAMPED"
                )

                key.handle_right_type = (
                    "AUTO_CLAMPED"
                )


def main():

    print("=" * 60)
    print("DarkPsychologyyy Blender V4.1 Test")
    print("=" * 60)

    scene = setup_scene()

    create_room()

    man = Stickman(
        name="MainCharacter",
        style="short_hair",
        scale=1.0
    )

    woman = Stickman(
        name="Partner",
        style="long_hair",
        scale=1.0
    )

    set_visibility(man, True, 1)

    set_visibility(woman, False, 1)
    set_visibility(woman, False, 240)
    set_visibility(woman, True, 241)

    # SCENE 1
    # 0-3 seconds
    # Grounded walking animation.

    print("Scene 1: Walking")

    walk(
        character=man,
        start_frame=1,
        end_frame=90,
        start_x=-2.6,
        end_x=-0.8,
        ground=GROUND,
        emotion="exhausted"
    )

    # SCENE 2
    # 3-4 seconds
    # Smooth sitting animation.

    print("Scene 2: Sitting down")

    sit_down(
        character=man,
        start_frame=91,
        end_frame=120,
        x=-0.8,
        ground=GROUND,
        facing=1,
        emotion="exhausted"
    )

    # SCENE 3 AND 4
    # Continuous crying animation.
    # No reset when partner enters.

    print("Scene 3: Continuous crying")

    seated_crying(
        character=man,
        start_frame=121,
        end_frame=300,
        x=-0.8,
        ground=GROUND,
        facing=1
    )

    # SCENE 4
    # 8-10 seconds
    # Partner walks toward him.

    print("Scene 4: Partner approaches")

    walk(
        character=woman,
        start_frame=241,
        end_frame=300,
        start_x=2.6,
        end_x=0.95,
        ground=GROUND,
        emotion="worried"
    )

    # SCENE 5
    # 10-12 seconds
    # Man lowers hands and stands.

    print("Scene 5: Standing up")

    stand_up(
        character=man,
        start_frame=301,
        end_frame=360,
        x=-0.8,
        ground=GROUND,
        facing=1
    )

    idle(
        character=woman,
        start_frame=301,
        end_frame=360,
        x=0.95,
        ground=GROUND,
        emotion="loving",
        facing=-1
    )

    # SCENE 6
    # 12-16 seconds
    # Controlled embrace.

    print("Scene 6: Hugging")

    hug(
        character_a=man,
        character_b=woman,
        start_frame=361,
        end_frame=480,
        center_x=0.075,
        ground=GROUND
    )

    # CAMERA ANIMATION

    camera = scene.camera

    camera_positions = [

        # Follow the walking character.
        (1, -2.0, -1.55, 7.8),
        (45, -1.7, -1.55, 7.8),
        (90, -0.8, -1.55, 7.2),

        # Sitting.
        (120, -0.65, -1.65, 6.5),

        # Emotional close-up.
        (150, -0.5, -1.35, 5.4),
        (210, -0.5, -1.25, 4.9),

        # Pull back before partner enters.
        (240, 0.75, -1.55, 8.8),

        # Follow both characters.
        (270, 0.45, -1.55, 8.0),
        (300, 0.1, -1.55, 7.2),

        # Standing up.
        (330, 0.075, -1.5, 7.0),
        (360, 0.075, -1.5, 6.8),

        # Embrace.
        (400, 0.075, -1.4, 6.4),
        (440, 0.075, -1.3, 5.9),
        (480, 0.075, -1.2, 5.5)
    ]

    for frame, x, y, zoom in camera_positions:

        camera_key(
            camera,
            frame=frame,
            x=x,
            y=y,
            zoom=zoom
        )

    smooth_camera(camera)

    configure_render(
        output_path=str(
            OUTPUT / "frame_"
        ),
        start_frame=1,
        end_frame=480
    )

    # Keep the first test at 540x960.
    # Production resolution: 1080x1920.

    scene.render.resolution_percentage = 50

    scene.render.fps = FPS

    scene.frame_set(1)

    print("Saving Blender project")

    bpy.ops.wm.save_as_mainfile(
        filepath=str(
            BASE / "output" / "blender_test.blend"
        )
    )

    print("Rendering 480 animation frames")

    bpy.ops.render.render(
        animation=True
    )

    print("=" * 60)
    print("BLENDER V4.1 TEST COMPLETED")
    print(f"Frames: {OUTPUT}")
    print("=" * 60)


if __name__ == "__main__":

    main()
