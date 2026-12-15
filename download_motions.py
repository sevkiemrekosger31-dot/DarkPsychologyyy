
import os
import time
import json
import urllib.request

from pathlib import Path

from motion_library import export_motion


BASE = Path(__file__).resolve().parent
MOTION_DIR = BASE / "motions"

MOTION_DIR.mkdir(
    parents=True,
    exist_ok=True
)

BASE_URL = os.getenv(
    "CMU_BASE_URL",
    "https://mocap.cs.cmu.edu/subjects"
).rstrip("/")


MOTIONS = [
    {
        "name": "walk_normal",
        "subject": "07",
        "trial": "07_01",
        "fps": 120
    },
    {
        "name": "walk_variant_01",
        "subject": "07",
        "trial": "07_02",
        "fps": 120
    },
    {
        "name": "walk_variant_02",
        "subject": "07",
        "trial": "07_03",
        "fps": 120
    }
]


def validate_file(path, file_type):

    if not path.exists():
        return False

    if path.stat().st_size < 100:
        return False

    content = path.read_text(
        encoding="utf-8",
        errors="ignore"
    )

    if "<html" in content.lower():
        return False

    if file_type == "asf":

        return (
            ":bonedata" in content
            and ":hierarchy" in content
        )

    if file_type == "amc":

        return any(
            line.strip().startswith("root ")
            for line in content.splitlines()
        )

    return False


def download_file(
    url,
    destination,
    file_type
):

    if validate_file(
        destination,
        file_type
    ):

        print(
            f"Already downloaded: {destination.name}"
        )

        return destination

    temporary = destination.with_suffix(
        destination.suffix + ".tmp"
    )

    for attempt in range(1, 4):

        try:

            print(
                f"Downloading: {url}"
            )

            request = urllib.request.Request(
                url,
                headers={
                    "User-Agent":
                    "DarkPsychologyyy-MotionLibrary/1.0"
                }
            )

            with urllib.request.urlopen(
                request,
                timeout=90
            ) as response:

                with temporary.open("wb") as file:

                    while True:

                        chunk = response.read(
                            1024 * 64
                        )

                        if not chunk:
                            break

                        file.write(chunk)

            if not validate_file(
                temporary,
                file_type
            ):

                raise ValueError(
                    "Invalid motion file"
                )

            temporary.replace(destination)

            print(
                f"Downloaded: {destination.name}"
            )

            time.sleep(2)

            return destination

        except Exception as error:

            temporary.unlink(
                missing_ok=True
            )

            print(
                f"Attempt {attempt}/3 failed: {error}"
            )

            if attempt == 3:

                raise RuntimeError(
                    f"Download failed: {url}"
                ) from error

            time.sleep(
                attempt * 5
            )


def install_motion(config):

    name = config["name"]
    subject = config["subject"]
    trial = config["trial"]

    directory = (
        MOTION_DIR / subject
    )

    directory.mkdir(
        parents=True,
        exist_ok=True
    )

    asf_path = (
        directory / f"{subject}.asf"
    )

    amc_path = (
        directory / f"{trial}.amc"
    )

    asf_url = (
        f"{BASE_URL}/{subject}/{subject}.asf"
    )

    amc_url = (
        f"{BASE_URL}/{subject}/{trial}.amc"
    )

    download_file(
        asf_url,
        asf_path,
        "asf"
    )

    download_file(
        amc_url,
        amc_path,
        "amc"
    )

    exported = export_motion(
        name=name,
        asf_path=asf_path,
        amc_path=amc_path,
        source_fps=config["fps"],
        target_fps=30
    )

    motion = json.loads(
        exported.read_text(
            encoding="utf-8"
        )
    )

    required_joints = [
        "root",
        "lowerback",
        "upperback",
        "head",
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

    if not motion["frames"]:

        raise ValueError(
            f"No frames: {name}"
        )

    first_frame = motion["frames"][0]

    missing = [
        joint
        for joint in required_joints
        if joint not in first_frame
    ]

    if missing:

        raise ValueError(
            f"Missing joints: {missing}"
        )

    if motion["duration"] < 0.5:

        raise ValueError(
            f"Motion too short: {name}"
        )

    return {
        "name": name,
        "subject": subject,
        "trial": trial,
        "source": amc_url,
        "fps": motion["fps"],
        "frames": motion["frame_count"],
        "duration": motion["duration"],
        "file": str(
            exported.relative_to(BASE)
        )
    }


def main():

    print("=" * 60)
    print("DarkPsychologyyy V5")
    print("Real Human Motion Library")
    print("=" * 60)

    installed = []

    for config in MOTIONS:

        result = install_motion(
            config
        )

        installed.append(result)

        print(
            f"Installed: {result['name']}"
        )

        print(
            f"Duration: {result['duration']:.2f}s"
        )

        print(
            f"Frames: {result['frames']}"
        )

    manifest = {
        "version": "5.0",
        "source":
            "Carnegie Mellon University Motion Capture Database",
        "source_url":
            "https://mocap.cs.cmu.edu/",
        "target_fps": 30,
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
    print("MOTION LIBRARY READY")
    print(
        f"Installed motions: {len(installed)}"
    )
    print("=" * 60)


if __name__ == "__main__":

    main()
