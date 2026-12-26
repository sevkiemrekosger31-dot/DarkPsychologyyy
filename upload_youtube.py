
import os
from release_clock import delivery, verified
import sys
import json
from pathlib import Path

from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from googleapiclient.errors import HttpError


BASE = Path(__file__).resolve().parent
OUTPUT = BASE / "output"

SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload",
    "https://www.googleapis.com/auth/youtube.readonly"
]


def validate_environment():

    required = [
        "YOUTUBE_CLIENT_ID",
        "YOUTUBE_CLIENT_SECRET",
        "YOUTUBE_REFRESH_TOKEN",
        "YOUTUBE_CHANNEL_ID"
    ]

    missing = [
        key for key in required
        if not os.getenv(key)
    ]

    if missing:
        raise RuntimeError(
            "Missing environment variables: "
            + ", ".join(missing)
        )


def authenticate():

    validate_environment()

    credentials = Credentials(
        token=None,
        refresh_token=os.environ[
            "YOUTUBE_REFRESH_TOKEN"
        ],
        token_uri=(
            "https://oauth2.googleapis.com/token"
        ),
        client_id=os.environ[
            "YOUTUBE_CLIENT_ID"
        ],
        client_secret=os.environ[
            "YOUTUBE_CLIENT_SECRET"
        ],
        scopes=SCOPES
    )

    credentials.refresh(Request())

    return build(
        "youtube",
        "v3",
        credentials=credentials,
        cache_discovery=False
    )


def verify_channel(youtube):

    expected_channel = os.environ[
        "YOUTUBE_CHANNEL_ID"
    ].strip()

    response = youtube.channels().list(
        part="id,snippet",
        mine=True
    ).execute()

    channels = response.get("items", [])

    if len(channels) != 1:
        raise RuntimeError(
            "Unable to verify authenticated channel."
        )

    channel = channels[0]

    actual_id = channel["id"]

    actual_title = channel[
        "snippet"
    ]["title"]

    print(
        f"Authenticated channel: {actual_title}"
    )

    print(
        f"Channel ID: {actual_id}"
    )

    if actual_id != expected_channel:

        raise RuntimeError(
            "CHANNEL MISMATCH! "
            "Upload cancelled to protect "
            "your other YouTube channels."
        )

    print("Channel verification successful")

    return actual_title


def load_metadata(metadata_path):

    metadata = json.loads(
        metadata_path.read_text(
            encoding="utf-8"
        )
    )

    if not metadata.get("title"):
        raise ValueError("Missing video title")

    from generate_script import episode_description
    script = json.loads((metadata_path.parent / "script.json").read_text(encoding="utf-8"))
    description = metadata.get("description")
    if (not isinstance(description, str) or not description.strip() or len(description.encode()) > 5000
            or metadata["title"] != script["title"][:100]
            or description != episode_description(script)):
        raise ValueError("Title or description does not match the animated story")

    return metadata


def clean_tags(tags):

    result = []
    total_length = 0

    for tag in tags:

        tag = str(tag).strip()

        if not tag or tag in result:
            continue

        tag_length = len(tag) + 3

        if total_length + tag_length > 450:
            break

        result.append(tag)
        total_length += tag_length

    return result


def save_upload_result(video_id, privacy, publish_at=None, description_confirmed=None):

    result = {
        "video_id": video_id,
        "privacy_status": privacy,
        "description_confirmed": description_confirmed,
        "publish_at": publish_at,
        "url": (
            f"https://www.youtube.com/"
            f"shorts/{video_id}"
        )
    }

    result_path = OUTPUT / "upload_result.json"

    result_path.write_text(
        json.dumps(
            result,
            ensure_ascii=False,
            indent=2
        ),
        encoding="utf-8"
    )

    return result


def update_topic_history(video_id):

    script_path = OUTPUT / "script.json"
    history_path = BASE / "topic_history.json"

    if not script_path.exists():
        print("No script found for topic history")
        return

    script = json.loads(
        script_path.read_text(
            encoding="utf-8"
        )
    )

    history = []

    if history_path.exists():

        history = json.loads(
            history_path.read_text(
                encoding="utf-8"
            )
        )

    if any(
        item.get("video_id") == video_id
        for item in history
    ):
        return

    from generate_script import opening_line, closing_line
    history.append({
        "video_id": video_id,
        "opening": opening_line(script),
        "closing": closing_line(script),
        "title": script["title"],
        "topic": script["topic"],
        "category": script["category"],
        "created_at": script.get(
            "created_at",
            ""
        )
    })

    history = history[-500:]

    history_path.write_text(
        json.dumps(
            history,
            ensure_ascii=False,
            indent=2
        ),
        encoding="utf-8"
    )

    print("Topic history updated")


