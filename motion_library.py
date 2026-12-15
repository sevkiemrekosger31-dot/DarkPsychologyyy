
import json
import math
import re
from pathlib import Path

import numpy as np


BASE = Path(__file__).resolve().parent
MOTION_DIR = BASE / "motions"
CACHE_DIR = BASE / "motion_cache"

MOTION_DIR.mkdir(exist_ok=True)
CACHE_DIR.mkdir(exist_ok=True)


def rotation_matrix(axis, angle):

    angle = math.radians(angle)

    c = math.cos(angle)
    s = math.sin(angle)

    if axis.lower() == "x":
        return np.array([
            [1, 0, 0],
            [0, c, -s],
            [0, s, c]
        ])

    if axis.lower() == "y":
        return np.array([
            [c, 0, s],
            [0, 1, 0],
            [-s, 0, c]
        ])

    if axis.lower() == "z":
        return np.array([
            [c, -s, 0],
            [s, c, 0],
            [0, 0, 1]
        ])

    raise ValueError(
        f"Unknown rotation axis: {axis}"
    )


def euler_matrix(angles, order="XYZ"):

    result = np.eye(3)

    for axis in order:

        index = "XYZ".index(
            axis.upper()
        )

        result = (
            rotation_matrix(
                axis,
                angles[index]
            ) @ result
        )

    return result


def read_asf(path):

    path = Path(path)

    if not path.exists():
        raise FileNotFoundError(path)

    content = path.read_text(
        encoding="utf-8",
        errors="ignore"
    )

    content = re.sub(
        r"#.*",
        "",
        content
    )

    skeleton = {
        "bones": {},
        "hierarchy": {},
        "root": {
            "order": [
                "TX", "TY", "TZ",
                "RX", "RY", "RZ"
            ],
            "axis": "XYZ",
            "position": [0, 0, 0],
            "orientation": [0, 0, 0]
        }
    }

    root_section = re.search(
        r":root\s+(.*?)(?=\n:)",
        content,
        re.S
    )

    if root_section:

        for line in root_section.group(1).splitlines():

            parts = line.strip().split()

            if not parts:
                continue

            key = parts[0].lower()

            if key == "order":
                skeleton["root"]["order"] = parts[1:]

            elif key == "axis":
                skeleton["root"]["axis"] = parts[1]

            elif key in ("position", "orientation"):
                skeleton["root"][key] = [
                    float(v) for v in parts[1:4]
                ]

    bone_section = re.search(
        r":bonedata\s+(.*?):hierarchy",
        content,
        re.S
    )

    if not bone_section:
        raise ValueError("ASF bone data missing")

    blocks = re.findall(
        r"\bbegin\b(.*?)\bend\b",
        bone_section.group(1),
        re.S
    )

    for block in blocks:

        bone = {
            "name": "",
            "direction": [0, 0, 0],
            "length": 0,
            "axis": [0, 0, 0],
            "axis_order": "XYZ",
            "dof": []
        }

        for line in block.splitlines():

            parts = line.strip().split()

            if not parts:
                continue

            key = parts[0].lower()

            if key == "name":
                bone["name"] = parts[1]

            elif key == "direction":
                bone["direction"] = [
                    float(v) for v in parts[1:4]
                ]

            elif key == "length":
                bone["length"] = float(parts[1])

            elif key == "axis":
                bone["axis"] = [
                    float(v) for v in parts[1:4]
                ]

                if len(parts) > 4:
                    bone["axis_order"] = parts[4]

            elif key == "dof":
                bone["dof"] = parts[1:]

        if bone["name"]:

            skeleton["bones"][
                bone["name"]
            ] = bone

    hierarchy = content.split(
        ":hierarchy", 1
    )[1]

    for line in hierarchy.splitlines():

        parts = line.strip().split()

        if not parts:
            continue

        if parts[0] in ("begin", "end"):
            continue

        if len(parts) > 1:

            skeleton["hierarchy"][
                parts[0]
            ] = parts[1:]

    return skeleton


def read_amc(path):

    path = Path(path)

    if not path.exists():
        raise FileNotFoundError(path)

    frames = []
    current = None

    for line in path.read_text(
        encoding="utf-8",
        errors="ignore"
    ).splitlines():

        line = line.strip()

        if not line:
            continue

        if line.startswith(("#", ":")):
            continue

        if line.isdigit():

            if current is not None:
                frames.append(current)

            current = {
                "frame": int(line),
                "joints": {}
            }

            continue

        if current is None:
            continue

        parts = line.split()

        current["joints"][
            parts[0]
        ] = [
            float(v) for v in parts[1:]
        ]

    if current is not None:
        frames.append(current)

    if not frames:
        raise ValueError("AMC contains no frames")

    return frames


