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
CHAPTERS = {N(k): v for k, v in dict(open1='Everyone is acting').items()}
ENDING = 3.2


def exchange(f, cam, roll=1., apart=0., light=1., crew=(0, 1, 2, 3), cheer=1., cage=True, front=None, fall=0., drawer=0., wire=True):
    f.view(*cam)
    T.room(f, roll, apart, light, fall)
    with f.world() as p:
        if cage:
            T.cage(p)
        T.crew(f, p, crew, cheer)


def s_test(f, i0):
    exchange(f, (0, 6, 54) if f.t > .3 else (0, 8, 34))
    with f.world() as p:
        T.desk(p, -1.2)
        T.phone(p, -.4, 2.5, 1.)
        T.victim(p, -10.5)
        for x in (-8, 0, 8):
            T.lamp(p, x, 12, 1.8)
    if f.t < .3:
        T.stage_front(f, 1)
    f.bloom(.6, 175)


SHOTS = [('open1', s_test)]


def draw(f):
    fn, i0 = shot_of(N, SHOTS, f.i)
    fn(f, i0)


def cover(f):
    draw(f)


def sound(m):
    m.score('lounge', 0, None, .8)
