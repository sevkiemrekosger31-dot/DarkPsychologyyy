
import math

from blender_engine import smoothstep, lerp

FPS = 30


def blink_at(frame):

    return frame % 97 in (0, 1, 2)


def walk(
    character,
    start_frame,
    end_frame,
    start_x,
    end_x,
    ground=-3.5,
    emotion="exhausted"
):

    direction = 1 if end_x >= start_x else -1

    distance = abs(end_x - start_x)

    steps = max(1, round(distance / 0.65))

    for frame in range(start_frame, end_frame + 1):

        t = (frame - start_frame) / max(
            1, end_frame - start_frame
        )

        x = lerp(start_x, end_x, t)

        phase = t * steps * math.pi

        swing = math.sin(phase)

        left_x = direction * swing * 0.32
        right_x = -left_x

        left_y = max(
            0, math.cos(phase)
        ) * 0.18

        right_y = max(
            0, -math.cos(phase)
        ) * 0.18

        tired = emotion in (
            "sad", "exhausted", "crying"
        )

        hip_y = (
            1.48
            + abs(math.sin(phase)) * 0.035
        )

        shoulder_y = (
            hip_y + (0.96 if tired else 1.08)
        )

        character.pose(
            frame=frame,
            position=(x, ground),
            hip=(0, hip_y),
            shoulder=(
                direction * (0.15 if tired else 0.06),
                shoulder_y
            ),
            left_hand=(
                -direction * swing * 0.40 - 0.15,
                1.65
            ),
            right_hand=(
                direction * swing * 0.40 + 0.15,
                1.65
            ),
            left_foot=(left_x, left_y + 0.07),
            right_foot=(right_x, right_y + 0.07),
            head_tilt=-direction * (12 if tired else 3),
            emotion=emotion,
            facing=direction,
            blink=blink_at(frame)
        )


def idle(
    character,
    start_frame,
    end_frame,
    x,
    ground=-3.5,
    emotion="neutral",
    facing=0
):

    for frame in range(start_frame, end_frame + 1):

        breath = math.sin(
            frame / FPS * 2.2
        ) * 0.025

        tired = emotion in (
            "sad", "exhausted", "crying"
        )

        character.pose(
            frame=frame,
            position=(x, ground),
            hip=(0, 1.50),
            shoulder=(
                facing * 0.10,
                2.45 + breath if tired else 2.60 + breath
            ),
            head_tilt=-facing * 10 if tired else 0,
            emotion=emotion,
            facing=facing,
            blink=blink_at(frame)
        )


def sit_down(
    character,
    start_frame,
    end_frame,
    x,
    ground=-3.5,
    facing=1,
    emotion="exhausted"
):

    for frame in range(start_frame, end_frame + 1):

        t = smoothstep(
            (frame - start_frame)
            / max(1, end_frame - start_frame)
        )

        hip_y = lerp(1.50, 0.98, t)

        hip_x = lerp(0, -facing * 0.10, t)

        shoulder_x = lerp(
            0, facing * 0.28, t
        )

        character.pose(
            frame=frame,
            position=(x, ground),
            hip=(hip_x, hip_y),
            shoulder=(
                shoulder_x,
                hip_y + lerp(1.08, 0.90, t)
            ),
            left_hand=(
                facing * lerp(0.15, 0.55, t),
                lerp(1.65, 1.05, t)
            ),
            right_hand=(
                facing * lerp(0.30, 0.65, t),
                lerp(1.65, 1.10, t)
            ),
            left_foot=(facing * 0.45, 0.07),
            right_foot=(facing * 0.70, 0.07),
            head_tilt=-facing * 18 * t,
            emotion=emotion,
            facing=facing,
            blink=blink_at(frame)
        )


