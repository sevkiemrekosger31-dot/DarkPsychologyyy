
import os
import json
import random
import math
import re
import unicodedata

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

ALLOWED_ACTIONS = {
    "standing",
    "walking",
    "sitting",
    "working",
    "hugging",
    "crying",
    "lowering the head",
    "arguing",
    "comforting",
    "holding hands",
    "smiling",
    "phone",
    "door"
}

ALLOWED_CAMERAS = {
    "wide shot",
    "slow zoom in",
    "slow zoom out",
    "close up",
    "face close up",
    "horizontal tracking",
    "vertical pan",
    "static shot"
}

ALLOWED_STYLES = {
    "classic",
    "short_hair",
    "long_hair"
}

ALLOWED_MUSIC = {
    "emotional_piano",
    "melancholic_ambient",
    "warm_hopeful",
    "subtle_mystery",
    "peaceful_cinematic"
}


def clamp(value, minimum, maximum):

    return max(
        minimum,
        min(maximum, value)
    )


def number(value, default, minimum, maximum):

    try:

        if isinstance(value, bool):
            return default

        value = float(value)

        if not math.isfinite(value):
            return default

        return clamp(
            value,
            minimum,
            maximum
        )

    except (ValueError, TypeError):

        return default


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
            category["weight"]
            for category in categories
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
You are the lead screenwriter, animation director,
cinematographer and emotional voice director
for DarkPsychologyyy.

TARGET AUDIENCE:

English-speaking adults in the United States.

CHANNEL CONFIGURATION:

{json.dumps(config, ensure_ascii=False, indent=2)}

SELECTED CATEGORY:

{json.dumps(category, ensure_ascii=False, indent=2)}

RECENT CONTENT TO AVOID:

{json.dumps(history[-100:], ensure_ascii=False)}

The production rules below take priority over
older visual and duration settings in the configuration.

MISSION:

Create a deeply relatable emotional animated
short film using simple 2D stick figures.

Make viewers recognize themselves, their
relationships or their own emotional experiences.

Tell stories instead of delivering generic lectures.

CONTENT SUBJECTS:

Marriage.
Love.
Relationships.
Communication.
Invisible emotional burdens.
Financial pressure.
Loneliness.
Family.
Parenthood.
Emotional exhaustion.
Depression awareness.
Childhood experiences.
Manipulation awareness.
Human behavior.
Trust.
Betrayal.
Gratitude.
Self-respect.
Emotional intelligence.
Personal growth.

Possible story examples:

A husband spends the entire day carrying
responsibilities but smiles when he sees his family.

A wife feels emotionally exhausted but cannot
find the words to explain what she is feeling.

Two people love each other but slowly stop
communicating.

Someone feels lonely even when surrounded
by people.

A person finally recognizes a manipulative
relationship pattern.

Choose ONE central subject.

Do not repeat recent topics.

Do not diagnose viewers.
Do not invent psychological research.
Do not use gender stereotypes.
Do not romanticize depression.
Do not present manipulation as a desirable skill.
Encourage appropriate support when relevant.

STORY STRUCTURE:

1. Immediate emotional hook.
2. Establish the situation visually.
3. Develop the emotional conflict.
4. Show a meaningful turning point.
5. Deliver a memorable ending.

The opening must create curiosity within
the first two seconds.

Do not introduce the channel.

Avoid generic motivational speeches.

Show specific recognizable human experiences.

NARRATION:

Natural American English.

Target 85 to 105 spoken words.

Accepted range: 75 to 115 words.

Create 15 to 18 scenes.

Each scene should contain a short meaningful
piece of narration.

Target planned duration: 45 to 55 seconds.

Each planned scene lasts 2 to 4 seconds.

Avoid unnecessary pauses.

The final sentence should feel emotionally
connected to the opening.

VOICE DIRECTION:

Assign a specific emotion to each scene.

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

Use believable human delivery.

Sad narration should sound vulnerable.

Happy narration should sound genuinely warm.

Angry narration should sound controlled.

Hopeful endings should become uplifting.

Do not exaggerate crying or emotional distress.

pause_after_ms must be between 0 and 200.

Normally use 50 to 120 milliseconds.

