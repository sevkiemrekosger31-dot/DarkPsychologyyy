
import os
import json
import random
import math
import unicodedata
import re
from pathlib import Path
from datetime import datetime, timezone

from anthropic import Anthropic


BASE = Path(__file__).resolve().parent
OUTPUT = BASE / "output"
OUTPUT.mkdir(exist_ok=True)

CONFIG_FILE = BASE / "channel_config.json"
HISTORY_FILE = BASE / "topic_history.json"
SCRIPT_FILE = OUTPUT / "script.json"

MODEL = os.getenv(
    "CLAUDE_MODEL",
    "claude-sonnet-4-6"
)

client = Anthropic(
    api_key=os.environ["ANTHROPIC_API_KEY"]
)


def load_config():
    return json.loads(
        CONFIG_FILE.read_text(encoding="utf-8")
    )


def load_history():
    if HISTORY_FILE.exists():
        return json.loads(
            HISTORY_FILE.read_text(encoding="utf-8")
        )
    return []


def select_category(config):
    categories = config["content"]["categories"]

    return random.choices(
        categories,
        weights=[c["weight"] for c in categories],
        k=1
    )[0]


def build_prompt(config, category, history):

    recent_topics = history[-100:]

    return f"""
You are the lead writer, psychologist-informed
storyteller, animation director and voice director
for DarkPsychologyyy.

TARGET AUDIENCE:
United States, English-speaking adults.

CHANNEL CONFIGURATION:
{json.dumps(config, ensure_ascii=False, indent=2)}

SELECTED CATEGORY:
{json.dumps(category, ensure_ascii=False, indent=2)}

RECENT CONTENT TO AVOID:
{json.dumps(recent_topics, ensure_ascii=False)}

MISSION:

Create an original, emotionally powerful YouTube
Short that makes the viewer feel understood.

Do not simply explain psychology.
Tell a meaningful story whenever appropriate.

Explore topics such as:

- A husband carrying financial pressure all day
  but smiling when he finally sees his family.
- A wife feeling emotionally exhausted without
  knowing how to explain it.
- Couples who love each other but struggle
  to understand each other.
- People feeling depressed without understanding
  the reason behind their emotions.
- Invisible emotional burdens.
- Loneliness, anxiety and emotional exhaustion.
- Parenthood, sacrifice, loyalty and appreciation.
- Human behavior and emotional intelligence.
- Manipulation awareness and dark psychology.
- Childhood experiences and adult relationships.
- Feelings that are difficult to put into words.

Choose ONE central topic for each video.

Avoid gender stereotypes.
Do not diagnose viewers.
Do not invent scientific studies or psychological
facts.
Do not romanticize mental illness.
When appropriate, encourage professional support.

NARRATION RULES:

1. Start immediately with a powerful hook.
2. Never start with a channel introduction.
3. Use natural American English.
4. Target narration: 105 to 120 words. Keep each scene concise.
5. Target duration: 45 to 60 seconds.
6. Make every sentence meaningful.
7. Build emotional tension naturally.
8. Include a meaningful emotional turning point.
9. End with a memorable final sentence.
10. Avoid repetitive or generic motivational advice.

VOICE DIRECTION:

Assign an emotion to every scene.
Use an integer pause_after_ms between 0 and 1000.

Allowed emotions:

neutral
sad
crying
happy
exhausted
mysterious
loving
worried
hopeful
angry

The narrator should sound like a real person
experiencing the story.

Sad scenes should sound vulnerable.
Happy scenes should sound genuinely warm.
Emotional scenes may contain natural pauses.
Hopeful endings should gradually become uplifting.

Avoid exaggerated or theatrical delivery.

VISUAL STYLE - ABSOLUTE REQUIREMENT:

Every human character MUST be a 2D stick figure.

Round cream or white head.
Thin black line torso.
Thin black line arms and legs.
Simple expressive eyes and mouth.

NO realistic human characters.
NO photorealistic people.
NO 3D characters.
NO anime.
NO realistic anatomy.
NO marble statues.
NO stock photography.

Backgrounds may be beautifully illustrated,
warm, cinematic and atmospheric.

Maintain the same character design across scenes.

VISUAL STORYTELLING:

Create 15 to 20 distinct scenes.

Every scene must directly represent the narration.

Do not reuse the same composition repeatedly.

Show meaningful character actions such as:

walking
sitting
standing
working
hugging
crying
smiling
blinking
breathing
opening a door
holding hands
looking through a window
lowering the head
wiping tears

Each scene must include:

- Narration
- Emotional voice direction
- Character expression
- Character action
- Background description
- Camera movement
- Environmental movement
- Detailed visual prompt

Use close-ups during emotional moments.
Use wider compositions for loneliness.
Use warm lighting for love and comfort.
Use cooler lighting for sadness and isolation.

Every scene must feel like part of an animated
short film, not a random slideshow.

MUSIC:

Choose a suitable mood for the story.

Allowed moods:

emotional_piano
melancholic_ambient
warm_hopeful
subtle_mystery
peaceful_cinematic

OUTPUT:

Return ONLY valid JSON.
No markdown.
No explanations.

Use exactly this structure:

{{
  "title": "Compelling English YouTube title",
  "topic": "Specific unique video topic",
  "category": "{category['name']}",
  "description": "Short YouTube description",
  "hashtags": [
    "#Psychology",
    "#HumanBehavior",
    "#Shorts"
  ],
  "tags": [
    "psychology",
    "human behavior",
    "emotional storytelling"
  ],
  "music_mood": "emotional_piano",
  "character_reference": "Detailed consistent stickman character design",
  "scenes": [
    {{
      "id": 1,
      "duration_seconds": 3.0,
      "narration": "Narration for this scene.",
      "emotion": "sad",
      "voice_direction": "Soft vulnerable delivery",
      "pause_after_ms": 150,
      "expression": "sad",
      "character_action": "lowering the head",
      "background": "Quiet bedroom at night",
      "camera": "slow zoom in",
      "environment_motion": "rain outside window",
      "visual_prompt": "Detailed 2D stickman illustration prompt"
    }}
  ]
}}

Generate all 15 to 20 scenes.

The total planned duration must be between
45 and 60 seconds.

Each scene duration must be between 2 and 4 seconds.

The combined narration must contain
105 to 120 words (85 to 150 accepted).

Do not include text, subtitles, logos or
watermarks in visual prompts.
"""


