
import os
import json
import random
import math
import re
import unicodedata

from pathlib import Path
from datetime import datetime, timezone
from itertools import groupby
from reserve_stories import candidates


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
    "neutral", "sad", "crying", "happy",
    "exhausted", "mysterious", "loving",
    "worried", "hopeful", "angry"
}

ALLOWED_ACTIONS = {
    "standing", "walking", "sitting",
    "working", "hugging", "crying",
    "lowering the head", "arguing",
    "comforting", "holding hands",
    "smiling", "phone", "door"
}

ALLOWED_CAMERAS = {
    "wide shot", "slow zoom in",
    "slow zoom out", "close up",
    "face close up", "horizontal tracking",
    "vertical pan", "static shot"
}

ALLOWED_STYLES = {
    "classic", "short_hair", "long_hair"
}

ALLOWED_MUSIC = {
    "emotional_piano",
    "melancholic_ambient",
    "warm_hopeful",
    "subtle_mystery",
    "peaceful_cinematic"
}


def clamp(value, minimum, maximum):
    return max(minimum, min(maximum, value))


def number(value, default, minimum, maximum):

    try:

        if isinstance(value, bool):
            return default

        value = float(value)

        if not math.isfinite(value):
            return default

        return clamp(value, minimum, maximum)

    except (ValueError, TypeError):

        return default


def safe_text(value, default=""):

    if isinstance(value, str) and value.strip():
        return value.strip()

    return default


def load_config():

    return json.loads(
        CONFIG_FILE.read_text(encoding="utf-8")
    )


def load_history():

    if HISTORY_FILE.exists():

        data = json.loads(
            HISTORY_FILE.read_text(encoding="utf-8")
        )

        if isinstance(data, list):
            return data

        raise ValueError("Invalid topic history")
    if os.environ.get("GITHUB_ACTIONS") == "true":
        raise ValueError("Missing topic history")
    return []


def select_category(config, history=()):

    categories = config["content"]["categories"]

    # Keep the existing mix. After two other subjects, return to a human
    # relationship in a visible scene. Avoid consecutive category repeats.
    label = "Marriage and Relationships"
    recent = [row.get("category") for row in history[-2:]]
    if len(recent)==2 and label not in recent:
        match=next((row for row in categories if row["name"]==label), None)
        if match:
            return match
    if recent:
        categories=[c for c in categories if c["name"]!=recent[-1]] or categories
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


# Before the opening was recorded in topic_history.json these two episodes
# used the very same line. Seed the guard without rewriting the upload ledger.
ARCHIVE_OPENINGS = (
    "She almost threw it away.",  # 7aJwuOj2edQ and m3Sr1sIfoH4
    "He brought it up once.",     # XDIWnfJEmoM
)


def opening_line(story):
    # Use the first five spoken words across cuts. Short first beats can
    # otherwise hide a recycled opener by moving a word to the next shot.
    value = safe_text(story.get("opening"))
    if not value:
        value = " ".join(safe_text(scene.get("narration"))
                         for scene in story.get("scenes", [])[:5])
    return " ".join(value.split()[:5])


def opening_key(value):
    words = normalize_topic(value).split()[:5]
    if len(words) == 5 and words[0] in ("she", "he", "they", "we", "i"):
        words[0] = "person"
    return tuple(words)


def closing_line(story):
    # A final sentence often straddles two or three shots. Read old ledgers
    # without a closing excerpt as unknown, never as a match.
    value = safe_text(story.get("closing")) or " ".join(
        safe_text(s.get("narration")) for s in story.get("scenes", [])[-4:])
    return " ".join(value.split()[-10:])


def same_premise(a, b):
    # High overlap in specific words catches light rewrites with new titles.
    ignore = set("the and but that this from with when then they her his she their for into".split())
    def words(text):
        return {w for w in normalize_topic(text).split() if len(w) > 2} - ignore
    left, right = words(a), words(b)
    common = len(left & right)
    return common >= 7 and common >= .80 * len(left | right)


