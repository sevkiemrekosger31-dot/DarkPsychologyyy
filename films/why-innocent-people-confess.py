"""Why innocent people confess. One night in one room, and the room is the machine. Units are feet."""
import functools
import math

import numpy as np

from films import confession_room as R
from studio.cut import C, GOLD, GREEN, H, RED, SKY, W, WHITE, Art, Script, cl, eo, mix, sg, shot_of, ss
from studio.mind import HOLLOW, curve, figure, head as head_art, mix_hex

ID = 'why-innocent-people-confess'
TOPIC = 'False confessions'
KIND = 'inside the trick'
OBJECT = 'an interrogation room with moving walls'
TITLE = "Why Innocent People Confess to Crimes They Didn't Commit"
ABOUT = ('You are sure you would never do it. So were they. In this film we cut one interrogation room open and watch the walls move, hour by hour: certainty, a lie about the evidence, a kind voice, and time. '
         'With the experiments, the real cases and the two sentences that are the only door out. The room is a picture for pressure, the night in it is an example, not a real case. General information, not legal advice.')
TAGS = ['False Confessions', 'Interrogation', 'Psychology', 'Wrongful Conviction', 'Manipulation', 'True Crime Psychology', 'Documentary', 'Know Your Rights']
SOURCES = [
    ('First 375 DNA exonerations: false confessions in 29 percent; 49 percent of the confessors 21 or younger, 31 percent 18 or younger', 'https://innocenceproject.org/dna-exonerations-in-the-united-states/'),
    ('Mock theft of 100 dollars: 81 percent of the innocent and 36 percent of the guilty waived their rights', 'https://www.scientificamerican.com/article/true-crimes-false-confess/'),
    ('ALT key experiment: 69 percent signed; at a fast pace with a false witness 100 percent signed and 65 percent believed it', 'https://www.eurekalert.org/news-releases/1011717'),
    ('Cheating experiment: innocent students confessed 6, 14, 18 and 43 percent of the time', 'https://web.williams.edu/wp-etc/psychology/Kassin/files/Russano_et_al_05.pdf'),
    ('Mean of 16.3 hours, routine length, 81 percent convicted at trial, three kinds, rules in England', 'https://web.williams.edu/wp-etc/psychology/Kassin/files/White%20Paper%20-%20LHB%20(2010).pdf'),
    ('125 proven false confessions, Drizin and Leo 2004', 'https://web.williams.edu/wp-etc/psychology/Kassin/files/drizenl.leo.04.pdf'),
    ('People judge lies correctly 54 percent of the time (Bond and DePaulo, 2006)', 'https://pubmed.ncbi.nlm.nih.gov/16859438/'),
    ('Investigators were no more accurate, but more confident than students (Meissner and Kassin, 2002)', 'https://www.ojp.gov/ncjrs/virtual-library/abstracts/hes-guilty-investigator-bias-judgments-truth-and-deception'),
    ('One night without sleep: 50 percent signed, 18 percent of the rested (Frenda and others, 2016)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4776459'),
    ('Invented crimes from the teenage years: 70 percent by the first count (Shaw and Porter, 2015), 26 to 30 percent by a stricter one (Wade, Garry and Pezdek, 2018)', 'https://wrap.warwick.ac.uk/id/eprint/87062'),
    ('Iceland, 1974: six confessions, no bodies, 655 days alone, five of six acquitted in 2018', 'https://en.wikipedia.org/wiki/Gu%C3%B0mundur_and_Geirfinnur_case'),
    ('Iceland: weeks of searching the lava fields with the suspects', 'https://huffingtonpost.co.uk/entry/story-biggest-criminal-investigation-iceland_b_17766122'),
    ('61 percent of witnesses changed their choice after a confession (Hasel and Kassin, 2009)', 'https://web.williams.edu/wp-etc/psychology/Kassin/files/Hasel%20&%20Kassin%20(2009).pdf'),
    ('Confessions and mistakes in other evidence (Kassin, Bogart and Kerner, 2012)', 'https://www.sciencedaily.com/releases/2011/11/111116151333.htm'),
    ('England and Wales train officers to gather information, not confessions', 'https://www.ojp.gov/ncjrs/virtual-library/abstracts/investigative-interviewing-uk-international-developments'),
    ('Deception allowed: Frazier v. Cupp, 1969', 'https://en.wikipedia.org/wiki/Frazier_v._Cupp'),
    ('Nebraska, 1955, and the method it made famous', 'https://en.wikipedia.org/wiki/Reid_technique'),
    ('Robert Hubert and the Great Fire of London', 'https://www.bl.uk/stories/blogs/posts/robert-hubert-and-the-great-fire-of-london'),
    ('Forty false confessions, all but two with accurate details', 'https://scholarship.law.duke.edu/faculty_scholarship/3860'),
    ('Alaska: interrogations must be recorded, 1985', 'https://innocenceproject.org/policies/recording-of-interrogations-in-alaska'),
    ('Illinois: first state to bar lying to minors, 2021', 'https://reason.com/2021/08/16/states-are-finally-starting-to-rein-in-deceptive-police-interrogation-techniques-that-lead-to-false-confessions/'),
    ('Silence is not enough, the right must be claimed out loud: Berghuis v. Thompkins, 2010', 'https://supreme.justia.com/cases/federal/us/560/370'),
]
N = Script([
    ('open1', "You are about to confess|to something you *didn't do.*", None, .40),
    ('open2', "You don't believe me.", None, .25),
    ('open3', 'Nobody does.|That is exactly *why it works.*', None, .40),
    ('open4', 'All it takes is one room,|two chairs... and *time.*', None, .40),
    ('open5', 'Look at the first *375 Americans*|cleared by DNA.', 'Look at the first three hundred seventy-five Americans cleared by DNA.', .25),
    ('open6', 'In *twenty-nine percent* of those cases,|somebody had confessed.', None, .30),
    ('open7', "Confessed to a crime|they *didn't commit.*", None, .40),
    ('open8', 'So tonight, we cut this room *open,*|and watch the walls *move.*', None, .60),

    ('sit1', 'Nine p.m. They call you in.|They just want to *talk.*', 'Nine P M. They call you in. They just want to talk.', .30),
    ('sit2', 'You have nothing to hide.|So you *sit down.*', None, .30),
    ('sit3', 'A small room. No window.|*No clock.*', None, .35),
    ('sit4', 'Someone reads you your *rights.*', None, .25),
    ('sit5', 'You can stay *silent.*|You can have a *lawyer.*', None, .40),
    ('sit6', 'And right here, *innocent* people|make their first mistake.', None, .35),
    ('exp1', 'In one experiment, students were accused|of stealing *a hundred dollars.*', None, .30),
    ('exp2', 'Of the ones who really did it,|*thirty-six percent* agreed to talk.', None, .30),
    ('exp3', 'Of the innocent ones?|*Eighty-one.*', None, .35),
    ('exp4', 'They said they had *nothing to hide.*', None, .30),
    ('arm1', 'Innocence feels like *armor.*', None, .25),
    ('arm2', "It's the reason|you take it *off.*", None, .60),

    ('w1a', 'Nine forty. The *first wall.*', None, .35),
    ('w1b', '"We know you *did* it."', 'We know you did it.', .30),
    ('w1c', 'Not: did you?|*We know.*', None, .35),
    ('sure1', "He isn't a monster.|He really *believes* it.", None, .30),
    ('sure2', 'Because you looked *nervous.*', None, .30),
    ('sure3', 'In tests, people tell lies from truth|*fifty-four percent* of the time.', None, .30),
    ('sure4', 'A *coin toss* gets fifty.', None, .35),
    ('sure5', 'Police officers do no better.|They are only *more sure.*', None, .45),
    ('w1d', 'You say *no.* They talk over you.|You say it again.', None, .30),
    ('w1e', 'And every no makes the room|a little *smaller.*', None, .35),
    ('w1f', "This isn't a conversation anymore.|It's a *funnel.*", None, .45),
    ('neb1', 'This way of asking got famous|through *one case.*', None, .30),
    ('neb2', 'Nebraska, 1955. A woman is murdered.|They question her *husband.*', 'Nebraska, nineteen fifty-five. A woman is murdered. They question her husband.', .30),
    ('neb3', 'He *confesses.*', None, .30),
    ('neb4', 'The next day,|he takes it *back.*', None, .30),
    ('neb5', 'The jury believes the first version.|He gets *life.*', None, .35),
    ('neb6', 'And then *another man* confesses.|The one who really did it.', None, .35),
    ('neb7', 'The husband was paid|*half a million dollars.*', None, .30),
    ('neb8', 'The method went on|to thousands of *rooms.*', None, .60),

    ('w2a', 'Eleven p.m. The *second wall.*', 'Eleven P M. The second wall.', .35),
    ('w2b', 'They open a folder.|"We found your *fingerprints.*"', 'They open a folder. We found your fingerprints.', .35),
    ('w2c', 'Look inside.|There are *no fingerprints.*', None, .35),
    ('w2d', 'Are they allowed to *say* that?', None, .25),
    ('w2e', 'In most of America, *yes.*|Since 1969.', 'In most of America, yes. Since nineteen sixty-nine.', .40),
    ('w2f', 'Now watch what a lie like that|does to a *memory.*', None, .40),
    ('alt1', 'Psychologists sat students|at a *computer.*', None, .25),
    ('alt2', 'Type fast. But never touch|the *ALT* key.', 'Type fast. But never touch the alt key.', .30),
    ('alt3', 'Then the screen went *black.*', None, .30),
    ('alt4', '"You *hit* it."', 'You hit it.', .30),
    ('alt5', '*Nobody* had.', None, .30),
    ('alt6', '*Sixty-nine percent*|signed a confession anyway.', None, .35),
    ('alt7', 'Then they added a witness who lied.|"I *saw* it."', 'Then they added a witness who lied. I saw it.', .35),
    ('alt8', 'Of the ones who had to type fast?|*Every single one* signed.', None, .35),
    ('alt9', 'And *sixty-five percent*|now believed it themselves.', None, .40),
    ('alt10', "It was only a key on a keyboard.|But look what *broke.*", None, .30),
    ('alt11', 'Not their honesty.|Their trust in their own *memory.*', None, .60),

    ('w3a', 'One a.m. The third wall|is *soft.*', 'One A M. The third wall is soft.', .35),
    ('w3b', 'A new voice comes in.|He brings *coffee.*', None, .30),
    ('w3c', '"I don\'t think|you\'re a *bad person.*"', "I don't think you're a bad person.", .30),
    ('w3d', '"Maybe it was an *accident.*|It could happen to anyone."', 'Maybe it was an accident. It could happen to anyone.', .35),
    ('w3e', 'For the first time in hours,|somebody is *kind.*', None, .30),
    ('w3f', 'And in the wall,|a small *door* appears.', None, .35),
    ('w3g', "It isn't the way out.|It only *looks* like it.", None, .40),
    ('al1', 'Then comes the cleverest *question*|of the night.', None, .30),
    ('al2', '"Did you *plan* this?|Or did it just *happen?*"', 'Did you plan this? Or did it just happen?', .35),
    ('al3', 'It sounds like a choice.|So you reach for the *softer* one.', None, .30),
    ('al4', 'Look again.|*Both* doors say guilty.', None, .40),
    ('al5', 'The real answer is *neither.*|Nobody offered you that one.', None, .50),
    ('ch1', 'Does that *work?*|Students were accused of *cheating.*', None, .30),
    ('ch2', 'Ask them plainly,|and *six percent* of the innocent confess.', None, .30),
    ('ch3', 'Add sympathy and excuses:|*eighteen.*', None, .30),
    ('ch4', 'Add a quick deal on top:|*forty-three.*', None, .35),
    ('ch5', 'Nobody shouted.|Nobody *had* to.', None, .60),

    ('time1', 'Now look down.|The *floor* is moving, too.', None, .35),
    ('time2', 'An ordinary questioning|is over in *two hours.*', None, .30),
    ('time3', 'In proven false confessions,|where we know the length...', None, .20),
    ('time4', 'the average|was *sixteen.*', None, .45),
    ('time5', "Five a.m.|You haven't *slept.*", "Five A M. You haven't slept.", .30),
    ('slp1', 'So scientists kept some students|*awake all night.*', None, .25),
    ('slp2', 'The others slept for|*eight hours.*', None, .30),
    ('slp3', 'In the morning, all of them got a paper.|"You pressed the *wrong key.*"', 'In the morning, all of them got a paper. You pressed the wrong key.', .30),
    ('slp4', "It *wasn't* true.", None, .30),
    ('slp5', 'Rested?|*Eighteen percent* signed it.', None, .30),
    ('slp6', 'Exhausted?|*Half* of them.', None, .35),
    ('slp7', 'One missed night|did *that.*', None, .45),
    ('time6', 'And up there, *tomorrow*|gets smaller and smaller.', None, .35),
    ('time7', 'The trial, the prison, the years:|*far away.*', None, .30),
    ('time8', 'The chair, the light, that voice:|*right here.*', None, .35),
    ('time9', 'So your tired brain|does the *math.*', None, .25),
    ('time10', 'Sign, and this *ends.*', None, .30),
    ('time11', "They'll find the truth tomorrow.|You're *innocent,* after all.", None, .35),
    ('time12', "There it is again.|The *armor.*", None, .60),

    ('kind1', 'Psychologists know *three kinds*|of false confession.', None, .30),
    ('kind2', 'The first kind|walks in *by itself.*', None, .30),
    ('fire1', 'London, 1666.|The city has burned for *days.*', 'London, sixteen sixty-six. The city has burned for days.', .30),
    ('fire2', "A young watchmaker says:|it was *me.*", None, .30),
    ('fire3', 'His story falls apart.|They *hang* him anyway.', None, .35),
    ('fire4', 'Later, a ship captain remembers|when he brought him to England.', None, .20),
    ('fire5', '*Two days after*|the fire began.', None, .45),
    ('kind3', 'The second kind knows it is a lie,|and signs to make it *stop.*', None, .35),
    ('kind4', 'And the third kind|is the one that should *scare* you.', None, .30),
    ('kind5', 'They start to *believe* it.', None, .30),
    ('kind6', "If the evidence is real,|and I don't remember...", None, .25),
    ('kind7', 'then maybe I am somebody|I *don\'t know.*', None, .60),
    ('mem1', 'It sounds impossible.|So two researchers *tried* it.', None, .30),
    ('mem2', 'They told students about something|from their own *teenage years.*', None, .30),
    ('mem3', 'A theft. A fight.|The *police.*', None, .30),
    ('mem4', 'It had *never happened.*', None, .35),
    ('mem5', 'Three friendly interviews later,|*most* of them told the story as their own.', None, .35),
    ('mem6', 'Other scientists counted again,|with a *stricter* rule.', None, .25),
    ('mem7', 'Still, more than *one in four*|seemed to truly remember it.', None, .35),
    ('mem8', 'The street. The faces.|The *siren.*', None, .30),
    ('mem9', 'And not one second of it|was *real.*', None, .60),
    ('ice1', 'Outside the lab, it looks like *this.*|Iceland, 1974. Two men vanish.', 'Outside the lab, it looks like this. Iceland, nineteen seventy-four. Two men vanish.', .30),
    ('ice2', 'No bodies. No witness.|No *trace.*', None, .35),
    ('ice3', '*Six* people are locked up,|each of them alone.', None, .30),
    ('ice4', 'One of them|for *six hundred and fifty-five* days.', None, .35),
    ('ice5', 'Slowly, they stop trusting|their own *heads.*', None, .30),
    ('ice6', 'All six *sign.*', None, .35),
    ('ice7', 'They lead the police across the *lava fields,*|to dig for the dead.', None, .30),
    ('ice8', 'Week after week.|They find *nothing.*', None, .30),
    ('ice9', "You can't dig up|somebody else's *story.*", None, .40),
    ('ice10', 'Forty-four years later, the court clears|*five of the six.*', None, .35),
    ('ice11', 'The two men|are still *missing.*', None, .60),

    ('pen1', 'One p.m. *Sixteen hours.*|Here is the pen.', 'One P M. Sixteen hours. Here is the pen.', .35),
    ('pen2', "But a confession needs *details.*|And you don't know any.", None, .30),
    ('pen3', 'So the room *gives* them to you.', None, .30),
    ('pen4', 'A photo, left on the table.', None, .20),
    ('pen5', 'A question with the answer inside.|"Was it the *blue* car?"', 'A question with the answer inside. Was it the blue car?', .35),
    ('pen6', 'A law professor studied|*forty* false confessions.', None, .25),
    ('pen7', 'All but *two* held details|only the real criminal should know.', None, .30),
    ('pen8', "They weren't there.|The facts had *leaked in.*", None, .35),
    ('pen9', 'And now it sounds *perfect.*', None, .30),
    ('pen10', 'You *sign.*', None, .70),

    ('jury1', 'In the morning,|you take it *back.*', None, .30),
    ('jury2', '*Too late.*', None, .35),
    ('ev1', 'But surely the *evidence*|will save you?', None, .30),
    ('ev2', 'It could. Unless the confession|gets there *first.*', None, .40),
    ('ev3', 'In one study, people saw a *theft,*|and picked a man from a lineup.', None, .30),
    ('ev4', 'Two days later they heard|that somebody else had *confessed.*', None, .30),
    ('ev5', '*Sixty-one percent*|changed their minds.', None, .30),
    ('ev6', 'About a thing they had seen|with their own *eyes.*', None, .35),
    ('ev7', 'Even fingerprint experts|can start to see what they *expect.*', None, .35),
    ('ev8', 'So in court, it looks like|*three* pieces of evidence.', None, .25),
    ('ev9', "It's *one* piece of paper,|wearing three masks.", None, .60),
    ('jury3', 'When false confessors went to trial,|*eighty-one percent* were convicted.', None, .35),
    ('jury4', 'By ordinary people.|Who all thought the same *sentence.*', None, .30),
    ('jury5', '"*I* would never confess|to something I didn\'t do."', "I would never confess to something I didn't do.", .40),
    ('jury6', 'That sentence|is the *last wall.*', None, .30),
    ('jury7', 'And *we* are the ones|who build it.', None, .60),

    ('age1', 'It closes fastest|on the *young.*', None, .30),
    ('age2', 'In those DNA cases, *half* of the confessors|were twenty-one or younger.', None, .30),
    ('age3', 'Almost a *third*|were eighteen or less.', None, .60),

    ('day1', 'Maybe you will never sit|in a room like *this.*', None, .30),
    ('day2', 'But I think|you know the *machine.*', None, .40),
    ('day3', '"I already *know* what you did."|The first wall.', 'I already know what you did. The first wall.', .30),
    ('day4', '"Everybody *saw* it."|The second.', 'Everybody saw it. The second.', .30),
    ('day5', '"Just say it, and this is *over.*"|The third.', 'Just say it, and this is over. The third.', .35),
    ('day6', 'Always late.|Always when you are *tired.*', None, .30),
    ('day7', 'A boss can build it.|So can somebody who *loves* you.', None, .40),
    ('day8', "So before you say sorry|for something you don't *remember...*", None, .30),
    ('day9', '*Sleep.* Write down what you know.|And then answer.', None, .60),

    ('fix1', 'So how do you stop|a machine like *this?*', None, .30),
    ('fix2', 'You put a *window* in it.', None, .30),
    ('fix3', 'Alaska did, in 1985.|Record *everything.*', 'Alaska did, in nineteen eighty-five. Record everything.', .30),
    ('fix4', 'Not just the confession.|The sixteen hours *before* it.', None, .35),
    ('fix5', 'In Britain, police may not|*invent* evidence.', None, .30),
    ('fix6', 'And you get *eight hours* of rest,|every day.', None, .30),
    ('pc1', 'And since the nineties, officers there|learn something *strange.*', None, .30),
    ('pc2', 'Not how to win a confession.|How to *listen.*', None, .35),
    ('pc3', 'Open questions first. Then they check|every word against the *facts.*', None, .30),
    ('pc4', 'A lie has to be *remembered.*|The truth only has to be checked.', None, .45),
    ('fix7', 'In 2021, Illinois became the first state|to ban lying to *minors* in that room.', 'In twenty twenty-one, Illinois became the first state to ban lying to minors in that room.', .35),
    ('fix8', 'Take out one wall,|and the funnel *falls apart.*', None, .60),

    ('out1', 'And if it is ever *you?*', None, .30),
    ('out2', 'Remember the two sentences|from *nine o\'clock.*', None, .30),
    ('out3', 'You can stay silent.|You can have a lawyer.', None, .30),
    ('out4', "They aren't there|for *guilty* people.", None, .25),
    ('out5', 'They are the only door in that room|that really leads *outside.*', None, .35),
    ('out6', 'But sitting there quietly|is *not* enough.', None, .30),
    ('out7', 'The Supreme Court says|you have to say it *out loud.*', None, .30),
    ('out8', '*"I want a lawyer."*', 'I want a lawyer.', .50),
    ('end1', 'And the next time you read|that someone confessed...', None, .25),
    ('end2', "don't ask why anyone|would *do* that.", None, .30),
    ('end3', 'Ask what happened|in the hours *before.*', None, .35),
    ('end4', 'Because the strongest wall|in that room', None, .15),
    ('end5', 'was never made of *concrete.*', None, .35),
    ('end6', 'It was being so sure|it could never be *you.*', None, .60),
])
LINES = N.lines
CHAPTERS = {N(k): v for k, v in dict(open1='You would never', sit1='Nine p.m.: nothing to hide', w1a='The first wall: certainty', w2a='The second wall: a lie', w3a='The third wall: kindness',
                                     time1='The floor: sixteen hours', kind1='Three kinds of false confession', mem1='The crime that never happened', ice1='Iceland, 1974', pen1='The pen', jury1='Too late: how a confession infects the evidence', jury3='The last wall', day1='The same machine at home', fix1='How to stop the machine', out1='The only real door').items()}
ENDING = 3.2


# --- the night ------------------------------------------------------------------------
def width(f):
    """Half width of the room: every wall costs some."""
    keys = [(0, (3.4,)), ((N('open3'), .2), (3.4,)), (N('open4'), (8.6,)), ((N('w1a'), .5), (7.4,)), ((N('w1e'), .4), (6.9,)), ((N('w1e'), 1.3), (6.4,)), ((N('w2a'), .5), (5.5,)),
            ((N('w3a'), .5), (4.9,)), ((N('time1'), .2), (4.6,)), ((N('pen1'), .4), (3.9,)), ((N('pen10'), .2), (3.4,)), ((N('fix8'), .5), (11.5,)), ((N('out2'), 0), (6.5,)), ((N('end4'), 0), (4.4,))]
    return f.track(keys, .9)[0]


CLOCK = [('sit1', 0), ('sit6', 8), ('w1a', 40), ('neb1', 58), ('w2a', 120), ('w2f', 135), ('w3a', 240), ('w3g', 265), ('time1', 300), ('time5', 480), ('time12', 560), ('pen1', 960), ('pen10', 978)]


def clock(f):
    pts = [(f.q[N(k)][0], v) for k, v in CLOCK]
    t = np.interp(f.t, [p[0] for p in pts], [p[1] for p in pts])
    m = int(21 * 60 + t) % 1440
    h = m // 60
    f.hud('YOU HAVE BEEN HERE', f'{int(t // 60)}:{int(t % 60):02d}', f'{(h - 1) % 12 + 1}:{m % 60:02d} {"PM" if h >= 12 else "AM"}', colour=GOLD if t < 240 else (1, .62, .25) if t < 700 else RED)


def night(f, cam, light=1., hud=True, **k):
    f.view(*cam)
    hw = width(f)
    grind = abs(width_speed(f))
    if grind > .02:
        f.shake(2.5 * min(1, grind * 2))
    R.scene(f, hw, (8.6 - hw) * 150, light, **k)
    if grind > .02:
        for s in (-1, 1):
            f.puffs(s * (hw + .8), .1, 12, 1.2, 2.2, .45, '#a8b0a8', .35 * min(1, grind * 2), rate=.9, seed=int(3 + s))
    f.bloom(.6, 172)
    if hud:
        clock(f)
    return hw


def width_speed(f):
    a, t = width(f), f.t
    f.t = t + .05
    b = width(f)
    f.t = t
    return (b - a) / .05


def bubble(f, x, y, text, k=1., tone='#f4efe0', ink=(.08, .09, .12), size=64, tail=(0, -1), flat=1.):
    """A speech bubble with words inside; tail points to the speaker."""
    if k <= 0:
        return
    sx, sy = f.px(x, y)
    s = f.s
    w, h = s.width(text, size) + 64, size * 1.55 * flat
    c = s.c
    c.save()
    c.translate(sx, sy)
    c.scale(.7 + .3 * eo(k), .7 + .3 * eo(k))
    c.set_source_rgba(*R.mix_hex(tone, tone, 0), min(1, k * 2))
    c.new_path()
    c.move_to(tail[0] * 40 - 26, h * .3 * (-tail[1]))
    c.line_to(tail[0] * 40 + 26, h * .3 * (-tail[1]))
    c.line_to(tail[0] * 110, -tail[1] * (h * .5 + 52))
    c.close_path()
    c.fill()
    c.restore()
    s.pill(sx - w / 2, sy - h / 2, w, h, R.mix_hex(tone, tone, 0), min(1, k * 2), min(34, h / 2))
    s.text(text, sx, sy + size * .34 * flat, size * (.75 + .25 * flat), ink, min(1, k * 2), outline=0, shadow=False)


