"""The fake stock exchange of Denver, 1921. The room is a theater, and we walk behind the scenery. Units are feet."""
import functools
import math

import numpy as np

from films import bunco_theater as T
from studio.cut import C, GOLD, GREEN, H, RED, SKY, W, WHITE, Art, Script, cl, eo, mix, sg, shot_of, ss
from studio.mind import curve, mix_hex

ID = 'fake-stock-exchange-denver'
TOPIC = 'The fake stock exchange of Denver'
KIND = 'case file'
OBJECT = 'a stock exchange built like a theater'
TITLE = 'Everyone in This Stock Exchange Was an Actor, Except the Victim'
ABOUT = ('Denver, 1921. A tourist walks into a stock exchange. The prices are invented, the customers are extras, and the wire of the telephone ends in a drawer. He sails home to England for his savings, and brings them back. '
         'We walk behind the scenery: the wallet, the first win, the ocean, the staged fight. Then a district attorney stages a better play, and the same theater shows up on your phone. '
         'The ropes and curtains are a picture. The tricks, the people and the numbers are documented. General information, not financial advice.')
TAGS = ['Con Artists', 'Scams', 'Psychology', 'True Crime History', 'Denver', 'Investment Fraud', 'Manipulation', 'Crypto Scams', 'Documentary']
SOURCES = [
    ('The rooms, the roles, the hat signal, the oilcloth board, the wallet, the wrong slip, the fight and the telegrams, as a bookmaker of the gang described them', 'https://blongerbros.com/gang/rag.asp'),
    ('The Englishman Gray: fishing contest, 20 and 40 dollars, 75,000 dollars, the trip home for 25,000 dollars, months of waiting in London', 'https://www.blongerbros.com/news/Million_Bunco.asp'),
    ('A phone line that ended in the desk drawer, invented prices, two years for an Oklahoma farmer, the vacation, Mulligan, 24 August 1922', 'https://www.blongerbros.com/news/Sucker_Center.asp'),
    ('Twelve bundles labeled 135,000 dollars with about 1,500 dollars inside; State Rangers at 7 a.m.', 'https://www.blongerbros.com/news/Lou_Arrest.asp'),
    ('Thirty donors, the stocking salesman, the chandelier, the church chairs and the Bible verse, the jury', 'https://www.westword.com/news/phil-van-cise-scourge-of-denvers-underworld-5097432'),
    ('25 years in Denver, 33 arrests, the bribed jurors, 20 convictions', 'https://en.wikipedia.org/wiki/Lou_Blonger'),
    ('The private line to the police chief and the 25,000 dollar offer, from Van Cise, Fighting the Underworld, 1936', 'https://www.blongerbros.com/excerpts/fighting.asp'),
    ('Held in the church because of a possible tip-off', 'https://en.wikipedia.org/wiki/Philip_S._Van_Cise'),
    ('Norfleet, the wallet, the refused 100 dollars, 800 dollars, 45,000 dollars, 30,000 miles', 'https://texasstandard.org/stories/norfleet-the-texas-rancher-who-kept-on-coming/'),
    ('Norfleet as Mulligan in Denver', 'https://fwtx.com/culture/people/sweet-revenge-j-frank-norfleet/'),
    ('The convincer and the other steps of a big con', 'https://crimereads.com/the-evolution-and-art-of-the-big-con/'),
    ('Staring crowds, New York, 1969: 42 and 86 percent looked up', 'https://persuasion-and-influence.blogspot.com/2014/02/is-it-bird-is-it-plane-no-its-social.html'),
    ('The same test in Oxford: weaker, but larger groups still turned more heads (Gallup and others, 2012)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC3358867'),
    ('The mugs: owners about 7 dollars, buyers under 3 (Kahneman, Knetsch and Thaler, 1990)', 'https://web.mit.edu/curhan/www/docs/Articles/15341_Readings/Behavioral_Decision_Theory/Kahneman_et_al_1990_Experimental_tests.pdf'),
    ('Critics doubted the mug gap, a later test found it again (2015)', 'https://ideas.repec.org/a/eee/eecrev/v78y2015icp120-128.html'),
    ('Erving Goffman, On Cooling the Mark Out, 1952', 'https://gwern.net/doc/crime/1952-goffman.pdf'),
    ('Fraud victims answered 58 percent of a money quiz correctly, others 41 percent (2006)', 'https://www.finrafoundation.org/sites/finrafoundation/files/investor-fraud-study.pdf'),
    ('2025: 7.2 billion dollars lost to fake crypto investments, 3,780 people warned, 78 percent of them unaware', 'https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf'),
    ('Small withdrawals work at first, then fees and taxes; never pay to get your money back; check the registration', 'https://www.cftc.gov/LearnAndProtect/AdvisoriesAndArticles/CustomerAdvisory_RomanceScam.html'),
    ('Hundreds of thousands may be forced to run online scams (UN, 2023)', 'https://news.un.org/en/story/2023/08/1140187'),
]
N = Script([
    ('open1', 'Everyone in this room|is an *actor.* Except *you.*', None, .35),
    ('open2', 'The cashier. The clerks.|The man cheering at the *board.*', None, .25),
    ('open3', 'The phone on that desk?|Its wire ends inside the *drawer.*', None, .35),
    ('open4', 'And when you are gone,|the whole room *folds up.*', None, .35),
    ('open5', 'It looks like a stock exchange.|Denver, *1921.*', 'It looks like a stock exchange. Denver, nineteen twenty-one.', .30),
    ('open6', "It's a *theater.* Built to rob|one person at a time.", None, .35),
    ('open7', 'So how do you fool a man so well|that he crosses an *ocean,*', None, .08),
    ('open8', 'gets his savings,|and *brings them back* to you?', None, .40),
    ('open9', 'To see that,|we have to go *backstage.*', None, .60),

    ('gray1', 'His name was *Gray.* He came from England,|and he made *tents.*', None, .30),
    ('gray2', 'He was visiting Denver,|watching a *fishing* contest.', None, .30),
    ('gray3', 'A friendly stranger|starts to *talk.*', None, .30),
    ('gray4', 'Where are you from?|And what do you *do* there?', None, .30),
    ('gray5', "It sounds like small talk.|It's an *inspection.*", None, .35),
    ('gray6', 'In this business,|the stranger is called the *steerer.*', None, .30),
    ('gray7', "He won't ask you|for a single *cent.*", None, .25),
    ('gray8', 'His job is to walk *beside* you.|One more customer, just like you.', None, .40),
    ('hat1', 'Now watch his *hat.*', None, .30),
    ('hat2', 'On one corner, he lifts it.|To *nobody.*', None, .35),
    ('hat3', 'But up there, behind a window,|somebody was *waiting* for that.', None, .30),
    ('hat4', 'And the next actor|comes down the *stairs.*', None, .60),

    ('wal1', 'Then comes the *wallet.*|Just lying there, on the ground.', None, .30),
    ('wal2', 'Inside is a newspaper story.|About a man who just won a *fortune.*', None, .30),
    ('wal3', 'And look, there he *is.*|So you give it back.', None, .35),
    ('wal4', 'A Texas rancher named *Norfleet*|did exactly that.', None, .30),
    ('wal5', 'The owner offered him a reward.|A *hundred dollars.* Norfleet refused.', None, .30),
    ('wal6', 'So the man "invested" it for him.|And came back with *eight hundred.*', 'So the man invested it for him. And came back with eight hundred.', .40),
    ('wal7', 'Now look at what just *happened.*', None, .30),
    ('wal8', "This trap didn't open|with *greed.*", None, .30),
    ('wal9', 'It opened|with his *honesty.*', None, .40),
    ('wal10', 'He did something good.|And now a rich man *owes* him one.', None, .30),
    ('wal11', "It doesn't feel like a deal.|It feels like *friendship.*", None, .60),

    ('set1', 'And then|they take you *upstairs.*', None, .35),
    ('set2', 'A wall full of prices. Phones.|Men with money in their *hands.*', None, .35),
    ('set3', 'Now pull off|the *scenery.*', None, .40),
    ('set4', 'The big board is only cloth.|It *rolls up.*', None, .30),
    ('set5', 'The prices?|The cashier *made them up.*', None, .30),
    ('set6', 'The happy customers|are *extras.*', None, .30),
    ('set7', 'And all that money|in his *cage?*', None, .30),
    ('set8', 'In one arrest, they found twelve bundles.|The labels said *$135,000.*', 'In one arrest, they found twelve bundles. The labels said one hundred thirty-five thousand dollars.', .30),
    ('set9', 'Inside was about|*fifteen hundred.*', None, .35),
    ('set10', 'A hundred on top. A hundred below.|And *ones* in between.', None, .60),

    ('cr1', 'But why would anyone|pay for *extras?*', None, .30),
    ('cr2', 'New York, 1969. Psychologists|send *actors* onto a sidewalk.', 'New York, nineteen sixty-nine. Psychologists send actors onto a sidewalk.', .30),
    ('cr3', 'One of them stops,|and stares up at a *window.*', None, .30),
    ('cr4', '*Forty-two percent* of the people|walking by looked up, too.', None, .35),
    ('cr5', 'Then they sent *fifteen.*|Now it was eighty-six percent.', None, .35),
    ('cr6', 'In *Oxford,* scientists tried it again.|The pull was weaker there.', None, .30),
    ('cr7', 'But the more actors stared,|the more *heads* turned.', None, .35),
    ('cr8', 'One man with a story|is a *salesman.*', None, .30),
    ('cr9', 'A whole room living in it|is *reality.*', None, .60),

    ('win1', 'Gray starts small.|*Twenty dollars* in.', None, .30),
    ('win2', '*Forty* out.|Real bills, in his hand.', None, .30),
    ('win3', 'Con men had a name for this.|The *convincer.*', None, .35),
    ('win4', 'Then comes the big trade.|The profit: *$75,000.*', 'Then comes the big trade. The profit: seventy-five thousand dollars.', .35),
    ('win5', "It's right there,|*on the counter.*", None, .35),
    ('win6', 'And then,|a tiny *problem.*', None, .35),
    ('win7', 'He had been buying on *credit.*|Rules are rules.', None, .30),
    ('win8', 'Before he can take it, he has to prove|that he *could* have paid.', None, .30),
    ('win9', '*Twenty-five thousand dollars.*|In cash.', None, .40),
    ('win10', 'Listen to what|they *never* said.', None, .30),
    ('win11', 'Not: *give* us your money.', 'Not, give us your money.', .30),
    ('win12', 'Only: *show* us|that you have it.', 'Only, show us that you have it.', .60),

    ('sea1', 'And then they do something *strange.*|They let him *go.*', None, .35),
    ('sea2', 'Home. To *England.*|On a ship.', None, .30),
    ('sea3', 'Day after day,|with *nobody* beside him.', None, .30),
    ('sea4', 'He could ask a friend.|He could ask a *bank.*', None, .30),
    ('sea5', 'Why would they *risk* that?', None, .40),
    ('mug1', 'In one experiment, students|were given a coffee *mug.*', None, .30),
    ('mug2', 'What would you sell it for?|About *seven dollars.*', None, .30),
    ('mug3', 'Others had no mug. What would you pay?|*Less than three.*', None, .35),
    ('mug4', 'The same mug.|But it was already *theirs.*', None, .35),
    ('mug5', 'Experts still argue about why.|But the gap keeps *coming back.*', None, .40),
    ('sea6', "That's why the gang could wait.|Gray wasn't *risking* his savings.", None, .30),
    ('sea7', 'In his head, he was going to pick up|*his* seventy-five thousand.', None, .35),
    ('sea8', 'So he packed the money.|And he sailed *back.*', None, .60),

    ('mis1', 'What happens next was explained|by one of their own *cashiers.*', None, .30),
    ('mis2', 'Your cash goes in.|One last *trade.*', None, .30),
    ('mis3', 'Everybody agrees: *sell.*', None, .30),
    ('mis4', 'But on the slip of paper,|it says *buy.*', None, .40),
    ('mis5', 'And the price *falls.*', None, .40),
    ('mis6', 'All of it is gone.|Yours, *and* theirs.', None, .30),
    ('mis7', 'Your two friends start to *fight.*|The cashier threatens to call the police.', None, .30),
    ('mis8', 'So you *run.*|All three of you.', None, .40),
    ('mis9', 'And now look|who you are *angry* at.', None, .30),
    ('mis10', 'Not the room.|Not the *board.*', None, .30),
    ('mis11', 'A friend|who made a *mistake.*', None, .35),
    ('mis12', 'You were just robbed.|And you feel *sorry* for the robber.', None, .60),

    ('cool1', 'Then come the *telegrams.*', None, .30),
    ('cool2', 'Wait in San Francisco.|No, *Chicago.* No, New York.', None, .30),
    ('cool3', 'Gray waited in London.|For *months.*', None, .30),
    ('cool4', 'A farmer from Oklahoma needed *two years*|to learn that the place was fake.', None, .40),
    ('cool5', 'In 1952, a famous sociologist|wrote about this last *scene.*', 'In nineteen fifty-two, a famous sociologist wrote about this last scene.', .30),
    ('cool6', "It's called|*cooling the mark out.*", None, .35),
    ('cool7', 'Keep him calm. Keep him waiting.|Let his anger go *cold.*', None, .30),
    ('cool8', 'And the best ice of all|is his own *pride.*', None, .35),
    ('cool9', 'He thought he was the *clever* one.|To report it, he has to give that up.', None, .35),
    ('cool10', 'So, many of them|said *nothing.*', None, .40),
    ('lit1', "And no.|They weren't *stupid.*", None, .30),
    ('lit2', 'In 2006, victims of investment fraud|took a *quiz* about money.', 'In two thousand six, victims of investment fraud took a quiz about money.', .30),
    ('lit3', 'They got *fifty-eight percent* right.|Other people got forty-one.', None, .35),
    ('lit4', 'You can know everything about money,|and nothing about *theater.*', None, .60),

    ('fix1', 'But surely somebody|called the *police?*', None, .30),
    ('fix2', "They did.|So let's cut one floor *deeper.*", None, .40),
    ('fix3', 'Down here is a private *phone line.*|And this one is real.', None, .30),
    ('fix4', "It ran from the boss's office|to the *chief of police.*", None, .35),
    ('fix5', 'The boss was Lou *Blonger.*|They called him the Fixer.', None, .30),
    ('fix6', 'For more than twenty-five years,|he had one *rule.*', None, .30),
    ('fix7', 'Never rob anybody|who *lives* here.', None, .35),
    ('fix8', 'Only visitors.|Because visitors have to go *home.*', None, .40),
    ('fix9', 'In 1920, he offered *$25,000*|to a man running for district attorney.', 'In nineteen twenty, he offered twenty-five thousand dollars to a man running for district attorney.', .30),
    ('fix10', 'The man said *no.*|And then he won.', None, .60),

    ('van1', 'Philip *Van Cise.*|He knew he could not trust the police.', None, .30),
    ('van2', 'So he did something clever.|He staged his *own* play.', None, .40),
    ('van3', 'About thirty rich neighbors|paid for it, in *secret.*', None, .30),
    ('van4', 'His first actor|sold *stockings.*', None, .30),
    ('van5', 'At least, that was the *role.*|He rented a window across from the boss.', None, .30),
    ('van6', "One night, they hid a microphone|in the boss's *chandelier.*", None, .35),
    ('van7', 'Then Van Cise played *his* part.|He announced a vacation.', None, .30),
    ('van8', 'A whole month,|in the *mountains.*', None, .30),
    ('van9', 'The gang relaxed.|And *opened* the theater.', None, .35),
    ('van10', 'That summer, a rich Texan|checked in. A Mister *Mulligan.*', None, .30),
    ('van11', 'Friendly. Alone. *Perfect.*|A steerer picked him up.', None, .35),
    ('van12', 'But Mulligan|was *Norfleet.*', None, .35),
    ('van13', 'The rancher with the wallet.|Con men had taken *$45,000* from him.', 'The rancher with the wallet. Con men had taken forty-five thousand dollars from him.', .30),
    ('van14', 'He had hunted them since.|For *thirty thousand* miles.', None, .35),
    ('van15', 'And this time,|the victim was the *actor.*', None, .60),

    ('raid1', 'August 24, 1922.|*Seven* in the morning.', 'August twenty-fourth, nineteen twenty-two. Seven in the morning.', .30),
    ('raid2', 'State rangers and volunteers.|Not *one* Denver policeman.', None, .30),
    ('raid3', 'They collect the gang,|man by man. *Quietly.*', None, .30),
    ('raid4', 'But if you take them to jail,|somebody *warns* the rest.', None, .30),
    ('raid5', 'So he hides them in the last place|anybody would *look.*', None, .35),
    ('raid6', 'The basement|of his *church.*', None, .35),
    ('raid7', 'Thirty-three con men.|On tiny *Sunday school* chairs.', None, .35),
    ('raid8', 'And on the wall above them:|"The way of the transgressor is *hard.*"', 'And on the wall above them: the way of the transgressor is hard.', .60),

    ('tri1', 'And even then,|it almost *failed.*', None, .30),
    ('tri2', 'In court, their own cashier|explained the whole *machine.*', None, .30),
    ('tri3', 'So the gang|went shopping for the *jury.*', None, .30),
    ('tri4', 'One juror, a mechanic, was offered|*five hundred dollars.* He reported it.', None, .35),
    ('tri5', 'Then, four days behind a closed door.|Nine say guilty. *Three* say no.', None, .35),
    ('tri6', 'So the mechanic tells those three|what he did with *his* money.', None, .40),
    ('tri7', 'And the vote|*changes.*', None, .35),
    ('tri8', 'Twenty men.|*All* of them guilty.', None, .60),

    ('now1', 'So the theater *closed.*', None, .45),
    ('now2', 'No.|It got *smaller.*', None, .35),
    ('now3', 'Small enough|for your *pocket.*', None, .35),
    ('now4', 'The friendly stranger|is now a *text message.*', None, .30),
    ('now5', 'The board is an *app.*|And the prices are still made up.', None, .30),
    ('now6', 'You can even take some money out.|*Once.* That is the convincer.', None, .35),
    ('now7', 'And the tiny problem at the end?|A *tax.* A fee. Before you get the rest.', None, .35),
    ('now8', 'In 2025, people told the FBI they lost|over *seven billion dollars* this way.', 'In twenty twenty-five, people told the F B I they lost over seven billion dollars this way.', .30),
    ('now9', 'The FBI warned thousands of them|while it was still *happening.*', 'The F B I warned thousands of them while it was still happening.', .30),
    ('now10', '*Seventy-eight percent*|had no idea.', None, .35),
    ('now11', 'They were sitting in the theater,|and they thought it was a *market.*', None, .40),
    ('now12', 'And the actors?|This is the *darkest* part.', None, .35),
    ('now13', 'The UN says hundreds of thousands|may be *forced* to play them.', 'The U N says hundreds of thousands may be forced to play them.', .35),
    ('now14', 'Behind the friendly stranger,|there may be a *prisoner.*', None, .60),

    ('out1', 'So how do you find|the edge of a *stage?*', None, .35),
    ('out2', "Don't test the *board.*|They own the board.", None, .30),
    ('out3', "Don't test the first *win.*|They gave it to you.", None, .30),
    ('out4', 'Test the things|they *don\'t* own.', None, .40),
    ('out5', 'One.|Who brought you *here?*', None, .25),
    ('out6', 'Did you find this place?|Or did a new friend *walk* you in?', None, .35),
    ('out7', 'Two. Leave the *room.*|Look up the license yourself.', None, .25),
    ('out8', 'Never through|*their* link.', None, .35),
    ('out9', 'Three. If you have to *pay*|to get your own money...', None, .25),
    ('out10', "there is no money.|There's only a wire, in a *drawer.*", None, .40),
    ('out11', 'And tell *one* person|who is not in the play.', None, .30),
    ('out12', "That's why they like to say:|keep it *between us.*", None, .60),

    ('end1', 'Nobody pushed Gray|back into that *room.*', None, .30),
    ('end2', 'He crossed an ocean|to *sit down* in it.', None, .35),
    ('end3', 'Because the best thing they built|was never the *room.*', None, .30),
    ('end4', 'It was his *part.*', None, .35),
    ('end5', 'The lucky one. The clever one.|The one they *trust.*', None, .35),
    ('end6', 'So when everyone around you|seems to know their *lines...*', None, .30),
    ('end7', 'look for the only person|without a *script.*', None, .45),
    ('end8', 'It will be *you.*', None, .60),
])
LINES = N.lines
CHAPTERS = {N(k): v for k, v in dict(open1='Everyone is acting', gray1='The friendly stranger', wal1='The wallet: a trap that opens with honesty', set1='Behind the scenery', cr1='Why they paid for a crowd',
                                     win1='The first win', sea1='They let him go', mis1='The mistake', cool1='Cooling the mark out', fix1='Under the floor', van1='A better play', raid1='The raid and the church',
                                     tri1='Four days, three votes', now1='The theater in your pocket', out1='How to find the edge of the stage', end1='Your part').items()}
