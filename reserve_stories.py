"""Original, one-use screenplays. No provider calls or alternate rendering path."""

# Each line specifies the primary performer. A trailing + includes the listener.
# Rooms change only at authored cuts, never by moving a line out of context.
STORIES = [
    (
        "My Manager Approved Friday Off. Then He Asked Me to Work.",
        "An employee learns to answer requests for shift cover without volunteering an excuse.",
        "Dark Psychology",
        "Maya used to explain every no. Her manager treated each reason as a problem he could solve.",
        ("studio", "Blue print studio with an amber task lamp and pinned color swatches"),
        ("terrace", "Green rooftop terrace with a brick parapet and yellow awning"),
        [
            (0,"A","phone","worried",'“Enjoy your vacation,” my manager texted.'),
            (0,"A","working","happy","I circled Friday twice."),
            (0,"B","phone","neutral",'Then came, “Quick favor?”'),
            (0,"A","phone","worried","He needed me back Friday."),
            (0,"A","door","exhausted","I knew how this went."),
            (1,"A","walking","worried","Last time, I mentioned my train."),
            (1,"B","phone","neutral","He found me a later one."),
            (1,"A","lowering the head","sad","I mentioned dinner with my sister."),
            (1,"A","phone","exhausted",'“Bring her along,” he wrote.'),
            (1,"A","standing","worried","Every reason became another negotiation."),
            (0,"B","working","neutral","Back at work, he waited."),
            (0,"B","phone","neutral","For once, no paragraph arrived."),
            (1,"A","phone","hopeful",'I sent six words.'),
            (1,"A","phone","hopeful",'“I can’t cover the Friday shift.”'),
            (1,"A","standing","worried","Three dots appeared, then disappeared."),
            (1,"A","smiling","happy","Friday, I caught the early train."),
        ],
    ),
    (
        "I Got the Credit for Her Idea",
        "A colleague corrects a mistaken award in front of the people who made it.",
        "Human Behavior",
        "Leah's idea won the pitch. Only one name made the announcement, and it was mine.",
        ("lobby", "A sunlit agency lobby with an orange arch and a blue mosaic wall"),
        ("office", "A small design office with teal shelves and rolled drawings"),
        [
            (0,"A","phone","mysterious","My promotion started with her idea."),
            (0,"A+","smiling","happy","Everybody congratulated me in the lobby."),
            (0,"B+","lowering the head","sad","Leah quietly walked away."),
            (0,"A","walking","worried","I followed her upstairs."),
            (1,"B","working","exhausted","She was already fixing our next pitch."),
            (1,"A+","standing","worried",'“You know I mentioned you, right?”'),
            (1,"B+","standing","sad",'“Sure. When we were alone.”'),
            (1,"A","lowering the head","worried","That was the part I missed."),
            (1,"A","phone","neutral","I opened the company announcement."),
            (0,"A","walking","worried","Downstairs, everyone was still celebrating."),
            (0,"A","standing","hopeful","I asked for their attention."),
            (0,"A","standing","neutral",'“Leah designed the whole pitch.”'),
            (0,"A","phone","hopeful","Then I replied to everyone in writing."),
            (1,"B","phone","mysterious","A week later, Leah called."),
            (1,"B+","smiling","happy",'“They asked me to lead.”'),
            (1,"A+","smiling","happy","This time, I introduced her first."),
        ],
    ),
    (
        "He Set an Alarm to Leave Our Date",
        "A married couple discovers why one partner watches the clock during dinner.",
        "Marriage and Relationships",
        "Sam's alarm kept interrupting dinner. His wife finally asked what happened when it rang.",
        ("kitchen", "Cozy kitchen with sage tile, a striped towel and copper pans"),
        ("porch", "Quiet front porch with paper lanterns and blue planters"),
        [
            (0,"B","phone","neutral","Sam set a timer for dinner."),
            (0,"A+","sitting","sad","Twenty minutes. Every single night."),
            (0,"B","phone","worried","When it rang, he vanished."),
            (0,"A","lowering the head","sad","I started eating faster."),
            (0,"A","door","worried","Finally, I followed him out."),
            (1,"B","phone","loving","He was calling his dad."),
            (1,"B","standing","loving",'“You got the stove off?”'),
            (1,"A","standing","worried","Then, a long silence."),
            (1,"B","phone","loving",'“Okay. Walk me through it again.”'),
            (1,"A+","comforting","loving","I stayed until he hung up."),
            (0,"B+","sitting","worried",'“He gets lonely around dinner.”'),
            (0,"A+","sitting","hopeful",'“Could we call him together?”'),
            (0,"B","smiling","happy","Sam nodded."),
            (1,"A+","walking","loving","The next evening, we went outside."),
            (1,"A","phone","happy","I called his dad first."),
            (0,"B","phone","happy","This time, Sam deleted the alarm."),
        ],
    ),
]


def candidates():
    for title, topic, category, desc, first, second, lines in STORIES:
        scenes = []
        for i, (room, actor, action, mood, narration) in enumerate(lines):
            place, detail = (first, second)[room]
            lead = actor[0]
            ids = 'AB' if actor.endswith('+') else lead
            people = []
            for who in ids:
                main = who == lead
                expression = mood if main else 'neutral'
                people.append(dict(
                    character_id=who, x=.32 if who=='A' else .68,
                    action=action if main else ('sitting' if action=='sitting' else 'standing'),
                    facing=1 if who=='A' else -1, expression=expression,
                    end_expression=expression if main else ('hopeful' if mood in ('loving','happy') else 'worried')))
            scenes.append(dict(
                id=i+1, location_id=place, time_of_day='evening',
                background=detail + '. Clear foreground floor and open space for the actors.',
                narration=narration, emotion=mood, expression=mood, character_action=action,
                characters=people, focus_character=ids.index(lead),
                camera=('close up','wide shot','face close up','slow zoom in')[i%4],
                duration_seconds=3.1, pause_after_ms=170 if i in (3,8,14) else 80,
                environment_motion='none', voice_direction='Intimate, conversational American English'))
        yield dict(title=title, topic=topic, category=category, description=desc,
                   music_mood='warm_hopeful', scenes=scenes, cast=[
                       dict(character_id='A', role='Narrator', style='long_hair', scale=1.56),
                       dict(character_id='B', role='Other adult', style='short_hair', scale=1.60)])