# --- shots ------------------------------------------------------------------------------
@functools.lru_cache(None)
def people(n, cols, seed, lit):
    """Rows of plain people from the front, some of them marked."""
    def paint(p):
        r = np.random.default_rng(seed)
        marked = set(r.permutation(n)[:lit]) if lit else set()
        for i in range(n):
            x, y = (i % cols) * 1.0 + .5, -(i // cols) * 1.62 - 1.45
            tone = '#e0263c' if i in marked else '#5f7f86'
            figure(p, x, y, 1.35, top=tone, legs='#22343a' if i not in marked else '#5a0f1a', skin='#cbb3a4' if i not in marked else '#ffd9cc', hair='#1a1512', face=1 if r.random() < .5 else -1,
                   dress=r.random() < .12, long_hair=r.random() < .2)
    rows = math.ceil(n / cols)
    return Art(0, -rows * 1.62 - .1, cols, .2, 40, paint)


def s_open(f, i0):
    i = f.i
    if i <= N('open4'):
        cam = f.track([(0, (0, 4.3, 104)), (N('open2'), (-1.4, 3.7, 190)), (N('open3'), (0, 4.5, 34)), (N('open4'), (0, 4.4, 66))], .9)
        f.view(*cam)
        cam[2] *= 1 + .02 * f.since(i)
        k = f.k(N('open4'), 0, .5)
        night(f, cam, hud=False, who=1 if i < N('open4') or k > .9 else 0, stand=i < N('open3'), low=.7 if i < N('open4') else .1, paper=1 if i < N('open4') else None, talk=.6)
        f.big(0, 'YOU WILL SIGN', 190, 170, WHITE, delay=-.3)
        f.big(N('open3'), 'THIS IS A MACHINE', 190, 130, GOLD, delay=.8)
        if i == N('open4'):
            for n, (word, d) in enumerate((('ONE ROOM', .1), ('TWO CHAIRS', 1.0), ('TIME', 1.9))):
                a = f.k(i, d, .15)
                f.s.text(word, 430 + 530 * n, 170, 96, (WHITE, WHITE, RED)[n], a, fit=480)
    else:
        z = f.track([(N('open5'), (34,)), (N('open6'), (37,)), (N('open7'), (112,))], 1.2)[0]
        c = f.track([(N('open5'), (16, -9.7)), (N('open6'), (16, -9.7)), (N('open7'), (13.2, -9.0))], 1.2)
        f.view(c[0], c[1], z, 565)
        f.sky([(-40, '#050c0e'), (-12, '#10262a'), (12, '#050c0e')])
        with f.world() as p:
            p.lamp(16, -10, 22, (.5, .8, .85), .20)
        k = f.k(N('open6'), .1, 1.0)
        f.art(people(375, 32, 5, 0), 0, 0)
        f.art(people(375, 32, 5, 109), 0, 0, keep=(None, mix(-1, 34, k)), rough=1.2)
        f.bloom(.5, 185)
        f.big(N('open5'), '375 CLEARED BY DNA', 145, 105, WHITE, delay=.3)
        f.big(N('open6'), '29%', 170, 190, RED, delay=.5)
    if i == N('open8'):
        f.img[:] = 0
        k = f.k(i, .5, .9)
        f.view(0, 4.4, mix(120, 52, f.k(i, 0, 2.2)))
        R.scene(f, 8.6, 30 * f.since(i), who=1)
        if k < 1:                                            # the front wall slides away
            f.art(R.concrete(40., 11.6, 9), mix(-20, 24, k), -1.3)
        f.bloom(.6, 172)
        f.big(i, 'CUT IT OPEN', 180, 130, GOLD, delay=.6)


NEON = ((('YOU CAN', 'STAY SILENT'), -1), (('YOU CAN HAVE', 'A LAWYER'), 1))


def neon(f, k, a=1., flicker=False, side=3.7):
    for n, (words, s_) in enumerate(NEON):
        u = cl(k * 2.2 - n)
        if flicker:
            u *= .25 + .75 * (math.sin(f.t * 23 + n * 5) > -.2) * (math.sin(f.t * 5.3 + n) > -.55)
        for row, text in enumerate(words):
            sx, sy = f.px(s_ * side, 7.1 - row * .95)
            f.s.text(text, sx, sy, (.62 if row == 0 else .86) * f.z, (.55, 1, .72), u * a, outline=.10, fit=3.9 * f.z)
        if u > .4:
            f.s.glow(*f.px(s_ * side, 6.6), 3.0 * f.z, (.3, 1, .6), .16 * a * u)


def s_sit(f, i0):
    i = f.i
    if i == N('sit1'):
        k = f.k(i, .2, 2.6)
        f.view(mix(-1, 0, k), 4.2, mix(58, 66, k))
        R.scene(f, 8.6, 0, .75, who=0, door=1.) if False else None
        f.art(R.hall(), 0, 4)
        R.shell(f, 8.6, 0, .8, door=1.)
        with f.world() as p:
            R.chair(p, -3.0, 1)
            R.chair(p, 3.0, -1)
            R.table(p)
            x = mix(0, -1.9, k)
            p.lamp(0, 3.6, 7, (1, .9, .6), .5)
            figure(p, x, 0, 5.7, top=R.YOU, legs='#33384a', hair='#3a2418', face=-1, step=.8 * math.sin(f.t * 7) * (k < .98), arms=((-82 + 24 * math.sin(f.t * 7), -70), (-98 - 24 * math.sin(f.t * 7), -100)))
            R.lampshade(p, 0, .8, 2 * math.sin(f.t))
        f.bloom(.6, 172)
        clock(f)
        f.big(i, 'JUST TO TALK', 170, 120, WHITE, delay=1.0)
    elif i in (N('sit2'), N('sit3')):
        cam = f.track([(N('sit2'), (-2.2, 3.6, 110)), (N('sit3'), (0, 4.6, 62))], .8)
        night(f, cam, who=0)
        if i == N('sit3'):
            for text, x, y, w, h, d in (('NO WINDOW', -5.6, 6.0, 3.2, 2.4, .55), ('NO CLOCK', 5.2, 6.2, 2.0, 2.0, 1.15)):
                a = f.k(i, d, .3)
                with f.world() as p:
                    if 'CLOCK' in text:
                        p.disc(x, y, 1.0, None, a, edge='#c8d2ce', ew=.07)
                    else:
                        p.box(x - w / 2, y - h / 2, x + w / 2, y + h / 2, None, a, edge='#c8d2ce', ew=.07)
                    p.line([(x - w / 2, y - h / 2), (x + w / 2, y + h / 2)], '#e0263c', .10, a)
                f.label(text, x, y - h / 2 - .75, 46, WHITE, a)
    else:
        cam = f.track([(N('sit4'), (1.4, 4.2, 92)), (N('sit5'), (0, 5.0, 84)), (N('sit6'), (-1.2, 4.6, 104))], .8)
        night(f, cam, light=1. if i == N('sit4') else .55, hud=i == N('sit4'), talk=i == N('sit4'), paper=None)
        if i == N('sit4'):
            k = f.k(i, .2, .3)
            bubble(f, 1.2, 7.0, 'YOU HAVE THE RIGHT...', k, size=58, tail=(1.2, -1))
        else:
            neon(f, f.k(N('sit5'), .1, 1.8), 1., i == N('sit6'))


def s_exp(f, i0):
    """The hundred dollars: two lines of students walk to two doors."""
    i = f.i
    f.view(*f.track([(N('exp1'), (0, 1.0, 66)), (N('exp2'), (-7.0, 1.2, 74)), (N('exp3'), (7.0, 1.2, 74)), (N('exp4'), (0, 1.0, 62))], .9), 492)
    f.sky([(-14, '#0d0a14'), (-3.2, '#2a2438'), (4, '#3b3350'), (14, '#120e1c')])
    with f.world() as p:
        p.box(-40, -20, 40, -3.2, p.shade(0, -3.2, 0, -10, [(0, '#4a3f5a'), (1, '#0d0a14')]))
        for x in range(-40, 41, 4):
            p.line([(x * .55, -3.2), (x * 1.5, -12)], '#1c1626', .05, .6)
        for side, tone, name in ((-1, '#d8893a', 'DID IT'), (1, '#5b9bd0', 'INNOCENT')):
            cx = side * 7.2
            p.box(cx - 5.6, -3.2, cx + 5.6, 6.2, '#251f34', edge='#5a4f72', ew=.09)
            for n, (word, lit) in enumerate((('TALK', 1), ('SILENT', 0))):           # doors
                x = cx - 3.0 + 6.0 * n
                share = (.36 if side < 0 else .81)
                go = f.k(N('exp2') if side < 0 else N('exp3'), .3, 1.5)
                mine = share if n == 0 else 1 - share
                p.box(x - 1.7, -3.2, x + 1.7, 3.2, '#0e0b16', edge='#8a7ea8', ew=.10)
                p.box(x - 1.55, -3.2, x + 1.55, -3.2 + 6.2 * mine * go, tone if n == 0 else '#6a6480', .55)
        for side, tone in ((-1, '#d8893a'), (1, '#5b9bd0')):                          # 25 students each side of the drawing, shares rounded
            cx, share = side * 7.2, .36 if side < 0 else .81
            go = f.k(N('exp2') if side < 0 else N('exp3'), .1, 1.5)
            for k in range(25):
                r = np.random.default_rng(k * 7 + side + 3)
                sx = cx - 4.8 + (k % 13) * .8
                dx = cx + (-3.0 if k < round(25 * share) else 3.0) + r.normal() * .75
                u = ss(cl(go * 1.7 - .5 * r.random()))
                figure(p, mix(sx, dx, u), -4.6 - (k // 13) * 1.0 + u * (1.1 + .5 * r.random()), 2.1, top=tone, legs='#1d1830', hair='#1a1412', face=1 if dx > sx else -1,
                       step=.7 * math.sin(f.t * 8 + k) * (0 < u < 1), long_hair=k % 4 == 0)
        if i == N('exp1'):                                                             # the bill
            k = f.k(i, .4, .5)
            with p.at(0, 3.0 + .15 * math.sin(f.t * 2), 5 * math.sin(f.t * 1.4), .58 * eo(k)):
                p.box(-2.6, -1.15, 2.6, 1.15, '#9fc49a', edge='#2f5a38', ew=.12, r=.1)
                p.disc(0, 0, .75, '#7fae7c', edge='#2f5a38', ew=.08)
            p.lamp(0, 3, 6, (.7, 1, .7), .25 * k)
    f.bloom(.5, 182)
    if i == N('exp1'):
        f.label('$100', 0, 2.82 + .15 * math.sin(f.t * 2), 52, WHITE, f.k(i, .5, .3))
    for side, name, share in ((-1, 'GUILTY', 36), (1, 'INNOCENT', 81)):
        f.label(name, side * 7.2, 5.1, 58, (1, .75, .4) if side < 0 else (.6, .85, 1), 1)
        for n, word in enumerate(('TALK', 'STAY SILENT')):
            f.label(word, side * 7.2 - 3 + 6 * n, 3.55, 36, WHITE, .9)
        k = f.k(N('exp2') if side < 0 else N('exp3'), .5, .4)
        f.label(f'{int(share * eo(cl(k)))}%', side * 7.2 - 3.0, .2, 110, WHITE, k)
    f.big(N('exp4'), '"NOTHING TO HIDE"', 165, 120, GOLD, delay=.1)


SUIT = [   # helmet, breastplate, skirt, shoulders, arms, legs
    [(-.46, 5.25), (-.50, 5.95), (-.22, 6.34), (.26, 6.34), (.54, 5.95), (.50, 5.25), (.10, 5.05)],
    [(-.72, 4.85), (0, 5.02), (.72, 4.85), (.66, 3.55), (.42, 2.95), (-.42, 2.95), (-.66, 3.55)],
    [(-.48, 2.90), (.48, 2.90), (.66, 2.15), (0, 2.0), (-.66, 2.15)],
    [(-1.12, 4.55), (-.95, 4.98), (-.58, 5.0), (-.60, 4.35), (-1.02, 4.12)], [(1.12, 4.55), (.95, 4.98), (.58, 5.0), (.60, 4.35), (1.02, 4.12)],
    [(-1.06, 4.02), (-.70, 4.2), (-.62, 2.95), (-.95, 2.85)], [(1.06, 4.02), (.70, 4.2), (.62, 2.95), (.95, 2.85)],
    [(-.52, 2.0), (-.06, 1.95), (-.08, .30), (-.44, .30)], [(.52, 2.0), (.06, 1.95), (.08, .30), (.44, .30)]]


def plate(p, n, a=1.):
    pts = SUIT[n]
    xs, ys = [q[0] for q in pts], [q[1] for q in pts]
    p.poly(pts, p.shade(min(xs), max(ys), max(xs), min(ys), [(0, '#fff3c0'), (.45, '#f0bc48'), (1, '#9a6a1c')]), .92 * a, edge='#6a4310', ew=.05)
    m = [(mix(x, sum(xs) / len(xs), .22), mix(y, sum(ys) / len(ys), .22)) for x, y in pts]
    p.path(m)
    p._fill(None, a, '#fff6d8', .03)
    if n == 0:
        p.box(-.02, 5.60, .52, 5.72, '#2a1a08', a)
        for q in (.12, .26, .40):
            p.line([(q, 5.45), (q, 5.25)], '#2a1a08', .035, a)
    if n == 1:
        p.line([(0, 4.9), (0, 3.0)], '#8a5a18', .04, a)
        for q in (-1, 1):
            for y in (4.6, 4.1, 3.6):
                p.disc(.55 * q * (1 - (4.6 - y) * .1), y, .04, '#6a4310', a)


def s_arm(f, i0):
    """The armour of innocence, put on and taken off."""
    i = f.i
    off = f.k(N('arm2'), .5, .8)
    f.view(0, 3.2, 124 + 6 * f.since(i0) / 4, 560)
    f.sky([(-6, '#050c0e'), (3, '#1c3a40'), (12, '#050c0e')])
    with f.world() as p:
        for q in range(18):                                    # rays
            an = q * math.pi / 9 + f.t * .1
            p.poly([(0, 3.4), (12 * math.cos(an), 3.4 + 12 * math.sin(an)), (12 * math.cos(an + .16), 3.4 + 12 * math.sin(an + .16))], '#ffd98a', .07 * (1 - off))
        p.lamp(0, 3.4, 7, (1, .86, .5), .55 * (1 - off))
        p.disc(0, 0, 3.2, '#000000', .4, squash=.12)
        figure(p, 0, 0, 6.0, top=R.YOU, legs='#33384a', hair='#3a2418', arms=((-84, -80), (-96, -100)))
        fall = off * off
        for n, pts in enumerate(SUIT):
            r = np.random.default_rng(n + 2)
            dx, t = (r.random() - .5) * 7.5 * fall, (r.random() - .5) * 200 * fall
            cx, cy = sum(q[0] for q in pts) / len(pts), sum(q[1] for q in pts) / len(pts)
            on = cl(f.since(i0) * 4.2 - n * .30)
            with p.at(cx + dx, mix(cy + 1.4 * (1 - on), .45, fall), t):
                p.c.translate(-cx, -cy)
                plate(p, n, on)
        for k in range(16):
            u = (f.t * .3 + k * .37) % 1
            p.disc(3.2 * math.sin(k * 2.4), 6.5 * u, .035, '#ffe9a8', (1 - u) * .8 * (1 - off))
    f.bloom(.6, 175)
    f.big(N('arm1'), '"I DID NOTHING"', 150, 120, GOLD)
    f.big(N('arm2'), 'NO LAWYER', 150, 140, RED, delay=.9)


def s_sure(f, i):
    """What he sees in you, and what it is worth."""
    if i <= N('sure2'):                                       # through his eyes: every small thing is a sign
        f.view(0, 0, f.track([(N('sure1'), (92,)), (N('sure2'), (118,))], .8)[0], 560)
        f.sky([(-6, '#10201c'), (0, '#3a5248'), (6, '#10201c')])
        with f.world() as p:
            for x in range(-12, 13, 3):
                p.line([(x, -8), (x, 8)], '#24342e', .05)
            p.lamp(0, 3.5, 7, (1, .86, .52), .5)
            figure(p, 0 + .02 * math.sin(f.t * 23), -5.6, 9.6, top=R.YOU, legs='#33384a', hair='#3a2418', face=-1, lean=3, arms=((-62, -10 + 3 * math.sin(f.t * 17)), (-70, -16)))
            k = f.k(N('sure1'), .2, .5)
            for s_ in (-1, 1):                                 # two lenses
                p.disc(s_ * 4.2, .4, 5.0, None, .9 * k, edge='#0a0f0e', ew=1.1)
            p.box(-.5, .2, .5, .7, '#0a0f0e', .9 * k)
            for n in range(3):                                 # sweat
                u = (f.t * .6 + n / 3) % 1
                p.disc(-.55 + .3 * n, 3.4 - 1.3 * u, .07, '#bfe6ff', 1 - u, squash=1.5)
        f.bloom(.5, 180)
        for n, (word, x, y) in enumerate((('SWEATING', -4.6, 2.9), ('LOOKS AWAY', 4.7, 1.9), ('TOO QUIET', -4.8, -1.0), ('TOO CALM', 4.8, -1.9))):
            f.tag(word, x, y, RED, f.k(N('sure2'), .15 + .3 * n, .15), 56, 'c')
        f.big(N('sure1'), 'HE IS SURE', 150, 120, WHITE, delay=.7)
        return
    t = f.since(N('sure3'))                                    # the coin
    f.view(0, 0, 84, 540)
    f.sky([(-7, '#0d0a14'), (0, '#33294a'), (7, '#0d0a14')])
    turn = math.cos(t * 7.5) if i < N('sure5') else 1 - .06 * abs(math.sin(f.t * 2))
    y = 1.3 + 1.0 * abs(math.sin(t * 1.9)) * (i < N('sure5'))
    with f.world() as p:
        p.lamp(0, 1, 9, (1, .85, .5), .4)
        p.box(-9, -4.4, 9, -3.6, '#1c1628', r=.4)
        a = f.k(N('sure3'), .3, .9)
        p.box(-8.8, -4.25, -8.8 + 17.6 * .54 * a, -3.75, '#e8a03a', r=.25)
        p.line([(0, -4.7), (0, -3.3)], WHITE, .08)
        w = max(.06, abs(turn))
        with p.at(0, y, 0, 1, sx=w):
            p.disc(0, 0, 2.4, p.shade(-2, 2, 2, -2, [(0, '#fff0b8'), (.5, '#e0b04a'), (1, '#8a5c18')]), edge='#6a4310', ew=.14)
            p.disc(0, 0, 2.0, None, edge='#8a5c18', ew=.07)
            if turn > 0:
                figure(p, 0, -1.6, 3.2, top='#8a5c18', legs='#7a4f14', skin='#a8741f', hair='#7a4f14')
            else:
                p.line([(-1, 1), (1, -1)], '#8a5c18', .4)
                p.line([(1, 1), (-1, -1)], '#8a5c18', .4)
        if i == N('sure5'):
            for n in range(6):
                figure(p, -8.4 + n * 1.05 if n < 3 else 5.6 + (n - 3) * 1.05, -3.6, 4.0, top='#2f4a7a', legs='#1a2030', hair='#16121c', hat='#22355a', face=1 if n < 3 else -1, arms=((60, 85), (-95, -95)) if n in (1, 4) else ((-85, -80), (-95, -95)))
    f.bloom(.6, 172)
    f.label('50', 0, -5.35, 54, WHITE, .9)
    f.big(N('sure3'), '54%', 150, 160, GOLD, delay=.9)
    f.big(N('sure4'), 'A COIN: 50%', 150, 130, WHITE)
    f.big(N('sure5'), 'MORE SURE, NOT MORE RIGHT', 150, 95, RED, delay=1.0)


def s_wall1(f, i0):
    i = f.i
    if N('sure1') <= i <= N('sure5'):
        return s_sure(f, i)
    if i == N('w1f'):                                          # the room turned into a funnel
        f.view(0, 1.5, 60 + 1.5 * f.since(i), 560)
        f.sky([(-14, '#060c0e'), (2, '#16292c'), (14, '#060c0e')])
        with f.world() as p:
            p.poly([(-10, 8), (10, 8), (1.1, -4.2), (1.1, -8), (-1.1, -8), (-1.1, -4.2)], p.shade(-10, 0, 10, 0, [(0, '#66736f'), (.5, '#22302e'), (1, '#4a5552')]), edge='#8f9b97', ew=.35)
            p.poly([(-8.9, 7.8), (8.9, 7.8), (.75, -4.1), (.75, -8), (-.75, -8), (-.75, -4.1)], '#0b1314')
            p.lamp(0, -7.2, 4, (1, .2, .25), .8)
            for k in range(13):
                u = (f.t * .22 + k / 13) % 1
                y = mix(8.6, -8, u ** 1.4)
                half = max(.3, (y + 4.1) / 11.9 * 8.6) if y > -4 else .3
                x = math.sin(k * 2.7) * half * .72 * (1 - .15 * math.sin(f.t + k))
                s_ = mix(1.15, .34, u)
                with p.at(x, y, 25 * math.sin(k + f.t * .8), s_):
                    p.box(-1.0, -.55, 1.0, .55, '#f4efe0', r=.35)
                    p.poly([(-.4, -.5), (.2, -.5), (-.5, -1.0)], '#f4efe0')
            R.cog(p, -13.4, -1, 3.1, f.t * 30)
            R.cog(p, 13.4, -1, 3.1, -f.t * 30)
        for k in range(13):
            u = (f.t * .22 + k / 13) % 1
            y = mix(8.6, -8, u ** 1.4)
            half = max(.3, (y + 4.1) / 11.9 * 8.6) if y > -4 else .3
            x = math.sin(k * 2.7) * half * .72 * (1 - .15 * math.sin(f.t + k))
            if u < .72:
                q = mix(1.15, .34, u)
                sx, sy = f.px(x, y)
                f.s.text(('NO', 'AT HOME', 'NO!', 'NEVER', 'MAYBE')[k % 5], sx, sy + 15 * q, 42 * q, (.1, .1, .14), 1, outline=0, shadow=False, fit=100 * q)
        f.bloom(.6, 172)
        clock(f)
        f.big(i, 'ONE WAY OUT', 860, 100, RED, delay=1.2)
        return
    cam = f.track([(N('w1a'), (0, 4.5, 50)), (N('w1b'), (.6, 4.3, 98)), (N('w1c'), (1.9, 4.9, 160)), (N('w1d'), (-.6, 4.2, 104)), (N('w1e'), (0, 4.5, 56))], .8)
    night(f, cam, stand=i > N('w1a'), talk=i in (N('w1b'), N('w1d')), low=.25 * f.k(N('w1d'), 0, 3))
    f.big(N('w1a'), 'WALL 1: CERTAINTY', 170, 120, GOLD, delay=.3)
    if i == N('w1b'):
        bubble(f, 0, 7.3, 'WE KNOW YOU DID IT.', f.k(i, .05, .25), size=72, tail=(2.2, -1))
    if i == N('w1c'):
        a, b = 1 - f.k(i, .9, .2), f.k(i, .95, .25)
        bubble(f, -.4, 6.0, 'DID YOU?', a, size=80, tail=(2, -1))
        bubble(f, -.4, 6.0, 'WE KNOW.', b, tone='#e0263c', ink=WHITE, size=96, tail=(2, -1))
    if i == N('w1d'):
        for n, d in enumerate((.1, 1.7)):
            k = f.k(i, d, .2)
            sq = f.k(i, d + .55, .25)
            bubble(f, -3.0 + .3 * n, 6.6 - .1 * n, 'NO.', k * (1 - f.k(i, d + 1.3, .2)), size=80, tail=(0, -1), flat=1 - .55 * sq)
            bubble(f, .3, mix(8.6, 7.3, sq), 'LISTEN TO ME', sq * (1 - f.k(i, d + 1.3, .2)), tone='#e0263c', ink=WHITE, size=66, tail=(2, -1))


@functools.lru_cache(None)
def plains():
    def paint(p):
        p.box(-30, -14, 30, 0, p.shade(0, 0, 0, -14, [(0, '#8a6a30'), (1, '#1c1408')]))
        r = np.random.default_rng(2)
        for _ in range(900):
            x, y = -30 + 60 * r.random(), -9 * r.random() ** 1.6
            p.line([(x, y), (x + r.normal() * .1, y + .3 + .25 * r.random())], '#c79a48' if r.random() < .5 else '#5f4518', .05)
        p.poly([(-4.5, 0), (4.5, 0), (4.5, 4.4), (0, 7.4), (-4.5, 4.4)], '#cfc4ae', edge='#3a3022', ew=.1)
        for y in np.arange(.4, 4.4, .42):
            p.line([(-4.5, y), (4.5, y)], '#a89a80', .05)
        p.poly([(-5.2, 4.1), (0, 7.8), (5.2, 4.1), (4.7, 3.9), (0, 7.1), (-4.7, 3.9)], '#4a3226')
        p.box(2.2, 6.0, 3.0, 8.6, '#7a4030')
        for x in (-2.9, 2.0):
            p.box(x - .8, 1.6, x + .8, 3.5, '#ffd27a', edge='#3a3022', ew=.12)
            p.line([(x, 1.6), (x, 3.5)], '#3a3022', .08)
        p.box(-.75, 0, .75, 2.9, '#5a3a26', edge='#2a1c12', ew=.1)
        for x in (-19, -23, 15, 21):                            # poles of the telephone line
            p.line([(x, -.5), (x, 7)], '#2a1c12', .2)
            p.line([(x - .9, 6.4), (x + .9, 6.4)], '#2a1c12', .16)
    return Art(-30, -14, 30, 9, 26, paint, grain=.05)


def s_neb(f, i0):
    i = f.i
    if i <= N('neb2'):
        f.view(mix(3, 0, f.k(i0, 0, 5)), 2.6, mix(48, 60, f.k(i0, 0, 6)), 620)
        f.sky([(-3, '#c8643a'), (2, '#8a3a48'), (8, '#2c2244'), (20, '#0b0a1c')], .5)
        f.art(plains())
        with f.world() as p:
            for x in (-2.9, 2.0):
                p.lamp(x, 2.5, 2.6, (1, .8, .4), .5)
            for x in (-7.5, 8.6):                               # police lights
                on = math.sin(f.t * 9 + x) > 0
                k = f.k(N('neb2'), .2, .5)
                p.box(x - 1.7, .2, x + 1.7, 1.2, '#1a1c26', k, r=.3)
                p.box(x - .9, 1.1, x + .9, 1.9, '#2a2e3c', k, r=.3)
                p.disc(x, 2.05, .2, '#ff3b52' if on else '#4a8aff', k)
                p.lamp(x, 2.0, 6, (1, .2, .3) if on else (.25, .5, 1), .5 * k)
                for q in (-1, 1):
                    p.disc(x + q, .2, .36, '#05060a', k)
        f.bloom(.7, 165)
        f.big(N('neb1'), 'ONE CASE', 170, 130, WHITE)
        f.big(N('neb2'), 'NEBRASKA, 1955', 170, 130, GOLD, delay=0)
    elif i <= N('neb7'):
        # one long cell block of years, seen from the side
        t = {N('neb3'): 0, N('neb4'): 1, N('neb5'): 2, N('neb6'): 3, N('neb7'): 4}
        x = f.track([(k, (v * 12.,)) for k, v in t.items()], .8)[0]
        f.view(x, 3.6, 84, 560)
        f.sky([(-6, '#0a0c10'), (3, '#2b2f38'), (12, '#0a0c10')])
        with f.world() as p:
            for n in range(-1, 6):
                cx = n * 12
                p.box(cx - 5.7, 0, cx + 5.7, 8.2, p.shade(0, 8, 0, 0, [(0, '#2c3340'), (1, '#4a5260')]), edge='#11141a', ew=.3)
                p.box(cx + 5.7, -.6, cx + 6.3, 8.8, '#5a6270')
                p.lamp(cx, 7.2, 5, (1, .9, .65), .35)
            p.box(-30, -8, 90, 0, '#14171d')
            R.table(p, 0, 3.4)                                   # 1 he signs
            R.chair(p, -2.4, 1)
            figure(p, -2.4, -.1, 5.6, top='#a89468', legs='#3a3428', hair='#5a4028', sit=True, lean=10, arms=((-40, -6), (-60, -10)))
            p.poly([(-.7, 2.63), (.7, 2.63), (.85, 2.75), (-.55, 2.75)], '#f4efe0')
            figure(p, 13.2, 0, 5.8, top='#a89468', legs='#3a3428', hair='#5a4028', arms=((60 + 9 * math.sin(f.t * 9), 80), (120 - 9 * math.sin(f.t * 9), 100)))       # 2 takes it back
            for n in range(3):
                u = (f.t * .8 + n / 3) % 1
                with p.at(10.2 + 1.7 * math.sin(n * 2 + u * 3), 6.4 - 5 * u, 200 * u + 60 * n, .55):
                    p.poly([(-.7, -.9), (.6, -.7), (.7, .8), (-.5, .9)], '#f4efe0', 1 - u)
            for n in range(12):                                  # 3 the jury
                figure(p, 19.6 + (n % 6) * 1.55, .2 + (n // 6) * 1.5, 3.7, top=('#6a5a4a', '#4a5a6a', '#6a4a52')[n % 3], legs='#22242c', face=1, sit=False, long_hair=n % 4 == 1)
            p.box(18.4, 0, 29.4, 1.9, '#5a3c26', edge='#2a1a10', ew=.12)
            figure(p, 34.2, 0, 5.8, top='#a89468', legs='#3a3428', hair='#8a8070', arms=((-60, -30), (-100, -100)))      # 4 behind bars, the other man in the light
            for q in np.arange(31.4, 36.6, .55):
                p.line([(q, 0), (q, 8.2)], '#9aa3b2', .13)
            k = f.k(N('neb6'), .3, .5)
            p.lamp(39.0, 3.5, 5, (1, .25, .3), .6 * k)
            figure(p, 39.0, 0, 6.0, top='#2a2430', legs='#16141c', hair='#0c0a10', face=-1, arms=((-20, 40), (-95, -95)))
            k = f.k(N('neb7'), .1, .4)                             # 5 the money
            figure(p, 45.4, 0, 5.6, top='#a89468', legs='#3a3428', hair='#c8c4bc', lean=8, arms=((-70, -40), (-95, -95)))
            for n in range(24):
                q = cl(k * 3 - n * .08)
                p.box(48.0 + (n % 6) * 1.05, .1 + (n // 6) * .5, 48.95 + (n % 6) * 1.05, .52 + (n // 6) * .5, '#8fbf8a', q, edge='#2f5a38', ew=.05)
        f.bloom(.6, 176)
        f.big(N('neb3'), 'SIGNED', 180, 150, RED)
        f.big(N('neb4'), 'TAKEN BACK', 180, 140, WHITE)
        f.big(N('neb5'), 'LIFE', 180, 190, RED, delay=1.6)
        f.big(N('neb6'), 'THE REAL ONE', 180, 140, GOLD, delay=.2)
        f.big(N('neb7'), '$500,000', 180, 170, GREEN, delay=.7)
    else:                                                        # rooms without end
        z = mix(40, 11.5, f.k(i, .1, 2.4))
        f.view(0, 4.4, z)
        f.sky([(-60, '#050a0c'), (4, '#122326'), (70, '#050a0c')])
        with f.world() as p:
            for gx in range(-5, 6):
                for gy in range(-4, 5):
                    x, y = gx * 17, gy * 12
                    p.box(x - 6.6, y - .8, x + 6.6, y + 9.8, '#66736f')
                    p.box(x - 5.6, y, x + 5.6, y + 9, '#33443f')
                    p.poly([(x - .4, y + 6.4), (x + .4, y + 6.4), (x + 3.6, y), (x - 3.6, y)], (1, .86, .52), .32)
                    p.disc(x, y + 6.3, .5, '#fff3cf')
                    figure(p, x - 2.4, y, 4.6, top=(R.YOU, '#b86a4a', '#7fae6a', '#b08ac8')[(gx + gy * 3) % 4], sit=True, lean=8)
                    figure(p, x + 2.4, y, 5.2, top=R.OLD, face=-1, lean=6, arms=((-20 + 8 * math.sin(f.t * 6 + gx + gy), 10), (-80, -60)))
        f.bloom(.7, 165)
        f.big(i, 'EVERYWHERE', 190, 150, WHITE, delay=.9)


# --- the second wall ----------------------------------------------------------------------
def s_wall2(f, i0):
    i = f.i
    if i <= N('w2b'):
        cam = f.track([(N('w2a'), (0, 4.5, 58)), (N('w2b'), (.2, 3.6, 150))], .9)
        night(f, cam, talk=i == N('w2b'), folder=f.k(N('w2b'), .2, .4), low=.3)
        f.big(N('w2a'), 'WALL 2: A LIE', 170, 125, GOLD, delay=.3)
        if i == N('w2b'):
            bubble(f, .8, 5.6, 'YOUR FINGERPRINTS.', f.k(i, 1.2, .25), size=74, tail=(1.4, -1))
    elif i == N('w2c'):                                       # over the table, looking into the folder
        k = f.k(i, .1, .5)
        f.view(0, 0, 100 + 4 * f.since(i), 540)
        f.sky([(-6, '#14181a'), (0, '#3a4348'), (6, '#14181a')])
        with f.world() as p:
            p.box(-9, -4.6, 9, 4.6, p.shade(-9, 4, 9, -4, [(0, '#7a828c'), (1, '#4a525c')]), edge='#1c2026', ew=.2)
            p.lamp(0, 1, 8, (1, .88, .55), .4)
            p.box(-5.2, -3.4, 0, 3.4, '#c9a24a', edge='#6a5020', ew=.08, r=.12)
            p.box(0, -3.4, 5.2, 3.4, '#d8b25a', edge='#6a5020', ew=.08, r=.12)
            p.box(-1.0, 3.3, 1.6, 3.9, '#c9a24a', r=.1)
            for x in (-4.7, .5):
                p.box(x, -2.9, x + 4.2, 2.9, '#f4efe0', edge='#c8c0a8', ew=.04)
                for y in np.arange(-2.3, 2.6, .42):
                    p.line([(x + .35, y), (x + 3.85, y)], '#d8d0bc', .035)
            q = f.k(i, 1.3, .4)
            for n in range(5):                                  # the prints that are not there
                x, y = .95 + n * .72, .6
                for r_ in np.arange(.08, .33, .055):
                    p.disc(x, y, r_, None, (1 - q) * .9 * k, edge='#3a3a4a', ew=.022, squash=1.35)
                p.disc(x, y, .34, None, q, edge='#e0263c', ew=.035, squash=1.35)
        f.bloom(.4, 200)
        f.big(i, 'EMPTY', 190, 170, RED, delay=1.45)
    elif i in (N('w2d'), N('w2e')):                           # the court
        f.view(0, 5.5, f.track([(N('w2d'), (41,)), (N('w2e'), (47,))], 1.0)[0], 640)
        f.sky([(-4, '#1a2434'), (6, '#3a4a68'), (20, '#0c1220')], .4)
        with f.world() as p:
            p.box(-60, -20, 60, 0, p.shade(0, 0, 0, -9, [(0, '#4a5060'), (1, '#0c1018')]))
            for n in range(5):
                p.box(-13 - n * .9, -n * .55, 13 + n * .9, .6 - n * .55, ('#d8d4c8', '#c4c0b4')[n % 2])
            p.box(-11.5, .6, 11.5, 9.0, '#4a4c58')
            for x in np.linspace(-10.4, 10.4, 8):
                p.box(x - .75, .6, x + .75, 9.0, p.shade(x - .75, 0, x + .75, 0, [(0, '#8a8678'), (.4, '#f0ecdf'), (1, '#8f8b7d')]))
                p.box(x - 1.0, 8.6, x + 1.0, 9.2, '#e8e4d6')
            p.box(-12.4, 9.1, 12.4, 10.4, '#e0dccf', edge='#8a8678', ew=.08)
            p.poly([(-12.8, 10.4), (12.8, 10.4), (0, 14.6)], '#e8e4d6', edge='#8a8678', ew=.12)
            k = f.k(N('w2e'), .3, .5)
            p.box(-1.55, .6, 1.55, 6.4, '#1a1c24')
            p.box(-1.4, .6, 1.4, 6.2, '#ffd98a', k)
            p.lamp(0, 3.4, 8, (1, .85, .45), .6 * k)
            for n in range(6):
                figure(p, -9 + n * 3.4 + .6 * math.sin(f.t * .7 + n), -2.6, 2.5, top=('#3a4358', '#5a3a42', '#3f5a4a')[n % 3], step=.5 * math.sin(f.t * 5 + n), face=1 if n % 2 else -1)
        f.bloom(.5, 185)
        f.big(N('w2d'), 'ALLOWED?', 150, 130, WHITE)
        f.big(N('w2e'), 'SINCE 1969', 135, 120, RED, 'FRAZIER V. CUPP', delay=1.0)
    else:
        s_memory(f, i, 0)


def s_memory(f, i, broken):
    """A shelf of framed pictures: what you remember of that evening."""
    f.view(0, 0, 88 + 3 * f.since(i), 540)
    f.sky([(-8, '#0f0a16'), (0, '#3a2a48'), (8, '#0f0a16')])
    with f.world() as p:
        p.lamp(0, 1, 11, (1, .8, .55), .30)
        for y in (-3.2, 1.0):
            p.box(-11, y - .3, 11, y, '#6a4630', edge='#2a1a10', ew=.08)
        r = np.random.default_rng(6)
        for n in range(8):
            x, y = -8.1 + (n % 4) * 5.4, 1.0 if n < 4 else -3.2
            dead = f.k(i, .5 + .16 * n, .35) * (.75 if not broken else 1) if n in (1, 2, 5, 6) or broken else 0
            sway = 9 * dead * math.sin(f.t * 3 + n) * (n in (2, 5))
            with p.at(x, y, sway):
                p.box(-1.75, 0, 1.75, 3.1, '#8a6a3a', edge='#3a2a14', ew=.09)
                p.box(-1.45, .3, 1.45, 2.8, mix_hex('#7fb3c8', '#2a2430', dead))
                p.box(-1.45, .3, 1.45, 1.1, mix_hex('#6a8a58', '#1c1820', dead))
                if n % 4 == 0:
                    figure(p, -.4, .45, 1.7, top=R.YOU, a=1 - .85 * dead)
                    figure(p, .5, .45, 1.6, top='#d07a9a', dress=True, long_hair=True, face=-1, a=1 - .85 * dead)
                elif n % 4 == 1:
                    p.box(-.9, 1.0, .9, 1.9, '#d8c49a', 1 - dead)
                    p.poly([(-1.1, 1.9), (1.1, 1.9), (0, 2.5)], '#a04a38', 1 - dead)
                elif n % 4 == 2:
                    p.box(-1.0, .6, 1.0, 1.1, '#4a7ac8', 1 - dead, r=.2)
                    p.disc(-.55, .6, .2, '#14161c', 1 - dead)
                    p.disc(.55, .6, .2, '#14161c', 1 - dead)
                else:
                    p.disc(.5, 2.1, .35, '#fff0b8', 1 - dead)
                    p.line([(-1.2, 1.1), (-.2, 1.9), (.6, 1.1)], '#4a5a78', .12, 1 - dead)
                if dead > .1:                                   # cracks
                    c = (r.normal() * .4, 1.6 + r.normal() * .3)
                    for a in range(7):
                        t = a * .9 + r.random()
                        m = (c[0] + .7 * dead * math.cos(t), c[1] + .6 * dead * math.sin(t))
                        p.line([c, m, (m[0] + .6 * dead * math.cos(t + .4), m[1] + .5 * dead * math.sin(t + .4))], '#ffffff', .03, .9)
    f.bloom(.5, 180)
    f.big(i, 'WHAT YOU REMEMBER' if not broken else 'YOUR MEMORY', 180, 120, WHITE if not broken else RED, delay=.1 if not broken else .9)


def s_key(f, i):
    """One key, as big as a house, and the crack that starts from it."""
    crack = f.k(i, 1.7, .5)
    f.view(0, 0, 96 + 3 * f.since(i), 520)
    f.sky([(-6, '#0c1214'), (0, '#33484c'), (6, '#0c1214')])
    with f.world() as p:
        for gx in range(-3, 4):
            for gy in range(-2, 3):
                if (gx, gy) != (0, 0):
                    x, y = gx * 4.7 + gy * .6, gy * 4.2
                    p.box(x - 2.1, y - 1.9, x + 2.1, y + 1.8, '#8f8a78', edge='#3a382f', ew=.1, r=.4)
                    p.box(x - 1.6, y - 1.2, x + 1.6, y + 1.6, '#b5af9a', r=.3)
        d = -.25 * f.k(i, .3, .12) * (1 - f.k(i, .5, .2))
        p.lamp(0, 0, 6, (1, .25, .3), .55)
        p.box(-2.4, -2.2, 2.4, 2.1, '#b8b098', edge='#3a382f', ew=.12, r=.5)
        p.box(-1.9, -1.4 + d, 1.9, 1.85 + d, '#f0ead6', edge='#8a8470', ew=.05, r=.35)
        r = np.random.default_rng(12)
        for k in range(9):
            t, q, c = k * .7 + .2, 0., (0., .2)
            for _ in range(5):
                n = (c[0] + 1.7 * crack * math.cos(t), c[1] + 1.5 * crack * math.sin(t))
                p.line([c, n], '#14100c', .11, 1)
                p.line([(c[0] + .05, c[1]), (n[0] + .05, n[1])], '#ff4a5a', .04, .9)
                c, t = n, t + r.normal() * .45
    f.bloom(.5, 195)
    sx, sy = f.px(0, 0)
    f.s.text('ALT', sx, sy + 60, 190, (.16, .15, .13), 1, outline=0, shadow=False)


def s_alt(f, i0):
    i = f.i
    if i == N('alt11'):
        return s_memory(f, i, 1)
    if i == N('alt10'):
        return s_key(f, i)
    dark = f.k(N('alt3'), .5, .08)
    cam = f.track([(N('alt1'), (0, 4.6, 62)), (N('alt2'), (.9, 2.6, 170)), (N('alt3'), (.6, 4.6, 120)), (N('alt4'), (-.6, 4.8, 84)), (N('alt5'), (.9, 2.6, 180)), (N('alt6'), (0, 4.6, 66)), (N('alt7'), (1.5, 4.8, 80)), (N('alt8'), (0, 4.4, 60)), (N('alt9'), (-3.2, 4.8, 104))], .8)
    f.view(*cam, 560)
    f.sky([(-6, '#1a2a30'), (0, '#3f5a5e'), (6, '#5f7f7f'), (14, '#223438')])
    with f.world() as p:
        p.box(-40, -20, 40, 0, p.shade(0, 0, 0, -6, [(0, '#7a8a80'), (1, '#1a2422')]))
        for x in range(-12, 13, 6):                               # a 1990s lab: blinds, posters, a shelf
            p.box(x - 2.2, 5.4, x + 2.2, 9.6, '#a8c4c4', edge='#2a3a3a', ew=.12)
            for y in np.arange(5.6, 9.5, .32):
                p.line([(x - 2.1, y), (x + 2.1, y)], '#5f7f7f', .07)
        p.lamp(.8, 4.6, 7, (.5, 1, .75), .35 * (1 - dark))
        p.box(-3.0, 2.2, 5.2, 2.5, '#b08a58', edge='#3a2814', ew=.06)
        for x in (-2.7, 4.9):
            p.line([(x, 2.2), (x, 0)], '#3a2814', .2)
        p.poly([(-.6, 2.95), (2.8, 2.95), (3.0, 6.1), (-.8, 6.1)], '#d8d0b8', edge='#5a5444', ew=.08)      # the monitor
        p.box(-.45, 3.3, 2.65, 5.8, mix_hex('#0e3a2a', '#050505', dark), edge='#4a4638', ew=.12, r=.2)
        if dark < 1:
            for n in range(6):
                p.line([(-.2, 5.4 - n * .34), (-.2 + 2.3 * ((n * .37 + (f.t * .9 if n == 5 else .5)) % 1), 5.4 - n * .34)], '#5affa8', .09)
        else:
            p.line([(.9, 4.9), (1.3, 4.2)], '#ff3b52', .14)
            p.line([(1.3, 4.9), (.9, 4.2)], '#ff3b52', .14)
        p.box(.3, 2.5, 1.9, 2.95, '#c8c0a8', edge='#5a5444', ew=.06)
        p.poly([(-1.0, 2.5), (3.0, 2.5), (3.2, 2.78), (-1.2, 2.78)], '#e8e2d0', edge='#5a5444', ew=.05)       # keyboard
        for a in range(3):
            for b in range(15):
                p.box(-.95 + b * .262 - a * .02, 2.53 + a * .078, -.75 + b * .262 - a * .02, 2.59 + a * .078, '#a8a08a', r=.02)
        hot = .5 + .5 * math.sin(f.t * 7)
        if i in (N('alt2'), N('alt5')):
            p.box(.36, 2.52, .62, 2.61, '#ff3b52', r=.02)
            p.lamp(.49, 2.6, .9, (1, .25, .3), .5 + .3 * hot)
        R.chair(p, -2.9, 1)
        fast = 1 if i in (N('alt1'), N('alt2')) else 0
        figure(p, -2.9, -.1, 5.5, top='#d0a03a', legs='#3a4458', hair='#5a2f18', sit=True, long_hair=True, lean=6 - 10 * f.k(N('alt4'), .1, .3) + 14 * f.k(N('alt6'), .1, .5),
               arms=((-44 + 7 * fast * math.sin(f.t * 21), 0), (-52 + 7 * fast * math.sin(f.t * 19 + 1), -4)))
        if i >= N('alt4'):                                        # the researcher
            k = f.k(N('alt4'), 0, .35)
            figure(p, mix(9, 5.9, k), 0, 6.0, top='#f0ece0', legs='#3a3a4a', hair='#3a3a3a', face=-1, coat=True, arms=((-10 + 6 * math.sin(f.t * 6), 6), (-80, -60)))
        if i >= N('alt7'):                                        # the witness
            k = f.k(N('alt7'), 0, .35)
            figure(p, mix(-11, -5.9, k), 0, 5.6, top='#9a4a8a', legs='#2a2438', hair='#1a1210', face=1, long_hair=True, arms=((0 + 5 * math.sin(f.t * 5), 8), (-95, -95)))
        if N('alt6') <= i <= N('alt9'):
            k = f.k(N('alt6'), .3, .4)
            p.poly([(-2.3, 2.52), (-1.2, 2.52), (-1.05, 2.66), (-2.15, 2.66)], '#ffffff', k)
    f.bloom(.5, 185)
    if i == N('alt2'):
        f.label('ALT', .49, 3.02, 84, RED, 1)
        f.arrow((-.5, 3.4), (.38, 2.72), RED, 14, f.k(i, .8, .3))
    if i == N('alt4'):
        bubble(f, 3.6, 7.4, 'YOU HIT IT!', f.k(i, 0, .2), size=80, tone='#e0263c', ink=WHITE, tail=(1.6, -1))
    if i == N('alt7'):
        bubble(f, -4.4, 7.2, 'I SAW IT.', f.k(i, 1.6, .2), size=78, tone='#c86ab8', ink=WHITE, tail=(-1, -1))
    f.big(N('alt1'), 'THE ALT KEY TEST', 170, 115, WHITE, delay=0)
    f.big(N('alt3'), 'CRASH', 170, 170, RED, delay=.5)
    f.big(N('alt5'), 'NOBODY HIT IT', 170, 130, WHITE)
    n = int(69 * eo(cl(f.since(N('alt6'), .1) / .7)))
    f.big(N('alt6'), f'{n}% SIGNED', 180, 160, GOLD, delay=.1)
    f.big(N('alt8'), '100% SIGNED', 180, 170, RED, delay=.9)
    f.big(N('alt9'), '65% BELIEVED IT', 180, 145, RED, delay=.1)


# --- the third wall -------------------------------------------------------------------------
def s_wall3(f, i0):
    i = f.i
    cam = f.track([(N('w3a'), (0, 4.5, 60)), (N('w3b'), (.8, 4.0, 112)), (N('w3c'), (1.6, 4.4, 140)), (N('w3d'), (-1.3, 4.2, 128)), (N('w3e'), (0, 4.2, 100)), (N('w3f'), (0, 4.3, 78))], .9)
    if i < N('w3g'):
        warm = f.k(N('w3a'), .4, 1.4)
        door = f.k(N('w3f'), .4, .7) if i >= N('w3f') else None
        night(f, cam, light=1, second=1, cup=i >= N('w3b'), talk=.6 * (i in (N('w3c'), N('w3d'))), low=.35 - .2 * warm, tone=(1, mix(.86, .70, warm), mix(.52, .34, warm)), door=door)
        f.big(N('w3a'), 'WALL 3: KINDNESS', 170, 120, GOLD, delay=.3)
        if i == N('w3c'):
            bubble(f, .1, 6.6, "YOU'RE NOT A BAD PERSON", f.k(i, .05, .25), tone='#ffd9a0', size=58, tail=(2.6, -1))
        if i == N('w3d'):
            bubble(f, -.9, 6.6, 'JUST AN ACCIDENT, RIGHT?', f.k(i, .05, .25), tone='#ffd9a0', size=58, tail=(3, -1))
        f.big(N('w3f'), 'A WAY OUT?', 165, 125, WHITE, delay=.6)
    else:                                                        # behind the door
        x = mix(-7, 6, f.k(i, .4, 1.6))
        f.view(x, 2.6, 56, 560)
        f.sky([(-20, '#04070a'), (2, '#141c22'), (16, '#04070a')])
        with f.world() as p:
            p.box(-24, 0, -4, 9, '#4a5a52')
            p.lamp(-9, 5, 9, (1, .7, .35), .5)
            p.box(-24, -1.4, -3.2, 0, '#66736f')
            p.box(-4, 7.2, -2.6, 10, '#66736f')
            p.box(-24, 9, -2.6, 10.2, '#66736f')
            figure(p, -7.4 + .5 * math.sin(f.t), 0, 5.6, top=R.YOU, legs='#33384a', hair='#3a2418', step=.5 * math.sin(f.t * 5), arms=((-40, -10), (-90, -90)))
            p.box(-4.0, 0, -3.4, 7.2, '#ffe6ac')
            p.lamp(-3.4, 3.6, 7, (1, .88, .55), .6)
            pts = curve([(-3.2, 0), (1, -.5), (5, -3.4), (9.6, -6.6), (13, -7.4)], 10, False)
            p.line([(a, b - .35) for a, b in pts], '#7a8a9a', .8)                 # a slide, down
            p.line(pts, '#d8e0ea', .22)
            for q in pts[4::7]:
                p.line([q, (q[0], -14)], '#2a343e', .3)
            p.box(11.6, -8.0, 22, -7.4, '#66736f')
            p.box(11.6, -7.4, 22, 1.4, '#1a2026', edge='#66736f', ew=.5)
            for q in np.arange(12.2, 22, .85):
                p.line([(q, -7.4), (q, 1.2)], '#a8b2c0', .20)
            p.lamp(16.5, -3, 7, (1, .15, .2), .55 + .15 * math.sin(f.t * 4))
        f.bloom(.6, 170)
        clock(f)
        f.big(i, 'IT LEADS IN', 175, 140, RED, delay=1.1)


def s_cheat(f, i0):
    """An exam hall: how many innocent students out of a hundred confess."""
    i = f.i
    level = f.track([(N('ch1'), (0,)), ((N('ch2'), 1.0), (6,)), ((N('ch3'), .9), (18,)), ((N('ch4'), .9), (43,))], .5)[0]
    warm = f.k(N('ch3'), 0, .6)
    f.view(0, 0, 54 + 1.2 * f.since(i0) / 3, 560)
    f.sky([(-12, '#120e0c'), (0, mix_hex('#33404a', '#5a3a22', warm)), (12, '#120e0c')])
    r = np.random.default_rng(11)
    order = r.permutation(100)
    with f.world() as p:
        p.lamp(0, 5, 17, (1, .8, .5), .15 + .2 * warm)
        for n in range(100):
            row, c = n // 20, n % 20
            s_ = 1 - .085 * row
            x, y = (c - 9.5) * 1.62 * s_, -5.4 + row * 2.15
            on = cl(level - int(np.where(order == n)[0][0]))
            p.box(x - .62 * s_, y, x + .62 * s_, y + .16, mix_hex('#8a6a44', '#e0263c', on))
            for q in (-.5, .5):
                p.line([(x + q * s_, y), (x + q * s_, y - .75 * s_)], '#3a2a1a', .06)
            figure(p, x, y - .1 + .06 * math.sin(f.t * 2 + n), 1.55 * s_, top=mix_hex('#4f7f96', '#e0263c', on), legs='#22242c', hair=('#1a1412', '#5a3a20', '#8a6a3a')[n % 3], lean=10 * on, long_hair=n % 3 == 0, arms=((-50, -10), (-60, -20)))
            p.poly([(x - .2, y + .17), (x + .25, y + .17), (x + .3, y + .24), (x - .15, y + .24)], '#f8f4e8')
    f.bloom(.5, 180)
    f.big(N('ch1'), 'ALL OF THESE ARE INNOCENT', 160, 100, WHITE, delay=.9)
    f.big(N('ch2'), '6 OF 100', 170, 160, WHITE, 'NO TRICKS', delay=.9)
    f.big(N('ch3'), '18 OF 100', 170, 160, GOLD, 'SYMPATHY + EXCUSES', delay=.8)
    f.big(N('ch4'), '43 OF 100', 170, 175, RED, '+ A QUICK DEAL', delay=.8)
    f.big(N('ch5'), 'JUST KINDNESS', 170, 140, WHITE)


# --- the floor ---------------------------------------------------------------------------------
def shaft(f, sink, cam_y, z, light=1., low=.6):
    """The room hangs in a shaft and sinks: `sink` feet below the opening with tomorrow in it."""
    f.view(0, cam_y, z, 560)
    f.sky([(-400, '#030608'), (-60, '#071013'), (0, '#122427'), (30, '#0c1a1c')])
    with f.world() as p:
        half = 9.5
        for s in (-1, 1):
            p.box(s * half if s > 0 else -60, -420, 60 if s > 0 else -half, 0, '#0d181a')
            p.line([(s * half, 0), (s * half, -420)], '#3a5054', .3)
        for k in range(1, 17):                                     # marks: one for every hour
            y = -k * 22
            if abs(y - cam_y) * z < 900:
                for s in (-1, 1):
                    p.line([(s * half, y), (s * (half - 1.6), y)], '#c9a65a', .22)
        for y in np.arange(-400, 0, 5.5):
            if abs(y - cam_y) * z < 700:
                p.line([(-half - 3.5, y), (-half - .3, y)], '#1f3337', .2)
                p.line([(half + .3, y), (half + 3.5, y)], '#1f3337', .2)
        # the opening: daylight, a street, home
        p.box(-half, 0, half, 16, p.shade(0, 16, 0, 0, [(0, '#8fd0ee'), (1, '#ffe9b0')]))
        p.disc(4.6, 11.2, 1.7, '#fff6d0')
        p.lamp(0, 4, 26, (1, .9, .6), .5)
        p.poly([(-7.5, 0), (-2.2, 0), (-2.2, 4), (-4.85, 6.4), (-7.5, 4)], '#c86a4a')
        p.box(-5.6, 0, -4.2, 2.6, '#5a2f20')
        p.disc(1.8, 3.8, 2.0, '#5fa05a')
        p.box(1.6, 0, 2.0, 2.4, '#6a4630')
        p.box(-60, 0, -half, 22, '#0d181a')
        p.box(half, 0, 60, 22, '#0d181a')
        for x in (-6.4, 6.4):                                       # chains
            p.line([(x, 14), (x, -sink + 8)], '#7a858c', .22, dash=[.5, .32])
        y = -sink
        hw = 5.2
        p.box(-hw - 1.3, y - 1.3, hw + 1.3, y, '#66736f')
        p.box(-hw - 1.3, y + 9, hw + 1.3, y + 10.2, '#66736f')
        p.box(-hw - 1.3, y, -hw, y + 9, '#59655f')
        p.box(hw, y, hw + 1.3, y + 9, '#59655f')
        p.box(-hw, y, hw, y + 9, mix_hex('#121a18', '#3a4a44', light))
    with f.world() as p:
        p.c.translate(0, -sink)
        R.chair(p, -2.7, 1)
        R.you(p, -2.7, low=low + .03 * math.sin(f.t * 1.5))
        R.chair(p, 2.7, -1)
        figure(p, 2.7, -.1, 5.9, top=R.OLD, legs='#1c1a26', hair='#16121c', face=-1, sit=True, arms=((-46, -2 + 8 * math.sin(f.t * 5)), (-58, -10)))
        R.table(p, 0, 3.2)
        p.poly([(-.9, 2.63), (.5, 2.63), (.65, 2.74), (-.75, 2.74)], '#fffdf2')
        R.lampshade(p, 0, light, 2 * math.sin(f.t * 1.1))


def looking_up(f, size, words=()):
    """The shaft seen from the chair: far above, a small bright square with tomorrow in it."""
    f.view(0, 0, 100, 440)
    f.sky([(-9, '#030608'), (9, '#030608')])
    with f.world() as p:
        n = 16
        for k in range(n):                                          # rings of the shaft, sliding up and away
            u = ((n - k) - (f.t * .9) % 1) / n
            q = size + (13 - size) * u ** 2.1
            tone = mix_hex('#0a1214', '#2c4246', cl(.25 + .75 * (1 - u)))
            p.box(-q, -q * .72, q, q * .72, tone if k % 2 else mix_hex('#081012', '#22363a', cl(.25 + .75 * (1 - u))), edge='#0a1012', ew=.02 + .05 * u)
            for s_ in (-1, 1):
                p.disc(s_ * q * .82, q * .55, .035 + .1 * u, '#c9a65a', .8)
        p.lamp(0, 0, size * 3.4, (1, .92, .65), .65)
        with p.clip([(-size, -size * .72), (size, -size * .72), (size, size * .72), (-size, size * .72)]):
            p.box(-size, -size, size, size, p.shade(0, size * .7, 0, -size * .7, [(0, '#8fd0ee'), (1, '#ffe9b0')]))
            with p.at(0, -size * .72, 0, size / 6.):
                p.disc(3.6, 6.4, .9, '#fff6d0')
                p.poly([(-4.6, 0), (-.8, 0), (-.8, 2.6), (-2.7, 4.4), (-4.6, 2.6)], '#c86a4a')
                p.box(-3.2, 0, -2.2, 1.8, '#5a2f20')
                p.disc(2.2, 2.6, 1.4, '#5fa05a')
                p.box(2.0, 0, 2.4, 1.6, '#6a4630')
        for x in (-1.6, 1.6):                                        # you and the lamp cable from behind
            p.line([(x * 2.2, -7), (x * size * .5, -size * .72)], '#5a666c', .05, .8)
        p.disc(-3.4, -5.6, 1.5, '#3a2418', squash=1.1)
        p.poly(curve([(-6.4, -9), (-6.0, -7.2), (-4.4, -6.5), (-2.4, -6.5), (-.8, -7.2), (-.4, -9)], 8), R.YOU)
    f.bloom(.7, 175)
    for n, (word, k) in enumerate(words):
        f.label(word, (-4.8, 0, 4.8)[n], (.2, 2.6, .2)[n], 84, (.75, .88, .95), k)


def s_time(f, i0):
    i = f.i
    hours = [(N('time1'), 5), (N('time4'), 5), (N('time5'), 8), (N('time8'), 8.6), (N('time12'), 9.3)]
    sink = 22 * float(np.interp(f.t, [f.q[k][0] for k, _ in hours], [v for _, v in hours]))
    if i == N('time1'):
        k = f.k(i, .2, 1.6)
        shaft(f, sink, -sink + mix(4.4, 1.5, k), mix(66, 34, k))
        f.bloom(.6, 172)
        clock(f)
        f.big(i, 'THE FLOOR: TIME', 170, 120, GOLD, delay=.5)
    elif i <= N('time4'):                                         # two ribbons of hours
        f.view(8, 0, 88, 522)
        f.sky([(-9, '#050a0c'), (0, '#13262a'), (9, '#050a0c')])
        a, b = f.k(N('time2'), .3, .7), f.track([(N('time3'), (0,)), ((N('time3'), .3), (9,)), ((N('time4'), .1), (16.3,))], 1.3)[0]
        with f.world() as p:
            for h in range(0, 18):
                p.line([(h - .15, -4.4), (h - .15, 3.9)], '#3a5054', .035 if h % 4 else .08, .9)
            p.box(-.15, 1.2, -.15 + 2.0 * a, 3.0, p.shade(0, 3, 0, 1.2, [(0, '#8fe0b0'), (1, '#3f8a62')]), r=.15)
            for h in np.arange(0, b, .5):
                w = min(.5, b - h)
                p.box(-.15 + h, -3.0, -.15 + h + w + .02, -1.2, mix_hex('#e8a03a', '#e0263c', cl(h / 14)))
            for h in range(0, 17, 1):
                if h < b:
                    R.cog(p, h + .35, -3.75, .42, f.t * 60 * (1 if h % 2 else -1), '#8a7440', 10)
            x = -.15 + b
            p.lamp(x, -2.1, 2.5, (1, .35, .3), .6 * (b > 0))
            figure(p, x + .5, -3.0, 1.9, top=R.YOU, sit=False, lean=14, step=.3 * math.sin(f.t * 5))
        f.bloom(.6, 175)
        for h in range(0, 17, 2):
            f.label(str(h), h - .15, 3.95, 44, (.75, .85, .88), 1)
        f.label('ORDINARY', 2.3, 1.85, 62, (.6, 1, .75), a, align='l')
        f.label('HOURS IN THE ROOM', 8, 4.75, 46, WHITE, .9)
        f.label('FALSE CONFESSIONS', .1, -.85, 56, (1, .8, .5), f.k(N('time3'), .2, .3), align='l')
        if i == N('time4'):
            f.label('16.3 HOURS', 12.9, -.75, 100, RED, f.k(i, .9, .25))
    elif i == N('time5'):
        shaft(f, sink, -sink + 4.6, 92, .75, .85)
        f.bloom(.6, 172)
        clock(f)
        f.big(i, '8 HOURS', 170, 140, WHITE)
    elif i in (N('time6'), N('time7')):
        size = f.track([(N('time6'), (3.6,)), ((N('time6'), .3), (1.1,)), ((N('time7'), 0), (.45,))], 2.4)[0]
        looking_up(f, size, [(w, f.k(N('time7'), d, .3) if i == N('time7') else 0) for w, d in (('TRIAL', .1), ('PRISON', .8), ('YEARS', 1.5))])
        clock(f)
        f.big(N('time6'), 'TOMORROW', 150, 120, SKY, delay=.4)
    elif i == N('time8'):
        f.t, t = f.t, f.t
        z = [130, 210, 150][min(2, int(f.since(i) / .85))]
        x, y = [(-2.7, 2.2), (0, 6.4), (2.3, 4.6)][min(2, int(f.since(i) / .85))]
        night(f, (x, y, z + 6 * f.since(i)), light=1.15, low=.9, talk=1, paper=1)
        f.big(i, 'RIGHT HERE', 860 if False else 180, 140, RED, delay=2.0)
    elif i in (N('time9'), N('time10'), N('time11')):             # the scales
        f.view(0, 0, 76 + 3 * f.since(N('time9')) / 3, 560)
        f.sky([(-9, '#07060c'), (0, '#2a2238'), (9, '#07060c')])
        tip = f.track([(N('time9'), (0,)), ((N('time9'), .8), (-6,)), ((N('time10'), .3), (15,)), ((N('time11'), .5), (19,))], .8)[0] + 1.2 * math.sin(f.t * 2.2)
        with f.world() as p:
            p.lamp(0, 2, 12, (1, .82, .5), .32)
            p.poly([(-1.8, -5.4), (1.8, -5.4), (.5, -4.4), (.28, 3.4), (-.28, 3.4), (-.5, -4.4)], p.shade(-1, 0, 1, 0, [(0, '#7a5c24'), (.5, '#f0cf7a'), (1, '#7a5c24')]))
            a = math.radians(tip)
            ends = [(-6 * math.cos(a), 3.4 + 6 * math.sin(a)), (6 * math.cos(a), 3.4 - 6 * math.sin(a))]
            p.line(ends, '#e0bc62', .30)
            p.disc(0, 3.4, .45, '#f0cf7a', edge='#7a5c24', ew=.08)
            for n, (x, y) in enumerate(ends):
                for q in (-1.9, 1.9):
                    p.line([(x, y), (x + q, y - 3.6)], '#c8a858', .06)
                p.poly(curve([(x - 2.4, y - 3.6), (x + 2.4, y - 3.6), (x + 1.4, y - 4.4), (x - 1.4, y - 4.4)], 8), '#d8b25a', edge='#6a5020', ew=.07)
                if n == 0:                                          # far away: small and pale
                    for k in range(4):
                        p.box(x - 1.3 + k * .7, y - 3.55, x - .75 + k * .7, y - 2.7, '#8fa3b0', .8, edge='#4a5864', ew=.04)
                        for b in np.arange(.12, .5, .13):
                            p.line([(x - 1.3 + k * .7 + b, y - 3.5), (x - 1.3 + k * .7 + b, y - 2.75)], '#3a4854', .03)
                else:
                    R.chair(p, 99) if False else None
                    p.box(x - 1.6, y - 3.5, x + 1.6, y - 3.1, '#8a8f98')
                    p.poly([(x - 1.0, y - 3.08), (x + 1.0, y - 3.08), (x + 1.15, y - 2.5), (x - .85, y - 2.5)], '#fffdf2', edge='#c8c0a8', ew=.03)
                    p.line([(x + .2, y - 2.55), (x + 1.7, y - 1.1)], '#1c2430', .16)
                    p.lamp(x, y - 2.4, 3.6, (1, .3, .3), .45 * f.k(N('time10'), 0, .4))
        f.bloom(.6, 175)
        f.label('YEARS, SOMEDAY', *[v - d for v, d in zip(ends[0], (0, 5.6))], 54, (.7, .85, .95), 1)
        f.label('PEACE, NOW', *[v - d for v, d in zip(ends[1], (0, 5.6))], 54, (1, .7, .6), f.k(N('time10'), 0, .3))
        f.big(N('time10'), 'SIGN, AND IT ENDS', 160, 120, RED, delay=.2)
        f.big(N('time11'), '"THEY\'LL SEE"', 160, 125, GOLD, delay=.2)
    else:                                                          # the armour again, on the floor, glowing
        f.view(-1.2, 2.4, 128 + 5 * f.since(i), 600)
        R.scene(f, 4.6, 600, .8, low=1.0, paper=1)
        with f.world() as p:
            k = .6 + .4 * math.sin(f.t * 4)
            p.lamp(-2.6, 3.4, 3.4, (1, .86, .4), .5 * k)
            with p.at(-2.45, -.95, -14, .92):
                for n in (1, 0, 3, 4):
                    plate(p, n, .55 + .4 * k)
        f.bloom(.8, 165)
        clock(f)
        f.big(i, '"I\'M INNOCENT"', 170, 130, GOLD, delay=.3)


# --- three kinds ---------------------------------------------------------------------------------
def s_kinds(f, i0):
    """Three glass booths."""
    i = f.i
    on = {N('kind1'): -1, N('kind2'): 0, N('kind3'): 1, N('kind4'): 2}[i]
    cam = f.track([(N('kind1'), (0, 3.6, 56)), (N('kind2'), (-10, 3.8, 88)), (N('kind3'), (0, 3.8, 88)), (N('kind4'), (10, 3.8, 84))], .9)
    f.view(*cam, 570)
    f.sky([(-6, '#0a0812'), (3, '#241c38'), (14, '#0a0812')])
    with f.world() as p:
        p.box(-60, -20, 60, 0, p.shade(0, 0, 0, -7, [(0, '#3a3050'), (1, '#0a0812')]))
        for n, x in enumerate((-10, 0, 10)):
            k = 1 if on in (-1, n) else .25
            p.box(x - 3.6, 0, x + 3.6, 8.2, '#141020', edge='#6a5a9a', ew=.16)
            p.lamp(x, 6.8, 5.5, ((1, .85, .5), (.6, .85, 1), (1, .3, .4))[n], .6 * k)
            p.disc(x, 0, 3.0, '#000000', .35, squash=.09)
            if n == 0:
                figure(p, x + 1.6 * math.sin(f.t * .9), 0, 5.5, top='#c8963a', legs='#3a3020', hair='#6a4a28', step=.5 * math.sin(f.t * 5), arms=((40 + 10 * math.sin(f.t * 5), 70), (-95, -95)), face=1 if math.cos(f.t * .9) > 0 else -1)
            elif n == 1:
                R.chair(p, x - .8, 1)
                figure(p, x - .8, -.1, 5.4, top=R.YOU, legs='#33384a', hair='#3a2418', sit=True, lean=16, arms=((-30, -30 + 14 * math.sin(f.t * 9)), (110, 30)))
                R.table(p, x + 1.7, 2.6)
                p.poly([(x + .8, 2.63), (x + 2.2, 2.63), (x + 2.35, 2.75), (x + .95, 2.75)], '#fffdf2')
            else:
                figure(p, x - 1.2, 0, 5.4, top='#b06a8a', legs='#33283a', hair='#2a1a16', long_hair=True, arms=((-50, 40), (-95, -95)), lean=5)
                p.box(x + .9, .5, x + 2.9, 6.7, '#5a6a8a', edge='#c8b06a', ew=.14, r=.2)
                figure(p, x + 1.9, .7, 5.0, top='#1c1620', legs='#120e16', hair='#0a080c', face=-1, long_hair=True, a=.95)
                p.disc(x + 1.82, 5.25, .07, '#ff3b52')
            p.box(x - 3.6, 0, x + 3.6, 8.2, '#a8c8ff', .05)
            p.line([(x - 3.0, 1.0), (x - 1.8, 7.4)], '#ffffff', .10, .18)
    f.bloom(.6, 172)
    for n, (x, word) in enumerate(((-10, 'VOLUNTEERS'), (0, 'MAKE IT STOP'), (10, 'BELIEVES IT'))):
        f.label(str(n + 1), x, 8.7, 96, GOLD, 1 if on in (-1, n) else .35)
        f.label(word, x, .45 if False else 7.0, 50, WHITE, 1 if on == n else .0)
    f.big(N('kind1'), 'THREE KINDS', 150, 110, WHITE)


@functools.lru_cache(None)
def london():
    def paint(p):
        r = np.random.default_rng(3)
        x = -34.
        while x < 34:
            w, h = 1.6 + 1.8 * r.random(), 2.6 + 3.4 * r.random()
            p.box(x, 0, x + w, h, '#140a08')
            p.poly([(x - .2, h), (x + w + .2, h), (x + w / 2, h + 1.0 + 1.1 * r.random())], '#140a08')
            for _ in range(4):
                a, b = x + .25 + (w - .7) * r.random(), .5 + (h - 1.2) * r.random()
                p.box(a, b, a + .32, b + .45, '#ff9a3a', .9)
            x += w + .05
        p.poly([(-7, 0), (-7, 7), (-6, 12.5), (-5, 7), (-5, 0)], '#140a08')
        p.box(5, 0, 13, 8, '#140a08')
        p.box(8, 8, 10, 13.5, '#140a08')
        for x in (17, -19, 25):
            p.poly([(x - .7, 0), (x - .7, 7), (x, 10.5), (x + .7, 7), (x + .7, 0)], '#140a08')
    return Art(-34, 0, 34, 14, 26, paint)


def s_fire(f, i0):
    i = f.i
    ship = f.k(N('fire4'), 0, .5)
    cam = f.track([(N('fire1'), (0, 4.2, 40)), (N('fire2'), (-9, 1.4, 96)), (N('fire3'), (-9, 2.4, 70)), (N('fire4'), (9, 1.2, 46)), (N('fire5'), (4, 2.6, 40))], 1.0)
    f.view(*cam, 590)
    f.sky([(-6, '#2a0c0a'), (2, '#ff7a2a'), (7, '#a02a1a'), (15, '#2a0f18'), (30, '#0c0610')], .2)
    f.puffs(-4, 8, 40, 15, 40, 3.6, '#2a1614', .5, rate=.10, drift=6, seed=4)
    for k in range(7):
        f.fire(-20 + k * 7, 2.5, 16, 6 + 2 * math.sin(k), 6, 1.3, seed=k + 2)
    f.art(london(), 0, 0)
    for k in range(5):
        f.fire(-16 + k * 8.4, .6, 9, 3.4, 4, .7, .9, seed=k + 20)
    with f.world() as p:
        p.box(-60, -20, 60, 0, p.shade(0, 0, 0, -9, [(0, '#8a3a1c'), (.3, '#3a1614'), (1, '#0c0608')]))
        for k in range(26):
            y = -.3 - (k * .37) % 6
            x = -26 + (k * 7.3) % 52 + math.sin(f.t + k)
            p.line([(x, y), (x + 2.4, y)], '#ffb060', .07, .5)
        p.box(-15, -1.2, -3.4, -.4, '#3a2418')                         # a quay
        for x in (-14, -11, -8, -5):
            p.line([(x, -.6), (x, -4)], '#24160f', .35)
        a = 1 - ship
        figure(p, -9, -.4, 3.0, top='#7a6a9a', legs='#2a2030', hair='#6a3f20', coat=True, a=1, arms=((-30 + 40 * f.k(N('fire2'), .6, .3), 60), (-95, -95)) if i <= N('fire2') else ((-90, -90), (-95, -95)))
        if i >= N('fire2'):
            for n in range(5):
                figure(p, -13.6 + n * .95 if n < 3 else -5.9 + (n - 3) * 1.0, -.4, 2.8, top=('#4a3a2a', '#5a2a24', '#2f3a3a')[n % 3], legs='#1a1210', hat='#1a1210', face=1 if n < 3 else -1,
                       arms=((-10 + 12 * math.sin(f.t * 7 + n), 20), (-90, -90)))
        if i == N('fire3'):                                            # a stopped pocket watch
            k = f.k(i, .4, .3)
            p.disc(-9, 5.0, 1.75, '#e0bc62', k, edge='#6a4a18', ew=.14)
            p.disc(-9, 5.0, 1.42, '#f8f0da', k)
            for t in range(12):
                c_, s_ = math.cos(t * math.pi / 6), math.sin(t * math.pi / 6)
                p.line([(-9 + 1.15 * c_, 5 + 1.15 * s_), (-9 + 1.32 * c_, 5 + 1.32 * s_)], '#2a1c10', .07, k)
            t = -min(f.since(i), 1.5) * 4
            p.line([(-9, 5), (-9 + 1.05 * math.cos(t), 5 + 1.05 * math.sin(t))], '#2a1c10', .09, k)
            p.line([(-9, 5), (-9 + .7 * math.cos(1.1), 5 + .7 * math.sin(1.1))], '#2a1c10', .13, k)
        if ship > 0:                                                   # the ship, arriving late
            x = mix(24, 9.5, f.k(N('fire4'), 0, 4.5)) + .1 * math.sin(f.t)
            with p.at(x, -.55 + .1 * math.sin(f.t * 1.7), 1.4 * math.sin(f.t * 1.2)):
                p.poly(curve([(-5, 1.4), (-4.2, -.5), (3.6, -.6), (5.2, 2.0), (3.4, 1.2), (-3, 1.0)], 8), '#3a2214', edge='#1a0e08', ew=.1)
                for mx, mh in ((-2.4, 6.4), (.6, 7.4), (3.2, 5.6)):
                    p.line([(mx, 1), (mx, mh)], '#2a180e', .16)
                    for q in range(2):
                        y = mh - .8 - q * 2.4
                        w = 1.05 + .28 * q
                        side = [(mx + w - .24 * math.sin(math.pi * u), y - 2.0 * u) for u in np.linspace(0, 1, 9)]
                        belly = [(mx - w - .34 * math.sin(math.pi * u), y - 2.0 * u) for u in np.linspace(1, 0, 9)]
                        p.poly(side + belly, p.shade(mx - w, 0, mx + w, 0, [(0, '#d8b888'), (.6, '#a07a50'), (1, '#6a4a30')]), edge='#3a2616', ew=.05)
                        p.line([(mx - w - .15, y + .06), (mx + w + .15, y + .06)], '#2a180e', .11)
                    p.line([(mx, mh), (mx - 1.9, 1.0)], '#2a180e', .04)
                p.line([(4.6, 1.8), (7.0, 3.2)], '#2a180e', .14)
                p.line([(3.2, 5.6), (7.0, 3.2)], '#2a180e', .04)
                figure(p, -1.0, 1.0, 1.5, top='#7a6a9a', hair='#6a3f20', legs='#2a2030')
    f.bloom(.8, 160)
    f.big(N('fire1'), 'LONDON, 1666', 170, 130, WHITE)
    if i == N('fire2'):
        bubble(f, -8.0, 3.4, 'IT WAS ME.', f.k(i, 1.1, .2), size=76, tail=(-.6, -1))
    f.big(N('fire3'), 'HANGED', 170, 150, RED, delay=1.5)
    f.big(N('fire5'), 'TWO DAYS TOO LATE', 170, 130, GOLD, delay=0)


def s_believe(f, i0):
    """The mirror: the stranger in it."""
    i = f.i
    u = f.k(N('kind7'), .2, 1.6)
    f.view(mix(0, 1.4, f.k(N('kind6'), 0, 1.4)), 4.2, f.track([(N('kind5'), (92,)), (N('kind6'), (116,)), (N('kind7'), (150,))], 1.2)[0], 560)
    f.sky([(-6, '#08060c'), (4, '#2a1c2c'), (14, '#08060c')])
    with f.world() as p:
        p.box(-60, -20, 60, 0, p.shade(0, 0, 0, -5, [(0, '#3a2838'), (1, '#08060c')]))
        p.lamp(-1.5, 6, 7, (1, .8, .5), .35)
        p.box(.7, .2, 5.1, 8.4, '#c8a050', edge='#5a4018', ew=.12, r=.25)
        p.box(1.0, .5, 4.8, 8.1, p.shade(1, 8, 5, 0, [(0, '#7a92b0'), (1, '#2a3448')]))
        figure(p, -1.6, 0, 5.8, top=R.YOU, legs='#33384a', hair='#3a2418', arms=((-30, 55 + 4 * math.sin(f.t * 2)), (-95, -95)), lean=3)
        with p.clip([(1.0, .5), (4.8, .5), (4.8, 8.1), (1.0, 8.1)]):
            figure(p, 3.1, .3, 5.8, top=mix_hex(R.YOU, '#3a1016', u), legs=mix_hex('#33384a', '#160a0e', u), hair=mix_hex('#3a2418', '#0a0608', u), skin=mix_hex('#d9b8a6', '#8a5a5a', u), face=-1,
                   arms=((-30 - 60 * u, 55 - 145 * u), (-95, -95)), lean=3 - 6 * u)
            p.lamp(3.1, 4, 5, (1, .1, .15), .55 * u)
            for k in range(6):
                t = k * 1.1 + .3
                p.line([(3.0, 4.6), (3.0 + 2.6 * u * math.cos(t), 4.6 + 3.4 * u * math.sin(t))], '#ffffff', .035, .8 * u)
    f.bloom(.6, 172)
    f.big(N('kind5'), 'THEY BELIEVE IT', 170, 130, RED)
    f.big(N('kind6'), '"DID I?"', 170, 140, WHITE, delay=.6)
    f.big(N('kind7'), '"WHO AM I?"', 170, 140, RED, delay=.8)


# --- the pen ----------------------------------------------------------------------------------------
def s_pen(f, i0):
    i = f.i
    if i in (N('pen1'), N('pen2'), N('pen10')):
        cam = f.track([(N('pen1'), (0, 4.4, 74)), (N('pen2'), (-.5, 3.3, 170)), (N('pen10'), (0, 4.4, 88))], .9)
        night(f, cam, low=1.1 if i != N('pen10') else 1.35, paper=1, talk=.3, light=1 if i != N('pen10') else 1 - .75 * f.k(i, 1.0, .1))
        f.big(N('pen1'), 'SIXTEEN HOURS', 170, 130, RED, delay=.8)
        f.big(N('pen2'), 'WHAT HAPPENED?', 170, 125, WHITE, delay=.6)
        f.big(N('pen10'), 'SIGNED', 190, 190, RED, delay=.35)
        return
    if i in (N('pen6'), N('pen7')):                                    # forty statements
        k = f.k(N('pen7'), .2, 1.2)
        f.view(0, 0, 58 + 2 * f.since(N('pen6')) / 3, 560)
        f.sky([(-10, '#0c0e14'), (0, '#2a3040'), (10, '#0c0e14')])
        with f.world() as p:
            p.lamp(0, 0, 16, (1, .9, .7), .25)
            for n in range(40):
                x, y = (n % 10 - 4.5) * 2.65, 4.2 - (n // 10) * 2.85
                r = np.random.default_rng(n)
                good = n in (17, 33)
                u = cl(k * 1.6 - .5 * r.random())
                with p.at(x, y, r.normal() * 2.5 + .6 * math.sin(f.t + n), eo(cl(f.since(N('pen6')) * 2.2 - n * .03))):
                    p.box(-.95, -1.2, .95, 1.2, mix_hex('#f4efe0', '#ffc9c0', 0 if good else u), edge='#8a8470', ew=.04)
                    for q in np.arange(-.75, .95, .24):
                        p.line([(-.7, q), (.35 + .3 * r.random(), q)], '#6a6a78' if good or u < .5 else '#c01f33', .06)
                    if not good and u > .5:
                        p.box(-.72, .1, .5, .36, '#ff3b52', .35)
        f.bloom(.4, 200)
        f.big(N('pen6'), '40 CONFESSIONS', 130, 100, WHITE)
        f.big(N('pen7'), '38 KNEW TOO MUCH', 130, 105, RED, delay=.9)
        return
    # the statement under a leaking ceiling of facts
    leak = f.k(N('pen3'), .2, .8)
    cam = f.track([(N('pen3'), (0, .3, 70)), (N('pen4'), (-3.4, .3, 84)), (N('pen5'), (3.4, .3, 82)), (N('pen8'), (0, .3, 71)), (N('pen9'), (0, -2.6, 150))], .9)
    f.view(*cam, 505)
    f.sky([(-9, '#0a1012'), (0, '#22343a'), (9, '#0a1012')])
    facts = [(-6.6, 'PHOTO'), (-2.2, 'KNIFE'), (2.4, 'STREET'), (6.6, 'BLUE CAR')]
    with f.world() as p:
        p.box(-20, 5.6, 20, 12, '#59655f')
        p.box(-20, 5.3, 20, 5.7, '#39423f')
        for n, (x, _) in enumerate(facts):                              # pipes with drops of fact
            p.box(x - .55, 3.9, x + .55, 5.6, p.shade(x - .55, 0, x + .55, 0, [(0, '#6a4a24'), (.5, '#e0a850'), (1, '#6a4a24')]))
            p.box(x - .8, 3.6, x + .8, 4.05, '#c08a3a', edge='#4a3010', ew=.06)
            for d in range(4):
                u = (f.t * .55 + d / 4 + n * .13) % 1
                y = mix(3.5, -1.9, u * u)
                q = leak * (1 if u < .96 else 0)
                p.disc(mix(x, x * .32, u * u), y, .20, '#ff5a6a', q, squash=1.4)
                p.lamp(mix(x, x * .32, u * u), y, .8, (1, .3, .35), .35 * q)
        full = f.track([(N('pen3'), (0,)), ((N('pen3'), .6), (2,)), (N('pen4'), (4,)), (N('pen5'), (6,)), ((N('pen8'), 0), (8,)), (N('pen9'), (10,))], 1.2)[0]
        p.box(-4.6, -4.75, 4.6, -1.7, '#fbf7ea', edge='#8a8470', ew=.08)
        p.box(-4.6, -2.35, 4.6, -1.7, '#3a3f4a')
        for n in range(10):
            w = cl(full - n)
            p.line([(-4.1 + 4.3 * (n % 2), -2.72 - (n // 2) * .42), (-4.1 + 4.3 * (n % 2) + 3.8 * w * (.8 + .2 * math.sin(n * 3)), -2.72 - (n // 2) * .42)], '#c01f33' if n % 3 != 2 else '#4a4a5a', .13, 1 if w > 0 else 0)
        if i == N('pen4'):
            k = f.k(i, .1, .3)
            with p.at(-5.4, .2, -7 + 2 * math.sin(f.t * 2), eo(k)):
                p.box(-1.9, -1.5, 1.9, 1.6, '#fbf7ea', edge='#8a8470', ew=.05)
                p.box(-1.6, -.9, 1.6, 1.35, '#4a5a6a')
                p.box(-1.6, -.9, 1.6, -.2, '#2a343e')
                p.box(-1.0, -.4, -.2, .9, '#7a5a40')
                p.box(.2, -.4, 1.2, .5, '#8a4a3a')
                p.disc(1.0, .95, .2, '#fff0b8')
        if i == N('pen5'):
            k = f.k(i, 1.3, .3)
            x = 4.8 + .2 * math.sin(f.t * 2)
            p.box(x - 2.4, -.4, x + 2.4, .55, '#2f7fe0', k, edge='#123a70', ew=.07, r=.3)
            p.poly([(x - 1.5, .5), (x + 1.3, .5), (x + .8, 1.4), (x - .9, 1.4)], '#2f7fe0', k, edge='#123a70', ew=.07)
            p.poly([(x - 1.15, .6), (x - .1, .6), (x - .1, 1.25), (x - .75, 1.25)], '#cfe6ff', k)
            p.poly([(x + .1, .6), (x + .98, .6), (x + .65, 1.25), (x + .1, 1.25)], '#cfe6ff', k)
            for q in (-1.4, 1.4):
                p.disc(x + q, -.4, .5, '#14161c', k, edge='#8a92a0', ew=.12)
    f.bloom(.6, 178)
    f.label('STATEMENT', 0, -2.2, .42 * f.z, WHITE, 1)
    if i in (N('pen3'), N('pen8')):
        for x, word in facts:
            f.label(word, x, 2.75, 44, (1, .75, .7), leak)
    f.big(N('pen3'), 'THE ROOM TELLS YOU', 98, 84, GOLD, delay=.3)
    if i == N('pen5'):
        bubble(f, 1.6, 3.9, '"THE BLUE CAR?"', f.k(i, 1.4, .25), size=70, tail=(-2, -1))
    f.big(N('pen8'), 'LEAKED IN', 100, 92, RED, delay=.7)
    f.big(N('pen9'), 'PERFECT', 170, 150, WHITE)


# --- after ---------------------------------------------------------------------------------------------
@functools.lru_cache(None)
def court():
    def paint(p):
        p.box(-20, 0, 20, 14, p.shade(0, 14, 0, 0, [(0, '#3a2618'), (1, '#6a4a2e')]))
        for x in np.arange(-19, 20, 3.2):
            p.box(x, .4, x + 2.8, 12.6, '#5a3c24', edge='#2f1e12', ew=.1)
            p.box(x + .4, 5.4, x + 2.4, 12.0, '#6b4a2e', edge='#3a2616', ew=.07)
        p.box(-20, 12.8, 20, 14, '#2f1e12')
    return Art(-20, 0, 20, 14, 38, paint, grain=.06)


def s_jury(f, i0):
    i = f.i
    if i <= N('jury2'):
        f.view(mix(-3, 0, f.k(i0, 0, 2.6)), 3.8, 70 if i == N('jury1') else 100, 570)
        k = f.k(N('jury2'), 0, .25)
        f.sky([(-5, '#2a3a4a'), (2, '#f0b070'), (7, '#7fb0d0'), (14, '#3a6a9a')])
        with f.world() as p:
            p.lamp(6, 4, 14, (1, .85, .5), .5)
            p.box(-60, -20, 60, 0, '#3a4048')
            p.box(-14, 0, 14, .4, '#59655f')
            figure(p, -2.2 + .1 * math.sin(f.t * 9), .4, 5.7, top=R.YOU, legs='#33384a', hair='#3a2418', arms=((30 + 14 * math.sin(f.t * 8), 40), (60 + 12 * math.sin(f.t * 7), 50)), lean=8)
            p.box(2.0, .4, 7.4, 9.5, '#7a828c', edge='#2a3038', ew=.15)
            p.box(2.5, .9, 6.9, 9.0, '#59616c', edge='#2a3038', ew=.08)
            p.disc(6.3, 4.6, .24, '#d8c27a')
            p.box(3.4, 5.4, 6.0, 6.9, '#2a3038', edge='#14181e', ew=.08)
            p.poly([(3.1, 4.6), (4.7, 4.75), (4.62, 2.7), (3.05, 2.6)], '#fbf7ea', 1)
            for q in np.arange(2.95, 4.5, .28):
                p.line([(3.3, q), (4.4, q + .08)], '#c01f33', .07)
        f.bloom(.5, 190)
        f.big(N('jury1'), '"I MADE IT UP"', 170, 130, WHITE, delay=.4)
        f.big(N('jury2'), 'TOO LATE', 190, 190, RED, delay=0)
        return
    wall = f.track([(N('jury3'), (0,)), (N('jury4'), (1.0,)), (N('jury5'), (2.6,)), ((N('jury5'), 1.4), (5.0,)), (N('jury6'), (7.4,)), (N('jury7'), (8.4,))], 1.4)[0]
    cam = f.track([(N('jury3'), (0, 5.0, 60)), (N('jury4'), (5.4, 4.6, 80)), (N('jury5'), (4.4, 5.0, 74)), (N('jury6'), (-1.0, 5.0, 74)), (N('jury7'), (1.6, 5.0, 58))], 1.0)
    f.view(*cam, 560)
    f.sky([(-6, '#120a06'), (14, '#120a06')])
    f.art(court())
    with f.world() as p:
        p.box(-40, -20, 40, 0, p.shade(0, 0, 0, -6, [(0, '#5a3c26'), (1, '#120a06')]))
        for x in (-7, 6):
            p.lamp(x, 11, 9, (1, .85, .55), .4)
        p.box(-11.5, 0, -5.0, 3.0, '#6a4326', edge='#2a180c', ew=.14)                 # the dock
        figure(p, -8.2, .8, 5.2, top=R.YOU, legs='#33384a', hair='#3a2418', lean=6, arms=((-60, -20), (-70, -30)))
        p.box(-11.5, 0, -5.0, 2.7, '#7a5030', edge='#2a180c', ew=.12)
        r = np.random.default_rng(5)
        for n in range(12):                                                              # twelve people like you
            x, y = 3.0 + (n % 6) * 1.72, 1.2 + (1 - n // 6) * 1.7
            figure(p, x, y, 3.9, top=('#5a6a8a', '#8a5a4a', '#5f7a58', '#8a7a4a', '#6a4a72', '#3f6a72')[(n * 5) % 6], legs='#22242c', hair=('#1a1412', '#5a3a20', '#8a7a6a')[n % 3], face=-1, long_hair=n % 3 == 1,
                   lean=1.5 * math.sin(f.t * 1.2 + n))
            if n == 5:
                p.box(1.6, 0, 13.6, 3.0, '#6a4326', edge='#2a180c', ew=.14)
        p.box(1.6, 0, 13.6, 2.4, '#7a5030', edge='#2a180c', ew=.12)
        for row in range(int(wall) + 1):                                                 # bricks between the dock and the jury
            u = cl(wall - row)
            for b in range(5):
                x = -3.7 + b * 1.25 + (.6 if row % 2 else 0)
                if u * 5 > b:
                    drop = (1 - cl(u * 5 - b)) * 3
                    p.box(x - .6, row * 1.0 + drop, x + .58, row * 1.0 + .93 + drop, ('#a04a38', '#8a3f30', '#b0563f')[(row + b) % 3], edge='#3a1810', ew=.06)
    f.bloom(.5, 185)
    if i >= N('jury5') and wall > 3:
        for n, word in enumerate(('I', 'WOULD', 'NEVER')):
            f.label(word, -1.0, 6.2 - n * 1.7, 100, WHITE, cl(wall - 3 - n * .5))
    f.big(N('jury3'), '81% CONVICTED', 160, 140, RED, delay=1.6)
    f.big(N('jury4'), 'PEOPLE LIKE US', 160, 120, WHITE, delay=.1)
    f.big(N('jury5'), '"I WOULD NEVER"', 150, 120, GOLD, delay=.1)
    f.big(N('jury6'), 'WALL 4', 150, 150, RED, delay=.5)


def s_age(f, i0):
    i = f.i
    kid = f.k(N('age1'), .2, .4)
    if i == N('age1'):
        hw = mix(7, 4.2, f.k(i, .3, 1.6))
        f.view(-.6, 4.0, 92, 560)
        f.shake(2 * (0 < f.k(i, .3, 1.6) < 1))
        f.art(R.hall(), 0, 4)
        R.shell(f, hw, (8.6 - hw) * 150, .85)
        with f.world() as p:
            R.chair(p, -1.4, 1)
            figure(p, -1.55, .82, 3.7, top='#e08a4a', legs='#3a4a6a', hair='#4a2a18', sit=True, lean=6, arms=((-60, -20), (-70, -30)))
            R.table(p, 1.4, 2.8)
            figure(p, 3.6 * hw / 5, 0, 6.2, top=R.OLD, legs='#1c1a26', hair='#16121c', face=-1, lean=9, arms=((-20 + 8 * math.sin(f.t * 6), 6), (-60, -30)))
            R.lampshade(p, 0, 1, 2 * math.sin(f.t))
        f.bloom(.6, 172)
        f.big(i, 'THE YOUNG', 170, 140, WHITE, delay=.2)
        return
    f.view(8, 0, 74, 610)
    f.sky([(-9, '#06090c'), (0, '#1a2c34'), (9, '#06090c')])
    a, b = f.k(N('age2'), .4, 1.2), f.k(N('age3'), .2, .9)
    with f.world() as p:
        p.lamp(8, 0, 14, (1, .85, .6), .2)
        for n in range(100):
            x, y = (n % 25) * .82 - 1.9, 2.6 - (n // 25) * 2.5
            young, child = n < 49, n < 31
            r = np.random.default_rng(n)
            u = cl(a * 60 - n) if young else 0
            v = cl(b * 40 - n) if child else 0
            tone = mix_hex(mix_hex('#4a5a62', '#e8a03a', u), '#e0263c', v)
            figure(p, x, y, 1.9 * (.86 if child and b > 0 else 1), top=tone, legs='#1c242a', hair=('#1a1412', '#5a3a20', '#7a5a3a')[n % 3], face=1 if n % 2 else -1, long_hair=n % 5 == 0,
                   lean=2 * math.sin(f.t * 1.3 + n))
    f.bloom(.5, 180)
    f.big(N('age2'), '49%', 140, 150, GOLD, '21 OR YOUNGER', delay=.9)
    f.big(N('age3'), '31%', 140, 150, RED, '18 OR YOUNGER', delay=.3)


# --- the way out --------------------------------------------------------------------------------------------
def s_fix(f, i0):
    i = f.i
    if i in (N('fix1'), N('fix2'), N('fix3'), N('fix4'), N('fix8')):
        window = f.k(N('fix2'), .3, .5)
        cam = f.track([(N('fix1'), (0, 4.5, 36)), (N('fix2'), (4.0, 5.2, 96)), (N('fix3'), (1.2, 5.0, 74)), (N('fix4'), (0, 4.6, 54)), (N('fix8'), (0, 4.5, 40))], 1.0)
        f.view(*cam)
        hw = width(f) if i == N('fix8') else mix(4.6, 5.8, window)
        fall = f.k(i, .5, 1.1) if i == N('fix8') else 0
        f.art(R.hall(), 0, 4)
        R.shell(f, hw, (8.6 - hw) * 150 + (f.t * 30 if i == N('fix1') else 0), mix(.8, 1.2, window))
        with f.world() as p:
            if window > 0:
                p.box(1.7, 4.0, 5.0, 7.8, '#141a18', window)
                p.box(1.9, 4.2, 4.8, 7.6, p.shade(0, 7.6, 0, 4.2, [(0, '#1a2a5a'), (.6, '#2a8a7a'), (1, '#8ae0b0')]) if i in (N('fix3'), N('fix4')) else p.shade(0, 7.6, 0, 4.2, [(0, '#8fd0ee'), (1, '#ffe9b0')]), window)
                if i in (N('fix3'), N('fix4')):                     # northern lights over mountains
                    for k in range(5):
                        p.line(curve([(1.9 + k * .7, 5.4), (2.3 + k * .6 + .2 * math.sin(f.t + k), 6.4), (2.0 + k * .7, 7.5)], 8, False), '#7affc0', .22, .35)
                    p.poly([(1.9, 4.2), (2.6, 5.4), (3.2, 4.7), (3.9, 5.7), (4.8, 4.2)], '#e8f0f8')
                p.line([(3.35, 4.2), (3.35, 7.6)], '#2a3432', .10, window)
                p.poly([(1.9, 4.2), (4.8, 4.2), (1.5, 0), (-3.4, 0)], (1, .95, .8), .16 * window)
                p.lamp(3.3, 5.8, 5, (1, .95, .75), .35 * window)
            R.chair(p, -2.7, 1)
            R.you(p, -2.7, low=.8 - .7 * window)
            R.chair(p, 2.7, -1)
            figure(p, 2.7, -.1, 5.9, top=R.OLD, legs='#1c1a26', hair='#16121c', face=-1, sit=True, arms=((-46, 0), (-58, -10)))
            R.table(p, 0, 3.2)
            k = f.k(N('fix3'), .5, .4) if i >= N('fix3') else 0
            if k > 0:                                                # the camera
                p.box(-hw + .1, 7.2, -hw + 1.7, 8.1, '#1c2026', k, edge='#5a626c', ew=.06, r=.1)
                p.poly([(-hw + 1.7, 7.35), (-hw + 2.2, 7.1), (-hw + 2.2, 8.2), (-hw + 1.7, 7.95)], '#2a3038', k)
                p.disc(-hw + .45, 7.65, .14, '#ff3b52', k * (.4 + .6 * (f.t % 1 < .5)))
                p.poly([(-hw + 2.2, 7.6), (3.5, 6.0), (3.5, 0), (-3.6, 0)], '#7ac0ff', .10 * k)
            R.lampshade(p, 0, .8, 2 * math.sin(f.t))
            if fall:                                                 # screws bend, cogs drop
                for n in range(8):
                    r = np.random.default_rng(n)
                    u = cl(fall * 1.5 - .06 * n)
                    R.cog(p, (-1) ** n * (13 + 4 * r.random()), 7 - 26 * u * u + 3 * r.random(), .7 + .8 * r.random(), 400 * u * (-1) ** n)
        if fall:
            f.puffs(0, -1, 26, 7, 34, 1.6, '#a8b0a8', .4 * fall, rate=.4, seed=3)
        f.bloom(.6, 176)
        f.big(N('fix1'), 'HOW DO YOU STOP IT?', 170, 115, WHITE)
        f.big(N('fix2'), 'A WINDOW', 170, 150, GOLD, delay=.4)
        f.big(N('fix3'), 'ALASKA, 1985', 170, 130, SKY, delay=0)
        if i == N('fix3'):
            f.tag('REC', -hw + 2.6, 7.6, RED, f.k(i, .8, .2), 54)
        if i == N('fix4'):
            a = eo(cl(f.since(i, .3) / 1.6))
            f.hud('RECORDED', f'{int(16 * a)}:{int(18 * a):02d}', 'EVERY HOUR', colour=GREEN, live=True)
        f.big(N('fix8'), 'IT FALLS APART', 170, 140, GREEN, delay=1.0)
        return
    # three signs on a road
    n = {N('fix5'): 0, N('fix6'): 1, N('fix7'): 2}[i]
    x = f.track([(N('fix5'), (0,)), (N('fix6'), (20,)), (N('fix7'), (40,))], 1.0)[0]
    f.view(x, 3.8, 74 + 2 * f.since(i), 590)
    f.sky([(-4, '#e8a060'), (3, '#d8b8a0'), (10, '#5a7aa0'), (20, '#2a3a5a')])
    with f.world() as p:
        r = np.random.default_rng(8)
        for k in range(34):                                          # hills and towers far away
            q = -14 + k * 2.1
            p.disc(q * .9 + x * .1 + 1, -1.5, 2.6 + 1.4 * r.random(), '#6a7a94', .8, squash=.9)
        p.box(-60, -20, 100, 0, p.shade(0, 0, 0, -8, [(0, '#5a7a4a'), (1, '#1a2a1c')]))
        p.box(-60, -3.4, 100, -1.2, '#3a3e46')
        for q in np.arange(-40, 90, 3):
            p.box(q, -2.4, q + 1.6, -2.2, '#e8e2d0')
        # Britain: an empty evidence folder, crossed out
        p.line([(0, 0), (0, 2)], '#4a4a52', .4)
        p.box(-4.4, 1.8, 4.4, 8.0, '#2a3a6a', edge='#f0ece0', ew=.22, r=.3)
        p.box(-2.0, 3.0, 2.0, 6.2, '#d8b25a', edge='#6a5020', ew=.08, r=.12)
        p.box(-2.0, 6.0, -.4, 6.6, '#d8b25a', r=.08)
        k = f.k(N('fix5'), .7, .3)
        p.disc(0, 4.7, 2.7, None, k, edge='#ff3b52', ew=.42)
        p.line([(-1.9 * k, 4.7 - 1.9 * k), (1.9 * k, 4.7 + 1.9 * k)], '#ff3b52', .42, k)
        # rest: a bed under a moon
        p.line([(20, 0), (20, 2)], '#4a4a52', .4)
        p.box(15.6, 1.8, 24.4, 8.0, '#1c2450', edge='#f0ece0', ew=.22, r=.3)
        p.disc(22.4, 6.4, .8, '#ffe9b0')
        p.disc(22.75, 6.6, .7, '#1c2450')
        p.box(16.6, 2.9, 23.2, 3.5, '#8a5a3a')
        p.box(16.6, 2.5, 16.9, 4.6, '#8a5a3a')
        p.box(17.0, 3.5, 23.0, 4.1 + .08 * math.sin(f.t * 2), '#5b9bd0', r=.25)
        p.disc(17.7, 4.25, .42, '#d9b8a6')
        # Illinois: a small chair
        p.line([(40, 0), (40, 2)], '#4a4a52', .4)
        p.box(35.6, 1.8, 44.4, 8.0, '#7a2a30', edge='#f0ece0', ew=.22, r=.3)
        with p.at(38.4, 2.4):
            R.chair(p, 0, 1, '#f0ece0')
            figure(p, -.1, .8, 3.2, top='#e08a4a', legs='#3a4a6a', hair='#4a2a18', sit=True)
        k = f.k(N('fix7'), 1.6, .3)
        p.poly([(40.4, 6.9), (43.4, 6.9), (43.4, 4.6), (41.9, 3.2), (40.4, 4.6)], '#8ae0b0', k, edge='#f0ece0', ew=.14)
        p.line([(41.2, 5.0), (41.8, 4.4), (42.8, 5.9)], '#1c4a34', .26, k)
        figure(p, x - 7.2 + .8 * math.sin(f.t * .5), -.9, 4.2, top=R.YOU, legs='#33384a', hair='#3a2418', step=.7 * math.sin(f.t * 6), arms=((-70 + 18 * math.sin(f.t * 6), -60), (-110 - 18 * math.sin(f.t * 6), -110)))
    f.bloom(.4, 205)
    f.big(N('fix5'), 'NO FAKE EVIDENCE', 150, 115, WHITE)
    f.big(N('fix6'), '8 HOURS OF REST', 150, 125, SKY, delay=.2)
    f.big(N('fix7'), 'ILLINOIS, 2021', 150, 125, GOLD, delay=0)


def s_out(f, i0):
    i = f.i
    open_ = f.k(N('out5'), .8, .9)
    said = f.k(N('out8'), .1, .3)
    cam = f.track([(N('out1'), (-2.0, 3.8, 150)), (N('out2'), (0, 5.0, 84)), (N('out3'), (0, 6.0, 118)), (N('out4'), (-1.6, 4.2, 112)), (N('out5'), (0, 4.4, 70)), (N('out6'), (-1.8, 4.0, 140)), (N('out7'), (0, 4.8, 92)), (N('out8'), (0, 4.4, 62))], .9)
    f.view(*cam)
    R.scene(f, 6.5, 300, .5 if i < N('out8') else mix(.5, .2, said), low=.6 - .5 * f.k(N('out4'), 0, 1) - .1 * said, door=open_ if i >= N('out5') and i not in (N('out6'), N('out7')) else (0 if i >= N('out5') else None), talk=.5)
    if i == N('out8') and said > 0:
        with f.world() as p:
            p.lamp(0, 3.6, 16, (1, .95, .75), .55 * said)
    f.bloom(.7, 168)
    if i in (N('out2'), N('out3'), N('out4'), N('out7')):
        neon(f, f.k(N('out2'), .2, 1.4), 1.)
    f.big(N('out1'), 'IF IT IS YOU', 170, 140, WHITE)
    f.big(N('out5'), 'OUTSIDE', 150, 130, GREEN, delay=1.2)
    f.big(N('out6'), 'SILENCE IS NOT ENOUGH', 160, 110, RED, delay=.7)
    if i == N('out7'):
        f.s.text('SAY IT OUT LOUD', W / 2, 900 if False else 130, 110, GOLD, f.k(i, 1.2, .2), fit=1200)
    if i == N('out8'):
        bubble(f, -2.4, 7.4, 'I WANT A LAWYER.', said, size=110, tone='#8affc0', tail=(-1, -1))


def s_end(f, i0):
    i = f.i
    if i <= N('end2'):                                               # a newspaper on a breakfast table
        f.view(0, 0, 92 + 4 * f.since(i0) / 2, 545)
        f.sky([(-7, '#8a6a48'), (7, '#c8a070')])
        with f.world() as p:
            for y in np.arange(-6.5, 7, 1.6):
                p.line([(-12, y), (12, y)], '#7a5a3a', .06, .7)
            p.lamp(-5, 4, 11, (1, .95, .8), .45)
            with p.at(0, 0, -3 + math.sin(f.t * .8)):
                p.box(-5.6, -4.8, 5.6, 4.8, '#f0ead8', edge='#a89c80', ew=.06)
                p.box(-5.1, 3.4, 5.1, 3.5, '#2a2420')
                p.box(-5.1, -4.3, -.4, 1.0, '#8a8272')
                figure(p, -2.8, -4.1, 4.6, top='#5a6a78', legs='#33343c', hair='#2a2018', lean=8)
                for x in (.1, 2.75):
                    for y in np.arange(-4.2, 1.1, .36):
                        p.line([(x, y), (x + 2.35 * (.75 + .25 * math.sin(y * 9 + x)), y)], '#8a8272', .10)
            p.disc(8.3, -2.6, 1.7, '#f8f4ea', edge='#c8bca0', ew=.12)
            p.disc(8.3, -2.6, 1.35, '#4a2a18')
        f.bloom(.3, 225)
        sx, sy = f.px(0, 1.65)
        f.s.text('HE CONFESSED', sx, sy, 158, (.12, .10, .09), 1, outline=0, shadow=False, fit=900)
        k = f.k(N('end2'), .4, .6)
        if k > 0:                                                    # a red pencil: the wrong question
            with f.world() as p:
                p.line([(-5.2 + 10.4 * u, 2.25 + .35 * math.sin(u * 30)) for u in np.linspace(0, k, 60)], '#d01f30', .17)
        return
    if i == N('end3'):
        k = f.k(i, .2, 1.6)
        night(f, (0, 4.5, mix(150, 44, k)), hud=False, low=1, paper=1, stand=True, talk=1)
        a = eo(cl(f.since(i, .2) / 1.6))
        f.hud('THE HOURS BEFORE', f'{int(16 * (1 - a)):d}:{int(59 * (1 - a)):02d}', 'REWIND', colour=GOLD)
        return
    out = f.k(N('end4'), 0, 5.5)
    f.view(0, 4.4, mix(58, 17.5, out))
    light = 1 - .9 * f.k(N('end6'), 1.7, .5)
    R.scene(f, 4.4, 620 + 12 * f.since(i), light, low=.9, who=0 if i == N('end6') else 1, paper=1)
    f.bloom(.7, 168)
    f.big(N('end5'), 'NOT CONCRETE', 170, 130, WHITE)
    f.big(N('end6'), "\"IT COULDN'T BE ME\"", 170, 130, RED, delay=.5)


# --- one night without sleep: 44 rested and 44 tired people, exactly as many windows ------------------------------
BEDS_RED = ([3, 10, 12, 19, 26, 29, 36, 42], [0, 2, 3, 5, 8, 10, 11, 13, 15, 16, 19, 21, 22, 24, 27, 29, 30, 32, 35, 38, 40, 43])


@functools.lru_cache(None)
def dorm():
    def paint(p):
        for s_ in (-1, 1):
            a, b = (1.0, 20.2) if s_ > 0 else (-20.2, -1.0)
            p.box(a, -6.0, b, 5.9, '#6a4a3a', edge='#1c120e', ew=.2)
            for y in np.arange(-5.9, 5.9, .34):
                p.line([(a, y), (b, y)], '#553a2e', .04)
            p.poly([(a - .5, 5.9), (b + .5, 5.9), (b - 1.4, 8.6), (a + 1.4, 8.6)], '#33262a', edge='#140e10', ew=.15)
            p.box(a + 3, 7.6, a + 4.4, 10.0, '#6a4a3a', edge='#1c120e', ew=.1)
    return Art(-21, -6.2, 21, 10.2, 40, paint, grain=.05)


def s_sleep(f, i0):
    i = f.i
    cam = f.track([(N('slp1'), (10.6, 0, 62)), (N('slp2'), (-10.6, 0, 62)), (N('slp3'), (0, .3, 44)), (N('slp4'), (0, .3, 45)), (N('slp5'), (-10.6, 0, 60)), (N('slp6'), (10.6, 0, 60)), (N('slp7'), (0, .3, 42))], 1.0)
    f.view(*cam, 542)
    dawn = f.k(N('slp3'), 0, 1.0)
    f.sky([(-9, mix_hex('#0a0f1e', '#e8a868', dawn)), (6, mix_hex('#141d3a', '#c8b0a8', dawn)), (16, mix_hex('#060a16', '#5a86b0', dawn))], .7 * (1 - dawn))
    with f.world() as p:
        p.box(-60, -30, 60, -6.0, mix_hex('#0a1410', '#3f5a3a', dawn))
        p.disc(0, mix(8.6, 13, dawn), 1.1, '#f4efd8', 1 - dawn)
        p.lamp(0, mix(-5, 5.5, dawn), 16, (1, .8, .45), .5 * dawn)
    f.art(dorm(), tone=(mix(.55, 1, dawn),) * 3)
    reds = (f.k(N('slp5'), .4, 1.0), f.k(N('slp6'), .3, 1.2))
    with f.world() as p:
        for side in (0, 1):
            order = {n: k for k, n in enumerate(BEDS_RED[side])}
            for n in range(44):
                x, y = (n % 11) * 1.7 + (1.4 if side else -19.9) + .1, 3.0 - (n // 11) * 2.75
                on = cl(reds[side] * (len(order) + 1) - order[n]) if n in order else 0
                base = mix_hex('#16244a' if side == 0 else '#e8b04a', '#d8c8a0' if side == 0 else '#c8a878', dawn)
                p.box(x, y, x + 1.5, y + 2.3, mix_hex(base, '#e0263c', on), edge='#241814', ew=.09)
                if dawn < .5 and side == 0:                          # asleep
                    p.box(x + .1, y + .1, x + 1.4, y + .34, '#5a3a28')
                    p.box(x + .42, y + .34, x + 1.38, y + .72 + .05 * math.sin(f.t * 2 + n), ('#5b9bd0', '#7f9a6a', '#a87a9a')[n % 3], r=.12)
                    p.disc(x + .30, y + .56, .17, '#d9b8a6')
                    u = (f.t * .4 + n * .37) % 1
                    p.disc(x + .5 + .2 * u, y + 1.0 + u, .05 + .05 * u, '#cfe0ff', .8 * (1 - u))
                elif dawn < .5:                                       # awake, with coffee
                    p.lamp(x + .75, y + 1.6, 1.2, (1, .9, .5), .35)
                    figure(p, x + .55, y + .04, 1.75, top=('#c86a4a', '#4f7f96', '#7a6a9a')[n % 3], legs='#22242c', hair=('#1a1412', '#5a3a20')[n % 2], sit=True, long_hair=n % 4 == 1,
                           lean=10 * max(0, math.sin(f.t * 1.1 + n * 1.7)), arms=((-30 + 20 * math.sin(f.t * 1.3 + n), 60), (-60, -20)))
                else:
                    figure(p, x + .62, y + .06, 1.95, top=('#5b9bd0', '#7f9a6a', '#a87a9a')[n % 3] if side == 0 else ('#c86a4a', '#4f7f96', '#7a6a9a')[n % 3], legs='#22242c', hair=('#1a1412', '#5a3a20')[n % 2], long_hair=n % 4 == 1,
                           lean=(3 if side == 0 else 13) + 2 * math.sin(f.t + n), arms=((-46, 0), (-70, -30)), face=1)
                    p.poly([(x + 1.0, y + .85), (x + 1.36, y + .92), (x + 1.36, y + 1.42), (x + 1.0, y + 1.35)], '#fffdf2')
    f.bloom(.6, 178)
    f.big(N('slp1'), 'NO SLEEP', 150, 140, GOLD)
    f.big(N('slp2'), '8 HOURS OF SLEEP', 150, 120, SKY, delay=0)
    if i == N('slp3'):
        bubble(f, 0, 7.6, 'YOU PRESSED THE WRONG KEY.', f.k(i, 1.4, .25), size=64, tail=(0, -1))
    f.big(N('slp4'), 'NOT TRUE', 160, 125, WHITE)
    f.big(N('slp5'), '18% SIGNED', 150, 140, SKY, 'RESTED', delay=.5)
    f.big(N('slp6'), '50% SIGNED', 150, 150, RED, 'EXHAUSTED', delay=.4)
    f.big(N('slp7'), 'ONE NIGHT', 165, 125, WHITE)


# --- two doors, one word -------------------------------------------------------------------------------------------
def s_choice(f, i0):
    i = f.i
    flip = f.k(N('al4'), .45, .5)
    z = f.track([(N('al1'), (64,)), (N('al2'), (74,)), (N('al3'), (82,)), (N('al4'), (66,)), (N('al5'), (84,))], 1.0)[0]
    f.view(f.track([(N('al1'), (0,)), (N('al3'), (1.2,)), (N('al4'), (0,))], 1.)[0], 4.3, z, 545)
    f.sky([(-6, '#0d0906'), (4, '#3a2a1e'), (14, '#0d0906')])
    with f.world() as p:
        p.box(-40, 0, 40, 14, p.shade(0, 13, 0, 0, [(0, '#2a1e18'), (.6, '#5a4434'), (1, '#46342a')]))
        for y in np.arange(.9, 14, 1.0):
            p.line([(-40, y), (40, y)], '#33251c', .05)
            for x in np.arange(-40 + (int(y) % 2) * 1.1, 40, 2.2):
                p.line([(x, y - 1), (x, y)], '#33251c', .05)
        p.box(-40, -20, 40, 0, p.shade(0, 0, 0, -6, [(0, '#6a5240'), (1, '#0d0906')]))
        r = np.random.default_rng(3)
        for s_ in (-1, 1):
            x = s_ * 5.6
            tone = mix_hex('#8a3a34' if s_ < 0 else '#4a7a5a', '#5a1420', flip)
            p.lamp(x, 8.4, 6, (1, mix(.85, .15, flip), mix(.55, .2, flip)), .55)
            p.box(x - 2.6, 0, x + 2.6, 7.7, '#2a1c14', edge='#140c08', ew=.12)
            p.box(x - 2.2, 0, x + 2.2, 7.3, '#1a0a0e')
            if flip > .5:                                                # the cage behind both
                p.lamp(x, 3.4, 4.6, (1, .15, .2), .75)
                for q in np.arange(-1.9, 2.0, .54):
                    p.line([(x + q, 0), (x + q, 7.3)], '#a8b2c0', .14)
            w = 4.4 * (1 - .82 * cl(flip * 2 - 1))
            p.box(x - 2.2, 0, x - 2.2 + w, 7.3, tone, edge='#140c08', ew=.08)
            if w > 2:
                for y0, y1 in ((.7, 3.2), (3.8, 6.7)):
                    p.box(x - 1.7, y0, x + 1.7, y1, None, edge='#1c0f0c', ew=.09)
                p.disc(x + 1.75, 3.5, .17, '#e8c860')
            h = max(.04, abs(math.cos(math.pi * flip)))
            with p.at(x, 9.0, 0, 1):
                p.c.scale(1, h)
                p.box(-3.4, -.75, 3.4, .75, '#f0e4c8' if flip < .5 else '#e0263c', edge='#2a1c14', ew=.12, r=.15)
        k = f.k(N('al5'), .3, .6)                                       # the door nobody offers
        if k > 0:
            p.poly([(-1.9, 0), (1.9, 0), (1.9, 6.8), (-1.9, 6.8)], '#8affc0', .07 * k)
            p.line([(-1.9, 0), (-1.9, 6.8 * k), (1.9, 6.8 * k), (1.9, 0)], '#c8ffe0', .09, .9 * k, dash=[.35, .25])
            p.disc(1.4, 3.3, .14, None, k, edge='#c8ffe0', ew=.06)
        x = f.track([(N('al1'), (0,)), ((N('al3'), .9), (3.0,)), ((N('al4'), .9), (1.6,)), (N('al5'), (-3.0,))], .9)[0]
        p.disc(x, -1.4, 1.5, '#000000', .4, squash=.16)
        figure(p, x, -1.5, 5.4, top=R.YOU, legs='#33384a', hair='#3a2418', face=1 if i <= N('al3') or i == N('al5') else -1, step=.5 * math.sin(f.t * 6) * (i == N('al3') and f.since(i) < 1.7), lean=6,
               arms=((-40 + 6 * math.sin(f.t), 20), (-92, -92)))
        if i in (N('al1'), N('al2')):
            figure(p, -9.6, -1.5, 6.0, top='#8a5a34', legs='#1c1a26', hair='#6a5a4a', lean=3, arms=((-8 + 5 * math.sin(f.t * 5), 14), (-95, -95)))
    f.bloom(.6, 172)
    for s_, before in ((-1, 'YOU PLANNED IT'), (1, 'IT JUST HAPPENED')):
        h = abs(math.cos(math.pi * flip))
        if h > .35:
            sx, sy = f.px(s_ * 5.6, 8.72)
            f.s.text(before if flip < .5 else 'GUILTY', sx, sy, (.62 if flip < .5 else 1.0) * f.z, (.14, .09, .07) if flip < .5 else WHITE, cl(f.k(N('al2'), .15 if s_ < 0 else 1.5, .25) + (i > N('al2'))), outline=0 if flip < .5 else .06, shadow=False, fit=6.2 * f.z)
    f.label('NEITHER', 0, 7.2, 76, (.75, 1, .87), f.k(N('al5'), .5, .3))
    f.big(N('al1'), 'THE TRICK QUESTION', 130, 105, GOLD)


# --- a crime that never happened, shown inside a head -----------------------------------------------------------------
def screen(p, f, real, alarm):
    """The invented evening: a street, a shop, a running boy. real 0..1: how much of it there is."""
    p.box(-60, 30, 60, 110, p.shade(0, 100, 0, 36, [(0, mix_hex('#241a26', '#14224a', real)), (1, mix_hex('#1a1218', '#4a3a6a', real))]))
    if real <= 0:
        return
    for n, (x, h) in enumerate(((-46, 34), (-31, 26), (22, 30))):
        p.box(x, 48, x + 14, 48 + h, mix_hex('#1c1420', '#2a2f52', real), real)
        for a in range(3):
            for b in range(int(h / 8)):
                p.box(x + 2 + a * 4, 52 + b * 7, x + 4.4 + a * 4, 56 + b * 7, '#ffd27a', real * (.9 if (a + b + n) % 3 else .15))
    p.box(-16, 48, 19, 74, '#8a4a3a', real, edge='#2a1410', ew=.8)
    p.poly([(-18, 70), (21, 70), (17, 76), (-14, 76)], '#c84a3a', real)
    p.box(-13, 51, 6, 67, '#ffe6a8', real)
    p.poly([(-7, 60), (-3, 66), (-1, 60), (4, 63), (0, 57), (3, 52), (-3, 55), (-8, 52), (-6, 57)], '#0f1530', real)
    p.box(9, 48, 16, 66, '#3a1f1a', real)
    p.box(-60, 30, 60, 48, mix_hex('#15101a', '#2c2f44', real), real)
    p.line([(-60, 42), (60, 42)], '#e8e2d0', .7, .5 * real, dash=[6, 5])
    run = (f.t * 7) % 40
    figure(p, -36 + run, 41.5, 21, top='#5b9bd0', legs='#23263a', hair='#3a2418', step=math.sin(f.t * 9), lean=12, arms=((-10 + 40 * math.sin(f.t * 9), 40), (-150, -100)), a=real)
    if alarm > 0:
        on = math.sin(f.t * 10) > 0
        p.box(14, 40, 31, 45, '#e8ecf4', alarm, r=1.5)
        p.box(18, 45, 27, 49.5, '#2a2f40', alarm, r=1.2)
        for x in (18, 27.5):
            p.disc(x, 40, 2, '#0a0c14', alarm)
        p.lamp(22, 51, 26, (1, .15, .25) if on else (.25, .5, 1), .65 * alarm)


def s_plant(f, i0):
    i = f.i
    if i in (N('mem6'), N('mem7')):                                  # a stricter count
        f.view(0, 0, 58 + f.since(N('mem6')), 575)
        f.sky([(-10, '#0c0a16'), (0, '#2c2348'), (10, '#0c0a16')])
        k = f.k(N('mem7'), .2, 1.0)
        gold = set(np.random.default_rng(21).permutation(100)[:28])
        rank = {n: q for q, n in enumerate(sorted(gold))}
        first = set(np.random.default_rng(21).permutation(100)[:70])
        with f.world() as p:
            p.lamp(0, 0, 17, (.75, .7, 1), .22)
            for n in range(100):
                x, y = (n % 20 - 9.5) * 1.42, 4.55 - (n // 20) * 2.34
                on = cl(k * 34 - rank[n]) if n in gold else 0
                tone = mix_hex(mix_hex('#4a4668', '#8a80c8', 1. if n in first else 0), '#e8a03a', on)
                tone = mix_hex(tone, '#3a3654', k if n in first and n not in gold else 0)
                figure(p, x, y - 1.1, 2.15, top=tone, legs='#1c1a2c', hair=('#1a1412', '#5a3a20', '#7a5a3a')[n % 3], long_hair=n % 3 == 0, face=1 if n % 2 else -1, lean=2 * math.sin(f.t * 1.2 + n))
                if on > .5:
                    p.lamp(x, y, 1.0, (1, .75, .3), .5)
        f.bloom(.5, 182)
        f.big(N('mem6'), 'A STRICTER COUNT', 135, 105, WHITE)
        f.big(N('mem7'), 'MORE THAN 1 IN 4', 135, 125, GOLD, delay=.8)
        return
    real = f.track([(N('mem1'), (0,)), ((N('mem3'), .1), (.75,)), (N('mem4'), (.35,)), (N('mem5'), (1.,)), (N('mem8'), (1.,)), ((N('mem9'), .7), (0,))], .7)[0]
    alarm = f.track([(N('mem1'), (0,)), ((N('mem3'), 1.6), (1,)), (N('mem4'), (.2,)), (N('mem5'), (1,)), ((N('mem9'), .5), (0,))], .4)[0]
    cam = f.track([(N('mem1'), (44, 36, 5.7)), (N('mem2'), (34, 40, 6.2)), (N('mem3'), (3, 64, 9.4)), (N('mem4'), (8, 58, 8.6)), (N('mem5'), (30, 40, 5.9)), (N('mem8'), (-2, 63, 10.8)), (N('mem9'), (0, 52, 7.6))], 1.1)
    f.view(*cam, 612)
    f.sky([(-60, '#07060e'), (40, '#241a3a'), (130, '#07060e')])
    with f.world() as p:
        p.lamp(-10, 60, 150, (.6, .4, 1), .22)
    f.art(head_art())
    hole = curve(HOLLOW, 12)
    with f.world() as p:
        with p.clip(hole):
            screen(p, f, real, alarm)
            if i == N('mem8'):
                for n in range(40):                                    # weather: rain you can almost feel
                    r = np.random.default_rng(n)
                    y = 98 - ((f.t * 60 + 90 * r.random()) % 64)
                    x = -46 + 84 * r.random()
                    p.line([(x, y), (x - 1, y - 4)], '#a8c8f0', .35, .6)
            for x in (-33, -21, -9, 3, 15, 27):                         # seats of a small cinema
                p.box(x - 4.4, 33, x + 4.4, 42.5, '#5a1626', edge='#1c060c', ew=.5, r=2)
            p.disc(-3, 46.4, 3.3, '#3a2418', squash=1.1)
            p.box(-7.4, 37, 1.4, 43, R.YOU, r=2.6)
        flick = .75 + .25 * math.sin(f.t * 31)
        if i <= N('mem5'):                                             # the projector and the man who runs it
            k = cl(real + .25)
            p.poly([(92, 66), (36, 86), (31, 52)], (1, .93, .7), .20 * k * flick)
            p.lamp(90, 66, 16, (1, .9, .6), .6 * k * flick)
            p.line([(104, 60), (98, -60)], '#1a1620', 2.4)
            p.line([(104, 60), (114, -60)], '#1a1620', 2.4)
            p.box(93, 58, 117, 74, '#3a3f4e', edge='#12141c', ew=1, r=2)
            p.box(88, 62, 94, 70, '#8a93a6', edge='#12141c', ew=.7)
            for x, y, q in ((99, 84, 9.5), (115, 82, 8)):
                with p.at(x, y, f.t * 130):
                    p.disc(0, 0, q, '#22242e', edge='#8a93a6', ew=.8)
                    for a in range(5):
                        t = a * 1.2566
                        p.disc(q * .55 * math.cos(t), q * .55 * math.sin(t), q * .2, '#8a93a6')
            figure(p, 137, -52, 124, top='#e8e2d2', legs='#2c2c3a', hair='#3a3038', face=-1, coat=True, lean=4, arms=((-14 + 4 * math.sin(f.t * 3), 14), (-95, -95)))
    f.bloom(.6, 175)
    f.big(N('mem2'), 'A STORY', 130, 130, GOLD, 'FROM YOUR TEENAGE YEARS', delay=.4)
    if i == N('mem3'):
        for n, (word, d) in enumerate((('A THEFT', .05), ('A FIGHT', .75), ('THE POLICE', 1.5))):
            f.s.text(word, 440 + 520 * n, 150, 92, (WHITE, WHITE, RED)[n], f.k(i, d, .15), fit=480)
    f.big(N('mem4'), 'NEVER HAPPENED', 150, 135, RED, delay=.2)
    f.big(N('mem5'), '70%', 160, 135, GOLD, 'TOLD IT AS THEIR OWN', delay=1.0)
    f.big(N('mem9'), 'NOT REAL', 150, 160, RED, delay=.5)


# --- Iceland -----------------------------------------------------------------------------------------------------------
@functools.lru_cache(None)
def lava():
    def paint(p):
        r = np.random.default_rng(9)
        p.poly([(-52, -34), (52, -34), (52, 0), (-52, 0)], p.shade(0, 0, 0, -30, [(0, '#2a2a34'), (.4, '#1a1922'), (1, '#0a0910')]))
        for _ in range(260):                                       # rock
            x, y, q = -52 + 104 * r.random(), -33 * r.random(), .5 + 1.6 * r.random()
            p.poly([(x + q * (1 + .4 * r.random()) * math.cos(t), y + q * .6 * math.sin(t)) for t in np.linspace(0, 6.28, 7)[:-1]], '#34333f' if r.random() < .5 else '#15141c', .35)
        for row in range(3):                                       # lava field with snow on it, back to front
            for x in np.arange(-52, 52, 2.3):
                x, q = x + r.normal() * .7, 1.1 + 1.0 * r.random()
                y, h = -.25 - .22 * row, q * (.42 + .30 * r.random()) * (1.1 - .28 * row)
                top = curve([(x - q, y), (x - q * .66, y + h * .72), (x + q * (r.random() - .5) * .5, y + h), (x + q * .66, y + h * .66), (x + q, y)], 5, False)
                p.poly(top, ('#191822', '#201f2a', '#282733')[row])
                cap = top[4:-4]
                low = [(a, y + (b - y) * .74 - .06 * h * math.sin(a * 5)) for a, b in cap]
                p.poly(cap + low[::-1], ('#8fa4bc', '#b8cadc', '#e4eef8')[row])
    return Art(-52, -34, 52, 2.2, 22, paint, grain=.06)


CELLS = [(n - 2.5) * 7.1 for n in range(6)]


def s_ice(f, i0):
    i = f.i
    cam = f.track([(N('ice1'), (0, 4.2, 54)), (N('ice2'), (0, 3.6, 66)), (N('ice3'), (0, -9.2, 43)), (N('ice4'), (CELLS[3], -9.4, 128)), (N('ice5'), (0, -9.2, 46)), (N('ice6'), (0, -9.0, 43)), (N('ice7'), (-3, 3.0, 62)), (N('ice8'), (5, 3.0, 56)),
                   (N('ice9'), (12.5, 1.8, 118)), (N('ice10'), (0, -4.6, 36)), (N('ice11'), (0, 4.0, 56))], 1.25)
    f.view(*cam, 545)
    dawn = f.track([(N('ice1'), (0,)), (N('ice10'), (1,)), (N('ice11'), (.12,))], 1.2)[0]
    f.sky([(0, mix_hex('#1c3a4a', '#f0b080', dawn)), (7, mix_hex('#0c1a34', '#b08aa0', dawn)), (22, mix_hex('#040814', '#3a5a90', dawn))], 1 - dawn)
    with f.world() as p:
        for n in range(3):                                          # northern lights
            pts = [(x, 11 + 2.4 * n + 1.5 * math.sin(x * .16 + f.t * .5 + n * 2) + .7 * math.sin(x * .41 - f.t * .3)) for x in np.linspace(-50, 50, 60)]
            for q in range(7):
                p.line([(x, y + q * .55) for x, y in pts], ('#5affb0', '#6ae0ff', '#a88aff')[n], .8, (.17 - .021 * q) * (1 - .9 * dawn))
        p.lamp(18, 1, 20, (1, .75, .45), .6 * dawn)
        for a, tone in ((0, '#14202e'), (1, '#0e1822')):
            pts = [(-60, 0)] + [(x, 1.5 + (5.2 - 1.8 * a) * abs(math.sin(x * (.09 + .05 * a) + a * 2)) ** 1.6) for x in np.linspace(-58, 58, 50)] + [(60, 0)]
            p.poly(pts, mix_hex(tone, '#6a5a78', .6 * dawn))
    f.art(lava())
    marks = f.k(N('ice4'), .1, 2.0) if i == N('ice4') else (1 if i > N('ice4') else 0)
    red = f.k(N('ice6'), .15, .9)
    with f.world() as p:
        if f.px(0, -5)[1] < H + 40:                                   # the cells under the field
            for n, x in enumerate(CELLS):
                free = f.k(N('ice10'), .7 + .12 * n, .5) if n != 5 and i == N('ice10') else 0
                p.box(x - 2.9, -12.6, x + 2.9, -6.4, '#50586a', edge='#0a0a10', ew=.12)
                p.box(x - 2.5, -12.2, x + 2.5, -6.8, mix_hex('#1c2230', '#5a5a5e', .4 * free))
                p.lamp(x, -7.6, 3.4, (1, .85, .5) if n != 5 or not dawn else (1, .55, .2), .45)
                p.disc(x, -7.0, .22, '#fff3cf')
                if n == 3 and marks > 0 and i <= N('ice6'):           # 655 days, every one of them
                    for d in range(int(655 * marks)):
                        g, k = divmod(d, 5)
                        a, b = x - 2.32 + (g % 16) * .295, -7.35 - (g // 16) * .40
                        if k < 4:
                            p.line([(a + k * .052, b), (a + k * .052, b - .27)], '#e8e2d0', .022, .85)
                        else:
                            p.line([(a - .03, b - .22), (a + .20, b - .05)], '#e8e2d0', .022, .85)
                p.box(x - 2.3, -11.5, x - .2, -11.2, '#6a7080')
                p.line([(x - 2.2, -11.5), (x - 2.2, -12.2)], '#6a7080', .1)
                p.line([(x - .3, -11.5), (x - .3, -12.2)], '#6a7080', .1)
                tone = ('#7a8a5a', '#a0604a', '#5a7a9a', '#8a6a9a', '#6a8a86', '#b06a8a')[n]
                if free > .4:
                    figure(p, x + .6, -12.2, 3.9, top=tone, legs='#22242c', hair=('#2a1a12', '#6a4a28')[n % 2], arms=((-60, -40), (-95, -95)), lean=-3)
                    p.poly([(x - 1.0, -6.6), (x + 1.0, -6.6), (x + 1.0 + .6, .3), (x - 1.0 + .6, .3)], (1, .92, .7), .55 * free)
                    p.lamp(x + .3, -4, 4, (1, .85, .55), .5 * free)
                else:
                    figure(p, x - .9, -12.1, 3.7, top=tone, legs='#22242c', hair=('#2a1a12', '#6a4a28')[n % 2], sit=True, lean=12 + 8 * f.k(N('ice5'), .2, .8) + 2 * math.sin(f.t * 1.1 + n), long_hair=n == 5,
                           arms=((-40, 60 if i >= N('ice5') and i < N('ice6') else -20), (-60, -20)))
                if N('ice5') <= i <= N('ice6'):                      # a second shadow on the wall
                    k = f.k(N('ice5'), .3, .7)
                    figure(p, x + 1.1 + .15 * math.sin(f.t * 2 + n), -12.2, 4.6, top='#0a0a12', legs='#0a0a12', skin='#0a0a12', hair='#0a0a12', face=-1, a=.5 * k)
                q = cl(red * 8 - n)
                if q > 0 and i <= N('ice6'):
                    p.poly([(x + .3, -10.7), (x + 1.7, -10.5), (x + 1.6, -8.7), (x + .2, -8.9)], '#fffdf2', q)
                    p.line([(x + .55, -10.2), (x + 1.4, -10.05)], '#e0263c', .13, q)
                    p.lamp(x + 1.0, -9.6, 2.0, (1, .2, .25), .6 * q)
        if i <= N('ice2'):                                             # two walkers, far apart, and then none
            for n, (x0, v, d) in enumerate(((-9, 1.3, 1.6), (6, 1.1, 3.0))):
                gone = f.k(N('ice1'), d, .9)
                x = x0 + v * min(f.t - f.q[N('ice1')][0], d + .4)
                for q in np.arange(x0 - 4, x, .7):
                    p.disc(q, .12 + .05 * math.sin(q * 9), .10, '#8fa8c8', .8, squash=.5)
                figure(p, x, .1, 3.3, top=('#8a4a3a', '#4a5a7a')[n], legs='#1a1c24', hair='#2a1a12', hat=('#3a3a4a', '#5a3a2a')[n], step=.8 * math.sin(f.t * 6 + n), coat=True, a=1 - gone)
        if N('ice7') <= i <= N('ice9'):                               # digging for a story
            for n, x in enumerate((-15, -9, -3, 3.5, 9.5, 14.5)):
                if i >= N('ice8') or n < 4:
                    p.disc(x + 1.5, .05, 1.15, '#05050a', squash=.30)
                    p.poly(curve([(x + 2.6, 0), (x + 3.3, .9), (x + 4.2, .1)], 6, False), '#3a3944')
            if i == N('ice7'):
                for n, x in enumerate((-14.5, -8.5, -2.5, 3.8)):
                    swing = math.sin(f.t * 3.4 + n * 1.4)
                    figure(p, x, .1, 3.7, top=('#2c3a5a', '#8a6a9a', '#2c3a5a', '#a0604a')[n], legs='#1a1c24', hair='#2a1a12', hat='#1c2438' if n % 2 == 0 else None, lean=14 + 8 * swing, arms=((-50 + 20 * swing, -30), (-60 + 20 * swing, -40)))
                    p.line([(x + 1.0, 1.9 + .4 * swing), (x + 1.9, .3 + .4 * swing)], '#8a6a4a', .10)
                    p.poly([(x + 1.75, .5 + .4 * swing), (x + 2.15, .25 + .4 * swing), (x + 1.95, -.15 + .4 * swing), (x + 1.6, .1 + .4 * swing)], '#c8d0dc')
            for x in (-11.4, -5.4, .6, 7.0, 12.4):
                p.disc(x, .9, .16, '#fff0b8')
                p.lamp(x, .9, 3.2, (1, .75, .35), .55 + .08 * math.sin(f.t * 7 + x))
            if i == N('ice9'):
                p.line([(12.9, .2), (13.5, 3.0)], '#8a6a4a', .13)
                p.line([(13.2, 3.05), (13.85, 2.92)], '#8a6a4a', .13)
                for n in range(3):
                    u = (f.t * .33 + n / 3) % 1
                    with p.at(9 + 9 * u, 1.0 + 2.6 * u + .4 * math.sin(f.t * 3 + n), 40 * math.sin(f.t * 2 + n)):
                        p.poly([(-.4, -.5), (.35, -.45), (.4, .5), (-.35, .45)], '#fffdf2', math.sin(math.pi * u))
        if i == N('ice11'):                                            # still missing
            k = f.k(i, .1, .8)
            for x in (-4.2, 4.2):
                p.lamp(x, 2, 4.0, (.7, .9, 1), .45 * k)
                figure(p, x, .1, 4.2, top='#cfe8ff', legs='#cfe8ff', skin='#cfe8ff', hair='#cfe8ff', coat=True, a=.32 * k + .05 * math.sin(f.t * 2))
    f.bloom(.6, 175)
    f.big(N('ice1'), 'ICELAND, 1974', 140, 130, WHITE)
    f.big(N('ice2'), 'NO TRACE', 140, 150, SKY, delay=.9)
    f.big(N('ice3'), 'SIX PEOPLE. ALONE.', 270, 115, WHITE, delay=.5)
    if i == N('ice4'):
        f.hud('ALONE IN A CELL', f'{int(655 * marks)}', 'DAYS', colour=RED)
    f.big(N('ice5'), 'MEMORY DISTRUST', 270, 115, GOLD, delay=.5)
    f.big(N('ice6'), 'ALL SIX SIGN', 270, 125, RED, delay=.3)
    f.big(N('ice8'), 'NOTHING', 170, 150, WHITE, delay=.4)
    f.big(N('ice10'), '5 OF 6 CLEARED', 130, 130, GREEN, '2018', delay=1.3)
    f.big(N('ice11'), 'STILL MISSING', 140, 130, SKY, delay=.3)


# --- the confession gets into everything ---------------------------------------------------------------------------------
def print_lines(p, x, y, r, tone, a=1., seed=0, w=.09):
    """A fingerprint."""
    for n, q in enumerate(np.arange(.14, 1.0, .125)):
        pts = [(x + r * q * (.74 + .06 * math.sin(3 * t + seed + n)) * math.cos(t), y + r * q * (1.0 + .05 * math.cos(2 * t + seed * 2 + n)) * math.sin(t) - .1 * r * (1 - q)) for t in np.linspace(-.6 + .3 * math.sin(n * 2 + seed), 2 * math.pi - 1.1 + .4 * math.cos(n + seed), 40)]
        p.line(pts, tone, w * r * .8, a)


def s_spread(f, i0):
    i = f.i
    if i <= N('ev2'):                                               # three jars and one leaking page
        f.view(0, 0, f.track([(N('ev1'), (60,)), (N('ev2'), (65,))], 1.2)[0], 535)
        f.sky([(-8, '#081418'), (0, '#1f4048'), (8, '#081418')])
        ink = f.k(N('ev2'), .5, 2.2)
        with f.world() as p:
            p.lamp(0, 0, 13, (.5, .9, 1), .25)
            p.box(-14, -5.4, 14, -4.6, '#5a4030', edge='#1c120c', ew=.12)
            for n, x in enumerate((-7.6, 0, 7.6)):
                on = cl(ink * 3.4 - (1, 0, 2)[n] * .8)
                p.lamp(x, -1.8, 4.6, (mix(.4, 1, on), mix(.9, .15, on), mix(1, .2, on)), .5)
                p.box(x - 2.3, -4.6, x + 2.3, 1.1, mix_hex('#2f7f96', '#a01428', on), .75, edge='#cfeaf4', ew=.12, r=.5)
                p.box(x - 1.7, 1.1, x + 1.7, 1.7, '#8a93a6', edge='#2a3038', ew=.08, r=.12)
                if n == 0:                                          # an eye
                    p.poly(curve([(x - 1.7, -1.8), (x, -.8), (x + 1.7, -1.8), (x, -2.8)], 10), '#f4f0e4', edge='#1c242a', ew=.08)
                    p.disc(x + .35 * math.sin(f.t), -1.8, .72, mix_hex('#3f7fb0', '#c01f33', on), edge='#14202a', ew=.08)
                    p.disc(x + .35 * math.sin(f.t), -1.8, .32, '#0a0c10')
                elif n == 1:
                    print_lines(p, x, -1.8, 1.7, '#eaf6fa', seed=2)
                else:                                               # a test tube
                    with p.at(x, -1.9, 14):
                        p.box(-.55, -1.9, .55, 1.7, '#dff4fa', .35, edge='#eaf6fa', ew=.09, r=.5)
                        p.box(-.45, -1.8, .45, .3, mix_hex('#6ae0c0', '#e0263c', on), r=.4)
                        p.box(-.75, 1.6, .75, 1.95, '#eaf6fa', r=.1)
                for q in range(3):                                   # drops
                    u = (f.t * .7 + q / 3 + n * .2) % 1
                    if .02 < ink < 1.01 and i == N('ev2'):
                        p.disc(mix(x * .22, x, min(1, u * 1.6)), mix(3.6, 1.4, u * u) if u > .4 else mix(3.8, 3.4, u), .19, '#e0263c', .95, squash=1.3)
            k = f.k(N('ev2'), .1, .4)
            with p.at(0, mix(13, 5.2, eo(k)), 2 * math.sin(f.t * 1.4)):
                p.box(-2.6, -1.5, 2.6, 1.7, '#fffdf2', edge='#8a8470', ew=.07)
                for y in np.arange(-.9, .7, .36):
                    p.line([(-2.2, y), (2.1, y)], '#c01f33', .09)
                p.lamp(0, -1.4, 3, (1, .2, .3), .5)
        f.bloom(.6, 175)
        for x, word in ((-7.6, 'WITNESS'), (0, 'FINGERPRINT'), (7.6, 'LAB')):
            f.label(word, x, -5.25, 44, WHITE, 1)
        if k > .5:
            f.label('CONFESSION', 0, 5.75, 48, (.75, .12, .18), k)
        f.big(N('ev1'), 'THE EVIDENCE', 150, 130, SKY)
        return
    if i <= N('ev6'):                                               # the lineup
        move = f.k(N('ev5'), .1, .7)
        cam = f.track([(N('ev3'), (0, 3.6, 62)), (N('ev4'), (1.5, 3.6, 70)), (N('ev5'), (1.2, 3.8, 66)), (N('ev6'), (-1.5, 3.4, 84))], 1.0)
        f.view(*cam, 560)
        f.sky([(-6, '#101418'), (4, '#4a545c'), (14, '#101418')])
        with f.world() as p:
            p.box(-22, 0, 22, 12, p.shade(0, 12, 0, 0, [(0, '#5a666c'), (1, '#8f9a9c')]))
            for n, y in enumerate(np.arange(.8, 9, .8)):
                p.line([(-22, y), (22, y)], '#46525a' if n % 2 else '#2c363c', .05 if n % 2 else .10)
            p.box(-22, -12, 22, 0, '#2c3238')
            for x in (-8, 0, 8):
                p.lamp(x, 9.5, 7, (1, .95, .8), .35)
            for n in range(5):
                x = (n - 2) * 3.9
                hot = (1 - move) if n == 1 else move if n == 3 else 0
                if hot > 0:
                    p.lamp(x, 3, 3.8, (1, .3, .3), .6 * hot)
                figure(p, x, 0, 5.6 + .25 * math.sin(n * 2.1), top=('#6a7a5a', '#7a5a4a', '#5a6a8a', '#8a7a5a', '#6a5a7a')[n], legs='#22262e', hair=('#1a1412', '#4a3020', '#2a1a12', '#6a4a28', '#3a3030')[n], face=1 if n % 2 else -1, lean=.8 * math.sin(f.t + n), arms=((-86, -80), (-94, -100)))
                p.box(x - .75, 2.75, x + .75, 3.55, '#fbf7ea', edge='#2a2a2a', ew=.05)
            x = mix(-3.9, 3.9, ss(move))
            y = 7.2 + 1.2 * math.sin(math.pi * move) + .15 * math.sin(f.t * 5)
            p.poly([(x - .8, y + 1.0), (x + .8, y + 1.0), (x + .8, y + .3), (x + 1.4, y + .3), (x, y - .9), (x - 1.4, y + .3), (x - .8, y + .3)], '#e0263c', f.k(N('ev3'), 1.6, .3), edge=WHITE, ew=.09)
            for n in range(4):                                       # witnesses behind the glass, from behind
                q = (n - 1.5) * 8.2 + 1.0
                p.disc(q, -1.0, .95, ('#1a1418', '#2a1c16', '#14161c', '#3a2a1c')[n])
                p.poly(curve([(q - 2.0, -6), (q - 1.7, -2.6), (q - .5, -1.9), (q + .5, -1.9), (q + 1.7, -2.6), (q + 2.0, -6)], 6), '#101218')
        f.bloom(.4, 195)
        for n in range(5):
            f.label(str(n + 1), (n - 2) * 3.9, 2.88, 40, (.1, .1, .12), 1)
        if i == N('ev4'):
            bubble(f, 5.6, 8.2, 'NUMBER 4 CONFESSED.', f.k(i, .9, .25), size=62, tail=(-1.2, -1))
        f.big(N('ev3'), '"THAT ONE"', 140, 125, WHITE, delay=1.7)
        f.big(N('ev5'), '61% SWITCHED', 135, 135, RED, delay=.3)
        f.big(N('ev6'), 'THEIR OWN EYES', 135, 125, GOLD, delay=.4)
        return
    if i == N('ev7'):                                               # the expert's magnifier
        k = f.k(i, .7, 1.2)
        f.view(0, 0, 88 + 3 * f.since(i), 545)
        f.sky([(-6, '#1a1610'), (0, '#6a5a40'), (6, '#1a1610')])
        with f.world() as p:
            p.box(-12, -5.2, 12, 5.0, '#7a6244', edge='#2a1c10', ew=.2)
            p.lamp(0, 1, 9, (1, .92, .7), .45)
            for s_ in (-1, 1):
                with p.at(s_ * 4.4, 0, -2 * s_):
                    p.box(-3.2, -3.7, 3.2, 3.7, '#f4efe0', edge='#8a8068', ew=.07)
                    print_lines(p, 0, 0, 2.9, '#2a2a34', seed=1 if s_ < 0 else 5, w=.075)
            r = np.random.default_rng(4)
            for n in range(9):                                        # lines he wants to see
                u = cl(k * 11 - n)
                a, b = (-4.4 + 2.2 * (r.random() - .5) * 2 * .7, 2.3 * (r.random() - .5) * 2), (4.4 + 2.2 * (r.random() - .5) * 2 * .7, 2.3 * (r.random() - .5) * 2)
                if u > 0:
                    p.line([a, (mix(a[0], b[0], u), mix(a[1], b[1], u))], '#e0263c', .07, .9)
                    p.disc(*a, .20, None, 1, edge='#e0263c', ew=.07)
                    p.disc(mix(a[0], b[0], u), mix(a[1], b[1], u), .20, None, 1, edge='#e0263c', ew=.07)
            x, y = 1.6 * math.sin(f.t * .9) + 3.6, .5 * math.cos(f.t * 1.1)
            p.line([(x + 1.7, y - 1.7), (x + 4.2, y - 4.6)], '#1c1410', .62)
            p.disc(x, y, 2.35, '#cfeaff', .16, edge='#2a2a30', ew=.30)
            p.line([(x - 1.5, y + .9), (x - .7, y + 1.7)], WHITE, .14, .6)
        f.bloom(.4, 205)
        f.big(i, 'HE EXPECTS A MATCH', 130, 105, RED, delay=.9)
        return
    lift = f.k(N('ev9'), .75, .7)                                   # three masks
    f.view(0, 0, f.track([(N('ev8'), (60,)), (N('ev9'), (61,))], 1.)[0], 625)
    f.sky([(-8, '#120a06'), (0, '#4a2e1c'), (8, '#120a06')])
    with f.world() as p:
        p.box(-20, -8, 20, -3.4, '#5a3820', edge='#1c100a', ew=.15)
        for n, x in enumerate((-7.4, 0, 7.4)):
            p.lamp(x, 1.5, 5, (1, .85, .55) if lift < .5 else (1, .25, .3), .5)
            p.line([(x, -3.4), (x, -1.6)], '#2a1a10', .3)
            p.disc(x, -3.3, 1.5, '#2a1a10', squash=.2)
            p.box(x - 1.9, -1.8, x + 1.9, 3.2, '#fffdf2', edge='#8a8470', ew=.07)
            for y in np.arange(-1.3, .8, .42):
                p.line([(x - 1.5, y), (x + 1.4 - .5 * (int(y * 5) % 2), y)], '#c01f33', .10)
            with p.at(x, .85 + 3.6 * lift, 16 * lift * (-1) ** n):          # the mask
                p.poly(curve([(-2.4, 2.4), (0, 3.0), (2.4, 2.4), (2.3, -.6), (0, -3.1), (-2.3, -.6)], 10), ('#c8b070', '#8fa8b8', '#7ab8a0')[n], edge='#2a1c12', ew=.12)
                for s_ in (-1, 1):
                    p.poly(curve([(s_ * 1.0 - .6, .9), (s_ * 1.0, 1.3), (s_ * 1.0 + .6, .9), (s_ * 1.0, .55)], 6), '#1a100a')
                p.line(curve([(-.9, -1.2), (0, -1.5), (.9, -1.2)], 6, False), '#1a100a', .14)
                if n == 1:
                    print_lines(p, 0, 1.9, .55, '#2a3a46', seed=3, w=.1)
    f.bloom(.5, 182)
    for x, word in ((-7.4, 'WITNESS'), (0, 'FINGERPRINT'), (7.4, 'LAB')):
        f.label(word if lift < .5 else 'CONFESSION', x, -2.95 if lift < .5 else 1.05, 44, WHITE if lift < .5 else (.75, .12, .18), 1 if lift < .5 else lift)
    f.big(N('ev8'), '3 PIECES OF EVIDENCE', 130, 100, WHITE, delay=.5)
    f.big(N('ev9'), 'ONE PAPER', 135, 120, RED, delay=.9)


# --- the same machine at home ------------------------------------------------------------------------------------------------
def at_home(p, f, hw, kind, sun=0.):
    """The inside of an ordinary room; the concrete and the screws stay where they are."""
    if kind == 'kitchen':
        p.box(-hw, 0, hw, 9, p.shade(0, 9, 0, 0, [(0, mix_hex('#7a5a44', '#c8a880', sun)), (1, mix_hex('#a8805a', '#d8bc94', sun))]))
        for x in np.arange(-math.floor(hw), hw, 1.0):
            p.line([(x, 0), (x, 3.2)], '#6a4a34', .04, .5)
        p.line([(-hw, 3.2), (hw, 3.2)], '#6a4a34', .10)
        p.box(-1.9, 4.4, 1.9, 7.6, '#4a3020')
        p.box(-1.7, 4.6, 1.7, 7.4, p.shade(0, 7.4, 0, 4.6, [(0, mix_hex('#0c1430', '#7fc0e8', sun)), (1, mix_hex('#24305a', '#ffe6b0', sun))]))
        p.disc(.8, 6.7, .3, '#f4efd8', 1 - sun)
        p.lamp(.6, 5.6, 7, (1, .9, .6), .28 * sun)
        p.line([(0, 4.6), (0, 7.4)], '#4a3020', .12)
        p.line([(-1.7, 6.0), (1.7, 6.0)], '#4a3020', .12)
        for s_ in (-1, 1):
            x = s_ * (hw - 1.25)
            p.box(x - .95, 5.9, x + .95, 6.05, '#4a3020')
            for n in range(3):
                p.box(x - .75 + n * .52, 6.05, x - .40 + n * .52, 6.5 + .16 * (n % 2), ('#c86a4a', '#5a8a7a', '#e0b04a')[n], r=.06)
    else:
        p.box(-hw, 0, hw, 9, p.shade(0, 9, 0, 0, [(0, '#3a4654'), (1, '#5a6876')]))
        for n in range(3):
            p.box(-2.6 + n * 1.8, 4.6, -1.0 + n * 1.8, 7.4, '#0c1430', edge='#2a343e', ew=.08)
            for q in range(7):
                p.box(-2.45 + n * 1.8 + (q % 3) * .45, 4.8 + (q // 3) * .75, -2.2 + n * 1.8 + (q % 3) * .45, 5.15 + (q // 3) * .75, '#ffd27a', .75 if (q + n) % 2 else .15)
        x = -hw + .95
        p.box(x - .35, 0, x + .35, .8, '#8a4a34')
        for a in (-60, -30, 0, 30, 60):
            t = math.radians(90 + a)
            p.line([(x, .8), (x + 1.3 * math.cos(t), .8 + 1.8 * math.sin(t))], '#4f8a5a', .22)


def s_home(f, i0):
    i = f.i
    hw = f.track([(N('day1'), (6.4,)), (N('day2'), (7.4,)), ((N('day3'), .3), (6.3,)), ((N('day4'), .2), (5.4,)), ((N('day5'), .2), (4.6,)), (N('day8'), (4.4,)), ((N('day9'), .2), (8.2,))], .8)[0]
    cam = f.track([(N('day1'), (0, 4.4, 74)), (N('day2'), (0, 4.4, 47)), (N('day3'), (0, 4.6, 74)), (N('day4'), (0, 4.6, 80)), (N('day5'), (.2, 4.6, 88)), (N('day6'), (0, 5.0, 70)), (N('day7'), (0, 4.5, 72)), (N('day8'), (-1.4, 4.2, 104)), (N('day9'), (0, 4.4, 62))], .9)
    f.view(*cam)
    office = i == N('day7') and f.since(i) < 1.3
    sun = f.k(N('day9'), .1, .9)
    f.art(R.hall(), 0, 4)
    R.shell(f, hw, (8.6 - hw) * 150, .95)
    with f.world() as p:
        edge = mix(-hw, hw, f.k(N('day1'), .9, .9))
        if edge > -hw + .05:                                          # wallpaper rolls over the concrete
            with p.clip([(-hw, 0), (edge, 0), (edge, 9), (-hw, 9)]):
                at_home(p, f, hw, 'office' if office else 'kitchen', sun)
        seat = min(3.0, hw - 1.7)
        p.disc(0, .02, hw * .9, '#000000', .25, squash=.05)
        R.chair(p, -seat, 1, '#5a3a26' if edge > 0 else '#2c3038')
        k = .9 * f.k(N('day3'), 0, 5) * (1 - f.k(N('day9'), 0, .5))
        writing = i == N('day9')
        R.you(p, -seat, low=k * .9, arms=((-46, 0 + 3 * math.sin(f.t * 11) * writing), (-60, -10)))
        R.table(p, 0, min(3.6, 2 * hw - 5.0))
        if not writing:
            top, hair = ('#2f3a4e', '#8a8078') if office else ('#b0485a', '#3a1c14')
            figure(p, seat - .1, 0, 6.1 if office else 5.6, top=top, legs='#1c1a26', hair=hair, face=-1, long_hair=not office, lean=7 + 1.3 * math.sin(f.t * 2.2),
                   arms=((-14 + 10 * math.sin(f.t * 5) * (i < N('day6')), 16), (-120, -40)) if i != N('day5') else ((-52, -14 + 4 * math.sin(f.t * 3)), (-70, -30)))
        else:
            p.box(-.9, 2.62, .5, 2.75, '#e8a03a', edge='#5a3a14', ew=.04)
            p.box(.75, 2.6, 1.15, 3.1, '#f8f4ea', r=.05)
            p.line([(-1.0, 3.3), (-.72, 2.8)], '#1c2430', .09)
        warm = 1 if edge > 0 else .86
        R.lampshade(p, 0, 1. - .8 * sun, 2 * math.sin(f.t * 1.1), (1, .84, .55))
    grind = abs(f.track([(N('day3'), (0,)), ((N('day3'), .3), (1,)), ((N('day4'), .2), (2,)), ((N('day5'), .2), (3,))], .8)[0] % 1 - .5) < .45
    if N('day3') <= i <= N('day5') and grind:
        f.shake(2)
    f.bloom(.6, 176)
    if i == N('day3'):
        bubble(f, .2, 6.9, 'I ALREADY KNOW.', f.k(i, .1, .25), size=70, tail=(2.2, -1))
    if i == N('day4'):
        bubble(f, 0, 6.9, 'EVERYBODY SAW IT.', f.k(i, .1, .25), size=66, tail=(2.2, -1))
    if i == N('day5'):
        bubble(f, -.2, 6.9, 'JUST SAY IT, AND IT IS OVER.', f.k(i, .1, .25), tone='#ffd9a0', size=56, tail=(2.2, -1))
    f.big(N('day2'), 'THE SAME MACHINE', 150, 120, GOLD, delay=.4)
    f.big(N('day3'), 'WALL 1', 125, 100, GOLD, delay=1.2)
    f.big(N('day4'), 'WALL 2', 125, 100, GOLD, delay=1.0)
    f.big(N('day5'), 'WALL 3', 125, 100, GOLD, delay=1.6)
    if i == N('day6'):
        f.hud('KITCHEN CLOCK', '11:48', 'PM', colour=RED)
    f.big(N('day7'), 'ANYONE CAN BUILD IT', 140, 105, WHITE, delay=.2)
    if i == N('day9'):
        for n, (word, d) in enumerate((('SLEEP', .05), ('WRITE', .75), ('ANSWER', 2.1))):
            f.s.text(word, 460 + 500 * n, 150, 110, (SKY, GOLD, GREEN)[n], f.k(i, d, .15), fit=460)


# --- another way to ask -----------------------------------------------------------------------------------------------------
def s_listen(f, i0):
    i = f.i
    if i == N('pc4'):                                               # a house of cards and a brick
        f.view(0, 0, 74 + 2 * f.since(i), 560)
        f.sky([(-7, '#101a14'), (0, '#3a5a48'), (7, '#101a14')])
        fall = f.k(i, 1.3, .9)
        with f.world() as p:
            p.lamp(0, 1, 12, (1, .9, .6), .3)
            p.box(-20, -8, 20, -3.6, '#6a4a30', edge='#22140c', ew=.12)
            r = np.random.default_rng(7)
            for row in range(4):
                for n in range(4 - row):
                    for s_ in (-1, 1):
                        x, y = -6 + (n - (3 - row) / 2) * 2.0 + s_ * .42, -3.6 + row * 1.75 + .82
                        dx, t = (r.random() - .5) * 5 * fall, (r.random() - .5) * 260 * fall
                        with p.at(x + dx, mix(y, -3.3, fall ** 2), s_ * 24 + t + 1.5 * math.sin(f.t * 6 + n + row)):
                            p.box(-.07, -.88, .07, .88, ('#f4efe0', '#e8a0a8')[(n + row) % 2], edge='#5a2a30', ew=.04)
            with p.at(6, -2.2):
                p.box(-2.7, -1.4, 2.7, 1.4, '#b8503a', edge='#4a1c12', ew=.12, r=.08)
                p.box(-2.3, -1.0, 2.3, 1.0, None, edge='#d8745a', ew=.08)
                k = f.k(i, 2.2, .3)
                p.disc(0, 3.6, 1.35, '#3fb07a', k, edge='#d8ffe8', ew=.12)
                p.line([(-.6, 3.6), (-.1, 3.05), (.75, 4.25)], WHITE, .32, k)
        f.bloom(.5, 185)
        f.label('A LIE', -6, 4.4, 92, (1, .6, .6), 1)
        f.label('THE TRUTH', 6, -2.55, 70, WHITE, 1)
        return
    f.view(*f.track([(N('pc1'), (0, 4.6, 58)), (N('pc2'), (0, 4.6, 72)), (N('pc3'), (6.4, 5.2, 66))], 1.0), 555)
    f.sky([(-6, '#1a221e'), (5, '#5a6a5c'), (16, '#1a221e')])
    with f.world() as p:
        p.box(-30, 0, 30, 14, p.shade(0, 13, 0, 0, [(0, '#c8c0a4'), (1, '#e4dcc0')]))
        p.box(-30, -20, 30, 0, p.shade(0, 0, 0, -6, [(0, '#8a7a5a'), (1, '#1a1610')]))
        p.box(-30, 0, 30, .4, '#8a8268')
        for x in (-9.5,):                                            # a window with rain and a brick street
            p.box(x - 3.0, 3.4, x + 3.0, 8.6, '#f4f0e0', edge='#6a6450', ew=.12)
            p.box(x - 2.7, 3.7, x + 2.7, 8.3, p.shade(0, 8.3, 0, 3.7, [(0, '#8fa8b8'), (1, '#c8d4d8')]))
            for n in range(4):
                p.box(x - 2.6 + n * 1.35, 3.7, x - 1.4 + n * 1.35, 6.0, '#8a4a3a')
                p.poly([(x - 2.7 + n * 1.35, 6.0), (x - 1.3 + n * 1.35, 6.0), (x - 2.0 + n * 1.35, 6.9)], '#3a3a44')
            p.line([(x, 3.7), (x, 8.3)], '#f4f0e0', .16)
        R.chair(p, -3.4, 1)
        figure(p, -3.4, -.1, 5.6, top=R.YOU, legs='#33384a', hair='#3a2418', sit=True, lean=2, arms=((-34 + 14 * math.sin(f.t * 3), 30 + 12 * math.sin(f.t * 4)), (-58, -10)))
        R.chair(p, 3.2, -1)
        figure(p, 3.2, -.1, 5.9, top='#2f4a7a', legs='#1c2030', hair='#6a4a28', face=-1, sit=True, lean=-6, arms=((-60, -30), (-66, -34)))
        R.table(p, 0, 3.6)
        p.box(-.6, 2.6, .6, 3.0, '#2a2e36', edge='#0e1014', ew=.05, r=.06)       # a recorder on the table
        for q in (-.25, .25):
            with p.at(q, 2.8, f.t * 90):
                p.disc(0, 0, .14, '#c8d0d8')
                p.line([(-.12, 0), (.12, 0)], '#2a2e36', .04)
        p.disc(.5, 3.06, .05, '#ff3b52')
        p.box(8.0, 2.8, 17.0, 9.6, '#b08a58', edge='#4a3218', ew=.18)               # the wall of facts
        checks = f.k(N('pc3'), 1.4, 1.6)
        for n, (x, y) in enumerate(((10.2, 7.8), (14.6, 7.8), (10.2, 4.7), (14.6, 4.7))):
            with p.at(x, y, (-2, 3, 2, -3)[n]):
                p.box(-1.8, -1.2, 1.8, 1.2, '#fffdf2', edge='#8a8470', ew=.05)
                p.disc(0, 1.05, .12, '#e0263c')
                if n == 0:                                            # a map
                    p.line([(-1.4, -.6), (-.4, .2), (.5, -.3), (1.4, .6)], '#3f8a62', .16)
                    p.disc(.5, -.3, .2, '#e0263c')
                elif n == 1:                                          # a clock
                    p.disc(0, -.05, .85, None, edge='#2a2a34', ew=.10)
                    p.line([(0, -.05), (0, .55)], '#2a2a34', .09)
                    p.line([(0, -.05), (.42, -.2)], '#2a2a34', .09)
                elif n == 2:                                          # a camera
                    p.box(-.9, -.55, .5, .35, '#3a3f4a', r=.08)
                    p.poly([(.5, -.3), (1.1, -.6), (1.1, .4), (.5, .1)], '#3a3f4a')
                    p.disc(-.2, -.1, .25, '#8fd0ee')
                else:                                                  # a ticket
                    p.box(-1.2, -.5, 1.2, .5, '#e8c8a0', edge='#8a5a34', ew=.05)
                    for q in np.arange(-.9, 1.0, .3):
                        p.line([(q, -.3), (q, .3)], '#8a5a34', .08)
            u = cl(checks * 4.4 - n)
            p.disc(x + 1.5, y - .9, .55 * eo(u), '#3fb07a' if n != 2 else '#e0263c', cl(u * 2))
            if u > .5:
                if n != 2:
                    p.line([(x + 1.24, y - .9), (x + 1.44, y - 1.12), (x + 1.78, y - .66)], WHITE, .13)
                else:
                    p.line([(x + 1.27, y - 1.13), (x + 1.73, y - .67)], WHITE, .13)
                    p.line([(x + 1.73, y - 1.13), (x + 1.27, y - .67)], WHITE, .13)
        far = 2.4 if i < N('pc3') else 8.0                                         # what you say, carried over and pinned to the facts
        for n in range(4 if i < N('pc3') else 7):
            u = (f.t * .16 * 5 / (far + 2.6) + n / (4 if i < N('pc3') else 7)) % 1
            x, a = mix(-2.6, far, u), min(1, 6 * u, 6 * (1 - u))
            with p.at(x, 6.7 + 1.0 * math.sin(math.pi * u) + .12 * math.sin(f.t * 3 + n), 3 * math.sin(f.t * 2 + n), .55 + .45 * min(1, 4 * u)):
                p.box(-.72, -.42, .72, .42, '#2f7fc8', a, edge='#f4faff', ew=.07, r=.3)
                p.poly([(-.45, -.38), (-.05, -.38), (-.55, -.85)], '#2f7fc8', a)
                p.line([(-.45, .14), (.45, .14)], '#f4faff', .10, a)
                p.line([(-.45, -.12), (.15, -.12)], '#f4faff', .10, a)
    f.bloom(.35, 215)
    f.big(N('pc1'), 'SINCE 1992', 160, 120, WHITE, 'ENGLAND AND WALES')
    f.big(N('pc2'), 'LISTEN', 170, 150, GOLD, delay=1.4)
    f.big(N('pc3'), 'CHECK EVERY WORD', 125, 105, GREEN, delay=1.5)


SHOTS = [('open1', s_open), ('sit1', s_sit), ('exp1', s_exp), ('arm1', s_arm), ('w1a', s_wall1), ('neb1', s_neb), ('w2a', s_wall2), ('alt1', s_alt), ('w3a', s_wall3), ('al1', s_choice), ('ch1', s_cheat), ('time1', s_time), ('slp1', s_sleep), ('time6', s_time),
         ('kind1', s_kinds), ('fire1', s_fire), ('kind3', s_kinds), ('kind5', s_believe), ('mem1', s_plant), ('ice1', s_ice), ('pen1', s_pen), ('jury1', s_jury), ('ev1', s_spread), ('jury3', s_jury), ('age1', s_age), ('day1', s_home),
         ('fix1', s_fix), ('pc1', s_listen), ('fix7', s_fix), ('out1', s_out), ('end1', s_end)]


def draw(f):
    shot, first = shot_of(N, SHOTS, f.i)
    shot(f, first)


def cover(f):
    f.view(-3.4, 4.2, 128, 600)
    R.scene(f, 3.6, 700, 1.1, low=.9, paper=1, stand=True)
    with f.world() as p:
        p.lamp(-.3, 2.8, 2.6, (1, .3, .3), .6)
        p.line([(-.2, 2.75), (.65, 3.7)], '#e0263c', .14)
    f.bloom(.8, 165)
    f.s.text('HE DIDN\'T', 470, 330, 250, WHITE, outline=.07, fit=800)
    f.s.text('DO IT', 470, 570, 250, WHITE, outline=.07, fit=800)
    f.s.pill(70, 690, 800, 230, (.78, .10, .14), 1, 34)
    f.s.text('HE SIGNED', 470, 870, 180, WHITE, outline=.05, fit=720)


def sound(m):
    at = lambda k, d=0.: m.at(N(k), d)
    m.score('tension', 0, at('sit1'), .8)
    m.score('clock', at('sit1'), at('w1a'), .8)
    m.score('tension', at('w1a'), at('neb1'), .7)
    m.score('noir', at('neb1'), at('w2a'), .8)
    m.score('clock', at('w2a'), at('w3a'), .9)
    m.score('tide', at('w3a'), at('al1'), .7)
    m.score('clock', at('al1'), at('ch1'), .8)
    m.score('tide', at('ch1'), at('time1'), .7)
    m.score('tension', at('time1'), at('slp1'), .8)
    m.score('dream', at('slp1'), at('time6'), .7)
    m.score('tension', at('time6'), at('kind1'), .8)
    m.score('noir', at('kind1'), at('mem1'), .7)
    m.score('dream', at('mem1'), at('ice1'), .7)
    m.score('tide', at('ice1'), at('pen1'), .9)
    m.score('tension', at('pen1'), at('jury1'), .9)
    m.score('tide', at('jury1'), at('ev1'), .8)
    m.score('clock', at('ev1'), at('jury3'), .9)
    m.score('tide', at('jury3'), at('day1'), .9)
    m.score('noir', at('day1'), at('fix1'), .8)
    m.score('dream', at('fix1'), at('end1'), .8)
    m.score('tide', at('end1'), None, .7)
    m.fx(m.boom(2.6, 34), 0, 1.0)
    for k, _ in SHOTS[1:]:
        m.fx(m.whoosh(.7, 250, 3600), at(k) - .35, .35)
    for k, d in (('open4', .1), ('w1a', .5), ('w1e', .4), ('w1e', 1.3), ('w2a', .5), ('w3a', .5), ('time1', .2), ('pen1', .4), ('pen10', .2), ('age1', .3), ('day3', .3), ('day4', .2), ('day5', .2)):       # concrete and screws
        m.fx(m.groan(1.8, 70, 48), at(k, d), 1.0)
        m.fx(m.rumble(1.6, 110), at(k, d), .8)
        for n in range(6):
            m.fx(m.clank(170 + 14 * n), at(k, d) + n * .16, .16, (-1) ** n * .6)
        m.fx(m.boom(1.8, 36), at(k, d) + .95, .8)
    for k in ('mem4', 'ice6', 'ev5', 'slp6', 'mem9', 'w1b', 'w1c', 'w2b', 'alt4', 'alt7', 'jury2', 'neb3', 'neb5', 'pen10'):
        m.fx(m.boom(1.8, 40), at(k) + .05, .8)
    for n in range(20):
        m.fx(m.tick(900 + 20 * n), at('open6') + .1 + n * .045, .2)
    m.fx(m.clank(120), at('open8') + .5, .7)
    for d in (0, .28):                                                    # both doors turn at once
        m.fx(m.clank(95 + 40 * d), at('al4', .5 + d), .6, -.5 + 3 * d)
    m.fx(m.boom(2.0, 38), at('al4', .8), .9)
    for n in range(26):                                                   # days scratched into a wall
        m.fx(m.tick(1500 + 40 * (n % 5)), at('ice4', .1) + n * .078, .22, (-1) ** n * .3)
    for k, n0 in (('slp5', 8), ('slp6', 22)):
        for n in range(n0):
            m.fx(m.tick(800 + 25 * n), at(k, .4) + n * 1.0 / n0, .22)
    m.fx(m.whoosh(1.0, 180, 1400), at('ev9', .6), .5)
    m.fx(m.rush(1.2, 150, 900), at('open8') + .5, .4)
    for n in range(2):
        m.fx(m.ping(76 + 5 * n, 1.8), at('sit5') + .1 + n * 1.0, .4)
        m.fx(m.ping(76 + 5 * n, 1.8), at('out2') + .3 + n * .8, .4)
    for k, top in (('exp2', 9), ('exp3', 20), ('age2', 24), ('age3', 16)):
        for n in range(top):
            m.fx(m.tick(1200 + 25 * n), at(k) + .4 + n * .05, .2)
    for n in range(7):
        m.fx(m.ping(92, .5), at('sure3') + .3 + n * .42, .25)
    m.fx(m.heart(), at('sure2'), .6)
    for n in range(6):
        m.fx(m.clank(520 - 40 * n), at('arm2') + .6 + n * .11, .4, (-1) ** n * .4)
    for n in range(4):
        m.fx(m.alarm(.5, 620 if n % 2 else 480), at('neb2') + .3 + n * .5, .12)
    m.fx(m.bell(1.4, 520), at('neb7') + .6, .3)
    for n in range(9):
        m.fx(m.crack(), at('w2f') + .5 + n * .17, .10)
        m.fx(m.crack(), at('alt11') + .5 + n * .14, .14)
    for k in ('alt1', 'alt2'):
        for n in range(16):
            m.fx(m.knock(700 + 60 * (n % 5)), at(k) + .1 + n * .125, .22, .1)
    m.fx(m.alarm(.8, 220), at('alt3') + .5, .9)
    m.fx(m.boom(2, 40), at('alt3') + .5, .8)
    for n in range(4):
        m.fx(m.ping(72 + 3 * n, 1.4), at('w3f') + .4 + n * .12, .3)
    m.fx(m.whoosh(1.8, 200, 3000, False), at('w3g') + .4, .5)
    m.fx(m.clank(150), at('w3g') + 1.7, .8)
    for k, n_ in (('ch2', 3), ('ch3', 6), ('ch4', 12)):
        for n in range(n_):
            m.fx(m.ping(60 + n, .7), at(k) + .95 + n * .05, .24)
    m.fx(m.rush(2.6, 100, 700), at('time1') + .2, .4)
    for n in range(16):
        m.fx(m.tick(1000), at('time4') + .1 + n * .075, .35)
    m.fx(m.whoosh(2.2, 150, 2600), at('time6'), .5)
    for n in range(3):
        m.fx(m.boom(1.2, 44), at('time8') + n * .85, .7)
        m.fx(m.heart(), at('time9') + n * 1.3, .7)
    m.fx(m.groan(1.6, 90, 60), at('time10') + .3, .6)
    m.fx(m.flames(at('kind3') - at('fire1')), at('fire1'), .5)
    m.fx(m.crowd(at('fire4') - at('fire2')), at('fire2'), .35)
    m.fx(m.clank(300), at('fire3') + 1.5, .5)
    m.fx(m.horn(1.8, 92), at('fire4') + .5, .3)
    m.fx(m.crack(), at('kind7') + .4, .5)
    for k in ('pen3', 'pen4', 'pen5', 'pen8'):
        for n in range(5):
            m.fx(m.ping(88 - 2 * n, .5), at(k) + .3 + n * .42, .20, (n % 3 - 1) * .5)
    m.fx(m.knock(90), at('jury2'), 1.2)
    m.fx(m.crowd(at('age1') - at('jury3')), at('jury3'), .22)
    for n in range(24):
        m.fx(m.knock(130 + 10 * (n % 4)), at('jury5') + n * .16, .4, (n % 3 - 1) * .4)
    m.fx(m.whoosh(1.2, 300, 6000), at('fix2') + .2, .6)
    m.fx(m.ping(81, 2.4), at('fix2') + .5, .4)
    m.fx(m.explosion(3.4), at('fix8') + .6, .7)
    for n in range(8):
        m.fx(m.clank(200 + 50 * n), at('fix8') + .6 + n * .13, .4, (-1) ** n * .7)
    m.fx(m.rush(1.6, 200, 2400), at('out5') + .8, .3)
    m.fx(m.bell(2.6, 660), at('out8') + .1, .5)
    m.fx(m.boom(2.6, 40), at('out8') + .1, .7)
    m.fx(m.whoosh(1.6, 5000, 300, False), at('end3') + .2, .5)
    m.fx(m.boom(3, 32), at('end5'), .8)
    m.fx(m.clank(140), at('end6') + 1.7, .8)