def upload_video(
    youtube,
    video_path,
    metadata,
    privacy
):

    title = metadata["title"].strip()[:100]

    description = metadata[
        "description"
    ].strip()[:5000]

    tags = clean_tags(
        metadata.get("tags", [])
    )

    plan = delivery(privacy)
    body = {
        "snippet": {
            "title": title,
            "description": description,
            "tags": tags,
            "categoryId": str(
                metadata.get(
                    "categoryId",
                    "27"
                )
            ),
            "defaultLanguage": "en",
            "defaultAudioLanguage": "en"
        },
        "status": {
            **plan,
            "selfDeclaredMadeForKids": False,
            "embeddable": True,
            "publicStatsViewable": True
        }
    }

    if metadata.get("containsSyntheticMedia") is True:
        body["status"]["containsSyntheticMedia"] = True

    media = MediaFileUpload(
        str(video_path),
        mimetype="video/mp4",
        chunksize=8 * 1024 * 1024,
        resumable=True
    )

    request = youtube.videos().insert(
        part="snippet,status",
        body=body,
        media_body=media,
        notifySubscribers=(
            privacy == "public"
        )
    )

    response = None

    while response is None:

        status, response = request.next_chunk(
            num_retries=5
        )

        if status:

            progress = int(
                status.progress() * 100
            )

            print(
                f"Upload progress: {progress}%"
            )

    video_id = response.get("id")

    if not video_id:

        raise RuntimeError(
            "Upload completed without video ID"
        )

    actual_privacy = response.get(
        "status", {}
    ).get(
        "privacyStatus",
        "unknown"
    )

    description_ok = ' '.join(str((response.get('snippet') or {}).get('description') or '').split()) == ' '.join(description.split())
    result = save_upload_result(video_id, actual_privacy,
                                response.get("status", {}).get("publishAt"), description_ok)
    if not description_ok:
        print('::warning::YouTube did not confirm this description. Check the existing upload in Studio. Do not upload again.')
    if not verified(plan, response.get("status", {})):
        raise RuntimeError("YouTube returned an unexpected status. Check the saved video ID before retrying.")
    if privacy == "public":
        update_topic_history(video_id)
    if plan.get("publishAt"):
        print("Verified YouTube publish time UTC:", plan["publishAt"])

    return result


def main():

    OUTPUT.mkdir(exist_ok=True)

    video_path = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else OUTPUT / "short.mp4"
    )

    metadata_path = (
        Path(sys.argv[2])
        if len(sys.argv) > 2
        else OUTPUT / "metadata.json"
    )

    privacy = os.getenv(
        "YOUTUBE_PRIVACY_STATUS",
        "private"
    ).strip().lower()

    if privacy not in {
        "private",
        "unlisted",
        "public"
    }:

        raise ValueError(
            f"Invalid privacy status: {privacy}"
        )

    if not video_path.is_file():

        raise FileNotFoundError(
            f"Video not found: {video_path}"
        )

    if not metadata_path.is_file():

        raise FileNotFoundError(
            f"Metadata not found: {metadata_path}"
        )

    if video_path.stat().st_size == 0:

        raise RuntimeError(
            "Video file is empty"
        )

    if (OUTPUT / "upload_result.json").exists():

        raise RuntimeError(
            "Upload result already exists. "
            "Check the previous upload before "
            "attempting another one."
        )

    print("=" * 60)
    print("DarkPsychologyyy YouTube Uploader")
    print("=" * 60)

    metadata = load_metadata(
        metadata_path
    )

    youtube = authenticate()

    channel_title = verify_channel(
        youtube
    )

    print(f"Channel: {channel_title}")
    print(f"Title: {metadata['title']}")
    print(f"Privacy: {privacy}")
    print(f"Video: {video_path}")

    try:

        result = upload_video(
            youtube=youtube,
            video_path=video_path,
            metadata=metadata,
            privacy=privacy
        )

    except HttpError as error:

        print(
            f"YouTube API error: "
            f"{error.resp.status}"
        )

        raise

    print("=" * 60)
    print("UPLOAD COMPLETED")
    print(f"Video ID: {result['video_id']}")
    print(f"Privacy: {result['privacy_status']}")
    print(f"URL: {result['url']}")
    print("=" * 60)


    if privacy == "public":
        from short_cover import attach
        attach(youtube, 'd', result['video_id'], video_path, metadata['title'])


if __name__ == "__main__":
    main()