DIRECTIONS = (
    "A rushed assumption. Let the other person correct it with a visible action.",
    "One person sets a boundary. Show the cost of respecting it the next time.",
    "Track a task nobody notices. Show who takes responsibility without being asked.",
    "Show a failed repair, then a small workable compromise. Leave one cost visible.",
    "Two people remember one promise differently. Let a choice resolve it.",
    "Show someone asking for help early. Let the response change the plan.",
)


def prompt_history(history):
    # Exclude internal identifiers and timestamps. The first line and the
    # premise are useful to the writer, delivery metadata is not.
    return [dict(title=row.get("title", ""), topic=row["topic"],
                 category=row.get("category", ""), opening=opening_line(row))
            for row in history[-100:]]


def build_prompt(config, category, history):

    return f"""
You are the lead screenwriter, animation director,
cinematographer and emotional voice director
for DarkPsychologyyy.

TARGET AUDIENCE:

English-speaking adults in the United States.

CHANNEL CONFIGURATION:

{json.dumps(config, ensure_ascii=False, separators=(",", ":"))}

SELECTED CATEGORY:

{json.dumps(category, ensure_ascii=False, indent=2)}

RECENT CONTENT TO AVOID:

{json.dumps(prompt_history(history), ensure_ascii=False, separators=(",", ":"))}

Never recycle an opening, even with a different pronoun or punctuation.
Also avoid these previously used openings: {json.dumps(ARCHIVE_OPENINGS)}

The production rules below take priority over
older visual and duration settings.

MISSION:

Create a deeply relatable emotional animated
short film using simple 2D stick figures.

Make viewers recognize themselves, their
relationships and their emotional experiences.

Tell specific human stories instead of
generic motivational lectures.

Use the selected category. Direction for this episode:
{DIRECTIONS[len(history) % len(DIRECTIONS)]}
Choose your own concrete setting, physical action and consequence.
Include the conflict AND outcome in topic. Changing names or props alone is a repeat.
Give the audience one useful observation through behavior. No expert persona,
medical claims or promises, fictional events presented as news, or shock bait.
Do not copy these recent final lines:
{json.dumps([closing_line(r) for r in history[-5:] if closing_line(r)], ensure_ascii=False)}

Do not diagnose viewers.
Do not invent psychological research.
Do not use gender stereotypes.
Do not romanticize depression.
Do not glorify manipulation.
Encourage appropriate support when relevant.

STORY STRUCTURE:

1. Immediate emotional hook.
2. Establish the situation visually.
3. Develop emotional conflict.
4. Show a meaningful turning point.
5. Deliver a memorable ending.

The opening must create curiosity
within the first two seconds.

Do not introduce the channel.

Use specific recognizable human experiences.
Build the title around one person changing what they do with another person.
Put both the gesture and its cost in the first two shots. A silent listener
can react with posture, eyes or a hand before speaking. Enact the changed
gesture at the end. Do not reuse the gestures from recent titles.

NARRATION:

Natural American English.

Target 85 to 105 spoken words.

Keep the whole narration below 120 words. Give most shots a single thought, three to eight words.

Create exactly 16 scenes.

Each scene must contain a meaningful
piece of narration.

Target planned duration: 45 to 55 seconds.

Each planned scene lasts 2 to 4 seconds.

Avoid unnecessary pauses.

The final sentence should feel emotionally
connected to the opening.

VOICE DIRECTION:

Assign a specific emotion to every scene.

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

Do not exaggerate emotional distress.

pause_after_ms must be between 0 and 200.

Normally use 50 to 120 milliseconds.

VISUAL STYLE:

All human characters are animated
2D stick figures.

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

Create a cast of one to three recurring
characters.

Each character has a permanent character_id.

Examples:

A
B
C

Each character must have a consistent style:

classic
short_hair
long_hair

Hair styles distinguish characters visually.

V6 CHARACTER DESIGN:
For a husband, father, boyfriend or male lead use short_hair.
For a wife, mother, girlfriend or female lead use long_hair.
These are the channel's visual conventions, not claims about real people.
Use classic only when a neutral design is needed; it renders like short_hair.
Prefer one or two recurring characters. Do not introduce a third unless necessary.
Never change a character's hairstyle to distinguish two people with the same style.
Distinguish such characters through consistent positions, roles and scale.

Do not change character style between scenes.

Use distinct styles where appropriate; never override a character identity.

Character appearance is independent of gender.

Adult scale: 1.45 to 1.70.
Child scale: 0.85 to 1.10.

Maintain consistent scale for each character.

Use camera movement instead of changing
character scale for close-ups.

Each scene must explicitly define
its visible characters.

Do not show every character in every scene.

Use only characters required by the story.

CHARACTER ACTION SYSTEM:

Supported actions:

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

Use ONLY supported actions.

standing:
Natural subtle body movement.

walking:
Walk in the specified facing direction.
Use walking for travel or arrivals, with enough time for a few steps.
Do not use walking as a substitute for an unsupported action.
Prefer a single walking character per scene, with a clear foreground floor.
Use varied supported actions throughout the story.
Other actions use procedural animation, not recorded motion.
Show emotional changes through expression and end_expression.
For dialogue use standing, comforting or arguing as appropriate; do not imply lip sync.

sitting:
The animation engine draws a chair.

working:
The engine draws a chair, desk and notebook.

phone:
The engine draws a phone in the hand.

door:
The engine draws and animates a door.

hugging:
Exactly two characters approach and embrace.

holding hands:
Exactly two characters reach toward each other.

crying:
Hands move toward the face with animated tears.

lowering the head:
The character gradually lowers their head.

arguing:
Expressive arm gestures.

comforting:
Reach toward another person.

smiling:
Warm facial expression.

Do not request unsupported actions such as
driving, eating, cooking, typing on a laptop,
lying in bed or climbing stairs.

Narration and visible action must agree.

If narration says a person is sitting,
use sitting or working.

If narration says a person opens a door,
use door.

If narration says a person checks a phone,
use phone.

If narration says two people hug,
use hugging for both characters.

EMOTIONAL TRANSITIONS:

Every character has:

expression
end_expression

Example:

expression: exhausted
end_expression: happy

This represents a character who begins tired
and smiles toward the end of the scene.

Use emotional transitions at meaningful moments.

Do not change expressions randomly.

If emotion remains unchanged,
use the same value for both fields.

CHARACTER POSITIONING:

x is normalized horizontal position.

Keep x between 0.18 and 0.82.

ground_y is the foot contact position.

Default ground_y: 0.76.

Characters sharing a floor must have
the same ground_y.

Facing values:

1 means right.
-1 means left.

Conversation:

Character A x: 0.32, facing: 1.
Character B x: 0.68, facing: -1.

Walking together:

Both characters face the same direction.

Hugging:

Character A x: 0.41, facing: 1.
Character B x: 0.59, facing: -1.

Both use hugging.

Holding hands:

Character A x: 0.36, facing: 1.
Character B x: 0.64, facing: -1.

Both use holding hands.

Opening a door:

Use one character.

Place character around x: 0.35
when facing right.

Place character around x: 0.65
when facing left.

Working:

Use one character.

Leave space in front of the character
for the procedural desk.

Lonely scenes:

Use one character.

Avoid placing the character in the center
of every single scene.

BACKGROUND GENERATION:

Plan one illustrated background per physical place for the whole story.
Keep all 16 story beats. Move to a different place only when
the action or story calls for it. Stage the whole story in two or three real places.
Keep the same place for a continuous conversation, reaction or gesture.
Make each beat visually legible through acting, focus, props and framing.
Respect screen direction and character positions across consecutive shots.

Do not use extreme perspectives.

Backgrounds are generated separately.

The background must contain no humans,
stick figures, silhouettes or reflections.

The animation engine draws all characters.

The animation engine also draws interactive
chairs, desks, notebooks, phones and doors.

Do not request these interactive objects
in the foreground of generated backgrounds.

Sitting scenes:

Describe an empty room with clear floor
space for the procedural chair.

Working scenes:

Keep the current setting with unobstructed foreground.
Only one character may be visible for working or door actions.

Do not request a foreground desk or chair.

Door scenes:

Describe a room with clear empty wall
and floor space for the procedural door.

Phone scenes:

Do not request a foreground phone.

Use a clearly visible horizontal floor plane.

Avoid steep slopes and impossible perspectives.

The foot contact position is approximately
76 percent down from the top.

Keep the central foreground unobstructed.

Furniture and decorative objects may appear
in distant backgrounds or at the edges.

LOCATION CONTINUITY:

Each scene has a stable location_id, background and time_of_day.
Use a short English snake_case ID for the physical space only.
Return to the exact same ID and background even after a cutaway.
A different room, building or outdoor setting needs a different ID.
Distinguish similar rooms in separate homes, e.g. home_kitchen vs moms_kitchen.
Do not use a scene number, time, lighting, mood, shot, object or action
as a new place. A window close-up in the living room is still living_room.
Example: living_room -> living_room -> kitchen -> living_room uses two images.
Describe the permanent layout and distinctive details in background.
Put time changes only in time_of_day (morning, day, evening, night).
Keep time consistent unless the story indicates a real passage of time.

CAMERA SYSTEM:

Allowed cameras:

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
Use a slow zoom out when a reaction needs space, and a vertical pan to follow
hands up to a face. Use a static shot for a deliberate pause. If a phone message
changes the story, quote the actual message in double quotes (under 36 characters).
Show the reading character in that scene, then show what changed on their face.
Use the listener as focus on the next beat of a conversation. Keep left and right
consistent. Let gestures finish before the location changes.

focus_character is the zero-based index
inside the scene characters array.

Avoid repeating the same camera for more
than two consecutive scenes.

ENVIRONMENT MOTION:

none
rain
floating dust
light particles

Use rain only for appropriate outdoor scenes.

Tie movement to a real light source or weather visible behind the characters.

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
      "location_id": "living_room",
      "time_of_day": "evening",
      "background": "Warm illustrated living room with clear foreground floor",
      "camera": "wide shot",
      "focus_character": 0,
      "environment_motion": "floating dust",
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

Generate all 16 scenes.

Use precisely 16 scenes. Give each shot 5 to 7 spoken words. Aim for 96 words.
Use a four-part sequence. Shots 1-4 take place in A, 5-8 in B, 9-12 in A, 13-15 in B or C, 16 back in A.
A, B and C stand for different real places. Name each and reuse its exact location_id.
For working or door actions show ONE person alone. Cut to the listener on the next shot.
Use a title that names the specific conflict. Avoid vague titles about finding a note or a notebook.
Let the viewer hear one sentence they could use in that situation. Show what happens in response.
Avoid anonymous advice, labels and unsupported claims about someone's motives.
Start with a concrete contradiction in the first five words. Open on an action we can see now. Choose a human gesture the renderer can show. A short walk, a hand being offered, or a door left open can carry a scene. Avoid another found message or hidden handwriting story. Show the anchor in a new context later. Name the people naturally if it helps. By halfway, let a small gesture change what the viewer thinks. Include a line of real dialogue with a visible reaction. Use each person's actual actions. End on a changed action that calls back to the opening. Cut the moral and the summary.
Change the situation from the last five films, even if the wording would be different. In particular, avoid the inattentive spouse at home plot if recently used.
Use two or three locations, a different room or outside by shot six, and no more than five consecutive shots in one place. Use at least four distinct supported actions. Include at least two close shots, an expressive moment without dialogue and a return to the opening setting. Keep the same side for each person across conversation cuts. Couple scenes should alternate focus. Avoid a static monologue. Give two unique details to each location.

Maintain character identity.

Reuse each physical location across shots. Vary the acting and camera
with the story, keeping interactions visible.

Make characters physically act out
the emotional story.

Return valid JSON only.
"""