def seated_crying(
    character,
    start_frame,
    end_frame,
    x,
    ground=-3.5,
    facing=1
):

    for frame in range(start_frame, end_frame + 1):

        elapsed = (frame - start_frame) / FPS

        tremble = math.sin(
            elapsed * 15
        ) * 0.025

        breath = math.sin(
            elapsed * 3
        ) * 0.035

        raise_hands = smoothstep(
            elapsed / 0.7
        )

        character.pose(
            frame=frame,
            position=(x, ground),
            hip=(-facing * 0.10, 0.98),
            shoulder=(
                facing * 0.32 + tremble,
                1.85 + breath
            ),
            left_hand=(
                facing * lerp(
                    0.55, 0.18, raise_hands
                ),
                lerp(1.05, 2.25, raise_hands)
            ),
            right_hand=(
                facing * lerp(
                    0.65, 0.52, raise_hands
                ),
                lerp(1.10, 2.25, raise_hands)
            ),
            left_foot=(facing * 0.45, 0.07),
            right_foot=(facing * 0.70, 0.07),
            head_tilt=-facing * 25,
            emotion="crying",
            facing=facing,
            blink=blink_at(frame),
            tear_phase=elapsed * 0.8
        )


def stand_up(
    character,
    start_frame,
    end_frame,
    x,
    ground=-3.5,
    facing=1
):

    for frame in range(start_frame, end_frame + 1):

        t = smoothstep(
            (frame - start_frame)
            / max(1, end_frame - start_frame)
        )

        hip_y = lerp(0.98, 1.50, t)

        lean = math.sin(
            t * math.pi
        ) * 0.30

        character.pose(
            frame=frame,
            position=(x, ground),
            hip=(
                lerp(-facing * 0.10, 0, t),
                hip_y
            ),
            shoulder=(
                facing * (0.28 * (1 - t) + lean),
                hip_y + lerp(0.90, 1.08, t)
            ),
            left_hand=(
                lerp(facing * 0.55, -0.40, t),
                lerp(1.05, 1.65, t)
            ),
            right_hand=(
                lerp(facing * 0.65, 0.40, t),
                lerp(1.10, 1.65, t)
            ),
            left_foot=(
                lerp(facing * 0.45, -0.23, t),
                0.07
            ),
            right_foot=(
                lerp(facing * 0.70, 0.23, t),
                0.07
            ),
            head_tilt=lerp(
                -facing * 20, 0, t
            ),
            emotion="sad" if t < 0.5 else "hopeful",
            facing=facing,
            blink=blink_at(frame)
        )


def hug(
    character_a,
    character_b,
    start_frame,
    end_frame,
    center_x=0,
    ground=-3.5
):

    for frame in range(start_frame, end_frame + 1):

        t = (
            (frame - start_frame)
            / max(1, end_frame - start_frame)
        )

        approach = smoothstep(t / 0.45)

        embrace = smoothstep(
            (t - 0.20) / 0.40
        )

        separation = lerp(
            0.95, 0.48, approach
        )

        sway = (
            math.sin(t * math.pi * 2)
            * 0.025
            * embrace
        )

        for character, side in (
            (character_a, -1),
            (character_b, 1)
        ):

            facing = -side

            x = (
                center_x
                + side * separation
                + sway
            )

            character.pose(
                frame=frame,
                position=(x, ground),
                hip=(0, 1.50),
                shoulder=(
                    facing * 0.10 * embrace,
                    2.55
                ),
                left_hand=(
                    lerp(
                        -0.40,
                        facing * 0.65,
                        embrace
                    ),
                    lerp(1.65, 2.25, embrace)
                ),
                right_hand=(
                    lerp(
                        0.40,
                        facing * 0.78,
                        embrace
                    ),
                    lerp(1.65, 2.05, embrace)
                ),
                left_foot=(-0.23, 0.07),
                right_foot=(0.23, 0.07),
                head_tilt=-facing * 12 * embrace,
                emotion=(
                    "worried"
                    if t < 0.25
                    else "loving"
                ),
                facing=facing,
                blink=(
                    blink_at(frame)
                    or t > 0.65
                )
            )