ENDING = 3.2


# --- pieces used all over the film ------------------------------------------------------
def exchange(f, cam, roll=1., apart=0., light=1., crew=(0, 1, 2, 3), cheer=1., cage=True, fall=0., lamps=True, jump=1.):
    f.view(*cam)
    T.room(f, roll, apart, light, fall, jump)
    with f.world() as p:
        if cage:
            T.cage(p)
        T.crew(f, p, crew, cheer)
        if lamps:
            for x in (-8.2, 0, 7.4):
                T.lamp(p, x, 12, 1.5, on=light, swing=2.5 * math.sin(f.t * 1.3 + x))


def backdrop(f, stops, glow=None):
    """A soft backdrop for close-ups: stops are (height in feet, colour), glow is (x, y, radius, colour, strength)."""
    f.sky(stops)
    if glow:
        with f.world() as p:
            p.lamp(glow[0], glow[1], glow[2], glow[3], glow[4])


def dust(f, n=26, seed=4, tone=(1, .86, .55), a=.35):
    """Motes of dust in the light, in screen space."""
    r = np.random.default_rng(seed)
    for u, v, w, q in r.random((n, 4)):
        x = (u * W + 40 * math.sin(f.t * .3 + 9 * q)) % W
        y = (v * H - f.t * (8 + 18 * w)) % H
        f.s.dot(x, y, 1.5 + 2.6 * q, tone, a * (.3 + .7 * abs(math.sin(f.t * .8 + 20 * w))))


def globe(f, lon0, lat0, r, x=W / 2, y=560, turn=0.):
    """Our planet, and a function that finds a place on it: (longitude, latitude, height) to screen, plus visibility."""
    f.s.world('earth', x, y, r, f.t, lon=(lon0 + 180) / 360, lat=math.radians(lat0), light=(-.35, .45, .8), spin=f.t * .002)
    a0, b0 = math.radians(lon0), math.radians(lat0)

    def at(lon, lat, up=0.):
        a, b = math.radians(lon) - a0, math.radians(lat)
        X, Y2, Z2 = math.cos(b) * math.sin(a), math.sin(b), math.cos(b) * math.cos(a)
        Y, Z = Y2 * math.cos(b0) - Z2 * math.sin(b0), Y2 * math.sin(b0) + Z2 * math.cos(b0)
        k = r * (1 + up)
        return x + X * k, y - Y * k, Z
    return at


DENVER, LONDON = (-105., 39.7), (-0.1, 51.5)


def route(f, at, a, b, k, colour=GOLD, w=9, back=False):
    """A high arc from place to place; returns where its tip is."""
    pts = []
    for u in np.linspace(0, 1, 60):
        lon, lat = mix(a[0], b[0], u), mix(a[1], b[1], u) + 13 * math.sin(math.pi * u)
        sx, sy, _ = at(lon, lat, .10 * math.sin(math.pi * u))
        pts.append((sx, sy))
    n = max(1, int(59 * cl(k)))
    c = f.s.c
    for extra, tone, al in ((9, (0, 0, 0), .5), (0, col3(colour), 1)):
        c.new_path()
        for q in pts[:n + 1]:
            c.line_to(*q)
        c.set_line_cap(C.LINE_CAP_ROUND)
        c.set_source_rgba(*tone, al)
        c.set_line_width(w + extra)
        c.stroke()
    return pts[n]


def col3(c):
    from studio.cut import col
    return col(c)[:3]


def pin(f, x, y, text, colour=WHITE, k=1., size=50, dy=-44):
    if k <= 0:
        return
    f.s.dot(x, y, 15 * k, (0, 0, 0), .6)
    f.s.dot(x, y, 10 * k, col3(colour))
    f.s.ring(x, y, 12 + 26 * ((f.t * .9) % 1), col3(colour), 1 - (f.t * .9) % 1, 4)
    if not f.clean:
        f.s.text(text, x, y + dy, size, col3(colour), cl(k))


def stamp(f, text, x, y, size, colour, k, turn=-8, room=1.):
    """A rubber stamp that lands on the picture; x, y in feet, size in pixels."""
    if k <= 0 or f.clean:
        return
    sx, sy = f.px(x, y)
    c, s = f.s.c, f.s
    u = 1 + .9 * (1 - eo(k))
    c.save()
    c.translate(sx, sy)
    c.rotate(math.radians(turn))
    c.scale(u, u)
    w = s.width(text, size)
    s.pill(-w / 2 - 34, -size * .86, w + 68, size * 1.36, (.05, .01, .03), .62 * cl(k * 2), 14)
    c.new_path()
    c.rectangle(-w / 2 - 22, -size * .74, w + 44, size * 1.12)
    c.set_source_rgba(*col3(colour), cl(k * 2))
    c.set_line_width(7)
    c.stroke()
    s.text(text, 0, size * .25, size, col3(colour), cl(k * 2), outline=0, shadow=False)
    c.restore()


# --- opening ----------------------------------------------------------------------------
def desk_phone(f, wire=1.):
    """Close-up: the desk is cut open, and the wire of the telephone ends in the drawer. One unit is about a hand."""
    backdrop(f, [(-9, '#120708'), (0, '#26735c'), (9, '#123a30')], (-1, 5, 10, (1, .82, .48), .5))
    with f.world() as p:
        for x in np.arange(-13, 14, 1.1):
            p.line([(x, -1), (x, 10)], '#174a3d', .10, .7)
        p.box(-14, -9, 14, -1.0, '#3a1c10')
        p.box(-9.5, -1.2, 9.5, 0, p.shade(0, 0, 0, -1.2, [(0, '#c07a48'), (1, '#6a3820')]), edge='#2a130a', ew=.08)   # the top, cut
        p.box(-9.2, -9, 9.2, -1.2, '#54290f', edge='#2a130a', ew=.08)
        for y in (-5.6, -9.2):                                             # drawers behind the open one
            p.box(-8.6, y, 8.6, y + 3.1, '#6a3820', edge='#2a130a', ew=.07)
            p.disc(0, y + 1.5, .3, T.BRASS)
        p.box(-7.6, -5.2, 7.6, -1.5, '#120a08', edge='#d8b070', ew=.22)      # the open drawer: its front is cut away
        p.lamp(2.4, -3.6, 5.5, (1, .78, .4), .55)
        p.box(-7.4, -5.1, 7.4, -4.75, '#a8703c')
        for k, (x, w_) in enumerate(((-5.8, 1.9), (-4.9, 1.4))):           # old paper in the drawer
            p.box(x, -4.75 + .16 * k, x + w_, -4.6 + .16 * k, T.PAPER)
        T.phone(p, -3.4, 0, 3.7)
        sway = .14 * math.sin(f.t * 1.7)
        path = [(-2.5, .35), (-.6, .25), (.9, .16), (1.7, -.9), (1.9, -2.0), (2.6 + sway, -2.9), (2.3 + sway * 2, -3.7)]
        path = path[:max(2, int(round(mix(2, len(path), wire))))]
        p.line(curve(path, 10, False), '#0c0707', .42)
        p.line(curve(path, 10, False), '#8a5a3a', .26)
        if wire > .95:
            x, y = path[-1]
            for d in (-.34, -.1, .16, .4):                                  # bare copper
                p.line([(x, y), (x + d, y - .62 - .1 * math.sin(d * 9))], '#ffb060', .08)
            p.lamp(x, y - .5, 1.6, (1, .5, .25), .55 + .25 * math.sin(f.t * 9))
    f.bloom(.6, 170)


@functools.lru_cache(None)
def facade():
    """The exchange from the street: a decent stone house with a brass sign."""
    def paint(p):
        p.box(-24, 0, 24, 40, p.shade(0, 40, 0, 0, [(0, '#8a5a44'), (1, '#6a3f34')]))
        for j, y in enumerate(np.arange(12, 40, .7)):
            p.line([(-24, y), (24, y)], '#5a332a', .07, .7)
        p.box(-24, 0, 24, 12.5, p.shade(0, 12, 0, 0, [(0, '#d8c4a0'), (1, '#a88f6c')]))
        for y in (3, 6, 9):
            p.line([(-24, y), (24, y)], '#8a7454', .10)
        for x in (-19.5, -11.5, 11.5, 19.5):
            p.box(x - 2.6, 2.2, x + 2.6, 10, '#3a2a22', edge='#f0dfba', ew=.3)
            p.box(x - 2.2, 2.6, x + 2.2, 9.6, p.shade(0, 9.6, 0, 2.6, [(0, '#6a8a94'), (1, '#d8a868')]))
            p.line([(x, 2.6), (x, 9.6)], '#f0dfba', .18)
        for y in (15.5, 25.5):
            for x in (-19.5, -11.7, -3.9, 3.9, 11.7, 19.5):
                p.box(x - 2.0, y, x + 2.0, y + 7, '#3a2420', edge='#e0cda4', ew=.25)
                p.box(x - 1.7, y + .3, x + 1.7, y + 6.7, p.shade(0, y + 7, 0, y, [(0, '#5a7684'), (1, '#c89a64')]))
                p.line([(x - 1.7, y + 3.5), (x + 1.7, y + 3.5)], '#e0cda4', .18)
                p.box(x - 2.4, y - .6, x + 2.4, y - .1, '#e0cda4')
        p.box(-24, 12.2, 24, 13.6, '#e8d6b0', edge='#8a7454', ew=.1)
        p.box(-4.2, 0, 4.2, 10.4, '#4a2618', edge='#f0dfba', ew=.4)
        for s in (-1, 1):
            p.box(s * 2 - 1.8, .2, s * 2 + 1.8, 9.8, '#6a3820', edge='#2a130a', ew=.1)
            p.box(s * 2 - 1.3, 3.2, s * 2 + 1.3, 9.0, p.shade(0, 9, 0, 3, [(0, '#ffe9b4'), (1, '#e8b060')]))
            p.disc(s * .5, 4.4, .2, T.BRASS)
        for s in (-1, 1):
            p.box(s * 5.6 - .7, 0, s * 5.6 + .7, 12.2, '#f0e2c2', edge='#a88f6c', ew=.1)
        p.box(-9.5, 10.9, 9.5, 14.9, '#1d3a34', edge=T.BRASS, ew=.35)
    return Art(-24, 0, 24, 40, 30, paint, grain=.06, seed=11)


def sidewalk(p, y=0., tone='#8f8272'):
    p.box(-80, y - 1.1, 80, y, p.shade(0, y, 0, y - 1.1, [(0, mix_hex(tone, '#ffffff', .15)), (1, tone)]))
    for x in np.arange(-78, 80, 4):
        p.line([(x, y), (x - .5, y - 1.1)], '#5a4f44', .07)
    p.box(-80, y - 1.5, 80, y - 1.1, '#5a4f44')
    p.box(-80, y - 30, 80, y - 1.5, p.shade(0, y - 1.5, 0, y - 9, [(0, '#4a4040'), (1, '#1d181a')]))


def passer(p, f, n, y=0., speed=3., span=60., tone=None):
    """Somebody walks by."""
    r = np.random.default_rng(n * 13 + 1)
    face = 1 if n % 2 else -1
    x = (r.random() * span + face * f.t * speed * (.8 + .4 * r.random())) % span - span / 2
    lady = r.random() < .4
    s = math.sin(f.t * 6.5 + n)
    T.gent(p, x, y, 5.2 + .8 * r.random(), suit=tone or ('#6a5a6e', '#5a6a72', '#8a6a52', '#4f5a48', '#7a4a4a')[n % 5], hat=None if lady else ('fedora', 'boater', 'cap')[n % 3], face=face,
           step=.75 * s, dress=lady, long_hair=lady, arms=((-90 + 22 * s, -80 + 22 * s), (-90 - 22 * s, -80 - 22 * s)), hair=('#3a2418', '#8a5a2c', '#1c1210')[n % 3])


def s_open(f, i0):
    i = f.i
    if i <= N('open2'):
        cam = f.track([(0, (0, 7.2, 55)), (N('open2'), (8.6, 5.4, 112)), ((N('open2'), .95), (.2, 4.9, 118)), ((N('open2'), 1.75), (-6.4, 5.2, 128))], .75)
        cam[2] *= 1 + .012 * f.since(i)
        exchange(f, cam, light=.62 if i == 0 else 1.)
        with f.world() as p:
            T.desk(p, 0, 4.6)
            T.phone(p, 1.2, 2.5, 1.5)
            if i == 0:
                T.spot(p, -1.4, 0, 18, 3.0, .50, lean=3)
                T.victim(p, -1.5, h=6.1, face=1, arms=((-62 + 5 * math.sin(f.t * 2), -20), (-96, -90)), glow=(1, .92, .7))
        if i == 0:
            T.stage_front(f, .96)
            f.bloom(.7, 170)
            f.big(0, 'EVERYONE IS ACTING', 150, 150, WHITE, delay=-.3)
        else:
            f.bloom(.6, 178)
            for text, x, y, d in (('ACTOR', 10.5, 9.6, .25), ('ACTOR', 4.4, 7.9, 1.1), ('ACTOR', -6.6, 8.2, 1.95)):
                stamp(f, text, x, y, 74, RED, f.k(i, d, .18), -7)
    elif i == N('open3'):
        k = f.k(i, .1, 2.4)
        f.view(mix(-1.4, .6, k), mix(1.8, -1.2, k), mix(92, 104, k))
        desk_phone(f, f.k(i, .3, 1.6))
        f.big(i, 'CONNECTED TO NOTHING', 165, 118, GOLD, delay=1.4)
    elif i == N('open4'):
        k = f.k(i, .3, 1.7)
        exchange(f, (0, mix(6.5, 8.0, k), mix(58, 38, k)), roll=1 - f.k(i, .15, .9), apart=k, crew=(), cage=False, lamps=k < .3, light=1 - .25 * k)
        with f.world() as p:
            for n, (x0, v, prop) in enumerate(((-6, -7, 0), (-1, -8, 1), (3, 7, 2), (8, 8.5, 3))):
                u = max(0, f.since(i, .25))
                s = math.sin(f.t * 9 + n * 2)
                x = x0 + v * u
                T.gent(p, x, 0, 5.8, suit=T.CREW[n][2], hat=T.CREW[n][3], face=1 if v > 0 else -1, step=.9 * s, lean=5, arms=((-20, 0), (-30, -5)))
                q = 1 if v > 0 else -1
                if prop == 0:
                    T.phone(p, x + 2.1 * q, 3.4, 1.1)
                elif prop == 1:
                    p.box(x - 3.2, 5.9, x + 3.2, 6.6, '#31443f', edge='#6d8a80', ew=.08, r=.3)
                elif prop == 2:
                    p.box(x + .9 * q - .9, 2.8, x + .9 * q + 1.2, 4.6, '#6a3820', edge=T.BRASS, ew=.08, r=.1)
                else:
                    T.bundle(p, x + 1.9 * q, 4.2, .7)
                    T.bundle(p, x + 1.9 * q, 4.6, .7)
            p.line([(0, 0), (0, 4.6)], '#8a8f98', .14)                      # the one bulb that stays on in an empty theater
            p.line([(-.9, .05), (.9, .05)], '#8a8f98', .2)
            p.lamp(0, 5, 11, (1, .86, .55), .55 * k)
            p.disc(0, 5, .36, '#fff3cf', k)
        f.bloom(.5, 180)
        f.big(i, 'GONE IN MINUTES', 165, 128, WHITE, delay=1.0)
    elif i == N('open5'):
        k = f.k(i, 0, 3.)
        f.view(mix(-3, 0, k), mix(9.5, 10.5, k), mix(34, 38, k))
        f.sky([(-4, '#d89a5a'), (30, '#f0c990'), (60, '#8fb9c8')])
        f.art(facade())
        T.words(f, 'STOCK EXCHANGE', 0, 12.1, 2.1, T.BRASS)
        with f.world() as p:
            sidewalk(p)
            for n in range(7):
                passer(p, f, n, -.4, span=66)
            p.lamp(0, 5, 9, (1, .8, .45), .4)
            T.victim(p, -8.5, -.7, 6.0, step=.2 * math.sin(f.t * 3))
        f.bloom(.4, 200)
        f.big(i, 'DENVER, 1921', 150, 140, WHITE, delay=.5)
    elif i == N('open6'):
        k = f.k(i, .15, 1.2)
        exchange(f, (0, 6.6, mix(44, 47, f.k(i, 0, 3))), light=1)
        with f.world() as p:
            T.desk(p, -.6, 4.4)
            T.phone(p, .4, 2.5, 1.4)
        T.stage_front(f, k)
        with f.world() as p:                                               # the house: rows of red seats, one of them taken
            for row, (y, z, tone) in enumerate(((-5.2, 1.0, '#5a0f1c'), (-7.4, 1.25, '#3a0a14'))):
                for x in np.arange(-22, 23, 3.1 * z):
                    p.box(x - 1.3 * z, y - 4, x + 1.3 * z, y + 1.7 * z, tone, edge='#8a1a2c', ew=.07, r=.7)
        f.bloom(.6, 176)
        f.big(i, "IT'S A THEATER", 150, 140, GOLD, delay=.7)
    elif i in (N('open7'), N('open8')):
        back = i == N('open8')
        k = f.k(i, .15, 1.9)
        lon = mix(-88, -30, ss(k)) if not back else mix(-30, -66, ss(f.k(i, .9, 1.8)))
        f.view(0, 0, 1)
        f.img[:] = (24, 12, 10)
        at = globe(f, lon, 34, 760 if not back else 700, y=mix(900, 860, k))
        f._bake()
        f.bloom(.4, 200)
        (ax, ay, _), (bx, by, _) = at(*DENVER), at(*LONDON)
        if not back:
            tip = route(f, at, DENVER, LONDON, k)
        else:
            route(f, at, DENVER, LONDON, 1, (.5, .42, .3), 6)
            tip = route(f, at, LONDON, DENVER, f.k(i, .9, 1.7), RED, 11)
        pin(f, ax, ay, 'DENVER', GOLD, 1)
        pin(f, bx, by, 'ENGLAND', WHITE, 1 if back else f.k(i, 1.2, .4))
        f.s.glow(*tip, 90, col3(RED if back else GOLD), .8)
        if back:
            x, y = tip
            f.s.pill(x - 44, y - 34, 88, 62, (.45, .24, .12), 1, 10)
            f.s.pill(x - 16, y - 50, 32, 20, (.45, .24, .12), 1, 6)
            f.s.text('$', x, y + 18, 44, col3(T.BRASS), outline=0, shadow=False)
        f.big(i, 'HE WENT HOME' if not back else 'AND CAME BACK', 165, 130, WHITE if not back else RED, delay=.4 if not back else 1.0)
    else:
        backstage(f, i, (0, 5.6, mix(66, 84, f.k(i, 0, 1.6))))
        f.bloom(.6, 172)
        f.big(i, 'BACKSTAGE', 165, 150, GOLD, delay=.5)