def parse_response(response):

    if getattr(response, "stop_reason", None) == "max_tokens":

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
        "frustrated": "angry",
        "depressed": "sad",
        "heartbroken": "sad",
        "confused": "worried",
        "calm": "neutral",
        "peaceful": "hopeful",
        "affectionate": "loving",
        "vulnerable": "sad"
    }

    value = aliases.get(value, value)

    if value in ALLOWED_EMOTIONS:
        return value

    for emotion in ALLOWED_EMOTIONS:

        if emotion in value:
            return emotion

    return "neutral"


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
        "character_b": "long_hair",
        "short hair": "short_hair",
        "long hair": "long_hair"
    }

    value = aliases.get(value, value)

    if value not in ALLOWED_STYLES:
        return "classic"

    return value


def normalize_facing(value):

    if isinstance(value, str):

        if value.lower().strip() == "left":
            return -1

        if value.lower().strip() == "right":
            return 1

    try:

        return -1 if float(value) < 0 else 1

    except (TypeError, ValueError):

        return 1


def validate_cast(data):

    supplied = data.get("cast")

    if not isinstance(supplied, list):
        raise ValueError("Missing cast array")

    if not 1 <= len(supplied) <= 3:
        raise ValueError(
            "Cast must contain 1 to 3 characters"
        )

    cast = {}

    for index, character in enumerate(supplied):

        if not isinstance(character, dict):
            raise ValueError("Invalid cast character")

        character_id = safe_text(
            character.get("character_id"),
            chr(65 + index)
        ).upper()

        if character_id in cast:
            raise ValueError("Duplicate character ID")

        cast[character_id] = {
            "character_id": character_id,
            "role": safe_text(
                character.get("role"),
                "Character"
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

    data["cast"] = list(cast.values())

    return cast


def repair_scene_fields(scene, index):

    supplied = scene.get("characters", [])

    primary = (
        supplied[0]
        if isinstance(supplied, list)
        and supplied
        and isinstance(supplied[0], dict)
        else {}
    )

    primary_expression = safe_text(
        primary.get("expression"),
        "neutral"
    )

    primary_action = safe_text(
        primary.get("action"),
        "standing"
    )

    scene["id"] = index

    defaults = {
        "expression": primary_expression,
        "character_action": primary_action,
        "emotion": primary_expression,
        "voice_direction": "Natural emotional delivery",
        "camera": "slow zoom in",
        "environment_motion": "none",
        "background": safe_text(
            scene.get("visual_prompt"),
            "Empty cinematic illustrated room with clear floor"
        )
    }

    for key, default in defaults.items():

        if not safe_text(scene.get(key)):

            scene[key] = default

            print(
                f"Scene {index}: repaired missing {key}"
            )

    return scene


def validate_characters(scene, cast):

    ground = number(
        scene.get("ground_y"),
        0.76,
        0.70,
        0.82
    )

    scene["ground_y"] = ground

    supplied = scene.get("characters")

    if not isinstance(supplied, list) or not supplied:

        first_id = next(iter(cast))

        supplied = [{
            "character_id": first_id,
            "x": 0.50,
            "expression": scene["expression"],
            "end_expression": scene["expression"],
            "action": scene["character_action"],
            "facing": 1
        }]

        print(
            f"Scene {scene['id']}: repaired missing characters"
        )

    characters = []
    used_ids = set()

    for character in supplied[:3]:

        if not isinstance(character, dict):
            continue

        character_id = safe_text(
            character.get("character_id")
        ).upper()

        if character_id not in cast:

            available = [
                key for key in cast
                if key not in used_ids
            ]

            if not available:
                continue

            character_id = available[0]

        if character_id in used_ids:
            continue

        used_ids.add(character_id)

        identity = cast[character_id]

        expression = normalize_emotion(
            safe_text(
                character.get("expression"),
                scene["expression"]
            )
        )

        action = normalize_action(
            safe_text(
                character.get("action"),
                scene["character_action"]
            )
        )

        if action == "smiling":
            expression = "happy"

        end_expression = normalize_emotion(
            safe_text(
                character.get("end_expression"),
                expression
            )
        )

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
            "end_expression": end_expression,
            "action": action,
            "facing": normalize_facing(
                character.get("facing", 1)
            )
        })

    if not characters:

        first_id = next(iter(cast))
        identity = cast[first_id]

        characters.append({
            "character_id": first_id,
            "x": 0.50,
            "ground_y": ground,
            "scale": identity["scale"],
            "style": identity["style"],
            "expression": scene["expression"],
            "end_expression": scene["expression"],
            "action": "standing",
            "facing": 1
        })

    # A desk or door occupies the second mark on stage. If there is
    # just one actor using it and all others are bystanders, cut to that
    # actor. Do not guess when another simultaneous action matters.
    solo = [c for c in characters if c["action"] in ("door", "working")]
    if len(characters) > 1 and len(solo) == 1 and all(
        c is solo[0] or c["action"] in ("standing", "lowering the head", "smiling")
        for c in characters
    ):
        characters = solo
        scene["focus_character"] = 0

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

    if len(characters) == 1:

        character = characters[0]

        if character["action"] in {
            "hugging",
            "holding hands"
        }:

            raise ValueError(
                f"Scene {scene['id']}: "
                "interaction requires two characters"
            )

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
                f"Scene {scene['id']}: "
                "door and working require one character"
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
                f"Scene {scene['id']}: "
                "unsupported three-character interaction"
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
        (
            index
            for index, character in enumerate(characters)
            if character["character_id"] == focus_id
        ),
        0
    )

    primary = characters[
        scene["focus_character"]
    ]

    scene["expression"] = primary["expression"]

    scene["character_action"] = primary["action"]

    return scene


