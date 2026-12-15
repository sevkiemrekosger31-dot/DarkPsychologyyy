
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


ALLOWED_EMOTIONS = {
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

ALLOWED_MUSIC = {
    "emotional_piano",
    "melancholic_ambient",
    "warm_hopeful",
    "subtle_mystery",
    "peaceful_cinematic"
}

ALLOWED_ACTIONS = {
    "standing",
    "walking",
    "sitting",
    "working",
    "hugging",
    "crying",
    "wiping tears",
    "lowering the head",
    "arguing",
    "pointing",
    "reaching",
    "comforting",
    "holding hands",
    "smiling"
}

ALLOWED_CAMERAS = {
    "wide shot",
    "slow zoom in",
    "slow zoom out",
    "close up",
    "horizontal tracking",
    "vertical pan",
    "static shot"
}


def clamp(value, minimum, maximum):
    return max(minimum, min(maximum, value))


def load_config():

    return json.loads(
        CONFIG_FILE.read_text(
            encoding="utf-8"
        )
    )


def load_history():

    if HISTORY_FILE.exists():

        data = json.loads(
            HISTORY_FILE.read_text(
                encoding="utf-8"
            )
        )

        if isinstance(data, list):
            return data

    return []


def select_category(config):

    categories = config["content"]["categories"]

    return random.choices(
        categories,
        weights=[
            c["weight"]
            for c in categories
        ],
        k=1
    )[0]


def normalize_topic(value):

    value = unicodedata.normalize(
        "NFKC",
        str(value)
    ).casefold()

    return " ".join(
        re.findall(r"\w+", value)
    )


def build_prompt(config, category, history):

    return f"""
You are the lead writer, animation director,
cinematographer and emotional voice director
for DarkPsychologyyy.

TARGET AUDIENCE:

United States.
English-speaking adults.

CHANNEL CONFIGURATION:

{json.dumps(config, ensure_ascii=False, indent=2)}

SELECTED CATEGORY:

{json.dumps(category, ensure_ascii=False, indent=2)}

RECENT CONTENT TO AVOID:

{json.dumps(history[-100:], ensure_ascii=False)}

MISSION:

Create a powerful original animated short film.

The viewer should feel understood.

Do not simply explain psychology.

Show emotional experiences through meaningful
actions, relationships and visual storytelling.

Possible subjects:

- A husband who hides his exhaustion from his family.
- A wife who feels emotionally invisible.
- Couples who love each other but struggle to communicate.
- Financial pressure and invisible responsibilities.
- Feeling lonely while surrounded by people.
- Feeling depressed without understanding why.
- Emotional exhaustion.
- Childhood experiences and adult relationships.
- Parenthood and sacrifice.
- Manipulation awareness.
- Human behavior.
- Emotional intelligence.
- Trust and betrayal.
- Appreciation and gratitude.
- Feelings people cannot put into words.

Choose ONE central subject.

Do not use gender stereotypes.
Do not diagnose viewers.
Do not invent scientific studies.
Do not present speculation as psychological fact.
Do not romanticize mental illness.

Encourage appropriate support when relevant.

NARRATION:

Use natural American English.

Start with an emotionally compelling hook.

The first sentence must immediately create
curiosity or emotional recognition.

Never introduce the channel.

Target 85 to 105 spoken words.

Keep sentences short and meaningful.

Use 15 to 18 scenes.

Target total planned duration:
45 to 55 seconds.

Each scene should last approximately
2 to 4 seconds.

Avoid unnecessary repetition.

Create emotional progression:

HOOK
CONFLICT
EMOTIONAL DEVELOPMENT
TURNING POINT
MEMORABLE ENDING

End with a meaningful sentence.

VOICE DIRECTION:

Every scene must have an emotion.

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

The voice should sound human and natural.

Sad scenes should sound vulnerable.

Happy scenes should sound warm.

Angry scenes should sound controlled
and emotionally believable.

Hopeful endings should gradually become uplifting.

Avoid exaggerated theatrical delivery.

Use short natural pauses.

pause_after_ms should normally be
between 0 and 150 milliseconds.

Never exceed 250 milliseconds.

VISUAL STYLE:

All human characters are 2D stick figures.

Round cream-colored heads.

Bold dark line arms, legs and torso.

Simple expressive faces.

Consistent character proportions.

No realistic human anatomy.
No realistic people.
No photorealistic humans.
No anime.
No 3D characters.
No stock photography.

The background is generated separately.

The animation engine adds every human character.

BACKGROUND RULES:

Background images must contain NO PEOPLE.

Do not generate stick figures inside backgrounds.

Do not generate human silhouettes.

Do not generate human shadows.

Do not generate human reflections.

Create beautifully illustrated cinematic
2D environments.

The background must have a clearly visible
horizontal floor or ground plane.

Use simple readable perspective.

Keep the central foreground clear.

The character standing area must be unobstructed.

The intended foot contact line is approximately
76 percent of the image height.

Do not place furniture or foreground objects
over the intended standing area.

Avoid stairs, cliffs, steep slopes and floating
platforms unless explicitly supported.

Avoid impossible perspective.

Use warm colors for comfort and love.

Use cooler colors for sadness and isolation.

No text.
No letters.
No logos.
No watermarks.

CHARACTER ANIMATION:

Every scene must explicitly define
one, two or three characters.

Use two characters when the story
involves an interaction between two people.

Do not show a single character in every scene.

Use a third character only when the story
actually requires one.

Every character must include:

x
ground_y
scale
expression
action
facing

POSITION RULES:

x is the horizontal position.

0.0 is the left edge.
1.0 is the right edge.

Keep characters between 0.18 and 0.82.

ground_y is the foot contact position.

0.0 is the top.
1.0 is the bottom.

Default ground_y is 0.76.

Characters standing on the same floor
should share the same ground_y.

Do not place feet in the air.

Do not place characters on top of furniture.

Do not change the floor height without
a meaningful visual reason.

CHARACTER SCALE:

Use 1.45 to 1.70 for adults.

Use 0.85 to 1.10 for children.

Keep the same character proportions
throughout the story.

Use a wider camera for multiple characters.

FACING:

1 means facing right.
-1 means facing left.

Two people interacting should normally
face each other.

Example:

Left character facing 1.
Right character facing -1.

For a conversation:

Left character x = 0.32.
Right character x = 0.68.

For a hug:

Left character x = 0.41.
Right character x = 0.59.

Both characters use the action hugging.

For a lonely scene:

Single character x = 0.50.

For a walking scene:

Use a clear unobstructed floor.

CHARACTER ACTIONS:

Use only these supported actions:

standing
walking
sitting
working
hugging
crying
wiping tears
lowering the head
arguing
pointing
reaching
comforting
holding hands
smiling

Use sitting and working sparingly.

The animation engine does not yet
support precise furniture contact.

Prefer standing or walking when a
seated pose is not essential.

Do not request complex unsupported
physical interactions.

Avoid repetitive gestures.

Each scene should communicate a
meaningful emotional change.

EXPRESSION:

Use only the allowed emotions.

A character can have a different expression
from the narrator's emotion.

For example:

Narrator: sad.

Character one: exhausted.

Character two: loving.

CAMERA:

Use these supported camera descriptions:

wide shot
slow zoom in
slow zoom out
close up
horizontal tracking
vertical pan
static shot

Use wide shots for conversations.

Use close ups for emotional turning points.

Use horizontal tracking for walking.

Avoid using the same camera
for more than two consecutive scenes.

ENVIRONMENT MOTION:

Use subtle environmental movement.

Examples:

rain
floating dust
light particles
none

Do not add rain to every sad scene.

VISUAL STORYTELLING:

Each scene must directly represent
the narration.

Do not simply place a character
in a random background.

Show changes in body language,
character relationships and location.

Create a visual event or emotional
change every few seconds.

Maintain visual continuity.

Keep the main character recognizable.

MUSIC:

Choose one mood:

emotional_piano
melancholic_ambient
warm_hopeful
subtle_mystery
peaceful_cinematic

OUTPUT:

Return ONLY valid JSON.

No markdown.
No explanations.

Use this exact structure:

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
  "character_reference": "Consistent 2D stick figure design",
  "scenes": [
    {{
      "id": 1,
      "duration_seconds": 3.0,
      "narration": "He smiled when he got home.",
      "emotion": "exhausted",
      "voice_direction": "Quiet and emotionally tired",
      "pause_after_ms": 100,
      "expression": "exhausted",
      "character_action": "standing",
      "ground_y": 0.76,
      "background": "Warm illustrated living room with clear unobstructed floor",
      "camera": "wide shot",
      "environment_motion": "floating dust",
      "visual_prompt": "Empty cinematic 2D living room, warm evening light, clear horizontal foreground floor, no people, no characters, no text",
      "characters": [
        {{
          "x": 0.32,
          "ground_y": 0.76,
          "scale": 1.60,
          "expression": "exhausted",
          "action": "standing",
          "facing": 1
        }},
        {{
          "x": 0.68,
          "ground_y": 0.76,
          "scale": 1.55,
          "expression": "loving",
          "action": "comforting",
          "facing": -1
        }}
      ]
    }}
  ]
}}

Generate 15 to 18 complete scenes.

Target 85 to 105 narration words.

Accepted narration range:
75 to 125 words.

Target planned duration:
45 to 55 seconds.

Every scene must contain a characters array.

Every background must be empty of people.

Return valid JSON only.
"""


def parse_response(response):

    if getattr(
        response,
        "stop_reason",
        None
    ) == "max_tokens":

        raise ValueError(
            "Claude response was truncated"
        )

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


def validate_number(
    value,
    default,
    minimum,
    maximum
):

    if isinstance(value, bool):
        return default

    try:

        value = float(value)

        if not math.isfinite(value):
            return default

        return clamp(
            value,
            minimum,
            maximum
        )

    except (TypeError, ValueError):

        return default


def normalize_emotion(value):

    value = str(value).strip().lower()

    aliases = {
        "smiling": "happy",
        "relieved": "hopeful",
        "lonely": "sad",
        "tired": "exhausted",
        "anxious": "worried",
        "upset": "sad",
        "frustrated": "angry"
    }

    value = aliases.get(
        value,
        value
    )

    if value not in ALLOWED_EMOTIONS:
        return "neutral"

    return value


def normalize_action(value):

    value = str(value).strip().lower()

    if value in ALLOWED_ACTIONS:
        return value

    aliases = [
        ("hug", "hugging"),
        ("walk", "walking"),
        ("run", "walking"),
        ("sit", "sitting"),
        ("desk", "working"),
        ("work", "working"),
        ("wip", "wiping tears"),
        ("cry", "crying"),
        ("argu", "arguing"),
        ("confront", "arguing"),
        ("point", "pointing"),
        ("lower", "lowering the head"),
        ("comfort", "comforting"),
        ("holding hands", "holding hands"),
        ("reach", "reaching"),
        ("open", "reaching"),
        ("smil", "smiling")
    ]

    for keyword, action in aliases:

        if keyword in value:
            return action

    return "standing"


def normalize_camera(value):

    value = str(value).strip().lower()

    if value in ALLOWED_CAMERAS:
        return value

    if "close" in value:
        return "close up"

    if "wide" in value:
        return "wide shot"

    if "zoom out" in value:
        return "slow zoom out"

    if "track" in value:
        return "horizontal tracking"

    if "vertical" in value:
        return "vertical pan"

    return "slow zoom in"


def validate_characters(scene):

    ground = validate_number(
        scene.get("ground_y"),
        0.76,
        0.70,
        0.82
    )

    scene["ground_y"] = ground

    supplied = scene.get("characters")

    if not isinstance(supplied, list):
        supplied = []

    characters = []

    for index, character in enumerate(
        supplied[:3]
    ):

        if not isinstance(character, dict):
            continue

        characters.append({

            "x": validate_number(
                character.get("x"),
                0.50,
                0.18,
                0.82
            ),

            "ground_y": ground,

            "scale": validate_number(
                character.get("scale"),
                1.60,
                0.85,
                1.70
            ),

            "expression": normalize_emotion(
                character.get(
                    "expression",
                    scene["expression"]
                )
            ),

            "action": normalize_action(
                character.get(
                    "action",
                    scene["character_action"]
                )
            ),

            "facing": (
                -1
                if str(
                    character.get("facing")
                ) == "-1"
                else 1
            )

        })

    if not characters:

        characters = [{
            "x": 0.50,
            "ground_y": ground,
            "scale": 1.60,
            "expression": scene["expression"],
            "action": scene["character_action"],
            "facing": 1
        }]

    if (
        len(characters) == 1
        and characters[0]["action"] == "hugging"
    ):

        characters.append({
            "x": 0.59,
            "ground_y": ground,
            "scale": 1.55,
            "expression": "loving",
            "action": "hugging",
            "facing": -1
        })

    characters.sort(
        key=lambda item: item["x"]
    )

    if len(characters) == 1:

        characters[0]["x"] = clamp(
            characters[0]["x"],
            0.30,
            0.70
        )

    elif len(characters) == 2:

        hugging = any(
            character["action"] == "hugging"
            for character in characters
        )

        if hugging:

            characters[0]["x"] = 0.41
            characters[1]["x"] = 0.59

            characters[0]["action"] = "hugging"
            characters[1]["action"] = "hugging"

        else:

            characters[0]["x"] = 0.32
            characters[1]["x"] = 0.68

        characters[0]["facing"] = 1
        characters[1]["facing"] = -1

        if scene["camera"] == "close up":
            scene["camera"] = "wide shot"

    elif len(characters) == 3:

        positions = [
            0.23,
            0.50,
            0.77
        ]

        for index, character in enumerate(
            characters
        ):

            character["x"] = positions[index]

            character["scale"] = min(
                character["scale"],
                1.40
            )

        characters[0]["facing"] = 1
        characters[2]["facing"] = -1

        scene["camera"] = "wide shot"

    scene["characters"] = characters

    return scene


def validate_script(data):

    if not isinstance(data, dict):

        raise ValueError(
            "Expected a JSON object"
        )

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

    text_fields = [
        "title",
        "topic",
        "category",
        "description",
        "music_mood",
        "character_reference"
    ]

    for key in text_fields:

        if (
            not isinstance(data[key], str)
            or not data[key].strip()
        ):

            raise ValueError(
                f"Invalid text field: {key}"
            )

        data[key] = data[key].strip()

    for key in ["hashtags", "tags"]:

        if not isinstance(data[key], list):

            raise ValueError(
                f"Invalid list: {key}"
            )

        data[key] = [
            item.strip()
            for item in data[key]
            if isinstance(item, str)
            and item.strip()
        ]

    if data["music_mood"] not in ALLOWED_MUSIC:

        data["music_mood"] = "emotional_piano"

    scenes = data["scenes"]

    if not isinstance(scenes, list):

        raise ValueError(
            "Scenes must be a list"
        )

    if not 15 <= len(scenes) <= 20:

        raise ValueError(
            f"Invalid scene count: {len(scenes)}"
        )

    scene_fields = [
        "narration",
        "emotion",
        "voice_direction",
        "expression",
        "character_action",
        "background",
        "camera",
        "environment_motion",
        "visual_prompt"
    ]

    for index, scene in enumerate(
        scenes,
        start=1
    ):

        if not isinstance(scene, dict):

            raise ValueError(
                f"Scene {index}: expected object"
            )

        scene["id"] = index

        for key in scene_fields:

            if key not in scene:

                raise ValueError(
                    f"Scene {index}: missing {key}"
                )

            if (
                not isinstance(scene[key], str)
                or not scene[key].strip()
            ):

                raise ValueError(
                    f"Scene {index}: invalid {key}"
                )

            scene[key] = scene[key].strip()

        scene["emotion"] = normalize_emotion(
            scene["emotion"]
        )

        scene["expression"] = normalize_emotion(
            scene["expression"]
        )

        scene["character_action"] = normalize_action(
            scene["character_action"]
        )

        scene["camera"] = normalize_camera(
            scene["camera"]
        )

        scene["pause_after_ms"] = int(
            validate_number(
                scene.get("pause_after_ms"),
                100,
                0,
                250
            )
        )

        scene["duration_seconds"] = round(
            validate_number(
                scene.get("duration_seconds"),
                3.0,
                2.0,
                4.0
            ),
            2
        )

        scene = validate_characters(scene)

        scene["visual_prompt"] += (
            ". Empty illustrated environment only. "
            "No people, no stick figures, no silhouettes, "
            "no human reflections, no text. "
            "Clear unobstructed horizontal foreground floor."
        )

        scenes[index - 1] = scene

    narration = " ".join(
        scene["narration"]
        for scene in scenes
    )

    word_count = len(
        narration.split()
    )

    if not 75 <= word_count <= 125:

        raise ValueError(
            f"Invalid word count: {word_count}. "
            "Target 85 to 105 words."
        )

    duration = sum(
        scene["duration_seconds"]
        for scene in scenes
    )

    # Normalize planned duration without
    # regenerating an otherwise valid story.

    if not 45 <= duration <= 55:

        target = 50.0

        per_scene = round(
            target / len(scenes),
            2
        )

        for scene in scenes:

            scene["duration_seconds"] = clamp(
                per_scene,
                2.0,
                4.0
            )

        duration = sum(
            scene["duration_seconds"]
            for scene in scenes
        )

    data["full_narration"] = narration
    data["word_count"] = word_count
    data["estimated_duration"] = round(duration, 2)
    data["scene_count"] = len(scenes)
    data["animation_version"] = "2.0"

    return data


def generate_script():

    config = load_config()
    history = load_history()
    category = select_category(config)

    print(
        f"Category: {category['name']}"
    )

    prompt = build_prompt(
        config,
        category,
        history
    )

    last_error = None

    for attempt in range(1, 4):

        print(
            f"Generating V2 script: {attempt}/3"
        )

        try:

            response = client.messages.create(
                model=MODEL,
                max_tokens=16000,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

        except Exception as error:

            raise RuntimeError(
                "Claude API request failed: "
                f"{type(error).__name__}: {error}"
            ) from error

        try:

            data = parse_response(response)

            data = validate_script(data)

            if data["category"] != category["name"]:

                raise ValueError(
                    "Category does not match "
                    "selected category"
                )

            recent = {
                normalize_topic(
                    item.get("topic", "")
                )
                for item in history[-100:]
                if isinstance(item, dict)
            }

            if normalize_topic(
                data["topic"]
            ) in recent:

                raise ValueError(
                    "Duplicate topic"
                )

            data["created_at"] = datetime.now(
                timezone.utc
            ).isoformat()

            temp_file = SCRIPT_FILE.with_suffix(
                ".tmp"
            )

            temp_file.write_text(
                json.dumps(
                    data,
                    ensure_ascii=False,
                    indent=2
                ),
                encoding="utf-8"
            )

            temp_file.replace(
                SCRIPT_FILE
            )

            character_total = sum(
                len(scene["characters"])
                for scene in data["scenes"]
            )

            multi_character_scenes = sum(
                len(scene["characters"]) > 1
                for scene in data["scenes"]
            )

            print(
                "V2 script generated successfully"
            )

            print(f"Title: {data['title']}")
            print(f"Topic: {data['topic']}")
            print(f"Scenes: {data['scene_count']}")
            print(f"Words: {data['word_count']}")

            print(
                "Planned duration: "
                f"{data['estimated_duration']} seconds"
            )

            print(
                f"Character appearances: {character_total}"
            )

            print(
                "Multi-character scenes: "
                f"{multi_character_scenes}"
            )

            print(
                f"Saved to: {SCRIPT_FILE}"
            )

            return data

        except (
            ValueError,
            TypeError,
            KeyError
        ) as error:

            last_error = error

            print(
                f"Attempt {attempt} failed: {error}"
            )

            prompt += (
                "\nPrevious output failed validation: "
                f"{error}\n"
                "Correct the problem. "
                "Return valid JSON only."
            )

    raise RuntimeError(
        f"Script generation failed: {last_error}"
    )


if __name__ == "__main__":

    generate_script()