def parse_response(response):

    if getattr(response, "stop_reason", None) == "max_tokens":
        raise ValueError("Claude response was truncated")

    text = "".join(
        block.text
        for block in response.content
        if block.type == "text"
    ).strip()

    text = re.sub(
        r"^```(?:json)?\s*",
        "",
        text
    )

    text = re.sub(
        r"\s*```$",
        "",
        text
    )

    return json.loads(text)


def validate_script(data):

    if not isinstance(data, dict):
        raise ValueError("Expected a JSON object")

    required = [
        "title",
        "topic",
        "category",
        "description",
        "hashtags",
        "tags",
        "music_mood",
        "character_reference",
        "scenes"
    ]

    for key in required:
        if key not in data:
            raise ValueError(
                f"Missing required field: {key}"
            )

    for key in ("title", "topic", "category", "description", "music_mood", "character_reference"):
        if not isinstance(data[key], str) or not data[key].strip():
            raise ValueError(f"Invalid text field: {key}")
        data[key] = data[key].strip()

    for key in ("hashtags", "tags"):
        if not isinstance(data[key], list) or not all(isinstance(x, str) and x.strip() for x in data[key]):
            raise ValueError(f"Invalid list: {key}")

    if data["music_mood"] not in {"emotional_piano", "melancholic_ambient", "warm_hopeful", "subtle_mystery", "peaceful_cinematic"}:
        raise ValueError("Invalid music mood")

    scenes = data["scenes"]
    if not isinstance(scenes, list):
        raise ValueError("Scenes must be a list")

    if not 15 <= len(scenes) <= 20:
        raise ValueError(
            f"Invalid scene count: {len(scenes)}"
        )

    scene_fields = [
        "id",
        "duration_seconds",
        "narration",
        "emotion",
        "voice_direction",
        "pause_after_ms",
        "expression",
        "character_action",
        "background",
        "camera",
        "environment_motion",
        "visual_prompt"
    ]

    allowed_emotions = {
        "neutral",
        "sad",
        "crying",
        "happy",
        "exhausted",
        "mysterious",
        "loving",
        "worried",
        "hopeful",
        "angry"
    }

    for index, scene in enumerate(scenes, start=1):

        if not isinstance(scene, dict):
            raise ValueError(f"Scene {index}: expected object")
        for key in scene_fields:
            if key not in scene:
                raise ValueError(
                    f"Scene {index}: missing {key}"
                )

        scene["id"] = index

        for key in scene_fields:
            if key not in {"id", "duration_seconds", "pause_after_ms"}:
                if not isinstance(scene[key], str) or not scene[key].strip():
                    raise ValueError(f"Scene {index}: invalid {key}")
                scene[key] = scene[key].strip()

        pause = scene["pause_after_ms"]
        if type(pause) is not int or not 0 <= pause <= 1000:
            raise ValueError(f"Scene {index}: pause must be 0–1000 ms")

        seconds = scene["duration_seconds"]
        if type(seconds) not in (int, float) or not math.isfinite(seconds) or not 2 <= seconds <= 4:
            raise ValueError(
                f"Invalid scene duration: {index}"
            )

        if scene["emotion"] not in allowed_emotions:
            raise ValueError(
                f"Invalid emotion: {index}"
            )

        if not scene["narration"].strip():
            raise ValueError(
                f"Empty narration: {index}"
            )

    narration = " ".join(
        scene["narration"]
        for scene in scenes
    )

    word_count = len(narration.split())

    duration = sum(
        scene["duration_seconds"]
        for scene in scenes
    )

    if not 85 <= word_count <= 150:
        raise ValueError(
            f"Invalid word count: {word_count}"
        )

    if not 45 <= duration <= 60:
        raise ValueError(
            f"Invalid duration: {duration}"
        )

    data["full_narration"] = narration
    data["word_count"] = word_count
    data["estimated_duration"] = round(duration, 2)
    data["scene_count"] = len(scenes)

    return data