VISUAL STYLE:

All human characters are animated 2D stick figures.

Cream-colored round heads.

Bold dark line arms, legs and torso.

Simple expressive eyes and mouths.

Consistent character appearance.

Cinematic illustrated environments.

No realistic human anatomy.
No realistic people.
No photorealism.
No anime.
No 3D characters.

CHARACTER IDENTITY SYSTEM:

Create a cast of one to three recurring characters.

Each character must have a permanent character_id.

Example:

A
B
C

Each character must have a consistent style:

classic
short_hair
long_hair

Hair styles distinguish characters visually.

Do not change a character's style between scenes.

Use distinct styles for recurring characters
whenever possible.

Character appearance is independent of gender.

Adult scale: approximately 1.45 to 1.70.

Child scale: approximately 0.85 to 1.10.

Maintain the same scale for each character
throughout the story.

Use camera movement instead of changing
character scale for close-ups.

Each scene must explicitly define its visible
characters.

Do not show every character in every scene.

Use the characters required by the story.

CHARACTER ACTION SYSTEM:

The animation engine supports these actions:

standing
walking
sitting
working
hugging
crying
lowering the head
arguing
comforting
holding hands
smiling
phone
door

Use ONLY these actions.

ACTION DETAILS:

standing:
Character stands naturally with subtle movement.

walking:
Character walks in the specified facing direction.

sitting:
The animation engine automatically draws a chair.
The character sits on that chair.

working:
The animation engine automatically draws a chair,
desk and notebook.
The character performs a simple working gesture.

phone:
The animation engine draws a phone in the
character's hand.

door:
The animation engine draws a door and animates
the door opening.

hugging:
Exactly two characters approach and embrace.

holding hands:
Exactly two characters reach toward each other.

crying:
Character raises hands toward the face
and displays animated tears.

lowering the head:
Character gradually lowers the head.

arguing:
Character performs an expressive arm gesture.

comforting:
Character reaches toward another person.

smiling:
Character displays a warm facial expression.

Do not request unsupported actions such as
driving, eating, cooking, typing on a laptop,
lying in bed or climbing stairs.

Do not describe actions that cannot be shown
by the animation engine.

The narration and character action must agree.

If narration says a person is sitting,
use sitting or working.

If narration says a person opens a door,
use door.

If narration says a person checks a phone,
use phone.

If narration says two people hug,
use hugging for both characters.

EMOTIONAL TRANSITIONS:

Each character has:

expression
end_expression

These can be different.

Example:

expression: exhausted
end_expression: happy

This represents a character who begins tired
and smiles toward the end of the scene.

Use emotional transitions at meaningful moments.

Do not change expressions randomly.

For a character who remains sad:

expression: sad
end_expression: sad

CHARACTER POSITIONING:

x is the normalized horizontal position.

0.0 means the left edge.
1.0 means the right edge.

Keep x between 0.18 and 0.82.

ground_y is the foot contact position.

Default ground_y: 0.76.

Characters sharing the same floor must have
the same ground_y.

Facing values:

1 means right.
-1 means left.

For a conversation:

Character A x: 0.32, facing: 1.
Character B x: 0.68, facing: -1.

For walking together:

Both characters face the same direction.

For hugging:

Character A x: 0.41, facing: 1.
Character B x: 0.59, facing: -1.

Both use hugging.

For holding hands:

Character A x: 0.36, facing: 1.
Character B x: 0.64, facing: -1.

Both use holding hands.

For opening a door:

Use one character.

Place the character around x: 0.35 when
facing right.

Place the character around x: 0.65 when
facing left.

For working:

Use one character when possible.

Leave space in front of the character
for the procedural desk.

For a lonely scene:

Use one character.

Avoid placing the character in the center
of every single scene.

BACKGROUND GENERATION:

Backgrounds are generated separately.

The background MUST contain no humans,
stick figures, human silhouettes or reflections.

The animation engine draws all characters.

The animation engine also draws interactive
chairs, desks, notebooks, phones and doors.

Do NOT request those interactive objects
inside the generated background.

For sitting scenes:

Describe an empty room with a clear floor
where the animation engine can place a chair.

For working scenes:

