
import math

from blender_engine import smoothstep, lerp

FPS = 30
FOOT_Y = 0.07


def clamp(value, low=0.0, high=1.0):
    return max(low, min(high, value))


def progress(frame, start, end):
    return clamp(
        (frame - start) / max(1, end - start)
    )


def blink_at(frame):
    return frame % 103 in (0, 1, 2)


def breath_at(frame, strength=0.018):
    return math.sin(
        frame / FPS * 2.1
    ) * strength


def mix_point(a, b, t):
    return (
        lerp(a[0], b[0], t),
        lerp(a[1], b[1], t)
    )


def planted_foot(
    distance,
    stride,
    offset,
    direction
):

    cycle = distance / stride + offset

    index = math.floor(cycle)
    phase = cycle - index

    stance = 0.62

    anchor = (
        index - offset + stance / 2
    ) * stride

    if phase < stance:

        foot_world = anchor
        lift = 0.0

    else:

        swing = (
            (phase - stance)
            / (1 - stance)
        )

        foot_world = lerp(
            anchor,
            anchor + stride,
            smoothstep(swing)
        )

        lift = (
            math.sin(math.pi * swing)
            * 0.19
        )

    return (
        direction * (foot_world - distance),
        FOOT_Y + lift
    )


def walk(
    character,
    start_frame,
    end_frame,
    start_x,
    end_x,
    ground=-3.5,
    emotion="exhausted"
):

    direction = (
        1 if end_x >= start_x else -1
    )

    total_distance = abs(
        end_x - start_x
    )

    tired = emotion in (
        "sad",
        "exhausted",
        "crying"
    )

    stride = 0.72 if tired else 0.88

    for frame in range(
        start_frame,
        end_frame + 1
    ):

        t = progress(
            frame,
            start_frame,
            end_frame
        )

        travel = smoothstep(t)

        distance = (
            total_distance * travel
        )

        x = (
            start_x
            + direction * distance
        )

        left_foot = planted_foot(
            distance,
            stride,
            0.0,
            direction
        )

        right_foot = planted_foot(
            distance,
            stride,
            0.5,
            direction
        )

        stop = smoothstep(
            (t - 0.88) / 0.12
        )

        left_foot = mix_point(
            left_foot,
            (-0.16, FOOT_Y),
            stop
        )

        right_foot = mix_point(
            right_foot,
            (0.18, FOOT_Y),
            stop
        )

        phase = (
            distance / stride
            * math.tau
        )

        swing = (
            math.sin(phase)
            * (1 - stop)
        )

        hip_y = (
            1.49
            + abs(math.sin(phase))
            * 0.025
            * (1 - stop)
        )

        lean = (
            0.15 if tired else 0.07
        )

        shoulder_y = (
            hip_y
            + (0.96 if tired else 1.06)
        )

        arm_swing = (
            0.20 if tired else 0.35
        )

        character.pose(
            frame=frame,
            position=(x, ground),

            hip=(0, hip_y),

            shoulder=(
                direction * lean,
                shoulder_y
            ),

            left_hand=(
                -direction * swing * arm_swing
                - 0.10,
                1.47 + abs(swing) * 0.05
            ),

            right_hand=(
                direction * swing * arm_swing
                + 0.10,
                1.49 + abs(swing) * 0.05
            ),

            left_foot=left_foot,
            right_foot=right_foot,

            head_tilt=(
                -direction * (14 if tired else 4)
            ),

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

    tired = emotion in (
        "sad",
        "exhausted",
        "crying"
    )

    for frame in range(
        start_frame,
        end_frame + 1
    ):

        breath = breath_at(frame)

        shoulder_y = (
            2.45 if tired else 2.56
        ) + breath

        character.pose(
            frame=frame,
            position=(x, ground),

            hip=(0, 1.49),

            shoulder=(
                facing * 0.07,
                shoulder_y
            ),

            left_hand=(-0.29, 1.47),
            right_hand=(0.29, 1.47),

            left_foot=(-0.16, FOOT_Y),
            right_foot=(0.18, FOOT_Y),

            head_tilt=(
                -facing * 12 if tired else 0
            ),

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

    for frame in range(
        start_frame,
        end_frame + 1
    ):

        t = smoothstep(
            progress(
                frame,
                start_frame,
                end_frame
            )
        )

        hip_y = lerp(
            1.49, 0.98, t
        )

        hip_x = lerp(
            0, -facing * 0.12, t
        )

        lean = (
            math.sin(t * math.pi)
            * 0.20
        )

        shoulder_x = (
            facing
            * (lerp(0.15, 0.28, t) + lean)
        )

        shoulder_y = (
            hip_y
            + lerp(0.96, 0.87, t)
        )

        character.pose(
            frame=frame,
            position=(x, ground),

            hip=(hip_x, hip_y),

            shoulder=(
                shoulder_x,
                shoulder_y
            ),

            left_hand=mix_point(
                (-0.29, 1.47),
                (facing * 0.46, 1.08),
                t
            ),

            right_hand=mix_point(
                (0.29, 1.47),
                (facing * 0.63, 1.10),
                t
            ),

            left_foot=mix_point(
                (-0.16, FOOT_Y),
                (facing * 0.48, FOOT_Y),
                smoothstep(t / 0.30)
            ),

            right_foot=mix_point(
                (0.18, FOOT_Y),
                (facing * 0.68, FOOT_Y),
                smoothstep(t / 0.30)
            ),

            head_tilt=lerp(
                -facing * 14,
                -facing * 22,
                t
            ),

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

    for frame in range(
        start_frame,
        end_frame + 1
    ):

        elapsed = (
            frame - start_frame
        ) / FPS

        raise_hands = smoothstep(
            elapsed / 0.85
        )

        tremble = (
            math.sin(frame / FPS * 12)
            * 0.018
            * raise_hands
        )

        breath = (
            math.sin(frame / FPS * 3.5)
            * 0.027
        )

        shoulder_x = (
            facing * 0.28
            + tremble
        )

        shoulder_y = (
            1.85 + breath
        )

        head_x = (
            shoulder_x
            + facing * 0.025
        )

        head_y = (
            shoulder_y + 0.48
        )

        character.pose(
            frame=frame,
            position=(x, ground),

            hip=(-facing * 0.12, 0.98),

            shoulder=(
                shoulder_x,
                shoulder_y
            ),

            left_hand=mix_point(
                (facing * 0.46, 1.08),
                (
                    head_x - 0.16,
                    head_y - 0.04
                ),
                raise_hands
            ),

            right_hand=mix_point(
                (facing * 0.63, 1.10),
                (
                    head_x + 0.20,
                    head_y - 0.08
                ),
                raise_hands
            ),

            left_foot=(
                facing * 0.48,
                FOOT_Y
            ),

            right_foot=(
                facing * 0.68,
                FOOT_Y
            ),

            head_tilt=(
                -facing * 24
                + tremble * 25
            ),

            emotion="crying",
            facing=facing,
            blink=blink_at(frame),
            tear_phase=frame / FPS * 0.7,

            arms_front=True
        )


def stand_up(
    character,
    start_frame,
    end_frame,
    x,
    ground=-3.5,
    facing=1
):

    for frame in range(
        start_frame,
        end_frame + 1
    ):

        t = progress(
            frame,
            start_frame,
            end_frame
        )

        release = smoothstep(
            t / 0.22
        )

        rise = smoothstep(
            (t - 0.18) / 0.82
        )

        hip_y = lerp(
            0.98, 1.49, rise
        )

        hip_x = lerp(
            -facing * 0.12,
            0,
            rise
        )

        lean = (
            math.sin(rise * math.pi)
            * 0.24
        )

        shoulder_x = (
            facing
            * (lerp(0.28, 0.07, rise) + lean)
        )

        shoulder_y = (
            hip_y
            + lerp(0.87, 1.06, rise)
        )

        left_hand = mix_point(
            (facing * 0.28 - 0.16, 2.29),
            (facing * 0.46, 1.08),
            release
        )

        right_hand = mix_point(
            (facing * 0.28 + 0.20, 2.25),
            (facing * 0.63, 1.10),
            release
        )

        left_hand = mix_point(
            left_hand,
            (-0.29, 1.47),
            rise
        )

        right_hand = mix_point(
            right_hand,
            (0.29, 1.47),
            rise
        )

        character.pose(
            frame=frame,
            position=(x, ground),

            hip=(hip_x, hip_y),

            shoulder=(
                shoulder_x,
                shoulder_y
            ),

            left_hand=left_hand,
            right_hand=right_hand,

            left_foot=mix_point(
                (facing * 0.48, FOOT_Y),
                (-0.16, FOOT_Y),
                smoothstep(
                    (t - 0.72) / 0.28
                )
            ),

            right_foot=mix_point(
                (facing * 0.68, FOOT_Y),
                (0.18, FOOT_Y),
                smoothstep(
                    (t - 0.72) / 0.28
                )
            ),

            head_tilt=lerp(
                -facing * 24,
                0,
                rise
            ),

            emotion=(
                "sad"
                if t < 0.65
                else "hopeful"
            ),

            facing=facing,
            blink=blink_at(frame),

            arms_front=True
        )


def hug(
    character_a,
    character_b,
    start_frame,
    end_frame,
    center_x=0,
    ground=-3.5
):

    for frame in range(
        start_frame,
        end_frame + 1
    ):

        t = progress(
            frame,
            start_frame,
            end_frame
        )

        approach = smoothstep(
            t / 0.40
        )

        embrace = smoothstep(
            (t - 0.20) / 0.35
        )

        separation = lerp(
            0.875,
            0.53,
            approach
        )

        for character, side in (
            (character_a, -1),
            (character_b, 1)
        ):

            facing = -side

            x = (
                center_x
                + side * separation
            )

            breath = (
                math.sin(frame / FPS * 2.0)
                * 0.012
                * embrace
            )

            travel = (
                0.875 - separation
            )

            planted = (
                -facing * travel
            )

            step = smoothstep(
                (t - 0.15) / 0.25
            )

            lift = (
                math.sin(step * math.pi)
                * 0.13
            )

            left_foot = (
                -0.16 + planted * (1 - step),
                FOOT_Y
            )

            right_foot = (
                0.18 + planted * (1 - step),
                FOOT_Y + lift
            )

            if side == -1:

                left_target = (
                    facing * 0.88,
                    2.28
                )

                right_target = (
                    facing * 0.74,
                    1.97
                )

            else:

                left_target = (
                    facing * 0.74,
                    1.97
                )

                right_target = (
                    facing * 0.88,
                    2.28
                )

            character.pose(
                frame=frame,
                position=(x, ground),

                hip=(0, 1.49),

                shoulder=(
                    facing * 0.045 * embrace,
                    2.55 + breath
                ),

                left_hand=mix_point(
                    (-0.29, 1.47),
                    left_target,
                    embrace
                ),

                right_hand=mix_point(
                    (0.29, 1.47),
                    right_target,
                    embrace
                ),

                left_foot=left_foot,
                right_foot=right_foot,

                head_tilt=(
                    -facing * 9 * embrace
                ),

                emotion=(
                    "worried"
                    if t < 0.25
                    else "loving"
                ),

                facing=(
                    facing
                    * lerp(1.0, 0.65, embrace)
                ),

                blink=(
                    blink_at(frame)
                    or t > 0.72
                ),

                arms_front=True
            )
