
import bpy
import sys
import math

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
        14,
        15,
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
        4.8,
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
    zoom=12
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


def main():

    print("=" * 60)
    print("DarkPsychologyyy Blender V4 Test")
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
    # Exhausted man walks toward chair.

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
    # Man sits down.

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

    # SCENE 3
    # 4-8 seconds
    # Man cries while sitting.

    print("Scene 3: Crying")

    seated_crying(
        character=man,
        start_frame=121,
        end_frame=240,
        x=-0.8,
        ground=GROUND,
        facing=1
    )

    # SCENE 4
    # 8-10 seconds
    # Partner approaches.

    print("Scene 4: Partner approaches")

    seated_crying(
        character=man,
        start_frame=241,
        end_frame=300,
        x=-0.8,
        ground=GROUND,
        facing=1
    )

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
    # Man stands up.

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
    # Emotional embrace.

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

    camera_key(
        camera,
        frame=1,
        x=0,
        y=-0.7,
        zoom=7.2
    )

    camera_key(
        camera,
        frame=90,
        x=-0.6,
        y=-0.7,
        zoom=7.2
    )

    camera_key(
        camera,
        frame=120,
        x=-0.5,
        y=-1.0,
        zoom=6.5
    )

    camera_key(
        camera,
        frame=240,
        x=-0.5,
        y=-1.0,
        zoom=5.5
    )

    camera_key(
        camera,
        frame=300,
        x=0,
        y=-0.7,
        zoom=7.2
    )

    camera_key(
        camera,
        frame=360,
        x=0,
        y=-0.6,
        zoom=7.2
    )

    camera_key(
        camera,
        frame=480,
        x=0.075,
        y=-0.4,
        zoom=5.8
    )

    configure_render(
        output_path=str(OUTPUT / "frame_"),
        start_frame=1,
        end_frame=480
    )

    # Reduced resolution for the first test.
    # Production will use full 1080x1920.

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
    print("BLENDER V4 TEST COMPLETED")
    print(f"Frames: {OUTPUT}")
    print("=" * 60)


if __name__ == "__main__":

    main()