Describe an office environment with an
unobstructed foreground.

Do not request a foreground desk or chair.

For door scenes:

Describe a room with a clear empty wall
and floor where the engine can draw a door.

Do not request another foreground door.

For phone scenes:

Do not request a phone in the background.

Use a clearly visible horizontal floor plane.

Avoid steep slopes and impossible perspectives.

The foot contact position is approximately
76 percent down from the top of the image.

Keep the central foreground unobstructed.

Furniture and decorative objects can appear
in the distant background or at the edges.

Do not place objects over the characters.

Maintain consistent visual atmosphere for
scenes taking place in the same location.

LOCATION CONTINUITY:

Each scene must include location_id.

Reuse the same location_id for the same
physical environment and lighting conditions.

Examples:

office_day
street_evening
living_room_night
bedroom_night

Scenes with the same location_id should have
the same background description.

Use a new location_id when the location
or lighting meaningfully changes.

CAMERA SYSTEM:

Allowed camera descriptions:

wide shot
slow zoom in
slow zoom out
close up
face close up
horizontal tracking
vertical pan
static shot

Use wide shots for physical interactions.

Use face close up for emotional revelations.

Use horizontal tracking for walking.

Use focus_character to identify the visible
character that the camera should focus on.

focus_character is a zero-based index
inside the scene characters array.

Use close-ups intentionally.

Avoid repeating the same camera for
more than two consecutive scenes.

ENVIRONMENT MOTION:

Allowed examples:

none
rain
floating dust
light particles

Rain is appropriate for outdoor scenes.

Avoid rain inside buildings.

Use environmental movement sparingly.

MUSIC:

Choose one mood:

emotional_piano
melancholic_ambient
warm_hopeful
subtle_mystery
peaceful_cinematic

OUTPUT FORMAT:

Return ONLY valid JSON.

No markdown.
No explanations.

Use this exact structure:

{{
  "title": "Compelling English YouTube title",
  "topic": "Specific original topic",
  "category": "{category['name']}",
  "description": "Short English YouTube description",
  "hashtags": [
    "#Psychology",
    "#Relationships",
    "#Shorts"
  ],
  "tags": [
    "psychology",
    "emotional storytelling",
    "human behavior"
  ],
  "music_mood": "emotional_piano",
  "character_reference": "Consistent cinematic 2D stick figures",
  "cast": [
    {{
      "character_id": "A",
      "role": "Main character",
      "style": "short_hair",
      "scale": 1.60
    }},
    {{
      "character_id": "B",
      "role": "Partner",
      "style": "long_hair",
      "scale": 1.55
    }}
  ],
  "scenes": [
    {{
      "id": 1,
      "duration_seconds": 3.0,
      "narration": "He smiled when he got home.",
      "emotion": "exhausted",
      "voice_direction": "Quiet and vulnerable",
      "pause_after_ms": 100,
      "expression": "exhausted",
      "character_action": "standing",
      "ground_y": 0.76,
      "location_id": "living_room_evening",
      "background": "Warm illustrated living room with unobstructed foreground floor",
      "camera": "wide shot",
      "focus_character": 0,
      "environment_motion": "floating dust",
      "visual_prompt": "Cinematic illustrated empty living room, amber evening light, clear horizontal foreground floor, no people, no text",
      "characters": [
        {{
          "character_id": "A",
          "x": 0.32,
          "ground_y": 0.76,
          "scale": 1.60,
          "style": "short_hair",
          "expression": "exhausted",
          "end_expression": "happy",
          "action": "standing",
          "facing": 1
        }},
        {{
          "character_id": "B",
          "x": 0.68,
          "ground_y": 0.76,
          "scale": 1.55,
          "style": "long_hair",
          "expression": "loving",
          "end_expression": "loving",
          "action": "comforting",
          "facing": -1
        }}
      ]
    }}
  ]
}}

Generate all 15 to 18 scenes.

Use 85 to 105 narration words.

Maintain character identity and location continuity.

Make the characters physically act out
the emotional story.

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

    value = aliases.get(value, value)

    if value not in ALLOWED_EMOTIONS:
        return "neutral"

    return value