def backstage(f, i, cam, people=True):
    """The other side of the scenery: canvas, a dressing table with bulbs, costumes, actors with their lines."""
    f.view(*cam)
    f.art(T.brick(), -40, -14)
    for x in (-24, 6.5, 16.7):
        f.art(T.flat_back(), x, 0, tone=(.80, .74, .70))
    with f.world() as p:
        T.floor_(p)
        p.lamp(-3, 6, 15, (1, .72, .38), .45)
        p.box(-9.6, 7.9, -1.2, 8.2, '#6a4a2a')                             # rail with costumes
        for n, tone in enumerate(('#6b2a30', '#3f7fa8', '#2f6d58', '#a8783a', '#4a2238', '#c9b48a')):
            x = -8.9 + 1.4 * n
            q = .05 * math.sin(f.t * 1.4 + n)
            p.line([(x, 8.0), (x, 7.5)], '#d8c49a', .07)
            p.poly(curve([(x - .62, 7.2), (x, 7.55), (x + .62, 7.2), (x + .72 + q, 4.0), (x - .72 + q, 4.0)], 5), tone, edge=T.tint(tone, .5), ew=.05)
            p.line([(x, 7.4), (x + q * .5, 4.1)], T.tint(tone, .5), .05)
        for x in (-9.4, -1.4):
            p.line([(x, 8.0), (x, 0)], '#6a4a2a', .2)
        p.box(.6, 2.6, 5.6, 2.95, '#8a4d2a', edge='#2a130a', ew=.05)        # dressing table with a mirror
        p.box(.9, 0, 1.2, 2.6, '#5a2f1a')
        p.box(5.0, 0, 5.3, 2.6, '#5a2f1a')
        p.box(1.0, 3.3, 5.2, 7.9, '#6a3820', edge='#2a130a', ew=.05)
        p.box(1.4, 3.7, 4.8, 7.5, p.shade(1.4, 7.5, 4.8, 3.7, [(0, '#8fa8b4'), (.5, '#d6e4e4'), (1, '#5f7f8a')]))
        for x in np.arange(1.2, 5.2, .76):
            p.disc(x, 7.7, .16, '#fff0c0')
            p.lamp(x, 7.7, .9, (1, .85, .5), .55 + .2 * math.sin(f.t * 6 + x))
        for n in range(3):
            T.headwear(p, ('fedora', 'boater', 'stetson')[n], ('#4a2238', '', '#c9a870')[n], 1.6 + 1.35 * n, 2.98, 5)
        if people:
            for n, (x, face, suit, hat) in enumerate(((-11.6, 1, '#40203e', 'fedora'), (7.6, -1, '#70352c', None), (-.1, -1, '#6b2a30', None))):
                b = math.sin(f.t * 1.6 + n)
                T.gent(p, x, 0, 5.8, suit=suit, hat=hat, face=face, arms=((-38 + 4 * b, 28 + 5 * b), (-46, 20)), lean=2 * b)
                script_page(p, x + 1.55 * face, 4.5 + .1 * b, 1., 8 * face)


def script_page(p, x, y, s=1., turn=0., tone=None):
    with p.at(x, y, turn, s):
        p.box(-.5, -.65, .5, .65, tone or T.PAPER, edge='#a8936a', ew=.03)
        for k in range(6):
            p.line([(-.36, .42 - .17 * k), (.36 - .22 * (k % 3 == 2), .42 - .17 * k)], '#5a4634', .045)


# --- the friendly stranger ----------------------------------------------------------------
def ridge(p, y0, amp, seed, tone, snow=0., x0=-70, x1=70, step=1.6):
    r = np.random.default_rng(seed)
    a, b, c = r.random(3) * 9
    xs = np.arange(x0, x1 + step, step)
    ys = [y0 + amp * (.55 * math.sin(x * .061 + a) + .3 * math.sin(x * .15 + b) + .16 * abs(math.sin(x * .41 + c)) + .05 * r.normal()) for x in xs]
    p.poly([(x0, -60)] + list(zip(xs, ys)) + [(x1, -60)], tone)
    if snow:
        for x, y in zip(xs, ys):
            if y > y0 + amp * snow:
                d = (y - y0 - amp * snow) * .55
                p.poly([(x - step * .6, y - d * .4), (x, y), (x + step * .6, y - d * .4), (x + .2, y - d), (x - .3, y - d * .7)], '#f7ecd8', .85)
    return list(zip(xs, ys))


@functools.lru_cache(None)
def lakeside():
    """A pond in a park, the Rockies behind it, late afternoon."""
    def paint(p):
        p.box(-50, 0, 50, 45, p.shade(0, 45, 0, 4, [(0, '#5f93ab'), (.55, '#f2c98c'), (1, '#f7dfae')]))
        p.lamp(18, 17, 16, (1, .93, .7), .9)
        ridge(p, 14, 7, 3, '#8d86a0', .35)
        ridge(p, 10.5, 4, 8, '#6d7487', .75)
        r = np.random.default_rng(6)
        for x in np.arange(-50, 51, 1.5):                                  # trees on the far bank
            h = 2.2 + 2.4 * r.random()
            p.disc(x + r.random(), 7.0 + h * .45, h * .62, mix_hex('#3f6246', '#7a8a4a', r.random()), squash=1.25)
        p.box(-50, 5.9, 50, 7.2, '#54663e')
        p.box(-50, -2, 50, 6.0, p.shade(0, 6, 0, -2, [(0, '#e8c38a'), (.35, '#8fa8a0'), (1, '#3d6a72')]))
        for _ in range(170):
            x, y = -50 + 100 * r.random(), -1 + 6.6 * r.random()
            p.line([(x, y), (x + .6 + 2.4 * r.random(), y)], '#fbe6b8', .05 + .05 * r.random(), .35)
    return Art(-50, 0, 50, 45, 22, paint, grain=.03, seed=2)


def caster(p, f, x, y, n, h=5.6, face=1, tone='#4f6a5c'):
    """A fly fisherman: the line loops over his head and lands on the water."""
    u = (f.t * .42 + n * .37) % 1
    swing = 105 - 75 * ss(u * 2.4) + 75 * ss((u - .62) * 2.6)
    T.gent(p, x, y, h, suit=tone, hat=('fedora', 'cap', 'boater')[n % 3], face=face, arms=((swing - 50, swing - 10), (-60, 10)))
    a = math.radians(swing - 5)
    hx, hy = x + face * h * .20 * math.cos(a * .6), y + h * (.80 + .10 * math.sin(a))
    tx, ty = hx + face * 6.5 * math.cos(a), hy + 6.5 * math.sin(a)
    p.line([(hx, hy), (tx, ty)], '#3a2418', .09)
    land = ss((u - .22) * 4)
    pts = [(tx, ty), (tx + face * mix(-3, 3.5, land), ty + mix(2.5, 1.2, land)), (tx + face * mix(-7, 8, land), mix(ty + 1, y + 2, land)), (tx + face * mix(-10, 12, land), mix(ty - 1.5, 2.4, land))]
    p.line(curve(pts, 10, False), '#fff6dc', .045, .9)
    if land > .95:
        q = (f.t * .9) % 1
        p.disc(pts[-1][0], pts[-1][1], .3 + 1.3 * q, None, 1 - q, edge='#fff6dc', ew=.06, squash=.3)


def lawn(p, y=0.):
    p.box(-60, y - 30, 60, y, p.shade(0, y, 0, y - 7, [(0, '#8a9a4e'), (.5, '#5f7440'), (1, '#33452c')]))
    p.line([(-60, y), (60, y)], '#c3c878', .10)


def steerer(p, x, y=0., h=5.9, face=1, **k):
    T.gent(p, x, y, h, suit='#6d2236', tie=T.BRASS, hat=k.pop('hat', 'fedora'), hatc='#3d1420', pants='#3a1626', face=face, hair='#1c1210', **k)


def s_gray(f, i0):
    i, t = f.i, f.t
    if i in (N('gray1'), N('gray2'), N('gray3'), N('gray4')):
        cam = f.track([(N('gray1'), (-3.2, 4.6, 112)), (N('gray2'), (2, 7.4, 45)), (N('gray3'), (-3.0, 4.7, 88)), (N('gray4'), (-3.6, 4.9, 122))], .9)
        cam[2] *= 1 + .01 * f.since(i)
        f.view(*cam)
        f.art(lakeside(), 0, -1)
        with f.world() as p:
            lawn(p, 0)
            for n, x in enumerate((8.5, 14.5, 21)):
                caster(p, f, x, .2, n, tone=('#4f6a5c', '#7a5a3a', '#4a5a78')[n])
            for n, x in enumerate((-13.5, -11.8, -17.5, 4.6)):
                lady = n % 2 == 1
                T.gent(p, x, -.2, 5.5, suit=('#8a6a52', '#7a5470', '#5a6a72', '#6a7a4e')[n], hat=None if lady else 'boater', dress=lady, long_hair=lady, face=1, arms=((-70 + 6 * math.sin(t + n), -40), (-96, -90)))
            if i == N('gray1'):                                            # his trade: a striped tent
                for k in range(6):
                    a, b = -10.6 + k * 1.05, -9.55 + k * 1.05
                    p.poly([(a, .1), (b, .1), (-7.45 + (b + 7.45) * .10, 7.6), (-7.45 + (a + 7.45) * .10, 7.6)], ('#f3e3c3', '#3f7fa8')[k % 2], edge='#2a4a60', ew=.04)
                p.poly([(-8.3, .1), (-6.6, .1), (-7.45, 4.6)], '#1d2a34')
                p.line([(-7.45, 7.5), (-7.45, 8.9)], '#5a3a22', .12)
                p.poly([(-7.4, 8.9), (-5.9 + .1 * math.sin(t * 6), 8.5), (-7.4, 8.1)], '#8a1a2c')
            here = i >= N('gray3')
            T.victim(p, -2.0 if i == N('gray1') else -4.6, h=6.0, face=1 if not here or f.since(N('gray3')) < .9 else -1, arms=((-64 + 3 * math.sin(t * 1.3), -30), (-98, -92)) if i < N('gray4') else ((-50 + 8 * math.sin(t * 3), 14), (-95, -90)))
            if here:
                k = f.k(N('gray3'), .1, 1.3)
                x = mix(-16, -7.6, k)
                s = math.sin(t * 7) * (k < .98)
                steerer(p, x, step=.7 * s, arms=((-52 + 16 * math.sin(t * 3.1), 20 + 14 * math.sin(t * 3.1)), (-96, -90)) if k > .9 else ((-90 + 20 * s, -80), (-90 - 20 * s, -80)))
        if i == N('gray4'):
            T.bubble(f, -9.4, 8.6, 'WHERE ARE YOU FROM?', f.k(i, .05, .25), size=50, tail=.8)
            T.bubble(f, -9.0, 7.35, 'WHAT DO YOU DO THERE?', f.k(i, 1.1, .25), size=50, tail=1.1)
            T.bubble(f, -2.2, 8.0, 'ENGLAND. TENTS.', f.k(i, 1.7, .25), tone='#cfe3ec', size=46, tail=-1.1)
        f.bloom(.35, 214)
        f.big(N('gray1'), 'MR. GRAY', 160, 150, WHITE, sub='TENT MAKER FROM ENGLAND', delay=.4)
        f.big(N('gray2'), 'A FISHING CONTEST', 150, 120, WHITE, delay=.3)
        f.big(N('gray3'), 'A STRANGER', 150, 130, GOLD, delay=.5)
    elif i == N('gray5'):                                                  # the friendly questions fill in a form
        k = f.since(i)
        f.view(0, 5, 100)
        backdrop(f, [(-2, '#241019'), (6, '#5a2038'), (12, '#1c0d16')], (-4.6, 6, 7, (1, .85, .55), .5))
        with f.world() as p:
            T.victim(p, -5.0, .4, 8.4, face=1, arms=((-50 + 6 * math.sin(t * 2.4), 10), (-95, -90)))
            y = 8.6 - 7.6 * ((k * .55) % 1)                                 # a scanning light over him
            p.box(-7.0, y - .06, -2.9, y + .06, '#ff5a4c', .9)
            p.lamp(-5, y, 2.4, (1, .3, .25), .35)
            with p.at(3.6, 5.3, -3 + math.sin(t)):
                p.box(-3.9, -4.0, 3.9, 3.6, '#5a2f1a', edge='#2a130a', ew=.1, r=.2)
                p.box(-3.6, -3.7, 3.6, 3.1, T.PAPER)
                p.box(-1.1, 2.9, 1.1, 3.9, T.BRASS, edge='#7a5520', ew=.06, r=.12)
        for n, (text, d) in enumerate((('LIVES FAR AWAY', .35), ('OWNS A BUSINESS', .95), ('HAS MONEY', 1.55))):
            a = f.k(i, d, .2)
            T.words(f, text, .45, 6.7 - 1.75 * n, .86, '#3a1c22', a, align='l', turn=-3, fit=5.2)
            with f.world() as p:
                x, y = 6.6, 6.6 - 1.75 * n
                p.line([(x - .1, y + .2), (x + .15, y - .1), (x + .7, y + .75)], '#b3152c', .2, a)
        f.bloom(.4, 200)
        f.big(i, 'AN INSPECTION', 140, 110, RED, delay=.9)
    elif i == N('gray6'):
        f.view(0, 4.6, 132)
        f.art(lakeside(), 6, -3, scale=1.2, tone=(.42, .34, .46))
        with f.world() as p:
            lawn(p, -.1)
            p.box(-40, -20, 40, 0, '#1c0d16', .55)
            p.lamp(0, 4.5, 6.5, (1, .82, .5), .6)
            steerer(p, 0, h=6.6, arms=((-52 + 6 * math.sin(t * 2), 12), (-120, -60)), hat='fedora')
            T.gent(p, 6.5, 0, 5.6, suit=T.MARK, hat='boater', face=-1, a=.35, pants='#cdbb90')
        f.arrow((-3.9, 6.6), (-1.0, 5.8), GOLD, 10, f.k(i, .7, .4))
        f.bloom(.5, 180)
        f.big(i, 'THE STEERER', 150, 150, GOLD, delay=.8)
    elif i == N('gray7'):                                                  # two empty hands
        f.view(0, 0, 100)
        backdrop(f, [(-6, '#1c0d16'), (0, '#6d2236'), (6, '#2a1020')], (0, .5, 8, (1, .85, .6), .55))
        with f.world() as p:
            for s in (-1, 1):
                b = .18 * math.sin(t * 1.6 + s)
                hand(p, s * 3.5, -1.2 + b, 2.1, s, sleeve='#6d2236')
        f.s.text('$0', W / 2, 640, 210, col3(GOLD), f.k(i, .4, .25), outline=.06)
        f.bloom(.4, 200)
        f.big(i, 'NOT ONE CENT', 170, 140, WHITE, delay=.5)
    else:                                                                  # side by side down the street
        street(f, (mix(-10, 3, f.k(i, 0, 3.2)), 5.6, 80))
        x = mix(-10, 3, f.k(i, 0, 3.2))
        s = math.sin(t * 6.2)
        with f.world() as p:
            T.victim(p, x - 1.6, -.3, 6.0, step=.8 * s, arms=((-88 + 20 * s, -76 + 20 * s), (-92 - 20 * s, -84 - 20 * s)))
            steerer(p, x + 1.8, -.5, step=-.8 * s, arms=((-88 - 20 * s, -76 - 20 * s), (-92 + 20 * s, -84 + 20 * s)))
        f.bloom(.35, 205)
        f.big(i, 'JUST LIKE YOU', 150, 140, WHITE, delay=1.2)


def hand(p, x, y, s=1., side=1, sleeve=T.CON, skin=T.SKIN, palm=True):
    """A plain open hand, palm up, seen from the front."""
    with p.at(x, y, 0, s, sx=s * side):
        p.line([(.5, -3.2), (.05, -1.0)], sleeve, 1.5)
        p.line([(.16, -1.45), (.04, -.95)], '#f6efe2', 1.25)
        p.poly(curve([(-.62, -.7), (.60, -.75), (.74, .1), (.62, .75), (-.55, .78), (-.70, .1)], 8), skin, edge=T.tint(skin, .66), ew=.05)
        for n, (u, h, lean) in enumerate(((-.50, 1.05, -8), (-.17, 1.30, -3), (.18, 1.24, 3), (.50, .95, 9))):
            with p.at(u, .62, -lean):
                p.line([(0, 0), (0, h)], T.tint(skin, .66), .36)
                p.line([(0, 0), (0, h)], skin, .29)
        with p.at(-.62, -.1, 48):
            p.line([(0, 0), (0, .95)], T.tint(skin, .66), .40)
            p.line([(0, 0), (0, .95)], skin, .33)
        p.line(curve([(-.4, .25), (.05, .05), (.5, .3)], 6, False), T.tint(skin, .8), .05)


