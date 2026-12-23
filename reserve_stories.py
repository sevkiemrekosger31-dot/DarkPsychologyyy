"""Original, one-use screenplays. No provider calls or alternate rendering path."""

# Each line specifies the primary performer. A trailing + includes the listener.
# AB means both perform the action. A trailing < or > sets solo travel direction.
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
        "My Husband Set a Timer for Every Dinner",
        "A married couple discovers why one partner watches the clock during dinner.",
        "Marriage and Relationships",
        "Sam's alarm kept interrupting dinner. His wife finally asked what happened when it rang.",
        ("kitchen", "Cozy kitchen with sage tile, a striped towel and copper pans"),
        ("porch", "Quiet front porch with paper lanterns and blue planters"),
        [
            (0,"B","phone","neutral","My husband timed our dinners."),
            (0,"A+","sitting","sad","Twenty minutes. Every single night."),
            (0,"B","phone","worried","When it rang, Sam left the table."),
            (0,"A","lowering the head","sad","I caught myself eating faster."),
            (0,"A","door","worried","Finally, I followed him out."),
            (1,"B","phone","loving","On the porch, he called his dad."),
            (1,"B","standing","loving",'“Dad, is the stove off?”'),
            (1,"A","standing","worried","Then, a long silence."),
            (1,"B","phone","loving",'“Okay. Walk me through it again.”'),
            (1,"A+","comforting","loving","I stayed until he hung up."),
            (0,"B+","sitting","worried",'“Dad’s eaten alone since Mom died.”'),
            (0,"A+","sitting","hopeful",'“Could we call him together?”'),
            (0,"B","smiling","happy","Sam nodded."),
            (1,"A+","walking","loving","The next evening, we went outside."),
            (1,"A","phone","happy","I called his dad before dinner."),
            (0,"B","phone","happy","Sam switched off the timer."),
        ],
    ),
    (
        "My Husband Walked Twelve Steps Ahead of Me",
        "An anniversary walk ends with a wife deciding to stop hurrying and tell her husband what she misses.",
        "Marriage and Relationships",
        "They spent two hours talking over dinner. Outside, she could barely keep up with him.",
        ("bistro", "A neighborhood bistro with burgundy wall panels, brass sconces and a small arched window"),
        ("sidewalk", "A wide flat sidewalk under strings of amber bulbs, blue storefronts and a corner streetlamp"),
        [
            (1,"B>","walking","neutral","My husband walked twelve steps ahead."),
            (1,"A","lowering the head","sad","I counted. On our anniversary."),
            (0,"A+","sitting","loving","We’d spent two hours over dinner."),
            (0,"B+","sitting","happy","We even split a second dessert."),
            (0,"B>","door","neutral","Then he opened the door."),
            (1,"B>","walking","neutral","And there he went again."),
            (1,"A","walking","worried","Usually, I’d hurry to catch up."),
            (1,"A","standing","sad","This time, I just stopped."),
            (1,"B+","walking","worried","He came back from the corner."),
            (1,"B+","standing","worried",'“Are your shoes hurting you?”'),
            (1,"A+","standing","sad",'“No. I miss walking with you.”'),
            (0,"A","door","neutral","A week later, same restaurant."),
            (1,"A","standing","hopeful","I stopped to admire the lights."),
            (1,"A","standing","worried",'Out of habit, I called, “Wait!”'),
            (1,"B+","smiling","happy",'“For what?”'),
            (1,"A+","holding hands","loving","He was right beside me."),
        ],
    ),
    (
        "Why Dad Always Left Before My Train Did",
        "An adult daughter follows her father into the ticket hall and changes their goodbye ritual.",
        "Family and Parenthood",
        "Every visit ended with a quick hug and an empty platform. Then her train was delayed.",
        ("platform", "A broad covered train platform with mint steel columns, a round station clock and distant tracks"),
        ("ticket_hall", "An old station hall with honey terrazzo flooring, tall amber windows and a distant brass ticket counter"),
        [
            (0,"B","walking","neutral","Dad never waited for my train."),
            (0,"B+","hugging","loving","One quick hug on the platform."),
            (0,"B","walking","neutral","Then he’d head straight for the exit."),
            (0,"A","lowering the head","sad","I figured he hated long goodbyes."),
            (0,"A","standing","worried","Last Sunday, my train was delayed."),
            (0,"A<","walking","hopeful","I went looking for him."),
            (1,"B","lowering the head","sad","He was by the ticket window."),
            (1,"B","crying","crying","I’d never seen my dad cry."),
            (1,"A+","comforting","worried",'“Dad? What happened?”'),
            (1,"B+","lowering the head","sad",'“I hate watching you leave.”'),
            (1,"B+","standing","worried",'“You’d stay if you knew.”'),
            (1,"A+","comforting","loving",'“Dad, I cry till the second stop.”'),
            (0,"AB","walking","hopeful","We walked back to the platform."),
            (0,"B+","standing","loving","For once, he stayed."),
            (0,"AB","crying","crying","We cried for eleven minutes."),
            (0,"A+","hugging","loving","And I still caught my train."),
        ],
    ),
]


def candidates():
    for title, topic, category, desc, first, second, lines in STORIES:
        scenes = []
        for i, (room, actor, action, mood, narration) in enumerate(lines):
            place, detail = (first, second)[room]
            lead = actor[0]
            ids = 'AB' if actor.endswith('+') or actor == 'AB' else lead
            together = actor == 'AB' or action in ('hugging', 'holding hands')
            people = []
            for who in ids:
                main = who == lead
                expression = mood if main or together else 'neutral'
                facing = 1 if who == 'A' else -1
                if actor.endswith(('>', '<')):
                    facing = 1 if actor.endswith('>') else -1
                elif together and action == 'walking':
                    facing = 1
                people.append(dict(
                    character_id=who, x=.32 if who=='A' else .68,
                    action=action if main or together else ('sitting' if action=='sitting' else 'standing'),
                    facing=facing, expression=expression,
                    end_expression=expression if main or together else ('hopeful' if mood in ('loving','happy') else 'worried')))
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