# Older scripts included time, framing and shot labels in location IDs.
# Strip only known trailing modifiers, preserving names like night_market
# and distinct rooms such as home_kitchen and moms_kitchen.
TIME_NAMES = {
    "dawn": "morning", "sunrise": "morning", "morning": "morning",
    "day": "day", "daytime": "day", "noon": "day", "afternoon": "day",
    "golden_hour": "evening", "evening": "evening", "sunset": "evening",
    "dusk": "evening", "night": "night", "midnight": "night",
}
SHOT_SUFFIX = re.compile(
    r"_(?:wide(?:_shot)?|close_?up|medium_shot|final|past|now|warm|cool|"
    r"late|early|(?:shot|scene)_?[0-9]+|" + "|".join(TIME_NAMES) + r")$"
)


def physical_location(value):
    key = re.sub(r"[^a-z0-9]+", "_", safe_text(value).lower()).strip("_")
    time = None
    while match := SHOT_SUFFIX.search(key):
        if not time:
            time = TIME_NAMES.get(match.group()[1:])
        key = key[:match.start()]
    return key, time


def episode_summary(script):
    """Use the story's synopsis when grounded, otherwise quote the opening exchange."""
    lines = [' '.join(scene['narration'].split()) for scene in script['scenes']]
    def terms(text):
        return set(re.findall(r"[a-z0-9]{4,}", text.casefold())) - {
            'that','this','your','they','will','their','have','with','said','never',
            'about','then','from','what','when','watch','just','video','story','shorts'}
    summary = script.get('description')
    if isinstance(summary, str):
        summary = ' '.join(summary.split())
        if (9 <= len(summary.split()) <= 55 and not re.search(r'https?://|[<>#]', summary)
                and summary.casefold() != script['title'].strip().casefold()
                and len(terms(summary) & terms(' '.join(lines))) >= 2):
            return summary
    opening = []
    for line in lines[:6]:
        opening.append(line)
        text = ' '.join(opening)
        if len(text.split()) >= 15 and text.rstrip('”"’').endswith(('.', '!', '?')):
            break
    text = re.sub(r'[<>]', '', ' '.join(opening)).strip()
    if not text:
        raise ValueError("Missing spoken story for description")
    return text