# --- Seventeenth Street -------------------------------------------------------------------
@functools.lru_cache(None)
def avenue():
    """A row of brick fronts. The lookout sits behind the bay window at x = 13, y = 17."""
    def paint(p):
        r = np.random.default_rng(12)
        x = -46.
        k = 0
        tones = ['#8a4a3a', '#a87a4e', '#6a4a52', '#9a5a40', '#7a6a56', '#8a5a3a']
        while x < 46:
            w, h, tone = 11 + 3 * r.random(), 25 + 9 * r.random(), tones[k % 6]
            if k == 4:
                w, h = 14, 30
            x1 = x + w
            p.box(x, 0, x1, h, p.shade(0, h, 0, 0, [(0, T.tint(tone, 1.1)), (1, T.tint(tone, .8))]))
            for y in np.arange(10.4, h, .75):
                p.line([(x, y), (x1, y)], T.tint(tone, .72), .06, .8)
            p.box(x - .2, h - 1.4, x1 + .2, h, T.tint(tone, 1.35), edge=T.tint(tone, .5), ew=.08)
            for u in np.arange(x + .4, x1 - .4, 1.0):
                p.box(u, h - 2.1, u + .5, h - 1.4, T.tint(tone, 1.25))
            n = int(w // 3.6)
            for j in range(n):                                             # windows
                cx = x + w * (j + .5) / n
                for y in np.arange(12.6, h - 6, 7):
                    p.box(cx - 1.15, y, cx + 1.15, y + 4.6, '#2a1c1c', edge='#e8d6b0', ew=.18)
                    p.box(cx - .95, y + .2, cx + .95, y + 4.4, p.shade(0, y + 4.4, 0, y, [(0, '#7f9aa0'), (1, '#e0b070')]) if r.random() < .7 else '#ffd98a')
                    p.line([(cx - .95, y + 2.3), (cx + .95, y + 2.3)], '#e8d6b0', .13)
            p.box(x + .5, .3, x1 - .5, 7.6, '#2a1c1c', edge='#d8c4a0', ew=.2)      # shop front
            p.box(x + .9, 1.6, x1 - 3.4, 7.2, p.shade(0, 7, 0, 1.6, [(0, '#ffe3a0'), (1, '#c8894a')]))
            p.box(x1 - 3.0, .3, x1 - 1.0, 7.2, T.tint(tone, .6), edge='#d8c4a0', ew=.1)
            c = ('#8a1a2c', '#1f6350', '#3a5a7a', '#a8783a')[k % 4]
            m = int(w / 1.1)
            for j in range(m):                                             # striped awning
                a, b = x + .3 + (w - .6) * j / m, x + .3 + (w - .6) * (j + 1) / m
                p.poly([(a, 9.3), (b, 9.3), (b + .1, 7.0), (a - .1, 7.0)], (c, '#f3e3c3')[j % 2])
            x, k = x1, k + 1
    return Art(-46, 0, 60, 36, 38, paint, grain=.04, seed=7)


def street(f, cam, day=1.):
    f.view(*cam)
    f.sky([(0, mix_hex('#1c2238', '#f0c990', day)), (30, mix_hex('#141a30', '#d8c8a8', day)), (55, mix_hex('#0a0e1e', '#7fa6b8', day))])
    f.art(avenue(), 0, 0, tone=tuple(mix(u, 1, day) for u in (.34, .36, .56)))
    with f.world() as p:
        sidewalk(p, 0, mix_hex('#3a3c4e', '#a89a86', day))
        for x in (-30, -10, 10, 30):                                       # street lamps
            p.line([(x, -.6), (x, 11)], '#26302e', .26)
            p.box(x - .5, -.8, x + .5, .4, '#26302e')
            p.disc(x, 11.7, .75, mix_hex('#ffe7a8', '#f3ead2', day))
            if day < .9:
                p.lamp(x, 11.7, 7, (1, .82, .48), .7 * (1 - day))


def lookout(p, x=0., y=0., s=1., glass=True):
    """The man at the window, with field glasses."""
    with p.at(x, y, 0, s):
        T.gent(p, .5, 0, 5.8, suit='#4a2238', hat='fedora', face=-1, arms=((-18, 106), (-8, 98)))
        p.line([(-.05, 5.22), (-.62, 5.14)], '#15100f', .34)
        p.line([(-.62, 5.14), (-.85, 5.10)], '#c79a45', .42, round_=False)
        p.disc(-.86, 5.10, .17, '#a8d8e8')


def s_hat(f, i0):
    i, t = f.i, f.t
    if i in (N('hat1'), N('hat2')):
        lift = f.k(N('hat2'), .35, .35) * (1 - f.k(N('hat2'), 1.7, .4))
        cam = f.track([(N('hat1'), (1.7, 5.6, 210)), (N('hat2'), (4.6, 7.0, 84))], .8)
        street(f, cam)
        with f.world() as p:
            for n in (3, 4, 8) if i == N('hat2') else ():
                passer(p, f, n, .1, span=70)
            T.victim(p, -1.6, -.4, 6.0, arms=((-80, -66), (-96, -90)))
            x, y = 1.8, -.5
            steerer(p, x, y, hat=None, arms=(mix2((-60, 60), (58, 84), max(lift, .75 if i == N('hat1') else 0)), (-96, -90)))
            hx, hy = (x, y + .952 * 5.9) if lift < .02 and i == N('hat2') else (x + .55 * lift, y + .952 * 5.9 + 1.5 * lift)
            T.headwear(p, 'fedora', '#3d1420', hx, hy + (.1 * math.sin(t * 5) if i == N('hat1') else 0), 5.9)
            if i == N('hat1'):
                p.lamp(hx, hy + .4, 2.2, (1, .85, .5), .45)
        f.bloom(.35, 205)
        f.big(N('hat1'), 'WATCH THE HAT', 150, 140, GOLD, delay=.1)
        f.big(N('hat2'), 'HELLO, NOBODY', 150, 130, WHITE, delay=.8)
    elif i == N('hat3'):
        k = f.k(i, 0, 1.1)
        street(f, (mix(4.6, 11.4, k), mix(7.0, 15.2, k), mix(84, 150, k)))
        with f.world() as p:                                               # the wall is cut away around him
            p.box(6.6, 11.4, 16.6, 19.6, '#2a130a', edge='#f0dfba', ew=.18)
            p.box(6.9, 11.7, 16.3, 19.3, p.shade(0, 19, 0, 11, [(0, '#3a1626'), (1, '#6d2236')]))
            p.lamp(12.4, 18.4, 5, (1, .84, .5), .55)
            p.box(6.9, 11.7, 16.3, 12.0, '#7a4224')
            p.box(6.6, 13.4, 6.95, 18.6, '#bfe0e8')                        # window seen from the side
            p.line([(6.8, 16), (6.8, 13.4)], '#f0dfba', .18)
            lookout(p, 10.2, 12.0, .98)
            p.box(12.9, 12.0, 15.9, 14.2, '#54290f', edge='#2a130a', ew=.05)
            T.phone(p, 14.5, 14.2, 1.3)
            q = f.k(i, .8, .5)                                             # his line of sight
            p.poly([(9.3, 17.0), (3.1, 6.0), (.7, 7.8)], (1, .88, .55), .30 * q)
        f.bloom(.45, 190)
        f.big(i, 'THE LOOKOUT', 150, 140, GOLD, delay=.8)
    else:
        stairs(f, i)


@functools.lru_cache(None)
def staircase():
    """A house cut from top to bottom: two flights of stairs between dark walls."""
    def paint(p):
        p.box(-30, -4, 30, 34, '#120a0e')
        p.box(-15, 0, 15, 26, p.shade(-15, 26, 15, 0, [(0, '#7a4a3a'), (.5, '#9a6a48'), (1, '#5a3230')]))
        for x in np.arange(-15, 15, 1.4):
            p.line([(x, 0), (x, 26)], '#5a3230', .08, .5)
        for y in (0, 13):
            p.box(-15, y - .8, 15, y, '#3a1c10', edge='#2a130a', ew=.06)
        for y0, s in ((0, 1),):
            for k in range(18):
                x = -8 + k * .9
                p.box(x, y0, x + .95, y0 + (k + 1) * .72, p.shade(0, y0 + (k + 1) * .72, 0, y0, [(0, '#a8643a'), (1, '#4a2414')]), edge='#2a130a', ew=.05)
        p.box(8.2, 12.2, 15, 13, '#a8643a', edge='#2a130a', ew=.05)
        for k in range(0, 18, 2):                                          # banister
            x = -7.6 + k * .9
            p.line([(x, (k + 1) * .72), (x, (k + 1) * .72 + 3)], '#d8b070', .10)
        p.line([(-7.6, 3.7), (7.8, 16.1)], '#e2ab4b', .24)
        p.line([(7.8, 16.1), (15, 16.1)], '#e2ab4b', .24)
        for x, y in ((-12.6, 0),):
            p.box(x - 1.9, y, x + 1.9, y + 8.4, '#ffd98a', edge='#2a130a', ew=.2)
        p.box(10.2, 13, 13.8, 21, '#4a2414', edge='#e2ab4b', ew=.16)
        p.box(10.8, 16.8, 13.2, 20.2, '#ffe3a0')
        for x in (-15, 15):
            p.box(x - .9, -4, x + .9, 34, '#c9a874', edge='#3a1c10', ew=.1)
    return Art(-30, -4, 30, 34, 24, paint, grain=.05, seed=8)


def stairs(f, i):
    k = f.k(i, .2, 2.4)
    x = mix(6.0, -5.4, k)
    y = max(0, (int((x + 8) / .9) + 1) * .72)
    f.view(mix(2.5, -3.4, k), mix(10.5, 7, k), 84)
    f.art(staircase())
    s = math.sin(f.t * 8)
    with f.world() as p:
        T.lamp(p, 0, 25, 4, swing=2 * math.sin(f.t * 1.4))
        T.gent(p, x, y, 6.0, suit='#3b2a5a', tie='#e0263c', hat=None, face=-1, step=.55 * s, vest='#d8b070', arms=((-30, 58 + 6 * s), (-96 + 14 * s, -90)))
        T.headwear(p, 'fedora', '#2a1c40', x - .55, y + 6.0 * .952 + 1.0 - .9 * f.k(i, 1.0, .5), 6.0)
        for dx, d in ((-12.6, 0),):
            p.lamp(dx, 4, 6, (1, .85, .5), .4)
    f.bloom(.5, 182)
    f.big(i, 'SCENE TWO', 150, 150, GOLD, delay=.5)


def mix2(a, b, k):
    return tuple(mix(u, v, k) for u, v in zip(a, b))


# --- the wallet ---------------------------------------------------------------------------
def wallet(p, x, y, s=1., turn=0., open_=0., glow=0.):
    """A fat leather wallet lying on the ground; open_ 0..1 folds the flap back and shows the papers."""
    with p.at(x, y, turn, s):
        if glow:
            p.lamp(0, .6, 5, (1, .84, .5), .55 * glow)
        if open_ > 0:
            p.poly(curve([(-2.7, .2), (2.7, .2), (2.8, .2 + 2.6 * open_), (-2.8, .2 + 2.6 * open_)], 3), '#6a3820', edge='#2a130a', ew=.08)
        for k, (c, w, h) in enumerate((('#8fb58a', 2.2, .95), ('#f1e6cc', 2.0, .72), ('#d9e3c6', 2.3, .5))):
            p.box(-w, 0, w, .35 + h * (.6 + open_), c, edge='#5a4a30', ew=.04)
        p.poly(curve([(-2.8, -.75), (2.8, -.75), (2.95, .15), (2.7, .72), (-2.7, .72), (-2.95, .15)], 5), p.shade(0, .7, 0, -.7, [(0, '#9a5a34'), (1, '#4a2414')]), edge='#24100a', ew=.09)
        p.line([(-2.5, .5), (2.5, .5)], '#d8a068', .04, .9, dash=[.16, .12])
        p.line([(-2.5, -.55), (2.5, -.55)], '#d8a068', .04, .9, dash=[.16, .12])
        p.disc(0, -.05, .24, T.BRASS, edge='#6a4818', ew=.05)


def clipping(f, x, y, w, turn, head=('MYSTERY MAN', 'WINS A FORTUNE'), a=1.):
    """A newspaper story, big enough to read."""
    with f.world() as p:
        with p.at(x, y, turn):
            h = w * 1.05
            p.poly([(-w / 2, -h / 2), (w / 2, -h / 2 + .08), (w / 2 - .05, h / 2), (-w / 2 + .06, h / 2 - .06)], '#eadcb8', a, edge='#a8936a', ew=.05)
            for c in range(3):
                x0 = -w * .44 + c * w * .30
                for k in range(9):
                    yy = -h * .02 - k * h * .046
                    if c == 2 and k < 5:
                        continue
                    p.line([(x0, yy), (x0 + w * (.26 if (k + c) % 4 else .17), yy)], '#6a5a44', w * .010, a)
            p.box(w * .17, -h * .22, w * .43, h * .01, '#8a7a5c', a)
            T.gent(p, w * .30, -h * .215, h * .20, suit='#3a3026', hat='fedora', a=a, tie='#8a7a5c')
    r = math.radians(turn)
    for n, text in enumerate(head):
        v = w * 1.05 * (.32 - .17 * n)
        T.words(f, text, x - v * math.sin(r), y + v * math.cos(r), w * .15, '#2a1c14', a, turn=turn, fit=w * .86)


@functools.lru_cache(None)
def ranch():
    """High plains of Texas at sundown."""
    def paint(p):
        p.box(-50, -6, 50, 40, p.shade(0, 40, 0, 0, [(0, '#3a2a52'), (.45, '#b0506a'), (.8, '#f09a58'), (1, '#ffd08a')]))
        p.lamp(16, 5.5, 20, (1, .8, .45), .9)
        p.disc(16, 5.2, 3.0, '#fff0b8')
        ridge(p, 3.2, 1.2, 5, '#6a3a4e')
        p.box(-50, -6, 50, 2.2, p.shade(0, 2.2, 0, -6, [(0, '#8a5434'), (1, '#3a2018')]))
        r = np.random.default_rng(3)
        for _ in range(130):
            x, y = -50 + 100 * r.random(), -5 + 6.6 * r.random()
            p.line([(x, y), (x + .2 * r.normal(), y + .5)], '#d89a5a', .05, .6)
        for x in np.arange(-48, 50, 5):                                    # fence
            p.line([(x, -.2), (x, 3.0)], '#2a1614', .28)
        for y in (1.2, 2.3):
            p.line([(-50, y), (50, y)], '#2a1614', .10)
        for k, x in enumerate((-9.5, -4.8, 25, 30)):                         # longhorns, far away
            y = .9 + .3 * (k % 2)
            p.poly(curve([(x - 1.5, y + .5), (x + 1.2, y + .6), (x + 1.7, y + 1.4), (x - 1.4, y + 1.5)], 6), '#3a1c1a')
            for u in (-1.2, -.8, .8, 1.1):
                p.line([(x + u, y + .6), (x + u, y - .5)], '#3a1c1a', .18)
            p.disc(x + 1.9, y + 1.3, .36, '#3a1c1a')
            p.line(curve([(x + 1.2, y + 2.1), (x + 1.9, y + 1.6), (x + 2.6, y + 2.1)], 5, False), '#e8d0a8', .1)
        p.line([(-22, 0), (-20.6, 15)], '#24121a', .22)                     # wind pump
        p.line([(-18, 0), (-19.4, 15)], '#24121a', .22)
        for y in (3, 6.5, 10):
            p.line([(-21.6 + y * .08, y), (-18.4 - y * .08, y + 2.6)], '#24121a', .12)
    return Art(-50, -6, 50, 40, 24, paint, grain=.04, seed=6)


def norfleet(p, x, y=0., h=6.1, face=1, hat='stetson', **k):
    T.gent(p, x, y, h, suit='#c9a26a', tie='#8a3a24', hat=hat, hatc='#a87a48', pants='#5a4630', face=face, hair='#b8a894', vest='#efe2c0', **k)


def rich(p, x, y=0., h=6.0, face=-1, **k):
    """The owner of the wallet."""
    T.gent(p, x, y, h, suit='#3b2a5a', tie='#e0263c', hat=k.pop('hat', 'fedora'), hatc='#2a1c40', face=face, vest='#d8b070', **k)


def jaws(p, x, y, k, s=1.):
    """A steel trap seen from the side. k 0 is set, 1 is shut."""
    with p.at(x, y, 0, s):
        a = mix(4, 84, k)
        for q in (-1, 1):
            with p.at(q * .15, 0, 0, 1, sx=q):
                with p.at(0, 0, a):
                    p.poly(curve([(0, -.22), (4.4, -.32), (4.9, .1), (4.4, .30), (0, .22)], 5), p.shade(0, .3, 0, -.3, [(0, '#c2c9d2'), (1, '#565e6a')]), edge='#1c2028', ew=.07)
                    for n in range(7):
                        u = .9 + n * .58
                        p.poly([(u, .22), (u + .48, .22), (u + .24, .92)], '#d8dde4', edge='#1c2028', ew=.05)
        p.disc(0, 0, .52, '#7a828e', edge='#1c2028', ew=.08)
        for q in (-1, 1):
            p.line(curve([(q * .4, -.1), (q * 1.4, -.75), (q * 2.6, -.75), (q * 3.4, -.2)], 6, False), '#6a727e', .22)


def s_wallet(f, i0):
    i, t = f.i, f.t
    if i in (N('wal1'), N('wal2')):
        k = f.k(N('wal2'), 0, .7)
        f.view(mix(0, .3, k), mix(2.2, 2.6, k), mix(118, 96, k) * (1 + .012 * f.since(i)))
        backdrop(f, [(-6, '#3a3230'), (0, '#a89a86'), (.2, '#7a5a48'), (9, '#3a2a30')], (0, 4, 9, (1, .85, .55), .5))
        with f.world() as p:
            p.box(-20, -8, 20, .1, p.shade(0, .1, 0, -4, [(0, '#b8a994'), (1, '#6a5c50')]))
            for x in (-13, -4.5, 4.0, 12.5):
                p.line([(x, .1), (x * 1.6, -6)], '#5a4c40', .10)
            for s, x0 in ((1, mix(-14, -7.6, f.k(N('wal1'), .5, 1.6))),):    # your shoes arrive
                for q in (0, 1.9):
                    step = abs(math.sin(t * 5 + q)) * .5 * (1 - f.k(N('wal1'), 1.9, .2))
                    p.poly([(x0 + q - 1.0, .5 + step), (x0 + q + .7, .5 + step), (x0 + q + .5, 9), (x0 + q - .9, 9)], '#cdbb90', edge='#8a7a54', ew=.05)
                    p.poly(curve([(x0 + q - 1.2, step), (x0 + q + 1.9, step), (x0 + q + 1.7, .6 + step), (x0 + q + .6, 1.0 + step), (x0 + q - 1.1, 1.0 + step)], 5), '#5a3420', edge='#24100a', ew=.06)
            wallet(p, 1.9, .55, 1.25 * (1 + .02 * math.sin(t * 3)), 4, open_=k, glow=.7 + .3 * math.sin(t * 2.4))
        if i == N('wal2'):
            u = eo(f.k(i, .15, .6))
            clipping(f, mix(1.9, 3.8, u), mix(1.0, 4.7, u), mix(1.2, 5.6, u), mix(20, -5, u) + math.sin(t) * .8)
        f.bloom(.4, 205)
        f.big(N('wal1'), 'SOMEBODY LOST THIS', 160, 130, GOLD, delay=.5)
    elif i == N('wal3'):
        street(f, (0, 5.4, 104))
        k = f.k(i, 1.2, .8)
        with f.world() as p:
            T.victim(p, -2.2, -.4, 6.0, arms=((-30 + 12 * k, 4), (-94, -88)))
            rich(p, mix(7, 2.6, f.k(i, .1, 1.1)), -.4, step=.6 * math.sin(t * 7) * (1 - f.k(i, .9, .3)), arms=((-28 * k - 70 * (1 - k), 6 * k - 60 * (1 - k)), (-94, -88)))
            wallet(p, mix(-.6, .7, k), 3.9, .26, 0)
            steerer(p, -5.0, -.3, arms=((-70 + 5 * math.sin(t * 4), 20), (-94, -88)))
        T.bubble(f, 1.4, 8.3, 'OH, THANK YOU!', f.k(i, 1.5, .25), size=60, tail=.8)
        f.bloom(.35, 205)
    elif i in (N('wal4'), N('wal5'), N('wal6')):
        cam = f.track([(N('wal4'), (-1.5, 6.4, 62)), (N('wal5'), (.4, 4.9, 112)), (N('wal6'), (1.2, 5.0, 100))], .9)
        cam[2] *= 1 + .012 * f.since(i)
        f.view(*cam)
        f.art(ranch(), tone=(1, 1, 1) if i == N('wal4') else (.62, .52, .6))
        with f.world() as p:
            for q in range(8):                                             # the fan of the wind pump
                with p.at(-20, 16, t * 60 + q * 45):
                    p.poly([(.3, -.1), (2.9, -.55), (2.9, .55)], '#24121a')
            p.line([(-20, 16), (-15.6, 16)], '#24121a', .2)
            p.poly([(-16.6, 16), (-14.6, 17.1), (-14.6, 14.9)], '#24121a')
            if i == N('wal4'):
                norfleet(p, -1.0, h=8.6, arms=((-62 + 4 * math.sin(t * 1.4), -34), (-100, -96)), glow=(1, .8, .5))
                wallet(p, 1.7, 5.1, .30, 8)
            else:
                no = f.k(N('wal5'), 1.6, .3)
                back = f.k(N('wal6'), .2, .5)
                norfleet(p, -2.0, arms=(mix2((-60, -30), (24, 78), no * (1 - back)), (-96, -90)), lean=-4 * no * (1 - back) + 3 * back)
                rich(p, 3.0, arms=((-24, 8 + 4 * math.sin(t * 3)), (-30, 4) if back > .5 else (-96, -90)))
                if i == N('wal5'):
                    T.bill(p, mix(1.2, .5, f.k(i, .4, .5)) + .5 * no, 4.7 + .1 * math.sin(t * 3), 1.9, 6)
                else:
                    for n in range(8):
                        u = eo(f.k(i, .5 + .16 * n, .3))
                        T.bill(p, .2 + .24 * n - .9, mix(3.0, 4.0 + .34 * n, u), 1.9, -14 + 5 * n, a=u)
        if i == N('wal5'):
            T.words(f, '100', mix(1.2, .5, f.k(i, .4, .5)) + .5 * no, 4.52 + .1 * math.sin(t * 3), .42, '#1d3a24', turn=6)
        f.bloom(.4, 196)
        f.big(N('wal4'), 'MR. NORFLEET', 160, 140, WHITE, sub='RANCHER, TEXAS', delay=.4)
        f.big(N('wal5'), '"NO, THANK YOU"', 160, 130, WHITE, delay=1.7)
        f.big(N('wal6'), '$100 INTO $800', 160, 150, GOLD, delay=1.6)
    elif i in (N('wal7'), N('wal8'), N('wal9')):                             # the sidewalk is cut open: a trap under the wallet
        cam = f.track([(N('wal7'), (0, -.4, 84)), (N('wal8'), (-2.0, -2.5, 98)), (N('wal9'), (.7, -1.6, 74))], .8)
        f.view(*cam)
        shut = f.k(N('wal9'), .55, .13)
        if f.since(N('wal9'), .55) > 0:
            f.shake(22 * math.exp(-5 * f.since(N('wal9'), .55)))
        backdrop(f, [(-12, '#120a0e'), (-1, '#3a2228'), (0, '#6a4a40'), (10, '#2a1a2a')], (0, 3, 11, (1, .84, .5), .45))
        down = f.k(N('wal7'), .3, .9)
        with f.world() as p:
            p.box(-30, -20, 30, -.0, p.shade(0, 0, 0, -9, [(0, '#2c1a1c'), (1, '#0c0608')]))
            for s in (-1, 1):
                p.box(s * 6.4 if s > 0 else -30, -1.1, 30 if s > 0 else -6.4, 0, '#a89a86', edge='#4a3e34', ew=.08)
            p.box(-6.4, -6.6 * down, 6.4, -.0, '#170c10', edge='#d8b070', ew=.12)
            p.lamp(0, -3, 7, (1, .5, .35), .4 * down)
            jaws(p, 0, -1.1, shut, 1.12)
            p.box(-.28, -4.6, .28, -1.4, '#7a828e', edge='#1c2028', ew=.05)          # the plate and its two levers
            wallet(p, 0, .15 + (.4 * shut), .62, 3, glow=.8)
            for s, on in ((-1, 0), (1, shut)):
                a = mix(12, -26, on) if s > 0 else 12 + 2 * math.sin(t * 6) * (i == N('wal8'))
                p.line([(0, -4.4), (s * 4.7, -4.4 + 4.7 * math.sin(math.radians(a)))], '#c2c9d2', .30)
                p.disc(s * 4.7, -4.4 + 4.7 * math.sin(math.radians(a)), .46, '#e0263c' if s < 0 else T.BRASS, edge='#1c1014', ew=.08)
            p.disc(0, -4.4, .5, '#565e6a', edge='#1c2028', ew=.08)
        for s, name, k in ((-1, 'GREED', N('wal8')), (1, 'HONESTY', N('wal9'))):
            on = f.k(k, .1, .3)
            f.tag(name, s * 4.7, -4.75 if s < 0 else -2.5, (RED if s < 0 else GOLD), on, 60, 'c')
        f.bloom(.5, 182)
        f.big(N('wal7'), 'LOOK UNDER IT', 160, 140, WHITE, delay=.2)
        f.big(N('wal8'), 'NOT THIS LEVER', 160, 130, RED, delay=.9)
        f.big(N('wal9'), 'YOUR GOOD SIDE', 160, 140, GOLD, delay=.8)
    else:
        lounge(f, i, t)


@functools.lru_cache(None)
def hotel():
    """A hotel lounge: palms, arches, a warm carpet."""
    def paint(p):
        p.box(-26, -8, 26, 22, p.shade(0, 22, 0, 0, [(0, '#3a1a22'), (1, '#8a4a3a')]))
        for x in np.arange(-24, 25, 12):
            pts = [(x - 4.4, 0), (x - 4.4, 9)] + [(x - 4.4 * math.cos(a), 9 + 5.2 * math.sin(a)) for a in np.linspace(0, math.pi, 24)] + [(x + 4.4, 0)]
            p.poly(pts, p.shade(0, 14, 0, 0, [(0, '#5a2a34'), (1, '#c8804c')]), edge=T.BRASS, ew=.18)
            for k in range(-3, 4):
                p.line([(x + k * 1.2, 0), (x + k * 1.2, 9 + 5.2 * math.sqrt(max(0, 1 - (k * 1.2 / 4.4) ** 2)))], '#3a1a22', .10)
            p.lamp(x, 7, 7, (1, .8, .45), .35)
        for x in (-18, -6, 6, 18):
            p.box(x - .9, 0, x + .9, 22, p.shade(x - .9, 0, x + .9, 0, [(0, '#d8b48a'), (.5, '#f3e0bc'), (1, '#a87a54')]), edge='#5a2f1a', ew=.06)
            p.box(x - 1.4, 0, x + 1.4, 1.2, '#c89a6c', edge='#5a2f1a', ew=.06)
        p.box(-26, -8, 26, 0, p.shade(0, 0, 0, -8, [(0, '#7a1f2c'), (1, '#2a0a12')]))
        p.line([(-26, -.35), (26, -.35)], T.BRASS, .14)
        for x0 in (-12.2, 12.4):                                           # palms
            p.poly([(x0 - .8, 0), (x0 + .8, 0), (x0 + 1.1, 1.8), (x0 - 1.1, 1.8)], '#3f7fa8', edge='#1d2a34', ew=.08)
            for a in np.linspace(15, 165, 9):
                r = math.radians(a)
                p.line(curve([(x0, 1.8), (x0 + 1.9 * math.cos(r), 1.8 + 3.6 * math.sin(r) + .8), (x0 + 3.7 * math.cos(r), 1.4 + 3.4 * math.sin(r))], 8, False), '#3f7a4c' if int(a) % 2 else '#5a9a54', .34)
    return Art(-26, -8, 26, 22, 34, paint, grain=.05, seed=9)


def armchair(p, x, face=1, tone='#1f6350'):
    with p.at(x, 0, 0, 1, sx=face):
        p.poly(curve([(-1.7, .4), (1.7, .4), (1.7, 1.9), (-.7, 1.9), (-1.0, 4.6), (-1.9, 4.6)], 5), tone, edge=T.tint(tone, .5), ew=.07)
        p.box(-1.4, 2.0, 1.75, 2.7, T.tint(tone, 1.25), edge=T.tint(tone, .5), ew=.06, r=.3)
        for u in (-1.4, 1.4):
            p.line([(u, .4), (u, 0)], '#2a130a', .22)


def lounge(f, i, t):
    """Two new friends in a hotel. One of them ties a thread."""
    last = i == N('wal11')
    f.view(*f.track([(N('wal10'), (0, 5.2, 92)), (N('wal11'), (0, 3.4, 112))], .9))
    f.art(hotel(), tone=(.86, .82, .84))
    if not last:
        hug = f.k(i, .5, .5)
        with f.world() as p:
            T.gent(p, 1.35, 0, 6.2, suit='#3b2a5a', tie='#e0263c', hat='fedora', hatc='#2a1c40', face=-1, vest='#d8b070', arms=((mix(-80, 8, hug), mix(-70, -6, hug)), (-60 + 5 * math.sin(t * 3), 10)))
            norfleet(p, -1.35, arms=((-66, -20), (-98, -92)), lean=2)
            p.line([(-26, 0), (26, 0)], '#2a0a12', .1)
        T.bubble(f, 3.6, 8.2, 'I OWE YOU, FRIEND', f.k(i, .8, .25), size=60, tail=-1.0)
        f.bloom(.45, 192)
        f.big(i, 'NOW HE OWES YOU', 150, 125, GOLD, delay=1.6)
        return
    with f.world() as p:
        p.disc(0, .05, 7, '#000000', .30, squash=.10)
        armchair(p, -3.9, 1)
        armchair(p, 3.9, -1, '#3b2a5a')
        T.gent(p, -3.7, .95, 6.0, suit='#c9a26a', tie='#8a3a24', hat='stetson', hatc='#a87a48', pants='#5a4630', hair='#b8a894', face=1, sit=True, arms=((-52, -4 + 5 * math.sin(t * 2)), (-60, -10)))
        T.gent(p, 3.7, .95, 6.0, suit='#3b2a5a', tie='#e0263c', hat='fedora', hatc='#2a1c40', face=-1, sit=True, vest='#d8b070', arms=((-50, 2 + 6 * math.sin(t * 2.6)), (-58, -8)))
        p.disc(0, 2.7, 1.35, '#c07a48', edge='#2a130a', ew=.06, squash=.16)
        p.line([(0, 2.6), (0, .1)], '#5a2f1a', .22)
        for x in (-.6, .6):                                                # coffee
            p.box(x - .26, 2.75, x + .26, 3.2, '#f6efe2', r=.08)
            for n in range(3):
                u = (t * .5 + n / 3 + x) % 1
                p.disc(x + .12 * math.sin(u * 8 + n), 3.3 + .9 * u, .08 + .13 * u, '#ffffff', .25 * (1 - u))
        k = f.k(i, .9, 1.2)                                                # the thread
        pts = curve([(-2.3, 1.05), (-1.3, .35), (0, .75 + .1 * math.sin(t * 2)), (1.3, .35), (2.3, 1.05)], 14, False)
        n = max(2, int(len(pts) * k))
        p.line(pts[::-1][:n], '#ff5a4c', .13)
        for q in pts[::-1][:n][::9]:
            p.lamp(q[0], q[1], .6, (1, .4, .3), .3)
    f.bloom(.5, 186)
    f.big(i, 'A THREAD YOU CAN\'T SEE', 150, 110, RED, delay=1.6)


# --- upstairs, and behind the scenery -----------------------------------------------------
def s_set(f, i0):
    i, t = f.i, f.t
    if i == N('set1'):                                                     # three men climb towards a glowing door
        k = f.k(i, .1, 2.0)
        f.view(mix(-1, 4.6, k), mix(7.5, 13.2, k), mix(56, 72, k))
        f.art(staircase())
        with f.world() as p:
            p.lamp(12, 17, 9, (1, .82, .45), .9)
            T.lamp(p, 0, 25, 4, swing=2 * math.sin(t * 1.4))
            s = math.sin(t * 7)
            for n, who in enumerate((T.victim, steerer, rich)):
                x = mix(-7.6, 5.9, k) - 0 - 2.7 * (n - 1)
                y = max(0, min(18, int((x + 8) / .9) + 1)) * .72 if x > -8 else 0
                who(p, x, y, 5.9, face=1, step=.5 * s * (-1) ** n * (k < .99), arms=((-86 + 16 * s, -60), (-94 - 16 * s, -86)))
        f.bloom(.55, 178)
        f.big(i, 'SECOND FLOOR', 150, 130, WHITE, delay=.4)
    elif i == N('set2'):
        k = f.k(i, 0, 3.4)
        exchange(f, (mix(-5, 3.4, k), 5.9, mix(82, 88, k)))
        with f.world() as p:
            T.desk(p, 0, 4.6)
            T.phone(p, 1.3, 2.5, 1.5)
            T.gent(p, -.6, 0, 5.8, suit='#4a2a3a', hat=None, face=1, arms=((-20, 40 + 4 * math.sin(t * 5)), (-80, -40)), vest='#d8b070')
            T.victim(p, -10.6, h=6.0, arms=((-70, -40), (-96, -90)))
            for n, x in enumerate((-5.0, 4.6)):                            # money in their hands
                for q in range(4):
                    T.bill(p, x + .22 * q, 4.55 + .10 * q + .12 * math.sin(t * 4 + n), 1.0, 20 + 14 * q)
        f.bloom(.55, 178)
        f.big(i, 'SO MUCH MONEY', 130, 110, GOLD, delay=1.6)
    elif i == N('set3'):
        k = f.k(i, .35, 1.2)
        exchange(f, (0, mix(6.6, 7.8, k), mix(66, 42, k)), apart=.40 * k, crew=(0, 1, 2, 3), cheer=1 - k, lamps=k < .2)
        with f.world() as p:
            T.desk(p, 0, 4.6)
            T.phone(p, 1.3, 2.5, 1.5)
            for s in (-1, 1):                                              # stage hands on the ropes
                b = math.sin(t * 5 + s)
                T.gent(p, s * 21.5, 0, 5.8, suit='#4a4038', hat='cap', face=-s, arms=((60 + 9 * b, 84), (40 - 9 * b, 80)), lean=-6)
                p.line([(s * 21.5 - s * 1.0, 17.4), (s * 21.5 - s * 1.0, 0)], '#d8c49a', .12)
        f.bloom(.55, 178)
        f.big(i, 'IT IS ALL SCENERY', 150, 130, GOLD, delay=.8)
    elif i == N('set4'):
        k = f.k(i, .9, 1.0)
        exchange(f, (0, 8.4, 88), roll=1 - k, crew=(), cage=False, lamps=False)
        with f.world() as p:
            for s in (-1, 1):
                p.line([(s * 5.2, 12), (s * 5.2, 10.9)], '#d8c49a', .1)
            pull = math.sin(t * 9) * (0 < k < 1)
            T.gent(p, 7.7, 2.6, 6.0, suit='#70352c', hat='cap', face=-1, arms=((58 + 12 * pull, 88), (40 - 12 * pull, 84)), lean=-4)
            p.line([(6.75, 11.6), (6.75, 6.2)], '#d8c49a', .11)
        f.bloom(.5, 184)
        f.big(i, 'PAINTED CLOTH', 330, 130, WHITE, delay=1.6)
    elif i == N('set5'):                                                   # the cashier writes whatever he likes
        f.view(0, 5.0, 104)
        backdrop(f, [(-2, '#0c1513'), (5, '#1c2c28'), (12, '#101a18')], (3, 7, 8, (1, .85, .55), .35))
        with f.world() as p:
            for y in (2.2, 4.2, 6.2, 8.2):
                p.line([(-10, y), (10, y)], '#39514a', .06)
        said = f.since(i)
        for n, (name, a, b) in enumerate((('BALDWIN', 114, 131), ('MEX. OIL', 174, 189), ('MIDWEST', 18, 20))):
            y = 6.55 - 2 * n
            T.words(f, name, -8.4, y, 1.35, '#f6ecd0', align='l')
            on = said > .55 + .55 * n
            T.words(f, str(a), 1.2, y, 1.35, '#8a9a92' if on else '#f6ecd0')
            if on:
                with f.world() as p:
                    p.line([(.1, y + .3), (2.4, y + .75)], '#ff5a4c', .16)
                T.words(f, str(b), 4.4, y + .05 * math.sin(t * 6), 1.55, '#ffd98a')
        n = min(2, max(0, int((said - .3) / .55)))
        with f.world() as p:
            x, y = 6.1 + .35 * math.sin(t * 13), 6.9 - 2 * n + .25 * math.cos(t * 17)
            p.line([(9.6, y - 2.6), (x + 1.0, y - .3)], '#6b3a2a', 1.15)
            p.line([(x + 1.35, y - .55), (x + .85, y - .2)], '#f6efe2', .95)
            p.disc(x + .5, y, .52, T.SKIN, edge=T.tint(T.SKIN, .66), ew=.05)
            p.line([(x + .3, y + .1), (x - .5, y + .35)], '#fbfaf2', .22)
        f.bloom(.4, 205)
        f.big(i, 'ANY PRICE HE LIKES', 150, 125, RED, delay=1.1)
    elif i == N('set6'):
        backstage(f, i, (mix(-2.6, -1.0, f.k(i, 0, 2.4)), 5.2, 84), people=False)
        with f.world() as p:
            for n, (x, suit, hat) in enumerate(((-7.6, '#4a2238', 'fedora'), (-4.9, '#6b2a30', 'boater'), (-2.2, '#3b2a5a', 'fedora'), (3.4, '#70352c', 'cap'))):
                b = math.sin(t * 2 + n * 1.7)
                up = f.k(i, .4 + .22 * n, .3)
                T.gent(p, x, 0, 5.9, suit=suit, hat=hat, face=1 if n < 2 else -1, arms=(mix2((-60, -10), (-22, 44 + 6 * b), up), (-94, -88)))
                script_page(p, x + (1.5 if n < 2 else -1.5), mix(3.0, 5.0, up) + .08 * b, .95, 6 * b)
        f.bloom(.55, 178)
        f.big(i, 'EXTRAS', 160, 150, WHITE, delay=.3)
    elif i == N('set7'):
        k = f.k(i, 0, 1.8)
        exchange(f, (mix(8.6, 10.9, k), 5.2, mix(96, 176, k)), crew=(), lamps=False)
        with f.world() as p:
            p.lamp(11.7, 4.6, 2.6, (.7, 1, .6), .45 + .2 * math.sin(t * 3))
        f.bloom(.5, 184)
        f.big(i, 'AND THE MONEY?', 150, 130, GOLD, delay=.3)
    elif i in (N('set8'), N('set9')):                                      # twelve bundles on the evidence table
        f.view(0, 3.2, 118 if i == N('set8') else 128)
        backdrop(f, [(-3, '#0e1a18'), (3, '#2f6d58'), (9, '#10201c')], (0, 6, 8, (1, .9, .65), .55))
        fall = f.k(N('set9'), .25, .5)
        with f.world() as p:
            p.box(-12, -6, 12, .9, p.shade(0, .9, 0, -4, [(0, '#7a4a2c'), (1, '#24120c')]))
            p.line([(-12, .9), (12, .9)], '#c08050', .12)
            for n in range(12):
                u = eo(f.k(N('set8'), .15 + .1 * n, .25))
                x, y = -5.0 + 3.3 * (n % 4) + (.35 if n // 4 == 1 else 0), 1.45 + .88 * (n // 4)
                T.bundle(p, x, y + 5 * (1 - u), 1.42) if u > 0 else None
            for s in (-1, 1):
                ranger(p, s * 7.0, -1.2, 6.6, -s, arms=((-40 + 4 * math.sin(t * 2 + s), 4), (-96, -90)))
        if i == N('set8'):
            v = int(135000 * eo(f.k(i, .2, 1.8)) / 1000) * 1000
            f.hud('ON THE LABELS', f'${v:,}', colour=GOLD)
        else:
            f.hud('REAL MONEY', f'${int(mix(135000, 1500, fall)):,}' if fall < 1 else '$1,500', 'ABOUT', colour=RED)
        f.bloom(.45, 192)
        f.big(N('set8'), '12 BUNDLES', 170, 130, WHITE, delay=.4)
        f.big(N('set9'), 'PEANUTS', 170, 140, RED, delay=.6) if False else None
    else:                                                                  # one bundle, cut in half
        k = f.k(i, .1, .6)
        f.view(0, 0, 118)
        backdrop(f, [(-5, '#0c1412'), (0, '#24564a'), (5, '#0e1a18')], (0, .3, 7, (1, .9, .6), .5))
        with f.world() as p:
            for s in (-1, 1):
                with p.at(s * mix(.05, 1.0, k), 0, -s * 5 * k):
                    x0, x1 = (0, 5.6) if s > 0 else (-5.6, 0)
                    for n in range(16):
                        y = -1.95 + n * .25
                        real = n in (0, 15)
                        w = .12 * math.sin(n * 7.3)
                        p.box(x0 + (w if s > 0 else 0) * 0, y, x1 + s * w, y + .22 + .04 * real, '#7cc06a' if real else ('#dfe6cf', '#cfd8bd')[n % 2], edge='#2d4a33' if real else '#8a9a78', ew=.04)
                    p.box(s * 2.0 - .6 if s > 0 else -2.6, -2.05, s * 2.0 + .6 if s > 0 else -1.4, 2.15, '#e9d7a8', .95, edge='#a98a4a', ew=.05)
            p.lamp(0, 2.0, 2.6, (.5, 1, .4), .35)
            p.lamp(0, -1.9, 2.6, (.5, 1, .4), .35)
        for text, y, d, tone in (('$100', 2.55, .15, GREEN), ('$100', -2.95, 1.05, GREEN), ('ONES', -.28, 1.9, WHITE)):
            a = f.k(i, d, .2)
            f.label(text, -4.6 if tone == GREEN else 4.4, y, 92 if tone == GREEN else 110, tone, a)
        f.bloom(.4, 205)


def ranger(p, x, y=0., h=6.1, face=1, **k):
    T.gent(p, x, y, h, suit='#3f6a52', tie='#24382c', hat='ranger', hatc='#8a7a4e', pants='#4e4a38', face=face, vest='#cfc79a', **k)


# --- why a crowd ----------------------------------------------------------------------------
@functools.lru_cache(None)
def tower():
    """A New York office block, 1969, with one lit window on the sixth floor."""
    def paint(p):
        p.box(-34, 0, 34, 80, p.shade(0, 80, 0, 0, [(0, '#3f6a8c'), (.6, '#9cc0c8'), (1, '#e8d8b8')]))
        r = np.random.default_rng(9)
        for x0, w, h, tone in ((-34, 15, 58, '#5a6472'), (-19.5, 7, 70, '#6e7684'), (12.5, 9, 66, '#6a7280'), (21, 13, 52, '#565e6c')):
            p.box(x0, 0, x0 + w, h, tone)
            for x in np.arange(x0 + .8, x0 + w - 1, 1.7):
                for y in np.arange(5, h - 2, 2.6):
                    p.box(x, y, x + 1.0, y + 1.6, '#ffe2a0' if r.random() < .12 else T.tint(tone, .68))
        p.box(-12.5, 0, 12.5, 62, p.shade(-12.5, 0, 12.5, 0, [(0, '#c9b49a'), (1, '#9a8672')]))
        for y in np.arange(9.4, 62, 7):
            p.box(-12.5, y - 1.0, 12.5, y - .5, '#8a7662')
            for x in (-9.6, -4.8, 0, 4.8, 9.6):
                p.box(x - 1.5, y, x + 1.5, y + 4.6, '#2a3440', edge='#efe2cc', ew=.2)
                p.box(x - 1.3, y + .2, x + 1.3, y + 4.4, p.shade(0, y + 4.4, 0, y, [(0, '#7fa4b8'), (1, '#46606e')]))
                p.line([(x - 1.3, y + 2.3), (x + 1.3, y + 2.3)], '#efe2cc', .14)
        p.box(-12.5, 0, 12.5, 7.8, '#6e5e50', edge='#4a3e34', ew=.1)
        for x in (-8.5, 0, 8.5):
            p.box(x - 3.2, .4, x + 3.2, 6.6, '#2a3440', edge='#d8c8ac', ew=.2)
            p.box(x - 2.9, .7, x + 2.9, 6.3, p.shade(0, 6, 0, 0, [(0, '#ffd88a'), (1, '#c87a3c')]))
    return Art(-34, 0, 34, 80, 24, paint, grain=.05, seed=4)


COATS = ('#c8643a', '#3f7f8c', '#d8a840', '#6a5a8c', '#8a4a4a', '#5a7a4c', '#40506c', '#b88a6a')


def walker(p, n, x, y, h=5.6, face=1, s=0., look=0., tone=None, a=1.):
    """A New Yorker. look 0..1 tips the head and the body back to stare up."""
    r = np.random.default_rng(n + 40)
    lady = r.random() < .45
    T.gent(p, x, y, h * (.93 if lady else 1), suit=tone or COATS[n % 8], tie=COATS[(n + 3) % 8], hat=None if r.random() < .7 else 'fedora', dress=lady, long_hair=lady, face=face, step=.75 * s, lean=-9 * look,
           arms=((-88 + 22 * s, -78 + 22 * s), (-92 - 22 * s, -84 - 22 * s)), hair=('#2b1a14', '#6a4424', '#1c1210', '#a87a44')[n % 4], a=a)


def new_york(f, cam):
    f.view(*cam)
    f.sky([(0, '#e8d8b8'), (50, '#9cc0c8'), (90, '#3f6a8c')])
    f.art(tower())
    with f.world() as p:
        sidewalk(p, 0, '#a8a49c')
        p.box(-1.3, 44.6, 1.3, 48.8, '#fff0b8')                            # the window
        p.lamp(0, 46.7, 7, (1, .9, .55), .7 + .15 * math.sin(f.t * 3))


def s_crowd(f, i0):
    i, t = f.i, f.t
    if i == N('cr1'):                                                      # pay day for the extras
        backstage(f, i, (1.0, 5.0, 90), people=False)
        with f.world() as p:
            T.gent(p, 5.0, 0, 6.2, suit='#24382f', tie=T.BRASS, hat='fedora', face=-1, arms=((-26, 6 + 9 * math.sin(t * 5)), (-90, -30)), vest='#d8b070')
            for n in range(5):
                x = 2.0 - 2.4 * n - .25 * ((t * 1.2) % 1)
                T.gent(p, x, 0, 5.6 + .3 * (n % 2), suit=('#4a2238', '#70352c', '#3b2a5a', '#6b2a30', '#40203e')[n], hat=('cap', 'fedora', 'boater', 'fedora', 'cap')[n], face=1, arms=((-24, 4), (-94, -88)))
            T.bill(p, 3.4 - .5 * abs(math.sin(t * 2.5)), 4.7, 1.2, 10)
        f.bloom(.5, 182)
        f.big(i, 'WHY PAY THEM?', 150, 140, WHITE, delay=.2)
    elif i in (N('cr2'), N('cr3'), N('cr4'), N('cr5')):
        cam = f.track([(N('cr2'), (0, 7.2, 58)), ((N('cr3'), .1), (-.6, 5.2, 118)), ((N('cr3'), 1.35), (0, 44.6, 74)), (N('cr4'), (0, 6.6, 66)), (N('cr5'), (0, 6.9, 56))], 1.0)
        new_york(f, cam)
        many = i == N('cr5')
        come = f.k(N('cr5'), .1, 1.0)
        with f.world() as p:
            looks = .42 if not many else .86
            for n in range(14):                                            # people walking past
                face = 1 if n % 2 else -1
                r = np.random.default_rng(n * 5 + 2)
                x = (r.random() * 46 + face * t * 2.6) % 46 - 23
                hit = i >= N('cr4') and ((n * 5) % 14) / 14 < looks and abs(x) < 15
                walker(p, n, x, -.1, face=face, s=math.sin(t * 6 + n) * (.5 if hit else 1), look=1. if hit else 0)
                if hit:
                    p.poly([(x - .34, 6.6), (x + .34, 6.6), (x, 7.4)], '#ffd23c', edge='#5a2f1a', ew=.06)
            if i >= N('cr2') and not many:                                 # the first actor
                k = f.k(N('cr2'), .6, .8)
                T.gent(p, mix(-9, 0, k), -.8, 6.1, suit=T.CON, hat='fedora', face=1, step=.7 * math.sin(t * 7) * (k < .98), lean=-12 * f.k(N('cr3'), .2, .4), arms=(mix2((-80, -70), (20, 112), f.k(N('cr3'), .3, .4)), (-96, -90)))
            for n in range(15 if many else 0):
                T.gent(p, mix(-24 if n % 2 else 24, -7.7 + 1.1 * n, come), -.8 - .35 * (n % 2), 5.7 + .25 * (n % 3), suit=('#5a2038', '#6b2a30', '#4a2238')[n % 3], hat=('fedora', 'cap', 'boater')[n % 3], face=1 if n % 2 else -1,
                       step=.7 * math.sin(t * 8 + n) * (come < .98), lean=-11 * come)
        f.bloom(.3, 214)
        f.big(N('cr2'), 'NEW YORK, 1969', 150, 140, WHITE, delay=.3)
        f.big(N('cr3'), 'ONE ACTOR', 150, 140, GOLD, delay=.2)
        if i >= N('cr4'):
            v = 42 * eo(f.k(N('cr4'), .2, 1.1)) if not many else mix(42, 86, eo(f.k(N('cr5'), .9, 1.0)))
            f.hud('LOOKED UP', f'{int(round(v))}%', '1 ACTOR' if not many else '15 ACTORS', colour=GOLD if not many else RED)
        f.big(N('cr5'), 'FIFTEEN ACTORS', 150, 120, WHITE, delay=.3)
    elif i in (N('cr6'), N('cr7')):
        oxford(f, i, t)
    elif i == N('cr8'):                                                    # one man, no scenery
        f.view(0, 5.0, 104)
        backdrop(f, [(-3, '#080509'), (0, '#1a0e16'), (12, '#050307')])
        with f.world() as p:
            T.spot(p, 0, 0, 16, 3.4, .5)
            steerer(p, -.2, h=6.0, arms=((-20 + 14 * math.sin(t * 5), 34 + 12 * math.sin(t * 5)), (-30 - 10 * math.sin(t * 4), 20)))
        T.bubble(f, 4.7, 7.4, 'TRUST ME.', f.k(i, .3, .25), size=74, tail=-2.2)
        f.bloom(.5, 180)
        f.big(i, 'ONE MAN', 150, 140, WHITE, delay=.1)
    else:                                                                  # and now the room arrives
        k = f.k(i, .1, 1.1)
        exchange(f, (0, 6.2, mix(74, 58, k)), apart=1 - k, roll=k, crew=(0, 1, 2, 3) if k > .5 else (), cage=k > .75, lamps=k > .8)
        with f.world() as p:
            T.spot(p, -.8, 0, 17, 2.8, .35 * (1 - k))
            T.desk(p, 0, 4.6)
            T.phone(p, 1.3, 2.5, 1.5)
            T.victim(p, -10.6, h=6.0, arms=((-60 + 5 * math.sin(t * 2), -10), (-96, -90)))
        f.bloom(.6, 176)
        f.big(i, 'A WHOLE WORLD', 150, 140, GOLD, delay=1.0)


@functools.lru_cache(None)
def spires():
    """Oxford in the rain-washed morning: honey stone, domes and pinnacles."""
    def paint(p):
        p.box(-34, -8, 34, 32, p.shade(0, 32, 0, 0, [(0, '#8fa4b4'), (.6, '#d8d0b8'), (1, '#efe0ba')]))
        r = np.random.default_rng(21)
        def spire(x, w, h, tone):
            p.box(x - w, 0, x + w, h, tone)
            p.poly([(x - w, h), (x + w, h), (x, h + 5.2 * w)], T.tint(tone, .92))
            for s in (-1, 1):
                p.poly([(x + s * w - .3, h), (x + s * w + .3, h), (x + s * w, h + 1.9)], tone)
            for y in np.arange(4, h - 1, 3):
                p.poly(curve([(x - w * .35, y), (x + w * .35, y), (x + w * .35, y + 1.5), (x, y + 2.1), (x - w * .35, y + 1.5)], 4), '#5a5448')
        for x, w, h in ((-28, 1.7, 13), (-15, 2.1, 17), (17, 1.9, 15), (29, 1.6, 12)):
            spire(x, w, h, '#c9b48a')
        p.box(-7.4, 0, 7.4, 10.5, '#d0b884', edge='#8a7650', ew=.1)          # the round library
        p.box(-5.6, 10.5, 5.6, 14, '#c4ab78', edge='#8a7650', ew=.1)
        p.poly([(-5.4, 14)] + [(-5.4 * math.cos(a), 14 + 5.0 * math.sin(a)) for a in np.linspace(0, math.pi, 30)] + [(5.4, 14)], '#8a9a94', edge='#5a6a64', ew=.1)
        p.box(-.9, 18.8, .9, 21.4, '#c4ab78')
        for x in np.arange(-6.4, 6.5, 1.6):
            p.box(x - .18, 3.6, x + .18, 10, '#efe0ba')
        for x0 in np.arange(-34, 34, 7.2):
            h = 5.2 + 2.2 * r.random()
            if abs(x0 + 3.5) > 8:
                p.box(x0, 0, x0 + 7, h, '#bfa674', edge='#8a7650', ew=.08)
                for u in (1.4, 3.5, 5.6):
                    p.box(x0 + u - .55, 1.4, x0 + u + .55, 3.6, '#4a463c', edge='#efe0ba', ew=.1)
        p.box(-34, -8, 34, 0, p.shade(0, 0, 0, -8, [(0, '#a89c84'), (1, '#4e483e')]))
        for _ in range(200):
            x, y = -34 + 68 * r.random(), -7.5 + 7.3 * r.random()
            p.disc(x, y, .34, '#8a7f6a', .5, squash=.4)
    return Art(-34, -8, 34, 32, 28, paint, grain=.05, seed=13)


def oxford(f, i, t):
    if i == N('cr6'):
        k = f.k(i, 0, 3.4)
        f.view(mix(-3, 2, k), 8.6, 54)
        f.art(spires())
        with f.world() as p:
            for n in range(9):
                face = 1 if n % 2 else -1
                r = np.random.default_rng(n * 9 + 5)
                x = (r.random() * 40 + face * t * 2.4) % 40 - 20
                hit = n in (2, 6)
                walker(p, n + 11, x, -.6 - .3 * (n % 3), face=face, s=math.sin(t * 6 + n), look=1. if hit else 0)
            for n in range(4):
                T.gent(p, -1.8 + 1.3 * n, -1.6, 5.9, suit=('#5a2038', '#6b2a30')[n % 2], hat=None, face=1 if n % 2 else -1, lean=-11)
        f.bloom(.25, 220)
        f.big(i, 'OXFORD: WEAKER', 150, 130, WHITE, delay=.7)
        return
    f.view(0, 4.6, 78)
    f.art(spires(), 0, -1, tone=(.42, .42, .48))
    grow = f.k(i, .15, 2.0)
    with f.world() as p:                                                   # steps: more actors, more heads
        for n, group in enumerate((1, 3, 5, 9, 15)):
            u = cl(grow * 5 - n)
            x, h = -9.2 + 4.6 * n, .8 + 1.15 * n
            p.box(x - 2.0, -4, x + 2.0, h * eo(u), p.shade(0, h, 0, -2, [(0, '#e2ab4b'), (1, '#6a3820')]), edge='#2a130a', ew=.06)
            if u > .6:
                for q in range(min(5, 1 + n)):
                    walker(p, q + 3 * n, x + (q - min(4, n) / 2) * .78, h, 3.2, face=1 if q % 2 else -1, look=1)
    for n, group in enumerate((1, 3, 5, 9, 15)):
        a = cl(grow * 5 - n - .4)
        T.words(f, str(group), -9.2 + 4.6 * n, -.05, 1.0, '#fff3cf', a)
    f.bloom(.4, 200)
    f.big(i, 'THE RULE HELD', 150, 140, GOLD, delay=1.2)


# --- the first win ------------------------------------------------------------------------
def counter(f, cam, light=1.):
    """The counter of the cashier, close: brass bars above, wood below. One unit is a foot, the counter top is y = 0."""
    f.view(*cam)
    backdrop(f, [(-6, '#24100a'), (0, '#4a2414'), (.1, '#1b5344'), (9, '#0e2c24')], (0, 4, 7, (1, .84, .5), .55 * light))
    with f.world() as p:
        for x in np.arange(-9, 10, 1.1):
            p.line([(x, .1), (x, 9)], '#26735c', .06, .5)


def bars(p, y=.2, gap=2.4, top=7.5, close=0.):
    for x in np.arange(-9.35, 9.6, .85):
        low = y if abs(x) > gap or close >= 1 else mix(4.0, y, close)
        p.line([(x, low), (x, top)], '#7a5520', .17)
        p.line([(x - .03, low), (x - .03, top)], '#f0c468', .07)


def slab(p):
    p.box(-12, -6, 12, -.45, p.shade(0, -.45, 0, -5, [(0, '#6a3820'), (1, '#24100a')]))
    for k in range(-2, 3):
        p.box(k * 4 - 1.7, -4.8, k * 4 + 1.7, -1.1, '#54290f', edge='#8a4d2a', ew=.08)
    p.box(-12, -.45, 12, .12, p.shade(0, .12, 0, -.45, [(0, '#d08a54'), (1, '#8a4d2a')]), edge='#2a130a', ew=.05)


def arm(p, x0, y0, x1, y1, sleeve=T.MARK, w=.92, fist=True):
    """A forearm reaching in from outside the picture, with a hand at its end."""
    d = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    p.line([(x0, y0), (x1 - ux * .95, y1 - uy * .95)], T.tint(sleeve, .55), w + .10)
    p.line([(x0, y0), (x1 - ux * .95, y1 - uy * .95)], sleeve, w)
    p.line([(x1 - ux * .98, y1 - uy * .98), (x1 - ux * .66, y1 - uy * .66)], '#f6efe2', w * .86)
    p.disc(x1 - ux * .18, y1 - uy * .18, .40, T.SKIN, edge=T.tint(T.SKIN, .62), ew=.05)
    if fist:
        for k in (-1, 0, 1):
            p.line([(x1, y1 + .20 * k), (x1 + ux * .36, y1 + .17 * k + uy * .3)], T.tint(T.SKIN, .62), .20)
            p.line([(x1, y1 + .20 * k), (x1 + ux * .36, y1 + .17 * k + uy * .3)], T.SKIN, .15)


def heap(p, x, y, k=1., s=.8, rows=(6, 5, 4, 2)):
    """A pile of bundles; k 0..1 lets them land one after another."""
    n, total = 0, sum(rows)
    for j, m in enumerate(rows):
        for c in range(m):
            u = eo(cl(k * total * 1.05 - n))
            n += 1
            if u > 0:
                T.bundle(p, x + (c - (m - 1) / 2) * 2.12 * s, y + (.42 + .50 * j) * s + 4 * (1 - u), s, turn=1.5 * math.sin(n * 5.1))


def s_win(f, i0):
    i, t = f.i, f.t
    if i in (N('win1'), N('win2')):
        a = f.k(N('win1'), .3, .8)
        b = f.k(N('win2'), .15, .7)
        counter(f, (0, mix(1.9, 2.1, b), 128 + 3 * f.since(i)))
        with f.world() as p:
            slab(p)
            bars(p)
            if i == N('win1'):
                x = mix(-6, -.5, a)
                T.bill(p, x + 1.0, .95 + .06 * math.sin(t * 3), 2.6, 5)
                arm(p, -9.5, -1.4, x - .3, .75)
            else:
                x = mix(2.4, -.6, b)
                for q in range(2):
                    T.bill(p, x - .4 + .45 * q, 1.0 + .5 * q, 2.6, 8 - 14 * q)
                arm(p, 9.5, 3.4, x + 1.2, 1.35, '#6b3a2a')
                arm(p, -9.5, -1.4, x - 1.8, .85)
        for q, (text, on) in enumerate((('20', i == N('win1')), ('20', i == N('win2')), ('20', i == N('win2')))):
            if on:
                xx = (mix(-6, -.5, a) + 1.0) if q == 0 else x - .4 + .45 * (q - 1)
                T.words(f, text, xx, (.95 + .06 * math.sin(t * 3) if q == 0 else 1.0 + .5 * (q - 1)) - .24, .62, '#1d3a24', turn=5 if q == 0 else 8 - 14 * (q - 1))
        f.bloom(.4, 200)
        f.big(N('win1'), '$20 IN', 160, 160, WHITE, delay=.6)
        f.big(N('win2'), '$40 OUT', 160, 160, GOLD, delay=.4)
    elif i == N('win3'):                                                   # a banknote on a fish hook, over the same lake
        f.view(0, 0, 100)
        backdrop(f, [(-6, '#0e2c34'), (-1.5, '#3d6a72'), (2.4, '#8fa8a0'), (2.5, '#f2c98c'), (6, '#5f93ab')], (0, 2.5, 7, (1, .9, .6), .4))
        with f.world() as p:
            for k in range(26):
                y = 2.3 - .28 * k
                q = math.sin(k * 7.1 + t * .8)
                p.line([(-9 + 5 * q, y), (-6 + 5 * q + k * .1, y)], '#fbe6b8', .06, .28)
                p.line([(4 + 4 * q, y - .1), (6.6 + 4 * q, y - .1)], '#fbe6b8', .06, .28)
            b = .16 * math.sin(t * 1.9)
            p.line(curve([(4.8, 6), (1.6, 4.2 + b), (.3, 2.6 + b)], 10, False), '#fff6dc', .06)
            p.line(curve([(.3, 2.6 + b), (.34, .4 + b), (.2, -1.5 + b), (-.8, -2.0 + b), (-1.25, -1.1 + b)], 9, False), '#c2c9d2', .24)
            p.poly([(-1.42, -1.2 + b), (-1.08, -1.2 + b), (-1.3, -.55 + b)], '#e8edf2')
            T.bill(p, -.1, -.4 + b, 3.9, -7 + 4 * math.sin(t * 1.4))
            p.line([(.33, .8 + b), (.32, .15 + b)], '#c2c9d2', .24)
            for n in range(3):                                             # something swims up
                q = f.k(i, .4 + .25 * n, 1.2)
                x, y = mix(-10, -4.6 + 1.2 * n, q), mix(-5.5, -2.4 - 1.05 * n, q)
                p.poly(curve([(x - 1.5, y), (x - .2, y + .52), (x + 1.3, y + .05), (x - .2, y - .48)], 8), ('#a8783a', '#8a5a3a', '#6a7a6a')[n], edge='#24120c', ew=.05)
                p.poly([(x - 1.3, y), (x - 2.1, y + .5 + .1 * math.sin(t * 9 + n)), (x - 2.1, y - .5)], ('#a8783a', '#8a5a3a', '#6a7a6a')[n])
                p.disc(x + .8, y + .12, .09, '#fff6dc')
        f.bloom(.35, 210)
        f.big(i, 'THE CONVINCER', 150, 150, GOLD, delay=.7)
    elif i == N('win4'):
        exchange(f, (mix(-1, 1, f.k(i, 0, 3)), 7.0, 104), crew=(0, 1, 2, 3), cheer=2.2)
        with f.world() as p:
            T.victim(p, -.4, h=5.9, arms=((58 + 9 * math.sin(t * 6), 82), (52 + 9 * math.sin(t * 6 + 1), 74)))
            for n in range(16):                                            # paper in the air
                r = np.random.default_rng(n)
                u = (r.random() + t * .35) % 1
                with p.at(-8 + 16 * r.random(), 11 - 9 * u, 360 * u + 90 * n):
                    p.box(-.16, -.10, .16, .10, T.PAPER, .9)
        f.bloom(.5, 182)
        f.hud('HIS WINNINGS', f'${int(75000 * eo(f.k(i, .9, 1.4)) / 250) * 250:,}', colour=GOLD, live=True)
        f.big(i, 'A BIG DAY', 170, 140, WHITE, delay=.4)
    elif i in (N('win5'), N('win6')):
        cam = f.track([(N('win5'), (0, 1.9, 112)), (N('win6'), (0, 2.7, 96))], .7)
        counter(f, cam, 1.2)
        no = f.k(N('win6'), .3, .3)
        with f.world() as p:
            slab(p)
            p.lamp(0, 1.5, 5.5, (.7, 1, .5), .35 + .1 * math.sin(t * 3))
            heap(p, 0, .12, 1 if i == N('win6') else f.k(i, 0, 1.1), .82)
            bars(p, gap=9.9)
            for s in (-1, 1) if i == N('win5') else ():
                arm(p, s * 10, -2.0, s * mix(8, 5.0, f.k(i, .5, .6)), .8)
            if no:                                                         # one raised finger
                q = .12 * math.sin(t * 9) * (no >= 1)
                arm(p, 5.4, 9.5, 4.3, 5.2 + 1.2 * (1 - no), '#6b3a2a', 1.25, fist=False)
                p.line([(4.25 + q, 4.7 + 1.2 * (1 - no)), (4.05 + q * 2, 3.5 + 1.2 * (1 - no))], T.tint(T.SKIN, .62), .42)
                p.line([(4.25 + q, 4.7 + 1.2 * (1 - no)), (4.05 + q * 2, 3.5 + 1.2 * (1 - no))], T.SKIN, .33)
        T.bubble(f, -4.2, 6.4, 'JUST ONE DETAIL, SIR', f.k(N('win6'), .5, .25), size=62, tail=1.0)
        f.bloom(.5, 190)
        f.big(N('win5'), '$75,000', 160, 160, GOLD, delay=.2)
    elif i == N('win7'):                                                   # the rule book
        f.view(0, 0, 100)
        backdrop(f, [(-6, '#24100a'), (0, '#6a3820'), (6, '#24100a')], (0, 1, 8, (1, .86, .55), .55))
        with f.world() as p:
            with p.at(0, -.3, -2 + .6 * math.sin(t)):
                p.box(-6.6, -4.1, 6.6, 4.1, '#1d3a34', edge='#0c1614', ew=.14, r=.3)
                for s in (-1, 1):
                    p.poly(curve([(0, -3.6), (s * 6.2, -3.8), (s * 6.2, 3.8), (0, 3.6)], 3), p.shade(0, 0, s * 6.2, 0, [(0, '#c9b890'), (.2, T.PAPER)]))
                    for n in range(9):
                        p.line([(s * .9, 2.6 - .68 * n), (s * (5.4 - 1.4 * (n % 3 == 1)), 2.6 - .68 * n)], '#8a7a5c', .07)
                p.line([(0, -3.6), (0, 3.6)], '#8a7a5c', .10)
        T.words(f, 'MEMBERS', -3.2, 1.0, 1.15, '#5a2038', turn=-2)
        T.words(f, 'PAY CASH', -3.2, -.5, 1.15, '#5a2038', turn=-2)
        stamp(f, 'ON CREDIT', 3.1, .2, 118, RED, f.k(i, .75, .16), -12)
        f.bloom(.35, 214)
        f.big(i, 'THE RULES', 130, 120, WHITE, delay=.1, until=i)
    elif i in (N('win8'), N('win9')):
        shut = f.k(N('win8'), .35, .3)
        k = f.k(N('win9'), 0, .7)
        counter(f, (mix(0, -.8, k), mix(2.6, 1.9, k), mix(104, 96, k)), .8)
        with f.world() as p:
            p.lamp(0, 1.5, 5, (.7, 1, .5), .30)
            heap(p, mix(0, 4.2, k), .12, 1, .72)
            slab(p)
            bars(p, close=shut, gap=9.9 if False else 3.2)
            if i == N('win8'):
                arm(p, -9.5, -2.2, mix(-3, -2.4, f.k(i, .9, .4)) + .1 * math.sin(t * 7), 1.0)
            if k:                                                          # his own case, wide open and empty
                x, y = -4.4, .15 + 3 * (1 - eo(k))
                p.poly([(x - 2.6, y + 1.3), (x + 2.6, y + 1.3), (x + 2.3, y + 3.9), (x - 2.3, y + 3.9)], '#7a4a2c', edge='#2a130a', ew=.1)
                p.poly([(x - 2.3, y + 1.5), (x + 2.3, y + 1.5), (x + 2.05, y + 3.6), (x - 2.05, y + 3.6)], '#3a1626')
                p.box(x - 2.6, y, x + 2.6, y + 1.4, '#8a5634', edge='#2a130a', ew=.1, r=.15)
                p.box(x - .5, y + .5, x + .5, y + .8, T.BRASS)
                for q in range(3):
                    a = t * 2 + q * 2.1
                    p.disc(x + 1.3 * math.cos(a), y + 2.6 + .5 * math.sin(a * 1.6), .07, '#f6efe2', .8)
        if k:
            f.hud('PROVE IT IN CASH', '$25,000', colour=RED, a=k)
        f.bloom(.45, 192)
        f.big(N('win8'), 'BEHIND BARS', 160, 140, RED, delay=.6)
        f.big(N('win9'), 'EMPTY', 170, 150, WHITE, delay=.6)
    else:                                                                  # what they say and what they never say
        cam = f.track([(N('win10'), (0, 5.3, 150)), (N('win11'), (-.6, 5.6, 112)), (N('win12'), (.4, 5.4, 124))], .7)
        f.view(*cam)
        backdrop(f, [(-2, '#1c0d16'), (5, '#24564a'), (12, '#0e2420')], (0, 6, 6, (1, .85, .5), .45))
        with f.world() as p:
            for x in np.arange(-10, 11, 1.1):
                p.line([(x, 0), (x, 12)], '#2f7a62', .05, .5)
            T.gent(p, -.2, -.2, 6.6, suit='#6b3a2a', vest='#f6efe2', tie='#1d3a34', hat='cap', hatc='#2f6d58', face=1,
                   arms=((-34 + 5 * math.sin(t * 2.4), 12 + (18 if i == N('win12') else 0)), (-60, -20)))
            for x in np.arange(-9.2, 9.6, 1.3):
                p.line([(x, 0), (x, 12)], '#7a5520', .15)
                p.line([(x - .02, 0), (x - .02, 12)], '#f0c468', .06)
        if i == N('win10'):
            T.bubble(f, 3.0, 7.7, '.  .  .', f.k(i, .4, .25), size=92, tail=-1.2)
        elif i == N('win11'):
            T.bubble(f, 3.4, 8.0, 'GIVE US YOUR MONEY', f.k(i, .25, .2), size=70, tail=-1.4)
            u = f.k(i, .95, .2)
            if u:
                (x0, y0), (x1, y1) = f.px(.5, 8.3), f.px(6.6, 7.6)
                c = f.s.c
                c.move_to(x0, y0)
                c.line_to(mix(x0, x1, u), mix(y0, y1, u))
                c.set_source_rgba(*col3(RED), 1)
                c.set_line_width(16)
                c.stroke()
        else:
            T.bubble(f, 3.5, 7.9, 'JUST SHOW US', f.k(i, .15, .25), tone='#ffd23c', size=96, tail=-1.4)
        f.bloom(.45, 192)
        f.big(N('win10'), 'LISTEN', 150, 140, WHITE, delay=.1)
        f.big(N('win11'), 'NEVER SAID', 150, 130, RED, delay=1.1)


# --- the ocean ------------------------------------------------------------------------------
def night_sea(f, cam, moon=(9, 15), dawn=0.):
    f.view(*cam)
    f.sky([(0, mix_hex('#2a4468', '#c87a5a', dawn)), (14, mix_hex('#16264a', '#6a5a86', dawn)), (40, mix_hex('#070c1c', '#24305a', dawn))], .8)
    mx, my = moon
    with f.world() as p:
        p.lamp(mx, my, 15, (.75, .85, 1), .40)
        p.disc(mx, my, 2.5, '#f3f0dc')
        for x, y, r in ((-.7, .5, .55), (.8, -.4, .7), (.1, -1.2, .4), (.5, 1.1, .35)):
            p.disc(mx + x, my + y, r, '#d8d4c0')


def swell(p, f, y0, amp, tone, crest, phase, x0=-60, x1=60, deep=-40, speed=1.):
    xs = np.arange(x0, x1 + .5, .5)
    ys = [y0 + amp * (.6 * math.sin(x * .42 + phase + f.t * speed) + .4 * math.sin(x * .93 - f.t * speed * 1.4 + phase * 2)) for x in xs]
    p.poly([(x0, deep)] + list(zip(xs, ys)) + [(x1, deep)], tone)
    p.line(list(zip(xs, ys)), crest, .10, .8)


def glitter(p, f, mx, y0, y1, n=60, seed=3, tone='#f3f0dc'):
    r = np.random.default_rng(seed)
    for u, v, w in r.random((n, 3)):
        y = mix(y0, y1, v ** 1.4)
        x = mx + (u - .5) * (3 + 9 * v) + .5 * math.sin(f.t * 1.4 + 20 * w)
        p.line([(x, y), (x + .5 + 1.5 * w, y)], tone, .09, .35 + .55 * abs(math.sin(f.t * 2.2 + 30 * w)))


@functools.lru_cache(None)
def liner(cut=False):
    """An ocean steamer from the side. cut opens the hull around one cabin, and shows engine room and holds."""
    def paint(p):
        hull = [(-21, 4.2), (-19.4, -1.6), (17.5, -1.6), (22, 5.0), (20, 4.4), (-18, 3.6)]
        p.poly(hull, p.shade(0, 4.6, 0, -1.6, [(0, '#1f2434'), (.72, '#141826'), (.73, '#7a2230'), (1, '#4a1220')]), edge='#080a12', ew=.08)
        p.line([(-20.6, 3.3), (21, 4.0)], '#e8d8b0', .16)
        p.box(-14.5, 3.8, 14.0, 6.0, p.shade(0, 6, 0, 3.8, [(0, '#f3ead2'), (1, '#b8b09a')]), edge='#4a4a58', ew=.05)
        p.box(-11.5, 6.0, 10.5, 7.8, p.shade(0, 7.8, 0, 6, [(0, '#f3ead2'), (1, '#c4bca6')]), edge='#4a4a58', ew=.05)
        p.box(6.0, 7.8, 9.6, 9.3, '#e6dcc4', edge='#4a4a58', ew=.05)
        r = np.random.default_rng(1)
        for y, a, b in ((4.9, -13.8, 13.6), (6.9, -10.8, 10.2)):
            for x in np.arange(a, b, .95):
                p.disc(x, y, .20, '#ffd98a' if r.random() < .75 else '#3a4258', edge='#4a4a58', ew=.04)
        for x in np.arange(-18.4, 18, 1.3):
            p.disc(x, 1.9, .17, '#ffd98a' if r.random() < .5 else '#3a4258')
        for x in (-7, -1, 5):                                              # funnels
            p.poly([(x - 1.1, 7.8), (x + 1.1, 7.8), (x + .75, 13.2), (x - 1.45, 13.2)], p.shade(x - 1.2, 0, x + 1.2, 0, [(0, '#c86a34'), (.4, '#f0a058'), (1, '#8a3f20')]), edge='#2a130a', ew=.05)
            p.poly([(x + .82, 12.0), (x - 1.38, 12.0), (x - 1.45, 13.2), (x + .75, 13.2)], '#1a1a22')
        for x in (-16, 16):                                                # masts
            p.line([(x, 4), (x - .8, 16)], '#8a6a44', .20)
        p.line([(-16.8, 16), (15.2, 16)], '#c9b48a', .05)
        for x in np.arange(-10, 9, 3.4):                                   # lifeboats
            p.poly(curve([(x - 1, 8.3), (x + 1, 8.3), (x + .75, 7.85), (x - .75, 7.85)], 4), '#f6efe2', edge='#4a4a58', ew=.05)
        if cut:
            p.poly([(-13, -1.2), (13.4, -1.2), (14.2, 3.4), (-13.8, 3.4)], '#1a0e10', edge='#d8b070', ew=.14)
            for x in (-6.4, 6.4):
                p.box(x - .12, -1.2, x + .12, 3.4, '#d8b070')
            p.box(-6.2, -1.1, 6.2, 3.3, p.shade(0, 3.3, 0, -1.1, [(0, '#6a4630'), (1, '#8a5a3a')]))
            for x in np.arange(-6, 6.2, .8):
                p.line([(x, -1.1), (x, 3.3)], '#5a3a26', .04)
            for k in range(3):                                             # cargo and boilers
                p.box(-12.6 + 2 * k, -1.1, -10.9 + 2 * k, .5, '#7a5a34', edge='#3a2614', ew=.06)
                p.disc(8.2 + 2.0 * k, .3, 1.0, '#5a6270', edge='#1a1e28', ew=.10)
                p.disc(8.2 + 2.0 * k, -.1, .38, '#ff9a40')
    return Art(-23, -2, 23, 17, 44 if cut else 34, paint, grain=.04, seed=3)


def sail(f, x, y, turn=0., cut=False, flip=False):
    f.art(liner(cut), x, y, turn)


def cabin_bed(p, x, s=1.):
    p.box(x - 1.9 * s, 0, x + 1.9 * s, .75 * s, '#5a2f1a', edge='#2a130a', ew=.04)
    p.box(x - 1.8 * s, .75 * s, x + 1.8 * s, 1.1 * s, '#e8dcc0', edge='#8a7a5c', ew=.03, r=.1)


def s_sea(f, i0):
    i, t = f.i, f.t
    if i == N('sea1'):
        k = f.k(i, .2, 2.4)
        exchange(f, (mix(-4, -9.4, k), 5.2, mix(78, 100, k)), crew=(0, 1), cheer=.4)
        with f.world() as p:
            op = f.k(i, .5, .6)
            p.box(-13.9, 0, -9.9, 8.6, '#fff3cf', op)                      # the door stands open
            p.lamp(-11.9, 4.4, 8, (1, .93, .7), .8 * op)
            p.poly([(-13.9, 0), (-9.9, 0), (-6.8, -.5), (-15.5, -.5)], (1, .9, .6), .5 * op)
            p.box(-14.4, 0, -13.7, 8.6, '#6a3820', op, edge='#2a130a', ew=.06)
            T.victim(p, mix(-7.4, -11.7, k), h=mix(5.9, 5.5, k), face=-1, step=.6 * math.sin(t * 7) * (k < .98))
            steerer(p, -6.0, face=-1, arms=((30 + 16 * math.sin(t * 6), 74 + 16 * math.sin(t * 6)), (-96, -90)))
        f.bloom(.6, 176)
        f.big(i, 'THEY LET HIM GO', 150, 140, GOLD, delay=1.0)
    elif i in (N('sea2'), N('sea8')):
        home = i == N('sea2')
        u = f.k(i, 0, 3.6)
        if home:
            night_sea(f, (0, 6.4, 40))
            with f.world() as p:
                glitter(p, f, 9, .5, -9)
                swell(p, f, .6, .35, '#1f3a5c', '#5f86a8', 1)
            sail(f, mix(-6, 1.5, u), 1.2 + .2 * math.sin(t), .5 * math.sin(t * .8))
            for q in (-7, -1, 5):
                f.puffs(mix(-6, 1.5, u) + q - .4, 14.6, 16, 6, 1.0, 1.4, '#8a93a8', .28, .25, drift=-9, seed=int(q + 9))
            with f.world() as p:
                swell(p, f, -.8, .5, '#16304e', '#7fa4c0', 2.2)
                glitter(p, f, 9, -1.4, -9, 40, 8)
                swell(p, f, -4.2, .8, '#0e2038', '#4a6c8c', 4.1)
            f.bloom(.5, 180)
            f.big(i, 'HOME TO ENGLAND', 150, 130, WHITE, delay=.5)
        else:                                                              # the same sea at dawn, his case bigger than the ship
            night_sea(f, (0, 6.4, 42), (-9, 13), .85)
            with f.world() as p:
                p.lamp(12, 1.5, 17, (1, .62, .35), .75)
                swell(p, f, .6, .35, '#5a5068', '#e8a878', 1)
            with f.world() as p:                                           # seen from behind the rail: Gray and his savings
                swell(p, f, -.8, .5, '#3a3a58', '#d89070', 2.2)
                glitter(p, f, 12, .2, -6, 46, 8, '#ffcf9a')
                p.box(-30, -14, 30, -2.6, p.shade(0, -2.6, 0, -9, [(0, '#a8784c'), (1, '#3a2014')]))
                for x in np.arange(-26, 27, 3.2):
                    p.line([(x, -2.6), (x, 2.2)], '#f3ead2', .22)
                for y in (-.8, .8):
                    p.line([(-30, y), (30, y)], '#f3ead2', .10)
                p.line([(-30, 2.3), (30, 2.3)], '#d8a068', .45)
                b = .10 * math.sin(t * 1.2)
                T.victim(p, -3.2, -3.4 + b, 9.6, face=1, arms=((-62, -34), (-98, -92)))
                x, y = 3.6, -3.4 + b
                p.lamp(x, y + 2, 6, (.8, 1, .5), .35 + .1 * math.sin(t * 3))
                p.box(x - 3.0, y, x + 3.0, y + 3.9, p.shade(0, y + 3.9, 0, y, [(0, '#a8683c'), (1, '#5a2f1a')]), edge='#24100a', ew=.12, r=.35)
                p.line(curve([(x - .9, y + 3.9), (x - .7, y + 4.9), (x + .7, y + 4.9), (x + .9, y + 3.9)], 6, False), '#24100a', .30)
                for q in (-2.1, 2.1):
                    p.box(x + q - .26, y, x + q + .26, y + 3.9, '#3a1c10')
                    p.box(x + q - .34, y + 2.0, x + q + .34, y + 2.6, T.BRASS)
            T.words(f, '$25,000', 3.6, -2.0 + .10 * math.sin(t * 1.2), 1.25, '#ffe9b4')
            f.bloom(.5, 186)
            f.big(i, 'AND HE SAILED BACK', 150, 130, RED, delay=.9)
    elif i in (N('sea3'), N('sea6'), N('sea7')):                            # the ship is cut open: one man in one cabin
        dream = i == N('sea7')
        cam = f.track([(N('sea3'), (0, 2.6, 88)), (N('sea6'), (-.6, 1.6, 132)), (N('sea7'), (0, 3.0, 104))], .9)
        night_sea(f, cam, (14, 13))
        with f.world() as p:
            swell(p, f, .2, .3, '#1f3a5c', '#5f86a8', 1)
        b = .15 * math.sin(t)
        f.art(liner(True), 0, .4 + b)
        with f.world() as p:
            floor = -.7 + b
            p.lamp(0, 2.6 + b, 4.6, (1, .8, .45), .62)
            with p.at(-3.9, floor, 0, 1):
                cabin_bed(p, 0)
            p.box(1.6, floor + 1.15, 4.6, floor + 1.32, '#8a5634', edge='#2a130a', ew=.03)   # small table
            p.line([(3.1, floor + 1.15), (3.1, floor)], '#5a2f1a', .14)
            p.disc(5.3, floor + 2.6, .55, '#16264a', edge=T.BRASS, ew=.13)
            T.victim(p, .35, floor - .05, 3.4, hat=None, sit=True, arms=((-48, -8 + 3 * math.sin(t * 1.5)), (-60, -12)))
            p.box(-.25, floor, .75, floor + .92, '#5a2f1a', edge='#2a130a', ew=.03)
            if i == N('sea3'):                                             # days on the calendar
                for n in range(8):
                    a = f.k(i, .3 + .2 * n, .12)
                    x = -2.4 + .36 * n
                    p.box(x, floor + 2.55, x + .3, floor + 2.95, T.PAPER, edge='#8a7a5c', ew=.02)
                    p.line([(x + .04, floor + 2.6), (x + .26, floor + 2.9)], '#c8102c', .05, a)
            if i == N('sea6'):                                             # a scale that does not look right to anybody else
                for q, n in ((1.9, 1), (3.5, 3)):
                    for j in range(n):
                        T.bundle(p, q + .35, floor + 1.52 + .22 * j, .42)
            if dream:
                k = eo(f.k(i, .3, .8))
                for q, r in ((1.3, .16), (1.7, .28), (2.3, .45)):
                    p.disc(q, floor + 3.0 + (q - 1.3) * 1.2, r * k, '#f3ead2', .92)
                p.poly(curve([(-4.6, 6.1 + b), (-5.4, 7.8 + b), (-3.2, 9.3 + b), (0, 9.6 + b), (3.6, 9.4 + b), (5.6, 7.9 + b), (4.8, 5.9 + b), (1.8, 5.2 + b), (-2, 5.1 + b)], 9), '#f3ead2', .94 * k, edge='#b8b09a', ew=.06)
                if k > .5:
                    p.lamp(0, 7, 4.5, (.75, 1, .5), .4)
                    heap(p, 0, 5.6 + b, f.k(i, .6, .9), .62, (6, 5, 3))
        with f.world() as p:
            swell(p, f, -1.7, .35, '#16304e', '#7fa4c0', 2.2)
        if dream:
            stamp(f, 'MINE', 0, 7.0, 130, RED, f.k(i, 1.6, .16), -10)
        f.bloom(.5, 182)
        f.big(N('sea3'), 'ALL ALONE', 150, 140, WHITE, delay=.4)
        f.big(N('sea6'), 'NOT A RISK. A PICKUP.', 150, 120, GOLD, delay=1.3)
    elif i == N('sea4'):                                                   # an English harbour: two lit doors
        f.view(mix(-1.5, 1.5, f.k(i, 0, 3)), 5.6, 78)
        f.sky([(0, '#5a6a7c'), (12, '#34445c'), (30, '#141c30')])
        with f.world() as p:
            for n, x in enumerate(np.arange(-18, 19, 5.2)):
                h = 9 + 2.4 * ((n * 7) % 3)
                p.box(x, 0, x + 5.1, h, ('#4a4450', '#574a4a', '#3f4656')[n % 3], edge='#22242e', ew=.06)
                p.poly([(x - .2, h), (x + 5.3, h), (x + 2.55, h + 2.4)], '#2c2a36')
            p.box(-40, -20, 40, 0, p.shade(0, 0, 0, -6, [(0, '#5a5a62'), (1, '#1a1c26')]))
            for s, tone in ((-1, '#8a3a2c'), (1, '#2f4a6a')):
                x = s * 5.4
                p.box(x - 2.9, 0, x + 2.9, 8.4, tone, edge='#1a1c26', ew=.1)
                p.box(x - 1.3, 0, x + 1.3, 5.2, '#ffd98a', edge='#f0e2c2', ew=.18)
                p.lamp(x, 3, 6, (1, .8, .45), .6)
                p.poly([(x - 1.3, 0), (x + 1.3, 0), (x + 2.6, -2.2), (x - 2.6, -2.2)], (1, .82, .5), .35)
            T.gent(p, -5.4, 0, 4.8, suit='#6a4a34', hat=None, face=1, arms=((20 + 14 * math.sin(t * 5), 74), (-96, -90)))
            T.victim(p, .2, -1.6, 6.4, arms=((-88, -76), (-94, -86)), face=1 if math.sin(t * 2.2) > 0 else -1)
        T.words(f, 'A FRIEND', -5.4, 6.4, 1.15, '#ffe9b4')
        T.words(f, 'A BANK', 5.4, 6.4, 1.15, '#ffe9b4')
        f.rain(90, 26, .05, '#b8c8dc', 14, -6, -16, 16, .35, slant=-.12)
        f.bloom(.5, 182)
        f.big(i, 'TWO OPEN DOORS', 150, 130, WHITE, delay=.4)
    else:                                                                  # sea5: the gang waits
        exchange(f, (mix(2, 0, f.k(i, 0, 2)), 5.4, 92), crew=(), light=.45, jump=0)
        with f.world() as p:
            T.desk(p, 0, 4.6)
            T.phone(p, 1.3, 2.5, 1.5)
            for n, (x, suit, hat) in enumerate(((-6.4, '#6d2236', 'fedora'), (-3.6, '#3b2a5a', 'fedora'), (4.4, '#70352c', 'cap'))):
                T.gent(p, x, 0, 5.8, suit=suit, hat=hat, face=1 if x < 0 else -1, arms=((-40, 60 + 3 * math.sin(t * 3 + n)), (-70, -10)), lean=2)
            p.disc(0, 8.0, 1.75, '#f6efe2', edge=T.BRASS, ew=.26)          # the clock
            for h in range(12):
                a = math.radians(30 * h)
                p.line([(1.35 * math.cos(a), 8 + 1.35 * math.sin(a)), (1.55 * math.cos(a), 8 + 1.55 * math.sin(a))], '#2a130a', .07)
            for a, w, n in ((-t * 160, .10, 1.25), (-t * 14 + 60, .15, .85)):
                p.line([(0, 8), (n * math.cos(math.radians(a)), 8 + n * math.sin(math.radians(a)))], '#2a130a', w)
        f.bloom(.5, 184)
        f.big(i, 'WHY RISK IT?', 150, 140, GOLD, delay=.2)


# --- the mugs ---------------------------------------------------------------------------------
def mug(p, x, y, s=1., tone='#d8573c', turn=0., steam=None, shine=True):
    with p.at(x, y, turn, s):
        p.line(curve([(1.05, 1.75), (1.95, 1.7), (1.95, .65), (1.0, .55)], 8, False), T.tint(tone, .72), .34)
        p.poly([(-1.1, .0), (1.1, .0), (1.2, 2.3), (-1.2, 2.3)], p.shade(-1.2, 0, 1.2, 0, [(0, T.tint(tone, .7)), (.35, T.tint(tone, 1.18)), (1, T.tint(tone, .62))]), edge=T.tint(tone, .4), ew=.05)
        p.disc(0, 2.3, 1.2, T.tint(tone, .55), squash=.20)
        p.disc(0, 2.26, 1.0, '#3a1c10', squash=.18)
        if shine:
            p.line([(-.7, .4), (-.76, 1.9)], '#ffffff', .12, .45)
    if steam is not None:
        for n in range(5):
            u = (steam * .4 + n / 5) % 1
            p.disc(x + s * (.4 * math.sin(u * 7 + n * 2)), y + s * (2.5 + 1.8 * u), s * (.14 + .28 * u), '#ffffff', .20 * (1 - u))


def tagged(f, text, x, y, size, turn=0., tone='#f6efe2', ink='#3a1c22', a=1.):
    """A price tag on a string."""
    with f.world() as p:
        with p.at(x, y, turn):
            w = size * (.62 * len(text) + .8)
            p.poly([(-w / 2, 0), (-w / 2 + size * .4, size * .68), (w / 2, size * .68), (w / 2, -size * .68), (-w / 2 + size * .4, -size * .68)], tone, a, edge='#5a4634', ew=.05)
            p.disc(-w / 2 + size * .36, 0, size * .12, '#5a4634', a)
    T.words(f, text, x + size * .16, y - size * .37, size, ink, a, turn=turn)


def s_mug(f, i0):
    i, t = f.i, f.t
    lab = [(-4, '#16323a'), (2, '#2f6a72'), (9, '#0e2228')]
    if i == N('mug1'):
        f.view(mix(-2, 2, f.k(i, 0, 3)), 4.4, 88)
        backdrop(f, lab, (0, 6, 9, (1, .95, .8), .45))
        with f.world() as p:
            for x in (-12, -4, 4, 12):
                p.box(x - 2.4, 5.4, x + 2.4, 9.4, '#cfe3e0', .22, edge='#e8f2ee', ew=.08)
            p.box(-30, -14, 30, 0, p.shade(0, 0, 0, -7, [(0, '#4a5a5c'), (1, '#10191c')]))
            for n in range(6):
                x = -10.6 + 4.2 * n
                walker(p, n + 20, x, 0, 5.8, face=1 if n % 2 else -1)
            p.box(-30, -.4, 30, 2.4, p.shade(0, 2.4, 0, 0, [(0, '#d8b48a'), (1, '#6a4a30')]), edge='#3a2414', ew=.06)
            for n in range(6):
                u = eo(f.k(i, .4 + .18 * n, .3))
                if u:
                    mug(p, -9.6 + 4.2 * n, 2.4 + 2.5 * (1 - u), .62, steam=t + n)
        f.bloom(.35, 214)
        f.big(i, 'KEEP IT. IT IS YOURS.', 140, 110, WHITE, delay=.9)
    elif i in (N('mug2'), N('mug3')):
        own = i == N('mug2')
        f.view(0, 1.6, 122 + 3 * f.since(i))
        backdrop(f, lab if own else [(-4, '#2a1c3a'), (2, '#5a4a7a'), (9, '#150e20')], (-1.5, 2, 7, (1, .9, .65), .5))
        with f.world() as p:
            p.box(-20, -10, 20, -.9, p.shade(0, -.9, 0, -5, [(0, '#c89a6c'), (1, '#3a2414')]))
            if own:
                for s in (-1, 1):                                          # it sits between his own hands
                    arm(p, -2.4 + s * 6.4, -5.5, -2.4 + s * 2.2, .7, '#3f7f8c', 1.3)
                p.lamp(-2.4, 1.2, 4.2, (1, .8, .4), .45 + .1 * math.sin(t * 3))
            mug(p, -2.4, -.9, 1.6, steam=t if own else None)
            if not own:
                p.box(-5.6, -.9, .9, 4.7, '#bfe0e8', .20, edge='#e8f6fa', ew=.12)
                p.line([(-4.8, .4), (-3.4, 3.9)], '#ffffff', .22, .4)
        u = eo(f.k(i, .9, .35))
        tagged(f, 'ABOUT $7' if own else 'UNDER $3', mix(8, 4.1, u), 1.6 + .08 * math.sin(t * 2), 1.15, 5 * math.sin(t * 1.5), '#ffd23c' if own else '#cfe3ec', a=cl(u * 2))
        f.bloom(.4, 206)
        f.big(i, 'SELL YOURS?' if own else 'BUY ONE?', 150, 140, GOLD if own else SKY, delay=.2)
    elif i == N('mug4'):
        f.view(0, 1.9, 104)
        backdrop(f, [(-5, '#10191c'), (2, '#3a4a5a'), (9, '#0c1218')], (0, 3, 8, (1, .9, .7), .35))
        with f.world() as p:
            p.box(-20, -10, 20, -.9, p.shade(0, -.9, 0, -5, [(0, '#c89a6c'), (1, '#3a2414')]))
            p.lamp(-4.3, 1, 4.6, (1, .75, .3), .75 + .1 * math.sin(t * 3))
            mug(p, -4.3, -.9, 1.35, steam=t)
            mug(p, 3.7, -.9, 1.35)
            p.line([(0, -.8), (0, 5.4)], '#f6efe2', .08, .6, dash=[.3, .3])
        tagged(f, '$7', -4.4, 4.5, 1.1, 3 * math.sin(t * 2), '#ffd23c')
        tagged(f, '$3', 3.7, 4.5, 1.1, -3 * math.sin(t * 2), '#cfe3ec')
        f.bloom(.4, 206)
        stamp(f, 'THEIRS', -4.3, .3, 92, RED, f.k(i, 1.1, .16), -9)
        f.big(i, 'THE SAME MUG', 130, 120, WHITE, delay=.1)
    else:                                                                  # professors argue, the mug swings back
        f.view(0, 4.6, 90)
        backdrop(f, [(-4, '#1a1410'), (4, '#5a3a28'), (12, '#1c120c')], (0, 7, 9, (1, .85, .55), .55))
        a = 32 * math.sin(t * 2.1)
        with f.world() as p:
            for x in np.arange(-13, 14, 2.6):                              # book shelves
                for y in (6.2, 8.6):
                    r = np.random.default_rng(int(200 + x * 10 + y))
                    for q in range(6):
                        p.box(x + .4 * q, y, x + .4 * q + .34, y + 1.3 + .5 * r.random(), COATS[int(r.random() * 8)], .55)
                    p.box(x - .1, y - .2, x + 2.6, y, '#3a2014')
            p.box(-30, -14, 30, 0, p.shade(0, 0, 0, -6, [(0, '#6a4630'), (1, '#1a100a')]))
            for n, x in enumerate((-8.4, -5.4, 5.4, 8.4)):
                b = math.sin(t * (4 + n * .6) + n)
                T.gent(p, x, 0, 6.0, suit=('#5a5a4a', '#4a4a62', '#6a4a3a', '#3f5a5a')[n], hat=None, hair=('#d8d4cc', '#8a8a8a', '#3a2418', '#c9c4bc')[n], face=1 if x < 0 else -1, arms=((-10 + 22 * b, 30 + 26 * b), (-60, 10 - 16 * b)))
            r = math.radians(a)
            px, py = 0, 11.5
            x, y = px + 7.4 * math.sin(r), py - 7.4 * math.cos(r)
            p.line([(px, py), (x, y)], '#d8c49a', .12)
            mug(p, x - 1.2 * math.sin(-r) * 0, y - 2.6, 1.05, turn=a * .5)
        T.bubble(f, -7.4, 7.5, 'WHY?', f.k(i, .2, .2), size=60, tail=-.3)
        T.bubble(f, 7.4, 7.5, 'NO, WHY?', f.k(i, .8, .2), size=60, tail=.3)
        f.bloom(.4, 200)
        f.big(i, 'IT KEEPS COMING BACK', 130, 110, GOLD, delay=1.7)


SHOTS = [(k, fn) for k, fn in (('open1', 's_open'), ('gray1', 's_gray'), ('hat1', 's_hat'), ('wal1', 's_wallet'), ('set1', 's_set'), ('cr1', 's_crowd'), ('win1', 's_win'), ('sea1', 's_sea'), ('mug1', 's_mug'), ('sea6', 's_sea'),
                               ('mis1', 's_mistake'), ('cool1', 's_cool'), ('lit1', 's_quiz'), ('fix1', 's_under'), ('van1', 's_play'), ('raid1', 's_raid'), ('tri1', 's_court'), ('now1', 's_now'), ('out1', 's_edge'), ('end1', 's_end'))]
SHOTS = [(k, globals()[fn]) for k, fn in SHOTS if fn in globals()]


def draw(f):
    fn, i0 = shot_of(N, SHOTS, f.i)
    fn(f, i0)


def cover(f):
    draw(f)


def sound(m):
    m.score('lounge', 0, None, .8)