def normalize_topic(value):
    value = unicodedata.normalize("NFKC", str(value)).casefold()
    return " ".join(re.findall(r"\w+", value))


def generate_script():

    config = load_config()
    history = load_history()
    category = select_category(config)

    print(f"Category: {category['name']}")

    prompt = build_prompt(
        config,
        category,
        history
    )

    last_error = None

    for attempt in range(1, 4):

        try:

            print(f"Generating script: {attempt}/3")

            response = client.messages.create(
                model=MODEL,
                max_tokens=12000,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

        except Exception as error:
            raise RuntimeError(f"Claude API request failed: {type(error).__name__}: {error}") from error

        try:
            data = parse_response(response)
            data = validate_script(data)
            if data["category"] != category["name"]:
                raise ValueError("Category does not match selected category")

            recent = {
                normalize_topic(item.get("topic", ""))
                for item in history[-100:]
                if isinstance(item, dict)
            }

            if normalize_topic(data["topic"]) in recent:
                raise ValueError("Duplicate topic")

            data["created_at"] = datetime.now(
                timezone.utc
            ).isoformat()

            temp_file = SCRIPT_FILE.with_suffix(".tmp")
            temp_file.write_text(
                json.dumps(
                    data,
                    ensure_ascii=False,
                    indent=2
                ),
                encoding="utf-8"
            )

            temp_file.replace(SCRIPT_FILE)

            print("Script generated successfully")
            print(f"Title: {data['title']}")
            print(f"Topic: {data['topic']}")
            print(f"Scenes: {data['scene_count']}")
            print(f"Words: {data['word_count']}")
            print(
                f"Duration: "
                f"{data['estimated_duration']} seconds"
            )
            print(f"Saved to: {SCRIPT_FILE}")

            return data

        except (ValueError, TypeError, KeyError) as error:

            last_error = error
            print(f"Attempt {attempt} failed: {error}")

            prompt += (
                "\nPrevious output failed validation: "
                f"{error}\n"
                "Correct the problem and return valid JSON."
            )

    raise RuntimeError(
        f"Script generation failed: {last_error}"
    )


if __name__ == "__main__":
    generate_script()
