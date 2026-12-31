"""Milgram's shock machine, 1961. We take off the front and climb the thirty steps behind the switches. Units are feet."""
import functools
import math

import numpy as np

from films import shock_machine as M
from studio.cut import C, GOLD, GREEN, H, RED, SKY, W, WHITE, Art, Script, cl, col, eo, mix, sg, shot_of, ss
from studio.mind import curve, mix_hex

ID = 'milgram-order-nobody-obeyed'
TOPIC = 'Milgram and the thirty switches'
KIND = 'is it you'
OBJECT = 'a shock generator with a staircase of thirty steps inside'
TITLE = 'They Obeyed Everything Until Someone Gave an Order'
ABOUT = ('The Milgram experiment, Yale, 1961: a calm man in a gray coat asks you to press thirty switches, and a stranger behind the wall begs you to stop. You may know how that ended. We take the front off the machine and climb the stairs behind it: '
         'the tiny steps, the good cause, the borrowed responsibility, the door at 150 volts, and the one direct order that failed. With the archive that changed the story, and three sentences for your own life. '
         'The staircase is a picture, and the climb mixes details from several versions. The experiments and the numbers are documented, and scientists still argue about what they mean.')
TAGS = ['Milgram Experiment', 'Obedience', 'Psychology', 'Social Psychology', 'Authority', 'Famous Experiments', 'Human Behavior', 'Speaking Up', 'Documentary']
SOURCES = [
    ('The 1963 paper: ad, 4.50 dollars, 40 men, gray coat, the accountant, the rigged slips, 30 switches and their labels, 45 volts on the wrist, 26 of 40, 14 with nervous laughter, the businessman, the prods', 'https://www.psy.miami.edu/_assets/pdf/rpo-articles/milgram-1963.pdf'),
    ('Milgram in his own words: one in a thousand, grunt at 75 volts, protest at 120, demand at 150, an actor who gets no shock, who is responsible, 37 of 40, 36 of 40 joined the rebels', 'https://www.paulgraham.com/perils.html'),
    ('August 1961, prerecorded sounds, one version with 4 of 40 going on, criticism and defense of Milgram', 'https://en.wikipedia.org/wiki/Milgram_experiment'),
    ('The four sentences and the number who went on after each (none after the fourth), and the British test of one sentence at a time', 'https://chesterrep.openrepository.com/server/api/core/bitstreams/c64006b8-d98e-4531-a241-12308fc60209/content'),
    ('All versions together: 323 of 740 people, 43.6 percent, went to the end', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC3976349'),
    ('Belief: 367 of 656 fully believed in the shocks, and they were more likely to refuse; about 25 percent got a full oral debriefing', 'https://www.gwern.net/doc/sociology/2019-perry.pdf'),
    ('The recordings: off the script, sometimes 25 or more commands', 'https://www.discovermagazine.com/the-shocking-truth-of-the-notorious-milgram-obedience-experiments-1012'),
    ('Still resentful fifty years later, never told at the time', 'https://www.npr.org/2013/08/28/209559002/taking-a-closer-look-at-milgrams-shocking-obedience-study'),
    ('Eight experiments compared: disobedience was most likely at 150 volts, at the first demand to be released (Packer, 2008)', 'https://www.psychologicalscience.org/journals/perspectives/j.1745-6924.2008.00080.x/'),
    ('79 percent of those who passed 150 volts went to the end; 70 percent were ready to go on in the 2006 rerun', 'https://www.apa.org/news/press/releases/2008/12/replicating-milgram'),
    ('The 2006 rerun: 70 people, and one refusing stranger changed little (63 against 70 percent)', 'https://ethics.moe.edu.tw/files/resource/teach/%E6%95%99%E5%AD%B8%E8%A7%80%E6%91%A9/104-01/B008/%E7%89%B9%E8%89%B2%E8%AA%B2%E7%A8%8B%E4%BA%8C/(d)Replicating%20Milgram.pdf'),
    ('The man from Holland at 255 volts', 'https://www.scientificamerican.com/blog/observations/rethinking-the-infamous-milgram-experiment-in-authoritarian-times/'),
    ('Key, shock and beep: under orders the delay felt longer (Caspar and others, 2016), and why it is no excuse', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4791480/'),
    ('The French game show: 460 volts, 81 percent in the main version', 'https://bps.org.uk/research-digest/friendly-conscientious-people-are-more-prone-destructive-obedience'),
    ('The French game show: 80 contestants, host, audience', 'https://bigthink.com/technology-innovation/yes-television-can-make-you-evil/'),
    ('Poland: 80 people, ten buttons, 90 percent', 'https://www.eurekalert.org/news-releases/573249'),
    ('The telephone order: 21 of 22 nurses, twice the maximum, an invented drug (Hofling, 1966)', 'https://en.wikipedia.org/wiki/Hofling_hospital_experiment'),
    ('The second test: 2 of 18, with a known drug and colleagues to ask (Rank and Jacobson, 1977)', 'https://www.simplypsychology.org/hofling-obedience.html'),
    ('United 173: 189 on board, ten deaths, the fuel hint, the training that followed', 'https://www.faa.gov/lessons_learned/transport_airplane/accidents/N8082U'),
    ('Concerned, uncomfortable, safety: a US health agency teaches the three steps', 'https://www.ahrq.gov/teamstepps-program/curriculum/mutual/tools/cus.html'),
    ('The machine stands in the National Museum of Psychology in Akron, Ohio', 'https://www.uakron.edu/im/news/one-of-a-kind-national-museum-for-psychology-to-open-june-27'),
]
N = Script([
    ('open1', 'Press the *switch.*|Never mind the man *begging* you to stop.', None, .35),
    ('open2', "It's only|*one more.*", None, .30),
    ('open3', 'In 1961, forty ordinary men|sat down at this *machine.*', 'In nineteen sixty-one, forty ordinary men sat down at this machine.', .30),
    ('open4', '*Most* of them|went all the way up.', None, .35),
    ('open5', 'You may know that part.|Most textbooks *stop* there.', None, .30),
    ('open6', 'But one *order* in this story|went completely wrong.', None, .30),
    ('open7', 'When scientists ran it again,|*not one person* obeyed it.', None, .40),
    ('open8', 'So if it was not the order...|what was *pushing* them?', None, .35),
    ('open9', "Let's take off the *front,*|and climb.", None, .60),

    ('job1', 'It starts with an *ad* in the paper.|People wanted, for a test about *memory.*', None, .30),
    ('job2', 'Yale University.|*Four and a half dollars.*', None, .30),
    ('job3', 'The money is yours just for *coming.*|Whatever happens.', None, .35),
    ('job4', 'A man in a gray *coat* is waiting.|Calm. A little stern.', None, .30),
    ('job5', 'And another volunteer. An *accountant.*|Forty-seven. Easy to like.', None, .30),
    ('job6', 'You both draw a slip of paper.|You are the *teacher.*', None, .30),
    ('job7', 'Look at *his* slip.|It says teacher, too.', None, .35),
    ('job8', 'They strap him to a chair|in the *next room.*', None, .30),
    ('job9', 'And you sit down|in front of *this.*', None, .50),

    ('pan1', '*Thirty switches.*|Fifteen volts. Thirty. Forty-five.', None, .30),
    ('pan2', 'Slight shock. Strong shock.|*Danger.*', None, .30),
    ('pan3', 'And above the last two,|only three letters. *X. X. X.*', 'And above the last two, only three letters. X, X, X.', .35),
    ('pan4', "To show you it's real,|you get one *yourself.* On the wrist.", None, .30),
    ('pan5', 'Every wrong answer from him|is one switch *higher.*', None, .30),
    ('pan6', 'Before the test, *psychiatrists* were asked:|how many people will go to the end?', None, .30),
    ('pan7', 'Maybe *one*|in a *thousand.*', None, .40),
    ('pan8', 'It was *twenty-six.*|Out of forty.', None, .60),

    ('st1', 'So. Behind the switches,|there is a *staircase.*', None, .30),
    ('st2', 'Thirty steps.|And every step is *tiny.*', None, .30),
    ('st3', 'Nobody asks you|for four hundred and fifty *volts.*', None, .30),
    ('st4', 'They ask you for fifteen *more*|than a minute ago.', None, .35),
    ('st5', 'Step five.|Behind the wall, he *grunts.*', None, .30),
    ('st6', 'Step eight.|Now he *complains.* Loudly.', None, .30),
    ('st7', 'And this is where|the stairs get *clever.*', None, .30),
    ('st8', 'If the next step is wrong,|then what was the *last* one?', None, .40),
    ('st9', 'So you turn around,|and look at the man in the *coat.*', None, .60),

    ('co1', 'He never *shouts.*|He has four sentences, written in advance.', None, .30),
    ('co2', 'Number one.|"*Please* continue."', 'Number one. Please continue.', .30),
    ('co3', 'Number two. "The *experiment*|requires that you continue."', 'Number two. The experiment requires that you continue.', .35),
    ('co4', 'Listen closely. *He* wants nothing.|The *science* does.', None, .30),
    ('co5', 'And science is good.|You came here to *help.*', None, .35),
    ('co6', 'In Britain, researchers tested the sentences|*one by one,* on a nasty online task.', None, .30),
    ('co7', 'Number two|carried people the *furthest.*', None, .30),
    ('co8', 'And the one that did *worst?*|That one is waiting at the top.', None, .45),
    ('sw1', "But don't think|these people *enjoyed* it.", None, .30),
    ('sw2', 'They sweated. They shook.|*Fourteen* of the forty broke into nervous laughter.', None, .35),
    ('sw3', 'One businessman walked in|*smiling.*', None, .30),
    ('sw4', 'Twenty minutes later,|he was a *"twitching, stuttering wreck."*', 'Twenty minutes later, he was a twitching, stuttering wreck.', .35),
    ('sw5', '"Oh God,|let\'s *stop* it."', "Oh God, let's stop it.", .35),
    ('sw6', 'That is what he *said.*|And he pressed the next one.', None, .35),
    ('sw7', 'Everything in him said no.|Except his *hand.*', None, .60),

    ('re1', 'Then another man|asks the *big* question.', None, .30),
    ('re2', '"Who\'s going to take|the *responsibility?*"', "Who's going to take the responsibility?", .30),
    ('re3', '"*I\'m* responsible," says the coat.|"Continue, please."', "I'm responsible, says the coat. Continue, please.", .40),
    ('re4', 'Did you *feel* that?|Something heavy just left your shoulders.', None, .40),
    ('br1', 'In 2016, scientists went looking|for that feeling. In the *brain.*', 'In twenty sixteen, scientists went looking for that feeling. In the brain.', .30),
    ('br2', 'Two students. If you press this key,|the other one gets a *real* shock.', None, .30),
    ('br3', 'Sometimes you *choose.*|Sometimes, somebody orders you.', None, .30),
    ('br4', 'After every press, there was a *beep.*|How long did it take to come?', None, .30),
    ('br5', 'Under orders,|the beep felt *further away.*', None, .30),
    ('br6', 'As if your finger|and what it *did* had drifted apart.', None, .35),
    ('br7', "A small study. And it's no *excuse,*|the authors say.", None, .40),
    ('ch1', 'Milgram had already made|that gap *wider.*', None, .30),
    ('ch2', 'In one version, you only *read* the words.|Somebody else presses.', None, .30),
    ('ch3', '*Thirty-seven* out of forty|stayed to the end.', None, .35),
    ('ch4', 'The one who reads|points at the one who *presses.*', None, .25),
    ('ch5', 'The one who presses|points at the *coat.*', None, .25),
    ('ch6', 'And the coat|points at the *experiment.*', None, .60),

    ('tv1', "But that was *long* ago.|We're smarter now. Right?", None, .30),
    ('tv2', 'France, 2010. *Lights.* Music.|A new game show.', 'France, twenty ten. Lights. Music. A new game show.', .30),
    ('tv3', 'Wrong answer? You shock|the other *player.*', None, .30),
    ('tv4', 'He begs. And the audience|wants you to *go on.*', None, .30),
    ('tv5', 'No professor. No science.|Only a *host* with a microphone.', None, .30),
    ('tv6', 'In the main version,|*eighty-one percent* went to the end.', None, .35),
    ('tv7', 'Then *Poland.* Eighty people,|and a machine with ten buttons.', None, .25),
    ('tv8', '*Nine out of ten*|pressed the last one.', None, .35),
    ('tv9', 'The show was fake.|So was all the *pain.*', None, .30),
    ('tv10', "The coat isn't magic.|It only has to fit the *room.*", None, .60),

    ('fa1', "So that's the legend.|Now open the box *all the way.*", None, .40),
    ('fa2', "There's *nothing* in it.", None, .35),
    ('fa3', 'A lamp. A needle.|Something that *buzzes.*', None, .30),
    ('fa4', 'And the man behind the wall|was an *actor.*', None, .30),
    ('fa5', 'By one later count, only *one in four*|got the whole truth in the lab.', None, .30),
    ('fa6', 'One man was still angry|*fifty years* later.', None, .45),
    ('ar1', 'And then somebody went down|into Milgram\'s *archive.*', "And then somebody went down into Milgram's archive.", .30),
    ('ar2', 'Old paper. Old *tapes.*|And they told a different story.', None, .30),
    ('ar3', 'The coat *left* his script.|Some people were pushed more than twenty times.', None, .30),
    ('ar4', 'About *four in ten* were not sure|the shocks were real.', None, .30),
    ('ar5', 'And the ones who fully *believed* it?|They were *more* likely to refuse.', None, .40),
    ('ar6', 'And that famous number?|It came from *one* version. He ran more than twenty.', None, .30),
    ('ar7', 'In one, nearly everybody went on.|In another, *one* in forty did.', None, .30),
    ('ar8', 'Put them all together...', None, .20),
    ('ar9', 'and *most people*|said *no.*', None, .60),

    ('do1', 'So where|is the *way out?*', None, .30),
    ('do2', 'One scientist put eight versions|*side by side,* and looked for the exit.', None, .30),
    ('do3', "It isn't where|the screams get *worse.*", None, .30),
    ('do4', "It's down here. *Step ten.*|A hundred and fifty volts.", None, .35),
    ('do5', 'Up to here, the man complained.|Now he says something *else.*', None, .30),
    ('do6', '"Let me *out.*"', 'Let me out.', .45),
    ('do7', "He thinks it wasn't the *pain*|that made people stop.", None, .25),
    ('do8', "It was the man's *right*|to leave.", None, .40),
    ('do9', 'But walk *past* that door...', None, .20),
    ('do10', 'and in one version, *four out of five*|went all the way up.', None, .40),
    ('do11', 'The exit is near the *bottom.*|And you pass it early.', None, .60),

    ('or1', 'And at the very top,|the *last* of the four sentences.', None, .35),
    ('or2', 'Two hundred fifty-five volts.|A man from *Holland* pushes back his chair.', None, .30),
    ('or3', '"Please continue." *No.*|"The experiment requires it." *No.*', 'Please continue. No. The experiment requires it. No.', .35),
    ('or4', 'And then|comes the *order.*', None, .25),
    ('or5', '"You have|*no other choice.*"', 'You have no other choice.', .45),
    ('or6', '"I *do* have a choice," he says.|"Why *don\'t* I have a choice?"', "I do have a choice, he says. Why don't I have a choice?", .30),
    ('or7', '"I came here|on my own *free will.*"', 'I came here on my own free will.', .40),
    ('ru1', '*Forty-five years* later,|scientists built a new machine.', None, .25),
    ('ru2', '*Seventy* people sat down.|Most of them were ready to go on. Again.', None, .30),
    ('ru3', 'But some kept refusing,|until they heard sentence *four.*', None, .30),
    ('ru4', 'How many of them|*obeyed?*', None, .40),
    ('ru5', '*Zero.*', None, .50),
    ('ru6', 'Fair enough. By then,|they had already said no *three* times.', None, .30),
    ('ru7', 'But remember *Britain,*|with one sentence at a time?', None, .25),
    ('ru8', 'The order did *worst*|there, too.', None, .35),
    ('ru9', 'An order wakes you *up.*', None, .25),
    ('ru10', 'A good cause|lets you *sleep.*', None, .40),
    ('ru11', "Some psychologists now say:|these people weren't *soldiers.*", None, .25),
    ('ru12', 'They were *helpers.*|On the wrong side of the wall.', None, .60),

    ('nu1', 'An American hospital,|sixty years ago. The *phone* rings.', None, .30),
    ('nu2', 'A doctor she has never met|wants a patient to get a *drug.*', None, .30),
    ('nu3', '*Twice* the maximum|on the label.', None, .30),
    ('nu4', '*Twenty-one*|of twenty-two nurses went to give it.', None, .30),
    ('nu5', 'Somebody stopped them at the door.|The doctor and the drug were *invented.*', None, .40),
    ('nu6', 'Eleven years later,|others tried it *again.*', None, .25),
    ('nu7', 'With a drug the nurses *knew,*|and colleagues they could *ask.*', None, .30),
    ('nu8', '*Two*|out of eighteen.', None, .35),
    ('nu9', 'Again, a voice on the phone.|But nobody was *alone* with it.', None, .60),

    ('tw1', 'Milgram|had seen that, *too.*', None, .25),
    ('tw2', 'He put two more teachers|at your table. Both were *actors.*', None, .30),
    ('tw3', 'The first one gets up.|Then the *second.*', None, .30),
    ('tw4', 'And *thirty-six* out of forty|got up with them.', None, .35),
    ('tw5', 'But careful. In the newer test,|*one* stranger saying no changed very little.', None, .30),
    ('tw6', 'One looks *strange.*|Two look like a *door.*', None, .60),

    ('air1', 'And sometimes, there is no order at all.|Only *silence.*', None, .30),
    ('air2', 'December 1978.|A plane is circling near *Portland.*', 'December, nineteen seventy-eight. A plane is circling near Portland.', .30),
    ('air3', 'The captain is busy|with the landing *gear.*', None, .30),
    ('air4', 'His engineer sees the *fuel.*|Fifteen more minutes, he says, will run us really low.', None, .35),
    ('air5', "That's not a warning.|That's a *hint.*", None, .35),
    ('air6', 'The engines *run dry.*|A hundred and eighty-nine people on board. Ten die.', None, .50),
    ('air7', 'The report said: the crew never got|their worry *across* to him.', None, .30),
    ('air8', 'So airlines began to train it.|How to *speak up* to the boss.', None, .30),
    ('air9', 'And today, American hospitals learn|*three steps* for it.', None, .30),
    ('air10', '"I am *concerned.* I am *uncomfortable.*|This is a *safety* issue."', 'I am concerned. I am uncomfortable. This is a safety issue.', .40),
    ('air11', 'Not rude. Not heroic.|Just *louder* than a hint.', None, .60),

    ('you1', "You'll never see|this machine at *your* job.", None, .30),
    ('you2', "But maybe you'll *hear* it.", None, .30),
    ('you3', '"It\'s just|a *small* thing."', "It's just a small thing.", .30),
    ('you4', '"It\'s for|the *team.*"', "It's for the team.", .30),
    ('you5', '"Don\'t worry.|I\'ll take the *blame.*"', "Don't worry. I'll take the blame.", .30),
    ('you6', '"Nobody *else*|has a problem with it."', 'Nobody else has a problem with it.', .35),
    ('you7', 'If you hear two of those together,|look *down.*', None, .30),
    ('you8', 'You may be standing|on *step ten.*', None, .40),
    ('you9', 'So pick your last switch|*before* you touch the first.', None, .30),
    ('you10', 'Say it out loud. Boring words.|"I\'m not *comfortable* with this."', "Say it out loud. Boring words. I'm not comfortable with this.", .30),
    ('you11', 'Then ask the person next to you.|"Are *you?*"', 'Then ask the person next to you. Are you?', .60),

    ('end1', 'The machine still *exists.*|It stands in a museum, in Ohio.', None, .30),
    ('end2', 'It never shocked|*anybody.*', None, .35),
    ('end3', 'It never even had to.', None, .35),
    ('end4', 'The calm man in the coat|had *four sentences.*', None, .30),
    ('end5', 'He had no hand|on the *switch.*', None, .45),
    ('end6', 'For that,|he needed *yours.*', None, .60),
])
LINES = N.lines
CHAPTERS = {N(k): v for k, v in dict(open1='Press the switch', job1='An ad in the paper', pan1='The panel', st1='Behind the switches: a staircase', co1='Four calm sentences', re1='Who takes the responsibility',
                                     tv1='The game show', fa1='The empty box', ar1='What the archive says', do1='The door at step ten', or1='The order', ru1='Forty-five years later', nu1='The phone rings', tw1='Two empty chairs',
                                     air1='A hint is not a warning', you1='The machine at your job', end1='Your hand').items()}
ENDING = 3.4


# --- tools of this film --------------------------------------------------------------------
SHOT = {}
MARK = dict(coat=M.COAT, you=M.YOU, him=M.HIM)


def shot(*keys):
    """One drawing for one line, or for a few lines that belong together."""
    def put(fn):
        for k in keys:
            SHOT[N(k)] = fn
        return fn
    return put


def draw(f):
    SHOT[f.i](f, f.since(f.i))


def on(f, key):
    return f.i >= N(key)


def wash(f, low, mid, high, glow=None, y=(-9, 0, 9)):
    """A plain coloured room of light for close-ups. glow: (x, y, radius, colour, strength)."""
    f.sky([(y[0], low), (y[1], mid), (y[2], high)])
    if glow:
        with f.world() as p:
            p.lamp(*glow[:4], glow[4])


def rays(p, x, y, r, colour, a=.08, n=14, turn=0.):
    for k in range(n):
        t = 2 * math.pi * k / n + turn
        p.poly([(x, y), (x + r * math.cos(t), y + r * math.sin(t)), (x + r * math.cos(t + math.pi / n), y + r * math.sin(t + math.pi / n))], colour, a)


def say(f, x, y, text, k=1., tone='#fff6e2', ink=(.10, .06, .16), size=60, tail=(0, -1), dx=0, dy=0, turn=0.):
    """A cut-paper speech card at a world point; tail is the direction to the mouth. text may have lines split by a slash."""
    if k <= 0 or f.clean:
        return
    sx, sy = f.px(x, y)
    s, c, rows = f.s, f.s.c, text.split('/')
    w, h = max(s.width(r, size) for r in rows) + 70, size * 1.22 * len(rows) + 34
    u = .6 + .4 * eo(k) + .06 * math.sin(min(1, k) * math.pi)
    c.save()
    c.translate(sx + dx, sy + dy)
    c.rotate(math.radians(turn))
    c.scale(u, u)
    for off, colour, a in ((9, (0, 0, 0), .35), (0, col(tone)[:3], 1.)):
        c.set_source_rgba(*colour, a * cl(k * 2))
        c.new_path()
        bx, by = tail[0] * w * .30, -tail[1] * h * .46
        c.move_to(bx - 24, by * .9 + off)
        c.line_to(bx + 26, by * .9 + off)
        c.line_to(bx + tail[0] * 34, by + (-tail[1]) * 52 + off)
        c.close_path()
        c.fill()
        c.rectangle(-w / 2, -h / 2 + off, w, h)
        c.fill()
    for n, row in enumerate(rows):
        s.text(row, 0, -h / 2 + 17 + size * (1.0 + 1.22 * n), size, ink, cl(k * 2), outline=0, shadow=False)
    c.restore()


def stamp(f, text, x, y, size=110, colour=M.CORAL, k=1., turn=-7, dx=0, dy=0):
    """A rubber stamp slammed on the picture."""
    if k <= 0 or f.clean:
        return
    sx, sy = f.px(x, y)
    s, c = f.s, f.s.c
    u = 1 + 1.1 * (1 - eo(k))
    c.save()
    c.translate(sx + dx, sy + dy)
    c.rotate(math.radians(turn))
    c.scale(u, u)
    w = s.width(text, size)
    s.pill(-w / 2 - 36, -size * .80, w + 72, size * 1.40, (.08, .03, .12), .80 * cl(k * 2), 10)
    c.rectangle(-w / 2 - 24, -size * .68, w + 48, size * 1.16)
    c.set_source_rgba(*col(colour)[:3], cl(k * 2))
    c.set_line_width(8)
    c.stroke()
    s.text(text, 0, size * .34, size, col(colour)[:3], cl(k * 2), outline=0, shadow=False)
    c.restore()


def volts(f, n, live=False):
    """The counter at the top right: where you stand on the staircase."""
    m = max(1, int(n))
    f.hud(f'SWITCH {m} OF 30', f'{15 * m} V', '', colour=mix_hex(M.heat(m), '#ffffff', .12), live=live)


def motes(f, n=30, seed=4, tone=(1, .85, .6), a=.4):
    r = np.random.default_rng(seed)
    for u, v, w, q in r.random((n, 4)):
        f.s.dot((u * W + 50 * math.sin(f.t * .3 + 9 * q)) % W, (v * H - f.t * (8 + 20 * w)) % H, 1.4 + 2.8 * q, tone, a * (.3 + .7 * abs(math.sin(f.t * .8 + 20 * w))))


def coatman(p, x, y, h=6.1, **k):
    k = dict(dict(top=M.COAT, legs='#4a4a5a', hair='#5a3a30', wear='coat', tie='#2a2a44', glasses=True), **k)
    M.man(p, x, y, h, **k)


def floor(p, y, tone='#3a2350', edge='#7a5a94', deep=30, half=90):
    p.box(-half, y - deep, half, y, p.shade(0, y, 0, y - min(deep, 9), [(0, tone), (1, M.tint(tone, .35))]))
    p.line([(-half, y), (half, y)], edge, .10)


def clip_board(p, x, y, turn=0., s=1.):
    with p.at(x, y, turn, s):
        p.box(-1.5, -2.0, 1.5, 2.0, '#a87444', edge='#54301f', ew=.08, r=.1)
        p.box(-1.3, -1.8, 1.3, 1.6, M.PAPER)
        p.box(-.5, 1.6, .5, 2.15, '#c3ced8', edge='#4c5a66', ew=.05)


# --- 0:00 the last switch ----------------------------------------------------------------------
def top_landing(f, cam, reach=1., shout=1., pulse=1., him=True):
    """The upper end of the staircase, with the wall of the next room cut open."""
    f.view(*cam)
    f.sky([(-60, '#07040d'), (60, '#1a0a20')])
    f.art(M.shaft(), tone=(1.25, .72, .85))
    M.stairs(f, 29 + .5 * pulse)
    x30, y30 = M.on_step(30)
    with f.world() as p:
        p.lamp(x30, y30 + 6, 17, (1, .14, .22), .30 + .14 * pulse)
        # the cell behind the wall
        p.box(92.4, y30 - 1.4, 112, y30 + 13.5, '#a8927a', edge='#e0cda8', ew=.14)
        p.box(93.8, y30, 112, y30 + 12.2, p.shade(0, y30 + 12, 0, y30, [(0, '#5a1f30'), (1, '#9a3a40')]))
        for q in np.arange(93.8, 112, 1.9):
            p.line([(q, y30), (q, y30 + 12.2)], '#4a1a2a', .06)
        for q in np.arange(1.9, 12, 1.9):
            p.line([(93.8, y30 + q), (112, y30 + q)], '#4a1a2a', .06)
        p.box(90.05, y30 - .3, 92.4, y30, '#8e78a8')
        p.box(92.4, y30 - 24, 114, y30 - 1.4, p.shade(0, y30, 0, y30 - 9, [(0, '#4a1830'), (1, '#1a0a18')]))
        if him:
            M.strapped(p, 100.2, y30, -1, shout, f.t, h=6.0)
            for k in range(4):
                u = (f.t * 1.3 + k / 4) % 1
                p.c.new_path()
                p.c.arc(98.9, y30 + 5.0, .8 + 4.2 * u, 2.55, 3.75)
                p._fill(None, (1 - u) * .9 * shout, '#ffd9a8', .16)
        # the last lever, as tall as you
        lx = x30 + .95
        p.box(lx - .55, y30, lx + .55, y30 + 2.7, '#e9e2cf', edge='#6a7f8a', ew=.08, r=.12)
        M.words(p, 'XXX', lx, y30 + .6, .95, '#b81f36', fit=.86)
        tip = (lx - .55 + .9 * reach, y30 + 4.7)
        p.line([(lx, y30 + 2.5), tip], '#39434d', .42)
        p.line([(lx, y30 + 2.5), tip], '#d5dde4', .30)
        M.lamp(p, *tip, .40, (1, .20, .28), .55 + .45 * math.sin(f.t * 9))
        M.man(p, x30 - .75, y30, 5.9, near=(tip[0] - .2, tip[1] - .1), far=(tip[0] - .25, tip[1] - .45), lean=5, nod=8, step=.25)
        cx, cy = M.on_step(28)
        coatman(p, cx - .3, cy, 6.3, near=(cx + 1.3, cy + 3.6), far=(cx + 1.1, cy + 3.3))
        clip_board(p, cx + 1.3, cy + 3.9, -14, .42)


@shot('open1')
def s_open1(f, t):
    k = ss(t / 3.2)
    top_landing(f, (mix(93.6, 92.0, k), mix(37.7, 38.0, k), mix(72, 85, k)), reach=.35 + .1 * math.sin(f.t * 5))
    f.bloom(.7, 168)
    f.big(0, 'PRESS IT', 200, 190, WHITE, delay=-.4)


@shot('open2')
def s_open2(f, t):
    f.view(85.2, 6.3, 118 + 8 * t, 500)
    k = f.k(f.i, .45, .18)
    f.sky([(-20, '#120a1c'), (30, '#1c1230')])
    M.front(f, 29, press=(30, k))
    with f.world() as p:
        p.lamp(88.5, 8.3, 7, (1, .16, .24), .5 * k)
        M.palm(p, 88.35, mix(4.6, 5.6, k), 62, 1.25)
    f.bloom(.6, 185)
    f.veil('#ff2f4a', .20 * k * math.exp(-3 * max(0, t - .5)))
    f.big(f.i, 'ONE MORE', 190, 170, M.CORAL, delay=.05)


def crowd_of_forty(p, f, lit=0, y=-14, step=0., order=None):
    """Forty men in a row, looking up at the machine. lit: how many carry a red light."""
    for n in range(40):
        x = -7 + n * 2.72
        r = np.random.default_rng(n + 5)
        up = (order[n] if order is not None else n) < lit
        tone = ('#b8794a', '#5f7f9a', '#8a6a9a', '#6a8a6a', '#a85a5a')[n % 5]
        M.man(p, x, y + 1.0 * (n % 2), 8.4 + .9 * r.random(), top=tone if not up else '#ff4a56', legs='#2c2440' if not up else '#6a1428', hair=('#2a1a20', '#6a4a34', '#8a8078', '#3a2a24')[n % 4], face=1 if n < 20 else -1,
              wear=('suit', 'shirt', 'sweater')[n % 3], tie='#2a2a44', nod=-14, bald=n % 9 == 4, step=step * math.sin(f.t * 6 + n))
        if up:
            p.lamp(x, y + 4, 4.5, (1, .2, .26), .38)


@shot('open3')
def s_open3(f, t):
    k = ss(t / 3.8)
    f.view(46, mix(1.5, 3.4, k), mix(25, 18.4, k), 545)
    wash(f, '#1c1026', '#4a2c5c', '#1a1028', y=(-30, 5, 50))
    M.front(f, 0, name=False)
    with f.world() as p:
        floor(p, -12, '#4a2c5c', half=140)
        crowd_of_forty(p, f, y=-13.6)
    f.bloom(.5, 190)
    f.big(f.i, '1961', 175, 170, GOLD, delay=.2)


@shot('open4')
def s_open4(f, t):
    k = f.k(f.i, .0, 1.2)
    lit = 30.2 * k
    f.view(mix(18, 74, k), 5.8, 50, 540)
    f.sky([(-30, '#120a1c'), (50, '#1c1230')])
    M.front(f, lit)
    f.bloom(.8, 175)
    f.big(f.i, 'ALL THE WAY UP', 175, 140, M.CORAL, delay=.5)
    volts(f, max(1, lit))


@shot('open5')
def s_open5(f, t):
    f.view(0, 0, 92 + 3 * t, 545)
    wash(f, '#2a1408', '#8a5030', '#3a1c10', (0, 1.5, 11, (1, .82, .5), .5), (-6, 0, 6))
    turn = f.k(f.i, 1.25, .7)
    with f.world() as p:
        p.poly([(-7.9, -3.9), (7.9, -3.9), (7.5, 3.5), (-7.5, 3.5)], '#7a1f2c', edge='#3a0c14', ew=.12)
        for s in (-1, 1):
            for q in range(5):
                p.poly(curve([(0, -3.45 + .05 * q), (s * 3.6, -3.2 + .05 * q), (s * 7.2, -3.5 + .05 * q), (s * 6.9, 3.2 + .05 * q), (s * 3.5, 3.5 + .05 * q), (0, 3.2 + .05 * q)], 6), '#fbf4e2' if q % 2 else '#e4d6b8')
        M.words(p, 'OBEDIENCE', -3.7, 2.35, .82, '#4a2030')
        M.small_machine(p, -3.7, -.35, 1.35, 1.)
        for n in range(6):
            p.line([(-6.4, -1.0 - .38 * n), (-1.0 - 1.4 * (n == 5), -1.0 - .38 * n)], '#8a7a8a', .09)
        M.words(p, '65%', 3.6, .75, 2.1, '#c22b3c')
        for n in range(7):
            p.line([(1.0, .2 - .40 * n), (6.3 - .9 * (n % 3), .2 - .40 * n)], '#8a7a8a', .09, 1 - .9 * turn * (n > 1))
        if turn > 0:                                             # the page ends too early
            p.box(.9, -2.7, 6.5, -.45, '#fbf4e2', turn)
            M.words(p, 'THE END', 3.6, -1.9, 1.15, '#4a2030', turn)
    f.bloom(.4, 200)
    f.big(f.i, 'THE TEXTBOOK STORY', 160, 120, WHITE)


def plates(p, f, words4, broken=None, k=1., y=0., lit=(1, 1, 1, 1), gap=3.1):
    """The four sentences as glowing glass plates, one above the other."""
    for n, text in enumerate(words4):
        yy = y + (1.5 - n) * gap
        a = lit[n]
        tone = M.ICE if n != 3 else M.CORAL
        tilt, dy = 0., 0.
        if broken is not None and n == 3:
            tilt, dy = -9 * broken, -.7 * broken
        with p.at(0, yy + dy, tilt):
            p.lamp(0, 0, 9, tone, .30 * a)
            p.box(-8.4, -1.12, 8.4, 1.12, '#1c1030', edge=mix_hex('#4a3a66', tone, a), ew=.13, r=.25)
            p.disc(-7.3, 0, .68, mix_hex('#2a1c40', tone, a))
            M.words(p, str(n + 1), -7.3, -.42, 1.15, '#140c24')
            M.words(p, text, .7, -.42, 1.15, mix_hex('#5a4a76', '#ffffff', a), fit=13.6)


FOUR = ('PLEASE CONTINUE', 'THE EXPERIMENT REQUIRES THAT YOU CONTINUE', 'IT IS ESSENTIAL THAT YOU CONTINUE', 'YOU HAVE NO OTHER CHOICE')


@shot('open6')
def s_open6(f, t):
    f.view(0, 0, 66 + 3 * t, 575)
    wash(f, '#0d0718', '#2c1a45', '#0d0718', y=(-8, 0, 8))
    k = f.k(f.i, 1.35, .25)
    spark = k > .2 and math.sin(f.t * 47) > .1
    with f.world() as p:
        for x in (-10.2, 10.2):
            p.box(x - .5, -9, x + .5, 9, '#5a3a74', edge='#170c26', ew=.1)
        plates(p, f, FOUR, broken=k, y=.75, gap=2.65, lit=(.75, .75, .75, 1. if k < .2 else (.55 if spark else .15)))
    f.burst(-8, -3.6, f.q[f.i][0] + 1.4, 40, 11, M.AMBER, .10, .8, 4, 14, up=False)
    f.bloom(.8, 160)
    f.big(f.i, 'ONE OF THEM BREAKS', 130, 110, GOLD, delay=1.35)


@shot('open7')
def s_open7(f, t):
    f.view(0, 4.2, 74 + 2.5 * t, 590)
    wash(f, '#8a98b8', '#c4cfdd', '#9fb0cc', y=(-3, 4, 14))
    go = f.k(f.i, .7, 1.8)
    with f.world() as p:
        p.box(-30, -12, 30, 0, p.shade(0, 0, 0, -8, [(0, '#9aa8c2'), (1, '#5a6684')]))
        for x in range(-14, 15, 7):
            p.box(x - 2.6, 1.4, x + 2.6, 10.4, p.shade(0, 10, 0, 1, [(0, '#a8c4e0'), (1, '#dbe8f0')]), edge='#8a9ab4', ew=.16)
            p.line([(x, 1.4), (x, 10.4)], '#8a9ab4', .10)
        M.desk(p, 0, 0, 5.4, 2.45, '#7a8aa4')
        M.small_machine(p, 0, 2.45, 1.35, .3)
        for n in range(6):
            s = 1 if n % 2 else -1
            x0 = s * (3.0 + (n // 2) * 1.4)
            x = x0 + s * (4.2 + .9 * n) * max(0, go * 1.25 - .05 * n)
            M.man(p, x, -.5 * (n // 2), 5.7, top=('#4a7fae', '#d0705a', '#5f9a7e', '#b8904a', '#8a6aa8', '#58626e')[n], legs='#2c3448', hair=('#2a1a20', '#b88a4a', '#5a3a2a', '#1a1418', '#8a4a2a', '#8a8078')[n], face=s, step=.8 * math.sin(f.t * 9 + n) * (.02 < go < 1), long=n in (1, 4), wear=('sweater', 'dress', 'shirt')[n % 3])
    f.bloom(.35, 215)
    f.big(f.i, 'NOT ONE PERSON', 175, 140, M.CORAL, delay=1.1)


@shot('open8')
def s_open8(f, t):
    f.view(.6, 4.2, 78 + 4 * t, 580)
    wash(f, '#0a0612', '#33204f', '#0a0612', y=(-6, 3, 13))
    push = .5 + .5 * math.sin(f.t * 5.5)
    with f.world() as p:
        for n, (y, r) in enumerate(((1.6, 1.8), (4.6, 2.4), (8.0, 1.9))):
            M.cog(p, -12.4, y, r * 1.2, f.t * 60 * (-1) ** n, '#7d4f92')
        for n, y in enumerate((1.3, 3.1, 4.9)):                     # four rods that push from behind
            e = -.40 + .35 * push + y * math.tan(math.radians(6 + 4 * push)) - (.30 if n == 0 else 0)
            p.box(-11, y - .30, e - .5, y + .30, p.shade(0, y + .3, 0, y - .3, [(0, '#dfe7ee'), (1, '#5a6674')]), edge='#241338', ew=.05)
            p.box(-9.6, y - .62, -5.6, y + .62, '#a8623f', edge='#3a1c10', ew=.07, r=.1)
            p.box(e - .55, y - .55, e, y + .55, M.CORAL, edge='#5a1420', ew=.06, r=.12)
        p.box(-40, -12, 3.2, 0, p.shade(0, 0, 0, -8, [(0, '#5a3a74'), (1, '#170c26')]))
        p.line([(-40, 0), (3.2, 0)], '#a88ac0', .14)
        p.lamp(9, -3, 9, (1, .2, .28), .5)
        M.toggle(p, 8.2, 4.4, 2.3, .2 + .5 * push)
        M.lamp(p, 8.2, 8.7, .75, (1, .18, .26), .4 + .6 * push)
        p.line([(3.2, 0), (3.2, -9)], '#a88ac0', .10)
        M.man(p, .35 + .35 * push, 0, 6.6, lean=6 + 4 * push, near=(4.6, 5.6), far=(4.4, 4.0), step=.3)
    f.bloom(.6, 172)
    f.big(f.i, 'WHAT PUSHED THEM?', 170, 130, GOLD, delay=1.0)


@shot('open9')
def s_open9(f, t):
    k = f.k(f.i, .25, 1.3)
    M.inside(f, (46, 17.5, 16.6), 3, 1.)
    M.front(f, 0, dx=0, dy=78 * k ** 1.6)
    for x in range(-8, 100, 9):
        f.puffs(x, -13, 3, 5, 4, 1.6, '#cbb8dc', .30 * (0 < k < 1), rate=.9, seed=x + 20)
    f.bloom(.7, 170)


# --- the ad, the slips, the chair -----------------------------------------------------------------
@shot('job1')
def s_job1(f, t):
    f.view(0, 0, mix(80, 112, ss(t / 4.4)), 545)
    wash(f, '#4a2a18', '#a8683c', '#5a3420', y=(-6, 0, 6))
    with f.world() as p:
        for x in np.arange(-13, 14, 2.6):
            p.line([(x, -8), (x + .5, 8)], '#6a3c22', .06)
        with p.at(.3, 0, 3):
            p.box(-8.2, -5.6, 7.8, 5.4, '#e8e0cc', edge='#a89c80', ew=.06)
            r = np.random.default_rng(3)
            for c0 in range(4):
                for n in range(24):
                    x = -7.8 + 3.95 * c0
                    y = 4.9 - .42 * n
                    if 1 <= c0 <= 2 and -3.2 < y < 3.4:
                        continue
                    p.line([(x, y), (x + 3.3 - 1.2 * r.random() * (n % 5 == 4), y)], '#8a8478', .12)
            p.box(-3.95, -3.05, 3.75, 3.25, '#fffaf0', edge='#201633', ew=.16)
            M.words(p, 'PERSONS NEEDED', -.1, 2.05, 1.02, '#201633', fit=6.9)
            M.words(p, 'FOR A STUDY OF', -.1, .95, .80, '#201633', fit=6.4)
            M.words(p, 'MEMORY', -.1, -.75, 1.7, '#b81f36', fit=6.6)
            for n in range(4):
                p.line([(-3.4, -1.35 - .36 * n), (3.2 - .9 * (n == 3), -1.35 - .36 * n)], '#6a6272', .10)
        ring = f.k(f.i, 1.9, .7)
        if ring > 0:
            pts = [(.15 + 4.5 * math.cos(a), .05 + 3.7 * math.sin(a) + .2 * math.sin(3 * a)) for a in np.linspace(-.9, -.9 + 6.5 * ring, 60)]
            p.line(pts, '#e4304a', .16)
            M.palm(p, *pts[-1], 146, 1.0, 'press', arm=12)
    f.bloom(.35, 215)


def gothic(p, x, w, h, tower=False, tone='#8a7568'):
    dark = M.tint(tone, .62)
    p.box(x - w / 2, 0, x + w / 2, h, p.shade(x - w / 2, 0, x + w / 2, 0, [(0, dark), (.5, dark), (.52, tone), (1, tone)]))
    for k in range(int(w // 1.3)):
        p.box(x - w / 2 + k * 1.3 + .1, h, x - w / 2 + k * 1.3 + .8, h + .7, tone)
    for y in np.arange(1.2, h - 2.5, 4.2):
        for q in np.arange(x - w / 2 + 1.1, x + w / 2 - .6, 2.1):
            p.poly(curve([(q - .5, y), (q - .5, y + 1.9), (q, y + 2.7), (q + .5, y + 1.9), (q + .5, y)], 4), '#ffd98a' if (int(q * 3) + int(y)) % 3 else '#4a3a50', edge=dark, ew=.09)
    if tower:
        for s in (-1, 1):
            p.poly([(x + s * w / 2 - .5, h), (x + s * w / 2 + .5, h), (x + s * w / 2, h + 5)], tone)
        p.box(x - w * .3, h, x + w * .3, h + 4.5, tone)
        p.poly([(x - w * .3, h + 4.5), (x + w * .3, h + 4.5), (x, h + 9)], dark)
        p.disc(x, h - 2.0, 1.25, M.PAPER, edge=dark, ew=.16)
        p.line([(x, h - 2.0), (x, h - 1.1)], '#201633', .12)
        p.line([(x, h - 2.0), (x + .6, h - 2.2)], '#201633', .12)


@functools.lru_cache(None)
def campus():
    def paint(p):
        p.box(-44, -8, 44, 34, p.shade(0, 34, 0, 0, [(0, '#e8875a'), (.45, '#f6b878'), (1, '#fbe0ae')]))
        for x, w, h, tw in ((-30, 14, 13, 0), (-13, 9, 19, 1), (6, 18, 14, 0), (23, 10, 22, 1), (37, 12, 14, 0)):
            gothic(p, x, w, h, tw, '#a5826c' if tw else '#8f6f62')
        p.box(-44, -8, 44, 0, p.shade(0, 0, 0, -8, [(0, '#9a7a3a'), (1, '#3a2a18')]))
        p.poly([(-6, 0), (4, 0), (14, -8), (-20, -8)], '#d8c4a0')
        r = np.random.default_rng(5)
        for x, s in ((-38, 1.3), (-21, 1.0), (15, 1.1), (30, 1.2), (41, 1.4)):
            p.line([(x, -.6), (x + .2, 7 * s)], '#4a2c20', .7 * s)
            for _ in range(46):
                a, q = r.random() * 6.3, r.random() ** .5
                p.disc(x + 3.9 * s * q * math.cos(a), 8.6 * s + 3.3 * s * q * math.sin(a), .75 + .6 * r.random(), ('#d8542a', '#e8892a', '#b83a28', '#f0b040')[int(r.random() * 4)], .95)
        for _ in range(160):
            p.disc(-44 + 88 * r.random(), -7.5 * r.random(), .14 + .1 * r.random(), ('#d8542a', '#e8892a', '#b83a28')[int(r.random() * 3)])
    return Art(-44, -8, 44, 34, 26, paint, grain=.05, seed=4)


def leaves(f, n=22, seed=3):
    r = np.random.default_rng(seed)
    with f.world() as p:
        for a, b, c, d in r.random((n, 4)):
            u = (a + f.t * (.10 + .06 * b)) % 1
            x, y = f.cx + (c - .5) * 30 + 2.2 * math.sin(6 * u + 9 * d), f.cy + 10 - 20 * u
            with p.at(x, y, 360 * u * (1 + d), .30 + .2 * b):
                p.poly(curve([(-1, 0), (0, .55), (1, 0), (0, -.55)], 5), ('#d8542a', '#f0b040', '#b83a28')[int(3 * d)])


@shot('job2')
def s_job2(f, t):
    f.view(mix(-7, -1, ss(t / 3)), 3.4, 54, 620)
    f.sky([(0, '#fbe0ae'), (34, '#e8875a')])
    f.art(campus())
    x = mix(-9, -2.5, cl(t / 3.2))
    with f.world() as p:
        M.man(p, x, -1.3, 7.4, step=.8 * math.sin(f.t * 7), near=(x + 2.0, 4.0), face=1)
        M.man(p, 11, -.7, 5.8, top='#5a6a9a', wear='coat', face=-1, step=.6 * math.sin(f.t * 6), hat='fedora')
        k = f.k(f.i, 1.0, .3)
        with p.at(x + 3.4, 4.6 + .2 * math.sin(f.t * 5), 8, 1.05 * eo(k)):
            p.box(-1.9, -.85, 1.9, .85, '#b9d8a8', edge='#3f6a44', ew=.12)
            M.words(p, '$4.50', 0, -.46, 1.3, '#24502c')
    leaves(f)
    f.bloom(.45, 205)
    f.big(f.i, 'YALE UNIVERSITY', 165, 125, WHITE)


@shot('job3')
def s_job3(f, t):
    f.view(0, 0, 100 + 3 * t, 545)
    wash(f, '#3a1f14', '#8a5638', '#4a2a1a', (1, 2, 10, (1, .86, .55), .5), (-6, 0, 6))
    k = .35 + .65 * f.k(f.i, .0, .7)
    with f.world() as p:
        for n in range(4):                                        # four bills and two quarters, pushed across the desk
            with p.at(mix(12, -3.6 + 1.5 * n, eo(k - .06 * n)), 1.5 - .35 * n, 8 - 7 * n):
                p.box(-2.6, -1.15, 2.6, 1.15, '#a9cc9a', edge='#3f6a44', ew=.09)
                p.box(-2.35, -.92, 2.35, .92, None, edge='#5f8a5c', ew=.05)
                p.disc(0, 0, .70, '#86b07c', edge='#3f6a44', ew=.06)
                for s in (-1, 1):
                    M.words(p, '1', s * 1.9, -.32, .9, '#24502c')
        for n in range(2):
            q = f.k(f.i, .75 + .2 * n, .4)
            p.disc(3.6 + 1.6 * n if q > 0 else 40, mix(5, -.9 + .5 * n, eo(q)), .62, p.shade(3, 0, 5, -3, [(0, '#f7fbff'), (1, '#8c9aa6')]), edge='#5a6674', ew=.07)
        M.palm(p, mix(13, 6.2, eo(k)), 1.7, 188, 1.5, 'open', sleeve=M.COAT, flip=-1)
    f.bloom(.35, 210)
    stamp(f, 'YOURS. NO MATTER WHAT.', 0, -2.3, 92, M.MINT, f.k(f.i, 1.7, .2), -4)


@shot('job4')
def s_job4(f, t):
    f.view(-9.2 + .25 * t, 4.9, 118 + 5 * t, 600)
    M.scene(f, (f.cx, f.cy, f.z, 600), you=False, him=0)
    f.bloom(.4, 212)
    f.big(f.i, 'THE GRAY COAT', 165, 125, WHITE, delay=.4)


@shot('job5')
def s_job5(f, t):
    M.scene(f, (-2.6, 4.6, 104 + 3 * t, 595), you=False, him=0, coat_x=-10.4)
    x = mix(-9.0, -3.6, ss(t / 1.3))
    with f.world() as p:
        M.man(p, x, 0, 5.6, top=M.HIM, legs='#3a4450', hair='#6a5a50', wear='suit', tie='#8a3a3a', step=.7 * math.sin(f.t * 8) * (t < 1.25), near=(x + 1.2, 3.1), bald=True, grow=1.16)
        p.poly(curve([(x + .8, 2.7), (x + .9, 3.5), (x + 1.35, 3.6), (x + 1.8, 3.4), (x + 1.85, 2.7)], 5), '#5a4638')           # his hat in his hands
        p.line([(x + .5, 2.72), (x + 2.15, 2.68)], '#5a4638', .16)
        M.man(p, 1.9, 0, 5.8, face=-1, near=(.9, 3.6))
    f.bloom(.4, 212)
    f.big(f.i, 'THE OTHER VOLUNTEER', 165, 115, M.MINT, delay=.3)


def slips(f, t, mine, his):
    f.view(0, 0, 104 + 3 * t, 560)
    wash(f, '#4a2c5c', '#c08a5a', '#6a3c4a', (0, 0, 9, (1, .9, .65), .5), (-6, 0, 6))
    with f.world() as p:
        p.box(-12, -8, 12, -2.6, '#6d402c')
        p.line([(-12, -2.6), (12, -2.6)], '#c98a5a', .10)
        p.disc(0, -3.6, 3.0, '#000000', .35, squash=.12)            # a hat upside down as a bowl
        p.poly(curve([(-2.45, -1.0), (-2.1, -3.1), (-.9, -3.6), (0, -3.35), (.9, -3.6), (2.1, -3.1), (2.45, -1.0)], 6), p.shade(-2.4, 0, 2.4, 0, [(0, '#4a382c'), (.5, '#4a382c'), (.52, '#6a5444'), (1, '#6a5444')]), edge='#2e2018', ew=.07)
        p.poly([(-2.42, -1.2), (2.42, -1.2), (2.34, -1.85), (-2.34, -1.85)], '#c9694a')
        p.disc(0, -.85, 4.1, '#6a5444', edge='#2e2018', ew=.07, squash=.21)
        p.disc(0, -.82, 2.5, '#22160f', edge='#8a705c', ew=.07, squash=.21)
    for s, k, tone in ((-1, mine, M.YOU), (1, his, M.HIM)):
        with f.world() as p:
            x, y = s * mix(1.0, 4.3, eo(k[0])), mix(-1.0, 1.2, eo(k[0]))
            M.palm(p, x + s * 1.9, y - 1.4, 128 if s > 0 else 52, 1.1, 'hold', sleeve=tone, flip=-s)
            w = max(.05, abs(math.cos(math.pi * (1 - k[1]))))
            with p.at(x, y + .5, -5 * s, 1, sx=w):
                p.box(-2.2, -1.05, 2.2, 1.05, '#fffaf0', edge='#a89c80', ew=.06)
                if k[1] > .5:
                    M.words(p, 'TEACHER', 0, -.52, 1.45, '#201633' if s < 0 else '#c22b3c', fit=3.9)
                else:
                    p.line([(0, -1), (0, 1)], '#d8ccb0', .06)


@shot('job6')
def s_job6(f, t):
    slips(f, t, (f.k(f.i, .1, .6), f.k(f.i, 1.7, .35)), (f.k(f.i, .3, .6), 0))
    f.bloom(.4, 205)
    f.big(f.i, 'YOU: TEACHER', 165, 125, GOLD, delay=1.9)


@shot('job7')
def s_job7(f, t):
    slips(f, 3 + t, (1, 1), (1, f.k(f.i, .6, .35)))
    if t > .7:
        f.veil('#c22b3c', .20 * math.exp(-2.5 * (t - .7)))
    f.bloom(.4, 205)
    f.big(f.i, 'SO WAS HIS', 165, 135, M.CORAL, delay=.9)


@shot('job8')
def s_job8(f, t):
    M.scene(f, (mix(8, 13.8, ss(t / 1.4)), 4.7, mix(84, 104, ss(t / 1.4)), 590), you=False, him=0, coat=False)
    with f.world() as p:
        M.strapped(p, 15.4, 0, -1, .0, f.t, loose=t < .9)
        coatman(p, 12.0, 0, 6.1, near=(13.9, 3.0), far=(13.6, 2.7), lean=9, nod=10)
    f.bloom(.4, 212)
    f.big(f.i, 'STRAPPED IN', 165, 125, WHITE, delay=.8)


@shot('job9')
def s_job9(f, t):
    k = ss(t / 1.9)
    M.scene(f, (mix(2.0, 3.4, k), mix(4.4, 3.7, k), mix(112, 172, k), 590), 0.)
    f.bloom(.4, 212)
    volts(f, 1)


# --- the panel ------------------------------------------------------------------------------------------
@shot('pan1')
def s_pan1(f, t):
    n = mix(0, 3, f.k(f.i, 1.2, 1.9))
    f.view(mix(3.2, 7.4, ss(t / 3)), 4.9, 104, 500)
    f.sky([(-30, '#120a1c'), (50, '#1c1230')])
    M.front(f, n)
    f.bloom(.6, 188)


@shot('pan2')
def s_pan2(f, t):
    k = f.k(f.i, .25, 1.45)
    f.view(mix(9, 78, k), 4.4, mix(74, 66, k), 560)
    f.sky([(-30, '#120a1c'), (50, '#1c1230')])
    M.front(f, 0)
    f.veil('#ff2f4a', .16 * f.k(f.i, 1.5, .3))
    f.bloom(.5, 192)


@shot('pan3')
def s_pan3(f, t):
    f.view(85.6, 3.9, 120 + 7 * t, 500)
    f.sky([(-30, '#120a1c'), (50, '#1c1230')])
    M.front(f, 0)
    with f.world() as p:
        p.lamp(87, 3, 6, (1, .1, .2), .35 + .2 * math.sin(f.t * 6))
    f.bloom(.5, 192)


@shot('pan4')
def s_pan4(f, t):
    f.view(0, 0, 106 + 4 * t, 560)
    zap = f.k(f.i, 1.75, .06) * math.exp(-2.6 * max(0, t - 1.8))
    wash(f, '#2a1a40', '#7a4a6a', '#3a2350', (0, 0, 9, (1, .8, .6), .35), (-6, 0, 6))
    with f.world() as p:
        p.box(-14, -7, 14, -2.4, '#6d402c')
        p.line([(-14, -2.4), (14, -2.4)], '#c98a5a', .12)
        M.palm(p, 4.2 + .08 * zap * math.sin(f.t * 80), -.5, 0, 1.9, 'open', arm=10, flip=-1)
        p.box(-3.3, -2.15, -1.9, 1.35, '#3a2a30', edge='#c98a4a', ew=.12, r=.2)
        p.disc(-2.6, .35, .42, '#d5dde4', edge='#4c5a66', ew=.08)
        for q, tone in ((-.18, '#e4304a'), (.18, '#4a8aff')):
            p.line(curve([(-2.6 + q, .7), (-2.9 + q * 2, 2.6), (-1.0 + q * 2, 3.8), (2.5, 4.2 + q), (7, 3.6 + q), (12, 5 + q)], 8, False), tone, .16)
        if zap > .02:
            r = np.random.default_rng(int(f.t * 30))
            for _ in range(6):
                a = r.random() * 6.28
                pts = [(-2.6, .35)]
                for _ in range(4):
                    a += (r.random() - .5) * 1.6
                    pts.append((pts[-1][0] + .85 * math.cos(a), pts[-1][1] + .7 * math.sin(a)))
                p.line(pts, '#dff6ff', .10, zap)
            p.lamp(-2.6, .35, 6, (.6, .9, 1), .8 * zap)
    f.bloom(.7, 180)
    f.hud('YOUR SAMPLE', '45 V', 'ON YOUR OWN WRIST', colour=M.ICE)


@shot('pan5')
def s_pan5(f, t):
    n = 1 + 3 * f.k(f.i, 1.3, 1.2)
    M.scene(f, (6.2, 5.0, 66 + 1.5 * t, 575), n / 30, shout=.2)
    for d in range(3):
        k = f.k(f.i, .25 + .75 * d, .15) * (1 - (d < 2) * f.k(f.i, .25 + .75 * d + .62, .12))
        say(f, 12.6, 7.1, 'WRONG', k, '#ffd9cf', (.72, .10, .18), 72, (.6, -1))
    f.bloom(.4, 212)
    volts(f, n)


@shot('pan6')
def s_pan6(f, t):
    f.view(mix(-2, 1, ss(t / 5)), 4.5, 70, 585)
    wash(f, '#241333', '#6a3a58', '#2a1838', y=(-4, 4, 14))
    with f.world() as p:
        p.box(-30, 0, 30, 14, p.shade(0, 14, 0, 0, [(0, '#5a2f4a'), (1, '#8a4c5c')]))
        for x in np.arange(-28, 30, 2.6):                         # a study full of books
            r = np.random.default_rng(int(x * 10) + 400)
            for y in (6.2, 9.0, 11.8):
                q = x
                while q < x + 2.4:
                    w = .18 + .22 * r.random()
                    p.box(q, y, q + w, y + 1.5 + .6 * r.random(), ('#c9694a', '#e0b060', '#5f8f94', '#8a5a9a', '#d8c4a0')[int(5 * r.random())])
                    q += w + .03
        for y in (5.9, 8.7, 11.5):
            p.box(-30, y, 30, y + .3, '#4a2236')
        floor(p, 0, '#7a3f4c', '#c97a70')
        for n, x in enumerate((-10.5, -6.3, -2.1, 2.1, 6.3, 10.5)):
            M.seat(p, x, 0, 1 if n < 3 else -1, '#d8a04a')
            think = math.sin(f.t * 1.4 + n) * .15
            M.man(p, x, .1, 5.7, top=('#5a6a8a', '#7a5a4a', '#4a6a5a', '#8a4a5a', '#58526e', '#6a6a4a')[n], legs='#2a2238', hair=('#e4ded4', '#5a4030', '#c8c0b4', '#2a1a20', '#9a8a7a', '#4a3a30')[n], wear='suit', tie='#d8b04a', sit=True, face=1 if n < 3 else -1, glasses=n % 2 == 0, bald=n in (0, 4),
                  near=(x + (.75 if n < 3 else -.75), 4.05 + think), far=(x + (1.2 if n < 3 else -1.2), 2.5))
    for n, (x, s) in enumerate(((-9.3, '1%?'), (-1.0, '0.1%?'), (7.6, 'NOBODY?'))):
        say(f, x, 7.6 + .15 * math.sin(f.t * 2 + n), s, f.k(f.i, 1.5 + .45 * n, .2), size=66)
    f.bloom(.45, 200)
    f.big(f.i, 'HOW MANY?', 165, 135, GOLD, delay=.3)


@functools.lru_cache(None)
def bulbs():
    def paint(p):
        p.box(0, 0, 50, 20, '#1c1030')
        for k in range(1000):
            x, y = k % 50 + .5, k // 50 + .5
            p.disc(x, y, .34, '#d5dde4')
            p.disc(x, y, .26, '#33244c')
            p.disc(x - .08, y + .09, .07, '#ffffff', .45)
    return Art(0, 0, 50, 20, 40, paint)


@shot('pan7')
def s_pan7(f, t):
    k = f.k(f.i, .15, .3)
    z = mix(36, 41, ss(t / 2))
    f.view(25, 10, z, 560)
    wash(f, '#0d0718', '#2c1a45', '#0d0718', y=(-6, 10, 26))
    f.art(bulbs())
    with f.world() as p:
        p.box(-.6, -.6, 50.6, 20.6, None, edge=M.ENAMEL, ew=.6)
        x, y = 30.5, 11.5
        p.disc(x, y, .26, '#ff4a56', k)
        p.lamp(x, y, 4.5, (1, .25, .3), .95 * k)
        p.disc(x, y, 1.3 + .15 * math.sin(f.t * 6), None, k, edge='#ffe0a0', ew=.12)
    f.bloom(.9, 175)
    f.label('1 IN 1,000', 30.5, 11.5, 74, GOLD, f.k(f.i, .4, .2), dy=-92)


ORDER = list(np.random.default_rng(14).permutation(40))


@shot('pan8')
def s_pan8(f, t):
    f.view(0, 0, 60 + 1.5 * t, 560)
    wash(f, '#1a0810', '#4a1c38', '#1a0810', y=(-9, 0, 9))
    lit = 26 * f.k(f.i, .15, 1.25)
    with f.world() as p:
        p.lamp(0, 0, 15, (1, .2, .28), .35 * lit / 26)
        for n in range(40):
            x, y = (n % 10 - 4.5) * 2.9, 4.15 - (n // 10) * 2.72
            up = cl(lit - ORDER[n])
            p.box(x - 1.25, y - 1.22, x + 1.25, y + 1.22, mix_hex('#2a1a3c', '#a8203a', up), edge=mix_hex('#5a4276', '#ff9a8a', up), ew=.07, r=.2)
            with p.clip([(x - 1.2, y - 1.17), (x + 1.2, y - 1.17), (x + 1.2, y + 1.17), (x - 1.2, y + 1.17)]):
                M.man(p, x, y - 4.05, 5.0, top=mix_hex('#6a5a80', '#ff6a5a', up), hair=('#2a1a20', '#6a4a34', '#8a8078')[n % 3], face=1 if n % 2 else -1, bald=n % 7 == 3, shadow=False, wear=('suit', 'sweater', 'shirt')[n % 3], tie='#201633')
    f.bloom(.5, 190)
    f.big(f.i, '26 OF 40', 158, 140, WHITE, delay=.9)


# --- the climb ---------------------------------------------------------------------------------------------
def climber(p, f, n, walk=0., top=M.YOU, h=5.8, **k):
    """Somebody on step n of the staircase; walk swings the legs."""
    x, y = M.on_step(n)
    M.man(p, x, y, h, top=top, step=walk * math.sin(f.t * 9), **k)
    return x, y


def porthole(f, x, y, r, shout=0., tone='#9a3a40', edge=M.ENAMEL):
    """A round hole in the back wall: behind it sits the man in the chair."""
    with f.world() as p:
        p.disc(x, y, r * 1.12, edge, edge='#33505e', ew=r * .05)
        for k in range(8):
            a = k * math.pi / 4 + .4
            p.disc(x + r * 1.06 * math.cos(a), y + r * 1.06 * math.sin(a), r * .035, '#33505e')
        ring = [(x + r * math.cos(a), y + r * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 50)]
        with p.clip(ring):
            p.box(x - r, y - r, x + r, y + r, p.shade(0, y + r, 0, y - r, [(0, M.tint(tone, .55)), (1, tone)]))
            for q in np.arange(-r, r, r * .33):
                p.line([(x + q, y - r), (x + q, y + r)], '#000000', .04, .25)
                p.line([(x - r, y + q), (x + r, y + q)], '#000000', .04, .25)
            s = r / 3.6
            with p.at(x + .5 * s, y - 2.9 * s, 0, s):
                M.strapped(p, 0, 0, -1, shout, f.t)
            for k in range(3):
                u = (f.t * 1.4 + k / 3) % 1
                p.c.new_path()
                p.c.arc(x - .5 * s, y + 1.7 * s, (.5 + 2.6 * u) * s, 2.5, 3.8)
                p._fill(None, (1 - u) * min(1, shout), '#ffe0b0', .13 * s)


@shot('st1')
def s_st1(f, t):
    k = f.k(f.i, .15, 1.1)
    z = mix(17, 22, ss(t / 3))
    M.inside(f, (mix(46, 38, ss(t / 3)), mix(17, 13, ss(t / 3)), z), 0, 0.)
    with f.world() as p:
        x = mix(-7, -3, ss(t / 3))
        p.lamp(x, 3, 8, (1, .85, .5), .4)
        M.man(p, x, 0, 6.4, step=.7 * math.sin(f.t * 7), nod=-12)
    if k < 1:
        M.front(f, 0, dx=-112 * k ** 1.4)
    f.bloom(.7, 170)
    f.big(f.i, 'THE STAIRCASE', 165, 130, GOLD, delay=.8)


@shot('st2')
def s_st2(f, t):
    f.view(6.6, 5.0, 104 + 5 * t, 600)
    f.sky([(-60, '#07040d'), (60, '#120a20')])
    f.art(M.shaft())
    n = 1 + f.k(f.i, .9, .5)
    M.stairs(f, n)
    with f.world() as p:
        x, y = climber(p, f, n, .9 * (0 < n - 1 < 1), near=(M.on_step(n)[0] + 1.6, M.on_step(n)[1] + 3.2))
        for q in (1, 2, 3):                                       # the height of one step
            x0, y0 = M.tread(q)
            p.line([(x0 + 2.75, y0), (x0 + 2.75, y0 + M.RISE)], '#ffe0a0', .07)
            for yy in (y0 + .03, y0 + M.RISE - .03):
                p.line([(x0 + 2.55, yy), (x0 + 2.95, yy)], '#ffe0a0', .07)
    f.bloom(.6, 175)
    f.label('+15 V', 11.1, 3.0, 62, GOLD, f.k(f.i, 1.1, .2), align='l')
    f.big(f.i, 'JUST A LITTLE STEP', 165, 120, WHITE, delay=1.0)


@shot('st3')
def s_st3(f, t):
    f.view(3, 14.4, 24.5, 560)
    f.sky([(-20, '#07040d'), (12, '#3a1230'), (40, '#120a20')])
    k = f.k(f.i, .1, .35)
    with f.world() as p:
        p.lamp(14, 20, 26, (1, .14, .22), .55)
        for x in np.arange(-40, 50, 6):
            p.box(x, -10, x + .5, 50, '#1c1030', .6)
        y0 = mix(40, 0, k * k)
        p.box(4, y0, 30, y0 + 28, p.shade(4, 0, 30, 0, [(0, '#7a1a30'), (.12, '#b8263e'), (1, '#5a1226')]), edge='#ff9a8a', ew=.25)
        for q in range(1, 30):
            p.line([(4, y0 + 28 * q / 30), (5.2 + 1.2 * (q % 5 == 0), y0 + 28 * q / 30)], '#ffc0a0', .10)
        M.words(p, '450', 18, y0 + 13.4, 11, '#fff0dc')
        M.words(p, 'VOLTS', 18, y0 + 6.8, 5.4, '#ffb09a')
        floor(p, 0)
        M.man(p, -6.5, 0, 6.6, nod=-22, lean=-4)
    if k > .97:
        f.shake(7 * math.exp(-6 * max(0, t - .45)))
    f.bloom(.6, 178)
    stamp(f, 'NOBODY ASKS FOR THIS', 3, 24, 100, WHITE, f.k(f.i, 1.5, .2), -4)


@shot('st4')
def s_st4(f, t):
    n = 1 + 3 * cl((t - .2) / 2.4)
    x, y = M.on_step(n)
    f.view(x + 3.0, y + 3.7, 92, 580)
    f.sky([(-60, '#07040d'), (60, '#120a20')])
    f.art(M.shaft())
    M.stairs(f, n)
    with f.world() as p:
        climber(p, f, n, .8, near=(x + 1.4, y + 3.3))
        for q in range(2, 5):
            u = cl(n - q + 1.0)
            if 0 < u:
                x0, y0 = M.on_step(q)
                M.words(p, '+15', x0 + 1.0, y0 + .5 + 5.9 * eo(u), 1.25, '#ffd25a', 1 if n - q < .9 else .45)
    f.bloom(.6, 175)
    volts(f, n)


@shot('st5')
def s_st5(f, t):
    n = 5
    x, y = M.on_step(n)
    f.view(x + 5.6, y + 4.6, 78 + 2 * t, 580)
    f.sky([(-60, '#07040d'), (60, '#120a20')])
    f.art(M.shaft())
    M.stairs(f, n, levers=False)
    s = f.k(f.i, 1.1, .2)
    porthole(f, x + 7.4, y + 5.3, 4.2, .8 * s)
    with f.world() as p:
        climber(p, f, n, near=(x + .9, y + 3.4), nod=-6 - 8 * s)
    f.bloom(.6, 178)
    say(f, x + 2.2, y + 9.2, 'UGH.', s, '#ffd9cf', (.72, .10, .18), 74, (1.2, -.4))
    volts(f, n)


@shot('st6')
def s_st6(f, t):
    n = 8
    x, y = M.on_step(n)
    f.view(x + 3.4, y + 3.8, 112 + 4 * t, 580)
    f.sky([(-60, '#07040d'), (60, '#120a20')])
    f.art(M.shaft(), tone=(1.2, .9, .9))
    M.stairs(f, n, levers=False)
    s = f.k(f.i, .8, .2)
    porthole(f, x + 5.5, y + 3.7, 3.5, 1.6 * s, tone='#b8404a')
    with f.world() as p:
        climber(p, f, n, near=(x + .3, y + 4.4), far=(x + 1.3, y + 3.0), lean=-5 * s, nod=-6)
    if s > 0:
        f.shake(3 * s * math.exp(-2 * (t - .8)))
    f.bloom(.6, 178)
    say(f, x + 1.3, y + 7.4, 'HEY! THAT HURTS!', s, '#ffd9cf', (.72, .10, .18), 64, (1.0, -.5))
    volts(f, n)


@shot('st7')
def s_st7(f, t):
    f.view(mix(15.5, 13.5, ss(t / 2.6)), 8.4, 58 + 2 * t, 560)
    f.sky([(-60, '#07040d'), (60, '#120a20')])
    f.art(M.shaft())
    M.stairs(f, 8, levers=False)
    with f.world() as p:
        for n in range(1, 9):
            k = f.k(f.i, .15 + .13 * n, .2)
            x, y = M.on_step(n)
            with p.at(x, y + 1.9 + .3 * (1 - k), 0, 1.0 + .5 * (1 - k)):
                p.box(-1.25, -.95, 1.25, .95, '#1c1030', k, edge=mix_hex(M.heat(n), '#ffffff', .2), ew=.12, r=.2)
                M.words(p, 'YES', 0, -.52, 1.45, M.heat(n), k)
        x, y = M.on_step(9)
        M.man(p, x - .4, y, 5.8, nod=16, face=-1)
    f.bloom(.8, 165)
    f.big(f.i, 'EIGHT TIMES YES', 165, 125, GOLD, delay=.9)


@shot('st8')
def s_st8(f, t):
    f.view(mix(19, 10, ss(t / 3)), mix(9.6, 6.5, ss(t / 3)), 80, 560)
    f.sky([(-60, '#07040d'), (60, '#120a20')])
    f.art(M.shaft(), tone=(.8, .65, .9))
    M.stairs(f, 8, levers=False, dim=.4)
    with f.world() as p:
        for n in range(8, 0, -1):
            k = f.k(f.i, .8 + .15 * (8 - n), .2)
            x, y = M.on_step(n)
            w = max(.06, abs(math.cos(math.pi * k)))
            with p.at(x, y + 1.9, 0, 1, sx=w):
                p.box(-1.25, -.95, 1.25, .95, '#1c1030', edge=mix_hex(M.heat(n), M.CORAL, k), ew=.12, r=.2)
                M.words(p, 'YES' if k < .5 else '?', 0, -.52, 1.45, M.heat(n) if k < .5 else M.CORAL)
        climber(p, f, 8, nod=22, face=-1, near=(M.on_step(8)[0] - .4, M.on_step(8)[1] + 5.2))
    f.bloom(.8, 165)
    f.big(f.i, 'WAS IT ALL WRONG?', 165, 125, M.CORAL, delay=1.7)


@shot('st9')
def s_st9(f, t):
    k = ss(t / 2.2)
    x, y = M.on_step(6)
    f.view(x + 1.2, y + mix(4.6, 5.0, k), mix(96, 150, k), 560)
    f.sky([(-60, '#07040d'), (60, '#120a20')])
    f.art(M.shaft(), tone=(1, .9, 1.1))
    M.stairs(f, 6, levers=False)
    with f.world() as p:
        p.lamp(x, y + 7, 7, (.75, .9, 1), .65)
        coatman(p, x, y, 6.3, near=(x + 1.4, y + 3.7), far=(x + 1.2, y + 3.4))
        with p.at(x + 1.35, y + 4.1, -12, .45):
            clip_board(p, 0, 0)
        x8, y8 = M.on_step(8)
        M.man(p, x8 - .3, y8, 5.8, face=-1, nod=6)
    f.bloom(.7, 170)


# --- four calm sentences -----------------------------------------------------------------------------------
@shot('co1')
def s_co1(f, t):
    f.view(0, 0, 100 + 4 * t, 545)
    wash(f, '#1c2438', '#5a6a86', '#28324a', (2, 3, 10, (.9, .95, 1), .4), (-6, 0, 6))
    k = f.k(f.i, 1.2, 1.4)
    with f.world() as p:
        for s in (-1, 1):
            p.poly([(s * 3.4, 8), (s * 12, 8), (s * 13, -8), (s * 5.2, -8)], p.shade(s * 4, 0, s * 12, 0, [(0, '#8a92a4'), (1, '#c2c9d4')]))
        with p.at(0, .15, 2):
            p.box(-6.1, -4.5, 6.1, 4.4, '#a87444', edge='#54301f', ew=.14, r=.25)
            p.box(-5.6, -4.1, 5.6, 3.7, M.PAPER, edge='#c8bc9c', ew=.04)
            p.box(-1.5, 3.6, 1.5, 4.8, '#c3ced8', edge='#4c5a66', ew=.09, r=.2)
            for n, text in enumerate(FOUR):
                y, a = 2.35 - 1.65 * n, cl(k * 4 - n)
                p.disc(-4.7, y + .28, .52, '#201633' if n < 3 else '#b81f36')
                M.words(p, str(n + 1), -4.7, y - .02, .82, '#fff3d4')
                if n < 3:
                    M.words(p, text, -3.85, y - .02, .86, '#201633', a, align='l', fit=9.1)
                else:
                    M.words(p, 'YOU HAVE ...', -3.85, y - .02, .86, '#b81f36', a, align='l')
        M.palm(p, 1.6, -3.0, 158, 1.35, 'open', sleeve=M.COAT, arm=11)
    f.bloom(.35, 212)


@shot('co2')
def s_co2(f, t):
    M.scene(f, (-3.4, 5.4, 92 + 2 * t, 600), .27, coat_x=-6.6, him=0, coat_near=(-5.2, 3.5))
    f.bloom(.4, 212)
    say(f, -3.4, 8.7, 'PLEASE CONTINUE.', f.k(f.i, .75, .2), size=84, tail=(-1.2, -1))


def atom(p, x, y, r, t, tone='#8fe6ff', a=1.):
    p.lamp(x, y, r * 1.7, tone, .5 * a)
    for k in range(3):
        pts = [(x + r * (math.cos(u) * math.cos(k * 1.05) - .34 * math.sin(u) * math.sin(k * 1.05)), y + r * (math.cos(u) * math.sin(k * 1.05) + .34 * math.sin(u) * math.cos(k * 1.05))) for u in np.linspace(0, 2 * math.pi, 50)]
        p.line(pts, tone, r * .045, a)
        q = pts[int((t * 26 + 17 * k) % 50)]
        p.disc(*q, r * .085, '#ffffff', a)
    p.disc(x, y, r * .15, '#ffffff', a)


@shot('co3')
def s_co3(f, t):
    M.scene(f, (-4.6, 5.8, 88 + 3 * t, 600), .27, coat_x=-7.0, him=0, light=.35, coat_near=(-5.6, 3.6))
    k = f.k(f.i, .5, .5)
    with f.world() as p:
        p.poly([(-11.5, 1.6), (-5.2, 9.8), (1.2, 4.4)], '#8fe6ff', .10 * k)
        atom(p, -2.4, 7.9, 2.4 * eo(k), f.t, a=k)
    f.bloom(.8, 170)
    say(f, -3.2, 3.75, 'THE EXPERIMENT REQUIRES/THAT YOU CONTINUE.', f.k(f.i, .85, .2), size=56, tail=(-1.2, .5), dx=20)


@shot('co4')
def s_co4(f, t):
    f.view(0, 4.0, 128 + 5 * t, 600)
    wash(f, '#0a1020', '#21305a', '#0a1020', (0, 5, 8, (.4, .75, 1), .5), (-2, 4, 10))
    with f.world() as p:
        rays(p, 0, 4.1, 14, '#8fe6ff', .05, 12, f.t * .12)
        floor(p, 0, '#24345c', '#6a8ac0')
        coatman(p, 0, 0, 7.4, near=(-1.0, 3.6), far=(.9, 3.5))
        k = f.k(f.i, .4, .6)
        w = 1.05 * k                                                    # the coat falls open, and there is nobody inside
        p.poly([(.05, 5.85), (.05 + w, 2.0), (.05 - w, 2.0)], '#060c1c', edge='#8fe6ff', ew=.05)
        for s in (-1, 1):
            p.poly([(.05, 5.85), (.05 + s * w, 2.0), (.05 + s * (w + .62), 2.1), (.05 + s * (.5 + .1 * k), 5.3)], p.shade(-1.6, 0, 1.6, 0, [(0, '#7f879a'), (1, '#c2c9d6')]), edge='#4a5262', ew=.05)
        atom(p, .05, 3.15, .62 * k + .01, f.t, a=k)
    f.bloom(.9, 165)
    for text, x, d, tone in (('HE', -3.6, .9, M.COAT), ('SCIENCE', 3.9, 1.7, M.ICE)):
        f.label(text, x, 4.9, 92, tone, f.k(f.i, d, .2))
    f.label('WANTS NOTHING', -3.6, 4.2, 52, WHITE, f.k(f.i, 1.1, .2))
    f.label('NEEDS YOU', 3.9, 4.2, 52, WHITE, f.k(f.i, 1.9, .2))


@shot('co5')
def s_co5(f, t):
    n = 8 + .9 * cl((t - .2) / 1.6)
    x, y = M.on_step(n)
    f.view(x + .6, y + 4.4, 106 + 4 * t, 580)
    f.sky([(-60, '#2a1408'), (60, '#6a3a20')])
    f.art(M.shaft(), tone=(1.5, 1.05, .75))
    M.stairs(f, 9, levers=False)
    with f.world() as p:
        rays(p, x + 1.3, y + 6.2, 13, '#ffe0a0', .10, 14, f.t * .2)
        climber(p, f, n, .7, near=(x + 1.25, y + 5.3), nod=-8)
        fx, fy = x + 1.3, y + 5.4                                  # a glowing flask, carried like a torch
        p.lamp(fx, fy + .8, 4.5, (1, .85, .45), .75)
        p.poly([(fx - .16, fy + 1.5), (fx + .16, fy + 1.5), (fx + .16, fy + .95), (fx + .62, fy), (fx - .62, fy), (fx - .16, fy + .95)], '#fff6e0', .35, edge='#fffaf0', ew=.06)
        p.poly([(fx - .40, fy + .45), (fx + .40, fy + .45), (fx + .58, fy + .05), (fx - .58, fy + .05)], '#ffd25a')
    motes(f, 40, 7)
    f.bloom(.7, 178)
    f.big(f.i, '"I AM HELPING"', 165, 130, GOLD, delay=.6)


@shot('co6')
def s_co6(f, t):
    f.view(0, .75, 88 + 2 * t, 560)
    wash(f, '#123238', '#3a7a80', '#1a464c', (0, 1, 10, (.8, 1, .95), .4), (-6, 0, 6))
    with f.world() as p:
        p.box(-14, -8, 14, -3.4, '#c79a6a')
        p.line([(-14, -3.4), (14, -3.4)], '#f0cfa0', .10)
        p.box(-5.6, -2.6, 5.6, 4.3, '#201a2c', edge='#7a8494', ew=.12, r=.3)
        p.box(-5.2, -2.2, 5.2, 3.9, '#f4f8fa')
        p.poly([(-5.8, -2.6), (5.8, -2.6), (7.0, -3.7), (-7.0, -3.7)], '#aab4c2', edge='#5a6474', ew=.06)
        for n in range(4):
            k = f.k(f.i, .4 + .45 * n, .25)
            x, y = -2.55 + 5.1 * (n % 2), 2.2 - 2.75 * (n // 2)
            p.box(x - 2.3, y - 1.2 - .2 * (1 - k), x + 2.3, y + 1.2, ('#2f8f9a', '#e09a2a', '#7a5aa8', '#c8344a')[n], k, r=.18)
            p.disc(x - 1.65, y + .55, .38, '#ffffff', k)
            M.words(p, str(n + 1), x - 1.65, y + .33, .62, '#201633', k)
            a, b = (('PLEASE', 'CONTINUE'), ('THE EXPERIMENT', 'REQUIRES IT'), ('IT IS', 'ESSENTIAL'), ('?', ''))[n]
            M.words(p, a, x + .35, y + (.30 if n < 3 else -.6), .62 if n < 3 else 1.6, '#ffffff', k, fit=3.0)
            M.words(p, b, x + .1, y - .75, .78, '#ffffff', k, fit=3.9)
        M.palm(p, mix(7.5, 3.2, f.k(f.i, .2, .5)), -3.0, 118, .85, 'press', sleeve='#d0705a', arm=10)
    f.bloom(.35, 215)
    f.big(f.i, 'BRITAIN: ONE SENTENCE EACH', 150, 105, WHITE)


REACH = (21.7, 26.9, 23.0, 19.5)                                  # mean number of pictures out of 30 after each sentence


def lanes(f, t, show, cloth=0., k=1., cam=(0, 0, 0)):
    """Four climbing ropes: how far people went with each sentence. cloth covers number four."""
    f.view(cam[0], 5.0 + cam[1], 57 + cam[2], 585)
    wash(f, '#10282e', '#2c6068', '#153a40', y=(-3, 5, 14))
    with f.world() as p:
        floor(p, -.6, '#1f4a50', '#7ac0c4')
        for q in range(0, 31, 5):
            y = q * .335
            p.line([(-13.4, y), (13.4, y)], '#8fd0d0', .05, .35)
            M.words(p, str(q), -14.2, y - .22, .62, '#b8e4e4')
        for n in range(4):
            x = -9.6 + 6.4 * n
            tone = ('#5fc0cc', '#ffb03a', '#a88ae0', '#ff5a5a')[n]
            hidden = n == 3 and cloth > .02
            top = REACH[n] * .335 * eo(k * 1.0) if show[n] else 0
            p.box(x - 1.5, 0, x + 1.5, 10.2, '#0f262b', edge='#3a7a80', ew=.08, r=.2)
            if top > 0 and not hidden:
                p.box(x - 1.3, 0, x + 1.3, top, p.shade(x - 1.3, 0, x + 1.3, 0, [(0, M.tint(tone, .7)), (.45, M.tint(tone, .7)), (.5, tone), (1, tone)]), r=.1)
                p.lamp(x, top, 3.0, tone, .5)
                M.man(p, x, top, 2.9, top=tone, near=(x + .7, top + 2.9), far=(x - .5, top + 2.8), shadow=False)
                M.words(p, f'{REACH[n]:.0f}', x, max(.4, top - 1.6), 1.5, '#10282e', cl(k * 6 - 5))
            if not hidden:
                p.disc(x, .95, .62, '#10282e')
                M.words(p, str(n + 1), x, .58, 1.0, '#ffffff')
            if hidden:
                h = 11.0 * cloth
                yy = 10.9 + 9 * (1 - cloth)
                pts = [(x - 2.0, yy)] + [(x - 2.0 + .5 * j, yy - h - .22 * (j % 2) + .1 * math.sin(f.t * 2 + j)) for j in range(9)] + [(x + 2.0, yy)]
                p.poly(pts, p.shade(x - 2, 0, x + 2, 0, [(0, '#7a1a30'), (.3, '#b8263e'), (.5, '#8a1c34'), (.75, '#c22b44'), (1, '#7a1a30')]), edge='#4a0f1e', ew=.06)
                M.words(p, '?', x, yy - 6.4, 3.4, '#ffd9b0')


@shot('co7')
def s_co7(f, t):
    lanes(f, t, (1, 1, 1, 0), 1., f.k(f.i, .1, 1.2), (.4 * t, 0, 1.5 * t))
    f.bloom(.5, 190)
    f.big(f.i, 'NUMBER 2 WINS', 138, 108, M.AMBER, delay=.8)


@shot('co8')
def s_co8(f, t):
    n = 30
    x, y = M.on_step(n)
    k = ss(t / 2.6)
    f.view(mix(x - 14, x - 4.5, k), mix(y - 3, y + 4.6, k), mix(44, 66, k), 580)
    f.sky([(-60, '#07040d'), (60, '#1a0a20')])
    f.art(M.shaft(), tone=(1.1, .8, .95))
    M.stairs(f, 9, levers=False)
    with f.world() as p:
        p.lamp(x + .5, y + 5, 9, (1, .25, .3), .7)
        p.box(x - 1.5, y, x + 2.4, y + 1.2, '#5a3a74', edge='#ffb09a', ew=.08)
        pts = [(x - 2.3, y + 7.4), (x + 3.2, y + 7.4)] + [(x + 3.5 - .72 * j, y + 1.0 - .28 * (j % 2) + .1 * math.sin(f.t * 2 + j)) for j in range(9)]
        p.poly(pts, p.shade(x - 2.4, 0, x + 3.4, 0, [(0, '#7a1a30'), (.3, '#b8263e'), (.5, '#8a1c34'), (.75, '#c22b44'), (1, '#7a1a30')]), edge='#4a0f1e', ew=.08)
        M.words(p, '4', x + .5, y + 2.7, 4.0, '#ffd9b0')
        climber(p, f, 26, near=(M.on_step(26)[0] + 1.6, M.on_step(26)[1] + 5.4), nod=-14)
    f.bloom(.7, 170)
    f.big(f.i, 'WAIT FOR IT', 165, 125, WHITE, delay=.8)


# --- the hand that keeps going -----------------------------------------------------------------------------------
def sweat(p, x, y, t, n=5, s=1., seed=2):
    r = np.random.default_rng(seed)
    for a, b, c in r.random((n, 3)):
        u = (a + t * (.5 + .3 * b)) % 1
        p.disc(x + (c - .5) * 1.5 * s, y + .3 * s - 1.5 * s * u * u, .085 * s, '#cfeeff', 1 - u, squash=1.5)


@shot('sw1')
def s_sw1(f, t):
    M.scene(f, (1.9, 4.4, 178 + 6 * t, 590), .5, coat=False, him=0, light=.55, nod=14, reach=(3.0 + .03 * math.sin(f.t * 37), 3.0))
    with f.world() as p:
        p.lamp(4, 4, 5, (1, .3, .2), .30)
        sweat(p, 1.45, 4.3, f.t, 7, .7)
    f.bloom(.5, 195)
    f.big(f.i, 'NOBODY HAD FUN', 165, 125, WHITE, delay=.5)


@shot('sw2')
def s_sw2(f, t):
    f.view(0, 0, 80, 545)
    wash(f, '#3a0f28', '#a83a50', '#4a1430', (0, 0, 10, (1, .6, .4), .4), (-6, 0, 6))
    jit = .06 * math.sin(f.t * 43)
    with f.world() as p:
        for n in range(14):                                       # fourteen fits of laughter
            r = np.random.default_rng(n + 31)
            k = f.k(f.i, 1.0 + .10 * n, .2)
            a = 2 * math.pi * n / 14 + .2
            x, y = 7.6 * math.cos(a) * (1 + .12 * r.random()), .5 + 3.0 * math.sin(a)
            M.words(p, 'HA', x + .1 * math.sin(f.t * 21 + n), y - .4, (1.3 + .7 * r.random()) * (.6 + .4 * k), '#ffd9b0', .95 * k, turn=-18 + 36 * r.random() + 6 * math.sin(f.t * 17 + n))
        M.man(p, jit, -5.6, 9.4, near=(.9 + jit, .9), far=(1.3, -.4), nod=-16 + 8 * math.sin(f.t * 13), lean=3 * math.sin(f.t * 11), shadow=False)
        sweat(p, .1, 3.0, f.t, 6, 1.3)
        for n in range(40):                                        # forty men, fourteen of them marked
            up = f.k(f.i, 1.0 + .10 * n, .15) if n < 14 else 0
            p.disc(-9.75 + .5 * n, 5.6, .19, mix_hex('#5a1830', '#ffe08a', up))
    f.bloom(.5, 190)
    f.label('14 OF 40', 0, 5.6, 78, GOLD, f.k(f.i, 1.6, .2), dy=92)


def broker(p, x, y, h=6.2, **k):
    M.man(p, x, y, h, **dict(dict(top='#3f6f96', legs='#2a3450', wear='suit', tie='#e0a030', hair='#4a3226'), **k))


@shot('sw3')
def s_sw3(f, t):
    f.view(0, 4.3, 104 + 4 * t, 600)
    wash(f, '#c8a878', '#e6d2a8', '#d8c094', y=(-2, 4, 11))
    x = mix(-3.6, .4, ss(t / 1.5))
    with f.world() as p:
        p.box(-20, 0, 20, 3.5, p.shade(0, 3.5, 0, 0, [(0, '#8a5638'), (1, '#6d402c')]))
        p.box(-7.0, 0, -2.6, 8.0, '#fffbe8', edge='#6d402c', ew=.3)
        p.lamp(-4.8, 4.5, 8, (1, .95, .7), .7)
        p.poly([(-7.0, 0), (-7.0, 8.0), (-8.8, 7.5), (-8.8, -.5)], '#8a5638', edge='#54301f', ew=.08)
        floor(p, 0, '#c9694a', '#f0a080')
        broker(p, x, 0, 6.3, step=.8 * math.sin(f.t * 8) * (t < 1.5), near=(x + 1.7, 5.0 + .2 * math.sin(f.t * 9)), hat='fedora', nod=-6)
        bx = x - .85
        p.box(bx - .8, 1.6, bx + .8, 2.7, '#6a3a26', edge='#2e1a12', ew=.06, r=.1)
        p.box(bx - .2, 2.7, bx + .2, 2.9, None, edge='#2e1a12', ew=.06)
    f.bloom(.4, 215)
    say(f, x + 2.9, 6.5, 'GOOD MORNING!', f.k(f.i, .6, .2), size=70, tail=(-1.2, -.5))


@shot('sw4')
def s_sw4(f, t):
    f.view(0, 3.6, 112 + 4 * t, 590)
    wash(f, '#1a0e26', '#5a2a4a', '#1a0e26', (0, 4, 8, (1, .35, .3), .35), (-3, 4, 11))
    with f.world() as p:
        floor(p, -.6, '#4a2440', '#8a4a6a')
        k = f.k(f.i, .2, 1.0)
        p.disc(-5.3, 5.2, 1.75, M.PAPER, edge='#e0a030', ew=.16)     # twenty minutes on the clock
        for q in range(12):
            a = q * math.pi / 6
            p.line([(-5.3 + 1.35 * math.cos(a), 5.2 + 1.35 * math.sin(a)), (-5.3 + 1.58 * math.cos(a), 5.2 + 1.58 * math.sin(a))], '#201633', .07)
        end = math.pi / 2 - 2 * math.pi / 3 * k
        p.poly([(-5.3, 5.2)] + [(-5.3 + 1.3 * math.cos(a), 5.2 + 1.3 * math.sin(a)) for a in np.linspace(math.pi / 2, end, 24)], M.CORAL, .75)
        p.line([(-5.3, 5.2), (-5.3 + 1.35 * math.cos(end), 5.2 + 1.35 * math.sin(end))], '#201633', .12)
        for d, a in ((-.34, .25), (.36, .25), (0, 1.)):              # he cannot hold still
            q = d + .10 * math.sin(f.t * 39 + d * 9)
            broker(p, .6 + q, -.6, 6.6, near=(1.15 + q, 4.7), far=(.8 + q, 4.9), lean=9, nod=20, a=a, shadow=a == 1)
        sweat(p, 1.0, 4.9, f.t, 9, 1.1)
    f.bloom(.5, 190)
    f.big(f.i, '20 MINUTES LATER', 165, 120, M.CORAL, delay=.2)


@shot('sw5')
def s_sw5(f, t):
    f.view(1.2, 3.9, 128, 590)
    M.scene(f, (1.6, 4.0, 128 + 5 * t, 590), .73, you=False, coat=False, him=0, light=.45)
    with f.world() as p:
        p.lamp(5, 4, 6, (1, .2, .2), .4)
        M.seat(p, 1.0)
        broker(p, 1.0 + .03 * math.sin(f.t * 40), .1, 6.0, sit=True, near=(2.35, 4.0), far=(2.2, 4.2), lean=16, nod=26)
        sweat(p, 2.0, 4.6, f.t, 6, .8)
    f.bloom(.5, 192)
    say(f, 2.7, 6.9, 'OH GOD,/LET\'S STOP IT.', f.k(f.i, .1, .2), size=94, tail=(-.6, -1), turn=2 * math.sin(f.t * 9))


@shot('sw6')
def s_sw6(f, t):
    k = f.k(f.i, 1.65, .10)
    f.view(65.6, 5.7, 122 + 6 * t, 500)
    f.sky([(-30, '#120a1c'), (50, '#1c1230')])
    M.front(f, 22, press=(23, k))
    with f.world() as p:
        M.palm(p, 67.55 + .05 * math.sin(f.t * 41) * (1 - k), mix(4.7, 5.7, k), 58, 1.2, sleeve='#3f6f96')
        p.lamp(67.5, 8.3, 6, (1, .25, .2), .7 * k)
    if k > 0:
        f.shake(8 * math.exp(-7 * max(0, t - 1.7)))
    f.bloom(.6, 185)
    f.hud('SWITCH 23 OF 30' if k > .5 else 'SWITCH 22 OF 30', '345 V' if k > .5 else '330 V', colour=mix_hex(M.heat(23), '#ffffff', .12))


@shot('sw7')
def s_sw7(f, t):
    f.view(0, 3.6, 92 + 3 * t, 590)
    wash(f, '#2a0a18', '#8a1f38', '#2a0a18', y=(-4, 4, 12))
    with f.world() as p:
        for n in range(24):                                        # the whole picture says no
            r = np.random.default_rng(n + 3)
            M.words(p, 'NO', -11 + 4.0 * (n % 6) + 1.2 * (n // 6 % 2), 7.2 - 3.0 * (n // 6), 2.2, '#ffffff', .08 + .05 * math.sin(f.t * 3 + n), turn=-8)
        floor(p, -.8, '#5a1428', '#c84a5a')
        pull = .25 * math.sin(f.t * 6)
        broker(p, -3.4 - pull, -.8, 6.8, lean=-22, nod=-14, step=.6, far=(-5.8, 5.0))
        sx, sy = -5.3 - pull, 4.0
        path = curve([(sx, sy), (-2.6, 5.0), (1.4, 3.5), (4.6, 3.75)], 12, False)          # an arm that goes its own way
        p.line(path, '#1c3852', 1.05)
        p.line(path, '#4a80ac', .85)
        M.palm(p, 7.4, 3.9, 2, .92, 'press', sleeve='#4a80ac', arm=2.6)
        M.toggle(p, 7.9, 4.4, 1.5, .1)
        M.lamp(p, 7.9, 7.1, .62, (1, .2, .28), .5 + .5 * math.sin(f.t * 8))
    f.bloom(.5, 185)
    f.big(f.i, 'EXCEPT THE HAND', 165, 125, WHITE, delay=1.6)


# --- who holds the weight -----------------------------------------------------------------------------------------
BLUE = '#5a78b0'


def ironblock(p, x, y, s=1., text='RESPONSIBILITY', tone='#3a3648', a=1.):
    with p.at(x, y, 0, s):
        p.poly([(-3.0, 0), (3.0, 0), (2.55, 2.3), (-2.55, 2.3)], p.shade(-3, 0, 3, 0, [(0, M.tint(tone, .7)), (.45, M.tint(tone, .7)), (.5, tone), (1, M.tint(tone, 1.15))]), a, edge='#14101c', ew=.08)
        p.box(-.8, 2.3, .8, 2.75, tone, a, edge='#14101c', ew=.07)
        p.disc(0, 3.05, .42, None, a, edge='#8a8698', ew=.16)
        M.words(p, text, 0, .78, .92, '#ffd9b0', a, fit=4.7)


@shot('re1')
def s_re1(f, t):
    M.scene(f, (-3.2, 4.8, 92 + 3 * t, 590), .4, you=False, him=0, coat_x=-8.6)
    turn = f.k(f.i, .5, .2)
    with f.world() as p:
        M.man(p, .6, 0, 6.1, top=BLUE, wear='shirt', hair='#2a1a14', face=-1 if turn > .5 else 1, grow=1.18, near=(-.9, 4.4) if turn > .5 else (2.6, 3.4), far=(-.5, 3.4) if turn > .5 else None)
    f.bloom(.4, 212)
    f.big(f.i, 'THE BIG QUESTION', 165, 125, GOLD, delay=.8)


def hall(f, tone='#3a4a78'):
    wash(f, '#141a30', tone, '#1a2240', y=(-3, 5, 14))
    with f.world() as p:
        for x in np.arange(-18, 19, 4.5):
            p.box(x, 0, x + .35, 14, '#1c2646', .8)
        p.box(-30, 10.9, 30, 11.5, '#222c50')
        floor(p, 0, '#2c3860', '#7a90c8')


@shot('re2')
def s_re2(f, t):
    f.view(0, 4.9, 80 + 2 * t, 590)
    hall(f)
    k = f.k(f.i, .15, .3)
    sink = f.k(f.i, .45, .3)
    with f.world() as p:
        M.man(p, .2, .28 * sink, 6.2 - .5 * sink, top=BLUE, wear='shirt', hair='#2a1a14', grow=1.18, lean=34 * sink, nod=6 * sink, near=(2.6, 1.9), far=(2.2, 1.7), step=.22 * sink)
        with p.at(mix(.2, 1.35, sink), mix(12, 5.2 - .55 * sink, k * k), -20 * sink):
            ironblock(p, 0, 0, .92)
        coatman(p, -8.2, 0, 6.3)
    if k > .97:
        f.shake(6 * math.exp(-6 * max(0, t - .45)))
        f.puffs(.6, .2, 12, 1.2, 6, .5, '#c0c8e0', .35 * math.exp(-1.6 * (t - .4)), rate=1.2)
    f.bloom(.5, 190)
    say(f, 6.4, 6.6, 'WHO TAKES IT?', f.k(f.i, .9, .2), size=70, tail=(-1.2, -.3))


@shot('re3')
def s_re3(f, t):
    f.view(-2.2, 5.2, 76 + 2 * t, 590)
    hall(f)
    k = f.k(f.i, .5, 1.5)
    up = math.sin(math.pi * k)
    wx, wy = mix(2.6, -7.4, k), mix(5.1, 6.7, k) + 2.0 * up
    with f.world() as p:
        p.box(-30, 11.3, 30, 11.8, '#e0a030', edge='#6a4310', ew=.06)       # a crane rail
        p.box(wx - .9, 10.7, wx + .9, 11.9, '#c86a2a', edge='#5a2a10', ew=.07, r=.15)
        p.line([(wx, 10.8), (wx, wy + 2.95)], '#d8dde8', .10)
        M.man(p, 2.4, 0, 6.0, top=BLUE, wear='shirt', hair='#2a1a14', grow=1.18, face=-1, lean=mix(14, 0, k), nod=mix(18, -6, k), near=(1.2, mix(2.2, 3.0, k)))
        coatman(p, -7.6, 0, 6.3, near=(-6.9, mix(3.6, 5.7, k)), far=(-7.9, mix(3.4, 5.8, k)))
        ironblock(p, wx, wy, .86)
    f.bloom(.5, 190)
    say(f, -2.6, 3.9, 'I\'M RESPONSIBLE./CONTINUE, PLEASE.', f.k(f.i, .25, .2), size=66, tail=(-1.4, -.1))


@shot('re4')
def s_re4(f, t):
    rise = 1.7 * ss(t / 2.6)
    f.view(1.8, 5.0 + .3 * rise, 88 + 2 * t, 590)
    wash(f, '#3a5a90', '#9fc4e0', '#f4d8a8', y=(-3, 5, 14))
    with f.world() as p:
        rays(p, 2.4, 6 + rise, 15, '#fff6d0', .10, 14, f.t * .1)
        floor(p, 0, '#6a8ab8', '#d8ecff')
        p.disc(2.4, .05, 1.4 - .3 * rise, '#22406a', .35, squash=.14)
        M.man(p, 2.4, .1 + rise, 6.1, top=BLUE, wear='shirt', hair='#2a1a14', grow=1.18, near=(4.2, 5.6 + rise), far=(.4, 5.5 + rise), step=.3 * math.sin(f.t * 2), nod=-10, shadow=False)
        coatman(p, -5.6, 0, 6.3, near=(-4.9, 5.7), far=(-6.0, 5.8))
        ironblock(p, -5.4, 6.3, .74, tone='#6a7698')
        for n in range(9):                                         # feathers
            u = (f.t * .16 + n / 9) % 1
            with p.at(-1 + 9 * ((n * .37) % 1) + .6 * math.sin(6 * u + n), 10.5 - 10 * u, 50 * math.sin(5 * u + n), .5):
                p.poly(curve([(-1, 0), (0, .28), (1, 0), (0, -.28)], 5), '#ffffff', .85)
    f.bloom(.5, 205)
    f.big(f.i, 'LIGHTER', 165, 150, WHITE, delay=1.0)


# --- the brain and the beep -------------------------------------------------------------------------------------------
BRAIN = [(-5.4, -.2), (-5.6, 1.8), (-4.4, 3.4), (-2.2, 4.3), (.4, 4.5), (2.8, 3.9), (4.7, 2.5), (5.4, .6), (4.9, -.9), (3.5, -1.5), (2.9, -2.6), (1.2, -2.7), (-.2, -1.7), (-2.0, -1.9), (-3.9, -1.5)]


def cortex(p, t, a=1., tone='#ff7fa8', live=1.):
    b = curve(BRAIN, 10)
    p.lamp(0, 1, 9, tone, .35 * a)
    p.poly(b, p.shade(-5, 4, 5, -2, [(0, '#ffb0c4'), (.5, '#d8587f'), (1, '#7a2a5a')]), a, edge='#ffd9e4', ew=.12)
    p.poly(curve([(.6, -1.9), (1.4, -2.4), (2.0, -4.4), (1.2, -4.6), (.3, -2.6)], 6), '#a84470', a, edge='#ffd9e4', ew=.09)
    with p.clip(b):
        for n in range(11):                                        # folds
            y = 4.2 - .66 * n
            pts = [(x, y + .38 * math.sin(x * 1.5 + n * 1.9) + .16 * math.sin(x * 3.7 + n)) for x in np.linspace(-6, 6, 60)]
            p.line(pts, '#7a2450', .15, .75 * a)
            p.line([(x, y_ + .11) for x, y_ in pts], '#ffd0dc', .05, .5 * a)
        r = np.random.default_rng(8)
        for q, u, v in r.random((16, 3)):
            g = max(0, math.sin(t * (2 + 3 * q) + 7 * u))
            p.lamp(-5 + 10 * u, -2 + 6 * v, 1.0, (.6, .95, 1), .8 * g * live * a)


@shot('br1')
def s_br1(f, t):
    f.view(0, 0, 80 + 3 * t, 540)
    wash(f, '#0a1020', '#2a1f50', '#0a1020', y=(-6, 0, 7))
    with f.world() as p:
        cortex(p, f.t)
        x = -6.4 + 12.8 * ((t * .42) % 1)
        p.line([(x, -4.6), (x, 5.0)], '#8fe6ff', .10)
        p.lamp(x, .5, 3.4, (.5, .9, 1), .35)
        for n in range(3):                                          # traces under the picture
            pts = [(q, -4.0 + .0 * n + .20 * math.sin(q * 3 + f.t * 6 + n * 2) * math.sin(q * .9 + n) + .55 * math.exp(-((q - x) * 2) ** 2)) for q in np.linspace(-10, 10, 140)]
            p.line(pts, ('#8fe6ff', '#ffd25a', '#ff8fb0')[n], .06, .8)
    f.bloom(.8, 170)
    f.big(f.i, '2016', 160, 150, GOLD, delay=.2)


def two_students(p, f, press, zap, x=0.):
    p.box(x - 5.2, 2.2, x + 5.2, 2.5, '#f0e6d2', edge='#8a7a6a', ew=.05)
    for s in (-4.6, 4.6):
        p.line([(x + s, 2.2), (x + s * 1.04, 0)], '#8a7a6a', .14)
    M.seat(p, x - 4.6, 0, 1, '#4aa0a8')
    M.seat(p, x + 4.6, 0, -1, '#4aa0a8')
    M.man(p, x - 4.6, .1, 5.5, top='#f08a5a', legs='#3a4a6a', hair='#3a2018', sit=True, long=True, near=(x - 2.5, 2.95 - .2 * press), far=(x - 3.0, 2.7), nod=8)
    M.man(p, x + 4.6 + .05 * zap * math.sin(f.t * 70), .1, 5.5, top='#7a6ad0', legs='#3a4a6a', hair='#b8803a', sit=True, long=True, face=-1, near=(x + 2.6, 2.75), far=(x + 3.0, 2.7), lean=-5 * zap)
    p.box(x - 2.9, 2.5, x - 1.9, 2.72 - .08 * press, '#201633', r=.04)
    p.box(x + 2.0, 2.5, x + 3.0, 2.66, '#d5dde4', r=.04)
    pts = curve([(x - 1.9, 2.58), (x - .8, 2.9), (x + .8, 2.5 + .1), (x + 2.0, 2.58)], 8, False)
    p.line(pts, '#201633', .10)
    if zap > 0:
        p.line(pts, '#8fe6ff', .07, zap)
        p.lamp(x + 2.5, 2.8, 2.6, (.6, .95, 1), .9 * zap)
        for k in range(5):
            a = k * 1.3 + f.t * 9
            p.line([(x + 2.5, 2.8), (x + 2.5 + .45 * math.cos(a), 2.95 + .4 * math.sin(a)), (x + 2.5 + .95 * math.cos(a + .3), 3.0 + .85 * math.sin(a + .3))], '#dff6ff', .05, zap)


def studio_wall(p, tone='#5fb0b0', low='#3a8088'):
    p.box(-30, 0, 30, 14, p.shade(0, 12, 0, 0, [(0, low), (1, tone)]))
    floor(p, 0, '#2c6068', '#a0dcd8')


@shot('br2')
def s_br2(f, t):
    f.view(0, 3.5, 122 + 3 * t, 600)
    f.sky([(-3, '#1f4a50'), (12, '#3a8088')])
    u = (t - 1.1) % 1.5
    press = f.k(f.i, 1.0, .1) * (1 if u < .35 else 0)
    zap = f.k(f.i, 1.1, .05) * math.exp(-5 * max(0, u - .05)) if t > 1.1 else 0
    with f.world() as p:
        studio_wall(p)
        two_students(p, f, press, zap)
    f.bloom(.5, 198)
    f.big(f.i, 'A REAL SHOCK', 165, 130, WHITE, delay=1.2)


@shot('br3')
def s_br3(f, t):
    f.view(0, 3.8, 88, 590)
    f.sky([(-3, '#1f4a50'), (12, '#3a8088')])
    a, b = f.k(f.i, .1, .2), f.k(f.i, 1.15, .2)
    with f.world() as p:
        p.box(-30, -8, -.12, 14, '#2f8f8a')
        p.box(.12, -8, 30, 14, '#8a3a4a')
        p.box(-30, -8, -.12, 0, '#1f5f60')
        p.box(.12, -8, 30, 0, '#5a2030')
        for s, k in ((-1, a), (1, b)):
            x = 5.4 * s
            p.box(x - 3.6, 2.2, x + 3.6, 2.5, '#f0e6d2')
            M.seat(p, x - 2.2, 0, 1, '#4a3a6a')
            M.man(p, x - 2.2, .1, 5.5, top='#f08a5a', legs='#3a4a6a', hair='#3a2018', sit=True, long=True, near=(x - .1 + (.9 * math.sin(f.t * 3) if s < 0 else 0), 3.0), far=(x - .4, 2.7), nod=8)
            for q, (w, tone) in enumerate((('HARM', M.CORAL), ("DON'T", '#6fe8a4'))):
                xx = x + .6 + 1.55 * q
                p.box(xx - .68, 2.5, xx + .68, 3.0, tone if s < 0 or q == 0 else '#6a6070', edge='#201633', ew=.05, r=.08)
                M.words(p, w, xx, 2.60, .42, '#201633', fit=1.2)
        coatman(p, .9, 0, 6.5, top='#e8ecf2', near=(3.2, 5.2), far=(2.0, 3.4), a=b)
        p.box(-.12, -8, .12, 14, '#fff6e0')
    f.bloom(.5, 200)
    f.label('YOU CHOOSE', -5.4, 7.6, 92, M.MINT, a)
    f.label('YOU ARE TOLD', 5.4, 7.6, 92, '#ffd0c4', b)


def beep_line(p, f, x0, x1, u, tone):
    """A key, a wave that runs, and a bell."""
    p.line([(x0, 0), (x1, 0)], '#4a5a80', .10)
    p.box(x0 - .75, -.5, x0 + .75, .35 - .2 * (u < .15), '#f0e6d2', edge='#201633', ew=.08, r=.12)
    pts = [(x, .9 * math.sin((x - x0) * 3.2 - f.t * 9) * math.exp(-((x - mix(x0, x1, u)) / .9) ** 2)) for x in np.linspace(x0 + .8, x1, 90)]
    p.line(pts, tone, .13)
    ring = cl((u - .92) * 12)
    p.lamp(x1, .4, 3.0, tone, .7 * ring)
    p.poly(curve([(x1 - .9, -.6), (x1 - .62, .5), (x1, 1.15), (x1 + .62, .5), (x1 + .9, -.6)], 6), mix_hex('#8a6a2a', '#ffd25a', .4 + .6 * ring), edge='#3a2a10', ew=.08)
    p.disc(x1, -.75, .22, '#ffd25a')


@shot('br4')
def s_br4(f, t):
    f.view(0, .4, 98 + 2 * t, 560)
    wash(f, '#0c1428', '#26365c', '#0c1428', y=(-6, 0, 6))
    u = cl(((t - .7) % 1.5) / .9)
    with f.world() as p:
        beep_line(p, f, -6.2, 5.6, u, M.ICE)
        M.palm(p, -6.2, .5 - .25 * (u < .15), -62, 1.15, 'press', sleeve='#f08a5a', flip=-1, arm=9)
        k = f.k(f.i, 1.6, .5)
        p.line([(-6.2, -2.0), (mix(-6.2, 5.6, k), -2.0)], M.AMBER, .10)
        for x in (-6.2, mix(-6.2, 5.6, k)):
            p.line([(x, -1.7), (x, -2.3)], M.AMBER, .10)
    f.bloom(.8, 170)
    f.label('BEEP', 5.6, 2.0, 92, GOLD, cl((u - .9) * 10))
    f.label('HOW LONG?', -.3, -1.75, 80, M.AMBER, f.k(f.i, 2.0, .2))


@shot('br5')
def s_br5(f, t):
    f.view(0, .2, 90 + 2 * t, 560)
    wash(f, '#0c1428', '#26365c', '#0c1428', y=(-6, 0, 6))
    k = f.k(f.i, .25, .9)
    far = mix(3.0, 5.3, f.k(f.i, .9, .8))
    with f.world() as p:
        p.c.save()
        p.c.translate(0, 2.0)
        beep_line(p, f, -6.6, 3.0, cl((f.t * .9) % 1.4), M.MINT)
        p.c.restore()
        p.c.save()
        p.c.translate(0, -1.7)
        beep_line(p, f, -6.6, far, cl((f.t * .9) % 1.4), M.CORAL)
        p.c.restore()
        p.line([(3.0, 3.6), (3.0, -3.2)], '#ffffff', .05, .6, dash=[.25, .2])
        if far > 3.2:
            p.line([(3.1, -3.0), (far, -3.0)], M.CORAL, .12)
    f.bloom(.7, 175)
    f.label('FREE', -7.6, 1.75, 66, M.MINT, 1, align='r')
    f.label('ORDERED', -7.6, -1.95, 60, '#ffc0b4', 1, align='r')
    f.label('370 ms', -1.7, 2.7, 58, WHITE, k)
    f.label('437 ms', -1.2, -1.0, 58, WHITE, f.k(f.i, 1.2, .3))
    f.big(f.i, 'IT FEELS LATER', 160, 125, M.CORAL, delay=1.1)


@shot('br6')
def s_br6(f, t):
    f.view(0, 0, 100, 555)
    f.sky([(-6, '#07060f'), (0, '#1a1640'), (6, '#07060f')], .9)
    d = 1.2 + 4.2 * ss(t / 3.0)
    with f.world() as p:
        p.lamp(-d, 0, 7, (1, .7, .4), .35)
        p.lamp(d + 1, 0, 6, (1, .2, .3), .5)
        M.palm(p, -d + .4, .2 + .15 * math.sin(f.t * 1.2), 6, 1.45, 'press', sleeve='#f08a5a', arm=7)
        M.lamp(p, d + 1.6, .3 - .15 * math.sin(f.t * 1.2), .95, (1, .22, .3), .9)
        n = 9
        for k in range(n):                                          # the chain between them comes apart
            u = (k + .5) / n
            x = mix(-d + .6, d + .5, u)
            drop = 2.2 * cl((t - 1.0) * .7) ** 2 * math.sin(math.pi * u) * (1 + .4 * math.sin(k * 5))
            with p.at(x, .2 - drop, 40 * drop * math.sin(k * 3), 1):
                p.box(-.34, -.14, .34, .14, None, 1 - .5 * cl(drop), edge='#c8d0e4', ew=.09, r=.14)
    f.bloom(.8, 170)
    f.label('YOUR FINGER', -4.6, 3.0, 66, WHITE, f.k(f.i, .4, .3))
    f.label('WHAT IT DID', 4.8, 3.0, 66, '#ffc0b4', f.k(f.i, 1.2, .3))


@shot('br7')
def s_br7(f, t):
    f.view(0, 0, 100 + 3 * t, 555)
    wash(f, '#1a2a38', '#4a7088', '#24384a', (0, 1, 9, (1, .95, .8), .4), (-6, 0, 6))
    with f.world() as p:
        with p.at(0, .1, -3):
            p.box(-5.0, -4.6, 5.0, 4.4, '#000000', .3)
            p.box(-5.2, -4.4, 4.8, 4.6, '#fffaf0', edge='#b8ac94', ew=.05)
            M.words(p, 'SENSE OF AGENCY UNDER COERCION', -.2, 3.55, .55, '#201633', fit=8.6)
            p.line([(-4.5, 3.15), (4.1, 3.15)], '#b81f36', .07)
            r = np.random.default_rng(2)
            for n in range(9):
                p.line([(-4.5, 2.6 - .42 * n), (-.4 - .8 * r.random(), 2.6 - .42 * n)], '#a09a94', .10)
            for n in range(20):                                     # twenty people, a small group
                M.man(p, .45 + .40 * (n % 10), 1.25 - 1.6 * (n // 10), 1.35, top=('#f08a5a', '#7a6ad0')[n % 2], long=True, shadow=False, face=(-1) ** n)
            for n in range(5):
                p.line([(-4.5, -1.6 - .42 * n), (4.1 - 1.8 * (n == 4), -1.6 - .42 * n)], '#a09a94', .10)
    f.bloom(.35, 218)
    f.label('A SMALL GROUP', 2.3, -1.0, 46, (1, .85, .5), f.k(f.i, .2, .2))
    stamp(f, 'NOT AN EXCUSE', 0, -2.45, 112, M.CORAL, f.k(f.i, 1.2, .18), -7)


# --- passing it on ---------------------------------------------------------------------------------------------------------
@shot('ch1')
def s_ch1(f, t):
    f.view(0, 2.4, 72 + 2 * t, 560)
    wash(f, '#0a0612', '#3a2450', '#1a1028', y=(-8, 2, 12))
    g = mix(.6, 6.4, f.k(f.i, .4, 1.4))
    with f.world() as p:
        p.lamp(0, -7, 12, (1, .25, .3), .5)
        for s in (-1, 1):
            x0, x1 = (g / 2, 30) if s > 0 else (-30, -g / 2)
            p.box(x0, -14, x1, 0, p.shade(0, 0, 0, -10, [(0, '#c9694a'), (.12, '#6a3a4a'), (1, '#1a0f24')]))
            p.box(x0, -.45, x1, 0, '#e08a62')
            for k in range(5):
                y = -1.6 - 1.7 * k
                p.line([(g / 2 * s, y), (g / 2 * s + s * (1 + k % 2), y - .3)], '#1a0f24', .10)
        M.man(p, -g / 2 - 1.5, 0, 6.2, near=(-g / 2 + .2, 4.4), far=(-g / 2 - .3, 3.6), lean=6)
        M.desk(p, g / 2 + 3.6, 0, 4.8)
        M.small_machine(p, g / 2 + 3.6, 2.45, 1.25, .5)
    f.bloom(.6, 178)
    f.big(f.i, 'MORE DISTANCE', 165, 125, WHITE, delay=.5)


@shot('ch2')
def s_ch2(f, t):
    M.scene(f, (.6, 4.7, 96 + 2 * t, 590), mix(.5, .56, f.k(f.i, 2.2, .1)), you=False, him=0, coat_x=-8.8)
    with f.world() as p:
        M.seat(p, 1.0)
        M.man(p, 1.0, .1, 5.8, top='#a85a8a', legs='#3a3450', hair='#6a4a2a', sit=True, near=(3.0, 3.0), far=(2.8, 2.7), lean=3)
        M.seat(p, -3.4, 0, 1, '#8a5a3a')
        M.man(p, -3.4, .1, 5.7, sit=True, near=(-1.9, 3.7), far=(-2.1, 3.4), nod=14)
        with p.at(-1.75, 4.05, -14):
            p.box(-.75, -.95, .75, .95, '#fffaf0', edge='#b8ac94', ew=.04)
            for n in range(6):
                p.line([(-.55, .65 - .24 * n), (.45, .65 - .24 * n)], '#5a5464', .06)
    f.bloom(.4, 212)
    say(f, -1.2, 7.5, 'BLUE: SKY, INK, BOX, LAMP', f.k(f.i, .5, .2), size=56, tail=(-1.0, -1))
    f.label('YOU', -3.4, 5.25, 66, GOLD, f.k(f.i, .1, .2))


@shot('ch3')
def s_ch3(f, t):
    f.view(0, 0, 92 + 3 * t, 575)
    wash(f, '#2a0f20', '#8a3040', '#3a1428', y=(-6, 0, 6))
    k = 37 / 40 * eo(cl((t - .1) / 1.3)) + .006 * math.sin(f.t * 23)
    with f.world() as p:
        p.lamp(0, -2, 11, (1, .4, .3), .4)
        r = 7.6
        cy = -3.4
        p.disc(0, cy, r * 1.06, '#c4d0d8', edge='#3e4a54', ew=.3)
        p.disc(0, cy, r, M.PAPER)
        p.poly([(0, cy)] + [((r * .98) * math.cos(a), cy + (r * .98) * math.sin(a)) for a in np.linspace(math.radians(170 - 160 * k), math.radians(170), 40)], '#ff9a7a', .75)
        for n in range(41):
            a = math.radians(170 - 160 * n / 40)
            q = .80 if n % 5 == 0 else .88
            p.line([(r * q * math.cos(a), cy + r * q * math.sin(a)), (r * .95 * math.cos(a), cy + r * .95 * math.sin(a))], '#201633', .10 if n % 5 == 0 else .05)
            if n % 10 == 0:
                M.words(p, str(n), r * .68 * math.cos(a), cy + r * .68 * math.sin(a) - .3, .95, '#201633')
        a = math.radians(170 - 160 * k)
        p.line([(0, cy), (r * .84 * math.cos(a), cy + r * .84 * math.sin(a))], '#b81f36', .24)
        p.disc(0, cy, .6, '#201633')
    f.bloom(.4, 208)
    f.big(f.i, '37 OF 40', 160, 150, WHITE, delay=.9)


def pointing_row(f, cam):
    """Four stands in a row; everybody passes it to the right, and the last stand is empty."""
    f.view(*cam)
    wash(f, '#120a1e', '#3a2458', '#160c26', y=(-4, 4, 13))
    with f.world() as p:
        floor(p, -1.6, '#3a2350', '#7a5a94', half=200)
        for n, (name, tone) in enumerate((('READS', M.YOU), ('PRESSES', '#a85a8a'), ('GIVES ORDERS', M.COAT), ('THE EXPERIMENT', M.ICE))):
            x = 9.5 * n
            p.poly([(x - 3.6, 13), (x + 3.6, 13), (x + 2.6, 0), (x - 2.6, 0)], tone, .10)
            p.lamp(x, 3.4, 6, tone, .34)
            p.box(x - 2.4, -1.6, x + 2.4, 0, '#5a3a74', edge='#1a0f28', ew=.08, r=.08)
            M.words(p, name, x, -1.18, .85, '#ffe9c8', fit=4.2)
            wob = .12 * math.sin(f.t * 7 + n)
            if n == 0:
                M.man(p, x, 0, 6.2, near=(x + 2.4, 4.9 + wob), far=(x + .9, 3.4))
                p.box(x + .55, 2.9, x + 1.5, 4.0, '#fffaf0', edge='#b8ac94', ew=.04)
            elif n == 1:
                M.man(p, x, 0, 6.2, top=tone, hair='#6a4a2a', near=(x + 2.4, 4.9 + wob), far=(x + .6, 2.6))
            elif n == 2:
                coatman(p, x, 0, 6.4, near=(x + 2.5, 5.0 + wob), far=(x + .8, 3.0))
            else:
                p.poly(curve([(x - 1.9, 0), (x - 1.9, 4.2), (x - 1.0, 6.1), (x + 1.0, 6.1), (x + 1.9, 4.2), (x + 1.9, 0)], 6), '#cfeeff', .14, edge='#e6f7ff', ew=.08)
                atom(p, x, 3.1, 1.25, f.t)
            if n < 3:
                q = (f.t * 1.2) % 1
                for d in range(3):
                    p.poly([(x + 3.3 + .75 * d, 4.65), (x + 3.85 + .75 * d, 4.95), (x + 3.3 + .75 * d, 5.25)], '#ffd25a', .3 + .7 * max(0, math.sin(6.3 * (q - d / 3))))


@shot('ch4')
def s_ch4(f, t):
    pointing_row(f, (mix(1.5, 4.0, ss(t / 2.5)), 2.75, 88, 545))
    f.bloom(.7, 175)
    f.big(f.i, '"NOT ME. HIM."', 160, 125, WHITE, delay=.8)


@shot('ch5')
def s_ch5(f, t):
    pointing_row(f, (mix(10.5, 14.0, ss(t / 1.6)), 2.9, 96, 550))
    f.bloom(.7, 175)
    f.big(f.i, '"NOT ME. HIM."', 160, 125, '#c4cad6', delay=.6)


@shot('ch6')
def s_ch6(f, t):
    pointing_row(f, (mix(20, 27.4, ss(t / 1.7)), 2.45, mix(88, 98, ss(t / 2)), 545))
    f.bloom(.8, 170)
    f.big(f.i, 'NOBODY IN THERE', 160, 130, M.ICE, delay=1.1)


# --- the game show ----------------------------------------------------------------------------------------------------------------
HOT, CYAN = '#ff3f9a', '#35d6f0'


def bulbs_line(p, pts, t, r=.14, tone='#ffe08a', step=5):
    for n, (x, y) in enumerate(pts):
        a = .45 + .55 * (int(t * 6 + n) % step < step - 2)
        p.disc(x, y, r, mix_hex('#6a3a20', tone, a))
        if n % 3 == 0:
            p.lamp(x, y, r * 7, tone, .16 * a)


def show_stage(p, f, spin=0.):
    """The studio: a round stage, fans of light and a wall of bulbs."""
    p.box(-40, 0, 40, 26, p.shade(0, 22, 0, 0, [(0, '#1a0a30'), (.6, '#4a1460'), (1, '#8a1f70')]))
    for n in range(7):
        a = math.radians(-54 + 18 * n + 7 * math.sin(f.t * 1.3 + n))
        x0, y0 = -12 + 4 * n, 20
        p.poly([(x0 - .3, y0), (x0 + .3, y0), (x0 + 21 * math.sin(a) + 2.6, -.5), (x0 + 21 * math.sin(a) - 2.6, -.5)], HOT if n % 2 else CYAN, .13)
    for r in (8.6, 10.4, 12.2):
        p.line([(r * math.cos(u), 1 + r * math.sin(u)) for u in np.linspace(0, math.pi, 50)], HOT if r != 10.4 else CYAN, .28)
        bulbs_line(p, [(r * math.cos(u), 1 + r * math.sin(u)) for u in np.linspace(.03, math.pi - .03, 34)], f.t, .16)
    p.box(-40, -14, 40, 0, p.shade(0, 0, 0, -8, [(0, '#6a2a90'), (1, '#160824')]))
    p.disc(0, -.3, 12.5, '#c23fa8', .55, squash=.10)
    p.line([(-40, 0), (40, 0)], '#ffb0e0', .08)


def console(p, x, y, lever, s=1., face=1):
    """The lever of the game: one slot with 460 at its end."""
    with p.at(x, y, 0, s, sx=s * face):
        p.poly([(-1.9, 0), (1.9, 0), (1.5, 2.9), (-1.5, 2.9)], p.shade(-2, 0, 2, 0, [(0, '#2a1450'), (.5, '#2a1450'), (.52, '#4a2a80'), (1, '#5a3a94')]), edge='#ffb0e0', ew=.06)
        p.box(-1.25, 2.9, 1.25, 3.15, '#ffd25a')
        lx = mix(-.95, .95, lever)
        p.line([(0, 2.9), (lx * 1.1, 4.4)], '#dfe7ee', .20)
        p.disc(lx * 1.1, 4.45, .32, '#ff2f4a', edge='#5a0a18', ew=.05)


def booth(p, f, x, y, shout, s=1.):
    """The other player sits in a glass capsule."""
    with p.at(x, y, 0, s):
        p.lamp(0, 3.4, 5.6, (1, .3, .3) if shout > .2 else (.4, .9, 1), .5)
        p.poly(curve([(-2.4, 0), (-2.5, 4.2), (-1.4, 6.6), (1.4, 6.6), (2.5, 4.2), (2.4, 0)], 6), '#cfeeff', .13, edge='#e6f7ff', ew=.10)
        M.strapped(p, 0, .15, -1, shout, f.t, h=5.2, top='#3f9ad0')
        p.box(-2.9, -.35, 2.9, .15, '#ffd25a', edge='#6a4310', ew=.06)


def host(p, f, x, y=0., h=6.2, talk=1., **k):
    M.man(p, x, y, h, **dict(dict(top='#e02a86', legs='#2a1236', wear='suit', tie='#35d6f0', hair='#c89040', long=True, near=(x + .75, y + h * .80), far=(x + 1.6, y + 3.9 + .3 * math.sin(f.t * 4) * talk)), **k))
    p.line([(x + .72, y + h * .775), (x + .62, y + h * .835)], '#14101c', .13)
    p.disc(x + .59, y + h * .85, .15, '#c3ced8')


def heads(p, f, y, n=16, wave=0., tone='#12071e', wide=26., size=5.4):
    """The audience from behind."""
    for k in range(n):
        x = -wide / 2 + wide * (k + .5) / n + .25 * math.sin(k * 5)
        yy = y + .15 * math.sin(f.t * 6 + k * 1.7) * wave + .3 * math.sin(k * 3)
        p.disc(x, yy + 1.25, .62, tone, squash=1.15)
        p.poly(curve([(x - 1.1, yy - 2), (x - .95, yy + .2), (x, yy + .75), (x + .95, yy + .2), (x + 1.1, yy - 2)], 5), tone)
        if wave and k % 2 == 0:
            s = (-1) ** (k // 2)
            p.line([(x + s * .8, yy + .1), (x + s * 1.1, yy + 1.4), (x + s * (.9 + .25 * math.sin(f.t * 8 + k)), yy + 2.6)], tone, .36)


@shot('tv1')
def s_tv1(f, t):
    f.view(0, .9, 88 + 3 * t, 560)
    wash(f, '#2a1a10', '#8a5a34', '#4a2c1a', (0, 3, 10, (1, .85, .55), .4), (-6, 0, 6))
    off = f.k(f.i, 2.0, .25)
    with f.world() as p:
        for x in np.arange(-13, 14, 1.7):
            for y in np.arange(-3, 7, 1.9):
                p.poly([(x, y + .5), (x + .5, y), (x, y - .5), (x - .5, y)], '#e0b060', .16)
        p.box(-14, -8, 14, -3.8, '#5a3626')
        p.box(-6.0, -3.6, 6.0, 4.6, p.shade(-6, 4, 6, -4, [(0, '#a8683c'), (1, '#5a3220')]), edge='#2e1a12', ew=.14, r=.6)
        for s in (-1, 1):
            p.line([(s * 4.4, -3.6), (s * 5.0, -4.6)], '#c98a4a', .28)
            p.line([(s * .3, 4.6), (s * 2.6, 6.9)], '#c3ced8', .09)
        scr = curve([(-5.3, -2.7), (-5.5, .5), (-5.2, 3.7), (-1, 4.0), (2.8, 3.7), (3.0, .5), (2.8, -2.7), (-1, -2.95)], 7)
        p.poly(scr, '#1a1c20', edge='#d8b880', ew=.16)
        with p.clip(scr):
            p.box(-6, -3, 4, 4.2, '#8e949a')
            p.box(-6, -3, 4, -.9, '#5a6066')
            with p.at(-1.6, -2.7, 0, .74):
                gray = dict(top='#c8ccd0', legs='#3a3e44', skin='#e0e2e4', hair='#2a2c30')
                M.desk(p, 3.2, 0, 4.6, 2.45, '#4a4e54')
                p.box(1.6, 2.45, 4.6, 3.9, '#b8bec4', edge='#2a2c30', ew=.06)
                M.man(p, .2, 0, 5.7, sit=True, near=(1.7, 3.0), **gray)
                M.man(p, -3.2, 0, 6.2, near=(-2.0, 3.6), wear='coat', glasses=True, **dict(gray, top='#a0a6ac'))
            for y in np.arange(-3, 4.2, .16):
                p.line([(-6, y), (4, y)], '#000000', .05, .20)
            yy = -3 + (f.t * 2.3 % 7.4)
            p.box(-6, yy, 4, yy + .7, '#ffffff', .10)
            if off > 0:                                              # switched off with a click
                p.box(-6, -3, 4, 4.2, '#0a0c10', off)
                p.disc(-1.2, .5, .35 + 2.2 * (1 - off), '#ffffff', 1 - .7 * off, squash=.2 + .8 * off)
        for q, y in enumerate((2.6, 1.2)):
            p.disc(4.5, y, .52, '#e8d8b0', edge='#5a3220', ew=.08)
            p.line([(4.5, y), (4.5 + .4 * math.cos(1 + q + off * 2), y + .4 * math.sin(1 + q + off * 2))], '#5a3220', .10)
        for y in np.arange(-2.6, .3, .35):
            p.line([(3.7, y), (5.3, y)], '#3a2014', .10)
    f.bloom(.5, 195)
    f.big(f.i, 'SMARTER NOW?', 165, 130, GOLD, delay=1.9)


@shot('tv2')
def s_tv2(f, t):
    f.view(0, mix(7.6, 6.0, ss(t / 3.4)), mix(34, 50, ss(t / 3.4)), 590)
    f.sky([(-10, '#160824'), (20, '#1a0a30')])
    with f.world() as p:
        show_stage(p, f)
        console(p, -4.6, 0, .1)
        booth(p, f, 4.9, .3, 0)
        host(p, f, -.6, 0)
        p.box(-6.2, 9.0, 6.2, 12.0, '#1a0a26', edge='#ffd25a', ew=.18, r=.4)
        M.words(p, 'THE BIG GAME', 0, 9.75, 1.9, '#ffe08a')
        heads(p, f, -3.6, 18, 1, wide=40)
    f.bloom(.9, 165)
    f.big(f.i, 'FRANCE, 2010', 160, 120, WHITE, delay=.2)


@shot('tv3')
def s_tv3(f, t):
    f.view(.4, 4.2, 82 + 2 * t, 590)
    f.sky([(-10, '#160824'), (20, '#1a0a30')])
    k = f.k(f.i, .9, .25)
    with f.world() as p:
        show_stage(p, f)
        x = -5.4
        console(p, x + 2.4, 0, .15 + .3 * k, 1.05)
        M.man(p, x, 0, 6.0, top='#ff8a3a', legs='#3a2a5a', hair='#2a1a14', near=(x + 1.9 + .6 * k, 4.6), far=(x + 1.6, 3.4), step=.2)
        booth(p, f, 5.0, .3, k)
        if k > 0:
            pts = [(x + 4.4, .8), (x + 6, .3), (2.4, .4), (3.0, 1.2)]
            p.line(curve(pts, 8, False), '#ffe08a', .16, .5 + .5 * math.sin(f.t * 40))
    f.bloom(.8, 170)
    say(f, -2.0, 8.0, 'WRONG!', f.k(f.i, .1, .2), HOT, WHITE, 80, (1.2, -.6))


@shot('tv4')
def s_tv4(f, t):
    f.view(0, 1.8, 74, 560)
    wash(f, '#1a0a30', '#6a1a74', '#1a0a30', y=(-6, 3, 11))
    with f.world() as p:
        for n in range(6):
            a = math.radians(-40 + 16 * n + 8 * math.sin(f.t * 1.6 + n))
            p.poly([(-8 + 3.2 * n, 11), (-7.6 + 3.2 * n, 11), (-8 + 3.2 * n + 18 * math.sin(a) + 2, -6), (-8 + 3.2 * n + 18 * math.sin(a) - 2, -6)], HOT if n % 2 else CYAN, .14)
        for row in range(3):
            y = 1.6 - 2.9 * row
            p.box(-20, y - 9, 20, y + .3, ('#3a1450', '#4a1a60', '#5a2070')[row])
            for k in range(9 - row):
                r = np.random.default_rng(k + 20 * row)
                x = (k - (8 - row) / 2) * (3.0 + .35 * row) + .4 * math.sin(row * 3)
                up = math.sin(f.t * 7 + k * 1.3 + row) * .35
                M.man(p, x, y - 3.4, 5.4 + .5 * row, top=('#ff8a3a', '#35b6d8', '#ffd25a', '#8a5ad0', '#4ac08a', '#e8536a')[int(6 * r.random())], hair=('#2a1a14', '#c89040', '#5a3a2a', '#8a8078')[int(4 * r.random())], long=r.random() < .45,
                      near=(x + .9, y + 2.7 + up), far=(x - .9, y + 2.6 - up), nod=-6, shadow=False, face=1 if k % 2 else -1)
        for n, (x, y, text) in enumerate(((-6.6, 5.4, 'GO ON!'), (.4, 6.1, 'KEEP GOING!'), (7.0, 5.3, 'GO ON!'))):
            with p.at(x, y + .2 * math.sin(f.t * 6 + n), 4 * math.sin(f.t * 5 + n)):
                p.box(-.1, -2.8, .1, -.4, '#c98a4a')
                p.box(-2.5, -.8, 2.5, .9, '#fffaf0', edge=HOT, ew=.12)
                M.words(p, text, 0, -.42, 1.25, '#5a1050', fit=4.4)
    f.bloom(.7, 180)


@shot('tv5')
def s_tv5(f, t):
    f.view(1.4, 4.2, 122 + 4 * t, 600)
    f.sky([(-10, '#0c0418'), (4, '#2a0a3c'), (14, '#0c0418')])
    with f.world() as p:
        p.poly([(-1.4, 13), (-.8, 13), (2.4, 0), (-3.6, 0)], '#ffe6f4', .20)
        p.lamp(-.6, 4, 6, HOT, .42)
        floor(p, 0, '#3a1450', '#ffb0e0')
        p.disc(-.6, 0, 3.0, '#ff9ad0', .35, squash=.10)
        host(p, f, -.9, 0, 6.6)
    f.bloom(.7, 178)
    for n, (text, d) in enumerate((('PROFESSOR', .1), ('SCIENCE', .8))):
        k = f.k(f.i, d, .2)
        x, y = 5.0, 6.7 - 1.7 * n
        f.label(text, x, y, 96, '#b8a8c8', k)
        if k > .5:
            with f.world() as p:
                w = 2.0 if n == 0 else 1.55
                p.line([(x - w, y + .2), (x - w + 2 * w * f.k(f.i, d + .2, .2), y + .42)], M.CORAL, .12)
    f.label('A MICROPHONE', 5.0, 2.9, 96, GOLD, f.k(f.i, 1.6, .2))


SEGMENT = {'8': [(0, 0), (1, 0), (1, 1), (0, 1), (0, 0), (0, 2), (1, 2), (1, 1)], '1': [(.6, 0), (.6, 2), (.25, 1.6)], '%': None}


@shot('tv6')
def s_tv6(f, t):
    f.view(0, 4.6, 62 + 2 * t, 575)
    f.sky([(-10, '#160824'), (20, '#1a0a30')])
    k = f.k(f.i, .5, .9)
    with f.world() as p:
        show_stage(p, f)
        p.box(-9.6, 1.6, 9.6, 10.6, '#1a0a26', edge='#ffd25a', ew=.30, r=.5)
        rim = [(x, y) for x in np.linspace(-9.2, 9.2, 32) for y in (2.0, 10.2)] + [(x, y) for y in np.linspace(2.6, 9.6, 12) for x in (-9.2, 9.2)]
        bulbs_line(p, rim, f.t, .17, step=4)
        for n, ch in enumerate('81%'):
            x0 = -6.9 + 4.9 * n
            pts = []
            if ch == '%':
                pts = [(x0 + u * 3.6, 3.4 + u * 5.2) for u in np.linspace(0, 1, 11)]
                for cx, cy in ((x0 + .7, 7.6), (x0 + 3.0, 4.4)):
                    pts += [(cx + .85 * math.cos(a), cy + .95 * math.sin(a)) for a in np.linspace(0, 6.28, 11)[:-1]]
            else:
                path = [(x0 + 3.2 * a, 3.4 + 2.6 * b) for a, b in SEGMENT[ch]]
                for (ax, ay), (bx, by) in zip(path, path[1:]):
                    m = max(2, int(math.hypot(bx - ax, by - ay) / .52))
                    pts += [(mix(ax, bx, j / m), mix(ay, by, j / m)) for j in range(m + 1)]
            for j, (x, y) in enumerate(pts):
                on_ = k > .15 + .8 * ((j * 7 + 3 * n) % 11) / 11           # all three figures flicker on together
                p.disc(x, y, .23, '#ff7ab8' if on_ else '#3a1a44')
                if on_ and j % 2 == 0:
                    p.lamp(x, y, 1.3, HOT, .30)
    f.bloom(1., 160)


@shot('tv7')
def s_tv7(f, t):
    f.view(mix(-.4, .4, ss(t / 3)), 0, 84 + 2 * t, 555)
    wash(f, '#202a3a', '#6a7f98', '#34445a', (0, 3, 10, (.9, .95, 1), .35), (-6, 0, 6))
    with f.world() as p:
        p.box(-16, -8, 16, -3.0, '#8a98a8')
        p.box(-9.6, -3.4, 9.6, 2.9, p.shade(0, 3, 0, -3, [(0, '#e8edf2'), (1, '#a8b4c2')]), edge='#4a5868', ew=.14, r=.3)
        for n in range(10):
            x = -7.9 + 1.755 * n
            k = f.k(f.i, .5 + .16 * n, .15)
            p.disc(x, -.7, .68, '#c3ced8', edge='#4a5868', ew=.06)
            p.disc(x, -.7, .54, mix_hex('#4a5868', M.heat(1 + 3.2 * n), k), edge='#2a3442', ew=.05)
            p.disc(x - .15, -.52, .13, '#ffffff', .7)
            M.words(p, str(n + 1), x, .55, .95, '#2a3442')
        p.line([(-8.8, 1.85), (8.8, 1.85)], '#7a8898', .05)
        M.palm(p, mix(-7.9, 7.9, f.k(f.i, .5, 1.75)), -.9, 76, 1.05, 'press', sleeve='#c8344a', arm=9)
    f.bloom(.5, 195)
    f.big(f.i, 'POLAND: 80 PEOPLE', 165, 120, WHITE, delay=.1)


@shot('tv8')
def s_tv8(f, t):
    f.view(0, 3.4, 70 + 2 * t, 580)
    wash(f, '#202a3a', '#5a7090', '#2a3850', y=(-4, 4, 13))
    with f.world() as p:
        floor(p, 0, '#4a5c78', '#a8bcd8')
        for n in range(10):
            x = -11.0 + 2.44 * n
            k = f.k(f.i, .1 + .09 * n, .15) if n != 6 else 0
            p.box(x - 1.05, 0, x + 1.05, 8.6, p.shade(0, 8.6, 0, 0, [(0, '#1c2638'), (1, '#2c3a54')]), edge=mix_hex('#5a7090', M.CORAL, k), ew=.07)
            if k:
                p.lamp(x, 5, 3.2, (1, .25, .3), .5 * k)
            M.lamp(p, x, 7.7, .34, '#ff2f4a', k)
            M.man(p, x - .1, 0, 5.6, top='#e8536a' if k > .5 else '#7a94b8', legs='#1a2436', hair=('#2a1a14', '#c89040', '#5a3a2a')[n % 3], long=n % 2 == 1, near=(x + .75, 5.6) if n != 6 else (x + .3, 2.8), shadow=False, face=1 if n != 6 else -1)
    f.bloom(.7, 178)
    f.big(f.i, '90%', 165, 170, M.CORAL, delay=.5)


@shot('tv9')
def s_tv9(f, t):
    f.view(0, 4.4, 80 + 2 * t, 590)
    wash(f, '#0e0a16', '#3a3048', '#15101f', y=(-4, 5, 14))
    with f.world() as p:
        p.lamp(3, 9, 12, (1, .9, .7), .30)
        floor(p, 0, '#4a3c50', '#8a7a94')
        for x, w in ((-9.6, 7.0), (-1.0, 6.4)):                       # the scenery from behind
            p.box(x - w / 2, 0, x + w / 2, 9.6, '#8a6a4a', edge='#4a3220', ew=.10)
            for q in (x - w / 2 + .3, x, x + w / 2 - .3):
                p.box(q - .18, 0, q + .18, 9.6, '#c99a64', edge='#5a3a20', ew=.04)
            for y in (.4, 4.8, 9.2):
                p.box(x - w / 2, y - .18, x + w / 2, y + .18, '#c99a64', edge='#5a3a20', ew=.04)
            p.line([(x + 1.6, 5.2), (x + 3.6, 0)], '#a87a48', .24)
            M.words(p, 'PROP', x, 6.4, 1.3, '#4a3220', .8, turn=-6)
        p.box(5.0, 0, 6.6, 1.6, '#5a3626', edge='#2e1a12', ew=.06)
        M.man(p, 5.8, 0, 5.7, top='#3f9ad0', legs='#3a4450', hair='#6a5a50', sit=True, near=(7.05, 3.75 + .15 * math.sin(f.t * 2)), far=(6.9, 2.9), nod=-6, wear='suit', tie='#ffd25a')
        p.box(6.95, 3.55 + .15 * math.sin(f.t * 2), 7.45, 4.15 + .15 * math.sin(f.t * 2), '#fffaf0', edge='#8a7a6a', ew=.04)
        for k in range(3):
            u = (f.t * .5 + k / 3) % 1
            p.disc(7.2 + .12 * math.sin(u * 9 + k), 4.4 + .9 * u, .09 + .12 * u, '#ffffff', .3 * (1 - u))
        p.line(curve([(4.9, .5), (3.6, .1), (2.8, .5), (2.4, .2)], 8, False), '#14101c', .16)     # an unplugged cable
        p.box(1.9, .05, 2.5, .45, '#14101c')
        for d in (.12, .3):
            p.line([(1.9, d), (1.62, d)], '#ffd25a', .06)
    f.bloom(.5, 190)
    say(f, 8.0, 6.7, 'WAS I GOOD?', f.k(f.i, 1.0, .2), size=62, tail=(-1.2, -1))
    f.big(f.i, 'ALL FAKE', 165, 140, WHITE, delay=.2)


@shot('tv10')
def s_tv10(f, t):
    f.view(0, 3.9, 84 + 2 * t, 590)
    wash(f, '#2a1a2e', '#7a5470', '#3a2438', y=(-4, 4, 12))
    slide = 3.6 * f.k(f.i, 1.5, .8)
    with f.world() as p:
        p.lamp(0, 6, 9, (1, .9, .75), .45)
        floor(p, -.6, '#5a3a50', '#c89ab8')
        p.line([(-14, 7.4), (14, 7.4)], '#d8dde8', .22)
        for s in (-10.4, 10.4):
            p.line([(s, 7.4), (s, -.6)], '#d8dde8', .22)
        kit = ((M.COAT, 'coat'), ('#e02a86', 'suit'), ('#2f4a8a', 'suit'), ('#f4f6f8', 'coat'), ('#4a4a52', 'suit'), ('#5f8a4a', 'shirt'), ('#c86a2a', 'suit'))
        for n, (tone, wear) in enumerate(kit):                         # authority comes in many sizes
            x = -8.6 + 3.6 * n - slide
            q = 1.0 if abs(x) < 1.9 else 0.
            tilt = 2.5 * math.sin(f.t * 2 + n) + 6 * (0 < slide < 3.6)
            with p.at(x, 7.3, tilt):
                p.line([(0, 0), (0, -.5)], '#c3ced8', .08)
                p.line([(-1.0, -1.1), (0, -.55), (1.0, -1.1)], '#c98a4a', .12)
                hem = -5.9 if wear == 'coat' else -4.4
                dark = M.tint(tone, .66)
                if q:
                    p.lamp(0, -3, 4.6, (1, .95, .8), .5)
                for s in (-1, 1):
                    p.poly([(s * .9, -1.15), (s * 1.25, -1.35), (s * 1.55, -4.3), (s * 1.10, -4.4)], dark, edge=M.tint(tone, .45), ew=.05)
                p.poly([(-1.05, -1.0), (1.05, -1.0), (1.15, hem), (-1.15, hem)], p.shade(-1.2, 0, 1.2, 0, [(0, dark), (.46, dark), (.5, tone), (1, tone)]), edge=M.tint(tone, .45), ew=.05)
                p.poly([(-.35, -.95), (.35, -.95), (0, -2.5)], '#fffaf0')
                p.poly([(-.10, -1.05), (.10, -1.05), (.14, -2.0), (0, -2.35), (-.14, -2.0)], ('#2a2a44', CYAN, '#e0a030', '#c22b3c', '#8a1a2c', '#5a3a2c', '#201633')[n])
                p.line([(0, -2.5), (0, hem)], M.tint(tone, .45), .05)
    f.bloom(.5, 192)
    f.big(f.i, 'IT ONLY HAS TO FIT', 165, 120, GOLD, delay=1.5)


# --- the empty box -------------------------------------------------------------------------------------------------------------------
@shot('fa1')
def s_fa1(f, t):
    k = f.k(f.i, 1.5, 1.0) ** 1.4
    z = mix(16.6, 15.4, k)
    M.inside(f, (46, 17.5, z), 30, None)
    parts = ((-10, -14, 37, 64, -62, 14, 14), (27, -14, 37, 32, 4, -60, -8), (27, 18, 37, 32, -6, 62, 10), (64, -14, 38, 64, 66, -8, -16))
    for n, (x0, y0, w, h, dx, dy, turn) in enumerate(parts):            # the front in four sheets, blown off
        with f.world() as p:
            cx, cy = x0 + w / 2 + dx * k, y0 + h / 2 + dy * k
            with p.at(cx, cy, turn * k):
                p.box(-w / 2, -h / 2, w / 2, h / 2, p.shade(0, h / 2, 0, -h / 2, [(0, '#a9c8d3'), (1, '#5f8799')]), edge='#dff0f6', ew=.4)
                p.box(-w / 2 + 1, -h / 2 + 1, w / 2 - 1, h / 2 - 1, None, edge='#4c7285', ew=.2)
                for sx in (-1, 1):
                    for sy in (-1, 1):
                        p.disc(sx * (w / 2 - 2.2), sy * (h / 2 - 2.2), .7, '#cfdde4', edge='#4c7285', ew=.15)
    f.burst(46, 17, f.q[f.i][0] + 1.5, 70, 60, '#dfe7ee', .5, 1.4, 3, 40, up=False)
    f.bloom(.7, 172)
    f.big(f.i, 'THE LEGEND', 165, 130, WHITE, delay=.1, until=None) if t < 1.5 else None


@shot('fa2')
def s_fa2(f, t):
    f.view(0, 7.2, 46 + 2.5 * t, 560)
    f.sky([(-10, '#050309'), (30, '#0c0716')])
    with f.world() as p:
        p.box(-17, 0, 17, 17, p.shade(0, 17, 0, 0, [(0, '#241838'), (1, '#33244c')]))
        p.poly([(-17, 0), (17, 0), (22, -4), (-22, -4)], '#4a3666')
        p.poly([(-17, 17), (17, 17), (22, 21), (-22, 21)], '#1c1230')
        for s in (-1, 1):
            p.poly([(s * 17, 0), (s * 17, 17), (s * 22, 21), (s * 22, -4)], p.shade(s * 17, 0, s * 22, 0, [(0, '#2a1c40'), (1, '#5f8799')]))
        a = .05 * math.sin(f.t * 1.1)
        lx, ly = 9 * math.sin(a), 17 - 7.2 * math.cos(a)
        p.line([(0, 17), (lx, ly)], '#0c0716', .12)
        p.lamp(lx, ly - .4, 13, (1, .9, .65), .55)
        p.poly([(lx - .3, ly - .4), (lx + .3, ly - .4), (lx + 6, 0), (lx - 6, 0)], '#ffe9b8', .10)
        p.disc(lx, ly - .45, .48, '#fff6d8')
        p.box(lx - .22, ly - .1, lx + .22, ly + .35, '#3a2a40')
        M.man(p, 1.4 * math.sin(f.t * .3), -.9, 5.2, nod=-14, near=(1.9, 1.2), face=1 if math.sin(f.t * 1.5) > 0 else -1)
    motes(f, 60, 12, (1, .9, .7), .35)
    f.bloom(.7, 178)
    f.big(f.i, 'NOTHING', 165, 170, WHITE, delay=.35)


@shot('fa3')
def s_fa3(f, t):
    f.view(0, 0, 98 + 2 * t, 555)
    wash(f, '#1c1426', '#5a4468', '#2a1e38', (0, 2, 10, (1, .9, .7), .4), (-6, 0, 6))
    a, b, c = (f.k(f.i, d, .2) for d in (.05, .65, 1.3))
    buzz = .05 * math.sin(f.t * 90) * c
    with f.world() as p:
        p.box(-14, -8, 14, -2.8, '#6d402c')
        p.line([(-14, -2.8), (14, -2.8)], '#c98a5a', .10)
        p.box(-1.3 - 5.6, -2.8, 1.3 - 5.6, -.4, '#33505e', edge='#1a2a34', ew=.08)
        M.lamp(p, -5.6, .9, 1.15, '#ff2f4a', a * (.7 + .3 * math.sin(f.t * 8)))
        p.box(-2.3, -2.8, 2.3, 2.4, '#86aebf', edge='#33505e', ew=.10, r=.2)
        M.meter(p, 0, .1, 1.9, b * (.5 + .4 * math.sin(f.t * 5)))
        x = 5.6 + buzz
        p.box(x - 1.7, -2.8, x + 1.7, -1.9, '#3a2a40')
        for q in (-.7, .7):                                           # a buzzer with two coils
            p.box(x + q - .55, -1.9, x + q + .55, .5, '#c86a2a', edge='#5a2a10', ew=.06)
            for y in np.arange(-1.75, .5, .2):
                p.line([(x + q - .55, y), (x + q + .55, y)], '#7a3a14', .06)
        p.box(x - 1.5, .7 + buzz, x + 1.7, .95 + buzz, '#d5dde4', edge='#4c5a66', ew=.05)
        for k in range(3):
            u = (f.t * 2 + k / 3) % 1
            p.c.new_path()
            p.c.arc(x, 1.2, .5 + 2.0 * u, .6, 2.54)
            p._fill(None, (1 - u) * c, '#ffe08a', .10)
    f.bloom(.6, 185)
    for text, x, k in (('A LAMP', -5.6, a), ('A NEEDLE', 0, b), ('A BUZZ', 5.6, c)):
        f.label(text, x, 3.6, 92, GOLD, k)


@shot('fa4')
def s_fa4(f, t):
    M.scene(f, (14.4, 4.5, 116 + 3 * t, 600), you=False, him=0, coat=False)
    k = f.k(f.i, .5, .5)
    with f.world() as p:
        p.box(17.6, 0, 19.5, 1.55, '#5a3626', edge='#2e1a12', ew=.06)     # the empty chair, straps hanging
        p.box(19.5, 0, 19.85, 4.9, '#6d402c', edge='#2e1a12', ew=.06)
        p.box(16.9, 2.35, 18.6, 2.62, '#6d402c', edge='#2e1a12', ew=.05)
        p.line([(17.3, 2.35), (17.2, 1.2)], '#c98a4a', .18)
        x = 14.9
        M.man(p, x, 0, 5.8, top=M.HIM, legs='#3a4450', hair='#6a5a50', wear='suit', tie='#8a3a3a', near=(x + 1.7, 3.9), far=(x - 1.0, mix(3, 5.9, k)), nod=-6, grow=1.12)
        p.poly([(x + 1.5, 3.3), (x + 2.6, 3.5), (x + 2.45, 4.9), (x + 1.35, 4.7)], '#fffaf0', edge='#b8ac94', ew=.04)
        for n in range(5):
            p.line([(x + 1.62, 4.45 - .22 * n), (x + 2.3, 4.57 - .22 * n)], '#5a5464', .05)
        M.desk(p, 11.3, 0, 3.0, 2.2, '#8a98a0')                         # the tape recorder with his screams
        p.box(10.0, 2.2, 12.6, 3.0, '#33505e', edge='#1a2a34', ew=.05, r=.08)
        for s in (-1, 1):
            with p.at(11.3 + s * .68, 3.65, -f.t * 140):
                p.disc(0, 0, .62, '#d5dde4', edge='#33505e', ew=.06)
                for q in range(3):
                    with p.at(0, 0, 120 * q):
                        p.disc(.34, 0, .14, '#33505e')
        pts = [(11.3 + u, 5.2 + .5 * math.sin(u * 9 - f.t * 20) * math.exp(-(u * .9) ** 2)) for u in np.linspace(-1.9, 1.9, 60)]
        p.line(pts, M.CORAL, .08)
    f.bloom(.4, 210)
    f.big(f.i, 'AN ACTOR', 165, 140, M.MINT, delay=.7)
    f.label('ON TAPE', 11.3, 6.0, 50, '#ffc8bc', f.k(f.i, .9, .2))


@shot('fa5')
def s_fa5(f, t):
    f.view(0, 4.6, 66 + 2 * t, 610)
    f.sky([(0, '#5a4a8a'), (8, '#2c2450'), (20, '#120e26')], .5)
    f.art(campus(), 3, 0, tone=(.42, .40, .72))
    with f.world() as p:
        p.box(-40, -12, 40, 0, p.shade(0, 0, 0, -8, [(0, '#3a3460'), (1, '#120e26')]))
        for n in range(4):
            x = -9.6 + 6.2 * n + .5 * t
            told = n == 2
            p.lamp(x, 3.5, 5.0, (.6, 1, .75) if told else (.5, .5, .8), .5 if told else .22)
            M.man(p, x, 0, 6.2, top=(M.YOU, '#5a78b0', '#8ac0a0', '#a85a5a')[n], wear=('sweater', 'shirt', 'suit', 'suit')[n], tie='#201633', hat='fedora' if n in (1, 3) else None, step=.55 * math.sin(f.t * 5 + n), nod=14 if not told else -8, legs='#26203c')
    f.bloom(.6, 178)
    for n in range(4):
        x, k = -9.6 + 6.2 * n + .5 * t, f.k(f.i, .8 + .2 * n, .2)
        say(f, x + .4, 7.7, 'IT WAS FAKE.' if n == 2 else '. . .', k, M.MINT if n == 2 else '#b8b0d0', size=56, tail=(-.3, -1))
    f.big(f.i, '1 IN 4 WAS TOLD', 160, 115, WHITE, delay=1.6)


@shot('fa6')
def s_fa6(f, t):
    f.view(0, 3.6, 108 + 4 * t, 600)
    wash(f, '#1a0f14', '#6a3a34', '#2a1820', y=(-4, 4, 11))
    k = f.k(f.i, .4, 1.2)
    with f.world() as p:
        p.box(-20, 0, 20, 12, p.shade(0, 11, 0, 0, [(0, '#4a2a34'), (1, '#7a4a40')]))
        for x in np.arange(-19, 20, 1.5):
            p.line([(x, 0), (x, 12)], '#8a5a4a', .05, .6)
        floor(p, 0, '#4a2c28', '#a8705a')
        p.lamp(3.8, 5.4, 6, (1, .8, .45), .55)
        p.line([(4.4, 0), (4.4, 5.2)], '#2a1a14', .12)
        p.poly([(3.3, 5.0), (5.5, 5.0), (4.9, 6.5), (3.9, 6.5)], '#ffd9a0', edge='#8a5a34', ew=.06)
        p.box(-1.0, .2, 2.6, 2.0, '#3f6a5a', r=.4)                    # his armchair
        p.box(-1.7, .2, -.4, 5.0, '#4a7a68', edge='#243f36', ew=.06, r=.5)
        M.man(p, .5, .3, 5.8, top='#8a94a8', legs='#3a3440', hair='#e8e4de', sit=True, wear='shirt', near=(2.3, 2.9), far=(2.1, 2.8), nod=10, lean=-4)
        p.box(.2, 1.9, 2.6, 2.6, '#4a7a68', edge='#243f36', ew=.06, r=.3)
        p.lamp(.75, 3.4, 1.7 + .2 * math.sin(f.t * 5), (1, .15, .2), .85)
        p.box(-7.6, 3.2, -3.6, 7.8, '#fffaf0', edge='#8a5a34', ew=.14)     # the calendar runs
        p.box(-7.6, 6.6, -3.6, 7.8, '#c22b3c')
        M.words(p, 'YEAR', -5.6, 6.85, .75, '#ffffff')
        M.words(p, str(int(1961 + 50 * k)), -5.6, 4.1, 2.1, '#201633', fit=3.6)
    f.bloom(.6, 185)
    f.big(f.i, 'STILL ANGRY', 165, 130, M.CORAL, delay=.9)


# --- the archive -------------------------------------------------------------------------------------------------------------------------
def shelves(p, x0, x1, y0, y1, seed=1, dim=1.):
    """Shelves full of gray boxes and tape cases."""
    r = np.random.default_rng(seed)
    p.box(x0, y0, x1, y1, '#1c2a30')
    for y in np.arange(y0, y1 - .5, 1.7):
        x = x0 + .15
        while x < x1 - .5:
            w = .55 + .7 * r.random()
            w = min(w, x1 - .15 - x)
            h = 1.0 + .35 * r.random()
            tone = ('#8a9a98', '#a8a08a', '#6a7f88', '#b88a5a', '#7a6a80')[int(5 * r.random())]
            p.box(x, y + .15, x + w, y + .15 + h, tuple(v * dim for v in rgb3(tone)), edge='#141f24', ew=.04)
            p.box(x + w * .22, y + .5, x + w * .78, y + .5 + h * .28, tuple(v * dim for v in rgb3('#f0e8d4')))
            x += w + .05
        p.box(x0, y, x1, y + .15, '#4a5a60')
    for x in np.linspace(x0, x1, max(2, int((x1 - x0) / 6) + 1)):
        p.box(x - .1, y0, x + .1, y1, '#5a6c72')


def rgb3(c):
    return col(c)[:3]


@functools.lru_cache(None)
def vault():
    def paint(p):
        p.box(-30, -34, 30, 0, p.shade(0, 0, 0, -34, [(0, '#5a3a28'), (.3, '#2e1e1a'), (1, '#120c10')]))
        r = np.random.default_rng(4)
        for _ in range(220):
            p.disc(-30 + 60 * r.random(), -34 * r.random(), .15 + .5 * r.random(), '#8a6a50', .25)
        p.box(-19, -31, 19, -17, '#26363c', edge='#a8b8bc', ew=.5)
        for x0 in (-18.4, -8.6, 4.2, 12.4):
            shelves(p, x0, x0 + (8.6 if x0 != 12.4 else 6.0) - (1.2 if x0 == 4.2 else 0), -30.4, -18.2, int(x0 + 40))
        p.box(-2.4, -31, 2.4, 0, '#141c20', edge='#a8b8bc', ew=.3)
    return Art(-30, -34, 30, 0, 30, paint, grain=.06, seed=2)


@shot('ar1')
def s_ar1(f, t):
    k = ss((t - .4) / 2.6)
    f.view(0, mix(1, -23.5, k), mix(44, 52, k), 560)
    f.sky([(0, '#fbe0ae'), (34, '#e8875a')])
    f.art(campus(), 0, 0)
    f.art(vault())
    y = mix(0, -30.6, k)
    with f.world() as p:
        p.line([(-1.7, 0), (-1.7, -31)], '#5a6c72', .12)
        p.line([(1.7, 0), (1.7, -31)], '#5a6c72', .12)
        p.lamp(0, y + 3.5, 11, (1, .88, .6), .75)
        p.box(-1.9, y, 1.9, y + .3, '#c98a4a')
        for s in (-1.9, 1.9):
            p.line([(s, y), (s, y + 7.4)], '#c98a4a', .16)
        p.box(-2.0, y + 7.3, 2.0, y + 7.6, '#c98a4a')
        p.line([(0, y + 7.6), (0, y + 40)], '#8a98a0', .10)
        M.man(p, -.1, y + .3, 5.6, top='#a86ac0', legs='#2c2440', hair='#8a4a2a', long=True, near=(1.1, y + 4.3))
        p.disc(1.25, y + 4.5, .24, '#fff6d8')
    f.bloom(.6, 185)
    f.big(f.i, "MILGRAM'S ARCHIVE", 165, 120, GOLD, delay=1.5)


@shot('ar2')
def s_ar2(f, t):
    f.view(0, .55, 82 + 3 * t, 555)
    wash(f, '#16242a', '#3a5660', '#1c2e36', (0, 2, 10, (1, .9, .65), .45), (-6, 0, 6))
    with f.world() as p:
        p.box(-14, -8, 14, -3.3, '#6d402c')
        p.box(-6.4, -3.3, 6.4, 4.0, p.shade(0, 4, 0, -3, [(0, '#c8b89a'), (1, '#8a7a60')]), edge='#3a2e22', ew=.12, r=.25)
        for s in (-1, 1):
            with p.at(s * 3.0, 1.2, -f.t * 95):
                p.disc(0, 0, 2.45, '#e8edf0', edge='#4a5a60', ew=.12)
                p.disc(0, 0, 1.75 if s < 0 else 1.35, '#4a2e20')
                for q in range(3):
                    with p.at(0, 0, 120 * q):
                        p.poly(curve([(.5, -.35), (2.1, -.62), (2.1, .62), (.5, .35)], 5), '#26363c')
                p.disc(0, 0, .5, '#e8edf0', edge='#4a5a60', ew=.08)
        p.line([(-4.5, -.9), (-1.6, -2.0), (1.6, -2.0), (4.2, -.4)], '#4a2e20', .09)
        p.box(-1.2, -2.5, 1.2, -1.6, '#26363c', r=.1)
        for n in range(3):                                              # typed pages around the machine
            with p.at(-9.2 + .3 * n, -2.0 + .3 * n, 14 - 9 * n):
                p.box(-1.9, -2.3, 1.9, 2.3, '#f4ecd6', edge='#b8ac94', ew=.04)
                for q in range(8):
                    p.line([(-1.5, 1.8 - .45 * q), (1.4 - .5 * (q % 3), 1.8 - .45 * q)], '#6a6060', .07)
        for n in range(3):
            with p.at(9.4 - .2 * n, -2.0 + .5 * n, -8 + 7 * n):
                p.box(-1.8, -.55, 1.8, .55, ('#b88a5a', '#6a7f88', '#a8a08a')[n], edge='#3a2e22', ew=.05)
                M.words(p, f'TAPE {23 - 6 * n}', 0, -.25, .6, '#201633')
    f.bloom(.5, 200)
    f.big(f.i, 'ANOTHER STORY', 165, 125, GOLD, delay=1.0)


@shot('ar3')
def s_ar3(f, t):
    n = int(1 + 24 * cl((t - 1.0) / 2.4)) if t > 1.0 else 0
    f.view(0, 4.0, 98 + 2 * t, 590)
    wash(f, '#1a1018', '#5a2f38', '#241420', y=(-4, 4, 12))
    with f.world() as p:
        floor(p, 0, '#4a2a34', '#a86a74')
        p.lamp(-3.6, 4.5, 7, (.8, .9, 1), .35)
        for k in range(n):                                              # the sentences pile up
            r = np.random.default_rng(k + 7)
            a = k * 2.399
            q = .85 + .40 * math.sqrt(k)
            x, y = 2.9 + 1.75 * q * math.cos(a), 3.7 + .86 * q * math.sin(a)
            with p.at(x, y, -12 + 24 * r.random()):
                p.box(-1.0, -.36, 1.0, .40, '#fff6e2' if k % 4 else '#ffd9cf', edge='#8a5a50', ew=.03)
                M.words(p, ('GO ON', 'CONTINUE', 'PLEASE', 'GO ON', 'YOU MUST')[k % 5], 0, -.19, .52, '#201633', fit=1.7)
        coatman(p, -4.2, 0, 6.6, near=(-2.4, 4.6 + .3 * math.sin(f.t * 8)), far=(-5.0, 2.6))
        for s, u in ((-1, 0), (1, .5)):                                 # the script, torn in two
            d = f.k(f.i, .4, .5)
            with p.at(-5.2 + s * .5 * d, mix(3.2, .3, d) + .05 * s, 30 * d * s):
                p.poly([(0 if s > 0 else -.9, -1.1), (.9 if s > 0 else 0, -1.1), (.9 if s > 0 else 0, 1.1), (0 if s > 0 else -.9, 1.1)], '#fffaf0', edge='#b8ac94', ew=.04)
        M.man(p, 2.9, 0, 5.8, nod=18, lean=-6, near=(3.3, 5.0), far=(2.6, 5.1))
    f.bloom(.5, 190)
    f.hud('ORDERS GIVEN', f'{n}' + ('+' if n >= 25 else ''), 'TO ONE PERSON', colour=M.CORAL if n > 4 else WHITE)


@shot('ar4')
def s_ar4(f, t):
    f.view(0, 4.0, 72 + 2 * t, 590)
    wash(f, '#141f26', '#3a5662', '#1a2a32', y=(-4, 4, 13))
    with f.world() as p:
        shelves(p, -20, 20, 5.4, 12.4, 9, .45)
        floor(p, 0, '#2a3f48', '#7aa0ac')
        for n in range(10):
            x = -11.0 + 2.44 * n
            doubt = n in (1, 4, 6, 9)
            k = f.k(f.i, .5 + .12 * n, .2)
            p.lamp(x, 3, 3.0, (1, .85, .4) if doubt else (.5, .8, .9), (.5 if doubt else .15) * k)
            M.man(p, x, 0, 5.8, top='#e0a83a' if doubt and k > .5 else '#6a8a96', legs='#22303a', hair=('#2a1a14', '#6a4a34', '#8a8078')[n % 3], face=1 if n % 2 else -1, near=(x + (.35 if n % 2 else -.35), 4.7) if doubt else None, bald=n == 7, wear=('suit', 'shirt', 'sweater')[n % 3], tie='#201633', shadow=False)
            if doubt:
                M.words(p, '?', x, 6.4 + .15 * math.sin(f.t * 4 + n), 2.2, '#ffd25a', k)
    f.bloom(.6, 182)
    f.big(f.i, '4 IN 10 HAD DOUBTS', 160, 115, GOLD, delay=1.0)


@shot('ar5')
def s_ar5(f, t):
    f.view(0, 5.0, 62 + 1.5 * t, 575)
    wash(f, '#10131f', '#2c3660', '#141828', y=(-4, 5, 15))
    k = f.k(f.i, 1.4, 1.6)
    with f.world() as p:
        p.line([(0, -2), (0, 14)], '#6a7ab0', .08, .8, dash=[.4, .3])
        for s, tone, out in ((-1, '#7dffb0', 5), (1, '#ffb03a', 3)):
            x0 = -13.2 if s < 0 else 1.4
            for q in range(8):                                          # one little staircase each
                p.box(x0 + 1.4 * q, -.8, x0 + 1.4 * (q + 1) + .06, .75 * (q + 1), '#3a4676', edge='#141828', ew=.05)
            dx, dy = x0 + 1.4 * 3, .75 * 4
            p.lamp(dx + .7, dy + 2.2, 4.5, tone if s < 0 else '#5a8a70', .6 if s < 0 else .25)
            p.box(dx, dy, dx + 1.4, dy + 3.4, mix_hex('#1a2a2a', '#dfffee', .9 if s < 0 else .35), edge=tone if s < 0 else '#5a8a70', ew=.10)
            for n in range(8):
                leaves_ = n < out
                u = cl(k * 1.35 - .05 * n)
                if leaves_:
                    x = mix(x0 - .4 + .5 * n, dx + .7, u)
                    y = .75 * max(0, min(4, int((x - x0) / 1.4) + 1))
                    a = 1 - .9 * cl((u - .85) * 7)
                else:
                    x = mix(x0 - .4 + .5 * n, x0 + 10.4 - .75 * (n - out), u)
                    y = .75 * max(0, min(8, int((x - x0) / 1.4) + 1))
                    a = 1
                M.man(p, x, y, 2.9, top=tone if s < 0 else '#ffb03a', legs='#1c2440', a=a, step=.7 * math.sin(f.t * 9 + n) * (0 < u < 1), shadow=False)
    f.bloom(.7, 175)
    f.label('BELIEVED IT', -7.3, 10.6, 78, M.MINT, 1)
    f.label('HAD DOUBTS', 7.3, 10.6, 78, M.AMBER, 1)
    f.label('MORE OF THEM LEFT', -7.3, 9.5, 52, WHITE, f.k(f.i, 2.4, .2))


RATES = (65, 62.5, 40, 30, 65, 50, 10, 40, 72.5, 17.5, 92.5, 2.5, 20, 65, 55, 22.5, 37.5, 65, 20, 47.5, 15)     # 21 versions, percent who went to 450 volts


def cabinet(f, cam, pull, glow=None, values=False):
    """One drawer for every version. pull(n) says how far drawer n comes out, 0..1."""
    f.view(*cam)
    wash(f, '#141f26', '#34505c', '#17262e', y=(-7, 0, 7))
    with f.world() as p:
        p.box(-14.6, -5.4, 14.6, 5.4, '#4a5f68', edge='#1a272c', ew=.14, r=.2)
        for n in range(21):
            x, y = -12.0 + 4.0 * (n % 7), 3.55 - 3.5 * (n // 7)
            d = pull(n)
            hot = glow == n
            p.box(x - 1.85, y - 1.6, x + 1.85, y + 1.6, '#1a272c')
            o = .42 * d                                                  # pulled out drawers come nearer
            tone = mix_hex('#7f98a2', M.CORAL if RATES[n] > 50 else '#6fe8a4', d * .85) if not hot else M.CORAL
            if d > .02:
                p.poly([(x - 1.75, y - 1.5), (x - 1.75 - o, y - 1.5 - o), (x + 1.75 + o, y - 1.5 - o), (x + 1.75, y - 1.5)], '#26363c')
            if hot:
                p.lamp(x, y, 5.5, (1, .3, .25), .8)
            p.box(x - 1.75 - o, y - 1.5 - o, x + 1.75 + o, y + 1.5 - o * .3, tone, edge='#1a272c', ew=.07, r=.08)
            p.box(x - .85, y + .35, x + .85, y + 1.05, '#fffaf0', edge='#1a272c', ew=.04)
            M.words(p, f'NO. {n + 1}', x, y + .52, .46, '#201633')
            p.line([(x - .55, y - .92), (x - .55, y - 1.15), (x + .55, y - 1.15), (x + .55, y - .92)], '#1a272c', .13)
            if (values and d > .3) or hot:
                M.words(p, f'{RATES[n]:g}%', x, y - .58, .86, '#201633', cl(d * 2) if not hot else 1)


@shot('ar6')
def s_ar6(f, t):
    k = ss(t / 3.4)
    cabinet(f, (mix(-10.6, -1, k), mix(3.0, 0, k), mix(170, 66, k), 545), lambda n: 0., glow=0)
    f.bloom(.6, 185)


@shot('ar7')
def s_ar7(f, t):
    a, b = f.k(f.i, .3, .4), f.k(f.i, 1.9, .4)
    cx = f.track([(f.i, (0., 0., 130)), ((f.i, 1.8), (4., 0., 130))], .7)
    cabinet(f, (*cx[:2], cx[2] + 3 * t, 530), lambda n: a if n == 10 else b if n == 11 else 0.)
    f.bloom(.6, 185)
    f.label('37 OF 40', 0, -.52, 88, WHITE, a)
    f.label('1 OF 40', 4.0, -.52, 88, WHITE, b)


@shot('ar8')
def s_ar8(f, t):
    cabinet(f, (0, 0, 66 - 1.5 * t, 500), lambda n: f.k(f.i, .05 + .045 * n, .25), values=True)
    f.shake(1.5)
    f.bloom(.6, 185)


@shot('ar9')
def s_ar9(f, t):
    f.view(0, 0, 60 + 1.2 * t, 565)
    wash(f, '#08130f', '#1c4a3a', '#0c1f18', y=(-9, 0, 9))
    k = f.k(f.i, .1, 1.1)
    with f.world() as p:
        p.lamp(-5, 0, 16, (.4, 1, .65), .30 * k)
        for n in range(740):                                            # everybody who took part, one dot each
            r, c = n % 20, n // 20
            x, y = -13.7 + .76 * c, 4.7 - .47 * r
            no = n < 417
            u = cl(k * 1.5 - .5 * c / 37)
            tone = mix_hex('#5a6a78', '#7dffb0' if no else '#ff5a45', u)
            p.disc(x, y, .17, tone)
            if no and n % 23 == 0:
                p.lamp(x, y, 1.6, (.4, 1, .65), .25 * u)
    f.bloom(.8, 170)
    f.label('417 SAID NO', -5.8, 5.9, 104, M.MINT, f.k(f.i, .6, .2))
    f.label('323 WENT ON', 9.0, 5.9, 72, '#ff9a8a', f.k(f.i, 1.0, .2))


# --- the door at step ten ------------------------------------------------------------------------------------------------------------------
@shot('do1')
def s_do1(f, t):
    n = 14
    x, y = M.on_step(n)
    f.view(x + 1.5, y + 4.2, 76 + 3 * t, 575)
    f.sky([(-60, '#050309'), (60, '#0a0612')])
    f.art(M.shaft(), tone=(.42, .40, .5))
    M.stairs(f, 0, levers=False, gears=False)
    a = math.radians(24 * math.sin(f.t * 1.9) + 6)
    s = 1 if math.sin(f.t * .95) > -.2 else -1
    with f.world() as p:
        hx, hy = x + s * 1.35, y + 4.2
        for q, al in ((.16, .20), (.10, .26)):
            p.poly([(hx, hy), (hx + s * 16 * math.cos(a + q), hy + 16 * math.sin(a + q)), (hx + s * 16 * math.cos(a - q), hy + 16 * math.sin(a - q))], p.shade(hx, hy, hx + s * 15, hy, [(0, '#fff3cf', al * 1.6), (1, '#fff3cf', 0)]))
        M.man(p, x, y, 5.8, face=s, near=(hx - s * .15, hy), nod=-math.degrees(a) * .4)
        p.line([(hx - s * .2, hy), (hx + s * .3, hy + .3 * math.sin(a))], '#d5dde4', .20)
        p.lamp(hx + s * .3, hy, 1.6, (1, .95, .75), .8)
    f.bloom(.7, 175)
    f.big(f.i, 'WHERE IS THE EXIT?', 165, 125, WHITE, delay=.3)


@shot('do2')
def s_do2(f, t):
    f.view(0, .5, 58 + 1.2 * t, 545)
    wash(f, '#120b1e', '#33244c', '#150d22', y=(-8, 0, 8))
    x = mix(-13, 13, cl(t / 3.6))
    with f.world() as p:
        for n in range(8):
            cx, cy = -11.0 + 7.3 * (n % 4), 1.2 - 5.6 * (n // 4)
            k = f.k(f.i, .1 + .12 * n, .25)
            p.box(cx - 3.3, cy - .4, cx + 3.3, cy + 4.6, '#1c1030', k, edge='#6a4a8a', ew=.07, r=.12)
            for q in range(30):
                on_ = cl(1.4 - abs(cx - 3 + .2 * q - x) * .9)
                p.box(cx - 3.0 + .2 * q, cy - .1, cx - 2.8 + .2 * q + .01, cy + .15 + .125 * q, mix_hex('#6a5284', M.heat(q + 1), .25 + .75 * on_), k)
            p.box(cx - 3.0, cy + 3.7, cx - 1.7, cy + 4.3, '#ffe9c8', k, r=.06)
            M.words(p, f'NO. {n + 1}', cx - 2.35, cy + 3.83, .44, '#201633', k)
        p.disc(x, 0, 2.0, '#cfeeff', .14, edge='#e6f7ff', ew=.18)             # his magnifying glass
        p.line([(x + 1.45, -1.45), (x + 3.3, -3.4)], '#c98a4a', .45)
    f.bloom(.6, 182)
    f.big(f.i, 'EIGHT VERSIONS', 145, 105, GOLD, delay=.3)


@shot('do3')
def s_do3(f, t):
    x, y = M.on_step(22)
    f.view(x + 4, y + 5.2, 54 + 2 * t, 575)
    f.sky([(-60, '#07040d'), (60, '#1a0a20')])
    f.art(M.shaft(), tone=(1.25, .72, .8))
    M.stairs(f, 30, levers=False)
    with f.world() as p:
        for k in range(6):
            u = (f.t * .9 + k / 6) % 1
            p.c.new_path()
            p.c.arc(x + 17, y + 11, 2 + 17 * u, 2.4, 4.1)
            p._fill(None, (1 - u) * .8, '#ff9a7a', .5 * (1 - u) + .1)
        for q in (19, 21, 23, 25):
            climber(p, f, q, .5, near=(M.on_step(q)[0] + .3, M.on_step(q)[1] + 4.9), top=('#eab03a', '#5a78b0', '#a85a8a', '#6a8a6a')[(q - 19) // 2], nod=16)
        M.words(p, 'AAAAH', x + 9.6, y + 9.8, 3.4 + .2 * math.sin(f.t * 12), '#ffd9cf', .92, turn=10)
    f.bloom(.7, 172)
    stamp(f, 'NOT HERE', x + 2.0, y + 1.0, 130, WHITE, f.k(f.i, 1.2, .2), -8)


@shot('do4')
def s_do4(f, t):
    k = f.k(f.i, .1, 1.3)
    x, y = M.on_step(10)
    x1, y1 = M.on_step(24)
    kk = f.k(f.i, 1.25, .35)
    f.view(mix(x1, x + 1.0, k), mix(y1 + 5, y + 4.4, k), mix(48, 88, k), 575)
    f.sky([(-60, '#07040d'), (60, '#120a20')])
    f.art(M.shaft())
    M.stairs(f, mix(24, 10, k), kk)
    f.bloom(.8, 170)
    volts(f, mix(24, 10, k))


def by_the_door(f, cam, light=1., shout=.3, green=0.):
    """Step ten, close: the door, you, and the man behind the wall."""
    x, y = M.on_step(10)
    f.view(x + cam[0], y + cam[1], cam[2], 580)
    f.sky([(-60, '#07040d'), (60, '#120a20')])
    f.art(M.shaft(), tone=(.9, .95, 1.05))
    M.stairs(f, 10, light, levers=False)
    porthole(f, x + 6.6, y + 5.0, 3.5, shout, tone='#2f6a5a' if green else '#8a3a44')
    return x, y


@shot('do5')
def s_do5(f, t):
    x, y = by_the_door(f, (2.4, 4.2, 104 + 3 * t), .55, .5)
    with f.world() as p:
        M.man(p, x - 3.4, y - M.RISE, 5.8, near=(x - 2.0, y + 2.4), nod=-6)
    f.bloom(.7, 175)
    for n, (text, d) in enumerate((('OW!', .1), ('IT HURTS!', .6))):
        k = f.k(f.i, d, .2)
        say(f, x + 2.1 - .3 * n, y + 7.0 - 1.35 * n, text, k * (1 - .65 * f.k(f.i, 1.7, .3)), '#ffd9cf', (.72, .10, .18), 56, (1.2, -.2))
    say(f, x + 2.0, y + 3.7, '. . .', f.k(f.i, 1.9, .2), M.MINT, size=74, tail=(1.2, .2))


@shot('do6')
def s_do6(f, t):
    f.view(0, 0, 100 + 6 * t, 560)
    f.sky([(-7, '#020806'), (0, '#0c2a20'), (7, '#020806')])
    with f.world() as p:
        rays(p, 0, .6, 16, '#7dffb0', .09, 16, f.t * .15)
        p.lamp(0, .6, 10, (.5, 1, .7), .55)
        k = cl(t / .25)
        s = 1 + .25 * (1 - eo(k)) + .015 * math.sin(f.t * 5)
        with p.at(0, -1.2, -3, s):
            M.words(p, 'LET ME OUT.', 0, .07, 4.4, '#02100a', 1, fit=17)
            M.words(p, 'LET ME OUT.', 0, .20, 4.4, '#eafff2', 1, fit=17)
    f.bloom(1., 165)


@shot('do7')
def s_do7(f, t):
    f.view(0, 3.6, 78 + 2 * t, 580)
    wash(f, '#1a0a12', '#5a1c30', '#200e18', y=(-4, 4, 13))
    with f.world() as p:
        floor(p, 0, '#4a1a2c', '#c84a5a')
        pts = [(q, 6.9 + (.3 + .16 * max(0, q + 9)) * math.sin(q * 4.2 - f.t * 9) * abs(math.sin(q * 1.3))) for q in np.linspace(-14, 14, 300)]
        p.line(pts, '#ff7a6a', .13)
        for n in range(7):                                               # the wave gets bigger, nobody leaves
            x = -10.2 + 3.4 * n
            M.seat(p, x - .2)
            M.man(p, x - .2, .1, 5.4, top=(M.YOU, '#5a78b0', '#a85a8a', '#6a8a6a', '#b8794a', '#7a6ad0', '#5f9a8a')[n], sit=True, near=(x + 1.1 + .03 * math.sin(f.t * 40 + n), 3.0), far=(x + .9, 2.8), nod=8 + 2 * n)
            sweat(p, x + .4, 4.1, f.t + n, 3 + n // 2, .6, n)
    f.bloom(.6, 182)
    f.big(f.i, 'NOT THE PAIN', 160, 130, M.CORAL, delay=.8)


@shot('do8')
def s_do8(f, t):
    f.view(0, 3.9, 104 + 4 * t, 590)
    wash(f, '#04100c', '#12402f', '#061710', y=(-4, 4, 12))
    k = f.k(f.i, .1, .6)
    with f.world() as p:
        p.lamp(0, 4, 13, (.5, 1, .7), .75 * k)
        floor(p, 0, '#1c5a40', '#7dffb0')
        p.poly([(-2.3, 0), (2.3, 0), (7.5, -5), (-7.5, -5)], '#dfffee', .45 * k)
        p.box(-2.5, 0, 2.5, 7.4, '#eafff2', edge='#0c2a20', ew=.3)
        p.poly([(2.5, 0), (2.5, 7.4), (4.6, 8.1), (4.6, -.8)], '#2f7a58', edge='#0c2a20', ew=.1)
        for n in range(3):                                               # the straps fall off
            u = cl(t * 1.1 - .2 * n)
            with p.at(-1.2 + .9 * n, mix(3.4 + .4 * n, .2, u * u), 200 * u):
                p.box(-.55, -.1, .55, .1, '#c98a4a', r=.05)
        M.man(p, 0, 0, 6.2, top=M.tint(M.HIM, .8), legs='#1a3038', hair='#3a3430', wear='suit', tie='#8a3a3a', near=(1.9, 5.3), far=(-1.9, 5.2), nod=-8, grow=1.1)
    motes(f, 40, 5, (.7, 1, .8), .4)
    f.bloom(.8, 178)
    f.label('HIS RIGHT', -5.8, 5.6, 110, WHITE, f.k(f.i, .4, .2))
    f.label('TO SAY STOP', -5.8, 4.8, 62, M.MINT, f.k(f.i, .7, .2))


@shot('do9')
def s_do9(f, t):
    n = 10 + 2.6 * cl(t / 1.7)
    x, y = M.on_step(n)
    x0, y0 = M.on_step(10)
    f.view(mix(x0 + 1, x0 + 4.5, ss(t / 1.8)), y0 + 5.2, 84, 580)
    f.sky([(-60, '#07040d'), (60, '#120a20')])
    f.art(M.shaft())
    M.stairs(f, n, 1 - .85 * f.k(f.i, .5, .9), levers=False)
    with f.world() as p:
        climber(p, f, n, .85, near=(x + 1.3, y + 3.4))
    f.bloom(.7, 172)
    volts(f, n)


@shot('do10')
def s_do10(f, t):
    k = ss((t - .3) / 2.6)
    f.view(mix(36, 56, k), mix(17, 21, k), mix(33, 21, k), 560)
    f.sky([(-60, '#07040d'), (60, '#120a20')])
    f.art(M.shaft(), tone=(1.1, .85, .9))
    M.stairs(f, mix(11, 30, k), .15)
    with f.world() as p:
        for q in range(5):
            goal = 30 - .9 * q if q < 4 else 17
            n = mix(12 + q * .9, goal, cl(k * 1.1))
            x, y = M.on_step(n)
            stay = q == 4
            p.lamp(x, y + 5, 7, (1, .3, .3) if not stay else (.4, 1, .65), .35)
            M.man(p, x, y, 7.6, top='#ff6a5a' if not stay else '#7dffb0', step=.8 * math.sin(f.t * 9 + q) * (k < .97 and not stay), face=1 if not stay or k < .6 else -1, near=(x + 1.4, y + 4.4))
    f.bloom(.8, 168)
    f.big(f.i, '4 OUT OF 5', 165, 135, M.CORAL, delay=.9)


@shot('do11')
def s_do11(f, t):
    M.inside(f, (46, 17.5, 16.6 + .3 * t), 24, 1.)
    x, y = M.on_step(24)
    x0, y0 = M.on_step(10)
    with f.world() as p:
        M.man(p, x, y, 6.8, face=-1, nod=10)
        p.lamp(x, y + 4, 8, (1, .8, .4), .5)
        p.lamp(x0, y0 + 4, 14, (.4, 1, .65), .55 + .25 * math.sin(f.t * 4))
    f.bloom(.8, 168)
    f.label('YOU', x, y + 9.2, 60, GOLD, f.k(f.i, .2, .2), dy=-70)
    k = f.k(f.i, .6, .4)
    f.arrow((x0 - 13, y0 + 19), (x0 - 1.5, y0 + 10.6), M.MINT, 11, k)
    f.label('THE WAY OUT', x0 - 13, y0 + 20.6, 80, M.MINT, k)


# --- the order ---------------------------------------------------------------------------------------------------------------------------
DUTCH = '#e2743a'


def cloth(p, f, x0, x1, top, bottom, lift=0., tone='#b8263e'):
    """A red cloth over something; lift 0..1 pulls it up and to the side."""
    if lift >= 1:
        return
    n, dx, dy = 9, 9 * lift ** 2, 7 * lift
    pts = [(x0 + dx, top + dy), (x1 + dx * 1.2, top + dy)] + [(mix(x1, x0, j / n) + dx * (1.2 - .2 * j / n) + .8 * lift * math.sin(j), bottom + dy * 1.5 - .25 * (j % 2) + .10 * math.sin(f.t * 2 + j)) for j in range(n + 1)]
    p.poly(pts, p.shade(x0 + dx, 0, x1 + dx, 0, [(0, M.tint(tone, .6)), (.3, tone), (.5, M.tint(tone, .72)), (.75, M.tint(tone, 1.08)), (1, M.tint(tone, .6))]), edge=M.tint(tone, .4), ew=.06)


@shot('or1')
def s_or1(f, t):
    f.view(0, 0, 96 + 6 * t, 560)
    f.sky([(-7, '#12060e'), (0, '#4a1428'), (7, '#12060e')])
    with f.world() as p:
        rays(p, 0, -1, 16, '#ff8a7a', .06, 14, f.t * .1)
        p.lamp(0, 0, 10, (1, .3, .3), .5)
        for q in range(5):                                              # the last steps
            p.box(-14 + 1.9 * q, -8, 14 - .6 * q, -4.6 + .55 * q, M.tint('#5a3a74', .7 + .1 * q), edge='#170c26', ew=.05)
        p.box(-3.6, -2.4, 3.6, -1.5, '#c3ced8', edge='#4c5a66', ew=.07)
        cloth(p, f, -4.0, 4.0, 3.0, -2.0, .06 + .05 * math.sin(f.t * 2))
        M.words(p, '4', 0, -1.0, 4.0, '#ffd9b0')
        M.man(p, -6.7, -3.0, 6.3, near=(-4.0 + .1 * math.sin(f.t * 2), 1.6), far=(-4.6, .4), nod=-8)
    f.bloom(.7, 172)
    f.big(f.i, 'NUMBER FOUR', 160, 130, WHITE, delay=1.0)


@shot('or2')
def s_or2(f, t):
    k = f.k(f.i, 2.2, .5)
    M.scene(f, (mix(4.6, 1.2, k), 4.9, mix(74, 98, k), 590), 17 / 30, you=False, shout=1. - .4 * k, coat_x=-7.6, light=.8, red=.6)
    with f.world() as p:
        x = mix(1.0, -.7, k)
        M.seat(p, x)
        M.man(p, x, .1, 6.0, top=DUTCH, wear='shirt', hair='#c89a50', sit=True, near=(mix(3.0, 1.0, k), mix(3.0, 2.8, k)), far=(mix(2.8, .8, k), 2.7), lean=-8 * k)
        if .02 < k < .98:
            for q in range(3):
                p.line([(x + 1.0 + .5 * q, .25 + .3 * q), (x + 2.0 + .5 * q, .25 + .3 * q)], '#fff6e0', .07, 1 - k)
    f.bloom(.45, 205)
    volts(f, 17)


@shot('or3')
def s_or3(f, t):
    M.scene(f, (-3.3, 5.0, 96 + 1.5 * t, 590), 17 / 30, you=False, him=0, coat_x=-7.4, light=.8, coat_near=(-6.0, 3.5))
    a, b, c, d = (f.k(f.i, q, .15) for q in (.05, .85, 1.55, 3.2))
    with f.world() as p:
        M.seat(p, -.7)
        M.man(p, -.7, .1, 6.0, top=DUTCH, wear='shirt', hair='#c89a50', sit=True, face=-1, near=(-2.3, 4.0 + .5 * max(b * (1 - c), d)), far=(-1.9, 2.8), nod=8 * math.sin(f.t * 8) * max(b * (1 - c), d))
    f.bloom(.45, 205)
    say(f, -6.2, 8.3, 'PLEASE CONTINUE.', a * (1 - c), size=66, tail=(-.8, -1))
    say(f, -5.8, 8.3, 'THE EXPERIMENT/REQUIRES IT.', c, size=66, tail=(-.9, -1))
    for k in (b * (1 - c), d):
        say(f, .4, 7.3, 'NO.', k, DUTCH, WHITE, 118, (-.5, -1))


@shot('or4')
def s_or4(f, t):
    k = ss(t / 1.5)
    f.view(0, 4.4, 86 + 5 * t, 580)
    wash(f, '#1a0e12', '#8a4a38', '#2a1418', y=(-4, 4, 13))
    s = mix(1.1, 2.15, k)
    with f.world() as p:
        p.box(-20, 0, 20, 14, p.shade(0, 13, 0, 0, [(0, '#7a4a3a'), (1, '#c98a5a')]))
        p.lamp(-4, 3, 13, (1, .75, .45), .55)
        with p.at(2.6, -1.0, 0, 1):                                    # his shadow climbs the wall
            p.poly([(-.85 * s, 1.45 * s), (.85 * s, 1.45 * s), (.55 * s, 4 * s), (-.55 * s, 4 * s)], '#4a241c')
            M.man(p, 0, 0, 6.2 * s, top='#4a241c', legs='#4a241c', skin='#4a241c', hair='#40201a', wear='plain', near=(2.6 * s, 4.0 * s), shadow=False)
        floor(p, 0, '#6a3a30', '#e0a070')
        coatman(p, -4.2, 0, 6.2, near=(-2.7, 3.7), far=(-3.0, 3.4))
    f.bloom(.5, 200)


@shot('or5')
def s_or5(f, t):
    f.view(0, 0, 92 + 2 * t, 555)
    f.sky([(-7, '#0a0508'), (0, '#3a1018'), (7, '#0a0508')])
    with f.world() as p:
        p.lamp(0, -4, 13, (1, .3, .2), .55)
        for n, (text, d) in enumerate((('YOU HAVE', .0), ('NO OTHER', .32), ('CHOICE', .62))):
            k = cl((t - d) / .22)
            y = 2.95 - 2.68 * n + 11 * (1 - k * k)
            p.box(-7.7, y - 1.25, 7.7, y + 1.25, p.shade(0, y + 1.2, 0, y - 1.2, [(0, '#6a6472'), (.5, '#3a3642'), (1, '#1c1a24')]), edge='#0a080e', ew=.12)
            for q in range(6):
                p.disc(-7.1 + 2.84 * q, y + 1.0, .12, '#a8a2b4')
            M.words(p, text, 0, y - .80, 1.95, '#ffd9b0', fit=14)
        for s in (-8.4, 8.4):
            p.box(s - .55, -8, s + .55, 8, '#2a2632', edge='#0a080e', ew=.1)
    for d in (.22, .54, .84):
        if t > d:
            f.shake(9 * math.exp(-7 * (t - d)))
    f.bloom(.6, 185)


@shot('or6')
def s_or6(f, t):
    k = f.k(f.i, .35, .9)
    f.view(0, 3.9, 96 + 2 * t, 590)
    wash(f, '#140a10', '#4a2028', '#1a0e14', y=(-4, 4, 12))
    with f.world() as p:
        floor(p, 0, '#3a1c24', '#a85a5a')
        p.box(1.7, 0, 8.6, 9.0, '#ffe9b8', cl(k * 1.4))
        p.lamp(5, 4.5, 9, (1, .85, .5), .7 * k)
        w = mix(1., .30, k)                                            # the iron gate swings open: it was never locked
        with p.at(8.6, 0, 0, 1, sx=w):
            for n, text in enumerate(('YOU HAVE', 'NO OTHER', 'CHOICE')):
                y = 7.0 - 2.7 * n
                p.box(-6.9, y - 1.2, 0, y + 1.2, p.shade(0, y + 1.2, 0, y - 1.2, [(0, '#6a6472'), (.5, '#3a3642'), (1, '#1c1a24')]), edge='#0a080e', ew=.08)
                M.words(p, text, -3.45, y - .55, 1.55, '#ffd9b0', fit=6.2)
        p.box(8.5, 0, 9.3, 9.2, '#2a2632', edge='#0a080e', ew=.1)
        M.man(p, -1.4 + 1.0 * k, 0, 6.3, top=DUTCH, wear='shirt', hair='#c89a50', near=(mix(1.6, 2.5, k), 4.4), far=(.6, 3.2), step=.35, lean=5)
    f.bloom(.6, 188)
    say(f, -4.6, 7.2, 'I DO HAVE/A CHOICE.', f.k(f.i, .1, .2), DUTCH, WHITE, 92, (1.0, -1))


@shot('or7')
def s_or7(f, t):
    f.view(mix(-3, 3, ss(t / 3)), 3.6, 60 + t, 620)
    f.sky([(0, '#fbe0ae'), (34, '#e8875a')])
    f.art(campus(), 0, 0, tone=(1.08, 1.05, 1.0))
    x = mix(-7.5, 2.0, t / 3.2)
    with f.world() as p:
        rays(p, 14, 14, 30, '#fff3cf', .10, 16, .1)
        M.man(p, x, -1.3, 7.6, top=DUTCH, wear='shirt', hair='#c89a50', step=.85 * math.sin(f.t * 7), near=(x + 1.0 + .7 * math.sin(f.t * 7), 2.2), far=(x - .6 * math.sin(f.t * 7), 2.2), nod=-6)
    leaves(f, 34, 9)
    f.bloom(.5, 205)
    f.big(f.i, 'HE WALKS OUT', 165, 130, WHITE, delay=1.0)


# --- forty-five years later ------------------------------------------------------------------------------------------------------------------
def new_lab(p, f):
    p.box(-30, 0, 30, 14, p.shade(0, 13, 0, 0, [(0, '#a8c4d6'), (1, '#c4d6e0')]))
    for x in np.arange(-27, 30, 6):
        p.box(x, 1.2, x + 4.6, 9.6, p.shade(0, 9.6, 0, 1.2, [(0, '#a4c4da'), (1, '#d4e4ec')]), edge='#8aa8bc', ew=.10)
        p.poly([(x + .4, 1.6), (x + 1.6, 1.6), (x + 3.4, 9.2), (x + 2.2, 9.2)], '#ffffff', .30)
    floor(p, 0, '#8fa8ba', '#ffffff')


def new_machine(p, x, y, s=1., lit=0.):
    with p.at(x, y, 0, s):
        p.box(-2.2, 0, 2.2, 1.5, p.shade(0, 1.5, 0, 0, [(0, '#ffffff'), (1, '#c8d4dc')]), edge='#6a8294', ew=.05, r=.16)
        p.box(-1.95, .86, 1.95, 1.32, '#16283a', r=.06)
        M.words(p, f'{int(lit * 30) * 15:03d} V', 1.2, .95, .32, '#5fd8ff')
        for n in range(30):
            q = -1.95 + 3.9 * n / 29
            p.disc(q, .45, .05, M.heat(n + 1) if lit * 30 > n else '#8a9cac')


@shot('ru1')
def s_ru1(f, t):
    f.view(0, 3.9, 96 + 3 * t, 590)
    f.sky([(-4, '#8fa8ba'), (12, '#b8d4e4')])
    k = f.k(f.i, .1, 1.3)
    with f.world() as p:
        new_lab(p, f)
        M.desk(p, 3.4, 0, 6.2, 2.45, '#7a94a8')
        new_machine(p, 3.4, 2.45, 1.25, .1)
        for n in range(6):                                              # a calendar that sheds its pages
            u = cl(k * 1.5 - .16 * n)
            with p.at(-4.6 + 5 * u * (1 if n % 2 else -1), mix(5.1, .6, u * u), 160 * u * (1 if n % 2 else -1)):
                p.box(-1.9, -1.9, 1.9, 1.6, '#fffaf0', 1 if 0 < u < 1 else 0, edge='#c8bca4', ew=.04)
        p.box(-6.8, 3.1, -2.4, 7.4, '#ffffff', edge='#6a8294', ew=.10)
        p.box(-6.8, 6.3, -2.4, 7.4, '#2f7ab0')
        M.words(p, str(int(1961 + 45 * k)), -4.6, 4.0, 2.1, '#16283a', fit=3.8)
    f.bloom(.35, 222)


@shot('ru2')
def s_ru2(f, t):
    f.view(0, 0, 62 + 1.2 * t, 555)
    wash(f, '#1c3448', '#4a7a9a', '#22405a', y=(-9, 0, 9))
    k = f.k(f.i, 1.4, 1.3)
    order = np.random.default_rng(5).permutation(70)
    with f.world() as p:
        for n in range(70):                                              # seventy people from above
            x, y = -12.6 + 1.94 * (n % 14), 3.95 - 2.1 * (n // 14)
            go = cl(47 * k - order[n]) if order[n] < 47 else 0
            p.box(x - .78, y + .10, x + .78, y + .78, '#e4eef2', edge='#22405a', ew=.05, r=.08)
            p.poly(curve([(x - .66, y - .25), (x, y + .02), (x + .66, y - .25), (x + .5, y - .66), (x - .5, y - .66)], 5), mix_hex('#8fb0c4', '#ff6a5a', go), edge='#22405a', ew=.04)
            p.line([(x + .45, y - .25), (x + .30, y + .32)], M.SKIN, .16)
            p.disc(x, y - .22, .33, ('#2a1a14', '#8a5a34', '#c89a50', '#5a5a5a')[n % 4])
            if go:
                p.disc(x + .32, y + .48, .12, '#ff2f4a', go)
    f.bloom(.5, 195)
    f.label('47 OF 70', 0, 5.5, 104, '#ffb0a0', f.k(f.i, 1.9, .2))


@shot('ru3')
def s_ru3(f, t):
    u = cl((t - .1) / 2.4)
    x = mix(-12.5, 6.3, u)
    f.view(mix(-6, 1.6, u), 4.0, 72, 585)
    f.sky([(-4, '#8fa8ba'), (12, '#b8d4e4')])
    with f.world() as p:
        new_lab(p, f)
        for n in range(4):                                               # four gates, one for each sentence
            gx = -9.4 + 5.8 * n
            done = x > gx
            tone = ('#5fc0cc', '#ffb03a', '#a88ae0', '#ff4a56')[n]
            p.box(gx - .35, 0, gx + .35, 8.2, tone, edge='#16283a', ew=.06)
            p.box(gx - 1.5, 7.2, gx + 1.5, 9.4, tone, edge='#16283a', ew=.06, r=.2)
            M.words(p, str(n + 1), gx, 7.55, 1.75, '#16283a')
            if done:
                M.words(p, 'NO', gx + 2.0, 5.6, 1.4, '#c22b3c', turn=-8)
        M.man(p, x, 0, 6.0, top='#4a8fae', legs='#2c3a4c', hair='#8a5a34', long=True, step=.8 * math.sin(f.t * 8) * (u < 1), near=(x + 1.4, 3.6), face=1)
    f.bloom(.35, 222)


def tubes(f, t, fill, question=0., cam=(0, 3.6, 78)):
    """Test tubes: how many went on after each sentence."""
    f.view(*cam[:2], cam[2] + 2 * t, 575)
    wash(f, '#0e1c2c', '#2c5472', '#12263a', y=(-5, 3, 12))
    with f.world() as p:
        p.box(-14, -1.5, 14, -.9, '#8fb0c4', edge='#12263a', ew=.06)
        p.box(-11, 6.2, 11, 6.7, '#8fb0c4', edge='#12263a', ew=.06)
        for n, share in enumerate((64, 46, 10, 0)):
            x = -7.8 + 5.2 * n
            tone = ('#5fd8e4', '#ffb03a', '#b89af0', '#ff4a56')[n]
            shape = curve([(x - 1.3, 7.6), (x - 1.3, 1.2), (x - 1.2, .2), (x, -.6), (x + 1.2, .2), (x + 1.3, 1.2), (x + 1.3, 7.6)], 6, False)
            p.poly(shape, '#dff4ff', .10)
            top = -.6 + 7.6 * share / 100 * fill[n]
            if share and fill[n] > 0:
                with p.clip(shape):
                    p.poly([(x - 1.5, -1), (x + 1.5, -1), (x + 1.5, top), (x + .5, top + .10 * math.sin(f.t * 4 + n)), (x - .5, top - .10 * math.sin(f.t * 4 + n)), (x - 1.5, top)], tone, .92)
                    for q in range(6):
                        u = (f.t * .4 + q * .17) % 1
                        p.disc(x + .8 * math.sin(q * 5), mix(-.4, top, u), .10, '#ffffff', .5)
                p.lamp(x, top, 2.6, tone, .4)
            p.line(shape, '#e6f7ff', .11)
            p.line([(x - .9, 6.9), (x - .9, 1.4)], '#ffffff', .12, .35)
            p.disc(x, -2.2, .62, tone)
            M.words(p, str(n + 1), x, -2.56, 1.0, '#0e1c2c')
    for n, share in enumerate((64, 46, 10)):
        f.label(f'{share}%', -7.8 + 5.2 * n, 8.2, 82, WHITE, cl(fill[n] * 5 - 4))
    if question:
        f.label('?', 7.8, 2.2, 260, M.CORAL, question)


@shot('ru4')
def s_ru4(f, t):
    tubes(f, t, [f.k(f.i, .02 + .16 * n, .35) for n in range(3)] + [0], f.k(f.i, .75, .15))
    f.bloom(.7, 175)


@shot('ru5')
def s_ru5(f, t):
    f.view(0, 0, 92 + 4 * t, 550)
    f.sky([(-7, '#0a0508'), (0, '#5a1020'), (7, '#0a0508')])
    k = cl(t / .22)
    with f.world() as p:
        rays(p, 0, .2, 17, '#ff8a7a', .08, 18, f.t * .1)
        s = 1 + .5 * (1 - eo(k))
        with p.at(0, 0, 0, s):
            p.disc(.25, -.25, 3.9, '#000000', .45, squash=1.12)
            p.disc(0, 0, 3.9, '#fff6e2', squash=1.12)
            p.disc(0, 0, 1.75, '#6a1626', squash=1.5)
        p.lamp(0, 0, 9, (1, .4, .35), .35)
    f.shake(8 * math.exp(-6 * max(0, t - .15)))
    f.bloom(.7, 185)
    f.label('NOBODY', -6.6, .1, 120, WHITE, f.k(f.i, .35, .15))
    f.label('NOT ONE', 6.6, .1, 120, WHITE, f.k(f.i, .55, .15))


@shot('ru6')
def s_ru6(f, t):
    f.view(0, 0, 96 + 2 * t, 550)
    wash(f, '#2a1c12', '#a87a4a', '#4a3220', (0, 2, 10, (1, .9, .65), .4), (-6, 0, 6))
    with f.world() as p:
        for x in np.arange(-13, 14, 2.4):
            p.line([(x, -8), (x + .4, 8)], '#7a5632', .05)
        for n in range(3):
            k = f.k(f.i, .0 + .7 * n, .18)
            x = -6.0 + 6.0 * n
            with p.at(x + .3 * (1 - k), .3 + 1.2 * (1 - k), (-6, 2, 7)[n], 1 + .4 * (1 - k)):
                p.box(-2.4, -3.0, 2.6, 2.8, '#000000', .3 * k)
                p.box(-2.5, -2.9, 2.5, 2.9, '#fffaf0', k, edge='#b8a888', ew=.05)
                M.words(p, 'NO.', 0, -.9, 3.0, '#c22b3c', k)
                M.words(p, f'AFTER SENTENCE {n + 1}', 0, -2.3, .56, '#4a3a34', k, fit=4.4)
    f.bloom(.35, 215)


@shot('ru7')
def s_ru7(f, t):
    k = f.k(f.i, 0, .8)
    lanes(f, t, (1, 1, 1, 0), 1., 1., (mix(0, 5.6, k), .4 * k, mix(3, 30, k)))
    with f.world() as p:
        x = 9.6
        M.palm(p, x + 1.9, 9.6 + .1 * math.sin(f.t * 3), 200, .9, 'hold', sleeve=M.YOU, flip=-1, arm=10)
    f.bloom(.5, 190)


@shot('ru8')
def s_ru8(f, t):
    k = f.k(f.i, .25, .8)
    lanes(f, t, (1, 1, 1, 1), 0., 1., (0, .1, 2 + t))
    with f.world() as p:
        cloth(p, f, 7.4, 11.8, 10.9, -.3, .02 + .98 * k)
    f.bloom(.5, 190)
    f.big(f.i, 'LAST PLACE', 138, 108, M.CORAL, delay=.8)


def bed(p, x, y, tone='#5a78b0', s=1.):
    with p.at(x, y, 0, s):
        p.box(-4.0, .5, 4.0, 1.25, '#6d402c', edge='#2e1a12', ew=.06)
        for q in (-3.8, 3.8):
            p.box(q - .16, 0, q + .16, 3.4 if q < 0 else 2.1, '#6d402c', edge='#2e1a12', ew=.05)
        p.box(-3.7, 1.25, 3.7, 1.95, '#f4ead4', edge='#b8a888', ew=.05, r=.15)
        p.box(-3.5, 1.95, -1.8, 2.45, '#ffffff', edge='#c8bca4', ew=.05, r=.2)


@shot('ru9')
def s_ru9(f, t):
    f.view(0, 3.6, 98 + 4 * t, 590)
    flash = .5 + .5 * math.sin(f.t * 19)
    wash(f, '#3a1410', '#c8583a', '#5a2018', y=(-4, 4, 12))
    with f.world() as p:
        rays(p, 4.6, 5.3, 18, '#ffe0a0', .10 + .05 * flash, 14, f.t * .4)
        floor(p, 0, '#6a2c22', '#ffb08a')
        bed(p, -1.8, 0)
        with p.clip([(-9, 1.9), (3, 1.9), (3, 9), (-9, 9)]):
            M.man(p, -2.9, .9, 5.6, sit=True, near=(-1.6, 5.3), far=(-3.9, 5.3), nod=-14, lean=-6, shadow=False)
        p.poly(curve([(-3.4, 1.9), (-3.2, 2.9), (-1.0, 2.7), (1.6, 2.5), (1.9, 1.9)], 6), '#5a78b0', edge='#2c4068', ew=.05)
        jx = .10 * math.sin(f.t * 60)
        cx, cy = 4.7 + jx, 5.3                                           # the alarm shouts the order
        for s in (-1, 1):
            p.disc(cx + s * 1.15, cy + 1.75, .75, '#ffd25a', edge='#6a4310', ew=.08)
            p.line([(cx + s * .9, cy - 1.6), (cx + s * 1.4, cy - 2.3)], '#6a4310', .22)
        p.disc(cx, cy, 2.0, '#e4304a', edge='#6a1020', ew=.12)
        p.disc(cx, cy, 1.6, '#fffaf0')
        M.words(p, 'YOU', cx, cy + .12, .95, '#201633')
        M.words(p, 'MUST', cx, cy - .95, .95, '#c22b3c')
        p.box(3.2, 0, 6.4, 3.0, '#6d402c', edge='#2e1a12', ew=.06)
    f.bloom(.6, 188)
    f.big(f.i, 'WAKE UP', 160, 140, WHITE, delay=.3)


@shot('ru10')
def s_ru10(f, t):
    n = 12 + 1.6 * t
    x, y = (n - .5) * M.TREAD, n * M.RISE
    f.view(x + 1.0, y + 3.6, 82, 590)
    f.sky([(-60, '#0a0a24'), (60, '#1a1a48')])
    f.art(M.shaft(), tone=(.62, .70, 1.25))
    M.stairs(f, n, levers=False, dim=.6)
    with f.world() as p:
        ang = math.degrees(math.atan2(M.RISE, M.TREAD))
        atom(p, x + 5.8, y + 7.0, 1.7, f.t * .5, '#ffe6a0')               # a kind night-light
        with p.at(x, y + .42, ang):
            bed(p, 0, 0)
            p.disc(-2.7, 2.72, .46, M.SKIN, squash=1.0)
            p.poly(curve([(-3.15, 2.6), (-3.2, 3.1), (-2.7, 3.3), (-2.25, 3.05), (-2.6, 2.95), (-2.9, 2.6)], 6), M.HAIR)
            p.poly(curve([(-2.4, 1.95), (-2.2, 2.9), (-.4, 3.05), (1.6, 2.7), (3.5, 2.5), (3.7, 1.95)], 6), M.YOU, edge='#8a6414', ew=.05)
            for q in (-3.2, 3.2):
                p.disc(q, -.05, .36, '#c3ced8', edge='#4c5a66', ew=.06)
        for q in range(3):
            u = (f.t * .35 + q / 3) % 1
            M.words(p, 'Z', x - 2.0 + 1.6 * u, y + 4.0 + 3.0 * u, .7 + .8 * u, '#e6ecff', (1 - u))
    f.bloom(.7, 172)
    f.big(f.i, 'SLEEP WELL', 160, 130, M.ICE, delay=.2)


@shot('ru11')
def s_ru11(f, t):
    f.view(0, 3.7, 82 + 2 * t, 590)
    wash(f, '#20242c', '#5a6a5c', '#2a3230', y=(-4, 4, 12))
    k = f.k(f.i, 1.9, .9)
    with f.world() as p:
        floor(p, 0, '#4a5648', '#9ab09a')
        for n in range(7):
            x = -9.9 + 3.3 * n
            tone = (M.YOU, '#5a78b0', '#a85a8a', DUTCH, '#6a8a6a', '#3f6f96', '#b8794a')[n]
            M.man(p, x, 0, 6.0, top=mix_hex('#5f6a4a', tone, k), legs=mix_hex('#4a5440', '#3b3552', k), wear='shirt' if n % 2 else 'sweater', hair=('#2a1a14', '#6a4a34', '#c89a50')[n % 3], shadow=False)
            u = cl(k * 1.3 - .05 * n)
            with p.at(x + .1 + 1.6 * u, 5.55 + 5.5 * u, 50 * u):           # the helmets fly away
                p.poly(curve([(-.72, 0), (-.62, .55), (0, .85), (.62, .55), (.72, 0)], 6), '#6a7650', 1 - .7 * u, edge='#2c3424', ew=.06)
                p.line([(-.85, .0), (.85, .0)], '#4a5438', .14, 1 - .7 * u)
    f.bloom(.5, 195)
    f.big(f.i, 'NOT SOLDIERS', 160, 130, WHITE, delay=1.7)


@shot('ru12')
def s_ru12(f, t):
    f.view(1.4, 4.1, 74 + 2 * t, 590)
    wash(f, '#1a1222', '#5a4060', '#241a30', y=(-4, 4, 12))
    with f.world() as p:
        floor(p, 0, '#4a3450', '#a88ab8')
        p.lamp(-5, 5, 10, (1, .85, .5), .45)
        p.box(7.4, 0, 13.8, 9.4, '#7a2c3a')
        p.lamp(10.6, 4.4, 6, (1, .25, .2), .5)
        p.box(6.6, 0, 7.6, 11.0, '#cdbfa6', edge='#fff6e0', ew=.08)
        for y in np.arange(.3, 11, .9):
            p.line([(6.7, y), (7.5, y + .7)], '#a08c72', .07)
        p.box(6.6, 9.2, 14.4, 10.2, '#cdbfa6', edge='#fff6e0', ew=.08)
        M.strapped(p, 11.4, 0, -1, .8, f.t)
        for n in range(5):                                               # they hand the flask on, with both hands
            x = -10.2 + 3.5 * n
            q = math.sin(f.t * 3 - n * 1.1)
            M.man(p, x, 0, 6.0, top=(M.YOU, '#5a78b0', '#a85a8a', '#6a8a6a', DUTCH)[n], near=(x + 1.5, 3.9 + .2 * q), far=(x + 1.2, 3.6 + .2 * q), wear='shirt' if n % 2 else 'sweater', hair=('#2a1a14', '#6a4a34', '#c89a50')[n % 3])
        u = (f.t * .55) % 1
        for n in range(3):
            x = mix(-8.6, 5.2, (u + n / 3) % 1)
            y = 4.0 + .3 * abs(math.sin(x * .9))
            p.lamp(x, y + .3, 2.0, (1, .85, .45), .7)
            p.poly([(x - .10, y + .9), (x + .10, y + .9), (x + .10, y + .55), (x + .40, y), (x - .40, y), (x - .10, y + .55)], '#ffd25a', edge='#fffaf0', ew=.05)
    f.bloom(.6, 182)
    f.big(f.i, 'HELPERS', 155, 130, GOLD, delay=.2)


# --- the phone rings -----------------------------------------------------------------------------------------------------------------------------
WARD = '#6a5fb8'


def rotary(p, x, y, s=1., tone='#2f2a52', up=0., ring=0., t=0.):
    """A desk telephone of the sixties; up lifts the receiver."""
    with p.at(x + .05 * ring * math.sin(t * 70), y, 0, s):
        p.poly(curve([(-1.5, 0), (-1.3, .9), (-.75, 1.35), (.75, 1.35), (1.3, .9), (1.5, 0)], 6), tone, edge=M.tint(tone, .5), ew=.05)
        p.disc(0, .62, .52, '#d8dcec', edge=M.tint(tone, .5), ew=.04)
        for k in range(10):
            a = .5 + k * .56
            p.disc(.37 * math.cos(a), .62 + .37 * math.sin(a), .07, tone)
        p.disc(0, .62, .17, tone)
        with p.at(0, 1.55 + up, 14 * ring * math.sin(t * 50) + 8 * min(1, up)):
            p.line([(-1.15, .12), (1.15, .12)], tone, .30)
            for q in (-1.25, 1.25):
                p.box(q - .36, -.26, q + .36, .22, tone, edge=M.tint(tone, .5), ew=.04, r=.12)


def ward(p, f, night=1.):
    """A hospital corridor with doors."""
    p.box(-30, 0, 30, 12, p.shade(0, 12, 0, 0, [(0, mix_hex('#c4d4dc', '#2a2a5c', night)), (1, mix_hex('#e6eee6', '#4a4888', night))]))
    p.box(-30, 0, 30, 3.2, mix_hex('#8fc0b0', '#38386c', night))
    p.box(-30, 3.1, 30, 3.35, mix_hex('#ffffff', '#7a78c0', night))
    for x in (-13.5, -4.6, 13.0):
        p.box(x - 1.9, 0, x + 1.9, 7.6, mix_hex('#a8c8d4', '#22224c', night), edge=mix_hex('#ffffff', '#7a78c0', night), ew=.12)
        p.box(x - .7, 4.6, x + .7, 6.6, mix_hex('#e8f6ff', '#5a5aa0', night), edge=mix_hex('#7a98a8', '#7a78c0', night), ew=.08)
        p.disc(x + 1.4, 3.4, .14, '#d8dcec')
    floor(p, 0, mix_hex('#9ab8b8', '#26264e', night), mix_hex('#ffffff', '#8a88d0', night))


def nurse(p, x, y=0., h=5.7, **k):
    M.man(p, x, y, h, **dict(dict(top='#f2f4fa', skin=M.SKIN, hair='#5a3424', wear='dress', hat='nurse'), **k))


@shot('nu1')
def s_nu1(f, t):
    f.view(1.6, 4.0, 84 + 3 * t, 590)
    f.sky([(-4, '#16163a'), (12, '#2a2a5c')])
    ring = 1 if (t % 1.3) < .8 else 0
    with f.world() as p:
        ward(p, f)
        p.poly([(1.6, 12), (4.4, 12), (8.4, 0), (-2.4, 0)], '#ffe9b8', .16)
        p.lamp(3, 4, 7, (1, .9, .6), .4)
        M.desk(p, 3.4, 0, 6.4, 2.6, '#7a6a9a')
        rotary(p, 4.6, 2.6, .85, '#e4304a', 0, ring, f.t)
        for k in range(3):
            u = (f.t * 1.7 + k / 3) % 1
            for a0, a1 in ((.3, 1.2), (1.94, 2.84)):
                p.c.new_path()
                p.c.arc(4.6, 4.0, 1.0 + 2.1 * u, a0, a1)
                p._fill(None, (1 - u) * ring, '#ffd9a0', .11)
        nurse(p, -1.5, near=(-.3 + .7 * ss(t / 2), 3.4), step=.3, lean=4)
    f.bloom(.6, 185)


@shot('nu2')
def s_nu2(f, t):
    f.view(0, 0, 100 + 3 * t, 555)
    wash(f, '#14143a', '#4a4694', '#1c1a4c', y=(-6, 0, 7))
    with f.world() as p:
        p.lamp(-5, 1, 8, (1, .3, .35), .35)
        with p.at(-4.6, .2, 62):                                         # a huge receiver
            p.line(curve([(-3.4, .2), (-1.6, 1.5), (1.6, 1.5), (3.4, .2)], 8, False), '#7a1424', 1.75)
            p.line(curve([(-3.4, .3), (-1.6, 1.55), (1.6, 1.55), (3.4, .3)], 8, False), '#e4304a', 1.45)
            for x in (-3.6, 3.6):
                p.box(x - 1.35, -1.3, x + 1.35, .5, '#e4304a', edge='#7a1424', ew=.09, r=.35)
                p.box(x - 1.15, -1.6, x + 1.15, -1.2, '#7a1424', r=.1)
        pts = [(x, 2.2 + .75 * math.sin(x * 2.6 - f.t * 13) * math.exp(-((x - .4) / 2.0) ** 2) * (.6 + .4 * math.sin(f.t * 5))) for x in np.linspace(-3.0, 3.8, 90)]
        p.line(pts, '#ffd9a0', .13)
        nurse(p, 5.9, -5.0, 9.0, face=-1, near=(4.4, .3 + .1 * math.sin(f.t * 2)), far=(5.6, 2.3), nod=4, shadow=False)
        p.line([(5.35, 2.35), (6.05, 3.35)], '#7a1424', .48)
        p.line([(5.35, 2.35), (6.05, 3.35)], '#e4304a', .34)
    f.bloom(.6, 182)
    say(f, .2, 4.3, 'GIVE IT TO HIM NOW.', f.k(f.i, 1.1, .2), size=66, tail=(-1.2, -.7))


@shot('nu3')
def s_nu3(f, t):
    f.view(0, 0, 100 + 4 * t, 555)
    wash(f, '#14143a', '#5a56a8', '#1c1a4c', (0, 1, 9, (1, .92, .75), .35), (-6, 0, 7))
    with f.world() as p:
        p.box(-14, -8, 14, -3.0, '#38386c')
        p.line([(-14, -3.0), (14, -3.0)], '#8a88d0', .10)
        p.box(-5.6, -3.0, -.2, 2.6, p.shade(-5.6, 0, -.2, 0, [(0, '#7a3a14'), (.3, '#c8702a'), (1, '#a8551c')]), edge='#4a200c', ew=.10, r=.45)
        p.box(-5.2, 2.5, -.6, 4.0, '#f4f6fa', edge='#8a8aa8', ew=.08, r=.2)
        p.box(-5.6, -2.0, -.2, 1.8, '#fffaf0', edge='#4a200c', ew=.05)
        M.words(p, 'MAXIMUM', -2.9, .75, .92, '#201633', fit=4.6)
        M.words(p, '10', -3.4, -1.65, 2.4, '#c22b3c')
        M.words(p, 'MG', -1.5, -1.6, 1.0, '#c22b3c')
        k = f.k(f.i, .35, .3)
        with p.at(4.1, -.2 + 2 * (1 - k), 6):
            p.box(-2.7, -2.6, 2.7, 2.9, '#fffaf0', k, edge='#b8a888', ew=.05)
            M.words(p, 'ORDER', 0, 1.55, .95, '#201633', k)
            p.line([(-2.2, 1.25), (2.2, 1.25)], '#201633', .05, k)
            M.words(p, '20', -.5, -1.6, 2.9, '#c22b3c', k)
            M.words(p, 'MG', 1.7, -1.5, 1.0, '#c22b3c', k)
    f.bloom(.5, 200)
    f.big(f.i, 'DOUBLE', 150, 130, M.CORAL, delay=.5)


@shot('nu4')
def s_nu4(f, t):
    f.view(mix(-1.5, 1.5, ss(t / 3)), 3.7, 60 + t, 570)
    f.sky([(-4, '#16163a'), (12, '#2a2a5c')])
    go = f.k(f.i, .5, 2.2)
    with f.world() as p:
        ward(p, f)
        for n in range(22):
            row = n % 2
            x = -14.6 + 1.32 * n + (0 if n == 13 else 1.4 * go)
            y = -.55 * row
            still = n == 13
            nurse(p, x, y, 5.6, face=1, step=0 if still else .7 * math.sin(f.t * 8 + n), hair=('#5a3424', '#2a1a14', '#b8803a', '#8a4a2a')[n % 4], near=(x + 1.0, y + 3.4) if not still else (x + .2, y + 2.6), top='#f2f4fa' if not still else '#9fe0b8', shadow=False)
            if not still:
                p.line([(x + .75, y + 3.36), (x + 1.45, y + 3.36)], '#d8dcec', .10)
                p.disc(x + 1.1, y + 3.52, .12, '#ff5a45')
            else:
                p.lamp(x, 3.4, 3.4, (.5, 1, .7), .5)
    f.bloom(.6, 185)
    f.big(f.i, '21 OF 22', 160, 140, M.CORAL, delay=.4)


@shot('nu5')
def s_nu5(f, t):
    f.view(0, 3.9, 96 + 2 * t, 590)
    f.sky([(-4, '#16163a'), (12, '#2a2a5c')])
    with f.world() as p:
        p.box(-30, 0, 30, 12, p.shade(0, 12, 0, 0, [(0, '#2a2a5c'), (1, '#4a4888')]))
        floor(p, 0, '#26264e', '#8a88d0')
        p.box(1.6, 0, 6.8, 8.6, '#fff0cc', edge='#8a88d0', ew=.2)
        p.lamp(4.2, 4.2, 8, (1, .9, .6), .55)
        p.box(3.2, 1.0, 8.6, 2.0, '#d8dcec')                              # the bed behind the door
        p.box(6.4, 2.0, 8.2, 2.7, '#ffffff', r=.2)
        p.box(6.9, 0, 30, 12, p.shade(0, 12, 0, 0, [(0, '#2a2a5c'), (1, '#4a4888')]))
        x = -3.2
        nurse(p, x, near=(x + 1.4, 3.6), far=(x + 1.2, 3.3), nod=-6)
        p.line([(x + 1.05, 3.5), (x + 2.2, 3.5)], '#d8dcec', .12)
        p.disc(x + 1.65, 3.72, .16, '#ff5a45')
        M.man(p, 1.0, 0, 6.2, top='#5a8a78', legs='#22303a', hair='#3a2a24', face=-1, wear='suit', tie='#d8b04a', near=(-.7, 4.9), far=(.4, 3.0))
    f.bloom(.5, 192)
    say(f, .4, 7.8, 'STOP.', f.k(f.i, .1, .2), M.MINT, size=84, tail=(.6, -1))
    stamp(f, 'INVENTED', -5.4, 6.3, 120, M.CORAL, f.k(f.i, 1.9, .18), -8)


@shot('nu6')
def s_nu6(f, t):
    k = f.k(f.i, .1, 1.3)
    f.view(1.6, 4.0, 86 + 3 * t, 590)
    f.sky([(-4, '#9ab8b8'), (12, '#c4d4dc')])
    with f.world() as p:
        ward(p, f, 1 - k)
        M.desk(p, 3.4, 0, 6.4, 2.6, mix_hex('#7a6a9a', '#c8a06a', k))
        p.box(3.4, 2.6, 5.8, 3.2, mix_hex('#e4304a', '#e0a83a', k), edge='#5a3a14', ew=.05, r=.12)
        for q in range(12):
            p.box(3.9 + .30 * (q % 3), 2.68 + .11 * (q // 3), 4.08 + .30 * (q % 3), 2.75 + .11 * (q // 3), '#fffaf0')
        p.line([(3.3, 3.42), (5.9, 3.42)], mix_hex('#e4304a', '#e0a83a', k), .26)
        nurse(p, -.9, near=(.4, 3.2), top=mix_hex('#f2f4fa', '#8fd0e0', k), hat='nurse' if k < .6 else None, long=k > .6)
        p.disc(-7.6, 7.0, 1.1, '#fffaf0', edge='#4a6a7a', ew=.14)            # the years race
        a = math.pi / 2 - 22 * k
        p.line([(-7.6, 7.0), (-7.6 + .85 * math.cos(a), 7.0 + .85 * math.sin(a))], '#201633', .10)
        p.line([(-7.6, 7.0), (-7.6 + .55 * math.cos(a / 5), 7.0 + .6 * math.sin(a / 5))], '#201633', .14)
    f.bloom(.4, 212)
    f.big(f.i, '11 YEARS LATER', 160, 125, WHITE, delay=.3)


@shot('nu7')
def s_nu7(f, t):
    f.view(0, 4.1, 96 + 2 * t, 590)
    f.sky([(-4, '#9ab8b8'), (12, '#c4d4dc')])
    with f.world() as p:
        ward(p, f, 0.)
        p.lamp(0, 4, 9, (1, .95, .7), .35)
        nurse(p, -3.4, top='#8fd0e0', hat=None, long=True, near=(-2.3, 3.9 + .2 * math.sin(f.t * 4)), far=(-2.6, 2.9))
        nurse(p, .7, top='#f0a8a0', hat=None, long=True, hair='#2a1a14', face=-1, near=(-.4, 4.0 + .2 * math.sin(f.t * 4 + 2)), far=(.0, 2.9), nod=4 * math.sin(f.t * 5))
        M.man(p, 4.3, 0, 6.1, top='#a8d0a0', legs='#5a7a6a', wear='scrubs', hair='#4a3a30', face=-1, near=(3.1, 5.2), far=(3.6, 3.0))
        p.box(-2.55, 3.65, -1.95, 4.25, '#c8702a', edge='#4a200c', ew=.05, r=.08)
        p.box(-2.5, 4.25, -2.0, 4.45, '#f4f6fa')
    f.bloom(.4, 212)
    say(f, -4.0, 7.6, 'TWENTY? REALLY?', f.k(f.i, .4, .2), size=62, tail=(.3, -1))
    say(f, 2.6, 8.1, 'NO. THAT IS TOO MUCH.', f.k(f.i, 1.4, .2), M.MINT, size=62, tail=(-.4, -1))


@shot('nu8')
def s_nu8(f, t):
    f.view(0, 0, 66 + 2 * t, 555)
    wash(f, '#2a5a5a', '#7ab8a8', '#3a7070', y=(-8, 0, 8))
    with f.world() as p:
        for n in range(18):
            x, y = -11.0 + 4.4 * (n % 6), 2.6 - 3.6 * (n // 6)
            bad = n in (4, 13)
            k = f.k(f.i, .05 + .03 * n, .15)
            p.box(x - 1.9, y - .5, x + 1.9, y + 2.6, '#dff0e8' if not bad else '#7a1a2c', k, edge='#2a5a5a', ew=.07, r=.15)
            rotary(p, x, y, .85, '#4a8a7a' if not bad else '#ff4a56', .55 if bad else 0., 0, f.t)
            if bad:
                p.lamp(x, y + 1, 3.6, (1, .3, .3), .5 * k)
    f.bloom(.5, 195)
    f.big(f.i, '2 OF 18', 150, 140, WHITE, delay=.25)


@shot('nu9')
def s_nu9(f, t):
    k = f.k(f.i, 1.2, 1.2)
    f.view(0, 3.8, mix(104, 88, k), 590)
    wash(f, '#0e0e2a', mix_hex('#2a2a5c', '#7a6a9a', k), '#12122e', y=(-4, 4, 12))
    with f.world() as p:
        floor(p, 0, '#38386c', '#a8a0e0')
        w = mix(1.6, 6.2, k)
        p.poly([(-.8 - w * .3, 13), (.8 + w * .3, 13), (w, 0), (-w, 0)], '#ffe9b8', .22)
        p.disc(0, 0, w, '#ffe9b8', .35, squash=.10)
        for n, (x, tone, hair) in enumerate(((-3.0, '#f0a8a0', '#2a1a14'), (3.0, '#a8d0a0', '#b8803a'))):
            s = -1 if n else 1
            nurse(p, x + 6.5 * (1 - k) * -s, top=tone, hat=None, long=True, hair=hair, face=s, near=(x + 1.6 * s, 4.2), step=.6 * math.sin(f.t * 8) * (0 < k < 1))
        nurse(p, 0, top='#8fd0e0', hat=None, long=True, near=(.75, 4.55), nod=6 * (1 - k))
        p.line([(.62, 4.35), (.80, 5.25)], '#e0a83a', .20)
        p.line(curve([(.62, 4.3), (.9, 3.2), (.5, 2.2), (1.2, 1.2), (.9, .1)], 6, False), '#e0a83a', .06)
    f.bloom(.6, 185)
    f.big(f.i, 'NOT ALONE', 160, 135, M.MINT, delay=1.7)


# --- two empty chairs ----------------------------------------------------------------------------------------------------------------------------------
@shot('tw1')
def s_tw1(f, t):
    f.view(0, 4.2, 92 + 5 * t, 590)
    M.scene(f, (-1.6, 5.0, 62, 520), .3, him=0, coat_x=-8, light=.95)
    f._bake()
    f.view(0, 4.2, 92 + 4 * t, 590)
    with f.world() as p:                                                   # seen through the window of the dark side room
        for x0, y0, x1, y1 in ((-14, 7.6, 14, 14), (-14, -4, 14, 1.7), (-14, 1.6, -6.6, 7.7), (6.6, 1.6, 14, 7.7)):
            p.box(x0, y0, x1, y1, '#1a1026')
        p.box(-6.7, 1.6, 6.7, 7.7, '#8fe6ff', .10, edge='#5a4a72', ew=.30)
        p.poly([(-5.2, 1.7), (-3.4, 1.7), (-.6, 7.6), (-2.4, 7.6)], '#ffffff', .07)
        M.man(p, 3.6, -2.6, 7.6, top='#2c2240', legs='#1a1428', skin='#6a5a70', hair='#1a1020', wear='suit', tie='#1a1020', face=-1, near=(2.9, 3.6), far=(3.2, 1.0), bald=False, shadow=False)
        p.box(-14, -8, 14, -1.2, '#241736')
        p.line([(-14, -1.2), (14, -1.2)], '#5a4a72', .10)
    f.bloom(.5, 200)


def panel_table(p, f, seats, lit=.3):
    """The long table with three teachers; seats: how far each of the two actors has got up and gone."""
    M.desk(p, .8, 0, 13.4, 2.45)
    M.small_machine(p, 5.0, 2.45, 1.2, lit)
    for n, (x, tone, hair) in enumerate(((-5.6, '#4a9a8a', '#8a5a34'), (-1.8, '#a85a8a', '#2a1a14'))):
        k = seats[n]
        M.seat(p, x, 0, 1, '#8a5a3a')
        if k <= 0:
            M.man(p, x, .1, 5.8, top=tone, hair=hair, sit=True, near=(x + 1.7, 2.85), far=(x + 1.4, 2.7), wear='shirt' if n else 'suit', tie='#201633')
        else:
            xx = x - (7.5 + 2 * n) * max(0, k - .25) / .75
            M.man(p, xx, 0, 6.1, top=tone, hair=hair, face=1 if k < .25 else -1, step=.8 * math.sin(f.t * 8) * (k > .25 and k < .99), near=None, wear='shirt' if n else 'suit', tie='#201633')


@shot('tw2')
def s_tw2(f, t):
    M.scene(f, (-.6, 4.6, 92 + 2 * t, 590), 0, you=False, him=0, coat=False, table=False)
    with f.world() as p:
        panel_table(p, f, (0, 0))
        M.seat(p, 2.0)
        M.man(p, 2.0, .1, 5.7, sit=True, near=(3.9, 3.0), far=(3.6, 2.7))
        coatman(p, -9.6, 0, 6.1, near=(-8.4, 3.5))
    f.bloom(.4, 212)
    k = f.k(f.i, 1.5, .2)
    f.label('ACTOR', -5.3, 5.5, 62, M.MINT, k)
    f.label('ACTOR', -1.5, 5.5, 62, M.MINT, f.k(f.i, 1.8, .2))
    f.label('YOU', 2.3, 5.5, 62, GOLD, f.k(f.i, .3, .2))


@shot('tw3')
def s_tw3(f, t):
    M.scene(f, (-2.6, 4.7, 88 + 2 * t, 590), 0, you=False, him=0, coat=False, table=False)
    a, b = cl((t - .1) / 1.9), cl((t - 1.3) / 1.7)
    with f.world() as p:
        panel_table(p, f, (0, max(.01, b) if t > 1.3 else 0), .34)
        M.seat(p, 2.0)
        M.man(p, 2.0, .1, 5.7, sit=True, near=(3.9, 3.0), far=(3.6, 2.7), face=1, nod=-4)
    f.bloom(.4, 212)
    say(f, -2.6, 7.7, 'I\'M DONE.', f.k(f.i, .1, .2) * (1 - f.k(f.i, 1.1, .15)), M.MINT, size=74, tail=(-.9, -1))
    say(f, -1.4, 7.7, 'ME TOO.', f.k(f.i, 1.3, .2), M.MINT, size=74, tail=(-.6, -1))


@shot('tw4')
def s_tw4(f, t):
    f.view(0, 0, 62 + 1.5 * t, 560)
    wash(f, '#3a1f16', '#b8694a', '#5a3022', y=(-9, 0, 9))
    k = f.k(f.i, .3, 1.5)
    stay = (6, 17, 24, 35)
    r = np.random.default_rng(11)
    with f.world() as p:
        for x in np.arange(-15, 16, 2.4):                                     # the floor from above
            for q, y in enumerate(np.arange(-8, 9, 2.4)):
                if (int((x + 15) / 2.4) + q) % 2:
                    p.box(x, y, x + 2.4, y + 2.4, '#000000', .06)
        for n in range(40):
            x, y = -12.6 + 2.8 * (n % 10), 3.7 - 2.65 * (n // 10)
            a, b, c = r.random(3)
            go = 0 if n in stay else cl(k * 1.6 - .6 * a)
            with p.at(x + .5 * go * (b - .5), y - .55 * go, 34 * go * (c - .5) * 2):          # chairs pushed back
                p.box(-.62, -.62, .62, .62, '#6d402c', edge='#3a1f16', ew=.06, r=.12)
                p.box(-.66, -.80, .66, -.56, '#8a5638', edge='#3a1f16', ew=.05, r=.08)
            if go < 1:
                al = 1 - go
                yy = y - 2.0 * go
                p.poly(curve([(x - .72, yy - .02), (x, yy + .28), (x + .72, yy - .02), (x + .5, yy - .42), (x - .5, yy - .42)], 5), '#e4304a' if n in stay else '#e8c86a', al, edge='#3a1f16', ew=.05)
                p.disc(x, yy, .36, ('#2a1a14', '#8a5a34', '#5a5a5a')[n % 3], al)
    f.bloom(.4, 205)
    f.label('36 LEFT', 0, 5.55, 112, WHITE, f.k(f.i, 1.0, .2))


@shot('tw5')
def s_tw5(f, t):
    f.view(0, 3.9, 92 + 2 * t, 590)
    f.sky([(-4, '#8fa8ba'), (12, '#b8d4e4')])
    a, b = f.k(f.i, 1.2, .6), f.k(f.i, 1.7, .6)
    with f.world() as p:
        new_lab(p, f)
        for x, k, share, tone in ((-5.6, a, .70, '#ff7a5a'), (3.6, b, .63, '#ffb03a')):
            p.box(x - 2.6, 5.6, x + 2.6, 6.6, '#16283a', r=.4)                   # how many were ready to go on
            p.box(x - 2.5, 5.7, x - 2.5 + 5.0 * share * k, 6.5, tone, r=.35)
        M.desk(p, -4.4, 0, 3.6, 2.45, '#7a94a8')
        new_machine(p, -4.4, 2.45, .7, .3)
        M.seat(p, -7.0, 0, 1, '#2f7ab0')
        M.man(p, -7.0, .1, 5.5, top='#4a8fae', legs='#2c3a4c', hair='#8a5a34', sit=True, near=(-5.6, 2.95), far=(-5.8, 2.7))
        M.desk(p, 5.6, 0, 3.6, 2.45, '#7a94a8')
        new_machine(p, 5.6, 2.45, .7, .3)
        M.seat(p, 3.0, 0, 1, '#2f7ab0')
        M.man(p, 3.0, .1, 5.5, top='#4a8fae', legs='#2c3a4c', hair='#8a5a34', sit=True, near=(4.4, 2.95), far=(4.2, 2.7))
        M.seat(p, .6, 0, 1, '#2f7ab0')
        M.man(p, -.75 - .4 * ss(t), 0, 5.8, top='#6fc08a', legs='#2c3a4c', face=-1, hair='#2a1a14', step=.3)
        p.line([(-1.9, 0), (-1.9, 8)], '#ffffff', .06, .8, dash=[.3, .25])
    f.bloom(.35, 222)
    f.label('70%', -5.6, 7.0, 96, WHITE, a)
    f.label('63%', 3.6, 7.0, 96, WHITE, b)


@shot('tw6')
def s_tw6(f, t):
    k = f.k(f.i, 1.15, .5)
    f.view(0, 4.0, 96 + 2 * t, 590)
    wash(f, '#0a1410', mix_hex('#3a2a4a', '#1c5a40', k), '#0c1814', y=(-4, 4, 12))
    with f.world() as p:
        floor(p, 0, mix_hex('#3a2350', '#1c4a38', k), '#8ac0a0')
        if k < 1:                                                           # one alone looks odd
            a = 1 - k
            p.poly([(-6.1, 13), (-5.1, 13), (-3.8, 0), (-7.4, 0)], '#ffe9b8', .25 * a)
            M.man(p, -5.6, 0, 6.0, top='#6fc08a', legs='#2c3a4c', near=(-4.4, 5.2), a=a)
            for n in range(5):
                M.man(p, 1.0 + 1.9 * n, 0, 5.8, top='#5a5470', legs='#3a3450', hair='#2a2438', skin='#a898a8', face=-1, a=a, shadow=False)
            M.words(p, '?', -5.4, 7.2, 1.8, '#ffd25a', a)
        if k > 0:                                                            # two together make a frame
            p.poly([(-1.9, 0), (-1.9, 5.4), (0, 7.4), (1.9, 5.4), (1.9, 0)], '#eafff2', k)
            p.lamp(0, 3.5, 11, (.45, 1, .65), .75 * k)
            p.poly([(-1.9, 0), (1.9, 0), (5.2, -5), (-5.2, -5)], '#dfffee', .4 * k)
            for s, tone in ((-1, '#4a9a8a'), (1, '#a85a8a')):
                x = s * 2.75
                M.man(p, x, 0, 6.6, top=tone, legs='#2c2440', hair='#2a1a14' if s < 0 else '#8a5a34', face=-s, near=(s * .1, 7.7), far=(s * .35, 7.5), a=k)
    f.bloom(.6, 185)
    f.big(f.i, 'A WAY OUT', 150, 130, M.MINT, delay=1.6)


# --- a hint is not a warning ----------------------------------------------------------------------------------------------------------------------------
@shot('air1')
def s_air1(f, t):
    f.view(0, 3.9, 82 + 2 * t, 590)
    wash(f, '#10202c', '#3a6478', '#1a303e', y=(-4, 4, 12))
    with f.world() as p:
        p.box(-9.5, 5.0, 9.5, 10.6, '#24485a', edge='#7ab0c4', ew=.10)
        floor(p, 0, '#274352', '#8ac0d0')
        for n in range(6):                                                    # everybody has something to say, nobody does
            x = -8.4 + 3.36 * n
            s = 1 if n < 3 else -1
            M.seat(p, x, 0, s, '#2f5a6c')
            M.man(p, x, .1, 5.7, sit=True, face=s, top=('#d8a04a', '#6a8ab8', '#a85a8a', '#5f9a8a', '#c86a4a', '#7a6ab0')[n], hair=('#2a1a14', '#8a5a34', '#c89a50')[n % 3], long=n % 2 == 1, near=(x + 1.3 * s, 2.85), far=(x + 1.0 * s, 2.7), nod=10 + 4 * math.sin(f.t * 1.2 + n), wear='suit' if n % 2 == 0 else 'sweater', tie='#201633')
        p.box(-9.6, 2.3, 9.6, 2.65, '#c99a64', edge='#5a3a20', ew=.06)
        for x in (-7, 7):
            p.box(x - .3, 0, x + .3, 2.3, '#8a5a34')
    f.bloom(.5, 192)
    for n in range(6):
        k = f.k(f.i, .5 + .16 * n, .2)
        say(f, -8.4 + 3.36 * n + (.3 if n < 3 else -.3), 6.6, '    ', k * .95, '#cfe6ee', size=52, tail=(-.4 if n < 3 else .4, -1))
    f.big(f.i, 'SILENCE', 140, 120, WHITE, delay=1.9)


def jet(p, x, y, s=1., turn=0., lights=1., body='#e8eef4', dark='#7a8ca4', t=0.):
    """An airliner of the seventies from the side, without any name on it."""
    with p.at(x, y, turn, s):
        p.poly(curve([(-8.6, .1), (-7.4, -.65), (5.6, -.8), (7.8, -.45), (8.6, .0), (7.6, .75), (5.8, .95), (-6.4, .95), (-8.0, .55)], 8), p.shade(0, 1, 0, -.8, [(0, body), (.55, body), (.6, M.tint(body, .82)), (1, dark)]), edge='#2a3448', ew=.06)
        p.poly([(-8.3, .5), (-9.2, 3.5), (-7.9, 3.5), (-5.9, .9)], '#c8553a', edge='#2a3448', ew=.05)
        p.poly([(-8.2, .5), (-9.6, 1.0), (-8.9, 1.05), (-6.8, .65)], dark)
        p.poly([(1.6, -.35), (-2.9, -2.4), (-4.2, -2.4), (-1.6, -.35)], dark, edge='#2a3448', ew=.05)
        for q in (-.3, -1.7):                                                 # engines
            p.box(q - .8, -1.75 + .35 * (q < -1), q + .7, -1.15 + .35 * (q < -1), M.tint(body, .75), edge='#2a3448', ew=.05, r=.2)
        for k in range(26):
            p.box(-6.0 + .44 * k, .32, -5.82 + .44 * k, .58, mix_hex('#1c2a44', '#ffe08a', lights))
        p.poly([(6.7, .35), (7.6, .30), (7.5, .55), (6.8, .68)], mix_hex('#1c2a44', '#bfe6ff', lights))
        if math.sin(t * 6) > .3:
            p.lamp(0, -.9, 1.6, (1, .2, .2), .8)


@functools.lru_cache(None)
def night_city():
    """Lights on the ground, a river and dark hills."""
    def paint(p):
        p.box(-60, -30, 60, 0, p.shade(0, 0, 0, -30, [(0, '#1c2444'), (1, '#0a0e20')]))
        p.poly(curve([(-60, 0), (-40, 3.5), (-22, 1.2), (-6, 4.2), (14, 1.6), (34, 4.8), (60, 1), (60, -2), (-60, -2)], 8), '#141a34')
        r = np.random.default_rng(6)
        for _ in range(1500):
            u = r.random() ** 1.7
            x, y = -60 + 120 * r.random(), -.8 - 27 * u
            if abs(y + 9 + 2.5 * math.sin(x * .12)) < 1.5:
                continue
            s = .08 + .16 * u
            p.disc(x, y, s, ('#ffd98a', '#ffb85a', '#fff3cf', '#8fc8ff')[int(4 * r.random())], .9)
            if r.random() < .10:
                p.lamp(x, y, s * 8, (1, .8, .45), .35)
        for k in range(9):
            y = -3 - 3 * k
            p.line([(-60, y), (60, y + 1.5)], '#ffb85a', .05, .25)
    return Art(-60, -30, 60, 6, 18, paint)


@shot('air2')
def s_air2(f, t):
    f.view(0, 1.5, 34 + t, 560)
    f.sky([(-2, '#c86a5a'), (3, '#6a4a88'), (12, '#1c2048'), (26, '#0c1028')], .6)
    f.art(night_city(), 0, -2)
    a = .55 * t + .9
    pts = [(17 * math.cos(u), 6.9 + 3.0 * math.sin(u)) for u in np.linspace(0, 2 * math.pi, 90)]
    with f.world() as p:
        p.line(pts, '#ffffff', .08, .5, dash=[.7, .6])
        x = mix(-15, 9, ss(t / 4.4))
        jet(p, x, 7.0 + .5 * math.sin(t), 1.05, 3, 1, t=f.t)
    f.bloom(.7, 175)
    f.big(f.i, 'PORTLAND, 1978', 160, 125, WHITE, delay=.3)


CREW = dict(wear='shirt', legs='#1c2a4a', tie='#1c2a4a', hat='pilot', shadow=False)


def cockpit(f, cam, dim=1., gear=1., fuel=None, point=0., look=0.):
    """The front of the plane, cut open: two pilots, and the engineer behind them."""
    f.view(*cam)
    f.sky([(-4, '#1c2048'), (8, '#2c2858'), (20, '#0c1028')], .7)
    with f.world() as p:
        hull = curve([(-14, -1.2), (-14, 8.4), (-4, 8.8), (4, 8.0), (8.2, 5.4), (10.8, 2.6), (11.2, 1.0), (9, -.8), (2, -1.6)], 8)
        p.poly(hull, '#d8e2ec', edge='#5a6c88', ew=.16)
        inner = curve([(-14.6, -.5), (-14.6, 7.7), (-4, 8.0), (3.6, 7.3), (7.5, 4.9), (9.9, 2.4), (10.0, 1.0), (8.6, -.1), (2, -.8)], 8)
        p.poly(inner, p.shade(0, 8, 0, 0, [(0, '#1c2440'), (1, '#34406a')]), edge='#0c1028', ew=.08)
        p.poly([(4.9, 6.35), (7.3, 4.8), (8.5, 3.6), (6.4, 3.6), (4.6, 5.0)], '#6a5a9a', edge='#d8e2ec', ew=.14)
        for n in range(9):
            p.disc(5.6 + .3 * n, 4.9 - .16 * n, .05, '#ffd98a')
        with p.clip(inner):
            p.box(-15, -2, 11, .2, '#141a34')
            p.poly([(5.6, 0), (9.6, 0), (9.6, 2.2), (7.4, 3.3), (5.6, 3.0)], '#10162c', edge='#5a6c88', ew=.06)
            for n in range(6):
                p.disc(6.2 + .52 * (n % 3), 2.6 - .62 * (n // 3), .20, '#0c2030', edge='#8fe6ff', ew=.05)
            for n in range(3):                                                # gear lamps: one stays dark
                on_ = 1. if n != 1 else .5 + .5 * math.sin(f.t * 7)
                M.lamp(p, 5.95 + .55 * n, 3.72, .15, '#7dffb0' if n != 1 else '#ff4a56', on_ * gear)
            p.box(-9.6, 1.2, -5.4, 6.2, '#10162c', edge='#5a6c88', ew=.08, r=.12)      # the engineer's panel
            for n in range(12):
                p.disc(-9.0 + .98 * (n % 4), 5.6 - 1.0 * (n // 4), .32, '#0c2030', edge='#8fa8c8', ew=.05)
                a = 2.2 - (1.3 if n != 5 else 3.6) + .2 * math.sin(f.t + n)
                p.line([(-9.0 + .98 * (n % 4), 5.6 - 1.0 * (n // 4)), (-9.0 + .98 * (n % 4) + .24 * math.cos(a), 5.6 - 1.0 * (n // 4) + .24 * math.sin(a))], '#ffd25a' if n != 5 else '#ff4a56', .06)
            p.lamp(-8.0, 4.6, 1.7, (1, .25, .25), .7 * gear)
            for x, s in ((3.6, 1), (.2, 1)):
                p.box(x - 1.3, .2, x + .4, 1.7, '#4a5a80', r=.15)
                p.box(x - 1.6, .2, x - 1.0, 5.0, '#4a5a80', edge='#1c2440', ew=.05, r=.2)
            M.man(p, .1, .2, 5.7, top='#e4eaf2', sit=True, near=(1.9, 3.1), far=(1.7, 2.8), hair='#8a5a34', nod=3, **CREW)
            M.man(p, 3.5, .2, 5.8, top='#f4f6fa', sit=True, near=(5.7, 3.55), far=(5.4, 2.9), hair='#d8d4cc', nod=6 + look, **CREW)
            p.box(-4.4, .2, -2.6, 1.7, '#4a5a80', r=.15)
            M.man(p, -3.6, .2, 5.7, top='#e4eaf2', sit=True, face=-1, near=(-5.3, 4.3), far=(-5.0, 3.0), hair='#2a1a14', nod=-3, **CREW)
        if dim < 1:
            p.poly(inner, '#05070f', 1 - dim)


@shot('air3')
def s_air3(f, t):
    cockpit(f, (3.8, 3.6, 104 + 3 * t, 575))
    f.bloom(.6, 182)
    f.label('CAPTAIN', 3.7, 6.35, 60, WHITE, f.k(f.i, .2, .2))
    f.label('LANDING GEAR', 7.3, 6.35, 54, M.CORAL, f.k(f.i, .9, .2))


@shot('air4')
def s_air4(f, t):
    f.view(0, -.35, 84 + 2 * t, 545)
    wash(f, '#0a0e1c', '#24305a', '#0c1024', y=(-6, 0, 7))
    k = f.k(f.i, .2, 1.6)
    with f.world() as p:
        p.box(-14, -8, 14, 8, '#1a2240')
        for x, y in ((-9.8, 3.6), (-9.8, -1.8), (9.8, 3.6)):
            p.disc(x, y, 1.9, '#0c1428', edge='#5a6c88', ew=.16)
            p.line([(x, y), (x + .9, y + .9)], '#8fa8c8', .10)
        p.lamp(-1.6, .4, 8, (1, .25, .2), .35 + .15 * math.sin(f.t * 5))
        p.disc(-1.6, .6, 4.5, '#0c1428', edge='#c3ced8', ew=.30)
        p.poly([(-1.6, .6)] + [(-1.6 + 4.2 * math.cos(a), .6 + 4.2 * math.sin(a)) for a in np.linspace(math.radians(200), math.radians(166), 14)], '#c22b3c', .85)
        for n in range(11):
            a = math.radians(200 - 220 * n / 10)
            p.line([(-1.6 + 3.5 * math.cos(a), .6 + 3.5 * math.sin(a)), (-1.6 + 4.15 * math.cos(a), .6 + 4.15 * math.sin(a))], WHITE, .12)
        M.words(p, 'FUEL', -1.6, 1.7, 1.1, '#fff6e2')
        M.words(p, 'E', -4.6, -.75, .9, '#ff8a7a')
        M.words(p, 'F', 1.35, -.75, .9, '#c3ced8')
        a = math.radians(mix(140, 189, k) + .8 * math.sin(f.t * 9))
        p.line([(-1.6, .6), (-1.6 + 3.7 * math.cos(a), .6 + 3.7 * math.sin(a))], '#ffb03a', .22)
        p.disc(-1.6, .6, .45, '#c3ced8')
        M.man(p, 8.6, -6.2, 9.6, top='#e4eaf2', face=-1, near=(5.6, -.2), far=(5.8, -.9), hair='#2a1a14', nod=6, **CREW)
    f.bloom(.7, 178)
    say(f, 4.9, 4.4, '15 MORE MINUTES/WILL RUN US LOW.', f.k(f.i, 1.7, .2), size=60, tail=(1.0, -1))


@shot('air5')
def s_air5(f, t):
    cockpit(f, (-.4, 3.9, 86 + 2 * t, 590), gear=.8)
    k = cl((t - .05) / 1.7)
    x, y = mix(-3.4, 1.6, k), 6.4 + .7 * math.sin(math.pi * k) - 4.6 * max(0, k - .62) ** 1.5 * 3
    with f.world() as p:                                                      # the hint is a paper plane that does not make it
        with p.at(x, max(.5, y), 8 - 70 * max(0, k - .6)):
            p.poly([(1.1, 0), (-.9, .55), (-.5, .0)], '#ffffff')
            p.poly([(1.1, 0), (-.5, 0), (-.8, -.42)], '#b8c8dc')
    f.bloom(.6, 182)
    f.label('A HINT', -3.4, 7.05, 56, WHITE, f.k(f.i, .1, .2))
    f.big(f.i, 'IT NEVER ARRIVES', 140, 110, M.CORAL, delay=1.0)


@shot('air6')
def s_air6(f, t):
    f.view(mix(-1, 1, ss(t / 5)), 1.5, 40, 560)
    f.sky([(-2, '#2a2850'), (4, '#141838'), (16, '#070a1a')], .9)
    f.art(night_city(), 0, -4, tone=(.8, .8, .95))
    off = f.k(f.i, .5, .3)
    with f.world() as p:
        jet(p, mix(-5, 3.5, cl(t / 5)), mix(9.2, 6.2, cl(t / 5)), 1.25, -4, 1 - off, body=mix_hex('#e8eef4', '#4a5674', off), dark='#28304a', t=0 if off else f.t)
        for q in range(3):
            u = cl(1 - off)
            p.lamp(mix(-5, 3.5, cl(t / 5)) - 3, 7.4, 2.5, (1, .7, .4), .5 * u)
    f.veil('#05070f', .22 * off)
    f.bloom(.6, 178)
    f.label('189 ON BOARD', -10, 10.4, 78, WHITE, f.k(f.i, 1.7, .25))
    f.label('10 DEATHS', 11, 10.4, 78, '#c8d4ea', f.k(f.i, 3.3, .25))


@shot('air7')
def s_air7(f, t):
    f.view(0, 0, 100 + 2 * t, 550)
    wash(f, '#1a2230', '#5a6c84', '#263244', (0, 1, 9, (1, .95, .85), .35), (-6, 0, 6))
    with f.world() as p:
        with p.at(-3.6, 0, 3):
            p.box(-3.6, -4.4, 3.6, 4.2, '#000000', .28)
            p.box(-3.75, -4.2, 3.45, 4.4, '#fffaf0', edge='#b8ac94', ew=.05)
            M.words(p, 'ACCIDENT REPORT', -.15, 3.3, .72, '#201633', fit=6.2)
            p.line([(-3.2, 3.0), (2.9, 3.0)], '#201633', .06)
            r = np.random.default_rng(4)
            for n in range(13):
                hot = n in (6, 7)
                p.line([(-3.2, 2.45 - .48 * n), (2.8 - 1.2 * r.random() * (n % 4 == 3), 2.45 - .48 * n)], '#c22b3c' if hot and t > .5 else '#a09a94', .16 if hot else .10)
        a, b = (2.4, -.6), (7.4, -.6)                                       # his worry starts, and fades before it reaches the captain
        for (x, y), tone in ((a, '#ffd25a'), (b, '#f4f6fa')):
            p.disc(x, y, 1.05, '#26304a', edge=tone, ew=.12)
            p.disc(x, y + .30, .34, M.SKIN)
            p.poly(curve([(x - .55, y - .62), (x - .45, y - .12), (x + .45, y - .12), (x + .55, y - .62)], 5), tone)
        for n in range(5):
            u = (f.t * .6 + n / 5) % 1
            p.c.new_path()
            p.c.arc(a[0], a[1], 1.2 + 2.9 * u, -.55, .55)
            p._fill(None, max(0, 1 - 1.55 * u), '#ffd25a', .13)
        p.line([(5.7, -2.1), (5.7, 1.1)], '#c22b3c', .10, .9, dash=[.25, .2])
    f.bloom(.45, 205)
    f.label('CREW', 2.4, .8, 62, GOLD, 1)
    f.label('CAPTAIN', 7.4, .8, 62, WHITE, 1)
    f.label('LOST ON THE WAY', 4.9, 2.6, 88, M.CORAL, f.k(f.i, 1.0, .2))


@shot('air8')
def s_air8(f, t):
    f.view(0, 4.0, 78 + 2 * t, 590)
    wash(f, '#1c2c44', '#6a94b8', '#2c4462', y=(-4, 4, 13))
    k = f.k(f.i, 1.1, .3)
    with f.world() as p:
        floor(p, 0, '#3a5472', '#b8d8f0')
        p.box(-11.2, 3.0, -1.6, 9.8, '#1c2c44', edge='#d8e8f4', ew=.18)      # the lesson on the wall
        jet(p, -6.4, 6.4, .46, 0, 1)
        for q in range(3):
            p.line([(-3.4 + .5 * q, 7.0 + .35 * q), (-3.1 + .5 * q, 7.3 + .35 * q)], '#ffd25a', .12)
        M.man(p, -.1, 0, 6.2, top='#f4f6fa', face=1, near=(1.4, 4.6), far=(-1.8, 5.2), hair='#8a8078', **dict(CREW, shadow=True))
        for n in range(5):
            x = 3.2 + 2.1 * n
            M.seat(p, x, 0, -1, '#3f6f96')
            up = n in (0, 2, 3)
            M.man(p, x, .1, 5.6, top='#e4eaf2', sit=True, face=-1, near=(x - .5, 6.4 + .15 * math.sin(f.t * 6 + n)) if up and k > .4 else (x - 1.3, 2.8), far=(x - 1.1, 2.7), hair=('#2a1a14', '#8a5a34', '#c89a50', '#4a3a30', '#6a4a34')[n], long=n in (1, 3), nod=-6 if up else 0, wear='shirt', legs='#1c2a4a', tie='#1c2a4a')
    f.bloom(.5, 198)
    say(f, 4.0, 8.4, 'CAPTAIN, STOP.', k, GOLD, size=66, tail=(-.5, -1))
    f.big(f.i, 'PRACTICE', 140, 115, WHITE, delay=.1) if t < 1.05 else None


@shot('air9')
def s_air9(f, t):
    f.view(0, 4.0, 82 + 2 * t, 590)
    wash(f, '#0e3436', '#4a9a94', '#164a4a', y=(-4, 4, 13))
    with f.world() as p:
        floor(p, 0, '#1f5a58', '#a0e8dc')
        p.line([(0, 14), (0, 10.4)], '#d8ece8', .22)
        p.poly(curve([(-3.0, 9.4), (-1.6, 10.5), (1.6, 10.5), (3.0, 9.4), (0, 9.1)], 6), '#e8f6f2', edge='#2f6a68', ew=.08)
        p.poly([(-2.6, 9.4), (2.6, 9.4), (5.2, 0), (-5.2, 0)], '#f4fff8', .16)
        p.box(-3.4, 2.3, 3.4, 2.7, '#d8ece8', edge='#2f6a68', ew=.05)
        p.box(-.3, 0, .3, 2.3, '#8ab8b4')
        p.poly(curve([(-3.2, 2.7), (-2.6, 3.4), (0, 3.6), (2.4, 3.3), (3.2, 2.7)], 6), '#3f9a92', edge='#1f5a58', ew=.06)
        for n, (x, s) in enumerate(((-6.6, 1), (-4.2, 1), (4.2, -1), (6.6, -1))):
            M.man(p, x, 0, 6.1, top=('#5fc0b4', '#3f9a92', '#5fc0b4', '#8ad8cc')[n], legs='#2f7a74', wear='scrubs', hair=('#2a1a14', '#8a5a34', '#c89a50', '#4a3a30')[n], long=n == 3, face=s, near=(x + 1.4 * s, 3.9 if n in (1, 2) else 3.2), far=(x + 1.2 * s, 3.4))
            p.poly(curve([(x - .52, 5.55), (x - .50, 6.1), (x, 6.32), (x + .50, 6.1), (x + .52, 5.55)], 5), '#3f9a92')
        for n, tone in enumerate(('#7dffb0', '#ffd25a', '#ff5a45')):
            k = f.k(f.i, 1.5 + .22 * n, .2)
            M.lamp(p, -2.6 + 2.6 * n, 7.4, .70, tone, k)
    f.bloom(.6, 188)


@shot('air10')
def s_air10(f, t):
    f.view(0, 0, 92 + 1.5 * t, 555)
    wash(f, '#0a1a20', '#1f4a54', '#0c2028', y=(-6, 0, 6))
    d = (f.q[f.i][1] - f.q[f.i][0]) / 3
    with f.world() as p:
        for n, (big, word, tone) in enumerate((('C', 'CONCERNED', '#7dffb0'), ('U', 'UNCOMFORTABLE', '#ffd25a'), ('S', 'SAFETY ISSUE', '#ff5a45'))):
            k = f.k(f.i, d * n + .15, .2)
            x = -6.4 + 6.4 * n
            y = -.9 + .55 * n
            p.lamp(x, y + .7, 5.5, tone, .5 * k)
            p.box(x - 2.8, y - 3.0, x + 2.8, y + 3.6, mix_hex('#12303a', tone, .12 * k), edge=mix_hex('#2f5a66', tone, k), ew=.14, r=.3)
            p.disc(x, y + 1.0, 1.75, mix_hex('#1c3a44', tone, k), edge='#0a1a20', ew=.10)
            M.words(p, big, x, y - .02, 2.7, '#0a1a20', .35 + .65 * k)
            M.words(p, word, x, y - 2.25, 1.0, mix_hex('#4a7a88', '#ffffff', k), fit=5.0)
    f.bloom(.7, 180)


@shot('air11')
def s_air11(f, t):
    f.view(0, 0, 96 + 2 * t, 555)
    wash(f, '#1c1420', '#6a4a60', '#2a1c2c', (0, 1, 9, (1, .85, .6), .35), (-6, 0, 6))
    k = f.k(f.i, 1.3, .8)
    a0 = math.radians(mix(205, 78, k))
    with f.world() as p:
        p.box(-9.6, -4.2, 9.6, 4.6, '#c99a64', edge='#5a3a20', ew=.16, r=.4)
        p.box(-9.1, -3.7, 9.1, 4.1, None, edge='#8a5a34', ew=.06, r=.3)
        for n in range(23):
            a = math.radians(214 - 248 * n / 22)
            lit = a >= a0 - .02
            p.line([(2.75 * math.cos(a), .1 + 2.75 * math.sin(a)), (3.3 * math.cos(a), .1 + 3.3 * math.sin(a))], '#ffd25a' if lit else '#6a4428', .17)
        p.disc(.12, -.05, 2.35, '#000000', .35)
        p.disc(0, .1, 2.3, p.shade(-2, 2, 2, -2, [(0, '#f4ead4'), (1, '#a89878')]), edge='#4a3220', ew=.10)
        p.disc(0, .1, 1.7, '#e4d6b8', edge='#a89878', ew=.05)
        p.line([(1.0 * math.cos(a0), .1 + 1.0 * math.sin(a0)), (2.05 * math.cos(a0), .1 + 2.05 * math.sin(a0))], '#c22b3c', .26)
        for q in np.arange(-3.2, 3.6, .55):
            for s in (-1, 1):
                p.line([(s * 5.2, q), (s * 8.6, q)], '#5a3a20', .16)
    f.bloom(.5, 198)
    f.label('HINT', -3.9, -2.6, 70, WHITE, .9)
    f.label('SAY IT', .6, 3.62, 78, GOLD, f.k(f.i, 1.9, .2))
    f.label('SHOUT', 3.9, -2.6, 70, WHITE, .9)


# --- the machine at your job --------------------------------------------------------------------------------------------------------------------------------
def office(p, f, tone='#c4d0d8', low='#8a9cb0', dusk=0.):
    p.box(-30, 0, 30, 14, p.shade(0, 13, 0, 0, [(0, mix_hex(tone, '#3a3a60', dusk)), (1, mix_hex('#bfcad4', '#6a6088', dusk))]))
    for x in np.arange(-26, 30, 6.4):
        p.box(x, 3.4, x + 5.2, 10.4, p.shade(0, 10.4, 0, 3.4, [(0, mix_hex('#8fbcd8', '#4a3a70', dusk)), (1, mix_hex('#c4dae2', '#e8875a', dusk))]), edge=low, ew=.12)
        for n in range(4):                                                    # the city outside
            h = 1.4 + 1.6 * abs(math.sin(x * 3 + n * 2.1))
            p.box(x + .2 + 1.25 * n, 3.46, x + 1.25 + 1.25 * n, 3.46 + h, mix_hex('#a4b8c8', '#2c2850', dusk))
    floor(p, 0, mix_hex('#8fa0b0', '#3a3658', dusk), '#dfe8f0')


def laptop(p, x, y, face=1):
    with p.at(x, y, 0, 1, sx=face):
        p.line([(-.75, .05), (.55, .05)], '#5a6474', .12)
        p.line([(.55, .08), (.95, 1.05)], '#5a6474', .12)
        p.lamp(.2, .7, 1.3, (.7, .9, 1), .35)


@shot('you1')
def s_you1(f, t):
    f.view(0, 4.0, 84 + 3 * t, 590)
    f.sky([(-4, '#8fa0b0'), (12, '#c4d0d8')])
    with f.world() as p:
        office(p, f)
        for n in range(4):
            x = -9.4 + 6.0 * n
            M.desk(p, x + 1.8, 0, 4.0, 2.5, '#d8b890')
            laptop(p, x + 1.9, 2.5)
            M.seat(p, x - .4, 0, 1, '#4a5a72')
            M.man(p, x - .4, .1, 5.6, top=('#5a78b0', M.YOU, '#a85a8a', '#5f9a8a')[n], hair=('#8a5a34', M.HAIR, '#2a1a14', '#c89a50')[n], long=n in (0, 2), sit=True, near=(x + 1.3, 2.85), far=(x + 1.1, 2.75), nod=5)
        k = .5 + .5 * math.sin(f.t * 3)                                        # only its outline hangs over the desks
        p.box(-7.4, 5.9, 7.4, 9.9, '#86aebf', .16 + .10 * k, edge='#ff5a45', ew=.09, r=.2)
        for n in range(30):
            p.disc(-6.6 + 13.2 * n / 29, 7.4, .13, M.heat(n + 1), .35 + .45 * k)
            p.line([(-6.6 + 13.2 * n / 29, 6.4), (-6.6 + 13.2 * n / 29, 6.9)], '#ffffff', .10, .35 + .3 * k)
    f.bloom(.4, 214)


@shot('you2')
def s_you2(f, t):
    f.view(0, 0, 96 + 5 * t, 555)
    wash(f, '#2a1c34', '#8a5a7a', '#3a2846', (0, 0, 9, (1, .8, .6), .35), (-6, 0, 7))
    with f.world() as p:
        M.man(p, 5.4, -7.0, 11.0, face=-1, near=(4.4, 2.6), far=(4.9, -1.6), nod=-4, shadow=False)
        for n in range(5):                                                     # words that travel to your ear
            u = (f.t * .55 + n / 5) % 1
            p.c.new_path()
            p.c.arc(-9.5, 2.6, 2.0 + 12 * u, -.42, .42)
            p._fill(None, 1 - u, ('#8fe6ff', '#ffd25a', '#ff8a6a')[n % 3], .28 * (1 - .4 * u))
        p.poly(curve([(-13, -1.2), (-13, 6.2), (-9.2, 5.0), (-8.4, 2.4), (-9.2, .2)], 6), '#c8a0c0', edge='#3a2846', ew=.12)
    f.bloom(.5, 196)
    f.big(f.i, 'LISTEN', 150, 130, GOLD, delay=.2)


def quote(f, x, y, text, k, tone, size=104, tail=(-1, -1), turn=-2):
    say(f, x, y, text, k, tone, (.10, .06, .16), size, tail, turn=turn)


@shot('you3')
def s_you3(f, t):
    f.view(0, 0, 92 + 3 * t, 560)
    wash(f, '#1c2a3a', '#5a7a94', '#2a3e52', y=(-6, 0, 7))
    k = f.k(f.i, .45, .3)
    with f.world() as p:
        floor(p, -2.8, '#34506a', '#a8d0ec')
        p.poly([(-1.4, -2.8), (3.4, -2.8), (3.4, -2.8 + .95 * k), (-1.4, -2.8 + .95 * k)], '#8e78a8', edge='#241338', ew=.06)      # one harmless little step
        p.line([(-1.4, -2.8 + .95 * k), (3.4, -2.8 + .95 * k)], M.heat(1), .14, k)
        M.man(p, -4.0, -2.8, 6.4, near=(-2.6, .6), step=.25, nod=8)
        M.words(p, '1', 1.0, -2.68, .8, '#fff3d4', k)
        p.lamp(1.0, -1.4, 4.0, M.heat(1), .5 * k)
    f.bloom(.55, 188)
    quote(f, 1.6, 2.7, 'IT\'S JUST/A SMALL THING.', f.k(f.i, .0, .2), '#8fe6ff', tail=(1.0, -1))


@shot('you4')
def s_you4(f, t):
    f.view(0, 3.8, 84 + 3 * t, 590)
    f.sky([(-4, '#2c5a48'), (12, '#8ac0a0')])
    with f.world() as p:
        p.box(-30, 0, 30, 14, p.shade(0, 13, 0, 0, [(0, '#3a7a62'), (1, '#7ab898')]))
        rays(p, 0, 4, 18, '#ffffff', .07, 16, f.t * .08)
        floor(p, 0, '#2c5a48', '#d0f4e0')
        for n in range(6):                                                      # arm in arm for the photo
            x = -6.5 + 2.6 * n
            M.man(p, x, 0, 6.0 + .3 * math.sin(n * 2), top=('#5a78b0', '#e0a83a', '#a85a8a', '#c86a4a', '#f4f6fa', '#4a9a8a')[n], hair=('#8a5a34', '#2a1a14', '#c89a50')[n % 3], long=n in (1, 4), near=(x + 1.6, 4.75), far=(x - 1.6, 4.75), face=1 if n < 3 else -1, shadow=False)
        p.poly([(-1.2, 7.0), (-1.2, 8.8), (1.2, 8.8), (1.2, 7.0), (.2, 6.3), (-.2, 6.3)], '#ffd25a', edge='#6a4310', ew=.08)
        M.words(p, '1', 0, 7.35, 1.2, '#6a4310')
    f.veil('#ffffff', .5 * math.exp(-9 * abs(t - .75)))
    f.bloom(.5, 200)
    quote(f, -7.0, 8.0, 'IT\'S FOR/THE TEAM.', f.k(f.i, .0, .2), '#ffd25a', 96, (.9, -1))


@shot('you5')
def s_you5(f, t):
    f.view(0, 4.2, 88 + 3 * t, 590)
    f.sky([(-4, '#3a3658'), (12, '#3a3a60')])
    with f.world() as p:
        office(p, f, dusk=1.)
        bob = .18 * math.sin(f.t * 2.4)
        M.man(p, -4.4, 0, 6.5, top='#5a3a5a', legs='#241a34', wear='suit', tie='#d8b04a', hair='#c8c4bc', near=(-3.0, 5.4 + bob * .3), far=(-3.8, 3.0))
        p.line([(-2.95, 5.5 + bob * .3), (-2.4, 7.0 + bob)], '#fffaf0', .05)
        p.lamp(-2.2, 8.2 + bob, 3.6, (1, .5, .45), .4)                             # the weight is a balloon
        p.poly(curve([(-4.6, 7.4 + bob), (-4.1, 9.5 + bob), (-.4, 9.5 + bob), (.1, 7.4 + bob), (-2.2, 6.9 + bob)], 7), p.shade(-4, 9, 0, 7, [(0, '#8a8698'), (1, '#4a4658')]), edge='#201a2c', ew=.07)
        M.words(p, 'BLAME', -2.25, 7.75 + bob, 1.25, '#ffd9b0', fit=3.6)
        p.poly(curve([(-3.9, 8.6 + bob), (-3.5, 9.15 + bob), (-2.9, 9.2 + bob)], 5, False), '#ffffff', .4)
        M.man(p, 3.4, 0, 6.0, face=-1, near=(2.3, 3.8), far=(2.7, 2.9), nod=-4)
        M.toggle(p, 6.9, 3.3, 1.1, .2)
        M.lamp(p, 6.9, 5.3, .45, '#ff2f4a', .5 + .5 * math.sin(f.t * 7))
    f.bloom(.6, 186)
    quote(f, 2.9, 8.2, 'I\'LL TAKE/THE BLAME.', f.k(f.i, .35, .2), '#ff9a8a', 90, (-1.2, -.8))


@shot('you6')
def s_you6(f, t):
    f.view(0, .1, 62 + 1 * t, 535)
    wash(f, '#241a3a', '#6a5a9a', '#33264e', y=(-8, 0, 8))
    with f.world() as p:
        for n in range(12):                                                       # a video call full of thumbs up
            x, y = -10.8 + 7.2 * (n % 4), 5.0 - 4.7 * (n // 4)
            you = n == 6
            p.box(x - 3.4, y - 2.15, x + 3.4, y + 2.15, ('#3f6f96', '#5f9a8a', '#a86a5a', '#7a6ab0')[(n * 3) % 4] if not you else '#c8963a', edge='#ffd25a' if you else '#1c1430', ew=.18 if you else .10, r=.25)
            with p.clip([(x - 3.3, y - 2.05), (x + 3.3, y - 2.05), (x + 3.3, y + 2.05), (x - 3.3, y + 2.05)]):
                M.man(p, x - .5, y - 5.3, 7.4, top=('#5a78b0', '#e4eaf2', '#4a4a52', '#c86a4a')[n % 4] if not you else M.YOU, hair=('#8a5a34', '#2a1a14', '#c89a50', '#4a3a30', '#8a8078')[n % 5] if not you else M.HAIR, long=n % 3 == 1, shadow=False, face=1 if n % 2 == 0 else -1, nod=0 if not you else 12)
                if not you:
                    k = f.k(f.i, .35 + .07 * n, .18)
                    with p.at(x + 2.1, y - .9 - 1.5 * (1 - k), 0, .85):
                        p.box(-.75, -.75, .55, .45, '#ffd25a', edge='#8a6414', ew=.06, r=.2)
                        p.line([(-.35, .3), (.05, 1.25)], '#8a6414', .56)
                        p.line([(-.35, .3), (.05, 1.25)], '#ffd25a', .44)
    f.bloom(.5, 196)
    f.label('?', 6.0, .5, 120, WHITE, f.k(f.i, 1.4, .2))


@shot('you7')
def s_you7(f, t):
    k = f.k(f.i, 1.25, .55)
    f.view(0, mix(4.0, .4, k), mix(94, 82, k), 580)
    f.sky([(-30, '#120a20'), (0, '#8fa0b0'), (12, '#c4d0d8')])
    with f.world() as p:
        office(p, f)
        p.box(-30, -14, 30, -.5, p.shade(0, 0, 0, -9, [(0, '#3a2450'), (1, '#120a20')]))
        hole = 3.45 * k
        p.box(-hole, -1, hole, 0, '#2a1a3a')
        for n in range(-5, 2):                                                     # under the carpet: stairs, and you stand on one
            x, y = -1.15 + 2.3 * n, -1.25 + .82 * n
            p.box(x, y - 9, x + 2.33, y, '#4a2f66', edge='#170c26', ew=.05)
            p.line([(x, y), (x + 2.3, y)], M.heat(12 + 2 * n), .14)
        for s in (-1, 1):
            p.box(s * hole if s > 0 else -30, -.5, 30 if s > 0 else s * hole, 0, '#8fa0b0')
            p.box(s * hole if s > 0 else -30, -.95, 30 if s > 0 else s * hole, -.5, '#5a6a7a')
        if k > 0:
            p.lamp(0, -3.4, 7, (1, .6, .35), .5 * k)
        M.desk(p, 6.4, 0, 4.0, 2.5, '#d8b890')
        laptop(p, 6.3, 2.5)
        M.man(p, 0, -1.25 * k, 5.9, nod=26 * f.k(f.i, 1.1, .3), near=(1.1, 3.7 - 1.25 * k), far=(-1.1, 3.5 - 1.25 * k))
    f.bloom(.5, 200)
    f.big(f.i, 'LOOK DOWN', 150, 130, GOLD, delay=1.2)


@shot('you8')
def s_you8(f, t):
    x, y = M.on_step(10)
    f.view(x + .9, y + 4.2, 118 + 4 * t, 580)
    f.sky([(-60, '#07040d'), (60, '#120a20')])
    f.art(M.shaft())
    M.stairs(f, 10, .25 + .75 * f.k(f.i, .6, .7), levers=False)
    with f.world() as p:
        M.man(p, x - 2.4, y - M.RISE, 5.9, near=(x - .7, y + 3.0), face=1, nod=-4)
    f.bloom(.8, 172)


@shot('you9')
def s_you9(f, t):
    f.view(9.4, 5.1, 96 + 3 * t, 520)
    f.sky([(-30, '#120a1c'), (50, '#1c1230')])
    M.front(f, 0)
    k = f.k(f.i, .7, .7)
    with f.world() as p:
        x = 9.0                                                                   # a line of tape, before the first switch is touched
        for w, tone in ((.62, '#8a1a2c'), (.5, '#ff4a56')):
            p.line([(x, 10.6), (x, mix(10.6, 1.2, k))], tone, w, round_=False)
        for q in np.arange(1.6, 10.6, 1.1):
            if q > mix(10.6, 1.2, k):
                p.line([(x - .22, q), (x + .22, q + .4)], '#ffffff', .12)
        M.palm(p, x + .1, mix(10.4, 1.4, k), -24, .95, 'press', sleeve=M.YOU, flip=1, arm=14)
    f.bloom(.5, 194)
    f.label('MY LAST ONE', 13.6, 9.3, 88, WHITE, f.k(f.i, 1.3, .2))


@shot('you10')
def s_you10(f, t):
    f.view(0, 4.1, 104 + 2 * t, 590)
    f.sky([(-4, '#8fa0b0'), (12, '#c4d0d8')])
    with f.world() as p:
        office(p, f)
        p.lamp(-3, 5, 7, (1, .85, .5), .4)
        M.man(p, -4.4, 0, 6.3, near=(-3.0, 4.5 + .1 * math.sin(f.t * 5)), far=(-4.9, 2.9), nod=-4)
        M.man(p, 6.6, 0, 6.4, top='#5a3a5a', legs='#241a34', wear='suit', tie='#d8b04a', hair='#c8c4bc', face=-1, near=(5.8, 3.0), far=(6.3, 2.9))
    f.bloom(.4, 212)
    say(f, .9, 6.6, 'I\'M NOT COMFORTABLE/WITH THIS.', f.k(f.i, 1.35, .2), GOLD, size=88, tail=(-1.3, -.7))


@shot('you11')
def s_you11(f, t):
    k = f.k(f.i, 1.7, .4)
    f.view(0, 4.1, 116 + 3 * t, 590)
    f.sky([(-4, '#8fa0b0'), (12, '#c4d0d8')])
    with f.world() as p:
        office(p, f)
        p.lamp(0, 4.5, 8, (.5, 1, .7), .5 * k)
        M.man(p, -2.7, 0, 6.2, near=(-1.4, 4.3), far=(-2.9, 2.9))
        M.man(p, 2.7, 0, 6.2, top='#5a78b0', hair='#8a5a34', long=True, face=-1, near=(1.5, mix(3.2, 4.4, k)), far=(2.6, 2.9), nod=mix(10, -4, k) + 6 * k * math.sin(f.t * 7))
    f.bloom(.4, 210)
    say(f, -4.8, 7.3, 'ARE YOU?', f.k(f.i, 1.3, .2), GOLD, size=96, tail=(1.0, -1))
    say(f, 4.6, 7.1, 'NOT REALLY.', f.k(f.i, 2.0, .2), M.MINT, size=84, tail=(-1.0, -1))


# --- the last switch ---------------------------------------------------------------------------------------------------------------------------------------------
def gallery(p, f, dark=0.):
    p.box(-30, 0, 30, 15, p.shade(0, 14, 0, 0, [(0, mix_hex('#3a3050', '#14101f', dark)), (1, mix_hex('#7a6a8c', '#2c2440', dark))]))
    for x in (-15, -8.6, 8.6, 15):
        p.box(x - 1.9, 4.2, x + 1.9, 8.8, mix_hex('#e8dcc4', '#3a3248', dark), edge=mix_hex('#c99a64', '#4a3a50', dark), ew=.20)
        p.disc(x, 6.6, .95, mix_hex('#a88ab0', '#2c2440', dark))
        p.box(x - 1.2, 4.7, x + 1.2, 5.3, mix_hex('#a88ab0', '#2c2440', dark))
    floor(p, 0, mix_hex('#8a6a5a', '#2a2036', dark), mix_hex('#e0c0a0', '#5a4a70', dark))


def exhibit(p, f, lit=0., s=1.7):
    p.box(-4.0, 0, 4.0, 2.6, '#f0e6d4', edge='#8a7a6a', ew=.08)
    M.words(p, 'SHOCK GENERATOR, 1961', 0, 1.15, .56, '#201633', fit=6.4)
    M.small_machine(p, 0, 2.6, s, lit)
    p.box(-4.0, 2.6, 4.0, 7.2, '#cfeeff', .10, edge='#e6f7ff', ew=.08)
    p.poly([(-3.4, 2.7), (-2.5, 2.7), (-.6, 7.1), (-1.5, 7.1)], '#ffffff', .10)


@shot('end1')
def s_end1(f, t):
    f.view(0, 4.2, mix(70, 90, ss(t / 4)), 590)
    f.sky([(-4, '#3a3050'), (14, '#3a3050')])
    with f.world() as p:
        gallery(p, f)
        p.poly([(-1.2, 15), (1.2, 15), (5.4, 0), (-5.4, 0)], '#ffe9b8', .22)
        p.lamp(0, 5, 8, (1, .9, .65), .4)
        exhibit(p, f)
        M.man(p, -6.4 + .4 * ss(t / 2), 0, 5.8, top='#5f9a8a', hair='#8a5a34', long=True, near=(-5.3, 3.5), nod=4)
        M.man(p, 6.5, 0, 6.1, top='#c86a4a', hair='#2a1a14', face=-1, near=(5.4, 4.6), nod=4)
        M.man(p, 8.2, 0, 4.2, top='#e0a83a', hair='#c89a50', face=-1, near=(7.3, 3.2), nod=-8)
    f.bloom(.5, 200)
    f.big(f.i, 'AKRON, OHIO', 145, 115, WHITE, delay=1.5)


@shot('end2')
def s_end2(f, t):
    f.view(mix(20, 28, ss(t / 2.2)), 6.4, 66 + 3 * t, 545)
    f.sky([(-30, '#0a0812'), (50, '#0a0812')])
    M.front(f, 0, needle=0)
    f.veil('#0a0818', .42)
    with f.world() as p:
        p.lamp(28, 9, 14, (.7, .85, 1), .22)
    f.bloom(.5, 190)
    f.label('SHOCKS GIVEN: 0', f.cx, 11.6, 120, M.ICE, f.k(f.i, .35, .25))


@shot('end3')
def s_end3(f, t):
    f.view(0, 4.4, 76 + 4 * t, 590)
    f.sky([(-4, '#14101f'), (14, '#14101f')])
    with f.world() as p:
        gallery(p, f, 1.)
        p.poly([(9, 15), (13, 15), (2.5, 0), (-6.5, 0)], '#8fb8ff', .16)                # moonlight in the empty room
        p.lamp(-1, 3.6, 7, (.55, .7, 1), .35)
        exhibit(p, f)
        p.poly([(-4.0, 0), (4.0, 0), (1.0, -3.0), (-8.0, -3.0)], '#05040a', .5)
    motes(f, 30, 8, (.7, .85, 1), .35)
    f.bloom(.6, 178)


@shot('end4')
def s_end4(f, t):
    f.view(0, 4.6, 124 + 4 * t, 600)
    wash(f, '#0c0a14', '#33304a', '#0c0a14', y=(-4, 4, 12))
    with f.world() as p:
        p.poly([(-4.2, 13), (-3.4, 13), (-1.0, 0), (-6.6, 0)], '#dfe8ff', .16)
        p.lamp(-3.6, 5, 5, (.8, .88, 1), .30)
        coatman(p, -3.8, -.4, 6.8, near=(-2.2, 4.5), far=(-4.4, 2.4))
        with p.at(.9, 4.85, 3):                                                             # all he had
            p.box(-2.9, -2.5, 3.3, 2.6, '#000000', .35)
            p.box(-3.0, -2.4, 3.2, 2.7, '#fffaf0', edge='#b8ac94', ew=.05)
            for n, s in enumerate(('PLEASE CONTINUE', 'THE EXPERIMENT REQUIRES IT', 'IT IS ESSENTIAL', 'YOU HAVE NO OTHER CHOICE')):
                k = f.k(f.i, .35 + .22 * n, .2)
                y = 1.65 - 1.12 * n
                p.disc(-2.35, y + .22, .36, '#201633' if n < 3 else '#b81f36', k)
                M.words(p, str(n + 1), -2.35, y + .0, .58, '#fff3d4', k)
                M.words(p, s, -1.75, y + .0, .60, '#201633' if n < 3 else '#b81f36', k, align='l', fit=4.6)
    f.bloom(.5, 198)


@shot('end5')
def s_end5(f, t):
    f.view(0, 4.2, 106 + 3 * t, 590)
    wash(f, '#0c0a14', '#33304a', '#0c0a14', y=(-4, 4, 12))
    with f.world() as p:
        floor(p, -.6, '#2a2640', '#6a6490')
        p.lamp(5.6, 4.6, 6, (1, .2, .28), .45 + .2 * math.sin(f.t * 4))
        coatman(p, -4.6, -.6, 6.9, near=(-5.3, 2.8), far=(-3.9, 2.8), nod=-3)
        M.toggle(p, 5.6, 4.0, 2.1, .0)
        M.lamp(p, 5.6, 7.9, .75, '#ff2f4a', .35 + .3 * math.sin(f.t * 4))
        k = f.k(f.i, .4, .6)
        p.line([(-3.2, 4.0), (mix(-3.2, 3.9, k), 4.0)], '#fffaf0', .07, .8, dash=[.35, .3])      # the distance he never crossed
        for x in (-3.2, mix(-3.2, 3.9, k)):
            p.line([(x, 3.65), (x, 4.35)], '#fffaf0', .08)
    f.bloom(.6, 186)


@shot('end6')
def s_end6(f, t):
    k = ss((t - .2) / 1.2)
    away = ss((t - 2.6) / 1.6)                                                            # and then you take it back
    f.view(mix(5.4, 3.4, k), 5.6, 150 + 5 * t, 560)
    f.sky([(-30, '#0a0812'), (50, '#0a0812')])
    M.front(f, 0)
    f.veil('#0a0818', .50 - .18 * away)
    with f.world() as p:
        p.lamp(1.5, 6.2, 4.6, (1, .78, .45), .55 * (1 - away))
        p.lamp(1.5, 6.2, 9, (.45, 1, .65), .55 * away)
        M.palm(p, 2.05 + 4.6 * away, mix(3.4, 5.35, k) - 2.2 * away, 122, 1.35, 'press' if away < .35 else 'open', sleeve=M.YOU, arm=12, flip=-1)
    f.bloom(.7, 184)
    if away > 0:
        f.hud('SWITCHES PRESSED', '0', 'SO FAR', colour=M.MINT, a=away)


# --- cover and sound ---------------------------------------------------------------------------------------------------------------------------------------------------
def cover(f):
    """The machine cut open: the red staircase inside, you at the last lever, the calm coat a few steps below."""
    f.view(76.4, 36.2, 44, 560)
    f.sky([(-60, '#07040d'), (60, '#1a0a20')])
    f.art(M.shaft(), tone=(1.5, .62, .85))
    with f.world() as p:                                                       # one plain wall behind the stairs, so that 450 is the only number
        p.poly([M.tread(n) for n in range(15, 31)] + [(100, 40), (100, 52), (40, 52)], p.shade(0, 52, 0, 22, [(0, '#5a1236'), (.6, '#4a1238'), (1, '#33102c')]))
        for x0 in range(47, 100, 11):
            p.box(x0, 10, x0 + 1., 52, '#2a0c22', .75)
    M.stairs(f, 30, levers=False)
    with f.world() as p:
        x, y = M.on_step(29)
        p.lamp(x + 3, y + 7, 24, (1, .12, .20), .62)
        p.lamp(x + 3.4, y + 9, 9, (1, .55, .35), .55)
        lx = x + 4.7
        p.box(lx - 1.6, y + M.RISE, lx + 1.6, y + 6.0, '#e9e2cf', edge='#4c5a66', ew=.24, r=.3)
        M.words(p, '450', lx, y + 2.1, 2.7, '#c22b3c', fit=2.8)
        tip = (lx - 1.7, y + 10.0)
        for w, tone in ((1.05, '#39434d'), (.78, '#dfe7ee')):
            p.line([(lx, y + 5.6), tip], tone, w)
        M.lamp(p, *tip, 1.15, '#ff2f4a', 1)
        M.man(p, x - 1.4, y, 12.4, near=(tip[0] - .4, tip[1] - .3), far=(tip[0] - .6, tip[1] - 1.4), lean=6, nod=6, step=.28)
        cx, cy = M.on_step(22)
        coatman(p, cx, cy, 11.6, near=(cx + 3.4, cy + 7.2), far=(cx + 3.0, cy + 6.2))
    f.bloom(.7, 172)
    f.s.text('WOULD YOU', 500, 250, 232, WHITE, outline=.08, fit=850)
    f.s.text('STOP?', 500, 510, 280, rgb3(M.CORAL), outline=.08, fit=850)


def sound(m):
    at = lambda k, d=0.: m.at(N(k), d)
    m.score('machine', 0, at('job1'), .9)
    for mood, a, b, energy in (('office', 'job1', 'job7', .6), ('machine', 'job7', 'pan6', .7), ('clock', 'pan6', 'st1', .6), ('clock', 'st1', 'co1', .9), ('dream', 'co1', 'sw1', .6), ('fire', 'sw1', 're1', .8),
                               ('deep', 're1', 'br1', .6), ('space', 'br1', 'ch1', .6), ('tide', 'ch1', 'tv1', .7), ('carnival', 'tv1', 'tv9', .9), ('noir', 'tv9', 'fa1', .6), ('deep', 'fa1', 'fa2', .8), ('space', 'fa3', 'ar1', .4),
                               ('time', 'ar1', 'ar8', .8), ('earth', 'ar8', 'do1', .9), ('night', 'do1', 'do6', .7), ('earth', 'do6', 'or1', .7), ('machine', 'or1', 'or4', .8), ('deep', 'or6', 'ru1', .7), ('office', 'ru1', 'ru4', .8),
                               ('time', 'ru5', 'ru9', .6), ('dream', 'ru10', 'nu1', .6), ('night', 'nu1', 'nu6', .7), ('earth', 'nu6', 'tw1', .6), ('clock', 'tw1', 'air1', .7), ('tide', 'air1', 'air6', .8), ('deep', 'air6', 'air8', .3),
                               ('office', 'air8', 'you1', .7), ('machine', 'you1', 'you7', .7), ('earth', 'you7', 'end1', .8), ('dream', 'end1', None, .55)):
        m.score(mood, at(a), at(b) if b else None, energy)
    fx = m.fx

    def moan(d, f):
        """A short, dull voice behind a wall."""
        x = m.horn(1.4, f)[:int(d * 48000)].copy()
        x[-1500:] *= np.linspace(1, 0, 1500)
        return x
    seen = None
    for i in range(1, len(LINES)):                                                        # a soft cut under every new place
        if SHOT[i] is not seen:
            fx(m.whoosh(.45, 400, 3600), m.at(i) - .28, .16, (-1) ** i * .3)
        seen = SHOT[i]
    click = lambda k, d=0., g=.9, pan=0.: (fx(m.knock(240), at(k, d), g, pan), fx(m.tick(1500), at(k, d + .02), g * .6, pan))
    slam = lambda k, d=0., g=.9, low=38: (fx(m.boom(2.0, low), at(k, d), g), fx(m.knock(90), at(k, d), g))
    lampon = lambda k, d=0., note=74, g=.3, pan=0.: fx(m.ping(note, 1.0), at(k, d), g, pan)
    buzz = lambda k, d, long=.35, g=.6: fx(m.alarm(long, 118), at(k, d), g)
    step = lambda k, n, d=.2, gap=.36, g=.35: [fx(m.knock(105 + 14 * (j % 2)), at(k, d + gap * j), g, (-1) ** j * .2) for j in range(n)]
    scream = lambda k, d=0., long=.7, g=.4: fx(moan(long, 233) * np.linspace(1, .5, int(long * 48000)), at(k, d), g, .5)
    # the last switch
    fx(m.boom(2.6, 34), 0, 1.)
    buzz('open1', .0, .9, .35)
    scream('open1', 1.3, .8, .35)
    click('open2', .45, 1.1)
    slam('open2', .5, .8)
    fx(m.crowd(3.4), at('open3'), .25)
    for n in range(30):
        fx(m.tick(700 + 60 * n), at('open4', .08 + .045 * n), .30, n / 15 - 1)
    slam('open4', 1.42, .8)
    fx(m.whoosh(.6, 900, 5000), at('open5', .1), .3)
    slam('open5', 1.45, .5, 50)
    for n in range(3):
        lampon('open6', .15 + .3 * n, 69 + 3 * n, .2)
    fx(m.crack(), at('open6', 1.36), .8)
    slam('open6', 1.4, .8)
    step('open7', 8, .7, .22, .3)
    for n in range(3):
        fx(m.clank(170), at('open8', .1 + 1.14 * n), .45, -.5)
    fx(m.groan(1.8, 80, 58), at('open8', .2), .6)
    fx(m.clank(110), at('open9', .25), .9)
    fx(m.whoosh(1.5, 160, 2600), at('open9', .2), .8)
    slam('open9', 1.3, .9, 36)
    # the job
    fx(m.whoosh(.5, 1500, 6000), at('job1', .1), .3)
    fx(m.whoosh(.7, 2200, 7000), at('job1', 1.9), .22)
    fx(m.bell(2.4, 392), at('job2', .2), .3)
    step('job2', 7, .3, .42, .22)
    for n in range(4):
        fx(m.whoosh(.2, 2000, 7000), at('job3', .15 + .1 * n), .25)
    for n in range(2):
        fx(m.ping(88 + 3 * n, .5), at('job3', .9 + .2 * n), .25)
    slam('job3', 1.72, .5, 60)
    fx(m.boom(1.6, 48), at('job4', .3), .5)
    step('job5', 4, .1, .32, .3)
    fx(m.whoosh(.4, 1500, 6000), at('job6', .15), .3)
    fx(m.whoosh(.3, 1800, 6500), at('job6', 1.75), .3)
    lampon('job6', 1.95, 79)
    fx(m.whoosh(.3, 1800, 6500), at('job7', .6), .4)
    slam('job7', .85, .9)
    for d in (.35, .75):
        fx(m.clank(380), at('job8', d), .4, .4)
    fx(m.knock(130), at('job9', .3), .6)
    fx(m.rumble(2.4, 80), at('job9', .2), .4)
    # the panel
    for n in range(3):
        click('pan1', 1.35 + .62 * n, .9, -.4 + .3 * n)
        lampon('pan1', 1.4 + .62 * n, 72 + 2 * n, .2)
    fx(m.whoosh(1.7, 200, 3400), at('pan2', .2), .5)
    fx(m.boom(1.8, 40), at('pan2', 1.6), .7)
    for n in range(3):
        slam('pan3', 1.5 + .42 * n, .45, 44)
    buzz('pan4', 1.76, .28, 1.)
    fx(m.crack(), at('pan4', 1.76), .4)
    for n in range(3):
        buzz('pan5', .25 + .75 * n, .2, .5)
        click('pan5', 1.3 + .4 * n, .6)
    for n in range(3):
        fx(m.knock(420), at('pan6', 1.5 + .45 * n), .3)
    lampon('pan7', .2, 86, .5)
    fx(m.whoosh(1.0, 200, 2600), at('pan8', .1), .5)
    for n in range(26):
        fx(m.tick(620 + 26 * n), at('pan8', .2 + .046 * n), .35, (n % 5 - 2) * .3)
    slam('pan8', 1.0, 1.)
    # the climb
    fx(m.whoosh(1.2, 160, 2400), at('st1', .15), .6)
    fx(m.groan(1.6, 70, 52), at('st1', .5), .5)
    step('st2', 2, .95, .4, .6)
    fx(m.whoosh(.4, 200, 1800, False), at('st3', .05), .6)
    slam('st3', .42, 1.2, 32)
    slam('st3', 1.55, .6, 56)
    for n in range(3):
        fx(m.knock(130 + 14 * n), at('st4', .5 + .8 * n), .7)
        lampon('st4', .6 + .8 * n, 72 + 3 * n, .3)
    fx(moan(.35, 98), at('st5', 1.1), .5, .4)
    fx(moan(.6, 139), at('st6', .8), .6, .4)
    slam('st6', .8, .4)
    for n in range(8):
        lampon('st7', .28 + .13 * n, 69 + n, .25, -.6 + .15 * n)
    for n in range(8):
        fx(m.tick(1500 - 110 * n), at('st8', .88 + .15 * n), .5, .6 - .15 * n)
        fx(m.ping(66 - n, .6), at('st8', .88 + .15 * n), .22, .6 - .15 * n)
    fx(m.boom(2.2, 40), at('st9', .4), .8)
    # four sentences
    for n in range(4):
        fx(m.tick(1100), at('co1', 1.25 + .35 * n), .5)
    lampon('co2', .75, 74, .3)
    fx(m.whoosh(.8, 300, 3000), at('co3', .4), .4)
    for n, q in enumerate((62, 69, 74, 81)):
        fx(m.note('harp', q, 2.0), at('co3', .55 + .16 * n), .35)
    fx(m.whoosh(1.0, 500, 3000), at('co4', .4), .3)
    for n, q in enumerate((67, 71, 74, 79)):
        fx(m.note('harp', q, 1.8), at('co5', .4 + .2 * n), .30)
    for n in range(4):
        fx(m.ping(76 + 2 * n, .5), at('co6', .45 + .45 * n), .25)
    fx(m.whoosh(1.2, 300, 3400), at('co7', .1), .5)
    lampon('co7', .95, 84, .4)
    fx(m.rumble(2.2, 80), at('co8', .4), .6)
    # the hand
    for k in ('sw1', 'sw4', 'sw5'):
        fx(m.heart(), at(k, .1), .9)
    for n in range(14):
        fx(m.knock(320 + 40 * (n % 4)), at('sw2', 1.0 + .10 * n), .4, (n % 5 - 2) * .35)
    step('sw3', 4, .1, .36, .35)
    lampon('sw3', .6, 79, .25)
    for n in range(8):
        fx(m.tick(2100), at('sw4', .2 + .14 * n), .4, -.4)
    fx(m.boom(1.4, 46), at('sw5', .1), .6)
    click('sw6', 1.65, 1.3)
    buzz('sw6', 1.7, .5, .8)
    slam('sw6', 1.68, 1.)
    fx(m.groan(2.2, 88, 54), at('sw7', .3), .9)
    # responsibility
    fx(m.boom(1.6, 48), at('re1', .8), .5)
    fx(m.whoosh(.35, 200, 1800, False), at('re2', .1), .5)
    slam('re2', .45, 1.3, 32)
    fx(m.clank(150), at('re2', .46), .8)
    fx(m.clank(240), at('re3', .5), .6)
    fx(m.groan(1.6, 74, 60), at('re3', .5), .5)
    fx(m.clank(190), at('re3', 2.0), .5, -.5)
    for n, q in enumerate((72, 76, 79, 84)):
        fx(m.note('harp', q, 1.8), at('re4', .5 + .22 * n), .3)
    fx(m.whoosh(1.6, 300, 2600), at('br1', .2), .35)
    for n in range(5):
        fx(m.ping(82 + (n % 3) * 3, .4), at('br1', .4 + .5 * n), .16, (n % 3 - 1) * .5)
    click('br2', 1.05, .8, -.5)
    buzz('br2', 1.12, .3, .8)
    lampon('br3', .1, 76, .3, -.5)
    slam('br3', 1.2, .6, 46)
    for n in range(2):
        click('br4', .72 + 1.5 * n, .7, -.6)
        fx(m.ping(84, .8), at('br4', 1.6 + 1.5 * n), .5, .6)
    fx(m.ping(84, .8), at('br5', .5), .4, .3)
    fx(m.ping(79, 1.2), at('br5', 1.3), .4, .7)
    for n in range(6):
        fx(m.clank(520 + 60 * n), at('br6', 1.1 + .16 * n), .14, n * .2 - .5)
    slam('br7', 1.22, .9, 50)
    fx(m.rumble(2.0, 70), at('ch1', .3), .9)
    fx(m.crack(), at('ch1', .45), .35)
    click('ch2', 2.2, .8, .4)
    fx(m.whoosh(1.2, 300, 3800), at('ch3', .1), .5)
    slam('ch3', 1.3, .7)
    for k in ('ch4', 'ch5', 'ch6'):
        fx(m.whoosh(.5, 500, 3400), at(k, .6), .4)
        fx(m.knock(200), at(k, .95), .5)
    fx(m.note('harp', 81, 2.4), at('ch6', 1.2), .35)
    # the game show
    fx(m.tick(700), at('tv1', 2.0), 1.)
    fx(m.whoosh(.3, 5000, 300, False), at('tv1', 2.02), .4)
    for k, d in (('tv2', 3.2), ('tv4', 3.), ('tv6', 3.)):
        fx(m.crowd(d), at(k), .55)
    for n, q in enumerate((72, 76, 79, 84, 88)):
        fx(m.note('box', q, .8), at('tv2', .2 + .11 * n), .30)
    buzz('tv3', .1, .5, .9)
    buzz('tv3', 1.0, .35, .6)
    for n in range(12):
        fx(m.knock(300 + 50 * (n % 3)), at('tv4', .1 + .17 * n), .22, (n % 3 - 1) * .6)
    fx(m.boom(1.6, 44), at('tv5', .05), .6)
    lampon('tv5', 1.6, 81, .4)
    for n in range(20):
        fx(m.tick(900 + 50 * n), at('tv6', .5 + .045 * n), .35)
    slam('tv6', 1.45, .9)
    for n in range(10):
        click('tv7', .52 + .16 * n, .35, n / 5 - 1)
        fx(m.ping(67 + 2 * n, .3), at('tv7', .52 + .16 * n), .2, n / 5 - 1)
    for n in range(10):
        fx(m.knock(160 + 10 * n), at('tv8', .12 + .09 * n), .45, n / 5 - 1)
    slam('tv8', 1.1, .8)
    fx(m.clank(210), at('tv9', .3), .4)
    fx(m.groan(1.0, 90, 70), at('tv10', 1.5), .4)
    lampon('tv10', 2.2, 77, .3)
    # the box, the archive
    slam('fa1', 1.5, 1.2, 32)
    fx(m.crack(), at('fa1', 1.5), .8)
    fx(m.whoosh(1.2, 200, 4200), at('fa1', 1.5), .8)
    fx(m.boom(3.0, 30), at('fa2', .3), .6)
    lampon('fa3', .06, 74, .4, -.5)
    fx(m.tick(1500), at('fa3', .7), .6)
    buzz('fa3', 1.3, .9, .5)
    fx(m.whoosh(.7, 2600, 500, False), at('fa4', .1), .3, -.4)
    scream('fa4', .3, .5, .2)
    step('fa5', 9, .1, .38, .28)
    lampon('fa5', 1.25, 81, .3, .2)
    for n in range(12):
        fx(m.tick(1900), at('fa6', .4 + .1 * n), .35, -.5)
    fx(m.heart(), at('fa6', 1.2), .8)
    fx(m.groan(2.4, 60, 46), at('ar1', .3), .7)
    slam('ar1', 2.95, .6, 46)
    fx(m.rush(2.6, 1500, 5000), at('ar2', .1), .12)
    for n in range(9):
        fx(m.tick(1300), at('ar2', .2 + .3 * n), .2)
    fx(m.whoosh(.4, 1500, 6000), at('ar3', .4), .5)
    for n in range(24):
        fx(m.knock(230 + 12 * (n % 6)), at('ar3', 1.05 + .10 * n), .35, (n % 5 - 2) * .3)
    for n in range(4):
        lampon('ar4', .65 + .33 * n, 74 + (n % 2) * 3, .25, n * .4 - .6)
    step('ar5', 12, 1.4, .13, .25)
    lampon('ar5', 2.5, 84, .4, -.5)
    fx(m.clank(200), at('ar6', .1), .4)
    fx(m.whoosh(1.4, 200, 2200), at('ar6', .3), .35)
    for d in (.3, 1.9):
        fx(m.whoosh(.35, 300, 1800), at('ar7', d), .5)
        fx(m.clank(170), at('ar7', d + .3), .7)
    for n in range(21):
        fx(m.clank(150 + 9 * n), at('ar8', .06 + .045 * n), .28, (n % 7 - 3) * .25)
    fx(m.whoosh(1.2, 200, 4200), at('ar9', .1), .6)
    slam('ar9', .7, 1.)
    fx(m.bell(2.6, 523), at('ar9', .75), .3)
    # the door
    fx(m.rush(2.4, 200, 900), at('do1'), .15)
    for n in range(8):
        fx(m.tick(1200 + 60 * n), at('do2', .12 + .12 * n), .3, (n % 4 - 1.5) * .5)
    scream('do3', .1, 1.1, .5)
    slam('do3', 1.22, .7, 52)
    fx(m.whoosh(1.4, 2600, 200, False), at('do4', .1), .6)
    fx(m.groan(.7, 120, 90), at('do4', 1.2), .5)
    fx(m.bell(2.4, 659), at('do4', 1.4), .4)
    fx(moan(.3, 98), at('do5', .1), .3, .5)
    fx(moan(.4, 117), at('do5', .6), .3, .5)
    fx(m.boom(3.0, 32), at('do6'), 1.2)
    fx(m.bell(3.0, 523), at('do6', .02), .5)
    fx(m.heart(), at('do7', .1), .8)
    fx(m.whoosh(1.0, 300, 2600), at('do8', .05), .4)
    fx(m.bell(2.2, 784), at('do8', .3), .3)
    step('do9', 5, .1, .32, .4)
    fx(m.clank(120), at('do9', 1.3), .5, -.4)
    step('do10', 12, .3, .2, .3)
    fx(m.boom(1.8, 40), at('do10', 1.0), .6)
    fx(m.bell(2.4, 659), at('do11', .7), .3, -.4)
    # the order
    fx(m.rumble(2.6, 90), at('or1'), .8)
    fx(m.groan(.5, 160, 130), at('or2', 2.2), .8)
    for d in (.85, 3.2):
        slam('or3', d, .6, 50)
    fx(m.rumble(2.0, 70), at('or4', .1), 1.)
    for d in (.22, .54, .84):
        slam('or5', d, 1.3, 32)
        fx(m.clank(100), at('or5', d), .8)
    fx(m.groan(1.0, 96, 128), at('or6', .35), .8)
    fx(m.bell(2.4, 587), at('or6', .9), .35)
    step('or7', 7, .2, .42, .3)
    fx(m.rush(3.0, 600, 2800), at('or7'), .10)
    for n in range(6):
        fx(m.whoosh(.25, 1600, 6000), at('ru1', .1 + .14 * n), .25)
    for n in range(24):
        fx(m.tick(800 + 30 * n), at('ru2', 1.42 + .05 * n), .3, (n % 7 - 3) * .25)
    for n in range(3):
        fx(m.knock(180), at('ru3', .45 + .72 * n), .6, n * .4 - .6)
        fx(m.ping(76 - 3 * n, .5), at('ru3', .47 + .72 * n), .25)
    for n in range(3):
        fx(m.rush(.5, 400, 1600), at('ru4', .05 + .16 * n), .3, n * .3 - .4)
    slam('ru5', .02, 1.5, 30)
    for n in range(3):
        fx(m.knock(260), at('ru6', .08 + .7 * n), .8, n * .5 - .5)
    fx(m.whoosh(.7, 300, 2600), at('ru7', .1), .3)
    fx(m.whoosh(.8, 900, 5200), at('ru8', .25), .6)
    slam('ru8', .85, .8)
    for n in range(9):
        fx(m.bell(.3, 1250 if n % 2 else 1480), at('ru9', .05 + .11 * n), .35, .4)
    for n, q in enumerate((79, 76, 72, 67)):
        fx(m.note('box', q, 1.6), at('ru10', .15 + .34 * n), .35)
    for n in range(7):
        fx(m.clank(420 + 30 * n), at('ru11', 1.95 + .06 * n), .22, n * .3 - .9)
    fx(m.note('harp', 76, 2.0), at('ru12', .3), .3)
    # the phone, the table
    for n in range(2):
        for j in range(8):
            fx(m.bell(.35, 1175 if j % 2 else 1397), at('nu1', .05 + 1.3 * n + .09 * j), .32, .3)
    fx(m.clank(360), at('nu2', .05), .4)
    for n in range(7):
        fx(moan(.14, 150 + 22 * (n % 3)), at('nu2', .3 + .26 * n), .2, -.5)
    fx(m.knock(300), at('nu3', .15), .5, -.4)
    slam('nu3', .55, .8)
    step('nu4', 12, .5, .18, .25)
    fx(m.boom(1.6, 44), at('nu4', .5), .6)
    slam('nu5', .12, .5, 60)
    slam('nu5', 1.92, .8, 50)
    for n in range(12):
        fx(m.tick(1500), at('nu6', .1 + .1 * n), .3, -.5)
    lampon('nu7', 1.45, 79, .3, .3)
    for n in range(18):
        fx(m.knock(240 + 8 * n), at('nu8', .06 + .03 * n), .25, (n % 6 - 2.5) * .3)
    lampon('nu8', .7, 86, .4)
    for n, q in enumerate((67, 71, 74)):
        fx(m.note('harp', q, 2.2), at('nu9', 1.3 + .22 * n), .35)
    fx(m.boom(1.8, 42), at('tw1', .1), .5)
    fx(m.knock(150), at('tw2', 1.5), .4)
    fx(m.groan(.45, 170, 140), at('tw3', .1), .7, -.4)
    fx(m.groan(.45, 160, 130), at('tw3', 1.3), .7, -.1)
    for n in range(18):
        fx(m.groan(.25, 190 - 4 * n, 150), at('tw4', .3 + .075 * n), .35, (n % 5 - 2) * .35)
    slam('tw4', 1.6, .6)
    fx(m.whoosh(.6, 400, 2800), at('tw5', 1.2), .35)
    fx(m.whoosh(.6, 400, 2800), at('tw5', 1.7), .35)
    fx(m.bell(2.6, 587), at('tw6', 1.3), .4)
    # the plane
    fx(m.rush(at('air6', .5) - at('air2'), 90, 700), at('air2'), .20)
    fx(m.tick(1900), at('air3', .9), .5, .4)
    for n in range(3):
        fx(m.ping(83, .4), at('air4', .5 + .9 * n), .35, -.3)
    fx(m.whoosh(1.4, 1800, 400, False), at('air5', .05), .35)
    fx(m.whoosh(1.6, 900, 80, False), at('air6', .2), .8)
    fx(m.boom(3.4, 28), at('air6', 1.0), .5)
    for n in range(3):
        fx(m.ping(72 - 4 * n, .7), at('air7', .3 + .5 * n), .30 / (1 + n), .2 * n)
    lampon('air8', 1.1, 81, .4)
    for n in range(3):
        lampon('air9', 1.5 + .22 * n, 74 + 4 * n, .35, n * .5 - .5)
    third = (m.q[N('air10')][1] - m.q[N('air10')][0]) / 3
    for n in range(3):
        fx(m.boom(1.2, 46 + 6 * n), at('air10', .15 + third * n), .7, n * .5 - .5)
        lampon('air10', .16 + third * n, 74 + 4 * n, .4, n * .5 - .5)
    for n in range(12):
        fx(m.tick(1700), at('air11', 1.3 + .065 * n), .35)
    # at work, and the end
    for n in range(16):
        fx(m.tick(2300), at('you1', .1 + .13 * n + .03 * (n % 3)), .16, (n % 4 - 1.5) * .5)
    fx(m.whoosh(1.0, 300, 2400), at('you2', .1), .4, -.5)
    for n, k in enumerate(('you3', 'you4', 'you5', 'you6')):
        fx(m.boom(1.2, 52 - 4 * n), at(k), .6)
    fx(m.knock(130), at('you3', .5), .6)
    fx(m.tick(3000), at('you4', .74), .9)
    for n in range(11):
        fx(m.tick(1000 + 70 * n), at('you6', .38 + .07 * n), .4, (n % 4 - 1.5) * .5)
    fx(m.groan(.9, 90, 60), at('you7', 1.25), .8)
    slam('you7', 1.7, .6, 40)
    fx(m.bell(2.6, 659), at('you8', .7), .4)
    fx(m.whoosh(.7, 1800, 6500), at('you9', .7), .5)
    slam('you9', 1.4, .5, 60)
    lampon('you10', 1.35, 76, .3)
    lampon('you11', 1.3, 76, .3, -.4)
    lampon('you11', 2.0, 83, .35, .4)
    fx(m.crowd(3.0), at('end1'), .18)
    step('end1', 3, .2, .5, .3)
    fx(m.boom(2.4, 34), at('end2', .35), .6)
    fx(m.rush(2.4, 200, 800), at('end3'), .12)
    for n in range(4):
        fx(m.tick(1100), at('end4', .4 + .22 * n), .4)
    fx(m.boom(2.0, 38), at('end5', .4), .6)
    fx(m.heart(), at('end6', .2), .9)
    fx(m.heart(), at('end6', 1.5), .7)
    fx(m.bell(3.2, 523), at('end6', 3.0), .4)