def calculate_pose(skeleton, frame):

    joints = frame["joints"]

    root_config = skeleton["root"]

    root_values = joints.get(
        "root", [0] * 6
    )

    channels = dict(zip(
        root_config["order"],
        root_values
    ))

    root_position = np.array(
        root_config["position"],
        dtype=float
    ) + np.array([
        channels.get("TX", 0),
        channels.get("TY", 0),
        channels.get("TZ", 0)
    ])

    root_angles = [
        channels.get("RX", 0),
        channels.get("RY", 0),
        channels.get("RZ", 0)
    ]

    root_rotation = (
        euler_matrix(
            root_config["orientation"],
            root_config["axis"]
        )
        @ euler_matrix(
            root_angles,
            root_config["axis"]
        )
    )

    positions = {
        "root": root_position
    }

    rotations = {
        "root": root_rotation
    }

    def visit(parent):

        for name in skeleton[
            "hierarchy"
        ].get(parent, []):

            bone = skeleton["bones"][name]

            angles = [0, 0, 0]

            values = joints.get(name, [])

            for channel, value in zip(
                bone["dof"],
                values
            ):

                if channel.lower() in (
                    "rx", "ry", "rz"
                ):

                    index = "xyz".index(
                        channel.lower()[1]
                    )

                    angles[index] = value

            basis = euler_matrix(
                bone["axis"],
                bone["axis_order"]
            )

            motion = np.eye(3)

            for channel, value in zip(
                bone["dof"],
                values
            ):

                if channel.lower() in (
                    "rx", "ry", "rz"
                ):

                    motion = (
                        rotation_matrix(
                            channel[1],
                            value
                        ) @ motion
                    )

            local_rotation = (
                basis
                @ motion
                @ basis.T
            )

            world_rotation = (
                rotations[parent]
                @ local_rotation
            )

            direction = np.array(
                bone["direction"],
                dtype=float
            )

            endpoint = (
                positions[parent]
                + world_rotation
                @ (
                    direction
                    * bone["length"]
                )
            )

            rotations[name] = world_rotation
            positions[name] = endpoint

            visit(name)

    visit("root")

    return positions


def load_motion(
    asf_path,
    amc_path,
    source_fps=120,
    target_fps=30
):

    skeleton = read_asf(asf_path)
    frames = read_amc(amc_path)

    if source_fps <= 0 or target_fps <= 0:
        raise ValueError("FPS must be positive")

    count = max(
        1,
        round(
            len(frames)
            * target_fps
            / source_fps
        )
    )

    output = []

    for index in range(count):

        source_index = min(
            len(frames) - 1,
            round(
                index
                * source_fps
                / target_fps
            )
        )

        pose = calculate_pose(
            skeleton,
            frames[source_index]
        )

        output.append({
            name: coordinates.tolist()
            for name, coordinates in pose.items()
        })

    return output


def project_pose(
    pose,
    view="side"
):

    projected = {}

    for name, position in pose.items():

        x, y, z = position

        if view == "front":

            projected[name] = [x, y]

        elif view == "side":

            projected[name] = [z, y]

        elif view == "three_quarter":

            projected[name] = [
                x * 0.7071 + z * 0.7071,
                y
            ]

        else:

            raise ValueError(
                f"Unknown view: {view}"
            )

    return projected


def export_motion(
    name,
    asf_path,
    amc_path,
    source_fps=120,
    target_fps=30
):

    frames = load_motion(
        asf_path,
        amc_path,
        source_fps,
        target_fps
    )

    result = {
        "name": name,
        "fps": target_fps,
        "frame_count": len(frames),
        "duration": len(frames) / target_fps,
        "frames": frames
    }

    destination = (
        CACHE_DIR / f"{name}.json"
    )

    destination.write_text(
        json.dumps(
            result,
            separators=(",", ":")
        ),
        encoding="utf-8"
    )

    print(
        f"Motion exported: {name}"
    )

    print(
        f"Frames: {len(frames)}"
    )

    print(
        f"Duration: {result['duration']:.2f}s"
    )

    return destination


def available_motions():

    return sorted(
        path.stem
        for path in CACHE_DIR.glob("*.json")
    )


def get_motion(name):

    path = CACHE_DIR / f"{name}.json"

    if not path.exists():

        raise FileNotFoundError(
            f"Motion not installed: {name}"
        )

    return json.loads(
        path.read_text(
            encoding="utf-8"
        )
    )


if __name__ == "__main__":

    import argparse

    parser = argparse.ArgumentParser(
        description="CMU Motion Library"
    )

    parser.add_argument(
        "--name",
        required=True
    )

    parser.add_argument(
        "--asf",
        required=True
    )

    parser.add_argument(
        "--amc",
        required=True
    )

    parser.add_argument(
        "--source-fps",
        type=int,
        default=120
    )

    parser.add_argument(
        "--target-fps",
        type=int,
        default=30
    )

    args = parser.parse_args()

    export_motion(
        name=args.name,
        asf_path=args.asf,
        amc_path=args.amc,
        source_fps=args.source_fps,
        target_fps=args.target_fps
    )