def episode_description(script):
    hashtags = [tag for tag in script.get("hashtags", []) if isinstance(tag, str)
                and re.fullmatch(r"#[A-Za-z0-9_]{1,50}", tag)][:8]
    if "#Shorts" not in hashtags:
        hashtags.append("#Shorts")
    return (episode_summary(script) +
            "\n\nOriginal animated fiction with AI narration. No clinical advice.\n\n" +
            " ".join(hashtags))


def validate_script(data):

    if not isinstance(data, dict):
        raise ValueError("Expected JSON object")

    required = [
        "title",
        "topic",
        "category",
        "cast",
        "scenes"
    ]

    for key in required:

        if key not in data:
            raise ValueError(f"Missing field: {key}")

    for key in (
        "title",
        "topic",
        "category"
    ):

        value = safe_text(data.get(key))

        if not value:
            raise ValueError(
                f"Invalid text field: {key}"
            )

        data[key] = value

    data["character_reference"] = safe_text(
        data.get("character_reference"),
        "Consistent cinematic 2D stick figures"
    )

    default_lists = {
        "hashtags": [
            "#Psychology",
            "#HumanBehavior",
            "#Shorts"
        ],
        "tags": [
            "psychology",
            "human behavior",
            "emotional storytelling"
        ]
    }

    for key, default in default_lists.items():

        supplied = data.get(key)

        if not isinstance(supplied, list):
            supplied = default

        cleaned = [
            value.strip()
            for value in supplied
            if isinstance(value, str)
            and value.strip()
        ]

        data[key] = cleaned or default

    if data.get("music_mood") not in ALLOWED_MUSIC:

        data["music_mood"] = "emotional_piano"

    cast = validate_cast(data)

    scenes = data["scenes"]

    if not isinstance(scenes, list):
        raise ValueError("Scenes must be a list")

    if not 15 <= len(scenes) <= 18:

        raise ValueError(
            f"Invalid scene count: {len(scenes)}"
        )

    locations = {}

    times = {}
    known_descriptions = {}

    for index, scene in enumerate(
        scenes,
        start=1
    ):

        if not isinstance(scene, dict):
            raise ValueError("Invalid scene")

        scene = repair_scene_fields(
            scene,
            index
        )

        narration = safe_text(
            scene.get("narration")
        )

        if not narration:

            raise ValueError(
                f"Scene {index}: missing narration"
            )

        scene["narration"] = narration

        scene["emotion"] = normalize_emotion(
            scene.get("emotion")
        )

        scene["expression"] = normalize_emotion(
            scene.get("expression")
        )

        scene["character_action"] = normalize_action(
            scene.get("character_action")
        )

        scene["camera"] = normalize_camera(
            scene.get("camera")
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

        location_id, suffix_time = physical_location(scene.get("location_id"))
        description = safe_text(scene["background"])
        if not location_id:
            # An omitted ID must not force a paid image for every shot.
            location_id = known_descriptions.get(description.casefold())
            if not location_id:
                location_id = f"unassigned_{index}"
        known_descriptions.setdefault(description.casefold(), location_id)
        scene["location_id"] = location_id
        scene["background"] = locations.setdefault(location_id, description)
        time = TIME_NAMES.get(safe_text(scene.get("time_of_day")).lower())
        times[location_id] = time or suffix_time or times.get(location_id, "day")
        scene["time_of_day"] = times[location_id]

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

        scene["visual_id"] = location_id
        scene["visual_prompt"] = scene["background"]

        scenes[index - 1] = scene

    narration = " ".join(
        scene["narration"]
        for scene in scenes
    )

    word_count = len(narration.split())

    if not 75 <= word_count <= 125:

        print(
            f"Narration word count: {word_count}. "
            "Outside preferred range; continuing to audio timing."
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

    data["estimated_duration"] = round(
        duration,
        2
    )

    data["scene_count"] = len(scenes)

    data["animation_version"] = "6.0"

    data["location_count"] = len(locations)

    data["visual_count"] = len(locations)
    data["description"] = episode_summary(data)

    return data


def checked_story(data, history):
    data = validate_script(data)
    places = [x["location_id"] for x in data["scenes"]]
    if not 2 <= len(set(places)) <= 3 or max(len(list(g)) for _, g in groupby(places)) > 6:
        raise ValueError("Need two or three places, with at most six consecutive shots per place")
    if not 72 <= data["word_count"] <= 124:
        raise ValueError("Narration length outside 72-124 words")
    if len({c["action"] for x in data["scenes"] for c in x["characters"]}) < 4:
        raise ValueError("Need at least four actions")
    if already_used(data, history):
        raise ValueError("Duplicate opening, topic, closing or title")
    return data


def already_used(story, history):
    key = opening_key(opening_line(story))
    if key:
        prior = {opening_key(line) for line in ARCHIVE_OPENINGS}
        prior.update(opening_key(opening_line(row)) for row in history)
        if key in prior:
            return True
    ending = normalize_topic(closing_line(story))
    for row in history:
        if len(ending.split()) >= 8 and ending == normalize_topic(closing_line(row)):
            return True
        if same_premise(story.get("topic", ""), row.get("topic", "")):
            return True
    return any(normalize_topic(story[k]) == normalize_topic(entry.get(k, ""))
               for entry in history for k in ("topic", "title"))


def draft(prompt):
    from anthropic import Anthropic
    client = Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"], max_retries=0)
    response = client.messages.create(model=MODEL, max_tokens=16000,
                                      messages=[{"role":"user", "content":prompt}])
    return parse_response(response)


def saved_draft(env, folder=BASE / ".github" / "recovery"):
    """An approved script belongs to its original scheduled run only."""
    run_id = env.get("GITHUB_RUN_ID", "")
    if (env.get("GITHUB_EVENT_NAME") != "schedule" or not run_id.isdecimal()
            or int(env.get("GITHUB_RUN_ATTEMPT", "1")) < 2):
        return None
    path = folder / f"{run_id}.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else None


def generate_script(*, resume=None):
    history = load_history()
    if any(not isinstance(row, dict) or not row.get("topic") for row in history):
        raise ValueError("Cannot check topic history")
    config = load_config()
    category = select_category(config, history)
    data = None
    # A recovery for a missed window never spends money on another draft.
    reserve_only = os.getenv("DARK_RESERVE_ONLY") == "true"
    recovery = reserve_only or int(os.getenv("GITHUB_RUN_ATTEMPT", "1")) > 1
    if resume is not None:
        data = checked_story(resume, history)
        data["origin"] = "recovered-draft"
    # A scheduled retry can still use the intended local script without a paid draft.
    if data is None and not reserve_only and os.getenv("GITHUB_EVENT_NAME") == "schedule":
        # One authored episode introduces the new cut. It follows the Friday
        # story, and can never displace a later filmed or published episode.
        if history and history[-1].get("title") == "My Manager Approved Friday Off. Then He Asked Me to Work.":
            story = next((item for item in candidates() if item["title"] == "My Husband Set a Timer for Every Dinner"), None)
            if story and not already_used(story, history):
                data = checked_story(story, history)
                data["origin"] = "directed"
    if data is None and not recovery:
        try:
            raw = draft(build_prompt(config, category, history))
            raw["category"] = category["name"]
            data = checked_story(raw, history)
        except (ValueError, TypeError, KeyError, AttributeError, IndexError) as exc:
            print("Invalid script, checking local reserves:", type(exc).__name__)
        except Exception as exc:
            # Transport errors must not retry the provider or leak API details.
            if type(exc).__module__.split(".")[0] != "anthropic":
                raise
            print("Script provider unavailable:", type(exc).__name__)

    if data is None:
        for story in candidates():
            if not already_used(story, history):
                data = checked_story(story, history)
                data["origin"] = "local-reserve"
                break
        if data is None:
            raise RuntimeError("No unused validated story. Stop before voice and images.")
    data["created_at"] = datetime.now(timezone.utc).isoformat()
    tmp = SCRIPT_FILE.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(SCRIPT_FILE)
    print("Validated", data.get("origin", "original draft"), data["title"],
          data["word_count"], "words", data["location_count"], "locations")
    return data


if __name__ == "__main__":
    generate_script()
