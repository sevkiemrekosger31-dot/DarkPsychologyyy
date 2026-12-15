
import json
from pathlib import Path

from motion_library import export_motion

BASE = Path(__file__).resolve().parent
MOTION_DIR = BASE / "motions"
SUBJECT_DIR = MOTION_DIR / "07"

MOTIONS = [
    ("walk_normal", "07_01"),
    ("walk_variant_01", "07_02"),
    ("walk_variant_02", "07_03")
]


def find_file(filename):

    candidates = [
        SUBJECT_DIR / filename,
        SUBJECT_DIR / (filename + ".txt"),
        SUBJECT_DIR / (filename + ".asx"),
        SUBJECT_DIR / (filename + ".html")
    ]

    for path in candidates:

        if path.is_file():

            print(f"Found: {path}")

            return path

    raise FileNotFoundError(
        f"Missing motion file: {filename}"
    )


def validate_file(path, file_type):

    content = path.read_text(
        encoding="utf-8",
        errors="ignore"
    )

    if file_type == "asf":

        if (
            ":bonedata" not in content
            or ":hierarchy" not in content
        ):

            raise ValueError(
                f"Invalid ASF content: {path}"
            )

    elif file_type == "amc":

        if not any(
            line.strip().startswith("root ")
            for line in content.splitlines()
        ):

            raise ValueError(
                f"Invalid AMC content: {path}"
            )

    print(f"Validated: {path.name}")


def main():

    print("=" * 60)
    print("DarkPsychologyyy V5")
    print("LOCAL MOTION LIBRARY")
    print("No external downloads")
    print("=" * 60)

    asf_path = find_file("07.asf")

    validate_file(
        asf_path,
        "asf"
    )

    installed = []

    for name, trial in MOTIONS:

        amc_path = find_file(
            f"{trial}.amc"
        )

        validate_file(
            amc_path,
            "amc"
        )

        exported = export_motion(
            name=name,
            asf_path=asf_path,
            amc_path=amc_path,
            source_fps=120,
            target_fps=30
        )

        motion = json.loads(
            exported.read_text(
                encoding="utf-8"
            )
        )

        if not motion["frames"]:

            raise ValueError(
                f"No frames: {name}"
            )

        required = [
            "root",
            "head",
            "thorax",
            "lhumerus",
            "rhumerus",
            "lradius",
            "rradius",
            "lfemur",
            "rfemur",
            "ltibia",
            "rtibia",
            "lfoot",
            "rfoot"
        ]

        missing = [
            joint
            for joint in required
            if joint not in motion["frames"][0]
        ]

        if missing:

            raise ValueError(
                f"Missing joints: {missing}"
            )

        installed.append({
            "name": name,
            "trial": trial,
            "source_file": str(
                amc_path.relative_to(BASE)
            ),
            "fps": motion["fps"],
            "frames": motion["frame_count"],
            "duration": motion["duration"]
        })

        print(f"Installed: {name}")

    manifest = {
        "version": "5.0",
        "source": "CMU Motion Capture Database",
        "mode": "local",
        "motion_count": len(installed),
        "motions": installed
    }

    manifest_path = (
        MOTION_DIR / "manifest.json"
    )

    manifest_path.write_text(
        json.dumps(
            manifest,
            indent=2
        ),
        encoding="utf-8"
    )

    print("=" * 60)
    print("LOCAL MOTION LIBRARY READY")
    print(f"Motions: {len(installed)}")
    print("=" * 60)


if __name__ == "__main__":

    main()