def normalize_action(value):

    value = str(value).strip().lower()

    if value in ALLOWED_ACTIONS:
        return value

    aliases = [
        ("phone", "phone"),
        ("door", "door"),
        ("hug", "hugging"),
        ("holding hands", "holding hands"),
        ("walk", "walking"),
        ("run", "walking"),
        ("sit", "sitting"),
        ("work", "working"),
        ("writ", "working"),
        ("desk", "working"),
        ("cry", "crying"),
        ("wip", "crying"),
        ("argu", "arguing"),
        ("point", "arguing"),
        ("comfort", "comforting"),
        ("reach", "comforting"),
        ("lower", "lowering the head"),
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

    if "face" in value:
        return "face close up"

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


def normalize_style(value):

    value = str(value).strip().lower()

    aliases = {
        "male": "short_hair",
        "man": "short_hair",
        "female": "long_hair",
        "woman": "long_hair",
        "character_a": "short_hair",
        "character_b": "long_hair"
    }

    value = aliases.get(value, value)

    if value not in ALLOWED_STYLES:
        return "classic"

    return value


def normalize_facing(value):

    try:

        return -1 if float(value) < 0 else 1

    except (TypeError, ValueError):

        return 1


def validate_cast(data):

    supplied = data.get("cast")

    if not isinstance(supplied, list):
        raise ValueError("Missing cast array")

    if not 1 <= len(supplied) <= 3:
        raise ValueError("Cast must contain 1 to 3 characters")

    cast = {}

    for index, character in enumerate(supplied):

        if not isinstance(character, dict):
            raise ValueError("Invalid cast character")

        character_id = str(
            character.get(
                "character_id",
                chr(65 + index)
            )
        ).strip().upper()

        if not character_id:
            raise ValueError("Empty character ID")

        if character_id in cast:
            raise ValueError("Duplicate character ID")

        cast[character_id] = {
            "character_id": character_id,
            "role": str(
                character.get("role", "Character")
            ),
            "style": normalize_style(
                character.get("style", "classic")
            ),
            "scale": number(
                character.get("scale"),
                1.60,
                0.85,
                1.70
            )
        }

    if len(cast) > 1:

        used_styles = set()

        for character in cast.values():

            style = character["style"]

            if style in used_styles:

                for alternative in (
                    "short_hair",
                    "long_hair",
                    "classic"
                ):

                    if alternative not in used_styles:

                        character["style"] = alternative
                        break

            used_styles.add(character["style"])

    data["cast"] = list(cast.values())

    return cast


def validate_characters(scene, cast):

    ground = number(
        scene.get("ground_y"),
        0.76,
        0.70,
        0.82
    )

    scene["ground_y"] = ground

    supplied = scene.get("characters")

    if not isinstance(supplied, list):
        raise ValueError(
            f"Scene {scene['id']}: missing characters"
        )

    if not 1 <= len(supplied) <= 3:
        raise ValueError(
            f"Scene {scene['id']}: invalid character count"
        )

    characters = []
    used_ids = set()

    for character in supplied:

        if not isinstance(character, dict):
            raise ValueError("Invalid character")

        character_id = str(
            character.get("character_id", "")
        ).strip().upper()

        if character_id not in cast:

            raise ValueError(
                f"Unknown character ID: {character_id}"
            )

        if character_id in used_ids:

            raise ValueError(
                f"Duplicate character in scene: {character_id}"
            )

        used_ids.add(character_id)

        identity = cast[character_id]

        expression = normalize_emotion(
            character.get(
                "expression",
                scene["expression"]
            )
        )

        action = normalize_action(
            character.get(
                "action",
                scene["character_action"]
            )
        )

        if action == "smiling":
            expression = "happy"

        characters.append({
            "character_id": character_id,
            "x": number(
                character.get("x"),
                0.50,
                0.18,
                0.82
            ),
            "ground_y": ground,
            "scale": identity["scale"],
            "style": identity["style"],
            "expression": expression,
            "end_expression": normalize_emotion(
                character.get(
                    "end_expression",
                    expression
                )
            ),
            "action": action,
            "facing": normalize_facing(
                character.get("facing", 1)
            )
        })

    focus_index = int(
        number(
            scene.get("focus_character"),
            0,
            0,
            len(characters) - 1
        )
    )

    focus_id = characters[focus_index]["character_id"]

    characters.sort(
        key=lambda item: item["x"]
    )

    actions = {
        character["action"]
        for character in characters
    }

    if (
        "hugging" in actions
        or "holding hands" in actions
    ) and len(characters) != 2:

        raise ValueError(
            "Hugging and holding hands require two characters"
        )

    if len(characters) == 1:

        character = characters[0]

        if character["action"] == "door":

            character["x"] = (
                0.35
                if character["facing"] == 1
                else 0.65
            )

            scene["camera"] = "wide shot"

        elif character["action"] == "working":

            character["x"] = (
                0.32
                if character["facing"] == 1
                else 0.68
            )

            scene["camera"] = "wide shot"

        elif character["action"] == "sitting":

            character["x"] = clamp(
                character["x"],
                0.30,
                0.70
            )

        else:

            character["x"] = clamp(
                character["x"],
                0.25,
                0.75
            )

    elif len(characters) == 2:

        if "door" in actions or "working" in actions:

            raise ValueError(
                "Door and working scenes require one character"
            )

        if "hugging" in actions:

            characters[0]["x"] = 0.41
            characters[1]["x"] = 0.59

            characters[0]["facing"] = 1
            characters[1]["facing"] = -1

            for character in characters:

                character["action"] = "hugging"

            scene["camera"] = "wide shot"

        elif "holding hands" in actions:

            characters[0]["x"] = 0.36
            characters[1]["x"] = 0.64

            characters[0]["facing"] = 1
            characters[1]["facing"] = -1

            for character in characters:

                character["action"] = "holding hands"

            scene["camera"] = "wide shot"

        elif all(
            character["action"] == "walking"
            for character in characters
        ):

            direction = characters[0]["facing"]

            characters[0]["x"] = 0.32
            characters[1]["x"] = 0.62

            for character in characters:

                character["facing"] = direction

            scene["camera"] = "horizontal tracking"

        else:

            characters[0]["x"] = 0.30
            characters[1]["x"] = 0.70

            characters[0]["facing"] = 1
            characters[1]["facing"] = -1

    elif len(characters) == 3:

        if actions.intersection({
            "working",
            "door",
            "hugging",
            "holding hands"
        }):

            raise ValueError(
                "Unsupported three-character interaction"
            )

        positions = [
            0.22,
            0.50,
            0.78
        ]

        for index, character in enumerate(characters):

            character["x"] = positions[index]

        scene["camera"] = "wide shot"

    scene["characters"] = characters

    scene["focus_character"] = next(
        index
        for index, character in enumerate(characters)
        if character["character_id"] == focus_id
    )

    primary = characters[scene["focus_character"]]

    scene["expression"] = primary["expression"]
    scene["character_action"] = primary["action"]

    return scene


def validate_script(data):

    if not isinstance(data, dict):
        raise ValueError("Expected JSON object")

    required = [
        "title",
        "topic",
        "category",
        "description",
        "hashtags",
        "tags",
        "music_mood",
        "character_reference",
        "cast",
        "scenes"
    ]

    for key in required:

        if key not in data:
            raise ValueError(f"Missing field: {key}")

    for key in (
        "title",
        "topic",
        "category",
        "description",
        "character_reference"
    ):

        if (
            not isinstance(data[key], str)
            or not data[key].strip()
        ):

            raise ValueError(
                f"Invalid text field: {key}"
            )

        data[key] = data[key].strip()

    for key in ("hashtags", "tags"):

        if not isinstance(data[key], list):
            raise ValueError(f"Invalid list: {key}")

        data[key] = [
            value.strip()
            for value in data[key]
            if isinstance(value, str)
            and value.strip()
        ]

    if data["music_mood"] not in ALLOWED_MUSIC:

        data["music_mood"] = "emotional_piano"

    cast = validate_cast(data)

    scenes = data["scenes"]

    if not isinstance(scenes, list):
        raise ValueError("Scenes must be a list")

    if not 15 <= len(scenes) <= 18:

        raise ValueError(
            f"Invalid scene count: {len(scenes)}"
        )

    required_scene_fields = [
        "narration",
        "emotion",
        "voice_direction",
        "expression",
        "character_action",
        "background",
        "camera",
        "environment_motion",
        "visual_prompt",
        "location_id"
    ]

    locations = {}

    for index, scene in enumerate(
        scenes,
        start=1
    ):

        if not isinstance(scene, dict):
            raise ValueError("Invalid scene")

        scene["id"] = index

        for key in required_scene_fields:

            if (
                key not in scene
                or not isinstance(scene[key], str)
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
            number(
                scene.get("pause_after_ms"),
                100,
                0,
                200
            )
        )

        scene["duration_seconds"] = round(
            number(
                scene.get("duration_seconds"),
                3.0,
                2.0,
                4.0
            ),
            2
        )

        location_id = re.sub(
            r"[^a-z0-9_-]+",
            "_",
            scene["location_id"].lower()
        ).strip("_")

        if not location_id:
            location_id = f"location_{index}"

        scene["location_id"] = location_id

        if location_id not in locations:

            locations[location_id] = scene["background"]

        else:

            scene["background"] = locations[location_id]

        scene = validate_characters(
            scene,
            cast
        )

        props = set()

        for character in scene["characters"]:

            action = character["action"]

            if action == "sitting":

                props.add("chair")

            elif action == "working":

                props.update([
                    "chair",
                    "desk",
                    "notebook"
                ])

            elif action == "phone":

                props.add("phone")

            elif action == "door":

                props.add("door")

        scene["procedural_props"] = sorted(props)

        scene["visual_prompt"] += (
            ". Empty cinematic illustrated environment. "
            "No humans, no stick figures, no silhouettes, "
            "no human reflections, no text. "
            "Clear unobstructed horizontal foreground floor."
        )

        if props:

            scene["visual_prompt"] += (
                " The animation engine separately draws: "
                + ", ".join(sorted(props))
                + ". Do not draw these interactive props "
                "in the foreground."
            )

        scenes[index - 1] = scene

    narration = " ".join(
        scene["narration"]
        for scene in scenes
    )

    word_count = len(narration.split())

    if not 75 <= word_count <= 115:

        raise ValueError(
            f"Invalid word count: {word_count}. "
            "Target 85 to 105 words."
        )

    duration = sum(
        scene["duration_seconds"]
        for scene in scenes
    )

    if not 45 <= duration <= 55:

        per_scene = round(
            50.0 / len(scenes),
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
    data["animation_version"] = "3.0"

    data["location_count"] = len(locations)

    return data


def generate_script():

    client = Anthropic(
        api_key=os.environ["ANTHROPIC_API_KEY"]
    )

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
            f"Generating V3 script: {attempt}/3"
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
                    "Category does not match selected category"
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

                raise ValueError("Duplicate topic")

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

            temp_file.replace(SCRIPT_FILE)

            multi_character_scenes = sum(
                len(scene["characters"]) > 1
                for scene in data["scenes"]
            )

            prop_scenes = sum(
                bool(scene["procedural_props"])
                for scene in data["scenes"]
            )

            emotional_transitions = sum(
                character["expression"]
                != character["end_expression"]
                for scene in data["scenes"]
                for character in scene["characters"]
            )

            print("=" * 60)
            print("V3 SCRIPT GENERATED")
            print(f"Title: {data['title']}")
            print(f"Topic: {data['topic']}")
            print(f"Scenes: {data['scene_count']}")
            print(f"Words: {data['word_count']}")
            print(f"Cast: {len(data['cast'])}")
            print(f"Locations: {data['location_count']}")

            print(
                "Planned duration: "
                f"{data['estimated_duration']}s"
            )

            print(
                "Multi-character scenes: "
                f"{multi_character_scenes}"
            )

            print(
                f"Prop scenes: {prop_scenes}"
            )

            print(
                "Emotional transitions: "
                f"{emotional_transitions}"
            )

            print(f"Saved to: {SCRIPT_FILE}")
            print("=" * 60)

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
                "Correct the problem and return "
                "complete valid JSON only."
            )

    raise RuntimeError(
        f"Script generation failed: {last_error}"
    )


if __name__ == "__main__":

    generate_script()
