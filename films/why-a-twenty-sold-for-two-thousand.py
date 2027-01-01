"""How a twenty sold for two thousand dollars. An auction hall whose floor is a river, from the first dollar to the edge. Units are feet."""
import functools
import math

import numpy as np

from films import auction_river as A
from films.auction_river import ALERT, BRASS, CREAM, DARKWOOD, EMERALD, FOAM, INK, LIGHT, SHE, WOOD, YOU, guest, ink, someone, water
from studio.cut import GOLD, GREEN, H, RED, SKY, W, WHITE, Art, Script, cl, eo, mix, sg, shot_of, ss
from studio.mind import curve, mix_hex

ID = 'why-a-twenty-sold-for-two-thousand'
TOPIC = 'Auction fever and the twenty-dollar auction'
KIND = 'why you do this'
OBJECT = 'an auction hall with a river for a floor'
TITLE = 'Why Someone Smart Paid $2,000 for a $20 Bill'
ABOUT = ('A twenty-dollar bill goes up for auction in a class on negotiation. It sells for 2,000 dollars, and the person who came second pays 1,950 for nothing. We take up the floor of the auction house and follow the river '
         'under it: the one-dollar start, the last rival, the jar nobody should win, the record tuna, the bids that came from a lamp, and the clock that never runs out. Then we look for dry land, and find the same boat in an ordinary kitchen. '
         'The river and the boat are a picture. The studies, the cases and the prices are documented. General information, not financial advice.')
TAGS = ['Auction Fever', 'Dollar Auction', 'Psychology', 'Winners Curse', 'Bidding War', 'Decision Making', 'Behavioral Economics', 'Shill Bidding', 'Documentary']
SOURCES = [
    ('A 20 dollar bill went to 2,000 dollars in an executive MBA class on negotiation: winner out 1,980, loser owed 1,950, and what both wrote; Chicago cows: 65 in the live auction, estimate 4,081, price 32,300; limits are broken when few bidders are left',
     'https://www.kellogg.northwestern.edu/research/ktag/resources/papers/ku.pdf'),
    ('The most extreme dollar auction its author had seen (Murnighan, 2002)', 'https://www.kellogg.northwestern.edu/faculty/research/detail/2002/a-very-extreme-case-of-the-dollar-auction'),
    ('The dollar auction of 1971: both top bidders pay, best played at a party, three to five dollars for one', 'https://conversableeconomist.com/2011/11/15/martin-shubiks-dollar-auction-game/'),
    ('Bidding is fast until 12 to 16 dollars, then two people are left; over 10,000 dollars in four years (Bazerman and Neale, 1992)', 'https://www.gwern.net/doc/psychology/cognitive-bias/sunk-cost/1992-bazerman.pdf'),
    ('Teger stopped bidders in the middle: money first, saving face later', 'https://www.gwern.net/doc/psychology/cognitive-bias/sunk-cost/1982-brockner.pdf'),
    ('Low starting prices ended higher: 179 rugs and 87 cameras', 'https://insight.kellogg.northwestern.edu/article/place_your_bids'),
    ('The cows were fiberglass, Chicago 1999, sold for charity', 'https://www.wttw.com/playlist/2024/06/14/cows-on-parade'),
    ('A changed outbid message raised bids only when rivalry and time pressure met (Malhotra, 2010)', 'https://econpapers.repec.org/RePEc:eee:jobhdp:v:111:y:2010:i:2:p:139-146'),
    ('Racing against a clock or spa music, then bids on jars of coins; nobody named it as a reason (Adam, Ku and Lux, 2019)', 'https://core.ac.uk/download/189364621.pdf'),
    ('17 people in a scanner, losing an auction against losing a lottery, and the 15 dollars (Delgado and others, 2008)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC3061565'),
    ('419 business students, 48 sealed auctions: worth 8.00, average guess 5.13, average winning bid 10.01 (Bazerman and Samuelson, 1983)', 'https://www.cs.princeton.edu/courses/archive/spr10/cos444/papers/BazermanSamuelson83.pdf'),
    ('Oil leases in the Gulf of Mexico, 600 guesses of a weight, and the name winner\'s curse, 1971', 'https://explorer.aapg.org/story/articleid/46529/-bidding-science-saved-'),
    ('Tokyo, January 5, 2026: 535 pounds, 3.2 million dollars, "the price shot up before you knew it"', 'https://www.cbsnews.com/news/bluefin-tuna-record-3-2-million-tokyo-auction-massive'),
    ('The rival with five wins in a row, the second fish at a sixty-fifth of the price, sushi at the usual price, and why', 'https://www.nippon.com/en/guide-to-japan/gu900316/'),
    ('Chandelier bids up to the secret reserve, and the rules New York dropped in 2022', 'https://news.artnet.com/news/new-york-city-repealed-laws-auction-industry-backgrounder-2149378'),
    ('Auction house near Chicago: fake bids 2002 to 2009, sales canceled when they won, 20 months in prison', 'https://www.justice.gov/usao-ndil/pr/former-owner-mastro-auctions-sentenced-20-months-federal-prison-shill-bidding-scam'),
    ('Software that placed fake bids under the names of real car dealers, fine of 3.28 million dollars', 'https://www.autoremarketing.com/ar/wholesale/eblock-enters-deferred-prosecution-agreement-with-doj/'),
    ('166,000 penny auctions: 75 cents a bid, 51 percent over the value, cash at about double, long bidders hardly quit (Augenblick, 2016)', 'https://kylewoodward.com/blog-data/pdfs/references/augenblick-the-review-of-economic-studies-2015A.pdf'),
    ('42 percent of the auctions of a board game ended above the fixed price on the same site (Malmendier and Lee, 2011)', 'https://econpapers.repec.org/RePEc:aea:aecrev:v:101:y:2011:i:2:p:749-87'),
    ('The correction: wrong comparisons taken out, 41 percent', 'https://www.ftc.gov/sites/default/files/documents/public_events/fourth-annual-microeconomics-conference/schneider.pdf'),
    ('41 percent of gift cards above their value', 'https://www.pon.harvard.edu/daily/negotiation-skills-daily/negotiation-research-you-can-use-inoculate-yourself-against-auction-fever-nb'),
    ('The first offer for the department stores, January 1988: 4.2 billion dollars', 'https://www.upi.com/Archives/1988/02/26/Campeau-nears-acquisition-of-Federated-16-months-after-Allied-takeover/2200572850000/'),
    ('Both sides kept raising after the deadline; 6.6 billion dollars', 'https://time.com/archive/6712005/no-holds-barred-retailers-battling-for-profits'),
    ('About 97 percent borrowed, bankruptcy on January 15', 'https://www.fundinguniverse.com/company-histories/federated-department-stores-inc-history'),
    ('Nearly 14 million home sales: about 8 percent overpaid, more defaults', 'https://fortune.com/2025/10/08/the-real-estate-winners-curse-study-rochester-bidding-war-housing-market'),
]
N = Script([
    ('open1', 'A twenty just like yours|once sold for *$2,000.*', 'A twenty just like yours once sold for two thousand dollars.', .40),
    ('open2', 'Not a rare one. Not a misprint.|Just a *twenty.*', None, .35),
    ('open3', 'And the person who came second|paid *$1,950.* For nothing.', 'And the person who came second paid nineteen hundred and fifty. For nothing.', .45),
    ('open4', 'They were business people.|In a class about *negotiation.*', None, .40),
    ('open5', 'Nobody *made* them do it.|So look under the chairs.', None, .35),
    ('open6', 'Because every auction|has a *river* under it.', None, .40),
    ('open7', "It's slow at first. You don't even feel|your feet get *wet.*", None, .35),
    ('open8', "We'll follow that water. From the first|dollar, all the way to the *edge.*", None, .60),

    ('par1', 'It started as a *party game.*', None, .30),
    ('par2', 'In 1971, an economist printed the rules.|There are only *two.*', 'In nineteen seventy-one, an economist printed the rules. There are only two.', .35),
    ('par3', 'One. The highest bidder|gets the *dollar.*', None, .30),
    ('par4', 'Two. The second highest pays, too.|And gets *nothing.*', None, .40),
    ('par5', 'Best played at a party, he wrote.|When spirits are *high.*', None, .30),
    ('par6', 'Three to five dollars for *one* dollar|was nothing unusual.', None, .60),

    ('run1', 'Now put *yourself* in that class.', None, .30),
    ('run2', 'A twenty, for one dollar?|Of course your *hand* goes up.', None, .30),
    ('run3', 'Two. Five. Nine.|Everybody is *laughing.*', None, .35),
    ('run4', 'Somewhere past twelve, the paddles go down.|People can *count.*', None, .30),
    ('run5', 'At eighteen, only two are left.|You. And a *stranger.*', None, .40),
    ('run6', 'You said seventeen. She says eighteen.|Stop now, and you *lose* seventeen.', None, .30),
    ('run7', 'So you say nineteen.|And now *she* has the same problem.', None, .30),
    ('run8', 'Twenty. Twenty-one.|For a *twenty.*', None, .45),
    ('run9', 'Hold the picture right there.|*Nobody* can win anymore.', None, .35),
    ('run10', 'They can only lose less|than the *other* one.', None, .45),
    ('run11', 'Two professors sold twenties like this|in class, for *four years.*', None, .25),
    ('run12', 'They took in more than *$10,000.*', 'They took in more than ten thousand dollars.', .40),
    ('run13', "And that isn't *greed.*|Greed gets off at nineteen.", None, .50),
    ('mot1', 'A researcher stopped bidders in the middle,|and asked why they were still *going.*', None, .30),
    ('mot2', 'Early on, they said:|the *money.*', None, .30),
    ('mot3', 'Later, it was about|saving *face.*', None, .60),

    ('low1', 'But why did you ever|get *in?*', None, .30),
    ('low2', 'Look where the river starts.|So shallow, it looks like a *gift.*', None, .35),
    ('low3', 'Researchers went through online auctions|for *rugs* and *cameras.*', None, .30),
    ('low4', 'Some sellers opened with a serious price.|Others with almost *nothing.*', None, .30),
    ('low5', 'Guess which ones|ended *higher.*', None, .45),
    ('low6', 'The ones that started *low.*', None, .35),
    ('low7', 'A low price is a *beach.*|Everybody can walk in.', None, .30),
    ('low8', 'And a crowd in the water|makes the water look *safe.*', None, .60),

    ('cow1', 'Chicago, 1999.|The sidewalks are full of *cows.*', 'Chicago, nineteen ninety-nine. The sidewalks are full of cows.', .30),
    ('cow2', 'Fiberglass. Painted by artists.|And then they are *auctioned.*', None, .30),
    ('cow3', 'The estimate for the live auction:|about *$4,000* a cow.', 'The estimate for the live auction: about four thousand dollars a cow.', .30),
    ('cow4', 'The average price:|more than *$32,000.*', 'The average price: more than thirty-two thousand.', .35),
    ('cow5', 'It was for charity. So some of that|was *kindness.*', None, .30),
    ('cow6', 'But two researchers looked for the moment|when people broke their own *limit.*', None, .30),
    ('cow7', "It wasn't in the big, loud crowd.|It was near the end, with only a *few* left.", None, .45),
    ('riv1', 'A crowd is just noise.|One person is a *rival.*', None, .35),
    ('riv2', 'Years later, one of them changed an *email.*|The one that says: you were outbid.', None, .30),
    ('riv3', 'He made it sound like a *contest.*', None, .30),
    ('riv4', 'And people bid more.|But only when *two* things came together.', None, .30),
    ('riv5', 'A rival. And a clock|running *out.*', None, .40),
    ('riv6', 'That is where the river|gets *fast.*', None, .60),

    ('hea1', 'And then your body|starts to *bid,* too.', None, .35),
    ('hea2', 'In one lab, half of the people raced|against each other, and the *clock.*', None, .30),
    ('hea3', 'The others got an easy version.|With *spa* music.', None, .30),
    ('hea4', 'Then all of them bid|on a *jar of coins.*', None, .30),
    ('hea5', 'The racing hearts|bid *higher.*', None, .35),
    ('hea6', 'The race had nothing to do|with the *jar.*', None, .30),
    ('hea7', 'And in a later test, not *one* person|named it as a reason.', None, .60),

    ('bra1', "So what is it|that you can't *stand?*", None, .30),
    ('bra2', 'Seventeen people played in a *brain scanner.*|Sometimes a lottery, sometimes an auction.', None, .30),
    ('bra3', 'Lose the *lottery?*|Almost nothing happens.', None, .35),
    ('bra4', 'Lose to a *person?*', None, .55),
    ('bra5', 'The floor drops *out.*', None, .60),
    ('bra6', 'A small study. But the deeper that drop,|the more people had *overbid.*', None, .35),
    ('bra7', 'So they built a new auction. Here are|fifteen dollars. They are *yours.*', None, .30),
    ('bra8', 'If you win.|If you lose, we take them *back.*', None, .35),
    ('bra9', 'Others got the same fifteen|as a *prize.* The math is identical.', None, .30),
    ('bra10', 'But the first group|bid *more.*', None, .35),
    ('bra11', "Sometimes, you don't bid to *get* it.|You bid so that nobody takes it away.", None, .60),

    ('jar1', 'Fine. Say you stay perfectly *calm.*|No rival. No clock. One secret bid.', None, .30),
    ('jar2', 'How much money|is in this *jar?*', None, .40),
    ('jar3', 'More than *four hundred* business students|wrote down a guess, and a bid.', None, .30),
    ('jar4', 'It was worth *eight* dollars.|The average guess was only five.', None, .35),
    ('jar5', 'So this is a *careful* crowd.|Nobody gets hurt, right?', None, .30),
    ('jar6', 'The average winner|paid *ten.*', None, .40),
    ('jar7', "Because the winner isn't the one|who guessed *best.*", None, .30),
    ('jar8', "It's the one|who guessed *too high.*", None, .50),
    ('oil1', 'In the Gulf of Mexico, an oil company|kept *winning* like that.', None, .30),
    ('oil2', 'Nobody can see how much oil|is really down *there.*', None, .30),
    ('oil3', 'So whoever overrates a field the most|*wins* it.', None, .35),
    ('oil4', 'One engineer showed it on a stage.|He let 600 colleagues guess his *weight.*', 'One engineer showed it on a stage. He let about six hundred colleagues guess his weight.', .30),
    ('oil5', "In 1971, his team gave it a name.|The winner's *curse.*", "In nineteen seventy-one, his team gave it a name. The winner's curse.", .40),
    ('oil6', 'In an auction, be careful|when they tell you: *congratulations.*', None, .60),

    ('tun1', 'Tokyo, January 2026.|It is still *dark.*', 'Tokyo, January, twenty twenty-six. It is still dark.', .30),
    ('tun2', 'One bluefin *tuna.*|Five hundred and thirty-five pounds.', None, .30),
    ('tun3', 'Two big buyers want it.|One of them has won *five years* in a row.', None, .30),
    ('tun4', '"The price shot up|before you *knew* it," the other one said.', 'The price shot up before you knew it, the other one said.', .35),
    ('tun5', '*$3.2 million.*|For a fish.', 'Three point two million dollars. For a fish.', .40),
    ('tun6', 'That same morning, the next most expensive|cost about a *sixty-fifth* of that.', None, .35),
    ('tun7', 'Insane? Look closer. He said he would sell|the sushi at the *usual* price.', None, .30),
    ('tun8', 'Because the whole country|was *watching.*', None, .30),
    ('tun9', "He didn't just buy a fish.|He bought the *front page.*", None, .35),
    ('tun10', 'So he knew what he was paying for.|Do *you?*', None, .60),

    ('cha1', 'Because sometimes, the rival|you are fighting... is a *lamp.*', None, .35),
    ('cha2', 'The auctioneer points to the back.|A new bid! But from *whom?*', None, .30),
    ('cha3', 'He took it from the *chandelier.*', None, .40),
    ('cha4', "That's its real name. A *chandelier bid.*|A bid from nobody.", None, .35),
    ('cha5', 'Many items have a *secret* minimum price.|Below that, New York let them do it.', None, .30),
    ('cha6', 'In 2022, the city dropped even that rule.|Two big houses said nothing would *change.*', 'In twenty twenty-two, the city dropped even that rule. Two big houses said nothing would change.', .45),
    ('shi1', 'Others went much *further.*', None, .30),
    ('shi2', 'Near Chicago, an auction house|sold old *baseball* treasures.', None, .30),
    ('shi3', 'For seven years, its own people|secretly bid *against* the customers.', None, .35),
    ('shi4', 'And if the fake bid won?|They simply *canceled* the sale.', None, .35),
    ('shi5', 'The boss went to *prison.*|Twenty months.', None, .35),
    ('shi6', 'And today, the fake rival|can be a *program.*', None, .30),
    ('shi7', 'Prosecutors described an online auction|for used cars. Its *software* pushed up the price.', None, .30),
    ('shi8', 'The fake bids carried the names|of real car *dealers.*', None, .30),
    ('shi9', 'In 2026, the company that had bought it|agreed to pay more than *$3 million.*', 'In twenty twenty-six, the company that had bought it agreed to pay more than three million dollars.', .60),

    ('pen1', 'And then somebody built a river|that runs in a *circle.*', None, .30),
    ('pen2', 'The *penny auction.*|Every bid costs you seventy-five cents.', None, .30),
    ('pen3', 'It lifts the price by a few cents.|And it puts *seconds* back on the clock.', None, .30),
    ('pen4', 'When the clock hits zero,|the *last* bidder wins.', None, .30),
    ('pen5', 'But each time it gets close...|one more *hand.*', None, .40),
    ('pen6', 'An economist studied|*166,000* of these auctions.', 'An economist studied a hundred and sixty-six thousand of these auctions.', .30),
    ('pen7', 'Together, the bidders paid *half more*|than the things were worth.', None, .35),
    ('pen8', 'And some of them|sold plain *cash.*', None, .30),
    ('pen9', 'On average, people paid|about *two* dollars for one.', None, .35),
    ('pen10', 'And the longer somebody paddled,|the *less* likely they were to stop.', None, .45),
    ('gift1', "You think: that's not *me.*|I only use normal sites.", None, .30),
    ('gift2', 'On eBay, people bid on a board game|that teaches you to be smart with *money.*', None, .30),
    ('gift3', 'Same site, same game:|a *fixed* price. One click.', None, .30),
    ('gift4', '*Forty-two percent* of the auctions|ended above it.', None, .35),
    ('gift5', 'Another economist found bad comparisons,|took them out, and got *forty-one.*', None, .30),
    ('gift6', 'Even gift cards. Four in *ten*|went for more than was on them.', None, .35),
    ('gift7', "That's the twenty again.|Without the *classroom.*", None, .60),

    ('sto1', 'Now put two *companies*|on the same river.', None, .30),
    ('sto2', '1988. A Canadian builder wants|a family of famous *department stores.*', 'Nineteen eighty-eight. A Canadian builder wants a family of famous department stores.', .30),
    ('sto3', 'His first offer:|*$4.2 billion.*', 'His first offer: four point two billion dollars.', .30),
    ('sto4', "Then *Macy's* wants it, too.", None, .30),
    ('sto5', 'There was a deadline for the last bids.|It passed. They *kept going.*', None, .35),
    ('sto6', 'He won, at *$6.6 billion.*|Almost all of it borrowed.', 'He won, at six point six billion. Almost all of it borrowed.', .35),
    ('sto7', 'Less than two years later,|the stores were *bankrupt.*', None, .60),

    ('hou1', 'And one Sunday,|the river comes to *your* street.', None, .30),
    ('hou2', 'A house with a nice kitchen.|And *twelve* other couples.', None, .30),
    ('hou3', 'Then the phone rings.|There is *one* more offer. You have until tonight.', None, .35),
    ('hou4', 'A rival. And a *clock.*', None, .40),
    ('hou5', 'Researchers followed almost|*fourteen million* home sales.', None, .30),
    ('hou6', 'People who won by going over the asking price|overpaid by about *eight percent.*', None, .35),
    ('hou7', 'And more of them later|could not pay the *loan.*', None, .35),
    ('hou8', 'On the day they won,|everybody brought *champagne.*', None, .60),

    ('out1', 'So where do you|get *off?*', None, .30),
    ('out2', 'Not down here.|Down here, everybody is sure they can *stop.*', None, .35),
    ('out3', 'You get off up *there.*|While your shoes are dry.', None, .35),
    ('out4', 'One. Before the first bid,|write your *number* down.', None, .30),
    ('out5', 'On *paper.*|With the reason next to it.', None, .30),
    ('out6', 'Two. Look for the *price tag.*|Is the same thing for sale next door?', None, .30),
    ('out7', 'Three. Hand your number to somebody *else.*|Let them bid, and go for a walk.', None, .35),
    ('out8', 'And when only two are left,|and the clock is *running...*', None, .30),
    ('out9', 'ask yourself: if nobody else wanted this,|would *I?*', None, .45),
    ('out10', "If the answer is no, you aren't buying.|You're *fighting.*", None, .60),

    ('kit1', 'And you know this boat|from your own *kitchen.*', None, .35),
    ('kit2', 'A fight about the dishes.|Each of you pays one more *sentence.*', None, .35),
    ('kit3', 'An hour later, nobody even remembers|the *dishes.*', None, .35),
    ('kit4', 'Nobody is winning.|Neither of you wants to be the one who *stops.*', None, .40),
    ('kit5', "It has the same exit. And it costs|one sentence: I don't need to *win* this.", None, .70),

    ('end1', 'Back to the twenty.|Afterward, both of them *wrote* about it.', None, .30),
    ('end2', 'The winner: "I personally got caught up|in the competitive bidding *process.*"', 'The winner: I personally got caught up in the competitive bidding process.', .35),
    ('end3', 'The loser:|"I was not thinking *clearly.*"', 'The loser: I was not thinking clearly.', .45),
    ('end4', 'In that boat,|you only ever watch the *other* one.', None, .30),
    ('end5', "That's why nobody|sees the *water.*", None, .40),
    ('end6', 'But at eighteen dollars,|either of them could have *ended* it.', None, .35),
    ('end7', 'The only person who could save you|was the one you were *fighting.*', None, .60),
    ('end8', 'The bill is still lying down there.|It is still worth *twenty.*', None, .50),
    ('end9', 'And upstream, a friendly voice is asking:|do I hear *one dollar?*', None, .40),
])
LINES = N.lines
CHAPTERS = {N(k): v for k, v in dict(open1='A twenty for 2,000 dollars', par1='The party game', run1='Two people left', low1='Why it starts at one dollar', cow1='The cows of Chicago', hea1='Your heart bids, too',
                                     jar1='The jar nobody should win', tun1='The most expensive fish', cha1='The bidder who is a lamp', pen1='A river that runs in a circle', sto1='Two stores, one river',
                                     hou1='Your street', out1='Dry land', kit1='The same boat at home', end1='Back to the twenty').items()}
ENDING = 3.4


# --- shared -------------------------------------------------------------------------------------------
def bid(f, text, label='HIGHEST BID', colour=GOLD, a=1., live=True, unit=''):
    f.hud(label, text, unit, colour, a, live)


def night_hall(f, x0=-66, level=0., speed=2., amp=.2, bottom=-16., x1=None, people=True, lamps=(-19.5, -6.5), dim=0.):
    """The hall with its water, everything except what swims in it."""
    f.art(A.hall_wall())
    with f.world() as p:
        for x in lamps:
            A.chandelier(p, x, 17.5, f.t)
        if people:
            for n in range(11):
                x = -46 + n * 3.3 + .5 * math.sin(n * 7)
                up = math.sin(f.t * 1.2 + n * 2.3) > .55 and n % 2
                someone(p, n, x, level - 2.9 + .12 * math.sin(f.t * 1.6 + n), 5.5, face=1, grey=.30, near=(x + .9, level + (3.8 if up else 1.2)))
                if up:
                    p.line([(x + .9, level + 3.9), (x + 1.0, level + 5.0)], '#c98a4e', .14)
                    A.disc_paddle(p, x + 1.0, level + 5.4, .62, 20 + n * 3, '#7a8f86')
        if dim:
            p.box(-70, -20, 60, 40, '#021416', dim)


def gorge(f, x, y=0.):
    """What is under the hall and behind the edge: rock, cold air, the moon."""
    with f.world() as p:
        p.disc(31, 20, 4.2, '#fdf6dc')
        p.lamp(31, 20, 16, (.9, .92, 1), .30)
        for k, (x0, top, tone) in enumerate(((24, -9, '#16305c'), (33, -3, '#122750'), (43, 3, '#0e1e42'))):
            p.poly([(x0, -90), (x0 + 1.5, top - 9), (x0 + .6, top - 3), (x0 + 4, top), (x0 + 9, top + 2.2), (x0 + 16, top + 1), (x0 + 40, top + 4), (x0 + 40, -90)], tone)
    with f.world() as p:
        wall = [(-70, -6), (11.2, -2.2), (12.6, -5), (11.4, -12), (12.8, -19), (11.0, -30), (12.4, -60), (11, -90), (-70, -90)]
        p.poly(wall, p.shade(0, -4, 0, -50, [(0, '#2a3a3c'), (.3, '#1a2629'), (1, '#0a1214')]))
        with p.clip(wall):
            r = np.random.default_rng(4)
            for n in range(150):
                px, py = -50 + 62 * r.random(), -14 - 46 * r.random()
                p.line([(px, py), (px + 1.5 + 3 * r.random(), py + .4 * r.normal())], '#3a5054' if r.random() < .5 else '#0c1618', .14, .5)


def s_open(f, i0):
    i = f.i
    if i <= N('open3'):
        cam = f.track([(0, (9.6, 3.6, 50.)), ((N('open2'), 0), (21.6, 6.4, 136.)), (N('open3'), (5.2, 2.9, 96.))], .9)
        cam[2] *= 1 + .016 * f.since(i)
        f.view(*cam, 575)
        f.sky([(-40, '#0a1a3a'), (-6, '#1d4478'), (14, '#122a5c'), (34, '#060f2a')], .8)
        gorge(f, 12)
        night_hall(f, x1=12)
        bob = .25 * math.sin(f.t * 2.1)
        sway = 7 * math.sin(f.t * 1.7)
        with f.world() as p:
            p.box(-11, -14, -3.0, 1.1, '#8a5228', edge=DARKWOOD, ew=.14)
            A.rostrum(p, -8.4, 1.1, f.t, hit=ss(1 - abs(f.t - .45) / .25), price='SOLD')
            for x in (-10, -7, -4):
                p.box(x - .3, -14, x + .3, -.5, WOOD, edge=DARKWOOD, ew=.08)
            p.line([(-4, 24.5), (21.6, 24.5)], BRASS, .55)                        # the arm that holds the bill out
            p.line([(-4, 24.5), (21.6, 24.5)], '#fff0c0', .14)
            p.line([(10, 24.5), (16.5, 21.4), (21.6, 24.5)], BRASS, .22)
            p.line([(21.6, 24.5), (21.6 + .02 * sway, 8.6)], '#f3e0b0', .12)
            A.falls(p, f.t, 11.9, -.35, 62, out=10)
            water(p, f.t, -66, 11.9, lambda x: -.05 * max(0, x - 2), -15, speed=5.5, amp=.24, streaks=90)
            A.drift(p, f.t, -40, 11, -1, -11, 5.5, 20)
            p.lamp(21.6, 7.2, 7.5, (.6, 1, .75), .38)
            A.bill(p, 21.6, 6.9, 1.6, sway)
            p.line([(20.9, 8.9), (21.6, 8.2), (22.3, 8.9)], BRASS, .2)
            for n in range(3):                                                         # drops from the corner
                u = (f.t * .7 + n / 3) % 1
                p.disc(20.3 + n * 1.9, 5.9 - 6 * u * u, .09, FOAM, 1 - u, squash=1.6)
            reach = (7.4, 5.4 + .25 * math.sin(f.t * 5))
            A.boat(p, 9.2, 1.25 + bob, -11 + 2.2 * math.sin(f.t * 1.9), f.t, 1.1, grab=reach)
            for n in range(5):
                A.splash(p, 2.6 + 2.4 * n, .1, f.t + n * .31, 1.1, seed=n)
        f.puffs(17, -26, 26, 20, 26, 7, FOAM, .20, .22, 2, seed=4)
        f.bloom(.55, 178)
        f.big(0, '$2,000 FOR $20', 190, 175, WHITE, delay=-.3)
        f.big(N('open2'), 'JUST A TWENTY', 185, 140, GOLD, delay=.9)
        if i == N('open3'):
            f.big(i, '$1,950 FOR NOTHING', 180, 135, RED, delay=1.1)
    elif i <= N('open5'):
        classroom(f, i)
    elif i <= N('open7'):
        floor_opens(f, i)
    else:
        whole_river(f, i)


def board(p, x, y, w, h, tone='#1f4a40'):
    p.box(x - w / 2 - .25, y - h / 2 - .25, x + w / 2 + .25, y + h / 2 + .25, '#b8824a', edge=DARKWOOD, ew=.08)
    p.box(x - w / 2, y - h / 2, x + w / 2, y + h / 2, p.shade(x - w / 2, y + h / 2, x + w / 2, y - h / 2, [(0, shade(tone, 1.15)), (1, tone)]))
    p.box(x - w / 2, y - h / 2 - .5, x + w / 2, y - h / 2 - .2, '#d9a468')


shade = A.shade_of


def classroom(f, i):
    """Executives behind desks; the first water is already on the floor."""
    down = f.k(N('open5'), .9, 1.1)
    f.view(0, mix(5.3, .9, down), mix(62, 88, f.k(N('open5'), .2, 2.0)) + 1.5 * f.since(i), 560)
    f.sky([(-8, '#071f22'), (0, '#c9b68e'), (12, '#efe2c4')])
    with f.world() as p:
        p.box(-40, 0, 40, 16, p.shade(0, 14, 0, 0, [(0, '#d8c59c'), (1, '#f4e8cc')]))
        for x in range(-38, 40, 4):
            p.line([(x, 0), (x, 3)], '#c4ad7c', .08)
        p.box(-40, 2.9, 40, 3.2, '#b8985a')
        board(p, 0, 7.9, 17, 5.2)
        ink(p, 'NEGOTIATION', 0, 6.9, 2.9, CREAM, f.k(N('open4'), .9, .5), fit=15.5)
        p.line([(-7, 6.1), (-7 + 14 * f.k(N('open4'), 1.4, .6), 6.1)], '#ffd25a', .16)
        for x in (-14.5, 14.5):
            p.box(x - 2.6, 4.2, x + 2.6, 11.4, CREAM, edge='#b8985a', ew=.25)
            p.box(x - 2.2, 4.6, x + 2.2, 11.0, p.shade(0, 11, 0, 4.6, [(0, '#7fc4e8'), (1, '#dff2f0')]))
            p.line([(x, 4.6), (x, 11)], CREAM, .2)
        p.box(-40, -3, 40, 0, '#8a5228')
        for n, x in enumerate((-13.2, -9.2, -5.2, 5.0, 9.0, 13.0)):
            tone = {2: YOU, 3: SHE}.get(n)
            up = .5 + .5 * math.sin(f.t * 1.3 + n * 2) if tone is None else 1.
            A.chair(p, x - .5, 0, 1.0, tone='#3f7f74')
            kw = dict(sit=True, tie='#2b3448' if n not in (1, 3, 4) else None, hair=('#2a1a14', '#6a3a20', '#33211c', '#141018', '#b9b0a4', '#3a2a20')[n], style=('short', 'long', 'short', 'bun', 'bald', 'short')[n],
                      skin=(A.SKIN, A.SKIN, A.SKIN, A.SKIN2, A.SKIN, '#8a5a40')[n])
            A.held(p, x - .5, .1, 5.7, (31, 18, 7, 12, 25, 40)[n], tone or ('#7a8aa0', '#9a8a7a', '', '', '#6a7f78', '#8a7a90')[n], up if tone else .25 + .3 * up, a=1, r=.72 if tone else .6, **kw)
            p.poly([(x + .3, 2.75), (x + 2.9, 2.75), (x + 2.9, 2.45), (x + .3, 2.45)], '#b8743e', edge=DARKWOOD, ew=.05)
            p.line([(x + 2.5, 2.5), (x + 2.5, 0)], DARKWOOD, .16)
            p.box(x + 1.0, 2.75, x + 1.9, 2.85, CREAM)
        p.box(-40, -20, 40, -.9, p.shade(0, -1, 0, -6, [(0, '#0d4a48'), (1, '#04282b')]))
        for x in np.arange(-40, 40, 2.4):
            p.box(x, -.9, x + 2.3, 0, '#a86a38', edge=DARKWOOD, ew=.06)
        water(p, f.t, -40, 40, .16 + .34 * down, 0, speed=1.0, amp=.05, streaks=20, foam=.15, a=.8)
        for n in range(14):                                                      # it comes up between the boards
            u = (f.t * .6 + n * .37) % 1
            x = -11.9 + 1.0 + 2.4 * ((n * 5) % 11) - .05
            p.disc(x, -.9 - 1.4 * (1 - u), .09 + .05 * (n % 3), LIGHT, .8 * u)
        water(p, f.t, -40, 40, -2.5 + .9 * down, -14, speed=2.0, amp=.16, streaks=50)
        A.drift(p, f.t, -14, 14, -2.4, -6, 2, 9)
    f.bloom(.35, 215)
    f.big(N('open5'), 'LOOK DOWN', 190, 140, GOLD, delay=1.2)


def floor_opens(f, i):
    lift = f.k(N('open6'), .25, 2.2)
    f.view(*f.track([(N('open6'), (-15, 1.6, 46)), (N('open7'), (-18.6, .55, 150))], 1.0), 560)
    f.sky([(-20, '#03191c'), (10, '#0b2b2c')])
    f.art(A.hall_wall())
    with f.world() as p:
        for x in (-32.5, -19.5, -6.5, 6.5):
            A.chandelier(p, x, 17.5, f.t)
        p.box(-70, -20, 20, 0, '#062427')
        for x in range(-64, 14, 9):                                            # the beams under the boards
            p.box(x - .4, -16, x + .4, -.4, '#3c2a20', edge='#1a100c', ew=.08)
        low = i == N('open6')
        sink = 0 if low else .1
        for n in range(-3, 10):
            x = -33 + n * 4.1
            seat = 0.0
            A.chair(p, x, seat, 1.05)
            tone = YOU if n == 3 else None
            kw = dict(near=(x + 1.6, 2.4), far=(x + 1.5, 2.2))
            if tone:
                guest(p, x, .1, 5.7, top=YOU, sit=True, **kw)
            else:
                someone(p, n + 3, x, .1, 5.6, sit=True, dress=False, **kw)
        if low:
            water(p, f.t, -70, 14, -2.2 + 1.2 * lift, -16, speed=2.2, amp=.20, streaks=90)
            A.planks(p, -70, 14, 0, lift, f.t)
        else:
            for k, x in enumerate(np.arange(-64, 14, 2.)):                     # a few boards are left, and the water takes the soles
                if k % 3 != 1:
                    p.box(x, -.40, x + 1.94, 0, '#a86a38', edge=DARKWOOD, ew=.05)
            water(p, f.t, -70, 14, -.5 + .66 * f.k(i, .3, 2.0), -16, speed=1.3, amp=.05, streaks=90, foam=1.2, a=.9)
            A.drift(p, f.t, -30, -6, -.6, -3.6, 1.6, 12, seed=6)
            for n in range(5):
                A.ripple(p, -19.4 + 1.1 + n * 4.1 - 8.2, .30, .5, f.t + n * .2, .7 * f.k(i, .8, 1))
    f.bloom(.45, 190)
    f.big(N('open6'), 'A RIVER', 190, 175, GOLD, delay=1.0)


def whole_river(f, i):
    """The whole course from the side: a brook at one dollar, a fall at the end."""
    k = f.k(i, .1, 3.3)
    bed = lambda x: 10 * (1 - ss((x + 70) / 60)) + 2.0 * (1 - ss((x + 20) / 60)) - 9 * ss((x - 20) / 26) - 3 * ss((x - 46) / 12)
    x = mix(-52, 44, k)
    f.view(x, bed(x) + 2.5, mix(24, 21, k), 560)
    f.sky([(-30, '#071436'), (0, '#27508a'), (12, '#e88a5a'), (26, '#2a2a66'), (44, '#0b1238')], .4)
    with f.world() as p:
        p.disc(mix(-36, 30, k * .7), 15, 4, '#ffd98a')
        for row, (tone, amp, base) in enumerate((('#3a4a86', 6, 9), ('#24386e', 5, 5))):
            p.poly([(-120, -40)] + [(q, base + amp * math.sin(q * .05 + row * 2) + 1.6 * math.sin(q * .17 + row) - .07 * (q + 50)) for q in np.arange(-120, 121, 3.)] + [(120, -40)], tone)
        ground = [(q, bed(q) - 1.1) for q in np.linspace(-90, 58, 90)]
        p.poly([(-90, -60)] + ground + [(59, -60)], p.shade(0, 12, 0, -30, [(0, '#1c4a3a'), (.4, '#12302e'), (1, '#071416')]))
        for n in range(36):                                                       # trees along the bank
            q = -88 + n * 4.0
            h = 2.4 + 1.6 * math.sin(n * 2.7) ** 2
            p.poly([(q - .9, bed(q) - .6), (q, bed(q) + h), (q + .9, bed(q) - .6)], ('#1f6a55', '#2a7f5f', '#175046')[n % 3])
        water(p, f.t, -90, 58, bed, -60, speed=6, amp=.16, streaks=170, foam=.9, n=160)
        p.poly(ground + [(59, -60), (-90, -60)], p.shade(0, 12, 0, -30, [(0, '#1c4a3a'), (.4, '#12302e'), (1, '#071416')]))
        for d in range(1, 9):                                                     # layers of rock
            p.line([(q, v - 2.4 * d - .5 * math.sin(q * .21 + d * 2) - .08 * d * math.sin(q * .9 + d)) for q, v in ground], ('#2a6a54', '#1a3f3c', '#3a5a4a')[d % 3], .22 + .1 * (d % 3), .55)
        r = np.random.default_rng(2)
        for u, d, e in r.random((60, 3)):
            q = -88 + 144 * u
            p.disc(q, bed(q) - 2.6 - 13 * d, .3 + .6 * e, '#24564a', .6, squash=.6)
        A.falls(p, f.t, 58, bed(58), 50, out=9)
        u = mix(-50, 42, ss(cl(f.since(i) / 3.4)))
        slope = math.degrees(math.atan2(bed(u + 1) - bed(u - 1), 2))
        A.boat(p, u, bed(u) + 1.0, slope, f.t, 1.2, s=.72)
        for q, word, tone in ((-52, '$1', CREAM), (-16, '$9', CREAM), (10, '$18', CREAM), (51, 'THE EDGE', ALERT)):
            top = bed(q) + 5.4
            p.line([(q + 3, bed(q) - 1), (q + 3, top)], DARKWOOD, .35)
            p.box(q + 3 - 1.1 * max(2, len(word) * .5), top, q + 3 + 1.1 * max(2, len(word) * .5), top + 2.2, tone, edge=DARKWOOD, ew=.16, r=.2)
            ink(p, word, q + 3, top + .42, 1.7, INK if tone == CREAM else CREAM, fit=8)
    f.bloom(.5, 185)


# --- the party game -----------------------------------------------------------------------------------------
@functools.lru_cache(None)
def seventies():
    """A living room of 1971: brown and orange, seen from the sofa."""
    def paint(p):
        p.box(-26, 0, 26, 17, p.shade(0, 17, 0, 0, [(0, '#7a3f1e'), (1, '#c9762e')]))
        for n, x in enumerate(np.arange(-25, 27, 3.2)):
            for m, y in enumerate(np.arange(1.2, 17, 3.2)):
                for r, tone in ((1.5, '#e89a3c'), (1.15, '#8a4420'), (.78, '#f4c05a'), (.40, '#a5501f')):
                    p.disc(x, y, r, tone, .85)
        p.box(-26, 0, 26, 1.1, '#4a2413')
        p.box(-26, -1.2, 26, 0, '#6a3a1e', edge='#2c160c', ew=.08)
        p.box(-13.4, 1.0, -3.4, 2.5, '#2f7a6d', edge='#123a34', ew=.1, r=.4)        # sofa
        p.box(-13.4, 2.2, -3.4, 4.9, '#38907f', edge='#123a34', ew=.1, r=.7)
        for x in (-13.9, -4.1):
            p.box(x, .5, x + 1.2, 3.5, '#2f7a6d', edge='#123a34', ew=.1, r=.5)
        p.box(12.2, .2, 19.8, 3.1, '#8a4a2c', edge='#3c1c14', ew=.1)                   # record cabinet
        for x in (13.0, 16.4):
            p.box(x, .6, x + 2.6, 2.7, '#5a2c1c', edge='#3c1c14', ew=.06)
        p.box(13.4, 3.1, 18.4, 3.6, '#e9dcc0', edge='#3c1c14', ew=.06)
        p.disc(15.4, 3.75, 1.5, '#1a1414', squash=.16)
    return Art(-26, -1.2, 26, 17, 34, paint, grain=.05)


def globe(p, f, x, y, tone='#ffd070'):
    p.line([(x, y), (x, 20)], '#3c1c14', .09)
    p.lamp(x, y - 1, 7, (1, .8, .42), .42)
    p.disc(x, y - 1, 1.15, tone, edge='#b0641e', ew=.1)
    p.disc(x - .35, y - .6, .3, '#fff6dc', .8)


def glass(p, x, y, tone='#ffb03a', s=1., turn=0.):
    with p.at(x, y, turn, s):
        p.poly([(-.34, .1), (.34, .1), (.42, 1.0), (-.42, 1.0)], '#f2fbff', .45)
        p.poly([(-.31, .14), (.31, .14), (.37, .68), (-.37, .68)], tone, .95)
        p.line([(-.34, .1), (-.42, 1.0)], '#ffffff', .05)
        p.line([(.34, .1), (.42, 1.0)], '#ffffff', .05)


def s_party(f, i0):
    i = f.i
    if i == N('par2'):                                                                 # the rules, as they were printed
        f.view(0, 0, 88 + 3 * f.since(i), 520)
        f.sky([(-7, '#4a2413'), (0, '#9a5524'), (7, '#4a2413')])
        k = f.k(i, 0, .45)
        with f.world() as p:
            A.rays(p, 0, 0, 16, f.t, '#ffc060', .10)
            with p.at(0, mix(-9, -.3, eo(k)), -3 + 1.2 * math.sin(f.t * 1.2)):
                A.card(p, 0, 0, 10.4, 7.0, '#fff6df', '#c9a468')
                ink(p, 'THE DOLLAR AUCTION', 0, 2.05, 1.05, '#a5401f', fit=9)
                p.line([(-4.5, 1.55), (4.5, 1.55)], '#a5401f', .07)
                for n in range(2):
                    a = f.k(i, 1.5 + .45 * n, .25)
                    y = .25 - 1.85 * n
                    p.disc(-3.8, y, .68, '#1f6a5a', a)
                    ink(p, str(n + 1), -3.8, y - .42, 1.1, CREAM, a)
                    for q in range(2):
                        p.line([(-2.7, y + .25 - .55 * q), (-2.7 + (6.9, 4.6)[q] * f.k(i, 1.7 + .45 * n + .2 * q, .5), y + .25 - .55 * q)], '#b9a884', .22)
        f.bloom(.35, 215)
        f.big(i, '1971', 150, 130, WHITE, delay=.4)
        return
    high = .9 if i != N('par5') else 2.2
    if i in (N('par3'), N('par4')):
        side = f.track([(N('par3'), (-3.1,)), (N('par4'), (3.4,))], .8)[0]
        f.view(side, 4.3, 104, 560)
    elif i == N('par6'):
        f.view(0, 3.1, 128 + 3 * f.since(i), 560)
    else:
        f.view(*f.track([(N('par1'), (-.5, 4.6, 60)), (N('par5'), (-1.0, 4.8, 84))], .9), 560)
        f.cx += .15 * f.since(i)
    f.sky([(-6, '#072b2c'), (0, '#3c1c14')])
    f.art(seventies())
    with f.world() as p:
        for x in (-10.5, 0., 10.5):
            globe(p, f, x + .1 * math.sin(f.t + x), 12.2)
        with p.at(15.4, 3.9, 0, 1, sx=1):
            a = f.t * 200
            p.line([(-1.2 * math.cos(math.radians(a)), .19 * math.sin(math.radians(a))), (0, 0)], '#e0a93e', .07)
        two = i in (N('par3'), N('par4'))
        if not two and i != N('par6'):
            for n, (x, h, hold) in enumerate(((-11.6, 5.5, 1), (-8.0, 5.8, 1), (-4.6, 5.4, 0), (-1.0, 5.9, 1), (3.0, 5.5, 1), (6.6, 5.8, 0), (10.2, 5.5, 1), (17.9, 5.7, 1), (-15.2, 5.7, 1))):
                face = 1 if n % 2 == 0 else -1
                bounce = .16 * abs(math.sin(f.t * 4.4 + n))
                lift = .55 + .45 * math.sin(f.t * 1.7 + n * 1.9) if i == N('par1') else 1
                hand = (x + face * 1.25, mix(3.4, 6.2, lift) + bounce)
                someone(p, n + 1, x, bounce, h, face=face, near=hand, lean=3 * math.sin(f.t * 2.2 + n), far=(x - face * .7, 2.9))
                glass(p, hand[0] + face * .1, hand[1] - .2, ('#ffb03a', '#e8503a', '#f4e06a')[n % 3], .9, -face * 10)
        if two or i == N('par6'):
            p.box(-26, -1, 26, 17, '#2c0f08', .38)
            if two:
                guest(p, 0, .9, 6.0, top='#6b4a8a', hair='#cfc6b4', tie='#ffb03a', style='bald', near=(1.0, 3.1), far=(-.9, 3.1), bend=(-1, 1))
            p.box(-7.5, 0, 7.5, 2.5, '#8a4a2c', edge=DARKWOOD, ew=.12)                # the host and his table
            p.box(-7.8, 2.4, 7.8, 2.8, '#c9854a', edge=DARKWOOD, ew=.08)
        if two:
            k3, k4 = f.k(N('par3'), .5, .6), f.k(N('par4'), .4, .6)
            p.lamp(-5.0, 4.6, 5, (1, .9, .5), .5 * k3 * (1 - .7 * k4))
            hand = (-3.9, mix(3.6, 6.7, eo(k3)))
            someone(p, 2, -5.3, 0, 5.9, near=hand, far=(-6.1, 2.9), face=1)
            A.bill(p, -3.5, mix(3.4, 7.2, eo(k3)), .62, 8 + 6 * math.sin(f.t * 2.2), value='1')
            p.lamp(6.0, 3.6, 5, (1, .2, .2), .45 * k4)
            someone(p, 5, 6.4, 0, 5.7, face=-1, near=(5.2, 3.3), far=(7.3, 3.2 + .1 * math.sin(f.t * 9)), lean=mix(0, 9, k4))
            p.box(1.5, 2.8, 3.7, 4.3, '#3f7f74', edge='#123a34', ew=.1, r=.12)
            p.box(2.1, 4.1, 3.1, 4.34, '#0c2420', r=.08)
            for n in range(9):                                                            # coins leave the second one's pocket
                u = cl(f.since(N('par4'), .5) * 1.1 - n * .13)
                if 0 < u < 1:
                    p.disc(mix(5.1, 2.6, u), 3.3 + 3.0 * math.sin(math.pi * u) + 1.0 * u, .24, BRASS, edge='#8a6420', ew=.06)
        if i == N('par6'):
            A.bill(p, -4.2, 3.95, .74, 3, value='1')
            for c in range(5):                                                             # what came in for it
                k = f.k(i, .25 + .22 * c if c < 3 else 1.1 + .25 * c, .3)
                A.bill(p, 3.6 + .5 * (c - 2), 3.65 + .30 * c + 2 * (1 - eo(k)), .66, -6 + 3 * c, value='1', a=k * (1 if c < 3 else .78))
            ink(p, 'SOLD', -4.2, 1.2, 1.0, CREAM, f.k(i, .1, .3))
            ink(p, 'PAID', 3.4, 1.2, 1.0, CREAM, f.k(i, .4, .3))
        water(p, f.t, -26, 26, high, -10, speed=1.4, amp=.10, streaks=50, a=.86)
        A.drift(p, f.t, -14, 14, high - .5, -3.5, 1.5, 9, seed=9)
    if i == N('par5'):
        f.rain(70, 2.2, .09, '#ffd25a', 14, 2, -12, 10, .9, seed=3, slant=.1)
        f.rain(50, 2.0, .09, '#35c9b0', 14, 2, -12, 10, .9, seed=4, slant=-.1)
    f.bloom(.5, 185)
    f.big(N('par1'), 'A PARTY GAME', 180, 140, WHITE, delay=.3)
    f.big(N('par3'), 'THE FIRST WINS IT', 180, 125, GOLD, delay=.8)
    f.big(N('par4'), 'THE SECOND PAYS, TOO', 180, 125, RED, delay=.9)
    f.big(N('par5'), 'SPIRITS HIGH', 180, 140, GOLD, delay=1.2)
    f.big(N('par6'), '$3 TO $5 FOR ONE', 180, 130, GOLD, delay=.3)


# --- the class ------------------------------------------------------------------------------------------------
def bank(p, x0, x1, top, depth=12):
    """A stone quay along the hall."""
    p.box(x0, top - depth, x1, top, p.shade(0, top, 0, top - depth, [(0, '#d9c8a2'), (1, '#5a5646')]), edge='#8a7a56', ew=.1)
    for n, y in enumerate(np.arange(top - 1.3, top - depth, -1.3)):
        p.line([(x0, y), (x1, y)], '#a8966c', .07)
        for x in np.arange(x0 + (1.4 if n % 2 else 0), x1, 2.8):
            p.line([(x, y), (x, y + 1.3)], '#a8966c', .06)
    p.box(x0 - .2, top - .35, x1 + .2, top + .1, '#f4e8cc', edge='#8a7a56', ew=.06)


def post(p, x, y, word, tone=CREAM, colour=INK, h=5., s=1.):
    with p.at(x, y, 0, s):
        p.box(-.22, -6, .22, h, WOOD, edge=DARKWOOD, ew=.07)
        w = max(1.5, .58 * len(word) + .5)
        p.box(-w, h - .2, w, h + 1.9, tone, edge=DARKWOOD, ew=.13, r=.18)
        ink(p, word, 0, h + .2, 1.5, colour, fit=2 * w - .5)


def money(p, x, y, n, across=6, s=1., a=1.):
    """Bundles of notes, stacked."""
    for k in range(int(n)):
        row, c = k // across, k % across
        with p.at(x + (c - (across - 1) / 2) * 1.55 * s + (.3 if row % 2 else 0) * s, y + row * .62 * s, 0, s):
            p.box(-.74, 0, .74, .60, '#8fcf98', a, edge='#23583c', ew=.05)
            p.box(-.20, 0, .20, .60, CREAM, a)
            for v in (.15, .30, .45):
                p.line([(-.70, v), (-.24, v)], '#4f9468', .03, a)
                p.line([(.24, v), (.70, v)], '#4f9468', .03, a)


def race(f, cam, bidnow, pace=1., speed=3., tags=None, x=0., offset=0., posts=(), crowd=True, still=None, tilt=0.):
    """The boat on the river in the middle of the hall. The hall itself slides by."""
    f.view(*cam, 560)
    f.sky([(-20, '#03191c'), (10, '#0b2b2c')])
    slide = -((offset + 13) % 26) + 13 - 26 * 0
    f.art(A.hall_wall(False), slide, 0)
    with f.world() as p:
        for x0 in np.arange(-45.5, 46, 13.):
            A.chandelier(p, x0 + slide, 17.5, f.t)
        if crowd:
            for n in range(-9, 10):
                xx = n * 3.6 + slide * 1.0
                someone(p, (n + int((offset + 13) // 26) * 3) % 10, xx, -.1 + .08 * abs(math.sin(f.t * 3 + n)), 5.2, face=1 if xx < x else -1, grey=.22, near=(xx + (.8 if xx < x else -.8), 2.6))
            bank(p, -50, 50, .15, 5)
        for q, word, tone, colour in posts:
            post(p, q - offset, -1, word, tone, colour)
        lv = lambda q: -1.4 - tilt * q
        water(p, f.t, -40, 40, lv, -16, speed=speed, amp=.16 + .03 * speed, streaks=80)
        A.drift(p, f.t, -24, 24, -2.2, -9, speed, 16)
        A.boat(p, x, lv(x) + 1.15 + .18 * math.sin(f.t * 2.3), 1.6 * math.sin(f.t * 1.7) - 57 * tilt, f.t, pace, still=still, s=1.0)
        if speed > 3.5:
            for n in range(5):
                A.splash(p, x + 7.4 - 2.2 * n, lv(x) + .2, f.t + .23 * n, .9, seed=n)


def over_head(f, x, y, word, tone, k, size=78):
    """A price that hangs over one of the two."""
    if k <= 0:
        return
    sx, sy = f.px(x, y)
    w = f.s.width(word, size) + 56
    f.s.pill(sx - w / 2, sy - size * 1.02, w, size * 1.42, mix_hex(tone, '#000000', .12), .96 * k, 22)
    f.s.text(word, sx, sy, size * (.8 + .2 * eo(k)), WHITE, k, outline=.05)


def s_run(f, i0):
    i = f.i
    if i == N('run1'):
        f.view(-5.2, mix(4.6, 4.9, f.k(i, 0, 2)), mix(74, 120, f.k(i, 0, 1.6)), 560)
        f.sky([(-8, '#071f22'), (0, '#c9b68e'), (12, '#efe2c4')])
        with f.world() as p:
            p.box(-40, 0, 40, 16, p.shade(0, 14, 0, 0, [(0, '#d8c59c'), (1, '#f4e8cc')]))
            p.box(-40, 2.9, 40, 3.2, '#b8985a')
            board(p, 0, 7.9, 17, 5.2)
            for n, x in enumerate((-13.2, -9.2, -5.2, 5.0)):
                A.chair(p, x - .5, 0, 1.0, tone='#3f7f74')
                if n == 2:
                    continue
                someone(p, (9, 1, 0, 4)[n], x - .5, .1, 5.7, sit=True, dress=False, near=(x + 1.5, 2.9), far=(x + 1.2, 2.9), grey=.35)
                p.box(x + .3, 2.45, x + 2.9, 2.75, '#b8743e', edge=DARKWOOD, ew=.05)
            p.box(-40, -3, 40, 20, '#0a3a3a', .34)
            p.poly([(-6.2, 14), (-4.2, 14), (-1.6, 0), (-8.8, 0)], '#fff0c0', .30)
            k = f.k(i, .35, .35)
            A.chair(p, -5.7, 0, 1.0, tone='#3f7f74')
            drop = 5 * (1 - eo(k))
            guest(p, -5.7, .1 + drop, 5.7, sit=True, near=(-3.6, 2.95 + drop), far=(-3.9, 2.95 + drop), tie='#2b3448')
            p.box(-4.9, 2.45, -2.3, 2.75, '#b8743e', edge=DARKWOOD, ew=.05)
            p.line([(-2.7, 2.5), (-2.7, 0)], DARKWOOD, .16)
            A.disc_paddle(p, -3.0, 3.3, .55, 7, YOU)
            p.box(-40, -6, 40, 0, '#8a5228')
            water(p, f.t, -40, 40, .24, -6, speed=1.0, amp=.05, streaks=30, foam=.2, a=.85)
        f.bloom(.5, 185)
        f.big(i, 'THIS IS YOU', 185, 140, WHITE, delay=.6)
    elif i == N('run2'):                                                                    # the twenty and a forest of numbers
        f.view(0, 7.2, 62 + 2 * f.since(i), 560)
        f.sky([(-20, '#03191c'), (10, '#0b2b2c')])
        f.art(A.hall_wall(False))
        with f.world() as p:
            p.box(-20, -4, 20, 30, '#03191c', .30)
            p.lamp(0, 9.5, 12, (.7, 1, .75), .35)
            A.rostrum(p, 6.2, 1.2, f.t, price='$1', s=1.15)
            A.bill(p, -.5, 10.2, 1.55, 4 * math.sin(f.t * 1.5))
            p.line([(-.5, 11.9), (-.5, 30)], '#f3e0b0', .1)
            r = np.random.default_rng(11)
            for row in range(3):
                for n in range(12):
                    u, v = r.random(2)
                    up = eo(cl(f.since(i, .9 + 1.0 * u) * 3.5))
                    x, y = -15.5 + n * 2.75 + row * .9, -3.4 - row * 1.15
                    tone = YOU if (row, n) == (2, 4) else A.LOOKS[(n + row * 3) % 10][0]
                    num = 7 if tone == YOU else int(10 + 80 * v)
                    top = y + 4.2 + 3.1 * up + .12 * math.sin(f.t * 3 + n)
                    p.disc(x, y + 4.0, .78, ('#33211c', '#6a3a20', '#141018', '#b9b0a4')[(n + row) % 4], squash=1.15)
                    p.poly(curve([(x - 1.35, y), (x - 1.15, y + 2.6), (x, y + 3.3), (x + 1.15, y + 2.6), (x + 1.35, y)], 6), shade(tone, .8 if tone != YOU else 1))
                    if up > .02:
                        p.line([(x + 1.0, y + 2.3), (x + 1.25, top - .8)], shade(tone, .9 if tone != YOU else 1.05), .62)
                        p.disc(x + 1.27, top - .6, .27, A.LOOKS[(n + row) % 10][1])
                        A.disc_paddle(p, x + 1.3, top + .5, .85, num, tone)
        f.bloom(.45, 190)
        bid(f, '$1')
    elif i == N('run3'):
        t = f.since(i)
        now = 2 if t < .55 else 5 if t < 1.1 else 9
        f.view(mix(-6, 6, f.k(i, 0, 3.4)), 3.2, 46, 560)
        f.sky([(-20, '#03191c'), (10, '#0b2b2c')])
        f.art(A.hall_wall(False))
        with f.world() as p:
            for x in np.arange(-45.5, 46, 13.):
                A.chandelier(p, x, 17.5, f.t)
            p.box(-60, -3, 60, 30, '#03191c', .15)
            water(p, f.t, -60, 60, .5, -4, speed=1.6, amp=.16, streaks=40)
            for n in range(5):
                A.boat(p, -27 + 11.5 * n + .7 * f.t % 3, 1.5 + .14 * math.sin(f.t * 2 + n), 2 * math.sin(f.t * 1.6 + n), f.t + n, .7, s=.62, looks=(n * 2, n * 2 + 3), number=(21 + 3 * n, 40 + 7 * n))
            water(p, f.t, -60, 60, -1.3, -16, speed=2.2, amp=.20, streaks=90)
            A.drift(p, f.t, -28, 28, -2.5, -9, 2, 16)
            for n in range(3):
                x = -18.5 + 17.5 * n + .5 * math.sin(f.t + n)
                if n == 1:
                    A.boat(p, x, -.2 + .15 * math.sin(f.t * 2.1), 2 * math.sin(f.t * 1.4), f.t, .8)
                else:
                    A.boat(p, x, -.2 + .15 * math.sin(f.t * 2.1 + n), 2 * math.sin(f.t * 1.4 + n), f.t + n * .4, .8, looks=(4 + n, 8 - n), number=(33 + n, 58 + n))
                if f.clean:
                    continue
            for n in range(7):
                u = (f.t * .7 + n * .31) % 1
                x = -17 + 5.8 * n
                ink(p, 'HA', x + .4 * math.sin(u * 5), 4.6 + 3.2 * u, 1.0 + .5 * (n % 2), CREAM, .9 * math.sin(math.pi * u), turn=12 * math.sin(n * 2), edge=INK, ew=.09)
        f.bloom(.45, 190)
        bid(f, f'${now}')
    elif i == N('run4'):                                                                       # one after the other, the numbers sink
        now = 12 + int(4 * f.k(i, .5, 2.2))
        f.view(0, 4.6, 66 + 1.5 * f.since(i), 560)
        f.sky([(-20, '#03191c'), (10, '#0b2b2c')])
        f.art(A.hall_wall(False))
        with f.world() as p:
            for x in np.arange(-45.5, 46, 13.):
                A.chandelier(p, x, 17.5, f.t)
            bank(p, -40, 40, .2, 6)
            for n in range(9):
                x = -13.2 + 3.2 * n
                down = eo(cl(f.since(i, .5 + .24 * ((n * 4) % 9)) * 2.2))
                top, skin, hair, style = A.LOOKS[n]
                A.held(p, x, .2, 5.7, 14 + 9 * n, top, 1 - down, skin=skin, hair=hair, style=style, r=.85, lean=5 * down, face=1)
            water(p, f.t, -40, 40, -1.5, -16, speed=2.4, amp=.18, streaks=80)
            A.drift(p, f.t, -18, 18, -2.5, -8, 2.4, 12)
            for n in range(4):                                                               # some are simply dropped
                u = cl(f.since(i, 1.0 + .5 * n) / 1.5)
                if u > 0:
                    A.disc_paddle(p, -11 + 7 * n + 2 * u, max(-1.4 + .2 * math.sin(f.t * 2 + n), 3.4 - 9 * u * u), .8, 23 + 18 * n, A.LOOKS[n * 2][0], 70 * u)
        f.bloom(.45, 190)
        bid(f, f'${now}')
    elif i == N('run5'):
        race(f, (0, 2.6, mix(44, 62, f.k(i, .4, 2.6))), 18, .55, 2.4, offset=2 + .8 * f.since(i))
        f.bloom(.45, 190)
        bid(f, '$18')
        f.big(i, 'TWO LEFT', 190, 150, WHITE, delay=.6)
    elif i in (N('run6'), N('run7')):
        race(f, f.track([(N('run6'), (.4, 1.85, 92)), (N('run7'), (-2.9, 2.3, 112))], .7), 18, .8, 3.2, offset=6 + 2.4 * f.since(N('run6')))
        f.bloom(.45, 190)
        six = i == N('run6')
        k = f.k(N('run7'), .25, .25)
        over_head(f, 2.9, 6.1, '$19' if k > .5 else '$17', YOU, f.k(N('run6'), .15, .2), 92)
        over_head(f, -3.0, 6.1, '$18', SHE, f.k(N('run6'), .95, .2), 92)
        if six:
            bid(f, '$18')
            f.tag('STOP NOW: -$17', 2.6, .0, RED, f.k(i, 2.1, .2), 76, 'c')
        else:
            f.tag('STOP NOW: -$18', -3.2, .1, RED, f.k(i, 1.5, .2), 72, 'c')
    elif i == N('run8'):
        t = f.since(i)
        off = 20 + 11 * t
        race(f, (0, 2.9, 58), 20, 1.2, 6.5, offset=off, posts=((40, '$20', '#8fcf98', INK), (28, '$19', CREAM, INK), (52, '$21', ALERT, CREAM)))
        f.shake(3)
        f.bloom(.45, 190)
        bid(f, '$20' if t < .7 else '$21', colour=GOLD if t < .7 else RED)
        f.big(i, 'PAST TWENTY', 190, 140, RED, delay=1.1)
    elif i == N('run9'):
        race(f, (0, 2.6, 70), 21, 1.2, .02, offset=42.1, still=1.0)
        import cv2
        k = .85 * f.k(i, 0, .25)
        f._bake()
        grey = cv2.cvtColor(cv2.cvtColor(f.img, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
        f.img = cv2.addWeighted(f.img, 1 - k, cv2.multiply(grey, (.78, .70, .55, 1.)), k, 0)
        f.s.pill(W / 2 - 46, 245, 32, 120, WHITE, .9, 6)
        f.s.pill(W / 2 + 14, 245, 32, 120, WHITE, .9, 6)
        over_head(f, 2.9, 6.1, '$21', YOU, 1, 92)
        over_head(f, -3.0, 6.1, '$20', SHE, 1, 92)
        f.big(i, 'NOBODY CAN WIN', 185, 145, WHITE, delay=1.1)
    elif i == N('run10'):                                                                      # two columns that only go down
        f.view(0, 0, 58, 560)
        f.sky([(-12, '#021012'), (2, '#0c4a48'), (12, '#06282b')])
        t = f.since(i)
        step = min(5, int(t * 2.1))
        with f.world() as p:
            A.rays(p, 0, 5, 24, f.t, '#35c9b0', .07)
            for s_, tone, n in ((-1, SHE, 20 + 2 * ((step + 1) // 2)), (1, YOU, 21 + 2 * (step // 2))):
                x = s_ * 5.2
                win = (step % 2 == 0) == (s_ > 0)
                loss = (n - 20) if win else n
                deep = 1.4 - (loss * .085 if win else 2.0 + loss * .17)
                p.box(x - 2.9, -6.2, x + 2.9, 1.4, '#031c1e', edge='#2a8a80', ew=.1)
                p.box(x - 2.7, deep, x + 2.7, 1.4, p.shade(0, 1.4, 0, deep, [(0, shade(tone, .95)), (1, shade(tone, .55))]))
                ink(p, f'-${loss}', x, -1.0, 2.0, CREAM, edge=INK, ew=.05)
                up = 0 if win else 1
                guest(p, x, 1.5, 4.5, top=tone, hair='#33211c' if s_ > 0 else '#141018', style='short' if s_ > 0 else 'bun', skin=A.SKIN if s_ > 0 else A.SKIN2, face=-s_, near=(x - s_ * (.5 + .8 * up), mix(6.9, 4.9, up)), far=(x - s_ * 1.2, mix(3.2, 4.3, up)))
            p.box(-20, 1.3, 20, 1.6, CREAM)
            ink(p, '0', -11.5, 1.9, 1.3, CREAM)
        f.bloom(.45, 190)
        f.big(i, 'LOSE LESS THAN HER', 150, 105, RED, delay=.8)
    elif i in (N('run11'), N('run12')):
        rich = f.k(N('run12'), .1, 1.6)
        f.view(*f.track([(N('run11'), (0, 4.6, 62)), (N('run12'), (4.5, 4.4, 84))], .9), 560)
        f.sky([(-8, '#071f22'), (0, '#c9b68e'), (12, '#efe2c4')])
        with f.world() as p:
            p.box(-40, 0, 40, 18, p.shade(0, 14, 0, 0, [(0, '#2a5f58'), (1, '#4f9a8a')]))
            for x in range(-38, 40, 4):
                p.line([(x, 0), (x, 18)], '#3a7a6e', .08)
            for n in range(4):                                                                # four years on the wall
                x, k = -1.5 + 4.2 * n, f.k(N('run11'), .9 + .35 * n, .25) * (1 - f.k(N('run12'), 0, .4))
                with p.at(x, 9.2, 3 * math.sin(n * 2.1), .7 + .3 * eo(k)):
                    A.card(p, 0, 0, 3.3, 3.6, CREAM, '#8a7a56', a=k)
                    p.box(-1.65, 1.0, 1.65, 1.8, ALERT, k)
                    ink(p, 'YEAR', 0, 1.14, .55, CREAM, k)
                    ink(p, str(n + 1), 0, -1.2, 1.9, INK, k)
            p.box(-40, -6, 40, 0, '#7a4a2c', edge=DARKWOOD, ew=.1)
            guest(p, -10.3, 1.0, 6.3, top='#3a4a66', hair='#8a8078', tie='#e0a93e', coat=True, near=(-8.6, 4.2), far=(-9.0, 4.0))
            guest(p, -6.6, 1.0, 5.9, top='#8a3f5a', hair='#5a3018', style='long', skin=A.SKIN, near=(-5.2, 4.1 + .3 * math.sin(f.t * 5)), far=(-5.4, 4.0))
            p.box(-13, 0, 13, 2.9, WOOD, edge=DARKWOOD, ew=.14)
            p.box(-13.5, 2.8, 13.5, 3.3, '#c9854a', edge=DARKWOOD, ew=.1)
            for x in (-9.75, -3.25, 3.25, 9.75):
                p.box(x - 2.6, .5, x + 2.6, 2.3, None, edge='#5a2c1c', ew=.14)
            for n in range(5):                                                                  # single twenties go out, bundles come in
                u = (f.t * .32 + n / 5) % 1
                A.bill(p, mix(-5.0, 1.2, u), 3.9 + 1.5 * math.sin(math.pi * u), .42, 20 * math.sin(u * 7), a=min(1, 6 * u, 6 * (1 - u)))
            money(p, 6.6, 3.3, 8 + 46 * rich, 7, .96)
        f.bloom(.35, 215)
        f.big(N('run12'), '$10,000 EARNED', 170, 140, GOLD, delay=.8)
    else:                                                                                       # the jetty at nineteen
        t = f.since(i)
        f.view(0, 3.0, 56, 560)
        x = mix(-15, 21, cl(t / 4.0) ** .85)
        f.sky([(-20, '#03191c'), (10, '#0b2b2c')])
        f.art(A.hall_wall(False))
        with f.world() as p:
            for q in np.arange(-45.5, 46, 13.):
                A.chandelier(p, q, 17.5, f.t)
            p.box(-60, -3, 60, 30, '#03191c', .25)
            p.box(-6, -.6, 6, .2, '#a86a38', edge=DARKWOOD, ew=.1)
            for q in (-5, 0, 5):
                p.box(q - .3, -10, q + .3, -.5, WOOD, edge=DARKWOOD, ew=.06)
            post(p, -4.2, .2, '$19', CREAM, INK, 4.2)
            p.lamp(1, 4, 8, (1, .9, .5), .4)
            guest(p, 1.0, .2, 6.2, top='#2f7a55', legs='#1c3a2a', hair='#1a1a1a', tie=BRASS, coat=True, near=(2.3, 5.9 + .25 * math.sin(f.t * 7)), far=(-.1, 3.0), cap='#1c2a24')
            p.poly(curve([(-1.0, .2), (-1.5, 1.8), (-.9, 2.7), (-.1, 2.7), (.45, 1.7), (.1, .2)], 6), '#c9a24a', edge='#6a4a14', ew=.1)
            ink(p, '$', -.52, .85, 1.15, '#4a3210')
            water(p, f.t, -60, 60, -1.6, -16, speed=6, amp=.28, streaks=110)
            A.drift(p, f.t, -24, 24, -2.6, -9, 6, 14)
            A.boat(p, x, -.5 + .2 * math.sin(f.t * 3), 2 * math.sin(f.t * 2.2), f.t, 1.3)
            for n in range(5):
                A.splash(p, x + 7 - 2.3 * n, -1.3, f.t + .2 * n, 1, seed=n)
        f.bloom(.45, 190)
        f.big(i, 'GREED GETS OFF HERE', 180, 125, GREEN, delay=1.5)


def s_motive(f, i0):
    """A bridge across the river, a hook, and a question."""
    i = f.i
    cam = f.track([(N('mot1'), (.6, 4.3, 66)), (N('mot2'), (1.2, 5.0, 77)), (N('mot3'), (.6, 7.1, 124))], .9)
    f.view(*cam, 560)
    f.sky([(-20, '#03191c'), (10, '#0b2b2c')])
    f.art(A.hall_wall(False), 6.5)
    jam = .25 * math.sin(f.t * 9)
    with f.world() as p:
        p.box(-60, -3, 60, 30, '#03191c', .35)
        water(p, f.t, -60, 60, -1.5, -16, speed=5, amp=.22, streaks=110)
        A.boat(p, -3.4 + .15 * jam, -.35 + .1 * jam, 1.5 * jam, f.t, 1, stroke=False)
        p.box(6.4, -12, 9.4, 1.0, '#c9b68e', edge='#8a7a56', ew=.12)                            # the pier he stands on
        p.box(5.9, .8, 9.9, 1.3, '#f4e8cc', edge='#8a7a56', ew=.08)
        guest(p, 8.2, 1.3, 6.0, top='#e9efe8', legs='#33414a', hair='#6a5a4a', face=-1, coat=True, tie='#1f6a5a', near=(6.7, 5.0), far=(7.2, 4.4))
        p.line([(6.9, 4.9), (3.7, 1.9), (3.9, 1.2), (4.5, 1.3)], '#8a98a0', .2)                 # boat hook
        p.box(7.0, 3.5, 8.1, 4.9, CREAM, edge=DARKWOOD, ew=.08)
        for q in range(3):
            p.line([(7.2, 4.5 - .3 * q), (7.9, 4.5 - .3 * q)], '#8a98a0', .05)
        if i == N('mot1'):
            A.say(p, 4.0, 8.6, 'WHY ARE YOU STILL HERE?', f.k(i, 1.5, .3), 1.0, tail=(1.4, -1))
        k2, k3 = f.k(N('mot2'), .5, .35), f.k(N('mot3'), .4, .35)
        for x, y, r in ((-.5, 5.9, .2), (-.1, 6.5, .32)):
            p.disc(x, y, r, CREAM, cl(k2 * 2))
        if k2 > 0:
            p.poly(curve([(-2.9, 8.6), (-1.9, 10.0), (1.0, 10.3), (3.8, 9.9), (4.7, 8.6), (3.5, 7.4), (.8, 7.0), (-1.9, 7.3)], 8), CREAM, k2)
            if k3 < .5:
                for n in range(5):
                    y = 8.65 + .25 * math.sin(f.t * 4 + n)
                    p.disc(-1.2 + 1.05 * n, y, .68, BRASS, 1, edge='#8a6420', ew=.09)
                    ink(p, '$', -1.2 + 1.05 * n, y - .36, .86, '#6a4a14')
            else:                                                                                  # a mirror with an empty face in it
                with p.at(.9, 8.65, 4 * math.sin(f.t * 2)):
                    p.disc(0, 0, 1.40, BRASS, squash=1.06)
                    p.disc(0, 0, 1.20, '#bfe6ea', squash=1.06)
                    p.disc(0, -.1, .60, A.SKIN, squash=1.15)
                    p.poly(curve([(-.62, .1), (-.5, .72), (.1, .82), (.62, .45), (.3, .35), (-.3, .35)], 6), '#33211c')
                    p.line([(-.9, .5), (-.3, 1.0)], '#ffffff', .12, .8)
    f.bloom(.45, 190)
    f.big(N('mot2'), 'FIRST: THE MONEY', 130, 105, GOLD, delay=.6)
    f.big(N('mot3'), 'LATER: SAVING FACE', 130, 105, RED, delay=.5)


# --- where the water comes from --------------------------------------------------------------------------------
def meadow(f, sun=1.):
    """Morning in the hills."""
    f.sky([(-14, '#8fd0b0'), (2, '#ffe9c0'), (9, '#9fd8ee'), (24, '#4f9fd8')])
    with f.world() as p:
        p.disc(11, 12.5, 2.1, '#fff4cc')
        p.lamp(11, 12.5, 11, (1, .95, .7), .45 * sun)
        for row, (tone, base, amp) in enumerate((('#7fb0c8', 5.0, 2.6), ('#5f9fa0', 3.4, 2.0), ('#4f9a74', 1.8, 1.1))):
            p.poly([(-60, -20)] + [(q, base + amp * math.sin(q * (.13 + .05 * row) + row * 2.2) + .5 * amp * math.sin(q * .37 + row)) for q in np.arange(-60, 61, 1.5)] + [(60, -20)], tone)
        for n in range(5):
            x = (-30 + 14 * n + f.t * .5) % 64 - 32
            for d, r in ((-1.3, .8), (0, 1.15), (1.3, .75)):
                p.disc(x + d, 11.5 + (n % 3) * 1.1, r, '#ffffff', .75, squash=.7)


def grass(p, x0, x1, y, seed=1, tone='#3f8a54'):
    r = np.random.default_rng(seed)
    for u, e in r.random((int((x1 - x0) * 5), 2)):
        x = x0 + u * (x1 - x0)
        p.line([(x, y - .1), (x + .25 * (e - .5), y + .25 + .4 * e)], tone if e > .5 else '#58a868', .08)


def rug(p, x, y, s, n, a=1.):
    tones = [('#a8324a', '#f0d8a0', '#1f4a6a'), ('#1f4a6a', '#e0a93e', '#a8324a'), ('#6a2a4a', '#f4c8a0', '#2f7a6d')][n % 3]
    with p.at(x, y, 0, s):
        p.box(-1.9, -1.25, 1.9, 1.25, tones[0], a, edge=tones[2], ew=.16)
        p.box(-1.55, -.92, 1.55, .92, None, a, edge=tones[1], ew=.10)
        for q in (-.8, 0, .8):
            p.poly([(q - .42, 0), (q, .62), (q + .42, 0), (q, -.62)], tones[1], a)
            p.poly([(q - .22, 0), (q, .32), (q + .22, 0), (q, -.32)], tones[2], a)
        for q in np.arange(-1.15, 1.2, .2):
            for e in (-1, 1):
                p.line([(e * 1.95, q), (e * 2.2, q)], tones[1], .06, a)


def camera(p, x, y, s, n=0, a=1.):
    with p.at(x, y, 0, s):
        p.box(-1.6, -1.0, 1.6, .85, '#2c343c', a, edge='#10161c', ew=.1, r=.22)
        p.box(-.55, .8, .55, 1.25, '#2c343c', a, edge='#10161c', ew=.08, r=.1)
        p.box(-1.6, -.1, 1.6, .25, ('#8a4a3a', '#3a5a6a', '#4a6a4a')[n % 3], a)
        p.disc(0, -.1, .85, '#151b21', a)
        p.disc(0, -.1, .62, '#3a6a9a', a)
        p.disc(-.2, .12, .17, '#dff2ff', a)
        p.box(-1.35, .9, -.9, 1.08, ALERT, a)


def s_low(f, i0):
    i = f.i
    if i <= N('low2'):
        f.view(*f.track([(N('low1'), (.5, 3.1, 78)), (N('low2'), (1.6, 1.1, 120))], .9), 560)
        meadow(f)
        with f.world() as p:
            p.poly([(-30, -12), (-30, .9), (-8, .8), (-4.6, .55), (-3.4, -.6), (-1, -1.1), (30, -1.5), (30, -12)], p.shade(0, 1, 0, -6, [(0, '#c9a870'), (1, '#6a5232')]))
            grass(p, -24, -4.6, .7, 3)
            r = np.random.default_rng(5)
            for u, d, e in r.random((70, 3)):                                     # pebbles you can count through the water
                q = -2.5 + 20 * u
                p.disc(q, -1.35 - .02 * q - .5 * d, .18 + .30 * e, ('#e8d8b8', '#b8a88a', '#8f9a90', '#d0a888')[int(d * 4)], edge='#8a7452', ew=.03, squash=.6)
            water(p, f.t, -3.9, 30, -.25, -1.25, speed=1.1, amp=.05, streaks=26, a=.55, light='#9fead8', mid='#5fcfc0', deep='#4fb8a8', foam=.25)
            bob = .06 * math.sin(f.t * 2)
            A.boat(p, 6.4, .55 + bob, .8 * math.sin(f.t * 1.2), f.t, 1, you=False, she=False, s=.95)
            p.line([(10.6, 1.2), (10.6, 6.0)], DARKWOOD, .16)                       # the flag
            p.poly([(10.6, 6.0)] + [(10.6 - q, 6.0 + .14 * math.sin(q * 2.2 + f.t * 5)) for q in np.linspace(0, 3.4, 9)] + [(10.6 - q, 4.0 + .14 * math.sin(q * 2.2 + f.t * 5)) for q in np.linspace(3.4, 0, 9)], CREAM, edge=DARKWOOD, ew=.06)
            ink(p, '$1', 8.95, 4.35, 1.5, '#1f6a5a')
            p.box(2.0, 1.0 + bob, 11.0, 1.32 + bob, ALERT)                               # tied like a present
            for e in (-1, 1):
                p.poly(curve([(3.2, 1.2), (3.2 + e * 1.2, 2.3), (3.2 + e * 1.7, 1.5), (3.2 + e * .9, 1.05)], 7), ALERT, edge='#a81f2c', ew=.06)
            p.disc(3.2, 1.25, .28, '#a81f2c')
            k = f.k(N('low2'), .3, 1.0)
            guest(p, -5.6 + 1.0 * k, .72, 5.9, step=.10 + .25 * k, near=(-3.9 + k, 4.1), far=(-4.9, 3.2), lean=5 * k)
        f.bloom(.35, 222)
        f.big(N('low1'), 'WHY GET IN?', 180, 140, WHITE, delay=.2)
        f.big(N('low2'), 'IT LOOKS LIKE A GIFT', 165, 120, WHITE, delay=1.3)
    elif i == N('low3'):
        f.view(0, 0, 62, 560)
        f.sky([(-10, '#0a3a44'), (0, '#1a6a72'), (10, '#0a3a44')])
        with f.world() as p:
            for row in range(2):
                for n in range(7):
                    x = (n * 5.6 + (1 if row else -1) * f.t * 1.1 + row * 2.8) % 39.2 - 19.6
                    y = 2.55 - 5.5 * row + .15 * math.sin(f.t * 2 + n)
                    A.card(p, x, y, 5.0, 4.9, CREAM, '#c9b68e')
                    (rug if row == 0 else camera)(p, x, y + .55, 1.0 if row == 0 else 1.05, n)
                    p.box(x - 2.1, y - 2.15, x + .6, y - 1.25, '#1f8a74', r=.15)
                    ink(p, 'BID', x - .75, y - 2.0, .62, CREAM)
                    face = .5 + .5 * math.sin(n * 2.1)
                    A.face_clock(p, x + 1.55, y - 1.7, .42, face)
        f.bloom(.3, 222)
        f.big(i, 'RUGS AND CAMERAS', 150, 110, WHITE, delay=1.5, back=True)
    elif i <= N('low6'):                                                       # two ways into the same river
        f.view(*f.track([(N('low4'), (0, 4.6, 52)), (N('low5'), (0, 6.4, 54)), (N('low6'), (1.2, 7.6, 50))], .9), 560)
        meadow(f)
        t4 = N('low4')
        with f.world() as p:
            water(p, f.t, -8, 8, -1.2, -14, speed=1.6, amp=.12, streaks=30, light='#6fe0c8')
            A.drift(p, f.t, -5.9, 2.4, -2, -9, 1.0, 6)
            p.box(-40, -12, -6.2, 2.6, p.shade(0, 3, 0, -8, [(0, '#b8a68a'), (1, '#4a4438')]), edge='#6a5e48', ew=.12)      # the quay
            for y in np.arange(1.3, -6, -1.3):
                p.line([(-40, y), (-6.2, y)], '#8a7c62', .08)
            p.box(-40, 2.5, -5.8, 2.95, '#e8dcc0', edge='#6a5e48', ew=.07)
            p.poly([(40, -12), (40, 1.7), (16, 1.4), (9.5, .1), (3.6, -1.35), (2.0, -3), (1.0, -12)], p.shade(0, 1, 0, -8, [(0, '#f4dca4'), (1, '#a88450')]))
            for k_, x, y, word, tone in ((.3, -11.6, 2.9, 'HIGH START', '#c9574a'), (1.3, 12.6, 1.2, 'LOW START', '#1f8a74')):
                k = f.k(t4, k_, .3)
                post(p, x, y - 1.6 * (1 - k), word, tone, CREAM, 8.0, .82)
            r = np.random.default_rng(6)
            someone(p, 7, -8.2, 2.95, 5.2, near=(-7.2, 5.4), far=(-8.6, 5.0))
            someone(p, 9, -15.4, 2.95, 5.2, near=(-14.5, 5.9), far=(-15.4, 5.4))
            n_ = 9
            for n in range(n_):
                u = cl(f.since(t4, 1.5 + .16 * n) * .30)
                x = mix(23, 6.2 - 1.9 + n * 1.05, ss(u))
                y = np.interp(x, [3.6, 9.5, 16, 40], [-1.35, .1, 1.4, 1.7])
                someone(p, n, x, y, 4.9, face=-1, step=.6 * math.sin(f.t * 7 + n) * (0 < u < 1), near=(x - 1.0, y + 2.5 + .3 * math.sin(f.t * 3 + n)))
            q5, q6 = f.k(N('low5'), .2, .5), f.k(N('low6'), .1, 1.0)
            for x, y, top, tone in ((-11.6, 11.1, .4 + .8 * eo(q6), '#c9574a'), (12.6, 9.4, .4 + 5.0 * eo(q6), '#1f8a74')):     # the last price, on top of the sign
                if q5 > 0:
                    p.box(x - .16, y - .3, x + .16, y + top * q5 + .3, WOOD, q5)
                    yy = y + top * q5
                    p.box(x - 1.9, yy, x + 1.9, yy + 2.1, INK if q6 < .25 else tone, q5, edge=CREAM, ew=.14, r=.2)
                    ink(p, '?' if q6 < .25 else '$' if tone == '#c9574a' else '$$$', x, yy + .42, 1.5, CREAM, q5)
        f.bloom(.35, 222)
        f.big(N('low5'), 'WHICH ONE ENDS HIGHER?', 150, 105, WHITE, delay=.2)
        f.big(N('low6'), 'THE LOW START', 150, 130, GOLD, delay=.3)
    else:                                                                       # the beach
        k = f.k(N('low8'), 0, 1.2)
        f.view(mix(1.5, -3.6, k), mix(2.6, 2.3, k), mix(56, 74, k), 560)
        meadow(f)
        with f.world() as p:
            p.poly([(40, -12), (40, 2.2), (14, 1.6), (5.5, .1), (.2, -1.35), (-8, -4.5), (-20, -9), (-40, -12)], p.shade(0, 1, 0, -8, [(0, '#f4dca4'), (1, '#8a6c44')]))
            post(p, -10.8, -4, 'DEEP', ALERT, CREAM, 8.4, .9)
            at = lambda x: np.interp(x, [-20, -8, .2, 5.5, 14, 40], [-9, -4.5, -1.35, .1, 1.6, 2.2])
            for n in range(26):                                                      # one after the other walks in
                u = (f.t * .045 + n / 26) % 1 if i == N('low7') else (n / 26 + .01 * math.sin(f.t + n))
                x = mix(19, -11.5, u) if i == N('low7') else mix(1.5, -14.8, (n + .5) / 26) + .15 * math.sin(f.t * 1.3 + n)
                y = max(at(x), -4.15 + .12 * math.sin(f.t * 2 + n)) + (.25 * (n % 3) if i == N('low8') else 0)
                someone(p, n, x, y, 5.2 + .25 * (n % 3), face=-1, step=.55 * math.sin(f.t * 6 + n) * (y > -2.4), near=(x - 1.1, y + (4.9 + .5 * math.sin(f.t * 3 + n) if n % 4 == 0 else 2.7)))
            with p.clip([(-60, 6), (.9, 6), (.35, -1.3), (-8, -4.5), (-20, -9), (-60, -12)]):
                water(p, f.t, -40, 3.4, -1.25, -12, speed=1.4, amp=.10, streaks=70, a=.72, light='#8fe8d4')
            if i == N('low8'):
                q = f.k(i, .2, 1.4)
                guest(p, mix(4.6, 1.6, q), at(mix(4.6, 1.6, q)) + .05, 5.9, face=-1, step=.5 * math.sin(f.t * 6) * (q < 1), near=(mix(4.6, 1.6, q) - 1.3, 3.6), lean=4)
                A.ripple(p, mix(4.6, 1.6, q) - .1, -1.15, .7, f.t, .9)
        f.bloom(.35, 222)
        f.big(N('low7'), 'A LOW PRICE IS A BEACH', 150, 110, WHITE, delay=.2)
        f.big(N('low8'), 'IT LOOKS SAFE', 150, 130, WHITE, delay=1.2)


# --- the cows ------------------------------------------------------------------------------------------------------------
BODY = [(-3.0, 3.3), (-3.15, 4.3), (-2.6, 4.95), (-1.2, 4.95), (.6, 4.80), (1.9, 5.05), (2.7, 5.55), (3.2, 5.0), (3.1, 3.9), (2.5, 3.0), (1.6, 2.5), (-.6, 2.35), (-1.9, 2.45)]


def cow(p, x, y, s=1., kind=0, face=1, a=1.):
    """A fiberglass cow on a plinth; every kind has its own paint."""
    base, one, two = [('#f4f0e4', '#e8503a', '#3f7fc4'), ('#2c3f7a', '#ffd25a', '#8fb8ff'), ('#ffb03a', '#c8405a', '#6a2a6a'), ('#35a88f', '#fff0c0', '#0f5a52'), ('#e88aa0', '#ffffff', '#a8325a'), ('#8fcf98', '#23583c', '#eafbe8')][kind % 6]
    dark = shade(base, .5)
    with p.at(x, y, 0, s, sx=s * face):
        p.box(-3.5, -.7, 3.5, 0, '#b8b2a4', a, edge='#6a665c', ew=.1)
        for q, tone in ((-2.2, .72), (1.5, .72), (-2.6, 1), (2.1, 1)):
            p.poly([(q - .36, 3.3), (q + .42, 3.3), (q + .26, 1.4), (q + .30, .1), (q - .30, .1), (q - .22, 1.5)], shade(base, tone), a, edge=dark, ew=.06)
            p.box(q - .34, 0, q + .34, .38, '#33302c', a)
        p.line(curve([(-3.0, 4.4), (-3.6, 3.9), (-3.6, 2.6), (-3.5, 1.9)], 8, False), shade(base, .8), .17, a)
        p.disc(-3.5, 1.7, .26, dark, a, squash=1.5)
        p.poly(curve([(-1.5, 2.55), (-1.2, 1.95), (-.5, 1.95), (-.3, 2.5)], 6), '#f4b0a8', a)
        body = curve(BODY, 8)
        p.poly(body, base, a, edge=dark, ew=.08)
        with p.clip(body):
            r = np.random.default_rng(kind + 2)
            if kind % 6 == 0:
                for u, v, e in r.random((26, 3)):
                    p.disc(-3 + 6.2 * u, 2.3 + 3.1 * v, .18 + .28 * e, one if e > .5 else two, a)
            elif kind % 6 == 1:
                for u, v, e in r.random((40, 3)):
                    p.disc(-3 + 6.2 * u, 3 + 2.6 * v, .06 + .08 * e, two, a)
                p.disc(-.8, 4.2, .55, one, a)
                for q in np.arange(-3, 3.4, .55):
                    p.box(q, 2.2, q + .42, 2.9 + .8 * r.random(), '#101a3c', a)
            elif kind % 6 == 2:
                for q in range(7):
                    p.line([(v, 2.6 + .45 * q + .22 * math.sin(v * 2 + q)) for v in np.linspace(-3.4, 3.4, 20)], one if q % 2 else two, .2, a)
            elif kind % 6 == 3:
                for q in np.arange(-3, 3.5, .85):
                    for v in np.arange(2.5, 5.6, .8):
                        for w in range(5):
                            an = w * 1.257
                            p.disc(q + .2 * math.cos(an), v + .2 * math.sin(an), .13, one, a)
                        p.disc(q, v, .1, two, a)
            elif kind % 6 == 4:
                for q in np.arange(-5, 5, .7):
                    p.line([(q, 2), (q + 2.4, 5.8)], one, .22, a)
            else:
                for u, v, e in r.random((12, 3)):
                    p.poly(curve([(-3 + 6.2 * u + (.3 + .4 * e) * math.cos(w), 2.5 + 2.8 * v + (.3 + .3 * e) * math.sin(w * 1.1)) for w in (0, 1.3, 2.5, 3.8, 5.1)], 5), one, a)
            for w in np.linspace(.9, .1, 6):
                p.line([(q, 2.35 + .1 * math.sin(q)) for q in np.linspace(-3, 3, 8)], '#000000', w, .045 * a)
        p.poly(curve([(2.6, 5.3), (2.75, 6.1), (3.4, 6.35), (4.0, 5.9), (4.75, 4.95), (4.7, 4.45), (4.1, 4.3), (3.4, 4.6)], 7), base, a, edge=dark, ew=.08)     # head
        p.poly(curve([(4.2, 5.1), (4.8, 4.95), (4.78, 4.42), (4.15, 4.3), (3.95, 4.7)], 6), '#f4b0a8', a)
        p.disc(4.5, 4.68, .07, '#6a3a3a', a)
        p.disc(3.55, 5.6, .12, INK, a)
        p.poly(curve([(2.75, 6.0), (2.1, 6.25), (2.0, 5.9), (2.6, 5.65)], 6), shade(base, .85), a, edge=dark, ew=.06)
        for q in (2.95, 3.4):
            p.line(curve([(q, 6.25), (q - .05, 6.75), (q + .25, 7.05)], 6, False), '#efe6d0', .17, a)


@functools.lru_cache(None)
def chicago():
    """Towers by the lake on a summer evening; none of them is a real one."""
    def paint(p):
        r = np.random.default_rng(14)
        for row, (tone, lo, hi) in enumerate((('#a87a9a', 12, 27), ('#6a4f86', 8, 21), ('#3d3568', 4, 14))):
            x = -48 + row
            while x < 48:
                w, h = 2.6 + 3.2 * r.random(), lo + (hi - lo) * r.random()
                p.box(x, 0, x + w, h, tone)
                if r.random() < .3:
                    p.line([(x + w / 2, h), (x + w / 2, h + 3.5)], tone, .16)
                if r.random() < .4:
                    p.box(x + w * .2, h, x + w * .8, h + 1.1, tone)
                for a in np.arange(x + .35, x + w - .4, .62):
                    for b in np.arange(1.2, h - .5, .85):
                        if r.random() < .34 + .1 * row:
                            p.box(a, b, a + .32, b + .45, ('#ffd9a0', '#ffe9c4', '#f4b0a0')[r.integers(3)], .85)
                x += w + .3 * r.random()
        p.box(-48, -2, 48, 1.3, '#4a3f5c')
    return Art(-48, -2, 48, 32, 22, paint, grain=.03)


def town(f):
    f.sky([(-16, '#2a2450'), (1, '#ffb98a'), (11, '#f08a8a'), (28, '#5a4a9a')])
    f.art(chicago(), .25 * f.cx, 0)
    with f.world() as p:
        p.box(-60, -3.2, 60, 0, '#d8c8c0', edge='#8a7a86', ew=.1)
        for x in range(-60, 60, 3):
            p.line([(x, -3.2), (x + .6, 0)], '#b8a8a8', .07)
        p.box(-60, -3.7, 60, -3.0, '#a89aa4')


def s_cows(f, i0):
    i = f.i
    if i == N('cow1'):
        f.view(mix(-9, 9, f.k(i, 0, 4.2)), 3.6, 56, 560)
        town(f)
        with f.world() as p:
            for n in range(7):
                cow(p, -25.5 + 8.6 * n, .7, .86, n, 1 if n % 2 else -1)
            for n in range(9):
                x = -27 + 6.9 * n + (1 if n % 2 else -1) * .9 * f.since(i)
                someone(p, n, x, -2.6, 5.2, face=1 if n % 2 else -1, step=.65 * math.sin(f.t * 5.5 + n), near=(x + (1 if n % 2 else -1) * 1.1, 2.3) if n % 3 == 0 else None)
            water(p, f.t, -60, 60, -4.4, -14, speed=1.5, amp=.14, streaks=70)
        f.bloom(.4, 205)
        f.big(i, 'CHICAGO, 1999', 185, 145, WHITE, delay=.2)
    elif i in (N('cow2'), N('cow3'), N('cow4'), N('cow5')):
        up = eo(f.k(N('cow4'), .5, 1.2)) * (i <= N('cow5'))
        f.view(*f.track([(N('cow2'), (-2.0, 3.9, 74)), (N('cow3'), (.4, 4.3, 82)), (N('cow4'), (.4, 7.1, 56)), (N('cow5'), (.2, 10.0, 80))], .9), 560)
        f.sky([(-20, '#03191c'), (10, '#0b2b2c')])
        f.art(A.hall_wall(False), 6.5)
        kind = int(f.since(N('cow2')) / .62) % 6 if i == N('cow2') else 2
        lift = 6.2 * up
        with f.world() as p:
            p.box(-50, -3, 50, 30, '#03191c', .30)
            p.poly([(-1.6, 30), (2.4, 30), (6.2, -1), (-5.6, -1)], '#fff0c0', .20)
            for n in range(14):                                                      # bidders on the near bank, from behind
                x = -17 + 2.7 * n
                top = A.LOOKS[(n * 3) % 10][0]
                a = .5 + .5 * math.sin(f.t * 2.4 + n * 1.9)
                if a > .6 and i != N('cow5'):
                    p.line([(x + .8, -2.9), (x + .95, -.5 + a)], shade(top, .7), .5)
                    A.disc_paddle(p, x + .95, .2 + a, .68, 11 + 6 * n, top)
            if up > 0:                                                                 # the money lifts it
                money(p, .3, 0, 50 * up, 5, 1.0) if lift < .1 else None
                for row in range(int(lift / .62) + 1):
                    money(p, .3, .62 * row, 5, 5, 1.0)
            p.box(-5.2, -1.6, 5.8, .02, WOOD, edge=DARKWOOD, ew=.12)
            p.box(-5.6, -.2, 6.2, .12, '#c9854a', edge=DARKWOOD, ew=.08)
            cow(p, .3, .8 + lift, .92, kind)
            A.rostrum(p, -11.6, 0, f.t, hit=ss(1 - abs(f.since(N('cow4'), 1.9)) / .25) if i == N('cow4') else 0, price='LOT 8')
            if i >= N('cow3'):
                k = f.k(N('cow3'), .5, .3)
                val = 4000 + 28300 * eo(f.k(N('cow4'), .5, 1.2))
                word = '$4,000' if val < 4100 else f'${int(val // 100 * 100):,}' if up < .99 else '$32,000+'
                if i < N('cow5'):
                    with p.at(7.3, 5.2 + lift, 6 * math.sin(f.t * 2)):                     # the tag on its ear
                        p.poly([(-2.6, 0), (-1.8, 1.1), (2.9, 1.1), (2.9, -1.1), (-1.8, -1.1)], CREAM if up < .5 else '#ffd25a', k, edge=DARKWOOD, ew=.1)
                        p.disc(-1.95, 0, .2, DARKWOOD, k)
                        ink(p, word, .55, -.5, 1.35, INK, k, fit=4.1)
            if i == N('cow5'):
                k = f.k(i, .3, .5)
                for e in (-1, 1):
                    p.poly(curve([(-.6, 10.6), (-.6 + e * 1.5, 12.0), (-.6 + e * 2.1, 10.7), (-.6 + e * 1.0, 10.0)], 7), ALERT, k, edge='#a81f2c', ew=.07)
                    p.poly([(-.6, 10.6), (-.6 + e * .5, 8.7), (-.6 + e * 1.1, 8.9), (-.6 + e * .35, 10.5)], ALERT, k, edge='#a81f2c', ew=.06)
                p.disc(-.6, 10.6, .4, '#a81f2c', k)
                for n in range(7):
                    u = (f.t * .4 + n / 7) % 1
                    x = -8 + 2.7 * n + .5 * math.sin(f.t * 2 + n)
                    from studio.mind import heart
                    heart(p, x, 6.5 + 7 * u, .55, '#ff8a9a', .9 * math.sin(math.pi * u) * k)
        f.bloom(.45, 195)
        f.big(N('cow2'), 'PAINTED BY ARTISTS', 165, 115, WHITE, delay=.5)
        f.big(N('cow3'), 'ESTIMATE: $4,000', 165, 120, WHITE, delay=.9)
        f.big(N('cow4'), 'PAID: $32,000', 165, 140, GOLD, delay=1.0)
        f.big(N('cow5'), 'PARTLY KINDNESS', 150, 120, WHITE, delay=.9)
    elif i == N('cow6'):                                                                     # the rope with the number you gave yourself
        f.view(mix(-4, 2.5, f.k(i, .4, 3)), 2.7, 66, 560)
        f.sky([(-20, '#03191c'), (10, '#0b2b2c')])
        f.art(A.hall_wall(False))
        with f.world() as p:
            p.box(-60, -3, 60, 30, '#03191c', .2)
            water(p, f.t, -60, 60, -1.3, -16, speed=3, amp=.2, streaks=90)
            post(p, 6.6, -1.5, 'MY LIMIT', ALERT, CREAM, 7.2, .95)
            x = mix(-9, 4.4, f.k(i, .3, 3.4))
            A.boat(p, x, -.15 + .15 * math.sin(f.t * 2.2), 1.5 * math.sin(f.t * 1.5), f.t, .9)
            for n in range(6):                                                                  # the rope with its floats, just in front of them
                yy = -1.2 - 1.15 * n
                p.disc(6.6 + .1 * math.sin(f.t * 2 + n), yy, .36, ALERT if n % 2 else CREAM, edge=DARKWOOD, ew=.06)
            p.line([(6.6, 5), (6.6, -7.5)], ALERT, .10, .6)
        f.bloom(.45, 190)
        f.big(i, 'WHEN DO THEY CROSS IT?', 165, 110, WHITE, delay=1.7)
    else:                                                                                         # from above: where the line is broken
        f.view(mix(-5, 3.5, f.k(i, 1.4, 1.2)), 0, mix(54, 62, f.k(i, 1.4, 1.2)), 560)
        f.sky([(-12, '#2f6a4a'), (0, '#3f8a5c'), (12, '#2f6a4a')])
        with f.world() as p:
            low = [(x, -5.2 + 2.9 * ss((x + 6) / 20) + .3 * math.sin(x * .8)) for x in np.linspace(-26, 26, 60)]
            top = [(x, 5.2 - 2.9 * ss((x + 6) / 20) + .3 * math.sin(x * .7 + 2)) for x in np.linspace(-26, 26, 60)]
            p.poly(low + top[::-1], p.shade(-20, 0, 20, 0, [(0, '#2ba592'), (.6, '#168074'), (1, '#0d5f5e')]), edge='#e8d8a8', ew=.5)
            r = np.random.default_rng(9)
            for u, v, e in r.random((90, 3)):
                sp = 1.6 + 2.5 * u
                x = -26 + (u * 52 + f.t * sp) % 52
                half = 5.0 - 2.9 * ss((x + 6) / 20)
                p.line([(x, (v * 2 - 1) * half * .9), (x + 1 + e + sp * .3, (v * 2 - 1) * half * .9)], FOAM, .07, .4)
            for n in range(17):                                                                      # the loud crowd, far from its limit
                x, y = -20.5 + 2.45 * (n % 6) + .8 * (n // 6) + .2 * math.sin(f.t + n), 2.7 - 2.6 * (n // 6) + .3 * math.sin(f.t * 1.4 + n * 2)
                p.poly(curve([(x - 1.0, y), (x - .3, y + .5), (x + 1.1, y), (x - .3, y - .5)], 6), WOOD, edge=DARKWOOD, ew=.08)
                for d in (-.35, .35):
                    p.disc(x + d, y, .26, A.LOOKS[(n * 2 + int(d > 0)) % 10][0], edge=INK, ew=.05)
            k = f.k(i, 1.5, .4)
            p.line([(8.3, 2.6), (8.3, -2.6)], ALERT, .34)
            go = 9.8 + .8 * math.sin(f.t * .9) + 2 * f.k(i, 1.6, 2.2)
            for d, tone, yy in ((0, SHE, .85), (1.2, YOU, -.85)):
                x = go + d
                p.poly(curve([(x - 1.2, yy), (x - .3, yy + .6), (x + 1.35, yy), (x - .3, yy - .6)], 6), WOOD, edge=DARKWOOD, ew=.08)
                p.disc(x, yy, .42, tone, edge=CREAM, ew=.08)
                for n in range(3):
                    p.line([(x - 1.4 - .5 * n, yy + .3 - .1 * n), (x - 2.0 - .5 * n, yy + .5)], FOAM, .09, .7)
            p.disc(go + .6, 0, 2.6, None, k, edge='#ffd25a', ew=.22)
            ink(p, 'LIMIT', 8.3, 3.0, 1.1, CREAM, edge=INK, ew=.1)
        f.bloom(.3, 215)
        f.big(i, 'NOT HERE. AT THE END.', 165, 120, WHITE, delay=1.5)


# --- one rival and a clock ----------------------------------------------------------------------------------------------------
def letter(p, f, k, contest):
    """The message on the screen."""
    p.box(-8.6, -4.9, 8.6, 5.3, '#22303a', edge='#0c1418', ew=.2, r=.5)
    p.box(-8.0, -4.3, 8.0, 4.7, CREAM, r=.15)
    p.poly([(-11, -5.9), (11, -5.9), (8.8, -4.9), (-8.8, -4.9)], '#8a98a0', edge='#3a464c', ew=.1)
    tone = mix_hex('#8a98a0', ALERT, contest)
    p.box(-8.0, 2.9, 8.0, 4.7, tone)
    ink(p, 'NEW MESSAGE', -7.3, 3.35, .95, CREAM, align='l')
    ink(p, 'YOU WERE OUTBID', 0, .95, 1.75, INK, fit=14)
    a = 1 - contest
    for n, w in enumerate((11.5, 9.4, 10.6)):
        p.line([(-6.4, -.2 - .9 * n), (-6.4 + w, -.2 - .9 * n)], '#c9bfa8', .3, a)
    if contest > 0:
        for s_, tone, hair, style, skin in ((-1, YOU, '#33211c', 'short', A.SKIN), (1, SHE, '#141018', 'bun', A.SKIN2)):
            with p.clip([(-7.6, -4.2), (7.6, -4.2), (7.6, .9), (-7.6, .9)]):
                guest(p, s_ * mix(9, 4.3, eo(contest)), -4.9, 5.6, top=tone, hair=hair, style=style, skin=skin, face=-s_, near=(s_ * mix(9, 3.2, eo(contest)), -1.0), far=(s_ * 4, -2.2), a=contest)
        ink(p, 'VS', 0, -2.9, 2.4, ALERT, contest)


def s_rival(f, i0):
    i = f.i
    if i == N('riv1'):
        k = f.k(i, 1.2, .5)
        f.view(0, 4.0, mix(62, 82, f.k(i, 1.0, 1.0)), 560)
        f.sky([(-20, '#03191c'), (10, '#0b2b2c')])
        f.art(A.hall_wall(False), 6.5)
        with f.world() as p:
            p.box(-50, -6, 50, 30, '#03191c', mix(.25, .62, k))
            bank(p, -40, 40, 0, 8)
            for row in range(2):
                for n in range(13):
                    x = -19 + 3.1 * n + 1.5 * row
                    if row == 1 and abs(x) < 1.6:
                        continue
                    bounce = .22 * abs(math.sin(f.t * 5 + n * 1.7 + row)) * (1 - k)
                    someone(p, n + row * 3, x, .5 - .5 * row + bounce, 5.3, grey=mix(.25, .88, k), face=1 if n % 2 else -1, near=(x + .9, 5.6 + bounce) if (n + row) % 3 == 0 else None)
            p.lamp(0, 3.5, 7, (.45, .6, 1), .55 * k)
            guest(p, 0, .05, 5.9, top=SHE, hair='#141018', style='bun', skin=A.SKIN2, face=-1 if k > .4 else 1, near=(-1.7, 5.2) if k > .4 else (1.2, 3), far=(.6, 2.6))
            if k > .4:
                A.disc_paddle(p, -1.95, 6.1, .85, 12, SHE)
                p.line([(-1.75, 5.1), (-1.9, 5.5)], '#c98a4e', .16)
        f.bloom(.5, 185)
        f.big(i, 'ONE RIVAL', 175, 150, WHITE, delay=1.5)
    elif i <= N('riv3'):
        f.view(0, 0, f.track([(N('riv2'), (62,)), (N('riv3'), (66,))], .8)[0] + f.since(i), 595)
        f.sky([(-9, '#06282b'), (0, '#15645e'), (9, '#06282b')])
        c = f.k(N('riv3'), .3, .5)
        with f.world() as p:
            A.rays(p, 0, 0, 22, f.t, '#ff8a6a' if c > .5 else '#5fd0c0', .09)
            letter(p, f, 1, c)
        f.bloom(.3, 222)
        f.big(N('riv2'), 'ONE EMAIL', 165, 125, WHITE, delay=.5)
        f.big(N('riv3'), 'NOW IT IS A CONTEST', 165, 125, GOLD, delay=.6)
    elif i <= N('riv5'):
        two = [f.k(N('riv5'), .15, .3), f.k(N('riv5'), .75, .3)]
        f.view(0, 0, 58 + .7 * f.since(N('riv4')), 560)
        f.sky([(-9, '#06282b'), (0, '#12524e'), (9, '#06282b')])
        with f.world() as p:
            p.box(-20, -12, 20, -4.6, '#0a3a38')
            bump = .5 * (two[0] + two[1])
            for n, x in enumerate((-9.9, 9.9)):                                      # two halves that only work together
                k = two[n]
                p.disc(x, .6, 4.5, mix_hex('#3f7074', (SHE, ALERT)[n], k), edge=mix_hex('#4a6a6a', '#fff0c0', k), ew=.28)
                p.lamp(x, .6, 8, (.5, .6, 1) if n == 0 else (1, .4, .35), .4 * k)
                if n == 0:
                    with p.clip([(x + 4.3 * math.cos(q), .6 + 4.3 * math.sin(q)) for q in np.linspace(0, 6.3, 40)]):
                        guest(p, x - .3, -6.6, 9.6, top=mix_hex('#4a6060', SHE, k), hair='#141018', style='bun', skin=mix_hex('#6a8080', A.SKIN2, k), face=1)
                else:
                    A.face_clock(p, x, .6, 3.1, mix(.5, .06, f.k(N('riv5'), .7, 1.6)), ALERT, mix(.35, 1, k))
            for s_ in (-1, 1):
                p.box(min(s_ * 6.0, s_ * 2.9), .2, max(s_ * 6.0, s_ * 2.9), 1.0, mix_hex('#2a4a4a', '#ffd25a', two[0] * two[1]))
            h = 2.2 + 4.4 * two[0] * two[1]
            p.box(-2.5, -4.6, 2.5, -4.6 + h + .6 * f.k(N('riv4'), .3, .6), p.shade(0, 2, 0, -4.6, [(0, '#ffd25a'), (1, '#b8741e')]), edge=CREAM, ew=.12)
            ink(p, 'BIDS', 0, -4.1, 1.5, INK)
        f.bloom(.5, 190)
        f.big(N('riv4'), 'ONLY WITH BOTH', 170, 125, WHITE, delay=1.7)
        f.big(N('riv5'), 'A RIVAL + A CLOCK', 170, 125, GOLD, delay=1.0)
    else:                                                                                  # rapids
        f.view(1.0 + .8 * f.since(i), 2.0, 54, 560)
        f.sky([(-16, '#0a1a3a'), (4, '#3a5f9a'), (16, '#10204a')])
        slope = -.17
        lv = lambda x: slope * x + .75 * math.sin(x * .8 - f.t * 2.2) * .5
        with f.world() as p:
            for s_, tone in ((0, '#274a78'), (1, '#1a3560')):
                r = np.random.default_rng(20 + s_)
                pts = [(x, 9 - 3 * s_ + 5 * r.random() - .1 * x) for x in np.arange(-30, 31, 3.)]
                p.poly([(-30, -20)] + pts + [(30, -20)], tone)
            r = np.random.default_rng(7)
            for n in range(9):                                                                # rocks race past
                x = (n * 7.3 - f.t * 14) % 58 - 28
                hh = 1.6 + 2.6 * r.random()
                p.poly(curve([(x - 2, slope * x - 2), (x - 1.3, slope * x + hh * .7), (x + .2, slope * x + hh), (x + 1.6, slope * x + hh * .4), (x + 2.2, slope * x - 2)], 6), '#24384a', edge='#0e1a26', ew=.12)
            water(p, f.t, -30, 30, lv, -20, speed=9, amp=.42, streaks=150, foam=3.)
            x = 1.2 + .6 * math.sin(f.t * 3)
            A.boat(p, x, lv(x) + 1.3, -9 + 5 * math.sin(f.t * 5.1), f.t, 1.9)
            for n in range(12):
                q = -12 + 2.3 * n
                A.splash(p, q, lv(q) + .3, f.t * 1.3 + .17 * n, 1.5, seed=n, n=10)
        f.shake(5)
        f.bloom(.5, 190)
        f.big(i, 'NOW IT IS FAST', 175, 140, RED, delay=.7)


# --- the body ----------------------------------------------------------------------------------------------------------------
def pulse(p, t, x0, x1, y, h, rate, tone, w=.12, a=1.):
    """A heartbeat drawn along a line."""
    def beat(u):
        u %= 1
        return (.18 * math.exp(-((u - .30) / .03) ** 2) - .25 * math.exp(-((u - .37) / .012) ** 2) + math.exp(-((u - .40) / .014) ** 2) - .35 * math.exp(-((u - .435) / .014) ** 2) + .25 * math.exp(-((u - .62) / .05) ** 2))
    p.line([(x, y + h * beat((x - x0) * .11 * rate / 1.3 - t * rate * .35)) for x in np.linspace(x0, x1, 260)], tone, w, a)


def desk(p, n, x, y, fast, t):
    """One student at a screen with symbols to match."""
    A.chair(p, x, y, .95, tone='#4a5a66')
    look = A.LOOKS[(n * 3 + 1) % 10]
    hop = .12 * abs(math.sin(t * (11 if fast else 1.5) + n)) * fast
    guest(p, x, y + hop, 5.5, top=look[0], skin=look[1], hair=look[2], style=look[3], sit=True, lean=9 if fast else -3, near=(x + 1.9, y + 2.95 + .22 * math.sin(t * (17 if fast else 2) + n)), far=(x + 1.8, y + 2.9))
    p.box(x + 1.0, y + 2.45, x + 4.4, y + 2.75, '#c9b68e', edge=DARKWOOD, ew=.06)
    p.line([(x + 4.1, y + 2.5), (x + 4.1, y)], '#6a5a44', .18)
    p.box(x + 2.3, y + 3.0, x + 4.5, y + 4.7, '#1c262e', edge='#0c1216', ew=.08, r=.1)
    p.box(x + 2.45, y + 3.15, x + 4.35, y + 4.55, '#ff8a5a' if fast else '#6fd0e0')
    k = int(t * (5 if fast else .8) + n)
    for q in range(2):
        m, cx, cy = (k + q * (k % 3)) % 4, x + 2.95 + .9 * q, y + 3.85
        if m == 0:
            p.disc(cx, cy, .3, INK)
        elif m == 1:
            p.box(cx - .27, cy - .27, cx + .27, cy + .27, INK)
        elif m == 2:
            p.poly([(cx - .32, cy - .27), (cx + .32, cy - .27), (cx, cy + .34)], INK)
        else:
            p.disc(cx, cy, .22, None, edge=INK, ew=.13)
    p.box(x + 3.2, y + 2.7, x + 3.6, y + 3.0, '#1c262e')


def coin_jar(p, x, y, s=1., fill=1., a=1., label=None, tone='#c98a4e'):
    """A glass jar with pennies. Its bottom is at (x, y), it is 6 wide and 8.4 high."""
    with p.at(x, y, 0, s):
        glass_ = curve([(-2.9, .2), (-3.0, 2), (-3.0, 5.4), (-2.3, 6.6), (-2.0, 7.2), (-2.0, 7.7), (2.0, 7.7), (2.0, 7.2), (2.3, 6.6), (3.0, 5.4), (3.0, 2), (2.9, .2), (0, 0)], 7)
        p.poly(glass_, '#dff6f4', .28 * a, edge='#eafffb', ew=.14)
        with p.clip(glass_):
            r = np.random.default_rng(12)
            for row in range(int(13 * fill)):
                for n in range(9):
                    q, v, e = r.random(3)
                    p.disc(-3.0 + .76 * n + .38 * (row % 2), .25 + .42 * row + .1 * q, .46, shade(tone, .72 + .5 * e), a, edge='#5a3418', ew=.05, squash=.45 + .5 * v)
            p.box(-2.55, 1, -2.1, 6.0, '#ffffff', .35 * a, r=.2)
        p.box(-2.3, 7.5, 2.3, 8.4, '#2f7f74', a, edge='#123a34', ew=.1, r=.15)
        if label:
            p.box(-1.9, 2.2, 1.9, 4.6, CREAM, a, edge='#8a7a56', ew=.08, r=.1)
            ink(p, label, 0, 2.55, 1.75, INK, a, fit=3.2)


def s_heart(f, i0):
    i = f.i
    if i == N('hea1'):
        beat = max(0, math.sin(f.t * 8.5)) ** 3
        f.view(0, .1, 84 + 6 * f.k(i, 0, 2), 560)
        f.sky([(-8, '#2a0f24'), (0, '#7a2a3c'), (8, '#2a0f24')])
        with f.world() as p:
            A.rays(p, 0, .2, 16, f.t, '#ff8a6a', .09)
            up = math.sin(f.t * 1.4) * .06
            p.poly(curve([(-1.3, 2.6), (-1.15, 4.0), (1.15, 4.0), (1.3, 2.6), (0, 1.9)], 7), shade(A.SKIN, .78))          # you, from the front
            p.poly(curve([(-8.2, -9), (-7.3, -2.4), (-6.4, 1.2), (-4.2, 2.3), (-1.5, 3.1), (0, 2.1), (1.5, 3.1), (4.2, 2.3), (6.4, 1.2), (7.3, -2.4), (8.2, -9)], 9), p.shade(-7, 0, 7, 0, [(0, shade(YOU, .55)), (.35, YOU), (.7, YOU), (1, shade(YOU, 1.15))]), edge=shade(YOU, .4), ew=.1)
            for e in (-1, 1):
                p.line(curve([(e * 5.0, -9), (e * 4.9, -3.4), (e * 5.1, -1.2)], 8, False), shade(YOU, .5), .16)
                p.poly([(e * 1.35, 3.15), (e * .05, 1.5), (e * .5, .9), (e * 2.0, 2.75)], CREAM, edge='#c9b68e', ew=.06)
            p.disc(0, 5.4 + up, 1.95, p.shade(-2, 0, 2, 0, [(0, shade(A.SKIN, .74)), (.45, A.SKIN), (1, shade(A.SKIN, 1.14))]), squash=1.16)
            p.poly(curve([(-2.0, 5.2 + up), (-2.1, 6.9 + up), (-.6, 8.0 + up), (1.2, 7.8 + up), (2.1, 6.6 + up), (1.95, 5.5 + up), (1.2, 6.6 + up), (-1.0, 6.7 + up)], 8), '#33211c')
            hole = [(3.0 * math.cos(q), -1.5 + 2.75 * math.sin(q)) for q in np.linspace(0, 2 * math.pi, 40)]
            p.poly(hole, '#3a0f1c', edge=CREAM, ew=.24)
            with p.clip(hole):
                p.lamp(0, -1, 3.4, (1, .3, .25), .7)
                water(p, f.t, -3.4, 3.4, -3.0, -4.8, speed=3, amp=.10, streaks=10, light='#ff8a7a', mid='#b8303c', deep='#4a0f1c')
                from studio.mind import heart
                r_ = 1.25 + .22 * beat
                p.line([(.9, -1.3), (1.5, -.5)], '#a81f2c', .34)
                p.line([(1.5, -.6), (1.75, .0)], '#c98a4e', .13)
                heart(p, -.25, -1.6, r_, '#ff3d4a', edge='#8a0f22')
                p.line([(-.95, -1.05), (-.75, -.85), (-.5, -.8)], '#ffb0a8', .15)
                A.disc_paddle(p, 1.8, .15, .58, 7, YOU)
        f.bloom(.55, 185)
        f.s.text('IT', 420, 420, 190, WHITE, f.k(i, .9, .15), fit=500)
        f.s.text('BIDS', 1490, 420, 190, GOLD, f.k(i, 1.15, .15), fit=500)
    elif i <= N('hea5'):
        race_, calm = (-9.6, 4.7, 74), (9.9, 4.7, 74)
        f.view(*f.track([(N('hea2'), race_), (N('hea3'), calm), (N('hea4'), (0, 5.8, 56)), (N('hea5'), (0, 6.2, 54))], 1.0), 560)
        f.sky([(-8, '#1a2428'), (12, '#1a2428')])
        t = f.t
        with f.world() as p:
            p.box(-40, 0, -.3, 20, p.shade(0, 16, 0, 0, [(0, '#8a2f2a'), (1, '#d8643c')]))
            p.box(.3, 0, 40, 20, p.shade(0, 16, 0, 0, [(0, '#2f6a86'), (1, '#8fd0d0')]))
            p.box(-40, -8, -.3, 0, '#5a2420')
            p.box(.3, -8, 40, 0, '#2a5a68')
            for n in range(12):                                                             # one side races
                u = (n / 12 + t * .5) % 1
                p.line([(-20 * u, 10.2 + .9 * math.sin(n * 3)), (-20 * u - 2.6, 10.2 + .9 * math.sin(n * 3))], '#ffb08a', .12, .5)
            A.face_clock(p, -9.9, 7.5, 1.5, 1 - (t * .28) % 1, ALERT)
            for n in range(3):
                desk(p, n, -18.0 + 5.9 * n, 0, 1, t)
            for x in (2.6, 17.6):                                                           # the other side is a spa
                for q in range(4):
                    p.line([(x + .5 * q, 0), (x + .5 * q + .15 * math.sin(t + q), 9 - q)], '#3f8a5a', .2)
                    for v in range(4):
                        an = x + .5 * q, 3 + 1.5 * v
                        p.poly(curve([(an[0], an[1]), (an[0] + .8, an[1] + .5), (an[0] + 1.5, an[1] + .2), (an[0] + .7, an[1] - .1)], 5), '#5fb07a')
            for n in range(4):                                                              # candles and slow notes
                x = 5.4 + 3.4 * n
                p.box(x - .25, 8.0, x + .25, 8.9, CREAM)
                p.disc(x, 9.25 + .05 * math.sin(t * 6 + n), .2, '#ffd98a', squash=1.7)
                p.lamp(x, 9.2, 1.9, (1, .8, .45), .5)
                u = (t * .16 + n * .25) % 1
                p.disc(5 + 3.4 * n + math.sin(t + n), 10 + 2.6 * u, .22, '#eafaff', .9 * math.sin(math.pi * u))
                p.line([(5.2 + 3.4 * n + math.sin(t + n), 10 + 2.6 * u), (5.2 + 3.4 * n + math.sin(t + n), 10.9 + 2.6 * u)], '#eafaff', .09, .9 * math.sin(math.pi * u))
            p.box(4.6, 7.7, 16.6, 8.0, '#8a6a4a')
            for n in range(3):
                desk(p, n + 4, 4.0 + 5.9 * n, 0, 0, t)
            p.box(-.4, -8, .4, 20, '#e8dcc0', edge='#8a7a56', ew=.08)
            j = eo(f.k(N('hea4'), .1, .7))
            if i >= N('hea4'):
                p.box(-4.6, 7.0, 4.6, 7.5, '#c9854a', j, edge=DARKWOOD, ew=.08)
                p.lamp(0, 10, 7, (1, .9, .6), .4 * j)
                coin_jar(p, 0, 7.5 + 7 * (1 - j), .68, .8)
            if i == N('hea5'):
                for n in range(6):                                                           # and then the hands go up
                    left = n < 3
                    k = eo(f.k(i, .25 + .1 * (n % 3), .6))
                    x = (-18 + 5.9 * n if left else 4.0 + 5.9 * (n - 3)) + 1.1
                    top = mix(4.4, 11.6 if left else 7.6, k)
                    p.line([(x, 4), (x, top)], '#c98a4e', .2)
                    A.disc_paddle(p, x, top + .6, .95, 14 + 11 * n, '#ff6a3c' if left else '#3f8fb0')
        f.bloom(.4, 200)
        f.big(N('hea2'), 'RACE THE CLOCK', 165, 125, WHITE, delay=.6)
        f.big(N('hea3'), 'SPA MUSIC', 165, 140, WHITE, delay=1.0)
        f.big(N('hea5'), 'HIGHER', 165, 145, GOLD, delay=.6)
    elif i == N('hea6'):
        k = f.k(i, .5, .5)
        f.view(0, 0, 62 + 1.5 * f.since(i), 560)
        f.sky([(-9, '#123440'), (0, '#2f7a80'), (9, '#123440')])
        with f.world() as p:
            p.box(-40, -20, 40, -4.9, '#0d2a32')
            A.face_clock(p, -9, .2, 3.7, 1 - (f.t * .3) % 1, ALERT)
            p.box(-9.5, 4.2, -8.5, 5.2, '#22343a')
            coin_jar(p, 9, -4.9, 1.06, .8)
            gap = 3.0 * k
            pts = lambda x0, x1, s_: curve([(x0, -1), (mix(x0, x1, .4), -2.6), (mix(x0, x1, .75), .8), (x1, -.3 - .8 * k * s_)], 10, False)
            p.line(pts(-4.9, -.9 - gap * .5, 1), '#14201f', .42)
            p.line(pts(5.7, .9 + gap * .5, -1), '#14201f', .42)
            for s_, x, y in ((-1, -.9 - gap * .5, -.3 - .8 * k), (1, .9 + gap * .5, -.3 + .8 * k)):       # the plug comes out
                p.box(min(x, x - s_ * 1.3), y - .75, max(x, x - s_ * 1.3), y + .75, CREAM if s_ < 0 else '#c9b68e', edge=INK, ew=.1, r=.2)
                if s_ < 0:
                    for d in (-.35, .35):
                        p.line([(x + 1.3, y + d), (x + 2.0, y + d)], '#8a98a0', .2)
        f.bloom(.35, 215)
        f.big(i, 'NO CONNECTION', 165, 135, WHITE, delay=.8)
    else:
        f.view(0, 0, 80 + 2 * f.since(i), 520)
        f.sky([(-8, '#0d4a48'), (0, '#1f8a7c'), (8, '#0d4a48')])
        with f.world() as p:
            with p.at(0, -.35, -2 + math.sin(f.t)):
                p.box(-5.4, -4.9, 5.4, 4.4, '#8a5228', edge=DARKWOOD, ew=.12, r=.25)
                p.box(-4.9, -4.6, 4.9, 3.7, CREAM)
                p.box(-1.3, 3.5, 1.3, 4.7, '#8a98a0', edge='#4a565c', ew=.08, r=.15)
                ink(p, 'WHAT MOVED YOUR BID?', 0, 2.3, 1.05, INK, fit=8.8)
                for n, (w, v) in enumerate((('THE COINS', 1), ('THE OTHERS', 1), ('THE WARM-UP TASK', 0))):
                    y = .9 - 1.75 * n
                    k = f.k(i, .3 + .35 * n, .2)
                    p.box(-4.2, y - .5, -3.2, y + .5, '#ffffff', edge=INK, ew=.1)
                    if v:
                        p.line([(-4.0, y), (-3.75, y - .28), (-3.3, y + .42)], '#1f8a74', .22, k)
                    ink(p, w, -2.7, y - .38, .95, INK if v else ALERT, align='l')
        f.bloom(.3, 222)
        f.big(i, 'NOBODY NOTICED', 125, 105, WHITE, delay=1.6)


# --- what the scanner saw ---------------------------------------------------------------------------------------------------------
def tank(p, f, x, level, name, a=1., shake=0.):
    """The signal as water in a glass."""
    p.box(x - 3.6, -3.6, x + 3.6, 3.6, '#04181c', .7 * a, edge='#9fd8d8', ew=.16, r=.25)
    with p.clip([(x - 3.5, -3.5), (x + 3.5, -3.5), (x + 3.5, 3.5), (x - 3.5, 3.5)]):
        water(p, f.t, x - 3.5, x + 3.5, level, -3.5, speed=1 + 5 * shake, amp=.05 + .25 * shake, streaks=12, n=30)
    for q in np.arange(-3, 3.5, 1):
        p.line([(x - 3.5, q), (x - 2.9, q)], '#9fd8d8', .07, .8 * a)
    ink(p, name, x, 4.0, .95, CREAM, a)


def ticket(p, x, y, s=1., turn=0., torn=0.):
    for e in (-1, 1):
        with p.at(x + e * 1.1 * torn, y - .5 * torn, turn + e * 16 * torn, s):
            with p.clip([(0, -2), (e * 3, -2), (e * 3, 2), (0, 2)]):
                p.box(-2.2, -1.05, 2.2, 1.05, '#ffd25a', edge='#8a5a14', ew=.1, r=.15)
                p.box(-1.85, -.75, 1.85, .75, None, edge='#8a5a14', ew=.05)
                ink(p, 'LOTTERY', 0, -.1, .8, '#6a3a14')
                for n in range(5):
                    p.disc(-1.3 + .65 * n, -.45, .16, '#c9574a')


def s_brain(f, i0):
    i = f.i
    if i == N('bra1'):
        k = f.k(i, 0, 2.6)
        f.view(mix(-1.2, .3, k), 4.7, mix(78, 92, k), 560)
        f.sky([(-20, '#03191c'), (10, '#0b2b2c')])
        f.art(A.hall_wall(False), 6.5)
        with f.world() as p:
            p.box(-50, -6, 50, 30, '#03191c', .55)
            p.lamp(3.2, 6, 7, (.6, 1, .7), .5)
            up = .3 * abs(math.sin(f.t * 4.2))
            guest(p, 3.4, 0 + up, 6.0, top=SHE, hair='#141018', style='bun', skin=A.SKIN2, face=-1, near=(2.5, 7.2 + up), far=(4.4, 7.2 + up), bend=(1, -1))
            A.bill(p, 3.4, 7.9 + up, .85, 3 * math.sin(f.t * 5))
            guest(p, -3.6, 0, 5.7, top=YOU, lean=7, near=(-2.7, 2.6), far=(-4.2, 2.5))
            bank(p, -40, 40, .05, 8)
        f.bloom(.5, 190)
        f.big(i, 'WHAT HURTS SO MUCH?', 150, 110, WHITE, delay=.4)
    elif i == N('bra2'):
        f.view(0, 2.4, 58 + f.since(i), 560)
        f.sky([(-10, '#0d2f38'), (1, '#8fc8c8'), (14, '#d8f0e8')])
        with f.world() as p:
            p.box(-40, -2.2, 40, 14, p.shade(0, 14, 0, 0, [(0, '#cfe8e4'), (1, '#8fc4c4')]))
            for x in range(-40, 41, 4):
                p.line([(x, -2.2), (x, 14)], '#a8d0cc', .07)
            p.box(-40, -14, 40, -2.2, '#2a5a66')
            slide = mix(6.5, 0, f.k(i, 0, 1.6))
            p.disc(-4, 3.0, 5.1, '#f4f8f4', edge='#8aa8ac', ew=.16)                          # the ring, from the side and cut open
            p.disc(-4, 3.0, 4.2, '#d4e6e4')
            p.disc(-4, 3.0, 2.5, '#0c2026')
            for q in range(18):
                an = q * math.pi / 9 + f.t * 1.8
                p.disc(-4 + 3.35 * math.cos(an), 3 + 3.35 * math.sin(an), .26, LIGHT, .35 + .65 * (q % 6 == int(f.t * 9) % 6))
            p.box(-5.5 + slide, 1.25, 7.5 + slide, 1.75, '#f4f8f4', edge='#8aa8ac', ew=.1, r=.15)
            p.box(3.2, -2.2, 4.8, 1.25, '#d4e6e4', edge='#8aa8ac', ew=.1)
            with p.at(4.3 + slide, 2.4, 90):                                                   # lying on the table
                guest(p, 0, 0, 7.6, top=YOU, far=(-.1, 3.0), near=(.2, 2.9), face=-1)
            on = int(f.since(i) * 1.1) % 2
            p.box(7.6, 4.0, 15.6, 9.6, '#1c262e', edge='#0c1216', ew=.16, r=.25)                # what is played on the screen
            p.box(8.0, 4.4, 15.2, 9.2, '#0f5a54')
            if on:
                A.disc_paddle(p, 10.4, 7.2, 1.1, 7, YOU)
                A.disc_paddle(p, 12.9, 7.2, 1.1, 12, SHE)
                ink(p, 'AUCTION', 11.6, 4.75, 1.0, CREAM)
            else:
                ticket(p, 11.6, 7.3, .95, 4)
                ink(p, 'LOTTERY', 11.6, 4.75, 1.0, CREAM)
            for n in range(17):
                k = f.k(i, .15 + .07 * n, .15)
                someone(p, n, -12.8 + 1.6 * n, -3.9, 2.5 * k, face=1)
        f.bloom(.3, 222)
        f.big(i, '17 PEOPLE', 150, 120, WHITE, delay=1.0)
    elif i <= N('bra5'):
        five = i == N('bra5')
        f.view(*f.track([(N('bra3'), (-5.0, .55, 86)), (N('bra4'), (10.0, .55, 86)), (N('bra5'), (10.0, -1.4, 74))], .55), 560)
        f.sky([(-12, '#021416'), (2, '#0f5450'), (12, '#06282b')])
        drop = f.k(N('bra5'), .15, .8)
        with f.world() as p:
            A.rays(p, f.cx, 0, 30, f.t, '#5fd0c0', .06)
            k3 = f.k(N('bra3'), .5, .4)
            tank(p, f, -5.0, .7 - .12 * k3, 'LOST THE LOTTERY')
            ticket(p, -5.0, 2.2 - .2 * k3, .8, 5 * math.sin(f.t * 2), eo(k3))
            sh = f.k(N('bra4'), .3, .8) * (1 - drop)
            if five:                                                                         # the tank has no bottom any more
                p.box(6.4, -3.6, 13.6, 3.6, '#04181c', .8, edge='#9fd8d8', ew=.16, r=.25)
                p.box(6.6, -30, 13.4, -3.4, '#010a0c')
                with p.clip([(6.55, 3.5), (13.45, 3.5), (13.45, -30), (6.55, -30)]):
                    lv = mix(.7, -22, drop ** 1.5)
                    p.poly([(6, lv - 1)] + [(x, lv + .5 * math.sin(x * 2 + f.t * 9)) for x in np.linspace(6, 14, 14)] + [(14, lv - 1), (14, -30), (6, -30)], p.shade(0, lv, 0, lv - 12, [(0, LIGHT), (1, '#0d6a66')]))
                    for n in range(26):
                        u = (f.t * 1.9 + n * .137) % 1
                        x = 6.8 + 6.5 * ((n * .618) % 1)
                        p.line([(x, 4 - 20 * u), (x, 1.6 - 20 * u)], FOAM, .07 + .07 * (n % 3), .5)
                for e in (-1, 1):                                                               # two flaps of the floor
                    with p.at(10 + e * 3.5, -3.5, e * 78 * eo(drop * 1.6)):
                        p.box(min(0, -e * 3.4), -.3, max(0, -e * 3.4), .1, '#c9854a', edge=DARKWOOD, ew=.08)
                y = mix(1.0, -3.2, drop) - .25 * math.sin(f.t * 7)
                guest(p, 10.0, y - 2.0, 4.6, top=YOU, near=(11.3, y + 3.4), far=(8.9, y + 3.5), bend=(-1, 1), lean=8 * math.sin(f.t * 5), step=.5 * math.sin(f.t * 9))
            else:
                tank(p, f, 10.0, .7 + .25 * sh * math.sin(f.t * 23), 'LOST THE AUCTION', 1, sh)
                y = .2 + .2 * sh * math.sin(f.t * 19)
                with p.clip([(6.5, -3.5), (13.5, -3.5), (13.5, 8), (6.5, 8)]):
                    guest(p, 9.2, y - 2.6, 4.6, top=YOU, near=(10.4, y + 1.6), far=(8.2, y + .4))
                    water(p, f.t, 6.5, 13.5, .0 + .25 * sh * math.sin(f.t * 23), -3.4, speed=1 + 4 * sh, amp=.06 + .2 * sh, streaks=6, a=.55, n=30)
                k4 = f.k(N('bra4'), .5, .6)                                                      # somebody takes it from above
                hx, hy = mix(18, 13.0, eo(k4)), mix(7, 2.9, eo(k4)) + 1.6 * f.k(N('bra4'), 1.3, .5)
                A.bill(p, 12.2, hy - .6 if f.since(N('bra4')) > 1.1 else 2.3, .5, 5)
                p.line([(19, hy + 3.2), (hx + .4, hy + .3)], shade(SHE, .6), 1.25)
                p.line([(19, hy + 3.2), (hx + .4, hy + .3)], SHE, 1.05)
                p.disc(hx, hy, .62, A.SKIN2, edge=shade(A.SKIN2, .6), ew=.07)
                for q in range(3):
                    p.line([(hx - .1, hy + .1 - .25 * q), (hx - .75, hy - .25 - .25 * q)], A.SKIN2, .26)
        if five:
            f.shake(6 * (1 - f.k(i, .6, 1.0)))
        f.bloom(.5, 190)
        f.big(N('bra3'), 'ALMOST NOTHING', 135, 110, WHITE, delay=1.0)
        f.big(N('bra5'), 'STRAIGHT DOWN', 135, 120, RED, delay=.3)
    elif i == N('bra6'):
        f.view(0, 0, 66, 540)
        f.sky([(-8, '#04282b'), (0, '#0f5450'), (8, '#04282b')])
        r = np.random.default_rng(21)
        with f.world() as p:
            p.line([(-8.5, 4.4), (-8.5, -4.2), (9.5, -4.2)], CREAM, .16)
            for n in range(17):                                                         # 17 people, the trend of the study as a picture
                u = (n + .5) / 17
                x, y = -7.4 + 15.6 * u, np.clip(-3.1 + 6.0 * u + 1.9 * r.normal() * .75, -3.6, 4.2)
                k = eo(f.k(i, .5 + .06 * n, .3))
                p.line([(x, -4.2), (x, -4.2 + (y + 4.2) * k)], LIGHT, .08, .35)
                p.disc(x, -4.2 + (y + 4.2) * k, .36, mix_hex('#5fd0c0', YOU, u), k, edge=CREAM, ew=.07)
            k = f.k(i, 1.9, .9)
            p.line([(-7.8, -3.4), (mix(-7.8, 8.8, k), mix(-3.4, 3.2, k))], '#ffd25a', .16, .9 * (k > 0))
            ink(p, 'DEEPER DROP', 4.9, -5.5, .95, CREAM)
            ink(p, 'MORE OVERBIDDING', -9.1, .2, .95, CREAM, turn=90)
        f.bloom(.4, 205)
        f.big(i, 'A SMALL STUDY', 150, 115, WHITE, delay=.2)
    elif i <= N('bra8'):
        eight = i == N('bra8')
        pull = f.k(N('bra8'), 1.1, .9)
        f.view(*f.track([(N('bra7'), (0, 3.6, 96)), (N('bra8'), (1.2, 3.8, 88))], .8), 560)
        f.sky([(-8, '#123440'), (2, '#2f8a84'), (12, '#9fe0cc')])
        with f.world() as p:
            p.box(-30, -8, 30, 2.3, WOOD, edge=DARKWOOD, ew=.1)
            p.box(-30, 2.1, 30, 2.6, '#c9854a', edge=DARKWOOD, ew=.08)
        with f.world() as p:
            guest(p, -5.6, -.9, 7.2, top=YOU, near=(-2.4 + 2.4 * pull, 3.6), far=(-2.8 + 1.8 * pull, 3.3), lean=9 * pull)
            guest(p, 7.4, -.9, 7.4, top='#e9efe8', hair='#6a5a4a', face=-1, coat=True, tie='#1f6a5a', near=(5.2, 4.6) if eight else (4.6 - 1.2 * f.k(i, .6, .5), 3.9), far=(6.2, 3.4))
            p.box(-30, -8, 30, 2.3, WOOD)
            p.box(-30, 2.1, 30, 2.6, '#c9854a', edge=DARKWOOD, ew=.08)
            k = eo(f.k(N('bra7'), 1.0, .7))
            x = mix(3.2, -.9, k) + 4.6 * eo(pull)
            p.lamp(x, 3.6, 4, (.7, 1, .7), .45)
            A.bill(p, x - .3, 3.8, .62, 8, value='10')
            A.bill(p, x + .5, 3.45, .62, -6, value='5', tone='#a8d8b0')
            if eight:
                p.line([(x + 1.7, 3.5), (x + 2.6, 3.2 + .5 * math.sin(f.t * 8) * (1 - pull)), (5.2, 4.5)], ALERT, .10)
                p.disc(x + 1.65, 3.5, .17, ALERT)
            else:
                q = f.k(i, 2.1, .25)
                with p.at(x + .2, 5.6, -5, .6 + .4 * eo(q)):
                    p.box(-1.6, -.55, 1.6, .75, GREEN, q, edge='#1f6a3a', ew=.08, r=.15)
                    ink(p, 'YOURS', 0, -.35, .95, INK, q)
        f.bloom(.4, 205)
        f.big(N('bra7'), '$15 FOR YOU', 160, 135, GREEN, delay=1.3)
        f.big(N('bra8'), 'IF YOU WIN', 160, 135, RED, delay=.1)
    elif i <= N('bra10'):
        more = f.k(N('bra10'), .2, .7)
        f.view(0, 1.0, 60 + 1.2 * f.since(N('bra9')), 560)
        f.sky([(-8, '#123440'), (0, '#2f8a84'), (10, '#9fe0cc')])
        with f.world() as p:
            p.box(-40, -20, 40, -4.6, '#123a40')
            for s_, tone, word in ((-1, YOU, 'YOURS, MAYBE'), (1, '#8a6ac0', 'A PRIZE')):
                x = 7.2 * s_
                h = 1.3 + (3.4 if s_ < 0 else .9) * eo(more)
                p.box(x - 3.9, -4.6, x + 3.9, -4.6 + h, p.shade(0, 0, 0, -4.6, [(0, tone), (1, shade(tone, .55))]), edge=CREAM, ew=.14)
                y = -4.6 + h
                guest(p, x - 1.7, y, 4.9, top=tone, near=(x - .4, y + 2.9), far=(x - .7, y + 2.6), **({} if s_ < 0 else dict(hair='#7a4a24', style='long')))
                if s_ < 0:
                    A.bill(p, x + .6, y + 3.0, .48, 6, value='15')
                else:                                                                         # the same notes, behind a ribbon
                    p.box(x + .6, y, x + 2.6, y + 1.3, '#f4e8cc', edge='#8a7a56', ew=.08)
                    A.bill(p, x + 1.6, y + 2.1, .48, -4, value='15')
                    p.line([(x + 1.6, y + 1.5), (x + 1.6, y + 2.7)], ALERT, .16)
                    p.line([(x + .4, y + 2.1), (x + 2.8, y + 2.1)], ALERT, .16)
                ink(p, word, x, -4.25, .78, CREAM)
            if i == N('bra9'):
                k = f.k(i, 1.7, .3)
                ink(p, '=', 0, -2.0, 3.2, '#ffd25a', k, edge=INK, ew=.06)
        f.bloom(.4, 205)
        f.big(N('bra9'), 'THE SAME MATH', 160, 125, WHITE, delay=1.7)
        f.big(N('bra10'), 'THEY BID MORE', 160, 135, GOLD, delay=.6)
    else:
        f.view(0, 2.2, 88 + 2 * f.since(i), 560)
        f.sky([(-16, '#0a1a3a'), (4, '#2f5a8a'), (16, '#10204a')])
        tug = .35 * math.sin(f.t * 6)
        with f.world() as p:
            p.lamp(1.0, 3.6, 8, (.6, 1, .75), .4)
            p.poly(curve([(-16, -8), (-13, -1.2), (-8, -.6), (-3.4, -.8), (-1.6, -2.2), (-1, -8)], 7), '#5a6a72', edge='#2a363c', ew=.14)
            guest(p, -4.7, -.75, 6.2, top=YOU, lean=-13 + 4 * tug, near=(-1.4 + tug, 3.6), far=(-1.3 + tug, 3.2), step=.35)
            A.bill(p, 1.2 + tug, 3.5, 1.1, -3 + 6 * math.sin(f.t * 9))
            water(p, f.t, -12, 12, lambda x: -1.6 + 1.1 * ss((x - 1.5) / 5), -12, speed=8, amp=.3, streaks=100, foam=3)
            for n, yy in enumerate((3.9, 3.2)):                                              # the current has fingers
                p.line(curve([(8.5, -.6), (7.2, 1.6 + .3 * n), (5.6, 2.9 + .4 * n + .3 * tug), (3.9 + tug, yy)], 9, False), LIGHT, .95 - .2 * n, .95)
                p.line(curve([(8.3, -.4), (7.0, 1.8 + .3 * n), (5.6, 3.05 + .4 * n + .3 * tug), (4.1 + tug, yy + .1)], 9, False), FOAM, .16, .9)
            for n in range(8):
                A.splash(p, 2 + 1.1 * n, -.9, f.t + .2 * n, 1.2, seed=n)
        f.bloom(.5, 190)
        f.big(i, 'NOBODY TAKES IT', 165, 130, RED, delay=2.2)


# --- the jar -------------------------------------------------------------------------------------------------------------------------
def dawn(f):
    f.sky([(-16, '#5a8a9a'), (0, '#f8d8b8'), (8, '#e8a8a0'), (22, '#6a6a9a')])


BIDS = np.sort(np.clip(np.random.default_rng(31).normal(6.9, 2.0, 24), 2.8, 11.4))


def scale_line(p, y=-3.2):
    """Dollars from left to right."""
    p.line([(-13.5, y), (13.5, y)], CREAM, .14)
    for n in range(0, 13):
        x = -13 + 26 * n / 12
        p.line([(x, y - .25), (x, y + .25)], CREAM, .12)
        if n % 2 == 0:
            ink(p, f'${n}', x, y - 1.35, .9, CREAM)


def s_jar(f, i0):
    i = f.i
    at = lambda v: -13 + 26 * v / 12
    if i == N('jar1'):
        f.view(0, 3.4, 66 + 1.5 * f.since(i), 560)
        dawn(f)
        with f.world() as p:
            p.disc(8, 5.4, 2.2, '#fff0cc')
            p.lamp(8, 5.4, 11, (1, .85, .6), .5)
            for row, tone in enumerate(('#a898b0', '#7f88a8')):
                p.poly([(-40, -4)] + [(q, 2.4 - row + 1.4 * math.sin(q * .2 + 3 * row)) for q in np.arange(-40, 41, 2.)] + [(40, -4)], tone)
            water(p, f.t, -40, 40, .3, -14, speed=.35, amp=.03, streaks=50, light='#f4c8a8', mid='#6a9aa6', deep='#1f4a5a', foam=0)
            for n in range(10):
                w = 2.6 - .2 * n
                p.line([(8 - w + .4 * math.sin(f.t + n), -.2 - .55 * n), (8 + w + .4 * math.sin(f.t + n), -.2 - .55 * n)], '#fff0cc', .1, .5)
            A.boat(p, -3.0, 1.25 + .05 * math.sin(f.t), .4 * math.sin(f.t * .8), f.t, 1, she=False, stroke=False)
            k = f.k(i, 1.6, .5)
            with p.at(.9, 4.1 + .5 * k, 5 * math.sin(f.t)):
                p.box(-1.3, -.85, 1.3, .85, CREAM, k, edge='#b8a888', ew=.08)
                p.line([(-1.3, .85), (0, -.1), (1.3, .85)], '#b8a888', .08, k)
                p.disc(0, -.12, .28, ALERT, k)
        f.bloom(.35, 222)
        f.big(i, 'NO RIVAL. NO CLOCK.', 160, 115, WHITE, delay=1.0)
    elif i == N('jar2'):
        f.view(0, 0, mix(70, 84, f.k(i, 0, 2.4)), 560)
        f.sky([(-8, '#3a2210'), (0, '#a8662a'), (8, '#3a2210')])
        with f.world() as p:
            A.rays(p, 0, 0, 18, f.t, '#ffd98a', .10)
            p.box(-30, -20, 30, -4.3, '#4a2a16')
            coin_jar(p, 0, -4.3, 1.05, .95)
            for e in (-1, 1):
                for n in range(3):
                    with p.at(e * (5.6 + 2.2 * n), 2.4 - 2.3 * n + .3 * math.sin(f.t * 2 + n + e), e * 10 * math.sin(f.t + n)):
                        ink(p, '?', 0, 0, 2.2 - .2 * n, '#ffd25a', .9 - .18 * n, edge=INK, ew=.05)
        f.bloom(.45, 200)
        f.big(i, 'HOW MUCH?', 150, 125, WHITE, delay=.4)
    elif i == N('jar3'):
        f.view(0, 1.2, 50, 560)
        f.sky([(-10, '#14302c'), (2, '#2f6a5c'), (14, '#14302c')])
        with f.world() as p:
            for row in range(7, -1, -1):                                                     # a lecture hall full of pencils
                y = -7.6 + 1.62 * row
                p.box(-26, y - 2, 26, y + .35, mix_hex('#8a5a34', '#3a2a1c', row / 8), edge=DARKWOOD, ew=.05)
                n_ = 26
                for n in range(n_):
                    x = -19.5 + 1.56 * n + (.78 if row % 2 else 0)
                    top, skin, hair, style = A.LOOKS[(n * 7 + row * 3) % 10]
                    nod = .06 * math.sin(f.t * 5 + n * 1.7 + row)
                    p.poly(curve([(x - .46, y + .3), (x - .36, y + .95), (x, y + 1.1), (x + .36, y + .95), (x + .46, y + .3)], 4), shade(top, .95 - .05 * row))
                    p.disc(x, y + 1.38 + nod, .27, skin)
                    p.poly(curve([(x - .28, y + 1.36 + nod), (x - .2, y + 1.68 + nod), (x + .15, y + 1.7 + nod), (x + .28, y + 1.42 + nod), (x, y + 1.52 + nod)], 4), hair)
                    p.box(x + .1, y + .32, x + .5, y + .5, CREAM)
            k = f.k(i, 1.5, 1.2)
            for n in range(16):                                                                # the slips fly forward
                u = cl(k * 2.0 - n * .06)
                if 0 < u < 1:
                    x0 = -17 + 2.3 * n
                    with p.at(mix(x0, 0, u), mix(-4 + n % 5, 9.0, u) + 2 * math.sin(math.pi * u), 300 * u):
                        p.box(-.5, -.35, .5, .35, CREAM, edge='#b8a888', ew=.05)
        f.bloom(.35, 215)
        f.big(i, '400 GUESSES', 160, 135, WHITE, 'AND 400 BIDS', delay=.7, back=True)
    elif i in (N('jar4'), N('jar6')):
        six = i == N('jar6')
        f.view(0, .6, 64, 560)
        f.sky([(-9, '#3a2210'), (0, '#8a5226'), (9, '#3a2210')])
        with f.world() as p:
            A.rays(p, at(8), 2, 30, f.t, '#ffd98a', .06)
            scale_line(p)
            p.lamp(at(8), 0, 5, (1, .85, .5), .5)
            coin_jar(p, at(8), -3.1, .60, .9)
            k = f.k(i, .4, .3) if not six else 1
            if not six:
                ink(p, 'WORTH $8', at(8), 2.5, 1.15, GOLD, k, edge=INK, ew=.06)
            k = f.k(i, 1.7, .4) if not six else 1
            x = at(5.13)
            p.poly([(x, -2.9), (x - .6, -1.8), (x + .6, -1.8)], LIGHT, k)
            p.box(x - 2.2, -1.9, x + 2.2, .2, LIGHT, k, r=.2)
            ink(p, 'GUESS: $5', x, -1.4, .98, INK, k, fit=4)
            if six:
                k = eo(f.k(i, .5, .5))
                x = at(10.01)
                y = 7 * (1 - k)
                p.poly([(x, -2.9 + y), (x - .7, -1.4 + y), (x + .7, -1.4 + y)], ALERT)
                p.box(x - 1.95, -1.5 + y, x + 2.9, 1.7 + y, ALERT, r=.25, edge=CREAM, ew=.12)
                ink(p, 'PAID', x + .45, .55 + y, .8, CREAM)
                ink(p, '$10', x + .45, -1.15 + y, 1.5, CREAM)
        f.bloom(.4, 205)
        f.big(N('jar4'), 'GUESSED TOO LOW', 160, 125, WHITE, delay=1.9)
        f.big(N('jar6'), 'THE WINNER LOST $2', 160, 125, RED, delay=.65)
    elif i == N('jar5'):
        f.view(0, 2.9, 78, 560)
        dawn(f)
        with f.world() as p:
            p.box(-40, -12, 40, 0, '#c9a870', edge='#8a6c44', ew=.1)
            for n in range(7):                                                                 # the most careful people on this river
                x = -10.2 + 3.4 * n
                top, skin, hair, style = A.LOOKS[(n * 3 + 2) % 10]
                hop = .07 * abs(math.sin(f.t * 3 + n))
                guest(p, x, hop, 5.5, top=top, skin=skin, hair=hair, style='short', near=(x + 1.2, 2.9), far=(x - 1.0, 2.8), cap='#f4f8f4')
                p.poly(curve([(x - .66, 4.45 + hop), (x + .62, 4.45 + hop), (x + .72, 3.4 + hop), (x + .6, 2.4 + hop), (x - .62, 2.4 + hop), (x - .72, 3.4 + hop)], 6), '#ff8a2a', edge='#a8501a', ew=.07)
                for q in (2.95, 3.65):
                    p.box(x - .64, q + hop, x + .64, q + .22 + hop, '#ffe9a0')
                for r_, tone in ((1.0, ALERT), (.62, '#c9a870')):                                # a ring for everybody
                    p.disc(x + 1.25, 1.15, r_, tone if r_ == 1 else '#f0c8a8', edge=DARKWOOD, ew=.05)
                for q in range(4):
                    an = q * math.pi / 2 + .6
                    p.line([(x + 1.25 + .62 * math.cos(an), 1.15 + .62 * math.sin(an)), (x + 1.25 + math.cos(an), 1.15 + math.sin(an))], CREAM, .3)
        f.bloom(.35, 220)
        f.big(i, 'SO CAREFUL', 165, 140, WHITE, delay=.5)
    else:                                                                                       # every bid is a buoy
        eight = i == N('jar8')
        f.view(*f.track([(N('jar7'), (3.0, .2, 66)), (N('jar8'), (8.2, .6, 84))], .9), 560)
        f.sky([(-4, '#1c5a66'), (0, '#8fc8c4'), (9, '#f4d8b8')])
        with f.world() as p:
            water(p, f.t, -30, 30, -1.5, -14, speed=.8, amp=.06, streaks=70)
            p.line([(at(8), -6), (at(8), 4.6)], GOLD, .13, .9, dash=[.5, .35])
            ink(p, 'WORTH $8', at(8) - .4, 3.7, .8, INK, align='r')
            for n, v in enumerate(BIDS):
                near = abs(v - 8) < .55
                last = n >= len(BIDS) - 1
                x = at(v)
                r_ = .52
                y = -1.45 - .8 * (n % 2) + .09 * math.sin(f.t * 2 + n) + (.75 * eo(f.k(N('jar8'), .6, .6)) if last and eight else 0)
                tone = ALERT if last and eight else '#5fd08a' if near and not eight else '#c8d0c8'
                with p.at(x, y, 7 * math.sin(f.t * 1.6 + n)):
                    p.poly([(-r_, 0), (r_, 0), (r_ * .5, 1.5 * r_ + .5), (-r_ * .5, 1.5 * r_ + .5)], tone, edge=INK, ew=.05)
                    p.disc(0, 1.5 * r_ + .62, .15, CREAM)
            if eight:
                x = at(BIDS[-1])
                k = f.k(i, .8, .4)
                p.lamp(x, 2, 4, (1, .3, .3), .5 * k)
                ink(p, 'TOO HIGH', x + 2.0, .2, 1.1, ALERT, k, align='l', edge=CREAM, ew=.07)
                p.poly(curve([(x - 1.1, 3.6), (x - .9, 2.4), (x, 1.8), (x + .9, 2.4), (x + 1.1, 3.6)], 7), BRASS, k, edge='#8a6420', ew=.08)                    # his cup
                p.box(x - .18, .9, x + .18, 1.9, BRASS, k)
                for e in (-1, 1):
                    p.line(curve([(x + e * 1.0, 3.4), (x + e * 1.6, 3.1), (x + e * .9, 2.4)], 6, False), BRASS, .16, k)
            else:
                k = f.k(i, 1.1, .3)
                p.disc(at(8), -1.4, 1.7, None, k, edge='#5fd08a', ew=.16)
                ink(p, 'BEST GUESS', at(8) - 2.2, 1.9, .9, '#1f6a3a', k, align='r')
                ink(p, 'NOT THE WINNER', at(8) - 2.2, .95, .7, ALERT, f.k(i, 1.6, .3), align='r')
        f.bloom(.3, 222)
        f.big(N('jar7'), 'NOT THE BEST ONE', 150, 110, WHITE, delay=.5)
        f.big(N('jar8'), 'THE WRONGEST ONE', 150, 120, RED, delay=.9)


def rig(p, x, y, s=1., t=0.):
    """An oil platform at night; its deck is at y."""
    with p.at(x, y, 0, s):
        for q in (-4.2, -1.4, 1.4, 4.2):
            p.line([(q, 0), (q * 1.25, -11)], '#5a4a40', .5)
        for q in (-3, -6.5):
            p.line([(-4.8, q), (4.8, q)], '#5a4a40', .28)
            p.line([(-4.5, q), (0, q + 3), (4.5, q)], '#5a4a40', .2)
        p.box(-6, -.5, 6, .9, '#d8803a', edge='#4a2410', ew=.12)
        p.box(-5.6, .9, -2.2, 3.6, '#e8dcc0', edge='#4a2410', ew=.1)
        for q in range(3):
            p.box(-5.2 + q * 1.0, 1.9, -4.6 + q * 1.0, 2.7, '#ffe08a')
        p.poly([(-.9, .9), (2.9, .9), (1.3, 9.5), (.7, 9.5)], None, edge='#e8dcc0', ew=.2)
        for q in range(5):
            w = 1.9 * (1 - q / 5.4)
            yy = .9 + 1.7 * q
            p.line([(1 - w, yy), (1 + w * .8, yy + 1.7)], '#e8dcc0', .11)
            p.line([(1 + w, yy), (1 - w * .8, yy + 1.7)], '#e8dcc0', .11)
        p.line([(3.6, .9), (5.6, 5.4)], '#4a2410', .3)
        p.lamp(5.7, 6.2, 3.2, (1, .6, .2), .6)
        for q in range(4):
            p.disc(5.7 + .14 * math.sin(t * 9 + q * 2), 5.7 + .45 * q, .5 - .1 * q, ('#ff8a2a', '#ffb03a', '#ffd25a', '#fff0c0')[q], .9, squash=1.3)
        for q in (-5.8, 1, 5.8):
            p.disc(q, 1.0 if q != 1 else 9.7, .16, ALERT, .5 + .5 * math.sin(t * 5 + q))


def s_oil(f, i0):
    i = f.i
    if i <= N('oil3'):
        f.view(*f.track([(N('oil1'), (1.0, 2.6, 50)), (N('oil2'), (0, -11.5, 42)), (N('oil3'), (0, -12.7, 50))], 1.1), 560)
        f.sky([(-4, '#0a1a3a'), (1, '#3a4a86'), (7, '#7a5a8a'), (24, '#0b1233')], .7)
        with f.world() as p:
            p.disc(-12, 11, 1.7, '#fdf0d8')
            p.lamp(-12, 11, 7, (1, .9, .8), .3)
            rig(p, 0, 3.0, .76, f.t)
            water(p, f.t, -40, 40, 0, -9, speed=1.6, amp=.22, streaks=70, a=.93)
            p.line([(.76, 2.6), (.76, -13.5 * f.k(N('oil2'), 0, 1.2) - 3)], '#c8b8a8', .22)
            if i == N('oil1'):                                                                # one sign after the other
                for n in range(5):
                    k = f.k(i, .5 + .35 * n, .25)
                    x = (-15.5, -9.5, 8.0, 13.0, 18.0)[n]
                    yy = .9 + .18 * math.sin(f.t * 1.8 + n)
                    p.disc(x, yy - .9, .9, ALERT, k, edge=DARKWOOD, ew=.08, squash=.6)
                    p.line([(x, yy - .6), (x, yy + 1.6)], DARKWOOD, .16, k)
                    p.box(x - 1.5, yy + 1.4, x + 1.5, yy + 2.8, CREAM, k, edge=DARKWOOD, ew=.09)
                    ink(p, 'SOLD', x, yy + 1.62, 1.0, ALERT, k)
            layers = [(-9, '#c8a070'), (-12, '#a87a50'), (-15.5, '#8a5a3c'), (-19.5, '#643c2a'), (-24, '#3c2218')]
            for n, (y, tone) in enumerate(layers):
                p.poly([(-40, -60)] + [(q, y + .5 * math.sin(q * .3 + n * 1.7) + .25 * math.sin(q * .9 + n)) for q in np.arange(-40, 41, 1.)] + [(40, -60)], tone)
            r = np.random.default_rng(3)
            for u, v, e in r.random((90, 3)):
                p.disc(-26 + 52 * u, -10.5 - 13 * v, .08 + .18 * e, '#3c2218', .35)
            if i >= N('oil2'):
                k2, k3 = f.k(N('oil2'), .9, .7), f.k(N('oil3'), .1, .4)
                real = curve([(-2.4, -16.1), (-.9, -15.1), (1.2, -15.0), (2.9, -15.9), (1.9, -16.9), (-1.0, -17.0)], 8)
                p.poly(real, '#14100e', k2 * (.35 + .65 * k3), edge=BRASS, ew=.12)
                if i == N('oil2'):
                    for n in range(5):
                        ink(p, '?', -9 + 4.5 * n, -17.4 + .8 * (n % 2) + .2 * math.sin(f.t * 2 + n), 2.6, CREAM, .85 * k2, edge=INK, ew=.05)
                else:                                                                          # five companies draw what they believe
                    for n, (w, tone) in enumerate(((1.5, '#8fb8c8'), (2.4, '#8fcf98'), (3.4, '#c8b8e0'), (4.7, '#f0c8a0'), (8.2, ALERT))):
                        q = eo(f.k(i, .25 + .22 * n, .4))
                        p.disc(.2, -16.0, w * q, None, q, edge=tone, ew=.16 if n < 4 else .34, squash=.52)
                        if n == 4:
                            p.disc(.2, -16.0, w * q, ALERT, .16 * q, squash=.52)
                            ink(p, 'WINS', .2 + 9.1, -16.5, 1.5, CREAM, f.k(i, 1.7, .3), align='l', edge=INK, ew=.06)
                    ink(p, 'REAL', .2, -16.4, .9, BRASS, k3)
        f.bloom(.5, 185)
        f.big(N('oil1'), 'WINNING AND WINNING', 165, 115, WHITE, delay=.7)
        f.big(N('oil2'), 'NOBODY KNOWS', 165, 130, WHITE, delay=.7, back=True)
        f.big(N('oil3'), 'THE BIGGEST DREAM', 165, 125, RED, delay=1.1, back=True)
    elif i == N('oil4'):
        f.view(0, 4.0, 62, 560)
        f.sky([(-8, '#180c1c'), (6, '#4a2444'), (16, '#180c1c')])
        with f.world() as p:
            p.box(-40, -10, 40, 1.2, '#6a3a2a', edge='#2a1410', ew=.12)
            p.poly([(-2, 20), (2, 20), (5.6, 1), (-5.6, 1)], '#fff0c0', .28)
            p.box(-2.6, 1.2, 2.6, 1.9, '#c8d0d4', edge='#3a464c', ew=.1)
            p.box(2.0, 1.9, 2.5, 6.4, '#c8d0d4', edge='#3a464c', ew=.08)
            p.disc(2.3, 7.2, 1.25, CREAM, edge='#3a464c', ew=.14)
            an = math.radians(40 + 22 * math.sin(f.t * 2.4) * math.exp(-.3 * f.since(i)))
            p.line([(2.3, 7.2), (2.3 + .95 * math.sin(an), 7.2 + .95 * math.cos(an))], ALERT, .12)
            guest(p, -.2, 1.9, 6.3, top='#c9a24a', legs='#4a3a2a', hair='#4a3426', tie='#8a2f2a', coat=True, near=(1.3, 5.6), far=(-1.5, 5.4 + .2 * math.sin(f.t * 3)))
            r = np.random.default_rng(17)
            for row in range(3):
                for n in range(14):
                    u, v = r.random(2)
                    x, y = -16.6 + 2.55 * n + 1.2 * (row % 2), -1.9 - 1.3 * row
                    top = A.LOOKS[(n * 3 + row) % 10][0]
                    p.poly(curve([(x - 1.1, y - 2), (x - .9, y + .4), (x, y + .9), (x + .9, y + .4), (x + 1.1, y - 2)], 5), shade(top, .55))
                    p.disc(x, y + 1.55, .68, shade(A.LOOKS[(n + row) % 10][2], .9))
                    k = eo(f.k(i, 1.1 + 1.2 * u, .3))
                    if (n + row) % 2 == 0:
                        p.line([(x + .8, y), (x + .95, y + 2.4 * k)], shade(top, .6), .4, k)
                        p.box(x + .05, y + 2.0 * k + .3, x + 2.0, y + 2.0 * k + 1.5, CREAM, k, edge=INK, ew=.06)
                        ink(p, str(int(140 + 110 * v)), x + 1.02, y + 2.0 * k + .45, .85, INK, k)
        f.bloom(.45, 195)
        f.big(i, 'GUESS HIS WEIGHT', 160, 120, WHITE, delay=1.2)
    elif i == N('oil5'):
        f.view(0, 0, 72 + 2 * f.since(i), 560)
        f.sky([(-8, '#1a0c14'), (0, '#5a1c2a'), (8, '#1a0c14')])
        with f.world() as p:
            A.rays(p, 0, .6, 18, f.t, '#ff8a6a', .08)
            sink = .25 * math.sin(f.t * 1.4)
            p.lamp(0, .8, 7, (1, .6, .3), .5)
            with p.at(0, sink, 2 * math.sin(f.t)):                                          # a cup with a weight on it
                p.poly(curve([(-2.9, 3.4), (-2.6, .9), (-1.2, -1.1), (1.2, -1.1), (2.6, .9), (2.9, 3.4)], 8), p.shade(-3, 0, 3, 0, [(0, '#8a5a14'), (.35, '#ffe08a'), (.7, BRASS), (1, '#7a4a10')]), edge='#5a3a0c', ew=.12)
                p.disc(0, 3.4, 2.9, '#ffe9a8', edge='#5a3a0c', ew=.12, squash=.16)
                for e in (-1, 1):
                    p.line(curve([(e * 2.75, 2.8), (e * 4.5, 2.6), (e * 4.1, .8), (e * 2.0, -.1)], 8, False), '#5a3a0c', .52)
                    p.line(curve([(e * 2.75, 2.8), (e * 4.5, 2.6), (e * 4.1, .8), (e * 2.0, -.1)], 8, False), BRASS, .34)
                p.box(-.45, -2.5, .45, -1.1, BRASS, edge='#5a3a0c', ew=.1)
                p.box(-1.8, -3.2, 1.8, -2.4, WOOD, edge=DARKWOOD, ew=.1, r=.1)
                ink(p, '1971', 0, .6, 1.5, '#6a3a0c')
            for e in (-1, 1):
                for n in range(9):                                                            # chains that run down into the dark
                    x = e * (4.3 + .42 * n)
                    y = .7 - .95 * n + sink * (1 - n / 9)
                    p.disc(x, y, .45, None, edge='#8a98a0', ew=.17, squash=1.25 if n % 2 else .6)
        f.bloom(.5, 190)
        f.big(i, "THE WINNER'S CURSE", 150, 125, GOLD, delay=1.7)
    else:
        k = f.k(i, 1.1, 2.0)
        f.view(0, mix(2.0, -2.0, k), 74, 560)
        f.sky([(-16, '#021416'), (0, '#3f9fb0'), (10, '#ffe0b0')])
        with f.world() as p:
            for x in np.arange(-13, 14, 2.1):                                                  # bunting
                p.poly([(x, 6.9 + .03 * x * x * .2), (x + 1.3, 6.9 + .03 * x * x * .2), (x + .65, 5.7 + .03 * x * x * .2)], (ALERT, GOLD, '#35c9b0')[int(x * 2) % 3])
            p.line([(x, 6.9 + .006 * x * x) for x in np.linspace(-16, 16, 20)], DARKWOOD, .08)
            y = mix(.2, -6.6, k)
            guest(p, 0, y, 5.9, top=YOU, near=(1.5, y + 6.6), far=(-1.3, y + 6.5), bend=(-1, 1), lean=3 * math.sin(f.t * 2))
            p.poly(curve([(-1.2, y + 8.3), (-1.0, y + 7.1), (0, y + 6.5), (1.0, y + 7.1), (1.2, y + 8.3)], 7), BRASS, edge='#8a6420', ew=.08)
            water(p, f.t, -30, 30, -1.5, -20, speed=1.4, amp=.14, streaks=70, a=.80)
            for n in range(12):
                u = (f.t * .5 + n * .083) % 1
                if y + 4.6 > -2.2:
                    break
                p.disc(.6 * math.sin(n * 2.3), mix(y + 5.2, -1.7, u), .10 + .08 * (n % 3), None, k * (1 - u) + .01, edge=FOAM, ew=.05)
        f.rain(90, 2.4, .09, '#ffd25a', 9, -1.2, -14, 14, .95, seed=5, slant=.08)
        f.rain(70, 2.0, .09, '#ff6b4f', 9, -1.2, -14, 14, .95, seed=6, slant=-.06)
        f.bloom(.4, 205)
        f.big(i, 'CONGRATULATIONS', 160, 130, GOLD, delay=1.5)


# --- the fish ----------------------------------------------------------------------------------------------------------------------------
def tuna(p, x, y, s=1., turn=0., tag=None, a=1., frost=.5):
    """A bluefin, 11 long, lying on its belly line at y."""
    with p.at(x, y, turn, s):
        p.poly([(-5.0, 1.55), (-6.6, 3.9), (-5.9, 1.5), (-6.7, -.7), (-5.0, 1.15)], '#1a2f52', a, edge='#0a1526', ew=.07)
        body = curve([(5.7, 1.35), (4.6, 2.35), (2.6, 2.95), (.2, 2.95), (-2.6, 2.3), (-5.2, 1.5), (-5.2, 1.2), (-2.6, .45), (.2, .0), (2.6, .1), (4.6, .6)], 9)
        p.poly(body, p.shade(0, 3, 0, 0, [(0, '#14264a'), (.42, '#2f5a8a'), (.56, '#a8c4d8'), (1, '#eef6f8')]), a, edge='#0a1526', ew=.08)
        with p.clip(body):
            p.line(curve([(4.2, 1.9), (1, 2.15), (-3, 1.75), (-5, 1.4)], 8, False), '#ffffff', .12, .25 * a)
            for q in np.arange(-4.6, 3.6, .42):
                p.line([(q, .1), (q + .35, 1.1)], '#8fb0c8', .05, .5 * a)
            p.line(curve([(4.0, 2.7), (3.5, 1.4), (3.9, .4)], 7, False), '#0a1526', .09, .8 * a)
        p.poly(curve([(.6, 2.9), (-.2, 4.1), (-.5, 2.85)], 6), '#1a2f52', a, edge='#0a1526', ew=.06)
        p.poly([(-.9, 2.75), (-1.6, 4.0), (-1.35, 2.6)], '#e8b83a', a, edge='#0a1526', ew=.05)
        p.poly([(-.9, .25), (-1.6, -.9), (-1.35, .35)], '#e8b83a', a, edge='#0a1526', ew=.05)
        for n in range(6):
            q = -1.9 - .5 * n
            for v, e in ((np.interp(q, [-5.2, -2.6, .2], [1.5, 2.3, 2.95]), 1), (np.interp(q, [-5.2, -2.6, .2], [1.2, .45, 0]), -1)):
                p.poly([(q, v), (q - .32, v + e * .35), (q - .3, v)], '#e8b83a', a)
        p.poly(curve([(3.2, 1.35), (1.6, .75), (.9, .95), (2.2, 1.6)], 6), '#1a2f52', .9 * a)
        p.disc(4.75, 1.75, .25, '#e8eef0', a, edge='#0a1526', ew=.06)
        p.disc(4.78, 1.75, .13, '#0a1526', a)
        p.line([(5.6, 1.25), (4.95, 1.1)], '#0a1526', .07, a)
        if tag:
            p.box(-1.5, .95, 1.2, 2.25, CREAM, a, edge='#8a7a56', ew=.06)
            ink(p, tag, -.15, 1.2, .95, ALERT, a, fit=2.4)


def market(f, rows=True):
    """A wet hall before sunrise."""
    f.sky([(-10, '#06101e'), (0, '#16304a'), (9, '#0c1c30'), (18, '#040a14')])
    with f.world() as p:
        for x in np.arange(-40, 41, 5.):
            p.box(x - .25, 0, x + .25, 15, '#24405c')
        for y in (11.5, 13.4):
            p.box(-40, y, 40, y + .35, '#24405c')
        p.box(-40, -14, 40, 0, p.shade(0, 0, 0, -8, [(0, '#2f4f66'), (1, '#0a1624')]))
        for n, x in enumerate(np.arange(-37.5, 40, 7.5)):                                        # lamps and their reflection
            p.line([(x, 15), (x, 10.1)], '#0a1624', .1)
            p.poly([(x - 1.3, 9.2), (x + 1.3, 9.2), (x + .5, 10.2), (x - .5, 10.2)], '#4a6a80')
            p.poly([(x - 1.1, 9.2), (x + 1.1, 9.2), (x + 4.4, 0), (x - 4.4, 0)], '#dff2ff', .09)
            p.disc(x, 9.15, .5, '#f4fbff')
            p.lamp(x, 9, 3.4, (.85, .95, 1), .4)
            p.poly([(x - 2.6, 0), (x + 2.6, 0), (x + 1.6, -6), (x - 1.6, -6)], '#bfe0f0', .12)
    if rows:
        with f.world() as p:
            for n in range(9):
                p.box(-26 + 6.3 * n, .2, -20.6 + 6.3 * n, .55, '#5a7080', edge='#1a2a38', ew=.05)
                tuna(p, -23.2 + 6.3 * n, .55, .47, 0, str(21 + n))


def buyer(p, n, x, y, h=5.7, tone='#2f5a8a', face=1, hand=None, cap='#f4f8f4', **k):
    """A man of the market: cap, boots, apron."""
    guest(p, x, y, h, top=tone, legs='#1c2a3a', skin=(A.SKIN, '#e0b088')[n % 2], hair='#1a1614', face=face, near=hand, cap=cap, apron='#dfe8ec', **k)


def s_tuna(f, i0):
    i = f.i
    if i == N('tun1'):
        f.view(mix(-5, 3, f.k(i, 0, 3.6)), 3.8, 54, 560)
        market(f)
        with f.world() as p:
            for n in range(6):
                x = -19 + 7.4 * n + (.8 if n % 2 else -.8) * f.since(i)
                fc = 1 if n % 2 else -1
                buyer(p, n, x, -2.4, 5.6, ('#2f5a8a', '#3f6a5a', '#4a4a7a')[n % 3], fc, (x + fc * 1.3, .6), step=.5 * math.sin(f.t * 4 + n))
                p.poly([(x + fc * 1.4, .6), (x + fc * 6, 2.2), (x + fc * 6, -1.0)], '#fff6d0', .16)
        f.puffs(0, -2, 22, 5, 36, 3.2, '#cfe4f0', .10, .2, 2, seed=3)
        f.bloom(.5, 185)
        f.big(i, 'TOKYO, 2026', 165, 140, WHITE, delay=.3)
    elif i in (N('tun2'), N('tun3'), N('tun4'), N('tun5')):
        f.view(*f.track([(N('tun2'), (.4, 2.8, 104)), (N('tun3'), (0, 4.0, 70)), (N('tun4'), (4.9, 4.7, 106)), (N('tun5'), (0, 4.2, 64))], .9), 560)
        market(f, False)
        t4 = f.k(N('tun4'), .1, 3.0)
        sold = f.k(N('tun5'), .2, .3)
        with f.world() as p:
            p.lamp(0, 3, 11, (.8, .93, 1), .35)
            if i >= N('tun3'):
                hop = .5 * abs(math.sin(f.t * 7)) * (i == N('tun4'))
                buyer(p, 0, -8.8, 0, 6.1, SHE, 1, (-7.3, 5.9 + hop))
                buyer(p, 1, 8.8, 0, 6.1, YOU, -1, (7.3, 6.0 + .5 * abs(math.cos(f.t * 7)) * (i == N('tun4')) + 1.1 * sold), far=(9.9, 7.6) if sold > .5 else None, bend=(1, 1))
                k = f.k(N('tun3'), 1.4, .2)
                for n in range(5):                                                                # five wins in a row
                    q = eo(f.k(N('tun3'), 1.3 + .18 * n, .25)) * (i == N('tun3'))
                    if q > 0:
                        x = -11.4 + 1.3 * n
                        p.poly([(x - .3, 8.6), (x + .3, 8.6), (x + .2, 7.9), (x - .2, 7.9)], ALERT, q)
                        p.disc(x, 7.6, .48 * q, '#ffd25a', q, edge='#8a5a14', ew=.08)
                        ink(p, '1', x, 7.3, .62, '#6a3a0c', q)
            p.box(-7.0, -.1, 7.2, .55, '#8a98a4', edge='#2a3844', ew=.08)
            for q in (-6, -2, 2, 6):
                p.box(q - .25, -1.1, q + .25, -.1, '#5a6874')
            tuna(p, 0, .55 + .05 * math.sin(f.t * 2), 1.12, 0, '1')
            for n in range(26):                                                                  # crushed ice
                q = -6.6 + .53 * n
                p.disc(q, .62, .30 + .12 * (n % 3), '#eafaff', .9, squash=.7)
            if i == N('tun5'):
                A.rays(p, 0, 3.2, 26, f.t, '#ffd25a', .09)
                for n in range(28):
                    u = cl(f.since(i, .3) * .8 - n * .02)
                    if 0 < u < 1:
                        an = math.pi * (.15 + .7 * ((n * .618) % 1))
                        p.disc(10 * u * math.cos(an), 3 + 9 * u * math.sin(an) - 7 * u * u, .34, BRASS, 1 - u * .6, edge='#8a6420', ew=.06)
        f.puffs(0, 0, 14, 3.4, 14, 1.8, '#dff0f8', .12, .25, 1, seed=8)
        f.bloom(.5, 190)
        f.big(N('tun2'), '535 POUNDS', 165, 140, WHITE, delay=1.0)
        f.big(N('tun3'), 'THE FIVE-TIME WINNER', 150, 105, WHITE, delay=1.3)
        if i == N('tun4'):
            f.hud('PRICE', f'${int((.4 + 2.8 * t4 ** 1.6) * 100) / 100:.2f}M', colour=mix_hex('#ffcc38', '#ff5c48', t4), live=True)
        f.big(N('tun5'), '$3.2 MILLION', 165, 165, GOLD, delay=.1)
    elif i == N('tun6'):
        f.view(0, 0, 64, 560)
        f.sky([(-9, '#06101e'), (0, '#1c3f5c'), (9, '#06101e')])
        with f.world() as p:
            p.box(-40, -20, 40, -4.6, '#0a1624')
            tuna(p, -8.6, -4.5, .60, 0, '2')
            tuna(p, 6.0, -4.5, 1.02, 0, '1')
            p.box(-10.3, 0.0, -7.1, 1.0, '#8fcf98', edge='#23583c', ew=.07)
            for n in range(65):                                                                    # sixty-five times the other price
                k = cl(f.since(i, .7) * 2.2 - n * .032)
                x, y = .2 + .92 * (n % 13), .2 + 1.02 * (n // 13)
                p.box(x, y + 2 * (1 - eo(k)), x + .82, y + .88 + 2 * (1 - eo(k)), '#8fcf98' if n else '#ffd25a', k, edge='#23583c', ew=.05)
            ink(p, 'x1', -8.7, 1.5, 1.4, CREAM)
            ink(p, 'x65', -2.1, 2.2, 1.8, GOLD, f.k(i, 1.6, .3))
        f.bloom(.35, 210)
        f.big(i, 'NUMBER TWO: 1/65', 150, 115, WHITE, delay=1.3)
    elif i == N('tun7'):
        f.view(0, 1.1, 92 + 2 * f.since(i), 560)
        f.sky([(-8, '#3a1f12'), (0, '#a8643a'), (8, '#f0c890')])
        with f.world() as p:
            p.box(-30, -20, 30, -1.6, '#6a3a22', edge='#2a1410', ew=.1)
            p.box(-7.2, -1.6, 7.2, -1.0, '#14100e', edge='#4a2a1a', ew=.08, r=.2)                     # the board with the pieces
            for q in (-5, 5):
                p.box(q - .6, -2.5, q + .6, -1.6, '#14100e')
            for n in range(4):
                x = -4.9 + 3.2 * n
                p.poly(curve([(x - 1.05, -1.0), (x - 1.15, -.1), (x - .7, .35), (x + .7, .35), (x + 1.15, -.1), (x + 1.05, -1.0)], 7), '#fffdf4', edge='#c8c0a8', ew=.06)
                top = ('#c8283a', '#e8606a', '#f09a96', '#c8283a')[n]
                fish = curve([(x - 1.45, .05), (x - 1.1, .85), (x, 1.15), (x + 1.2, .8), (x + 1.55, 0), (x + 1.0, .2), (x, .5), (x - 1.0, .25)], 8)
                p.poly(fish, top, edge=shade(top, .6), ew=.06)
                with p.clip(fish):
                    for q in range(5):
                        p.line([(x - 1.3 + .6 * q, -.2), (x - .8 + .6 * q, 1.3)], '#ffe0dc', .07, .75)
            k = eo(f.k(i, 2.2, .35))
            with p.at(0, 3.5 + .1 * math.sin(f.t * 2), -3):
                p.box(-3.4, -.75, 3.4, .95, CREAM, k, edge=ALERT, ew=.12, r=.15)
                ink(p, 'USUAL PRICE', 0, -.42, 1.15, INK, k, fit=6)
        f.bloom(.35, 218)
    elif i == N('tun8'):
        f.view(0, 3.8, 66 + 1.5 * f.since(i), 560)
        market(f, False)
        with f.world() as p:
            tuna(p, 0, .3, .82, 0, '1')
            buyer(p, 1, 0, -1.4, 6.3, YOU, 1, (1.9, 5.9), far=(-1.8, 5.6), bend=(-1, 1))
            for n in range(8):                                                                       # lenses from every side
                s_ = -1 if n < 4 else 1
                x = s_ * (5.4 + 2.5 * (n % 4))
                y = -1.5 - .25 * (n % 2)
                someone(p, n + 2, x, y, 5.5, face=-s_, near=(x - s_ * .9, y + 4.6), far=(x - s_ * .6, y + 4.2), dress=False)
                cx, cy = x - s_ * 1.0, y + 4.95
                p.box(cx - .75, cy - .45, cx + .75, cy + .45, '#14181e', edge='#3a464e', ew=.06, r=.1)
                p.box(min(cx - s_ * .7, cx - s_ * 1.25), cy - .3, max(cx - s_ * .7, cx - s_ * 1.25), cy + .3, '#2a343c')
                p.disc(cx + .4 * s_, cy + .2, .1, ALERT)
                on = math.sin(f.t * 7.3 + n * 2.1) > .72
                if on:
                    p.lamp(cx - s_ * 1.3, cy, 4.2, (1, 1, 1), .8)
        f.bloom(.6, 180)
        f.big(i, 'EVERY CAMERA', 165, 135, WHITE, delay=.5)
    elif i == N('tun9'):
        k = eo(f.k(i, .0, .8))
        f.view(0, 0, 80, 560)
        f.sky([(-8, '#16304a'), (0, '#4a7a96'), (8, '#16304a')])
        with f.world() as p:
            A.rays(p, 0, 0, 18, f.t, '#dff2ff', .07)
            with p.at(0, -.1, mix(-400, -4, k) + math.sin(f.t), mix(.2, 1, k)):
                p.box(-5.6, -4.3, 5.6, 4.3, '#000000', .3)
                p.box(-5.8, -4.1, 5.4, 4.5, '#f4efe0', edge='#a89a80', ew=.08)
                ink(p, 'THE MORNING', -.2, 3.15, 1.15, INK, fit=9)
                p.line([(-5.3, 2.9), (4.9, 2.9)], INK, .08)
                p.box(-5.3, -1.9, 4.9, 2.6, '#8fb0c4')
                with p.clip([(-5.3, -1.9), (4.9, -1.9), (4.9, 2.6), (-5.3, 2.6)]):
                    tuna(p, -.1, -1.7, .78)
                    buyer(p, 1, 2.9, -2.9, 5.4, YOU, -1, (1.5, 2.0))
                for n in range(4):
                    for q in range(3):
                        p.line([(-5.2 + 3.45 * q, -2.35 - .45 * n), (-2.4 + 3.45 * q - (.8 if n == 3 else 0), -2.35 - .45 * n)], '#a89a80', .16)
        f.bloom(.35, 218)
        f.big(i, 'THE FRONT PAGE', 130, 105, GOLD, delay=1.5)
    else:
        f.view(0, 4.7, 78 + 2 * f.since(i), 560)
        f.sky([(-20, '#03191c'), (10, '#0b2b2c')])
        f.art(A.hall_wall(False), 6.5)
        with f.world() as p:
            p.box(-50, -6, 50, 30, '#03191c', .45)
            bank(p, -40, 40, 0, 9)
            p.lamp(0, 4, 8, (1, .85, .5), .4)
            k = f.k(i, 1.2, .4)
            A.held(p, 0, .05, 6.2, 7, YOU, .5 + .5 * k, hair='#33211c')
            for s_, word, tone, d in ((-1, 'THE THING?', '#1f8a74', 1.3), (1, 'THE WIN?', ALERT, 1.8)):
                q = eo(f.k(i, d, .35))
                with p.at(s_ * 6.3, 3.4 + .2 * math.sin(f.t * 2 + s_), s_ * 4 * math.sin(f.t * 1.3)):
                    p.poly([(-s_ * 3.6, 0), (-s_ * 2.6, 1.35), (s_ * 3.2, 1.35), (s_ * 3.2, -1.35), (-s_ * 2.6, -1.35)], tone, q, edge=CREAM, ew=.12)
                    p.disc(-s_ * 2.75, 0, .22, INK, q)
                    ink(p, word, s_ * .35, -.45, 1.2, CREAM, q, fit=4.9)
        f.bloom(.45, 195)
        f.big(i, 'WHAT ARE YOU BUYING?', 150, 105, WHITE, delay=.9)


# --- the bidder who is a lamp ----------------------------------------------------------------------------------------------------
def dim_hall(f, a=.4, shift=0.):
    f.sky([(-20, '#03191c'), (10, '#0b2b2c')])
    f.art(A.hall_wall(False), shift)
    with f.world() as p:
        p.box(-70, -6, 70, 31, '#03191c', a)


def arm_out(p, x0, y0, x1, y1, tone, n, k=1., s=1., skin=A.SKIN):
    """Only an arm with a number."""
    x, y = mix(x0, x1, k), mix(y0, y1, k)
    p.line([(x0, y0), (x, y)], shade(tone, .5), .95 * s)
    p.line([(x0, y0), (x, y)], tone, .78 * s)
    an = math.atan2(y1 - y0, x1 - x0)
    hx, hy = x + .45 * s * math.cos(an), y + .45 * s * math.sin(an)
    p.disc(hx, hy, .46 * s, skin, edge=shade(skin, .6), ew=.05)
    p.line([(hx, hy), (hx, hy + 1.3 * s)], '#c98a4e', .2 * s)
    A.disc_paddle(p, hx, hy + 2.1 * s, 1.05 * s, n, tone)


def s_lamp(f, i0):
    i = f.i
    if i == N('cha1'):
        on = f.k(i, 2.0, .25)
        f.view(0, 7.6, 62, 560)
        dim_hall(f, mix(.72, .30, on))
        with f.world() as p:
            p.box(-40, -2, 40, .2, '#3c2a20')
            A.held(p, -9.0, .2, 7.6, 7, YOU, .8 + .2 * math.sin(f.t * 5), r=1.1)
            if on < .5:                                                            # a shadow that lifts its number
                p.disc(6.5, 9.0, 4.4, '#dff2ff', .10)
            A.chandelier(p, 6.5, 10.4, f.t, 1.5, mix(.05, 1, on), a=mix(.10, 1, on))
            if on < .98:
                A.held(p, 6.5, .2, 8.4, '?', '#0a1618', .85 + .15 * math.sin(f.t * 5 + 2), face=-1, r=1.2, skin='#0a1618', hair='#0a1618', a=1 - on)
            if on > .1:
                arm_out(p, 3.0, 6.0, -.6, 7.6 + .5 * math.sin(f.t * 5), BRASS, 0, on, 1.1, '#dff6ff')
        f.bloom(.6, 180)
        f.big(i, 'A LAMP?', 160, 150, GOLD, delay=2.1)
    elif i in (N('cha2'), N('cha3')):
        up = f.k(N('cha3'), 0, .9)
        f.view(*f.track([(N('cha2'), (-1, 4.6, 54)), (N('cha3'), (7.5, 12.2, 74))], 1.0), 560)
        dim_hall(f, .28)
        with f.world() as p:
            p.box(-60, -6, 60, .1, '#7a4a2c', edge=DARKWOOD, ew=.1)
            A.chandelier(p, 8.5, 14.6, f.t, 1.25, 1)
            for x in (-17.5,):
                A.chandelier(p, x, 17.5, f.t, .9, .7)
            p.box(-17.2, 0, -8.2, 1.0, '#8a5228', edge=DARKWOOD, ew=.1)
            A.rostrum(p, -15.5, 1.0, f.t, price='BID')
            k = f.k(N('cha2'), .2, .35)
            p.line([(-15.6, 5.7), (-13.6, 6.6 + 1.8 * up)], '#232a38', .5)
            p.disc(-13.4, 6.7 + 1.85 * up, .24, A.SKIN)
            for n in range(3):                                                             # the front rows are full, the last row is empty
                someone(p, n + 3, -5.5 + 3.4 * n, .1, 5.5, sit=True, face=-1, dress=False, near=(-7.0 + 3.4 * n, 2.5), far=(-6.8 + 3.4 * n, 2.3))
                A.chair(p, -5.5 + 3.4 * n, 0, 1.0, -1)
            for n in range(4):
                A.chair(p, 6.0 + 3.4 * n, 0, 1.0, -1, tone='#8a3a40')
            p.lamp(11, 2.5, 7, (1, .9, .6), .3 * (1 - up))
            A.say(p, -8.2, 9.9, 'NEW BID!', k, 1.5, tail=(-2.2, -1))
            if i == N('cha2'):
                q = f.k(i, .9, .6)
                pts = [(mix(-12.8, 11, u), 6.7 + 2.2 * math.sin(math.pi * u) - 3.2 * u) for u in np.linspace(0, q, 16)]
                p.line(pts, GOLD, .18, .9, dash=[.6, .4])
                ink(p, '?', 11.3, 4.2, 2.6, GOLD, f.k(i, 1.7, .25), edge=INK, ew=.05)
            else:
                pts = [(mix(-12.8, 6.2, u), 8.6 + 2.6 * u) for u in np.linspace(0, f.k(i, .1, .6), 12)]
                p.line(pts, GOLD, .18, .9, dash=[.6, .4])
                for n in range(8):
                    u = (f.t * .9 + n * .31) % 1
                    an = n * .785
                    p.line([(8.5 + 6.4 * math.cos(an), 13.0 + 4.2 * math.sin(an)), (8.5 + (6.9 + u) * math.cos(an), 13.0 + (4.6 + u) * math.sin(an))], '#fff0c0', .14, 1 - u)
        f.bloom(.6, 182)
        f.big(N('cha2'), 'WHO BID?', 165, 135, WHITE, delay=1.6)
    elif i == N('cha4'):
        f.view(0, 0, 76 + 2 * f.since(i), 560)
        f.sky([(-8, '#04282b'), (0, '#12625a'), (8, '#04282b')])
        with f.world() as p:
            A.rays(p, -5.5, 1.5, 18, f.t, '#ffd98a', .09)
            A.chandelier(p, -6.0, 1.6, f.t, .92, 1)
            with p.at(4.6, -.4, 2 + math.sin(f.t)):
                A.card(p, 0, 0, 9.8, 7.0, '#fffdf2', '#b8a888')
                p.box(-4.9, 2.1, 4.9, 3.5, EMERALD)
                ink(p, 'BIDDER REGISTER', 0, 2.4, .95, CREAM, fit=9)
                for n, (k_, v, tone) in enumerate((('NUMBER', '0', INK), ('NAME', 'NOBODY', ALERT), ('SEAT', 'THE CEILING', INK))):
                    y = .85 - 1.5 * n
                    ink(p, k_, -4.3, y - .2, .72, '#8a8470', align='l')
                    ink(p, v, -1.3, y - .3, 1.05, tone, f.k(i, .5 + .55 * n, .2), align='l', fit=5.8)
                    p.line([(-4.4, y - .6), (4.4, y - .6)], '#d8ccb0', .05)
        f.bloom(.45, 205)
        f.big(i, 'A BID FROM NOBODY', 150, 120, GOLD, delay=1.9)
    elif i == N('cha5'):
        f.view(0, 0, 62, 560)
        f.sky([(-9, '#04282b'), (0, '#0f5650'), (9, '#04282b')])
        k = f.k(i, .2, .3)
        level = -4.2 + 5.6 * min(1, int(f.since(i, .8) * 2.2) / 6) if f.since(i) > .8 else -4.2
        with f.world() as p:
            A.rays(p, 0, 0, 20, f.t, '#5fd0c0', .05)
            p.box(-3.4, -4.9, 3.4, 4.8, '#041c1e', edge=BRASS, ew=.2, r=.2)                       # the price as a water level
            with p.clip([(-3.2, -4.7), (3.2, -4.7), (3.2, 4.6), (-3.2, 4.6)]):
                water(p, f.t, -3.2, 3.2, level, -4.7, speed=2, amp=.1, streaks=12, n=30)
            p.line([(-4.6, 1.9), (4.6, 1.9)], ALERT, .2, k, dash=[.7, .35])
            p.box(-13.6, 1.1, -4.8, 2.7, ALERT, k, r=.2)
            ink(p, 'SECRET MINIMUM', -9.2, 1.45, 1.05, CREAM, k, fit=8)
            for s_ in (-1, 1):                                                                     # curtains around the secret
                for n in range(3):
                    p.poly(curve([(s_ * (4.9 + .8 * n), 4.9), (s_ * (5.6 + .8 * n), 4.9), (s_ * (5.5 + .8 * n), 3.6), (s_ * (4.8 + .8 * n), 3.6)], 5), '#5a2a4a', .0)
            for n in range(6):                                                                       # every step comes from the lamp
                q = f.k(i, .8 + .455 * n, .25)
                y = -4.2 + 5.6 * (n + 1) / 6
                if q > 0:
                    A.disc_paddle(p, mix(11.5, 4.7 + .0 * n, eo(q)), mix(4.2, y, eo(q)), .62, 0, BRASS, 0, 1)
            A.chandelier(p, 10.6, 3.0, f.t, .55, 1)
        f.bloom(.45, 200)
        f.big(i, 'LEGAL, UP TO HERE', 150, 115, WHITE, delay=1.6)
    else:
        f.view(0, 0, 66, 560)
        f.sky([(-9, '#16203c'), (0, '#3a5484'), (9, '#16203c')])
        with f.world() as p:
            r = np.random.default_rng(6)
            for n in range(26):                                                                       # the city at night
                x, h = -18 + 1.45 * n, 3 + 7.5 * r.random()
                p.box(x, -12, x + 1.35, -4.8 + h, '#0e1830')
                for q in range(int(h * 1.3)):
                    if r.random() < .6:
                        p.box(x + .3, -4.6 + .75 * q, x + .65, -4.3 + .75 * q, '#ffd98a', .8)
            fall = f.k(i, 1.0, .9)
            with p.at(-4.2 - 3.6 * fall, .1 - .9 * fall, -4 - 14 * fall):
                A.card(p, 0, 0, 6.6, 7.6, CREAM, '#b8a888')
                ink(p, 'THE RULE', 0, 2.2, 1.3, INK, fit=5.6)
                for n in range(4):
                    p.line([(-2.5, 1.2 - .75 * n), (2.5 - (n == 3) * 1.6, 1.2 - .75 * n)], '#b8a888', .2)
                p.disc(1.7, -2.5, .8, ALERT)
                for e in (-1, 1):                                                                    # crossed out
                    p.line([(-2.9 * fall, -3.2 * e * fall), (2.9 * fall, 3.2 * e * fall)], ALERT, .5, fall)
            k = f.k(i, 2.7, .4)
            for n in range(2):
                x = 3.4 + 7.2 * n
                p.poly([(x - 2.9, 1.6), (x, 3.3), (x + 2.9, 1.6)], '#f0e4c8', k, edge='#8a7a56', ew=.1)
                p.box(x - 2.7, -4.6, x + 2.7, 1.5, '#e4d6b4', k, edge='#8a7a56', ew=.1)
                for q in (-1.9, -.65, .65, 1.9):
                    p.box(x + q - .3, -4.2, x + q + .3, 1.3, '#fffaf0', k, edge='#b8a888', ew=.05)
                p.box(x - 2.2, -2.5, x + 2.2, -.8, EMERALD, k, edge=BRASS, ew=.1)
                ink(p, 'NO CHANGE', x, -2.1, .95, CREAM, k, fit=3.9)
        f.bloom(.4, 205)
        f.big(i, '2022: RULE GONE', 150, 125, WHITE, delay=.9)


def strings(p, x, y0, y1):
    p.line([(x, y0), (x, y1)], '#f3e0b0', .06, .85)


def s_shill(f, i0):
    i = f.i
    if i == N('shi1'):
        f.view(0, mix(3.9, 7.4, f.k(i, 0, 2)), 60, 560)
        dim_hall(f, .5)
        with f.world() as p:
            p.box(-40, -6, 40, 0, '#3c2a20')
            p.box(-40, 12.2, 40, 20, '#14100e')                                     # the loft above the ceiling
            p.box(-40, 11.8, 40, 12.3, WOOD, edge=DARKWOOD, ew=.1)
            for n in range(7):
                x = -14.4 + 4.8 * n
                pull = .6 * math.sin(f.t * 3 + n * 1.3)
                A.chair(p, x, 0, 1.0, tone='#8a3a40')
                strings(p, x, 12, 5.0 + pull)
                p.line([(x, 5.0 + pull), (x, 3.4 + pull)], '#c98a4e', .17)
                A.disc_paddle(p, x, 5.9 + pull, .95, 31 + 8 * n, '#8a9aa0')
                p.disc(x, 12.9, .36, A.SKIN)
                p.line([(x, 13.0), (x + .8, 15.0)], '#232a38', .6)
        f.bloom(.5, 185)
        f.big(i, 'EMPTY CHAIRS', 880, 120, RED, delay=.4)
    elif i in (N('shi2'), N('shi3')):
        k = eo(f.k(N('shi3'), .3, 1.0))
        f.view(*f.track([(N('shi2'), (0, 4.9, 72)), (N('shi3'), (1.9, 5.2, 66))], .9), 560)
        f.sky([(-8, '#1c100c'), (6, '#5a3220'), (16, '#2a1610')])
        with f.world() as p:
            p.box(-40, 0, 40, 18, p.shade(0, 16, 0, 0, [(0, '#3a2014'), (1, '#7a4a2c')]))
            p.box(-40, -8, 40, 0, '#2a1610')
            if k > 0:                                                                  # what is behind the cabinets
                p.box(-13.5, .4, 13.5, 11.2, '#0c0808')
                p.lamp(0, 6, 11, (1, .3, .25), .5 * k)
                for n in range(5):
                    x = -10.4 + 5.2 * n
                    up = .5 + .5 * math.sin(f.t * 4 + n * 1.7)
                    guest(p, x, .5, 5.9, top='#3a2f38', legs='#1c1620', hair=('#2a1a14', '#8a8078', '#5a3018', '#141018', '#b9b0a4')[n], tie=ALERT, near=(x + .9, 5.4 + .9 * up), far=(x - .8, 2.8), skin=A.SKIN)
                    p.line([(x + .9, 5.5 + .9 * up), (x + .95, 6.6 + .9 * up)], '#c98a4e', .16)
                    A.disc_paddle(p, x + .95, 7.4 + .9 * up, .95, 52 + 9 * n, ALERT)
            for s_ in (-1, 1):                                                             # the cabinets slide to the sides
                dx = s_ * 12.5 * k
                x0, x1 = sorted((dx, dx + s_ * 13.6))
                p.box(x0, .3, x1, 11.4, WOOD, edge=DARKWOOD, ew=.16)
                for c in range(2):
                    cx = dx + s_ * (3.5 + 6.5 * c)
                    for row in range(2):
                        y = .9 + 5.2 * row
                        p.box(cx - 2.8, y, cx + 2.8, y + 4.6, '#f4dca4', edge=DARKWOOD, ew=.14)
                        p.lamp(cx, y + 3.6, 3, (1, .95, .7), .5)
                        m = (c + 2 * row + (s_ > 0)) % 4
                        if m == 0:                                                         # an old ball
                            p.disc(cx, y + 1.7, 1.3, '#f4e8d0', edge='#a88a5a', ew=.08)
                            for e in (-1, 1):
                                p.line(curve([(cx + e * .95, y + 2.7), (cx + e * .45, y + 1.7), (cx + e * .95, y + .7)], 8, False), ALERT, .09)
                        elif m == 1:                                                         # a bat
                            p.line([(cx - 1.9, y + .8), (cx + 1.0, y + 3.0)], '#a8683a', .34)
                            p.line([(cx - .2, y + 2.1), (cx + 1.7, y + 3.55)], '#a8683a', .62)
                        elif m == 2:                                                         # a card of a player who never was
                            p.box(cx - 1.1, y + .4, cx + 1.1, y + 3.7, '#f8f0dc', edge='#8a7a56', ew=.08)
                            p.box(cx - .9, y + 1.1, cx + .9, y + 3.5, '#e88a4a')
                            guest(p, cx, y + .6, 3.0, top='#dfe8ec', cap='#1f4a6a', hair='#2a1a14')
                            p.box(cx - .9, y + .55, cx + .9, y + 1.1, '#1f4a6a')
                        else:                                                                # a cap
                            p.poly(curve([(cx - 1.3, y + .9), (cx - 1.2, y + 2.3), (cx, y + 2.9), (cx + 1.1, y + 2.2), (cx + 1.2, y + .9)], 7), '#1f4a6a', edge='#0c2236', ew=.08)
                            p.poly(curve([(cx + .9, y + 1.0), (cx + 2.4, y + .8), (cx + 2.3, y + .5), (cx + .6, y + .7)], 6), '#163650')
                        p.box(cx - 2.7, y + .1, cx + 2.7, y + .4, '#c9854a')
        f.bloom(.45, 195)
        f.big(N('shi2'), 'OLD TREASURES', 150, 120, GOLD, delay=1.0)
        if i == N('shi3'):
            f.hud('FAKE BIDS', '2002-2009', 'SEVEN YEARS', colour=RED)
    elif i == N('shi4'):
        f.view(0, 0, 78 + 2 * f.since(i), 560)
        f.sky([(-8, '#1c100c'), (0, '#7a4a2c'), (8, '#1c100c')])
        k = f.k(i, 1.25, .18)
        with f.world() as p:
            with p.at(0, 0, -3 + math.sin(f.t) + 2 * k):
                A.card(p, 0, 0, 12.5, 7.2, '#fffdf2', '#b8a888')
                ink(p, 'SALE No. 418', -5.5, 2.1, 1.1, INK, align='l')
                p.disc(3.9, 1.0, 1.35, '#f4e8d0', edge='#a88a5a', ew=.08)
                for e in (-1, 1):
                    p.line(curve([(3.9 + e * 1.0, 2.0), (3.9 + e * .5, 1.0), (3.9 + e * 1.0, 0)], 8, False), ALERT, .09)
                for n in range(3):
                    p.line([(-5.4, .9 - .8 * n), (.9 - .9 * n, .9 - .8 * n)], '#c9bfa8', .24)
                ink(p, 'WINNER: OUR OWN PEOPLE', -5.5, -2.7, .95, '#8a8470', align='l', fit=10.5)
                if k > 0:
                    with p.at(0, -.1, 12, mix(1.8, 1, k)):
                        p.box(-5.3, -1.35, 5.3, 1.35, None, k, edge=ALERT, ew=.3, r=.2)
                        ink(p, 'CANCELED', 0, -.95, 2.3, ALERT, k, fit=9.6)
        f.shake(9 * max(0, 1 - f.since(i, 1.4) * 4) * (k > .9))
        f.bloom(.35, 215)
        f.big(i, 'IF THE FAKE WINS', 130, 110, WHITE, delay=.2)
    elif i == N('shi5'):
        f.view(0, 4.2, 74, 560)
        f.sky([(-8, '#0c1014'), (5, '#2c3640'), (14, '#0c1014')])
        with f.world() as p:
            p.box(-40, 0, 40, 12, p.shade(0, 12, 0, 0, [(0, '#3a4650'), (1, '#5a6872')]))
            for y in np.arange(0, 12, 1.5):
                for x in np.arange(-20 + (1.5 if int(y / 1.5) % 2 else 0), 20, 3):
                    p.box(x, y, x + 2.9, y + 1.4, None, edge='#2a343c', ew=.06)
            p.box(-40, -8, 40, 0, '#1a2026')
            p.poly([(6.5, 9), (9.5, 9), (4.5, 0), (-3.5, 0)], '#dff2ff', .14)
            p.box(6.4, 7.0, 9.6, 9.4, '#8fb8d0', edge='#1a2026', ew=.2)
            guest(p, 1.2, .9, 5.9, top='#c9864a', legs='#a86a34', hair='#c8c0b4', sit=True, lean=7, near=(2.7, 2.3), far=(2.5, 2.2))
            p.box(-1.5, 1.2, 4.4, 1.9, '#4a5660', edge='#1a2026', ew=.08)
            n_ = int(20 * f.k(i, .9, 1.4))                                                    # one stroke a month
            for n in range(n_):
                g, c = divmod(n, 5)
                x, y = -11.3 + 2.3 * (g % 2), 7.2 - 2.1 * (g // 2)
                if c < 4:
                    p.line([(x + .36 * c, y), (x + .36 * c + .05, y + 1.4)], CREAM, .11)
                else:
                    p.line([(x - .25, y + .2), (x + 1.4, y + 1.2)], CREAM, .11)
            slam = mix(-30, 0, eo(f.k(i, .1, .5)))
            for q in np.arange(-13, 14, 1.35):                                                 # the door closes
                p.line([(q + slam, 0), (q + slam, 12)], '#8a98a4', .30)
                p.line([(q + slam - .07, 0), (q + slam - .07, 12)], '#c8d4dc', .07)
            p.box(-14 + slam, 5.6, 14 + slam, 6.1, '#8a98a4')
        f.bloom(.4, 200)
        f.big(i, '20 MONTHS', 150, 140, RED, delay=1.0)
    elif i == N('shi6'):
        f.view(-2.2, .4, 72 + 2 * f.since(i), 560)
        f.sky([(-8, '#0a1030'), (0, '#26306a'), (8, '#0a1030')])
        with f.world() as p:
            A.rays(p, 0, 0, 18, f.t, '#8fa8ff', .06)
            p.box(-20, -12, 20, -4.2, '#0a1030')
            p.poly([(-8.2, -4.9), (8.2, -4.9), (6.4, -3.7), (-6.4, -3.7)], '#8a98b8', edge='#3a4670', ew=.1)
            p.box(-6.4, -3.7, 6.4, 3.6, '#1a2040', edge='#8a98b8', ew=.22, r=.3)
            p.box(-5.9, -3.2, 5.9, 3.1, '#0c1230')
            for n in range(9):                                                                       # lines of code
                w = 1.2 + 3.6 * ((n * .618) % 1)
                y = 2.5 - .62 * ((n + f.t * 1.4) % 9)
                p.line([(-5.3, y), (-5.3 + w, y)], ('#5fd0c0', '#8fa8ff', '#ffb03a')[n % 3], .17, .8)
            up = .5 + .5 * math.sin(f.t * 5)
            pts = [(2.6, -2.9), (4.4, .6), (2.4, 2.8 + .8 * up)]                                          # an arm grows out of it
            p.line(pts, '#3a4670', .95)
            p.line(pts, '#c8d4f0', .7)
            for q in pts:
                p.disc(*q, .6, '#8a98b8', edge='#3a4670', ew=.12)
                p.disc(*q, .2, ALERT)
            p.line([(2.4, 3.0 + .8 * up), (2.4, 4.0 + .8 * up)], '#c98a4e', .18)
            A.disc_paddle(p, 2.4, 4.6 + .8 * up, 1.05, 99, '#5a6ae0')
        f.bloom(.5, 190)
        f.s.text('NO HANDS', 330, 400, 120, WHITE, f.k(i, 1.0, .2), fit=520)
        f.s.text('AT ALL', 330, 530, 120, GOLD, f.k(i, 1.25, .2), fit=520)
    elif i in (N('shi7'), N('shi8')):
        eight = i == N('shi8')
        t7 = f.since(N('shi7'))
        f.view(*f.track([(N('shi7'), (0, 3.6, 58)), (N('shi8'), (0, 4.4, 66))], .9), 560)
        f.sky([(-8, '#10162e'), (4, '#3a4a80'), (14, '#10162e')])
        with f.world() as p:
            p.box(-40, -10, 40, 0, '#1a2240')
            p.line([(-40, -2.4), (40, -2.4)], '#ffd25a', .14, .7, dash=[2, 1.4])
            for x in np.arange(-21, 24, 7.0):
                p.line([(x, 0), (x, 12.5)], '#26305a', .35)
                p.lamp(x, 12.3, 4, (.8, .88, 1), .5)
            if not eight:
                for n in range(6):                                                             # used cars, one after the other
                    x = (n * 9.2 - f.t * 2.2) % 55.2 - 27.6
                    tone = ('#8a9ab0', '#c9574a', '#3f8f86', '#d8b04a', '#7a6ab0', '#dfe4ea')[n]
                    p.poly(curve([(x - 3.6, .6), (x - 3.7, 1.7), (x - 2.3, 2.1), (x - 1.3, 3.2), (x + 1.2, 3.2), (x + 2.2, 2.1), (x + 3.6, 1.7), (x + 3.7, .6)], 6), tone, edge=shade(tone, .45), ew=.09)
                    p.poly([(x - 1.9, 2.15), (x - 1.1, 2.95), (x - .1, 2.95), (x - .1, 2.15)], '#dff2ff', .85)
                    p.poly([(x + .15, 2.15), (x + .15, 2.95), (x + 1.0, 2.95), (x + 1.8, 2.15)], '#dff2ff', .85)
                    for q in (-2.2, 2.2):
                        p.disc(x + q, .65, .68, '#14182a')
                        p.disc(x + q, .65, .32, '#8a98b0')
                    jump = int(t7 * 1.6 + n * .4)
                    p.box(x - 1.9, 4.0, x + 1.9, 5.6, CREAM, edge='#3a4670', ew=.08, r=.15)
                    ink(p, f'${6000 + 100 * ((n * 7) % 13) + 200 * jump:,}', x, 4.35, 1.1, ALERT if (t7 * 1.6 + n * .4) % 1 < .3 else INK, fit=3.4)
                p.box(-3.2, 7.4, 3.2, 9.9, '#1a2040', edge='#8fa8ff', ew=.16, r=.25)               # the program that ticks
                ink(p, f'+$200', 0, 7.9, 1.5, '#8fa8ff' if (t7 * 1.6) % 1 > .3 else ALERT)
                for n in range(5):
                    p.line([(-2.4 + 1.2 * n, 7.3), (-12 + 6 * n, 5.8)], '#8fa8ff', .09, .35 + .6 * ((t7 * 1.6) % 1 < .3))
            else:
                for n in range(4):                                                               # borrowed names in front of one machine
                    x = -11.0 + 7.3 * n
                    hop = .22 * math.sin(f.t * 3 + n * 1.4)
                    k = eo(f.k(i, .2 + .28 * n, .35))
                    pts = [(0, 1.0), (x * .55, .4 + .5 * abs(n - 1.5)), (x, 2.6 + hop)]
                    p.line(curve(pts, 9, False), '#8a98b8', .55)
                    p.disc(x, 5.0 + hop, 1.9 * k, '#e8c8a8', edge='#8a5a3a', ew=.1, squash=1.12)               # a mask
                    for e in (-1, 1):
                        p.disc(x + e * .68, 5.3 + hop, .3 * k, '#10162e', squash=.7)
                    p.line(curve([(x - .7 * k, 4.2 + hop), (x, 3.95 + hop), (x + .7 * k, 4.2 + hop)], 6, False), '#8a3a34', .16)
                    p.box(x - 2.6, 1.9 + hop, x + 2.6, 3.1 + hop, CREAM, k, edge='#3a4670', ew=.08, r=.12)
                    ink(p, ('A DEALER', 'B MOTORS', 'C AUTOS', 'D CARS')[n], x, 2.15 + hop, .8, INK, k, fit=4.7)
                p.box(-2.6, -1.6, 2.6, 1.6, '#1a2040', edge='#8fa8ff', ew=.18, r=.3)
                for e in (-1, 1):
                    p.disc(e * .9, .3, .34, ALERT, .6 + .4 * math.sin(f.t * 6))
                p.line([(-1.2, -.7), (1.2, -.7)], '#8fa8ff', .16)
        f.bloom(.5, 190)
        f.big(N('shi7'), 'RAISED BY SOFTWARE', 130, 110, WHITE, delay=1.6)
        f.big(N('shi8'), 'BORROWED NAMES', 135, 120, RED, delay=.6)
    else:
        f.view(0, 0, 70 + 1.5 * f.since(i), 560)
        f.sky([(-9, '#14202c'), (0, '#3f5a70'), (9, '#14202c')])
        hit = ss(1 - abs(f.since(i, 2.5)) / .22)
        with f.world() as p:
            A.rays(p, 0, -1, 20, f.t, '#dff2ff', .06)
            p.box(-20, -20, 20, -4.4, '#14202c')
            p.box(-6.6, -4.4, 2.6, -3.4, WOOD, edge=DARKWOOD, ew=.12, r=.15)
            k = f.k(i, .9, .9)
            for n in range(int(24 * k)):
                money(p, -2.0, -3.4 + .62 * (n // 4) + 0 * n, 4, 4, .95) if n % 4 == 0 else None
            with p.at(7.4, -1.3, mix(-46, 4, hit)):                                                       # a judge's hammer
                p.line([(0, 0), (-5.4, 0)], '#8a4a2c', .55)
                p.box(-6.9, -1.5, -4.6, 1.5, WOOD, edge=DARKWOOD, ew=.14, r=.2)
                for q in (-.9, .9):
                    p.box(-7.0, q - .16, -4.5, q + .16, BRASS)
        f.shake(10 * hit)
        f.bloom(.4, 205)
        f.big(i, 'MORE THAN $3 MILLION', 150, 115, GOLD, 'JANUARY 2026', delay=1.5)


# --- a river that runs in a circle ----------------------------------------------------------------------------------------------------
def ring(p, f, r0, r1, speed=.5, n=70, seed=3, x=0., y=0.):
    """A round canal from above."""
    p.disc(x, y, r1 + .5, '#e8d8a8', edge='#8a7a4a', ew=.12)
    p.disc(x, y, r1, '#1c8a7e')
    p.disc(x, y, (r0 + r1) / 2 + .6, '#24a594', .7)
    r = np.random.default_rng(seed)
    for u, v, e in r.random((n, 3)):
        q, an = r0 + .3 + (r1 - r0 - .6) * v, 2 * math.pi * u - f.t * speed * (1.2 - .4 * v)
        p.line([(x + q * math.cos(an - d), y + q * math.sin(an - d)) for d in np.linspace(0, .10 + .18 * e, 5)], FOAM, .07, .5)
    p.disc(x, y, r0, '#3f8a5c', edge='#e8d8a8', ew=.4)


def top_boat(p, x, y, turn, tones, s=1., a=1.):
    with p.at(x, y, turn, s):
        p.poly(curve([(-1.5, 0), (-.5, .72), (1.7, 0), (-.5, -.72)], 7), WOOD, a, edge=DARKWOOD, ew=.1)
        for q, tone in zip((-.55, .45), tones):
            p.disc(q, 0, .36, tone, a, edge=CREAM, ew=.07)


def coin(p, x, y, r=.5, a=1., word='$'):
    p.disc(x, y, r, BRASS, a, edge='#8a6420', ew=r * .14)
    ink(p, word, x, y - r * .5, r * 1.25, '#6a4a14', a, fit=r * 1.5)


def s_wheel(f, i0):
    i = f.i
    if i in (N('pen1'), N('pen2'), N('pen3')):
        f.view(*f.track([(N('pen1'), (0, 0, 54)), (N('pen2'), (-3.4, 1.7, 90)), (N('pen3'), (0, .2, 66))], 1.0), 540)
        f.sky([(-12, '#2f6a4a'), (0, '#3f8a5c'), (12, '#2f6a4a')])
        with f.world() as p:
            r = np.random.default_rng(3)
            for u, v, e in r.random((50, 3)):
                q, an = 9.6 + 9 * u, 6.283 * v
                p.disc(q * math.cos(an), q * math.sin(an), .5 + .5 * e, ('#2f7a4a', '#4a9a60', '#26683f')[int(e * 3)], .9)
            ring(p, f, 3.7, 7.9, .55)
            spd = f.t * .42
            for n in range(6):
                an = 2 * math.pi * n / 6 - spd
                q = 5.8 + .7 * math.sin(n * 2.4)
                tones = (SHE, YOU) if n == 4 else (A.LOOKS[n][0], A.LOOKS[n + 3][0])
                top_boat(p, q * math.cos(an), q * math.sin(an), math.degrees(an) - 90, tones, .82)
                if i == N('pen2'):                                                       # every stroke throws a coin into the middle
                    u = (f.t * .8 + n * .37) % 1
                    w = mix(q, 1.6, u)
                    coin(p, w * math.cos(an), w * math.sin(an) + .9 * math.sin(math.pi * u), .36, min(1, 5 * (1 - u)))
            if i == N('pen3'):
                u = (f.since(i) * .55) % 1
                back = cl(u * 5) * (u < .5)
                A.face_clock(p, 0, 0, 2.9, .12 + (.55 * (1 - ss((u - .2) / .8)) if u > .0 else 0), ALERT)
                k = math.sin(math.pi * cl(u * 2.2))
                ink(p, '+ SECONDS', 0, 3.25, 1.05, GOLD, k, edge=INK, ew=.07)
                ink(p, '+ CENTS', 0, -4.25, 1.05, '#8fffb0', k, edge=INK, ew=.07)
            else:
                p.disc(0, 0, 2.5, '#2a6a48')
                for n in range(28):
                    an, q = n * 2.4, .38 * math.sqrt(n) * 1.1
                    coin(p, q * math.cos(an), q * math.sin(an), .42)
        f.bloom(.35, 212)
        f.big(N('pen1'), 'IT NEVER ENDS', 150, 130, WHITE, delay=.9)
        f.big(N('pen2'), '75 CENTS A STROKE', 150, 120, GOLD, delay=1.4)
    elif i in (N('pen4'), N('pen5')):
        t = f.since(N('pen5'))
        f.view(0, 0, 72, 560)
        f.sky([(-8, '#04282b'), (0, '#0f5650'), (8, '#04282b')])
        four = i == N('pen4')
        left = max(0, 1 - f.since(i) / 1.7) * .34 if four else 0
        saves = (.75, 1.45, 2.1)
        secs = 10
        if not four:
            last = max([q for q in saves if t >= q] or [-9])
            secs = max(1, 9 - int((t - last) * 12)) if last > 0 else max(1, 3 - int(t * 4))
            left = secs / 15
        with f.world() as p:
            A.rays(p, 0, .2, 18, f.t, '#ff8a6a' if secs < 3 or four else '#5fd0c0', .07)
            A.face_clock(p, 0, .2, 4.2, left, ALERT)
            if four and f.since(i) > 1.7:
                k = eo(f.k(i, 1.7, .3))
                arm_out(p, 12, -6.5, 7.6, -1.4, YOU, 7, k, 1.25)
            if not four:
                for n, q in enumerate(saves):                                                   # the next one always comes
                    k = eo(cl((t - q + .22) / .22))
                    if k > 0:
                        s_ = (1, -1, 1)[n]
                        arm_out(p, s_ * 15, -7 + 2.5 * n, s_ * 7.4, (-3.4, -.6, 1.6)[n], A.LOOKS[(2, 4, 5)[n]][0], (34, 58, 12)[n], k, 1.15)
        sx, sy = f.px(0, -2.3)
        f.s.text('0:00' if four and f.since(i) > 1.7 else f'0:{max(1, 4 - int(f.since(i) * 2.2)) if four else secs:02d}', sx, sy + 20, 92, (.9, .15, .2) if four or secs < 4 else (.1, .16, .16), 1, outline=0, shadow=False)
        f.bloom(.45, 200)
        f.big(N('pen4'), 'THE LAST ONE WINS', 145, 110, WHITE, delay=1.6)
        f.big(N('pen5'), 'ONE MORE HAND', 145, 110, GOLD, delay=.7)
    elif i == N('pen6'):
        k = f.k(i, 0, 2.8)
        f.view(0, 0, mix(52, 15, k), 560)
        f.sky([(-40, '#2f6a4a'), (0, '#3f8a5c'), (40, '#2f6a4a')])
        with f.world() as p:
            for gx in range(-4, 5):
                for gy in range(-2, 3):
                    x, y = gx * 15.5 + (7.7 if gy % 2 else 0), gy * 13.4
                    if abs(x) * f.z > 1100 or abs(y) * f.z > 640:
                        continue
                    ring(p, f, 2.9, 5.8, .8, 16, gx * 7 + gy + 60, x, y)
                    p.disc(x, y, 1.6, BRASS)
                    for n in range(4):
                        an = n * 1.571 - f.t * .6 + gx
                        top_boat(p, x + 4.3 * math.cos(an), y + 4.3 * math.sin(an), math.degrees(an) - 90, (A.LOOKS[(n + gx) % 10][0], A.LOOKS[(n * 3 + gy) % 10][0]), .7)
        f.bloom(.3, 220)
        f.big(i, '166,000 AUCTIONS', 160, 130, WHITE, delay=1.0, back=True)
    elif i == N('pen7'):
        f.view(0, 0, 64, 560)
        f.sky([(-9, '#04282b'), (0, '#0f5650'), (9, '#04282b')])
        with f.world() as p:
            p.box(-30, -20, 30, -4.6, '#062022')
            for s_, h, tone, word in ((-1, 5.0, '#8fb8c8', 'WORTH'), (1, 7.55, ALERT, 'PAID')):
                x = 4.6 * s_
                k = eo(f.k(i, .2 if s_ < 0 else .9, .8))
                p.box(x - 2.5, -4.6, x + 2.5, -4.6 + h * k, p.shade(0, 3, 0, -4.6, [(0, tone), (1, shade(tone, .5))]), edge=CREAM, ew=.14)
                ink(p, word, x, -4.1, 1.2, CREAM)
            for n, q in enumerate((-11.6, 11.6)):                                                # things in boxes
                p.box(q - 2.0, -4.6, q + 2.0, -1.2, '#c9a070', edge='#6a4a24', ew=.1)
                p.box(q - .4, -4.6, q + .4, -1.2, '#e8cfa0')
                p.box(q - 1.4, -1.2, q + 1.4, 1.0, '#a8c8c0' if n else '#d8b0a0', edge=INK, ew=.1)
                p.box(q - .3, -1.2, q + .3, 1.0, ALERT)
            k = f.k(i, 1.8, .3)
            p.line([(2.1, .4), (8.6, .4)], CREAM, .12, k, dash=[.4, .3])
            ink(p, '+51%', 9.0, 1.2, 1.9, GOLD, k, align='l', edge=INK, ew=.05)
        f.bloom(.4, 205)
        f.big(i, 'HALF MORE', 150, 130, WHITE, delay=1.0)
    elif i in (N('pen8'), N('pen9')):
        nine = i == N('pen9')
        f.view(0, *f.track([(N('pen8'), (.6, 70)), (N('pen9'), (.3, 78))], .8), 560)
        f.sky([(-8, '#14381f'), (0, '#3f8a5c'), (8, '#14381f')])
        with f.world() as p:
            A.rays(p, 0, 0, 20, f.t, '#c8ffd0', .07)
            if not nine:
                p.box(-20, -20, 20, -4.2, '#14281c')
                p.box(-7, -4.2, 7, -3.4, WOOD, edge=DARKWOOD, ew=.1)
                money(p, 0, -3.4, 8 + int(32 * f.k(i, .0, .9)), 8, 1.02)
                post(p, 9.3, -4.2, 'FOR SALE', CREAM, INK, 5.6, .78)
            else:
                k = [eo(f.k(i, .3 + .5 * n, .35)) for n in range(3)]
                A.bill(p, -6.2, 0, 1.15, -3 + math.sin(f.t), value='1', a=max(k[0], .01))
                for n in range(2):
                    A.bill(p, 6.4 + .5 * n, .9 - 2.2 * n, 1.15, 3 - 4 * n + math.sin(f.t + n), value='1', a=max(k[1 + n], .01), tone='#f0b8a8')
                p.poly([(1.9, .9), (-.9, .9), (-.9, 1.6), (-2.4, 0), (-.9, -1.6), (-.9, -.9), (1.9, -.9)], GOLD, edge=INK, ew=.1)
                ink(p, 'YOU GET', -6.2, -3.1, 1.2, CREAM)
                ink(p, 'PEOPLE PAID', 6.6, -3.9, 1.2, CREAM)
        f.bloom(.4, 205)
        f.big(N('pen8'), 'PLAIN CASH', 160, 140, GREEN, delay=.8)
        f.big(N('pen9'), '$2 FOR $1', 150, 150, RED, delay=.9)
    else:                                                                                           # two people at the same exit
        f.view(0, 3.0, 62, 560)
        dim_hall(f, .45)
        with f.world() as p:
            water(p, f.t, -40, 40, -1.4, -14, speed=3, amp=.18, streaks=80)
            out = f.k(i, .5, 1.4)
            p.box(-14.5, -.9, -9.2, .1, '#c9854a', edge=DARKWOOD, ew=.1)                          # an exit for the one with three coins
            post(p, -12.8, .1, 'EXIT', '#1f8a74', CREAM, 6.4, .9)
            someone(p, 4, mix(-5.6, -10.6, out), mix(-.2, .1, out) + 1.0 * math.sin(math.pi * out), 5.5, face=-1, step=.6 * math.sin(f.t * 8) * (0 < out < 1))
            A.boat(p, -4.2, -.25 + .1 * math.sin(f.t * 2), 1, f.t, 1, you=False, she=False, s=.62)
            for n in range(3):
                coin(p, -5.3 + .9 * n, 6.2, .42)
            A.boat(p, 7.4, -.25 + .15 * math.sin(f.t * 2.4), 1.5 * math.sin(f.t * 1.8), f.t, 1.5, she=False)
            for n in range(70):                                                                      # and the one with hundreds
                c, row = n % 14, n // 14
                coin(p, 3.0 + .74 * c, 5.3 + .74 * row, .36, cl(f.since(i, .6) * 3 - n * .03))
            for n in range(5):                                                                          # his coins tie him to the boat
                p.disc(9.0 + .1 * n, 4.9 - .55 * n, .28, None, edge='#8a98a0', ew=.12, squash=1.3 if n % 2 else .7)
        f.bloom(.45, 195)
        f.big(i, 'THE LONGER, THE HARDER', 150, 105, WHITE, delay=1.6)


# --- on your own screen -----------------------------------------------------------------------------------------------------------------
def phone(p, x, y, s=1., turn=0., tone='#fffdf6'):
    with p.at(x, y, turn, s):
        p.box(-3.1, -5.9, 3.1, 5.9, '#1c242c', edge='#0a0e12', ew=.14, r=.7)
        p.box(-2.75, -5.35, 2.75, 5.35, tone, r=.35)
        p.box(-.7, 5.45, .7, 5.65, '#3a464e', r=.1)


def game_box(p, x, y, s=1., a=1.):
    """A board game that is about getting rich. Not the real one."""
    with p.at(x, y, 0, s):
        p.box(-3.0, -2.2, 3.0, 2.2, '#3a7ac8', a, edge='#143a6a', ew=.12, r=.12)
        p.poly([(-3, 1.0), (3, 1.9), (3, 2.1), (-3, 2.1)], '#5a9ae0', a)
        ink(p, 'MONEY SMART', 0, .5, 1.15, CREAM, a, fit=5.2)
        for n in range(8):
            an = n * math.pi / 4
            p.disc(1.35 * math.cos(an), -.85 + .75 * math.sin(an), .24, ('#ffd25a', '#8fcf98', ALERT, CREAM)[n % 4], a)
        coin(p, 0, -.85, .42, a)


def s_page(f, i0):
    i = f.i
    if i == N('gift1'):
        f.view(0, 3.6, 78 + 1.5 * f.since(i), 560)
        f.sky([(-6, '#2a2040'), (6, '#5a4a80'), (14, '#2a2040')])
        with f.world() as p:
            p.box(-30, 0, 30, 14, p.shade(0, 12, 0, 0, [(0, '#4a3f78'), (1, '#8a78b0')]))
            p.box(-30, -8, 30, 0, '#3a2a4a')
            p.box(-11.5, 5.4, -6.0, 10.4, '#1a2048', edge=CREAM, ew=.24)                       # a quiet evening
            p.disc(-10.4, 9.3, .6, '#fdf0d8')
            p.line([(9.6, 0), (9.6, 7.2)], DARKWOOD, .18)
            p.poly([(8.3, 7.0), (10.9, 7.0), (10.3, 8.8), (8.9, 8.8)], '#ffe0a0', edge='#a8783a', ew=.06)
            p.lamp(9.6, 6.9, 7, (1, .82, .5), .5)
            p.box(-6.0, .5, 6.0, 2.4, '#3f7f9a', edge='#1a3a4a', ew=.12, r=.5)
            p.box(-5.6, 2.0, 5.6, 5.6, '#4f97b4', edge='#1a3a4a', ew=.12, r=.9)
            for e in (-1, 1):
                p.box(e * 6.0 - .8, .3, e * 6.0 + .8, 3.9, '#3f7f9a', edge='#1a3a4a', ew=.12, r=.6)
            guest(p, -.4, .55, 6.2, top=YOU, sit=True, lean=-4, near=(1.5, 3.7), far=(1.6, 3.5))
            with p.at(1.85, 4.1, -14):
                p.box(-.35, -.7, .35, .7, '#1c242c', r=.1)
                p.box(-.28, -.58, .28, .58, '#bff4ea')
            p.lamp(1.7, 4.2, 2.4, (.6, 1, .9), .6)
            A.say(p, -3.9, 7.6, "I'M NOT LIKE THAT.", f.k(i, .3, .3), .95, tail=(1.6, -1))
            lv = -1.9 + 1.6 * f.k(i, 1.4, 1.6)                                                     # and under the sofa...
            water(p, f.t, -30, 30, lv, -9, speed=1.4, amp=.08, streaks=40, a=.85)
        f.bloom(.5, 190)
    elif i in (N('gift2'), N('gift3')):
        f.view(0, 0, 66 + f.since(N('gift2')), 560)
        f.sky([(-9, '#0f3a5a'), (0, '#3f8ab4'), (9, '#0f3a5a')])
        k2, k3 = f.k(N('gift2'), 0, .5), f.k(N('gift3'), .2, .5)
        with f.world() as p:
            A.rays(p, 0, 0, 20, f.t, '#dff2ff', .06)
            p.box(-12.6, -5.2, 12.6, 4.6, '#fffdf6', edge='#1c3a50', ew=.18, r=.35)
            p.box(-12.6, 3.5, 12.6, 4.6, '#1c5a7a', r=.3)
            for n in range(3):
                p.disc(-11.8 + .75 * n, 4.05, .22, (ALERT, GOLD, '#5fd08a')[n])
            x = mix(0, -6.2, k3)
            game_box(p, x, -.2 + .1 * math.sin(f.t * 2), mix(1.6, 1.0, k3) * (.6 + .4 * eo(k2)))
            if i == N('gift2'):
                q = f.k(i, 1.0, .3)
                with p.at(7.9, 1.3, 8 + 2 * math.sin(f.t * 3)):
                    p.disc(0, 0, 1.75, ALERT, q)
                    ink(p, '14 BIDS', 0, -.45, 1.1, CREAM, q, fit=3)
                with p.at(-8.4, -2.4, -6):
                    p.box(-2.1, -.75, 2.1, .85, GOLD, q, r=.2)
                    ink(p, 'AUCTION', 0, -.4, 1.05, INK, q)
            else:
                for n, (word, sub, tone) in enumerate((('AUCTION', 'DAYS OF BIDDING', '#8a98a0'), ('FIXED PRICE', 'ONE CLICK', '#1f8a74'))):
                    q = eo(f.k(i, .35 + .8 * n, .35))
                    y = .9 - 3.6 * n
                    p.box(.2, y - 1.3, 11.6, y + 1.5, tone, q, r=.3)
                    ink(p, word, .9, y - .1, 1.35, CREAM, q, align='l')
                    ink(p, sub, .9, y - .95, .62, CREAM, q, align='l', font='Fira Sans SemiBold')
                    if n:
                        g = f.k(i, 1.8, .2)
                        p.poly([(9.6, y + .5), (9.6, y - 1.5), (10.1, y - 1.05), (10.5, y - 1.8), (10.9, y - 1.6), (10.5, y - .9), (11.1, y - .85)], '#ffffff', q, edge=INK, ew=.09)
        f.bloom(.3, 225)
        f.big(N('gift2'), 'A GAME ABOUT MONEY', 130, 110, WHITE, delay=.6)
        f.big(N('gift3'), 'RIGHT NEXT TO IT', 130, 115, GREEN, delay=1.2)
    elif i in (N('gift4'), N('gift5')):
        five = i == N('gift5')
        f.view(0, 0, 66, 560)
        f.sky([(-9, '#0f2a44'), (0, '#2a6284'), (9, '#0f2a44')])
        with f.world() as p:
            for n in range(100):
                c, row = n % 20, n // 20
                x, y = -12.1 + 1.27 * c, 3.0 - 1.75 * row
                over = n < 42
                k = cl(f.since(N('gift4'), -.5) * 3.2 - n * .028)
                hot = over * cl(f.since(N('gift4'), .9) * 3 - n * .05)
                tone = mix_hex('#8fb8c8', ALERT, hot)
                off = five and n == 41
                q = eo(f.k(N('gift5'), 1.3, .6)) if off else 0
                if five and n in (5, 17, 26, 33, 41):
                    p.disc(x, y, .84, None, f.k(i, .4 + .1 * (n % 5), .2), edge=GOLD, ew=.13)
                tone = mix_hex(tone if isinstance(tone, str) else '#ff3d4a', '#8fb8c8', q) if off else tone
                p.box(x - .54, y - .6, x + .54, y + .6, tone, k, edge=INK, ew=.06, r=.12)
                if hot > .5 and not (off and q > .5):
                    p.poly([(x - .25, y - .2), (x + .25, y - .2), (x, y + .28)], CREAM, hot)
        f.bloom(.35, 215)
        f.big(N('gift4'), '42% PAID MORE', 165, 145, RED, delay=.9)
        if five:
            a = f.k(i, 1.7, .2)
            f.s.text('42%', 700, 190, 140, WHITE, 1, fit=400)
            f.s.pill(560, 132, 280, 14, mix_hex('#ff3d4a', '#ff3d4a', 0), a, 7)
            f.s.text('41%', 1220, 190, 140, GOLD, a, fit=400)
            f.s.text('CHECKED', 960, 180, 54, WHITE, f.k(i, .5, .2), fit=300)
    elif i == N('gift6'):
        f.view(0, 0, 70 + 1.5 * f.since(i), 560)
        f.sky([(-8, '#3a1230'), (0, '#a83a6a'), (8, '#3a1230')])
        with f.world() as p:
            A.rays(p, 0, 0, 18, f.t, '#ffd0e0', .07)
            for n in range(10):
                c, row = n % 5, n // 5
                x, y = -9.2 + 4.6 * c, 1.6 - 3.9 * row
                hot = n in (1, 3, 5, 9)
                k = eo(f.k(i, .1 + .05 * n, .3))
                lift = .55 * eo(f.k(i, 1.0, .4)) if hot else 0
                with p.at(x, y + lift, 2.5 * math.sin(f.t * 1.5 + n), k + .001):
                    p.box(-1.95, -1.3, 1.95, 1.3, '#2f8fa8' if not hot else '#ffd25a', 1, edge=INK, ew=.08, r=.22)
                    p.box(-.22, -1.3, .22, 1.3, ALERT)
                    p.box(-1.95, .15, 1.95, .5, ALERT)
                    for e in (-1, 1):
                        p.poly(curve([(0, .35), (e * .8, 1.15), (e * 1.1, .55), (e * .6, .2)], 6), '#ff6a7a', edge='#a81f2c', ew=.05)
                    ink(p, '$', 1.3, -1.0, .95, INK)
                if hot:
                    a = f.k(i, 1.2, .3)
                    p.box(x - 1.3, y + 1.45 + lift, x + 1.3, y + 2.35 + lift, ALERT, a, r=.15)
                    ink(p, 'PAID MORE', x, y + 1.62 + lift, .66, CREAM, a, fit=2.4)
        f.bloom(.35, 212)
        f.big(i, '4 IN 10', 130, 125, WHITE, delay=.9)
    else:
        f.view(0, mix(0, .4, f.k(i, 0, 2)), 70 + 2 * f.since(i), 560)
        f.sky([(-9, '#04282b'), (0, '#0f5650'), (9, '#04282b')])
        with f.world() as p:
            A.rays(p, 0, .4, 20, f.t, '#8fffb0', .08)
            p.lamp(0, .6, 8, (.6, 1, .75), .4)
            with p.at(0, .2, -3 + 1.5 * math.sin(f.t)):
                phone(p, 0, 0, .98)
                A.bill(p, 0, 1.5, .92, 0)
                p.box(-2.2, -1.5, 2.2, -.3, ALERT, r=.2)
                ink(p, 'BID NOW', 0, -1.2, .85, CREAM)
                ink(p, '$21.00', 0, -3.5, 1.5, INK)
                u = (f.t * 1.2) % 1
                p.disc(0, -.9, .6 + 1.6 * u, None, 1 - u, edge=CREAM, ew=.1)
            for n in range(6):
                s_ = -1 if n < 3 else 1
                A.disc_paddle(p, s_ * (6.6 + 2.4 * (n % 3)), -1.5 + 2.4 * (n % 3) + .3 * math.sin(f.t * 3 + n), 1.0, 11 + 13 * n, A.LOOKS[n][0])
        f.bloom(.45, 200)
        f.big(i, 'THE TWENTY AGAIN', 130, 110, GOLD, delay=.4)


# --- two stores on the river ------------------------------------------------------------------------------------------------------------------
def store_ship(p, x, y, t, tone, flag, s=1., tilt=0., open_=0., a=1., steam=True, fire=1.):
    """A department store with a paddle wheel. open_ cuts the hull to show what it carries."""
    with p.at(x, y, tilt, s):
        hull = curve([(-10.5, 2.2), (-9.8, -.4), (-7, -1.9), (0, -2.1), (7, -1.9), (10, -.2), (11.8, 2.6), (0, 2.0)], 9)
        for q in (-2.6, 1.6):                                                     # chimneys
            p.box(q - .55, 10.5, q + .55, 14.2, '#2a2430', a, edge='#120e16', ew=.08)
            p.box(q - .75, 13.8, q + .75, 14.4, tone, a)
        p.box(-7.6, 2, 7.6, 10.6, p.shade(0, 10, 0, 2, [(0, '#f4e8cc'), (1, '#d8c49a')]), a, edge='#6a5a3a', ew=.12)
        p.box(-8.0, 10.2, 8.0, 11.0, tone, a, edge=shade(tone, .5), ew=.1)
        for row in range(3):
            for n in range(7):
                q = -6.6 + 2.2 * n
                yy = 4.9 + 1.75 * row
                p.box(q - .62, yy, q + .62, yy + 1.15, '#ffe0a0' if (n * 3 + row * 5 + int(t * 1.3)) % 7 else '#8a9ab0', a, edge='#6a5a3a', ew=.06)
        for n in range(4):                                                          # shop windows
            q = -5.4 + 3.6 * n
            p.box(q - 1.5, 2.3, q + 1.5, 4.2, '#fff0c8', a, edge='#6a5a3a', ew=.08)
            p.poly([(q - 1.7, 4.2), (q + 1.7, 4.2), (q + 1.9, 3.65), (q - 1.9, 3.65)], tone if n % 2 else CREAM, a)
            someone(p, n + 3, q, 2.3, 1.5, a=a)
        p.poly(hull, p.shade(0, 2, 0, -2, [(0, shade(tone, .9)), (1, shade(tone, .4))]), a, edge=INK, ew=.12)
        if open_ > 0:
            p.poly(curve([(-8.6, 1.4), (-8.0, -.5), (-5.5, -1.4), (5.5, -1.4), (8.3, -.4), (9.2, 1.4)], 7), '#180c0e', open_, edge=CREAM, ew=.12)
        p.line([(10.6, 2.4), (10.6, 8.8)], DARKWOOD, .18, a)                            # the number on its flag
        if flag:
            w = 1.1 + .52 * len(flag)
            wave_ = [(10.6 + q, 8.7 + .18 * math.sin(q * 1.6 - t * 5)) for q in np.linspace(0, w, 9)]
            p.poly(wave_ + [(u, v - 2.0) for u, v in wave_[::-1]], CREAM, a, edge=DARKWOOD, ew=.08)
            ink(p, flag, 10.6 + w / 2, 7.15, 1.35, INK, a, fit=w - .4)
        with p.at(-8.9, 1.1, -t * 90):                                                  # the wheel
            for n in range(10):
                an = n * math.pi / 5
                p.line([(0, 0), (2.9 * math.cos(an), 2.9 * math.sin(an))], '#8a4a2c', .2, a)
                p.box(2.2 * math.cos(an) - .3, 2.2 * math.sin(an) - .3, 2.9 * math.cos(an) + .3, 2.9 * math.sin(an) + .3, ALERT, .0)
                p.line([(2.9 * math.cos(an - .16), 2.9 * math.sin(an - .16)), (2.9 * math.cos(an + .16), 2.9 * math.sin(an + .16))], tone, .55, a)
            p.disc(0, 0, 2.3, None, a, edge='#8a4a2c', ew=.18)
            p.disc(0, 0, .5, BRASS, a)


def night_river(f, speed=3., level=0., people=False):
    f.sky([(-14, '#0a1236'), (1, '#4a3a7a'), (9, '#8a4a7a'), (22, '#101640')], .7)
    with f.world() as p:
        p.disc(12, 17, 1.8, '#fdf0d8')
        p.lamp(12, 17, 8, (1, .9, .8), .35)
        r = np.random.default_rng(18)
        for n in range(44):
            x, h = -44 + 2.0 * n, 2 + 5.5 * r.random()
            x = (x - f.t * speed * .25 + 44) % 88 - 44
            p.box(x, -1, x + 1.8, h, '#1a1c48')
            for q in range(int(h)):
                if r.random() < .5:
                    p.box(x + .4, .6 + q, x + .8, .95 + q, '#ffcf8a', .7)


def s_stores(f, i0):
    i = f.i
    bad = 5.5 * math.sin(f.t * 1.1)
    if i <= N('sto5'):
        f.view(*f.track([(N('sto1'), (0, 5.4, 36)), (N('sto2'), (1.0, 4.8, 56)), (N('sto3'), (4.5, 5.6, 50)), (N('sto4'), (-2, 5.4, 36)), (N('sto5'), (3, 5.4, 38))], 1.0), 560)
        night_river(f, 4)
        with f.world() as p:
            t = f.t
            x1 = f.track([(N('sto1'), (9.5,)), (N('sto2'), (0.,)), (N('sto4'), (6.5,)), (N('sto5'), (8.5,))], 1.0)[0]
            x2 = f.track([(N('sto1'), (-13.5,)), (N('sto2'), (-60.,)), (N('sto4'), (-16.5,)), (N('sto5'), (-13.5,))], 1.2)[0] + 1.2 * math.sin(t * 1.3)
            k5 = f.k(N('sto5'), 1.5, .2)
            flags = ('' if i < N('sto3') else '$4.2 BILLION' if i < N('sto4') else ('$5.5', '$5.9', '$6.1')[min(2, int(f.since(N('sto4')) * .9))] + ' BILLION' if f.since(N('sto5')) < 2.2 else 'HIGHER', '' if i < N('sto4') else 'MORE' if f.since(N('sto5')) < 2.6 else 'HIGHER')
            if i == N('sto2'):                                                            # the whole family he wants
                for n in range(5):
                    k = eo(f.k(i, -.1 + .28 * n, .35))
                    xx = -14 + 7.0 * n
                    h = (6.2, 8.0, 9.6, 7.2, 6.6)[n] * k
                    tone = ('#c9574a', '#3f8f86', '#d8a040', '#7a5aa8', '#4a7ab0')[n]
                    p.box(xx - 3.1, .2, xx + 3.1, .2 + h, '#efe2c4', edge='#6a5a3a', ew=.12)
                    p.box(xx - 3.4, .2 + h, xx + 3.4, .9 + h, tone, k, edge=shade(tone, .5), ew=.08)
                    for row in range(int(h / 1.7) - 1):
                        for q in (-2, -.7, .7, 2):
                            p.box(xx + q - .4, 3.2 + 1.55 * row, xx + q + .4, 4.1 + 1.55 * row, '#ffdf9a', k, edge='#6a5a3a', ew=.05)
                    p.poly([(xx - 3.3, 2.5), (xx + 3.3, 2.5), (xx + 3.7, 1.8), (xx - 3.7, 1.8)], tone, k)
                    p.box(xx - 2.6, .2, xx + 2.6, 1.8, '#fff0c8', k)
                p.box(-19, -1.6, 19, .3, WOOD, edge=DARKWOOD, ew=.14)
            else:
                store_ship(p, x2, 1.6 + .2 * math.sin(t * 1.5 + 2), t * 1.2, '#4a7ab0', flags[1], .86, math.sin(t * 1.2 + 1))
            if i == N('sto5'):                                                                 # the line that should have been the end
                xx = mix(26, -26, cl(f.since(i) / 3.9))
                for n in range(12):
                    p.box(xx - .6, -.5 + n * 1.2, xx + .6, .7 + n * 1.2, CREAM if n % 2 else INK)
                p.box(xx - 5.5, 13.6, xx + 5.5, 16.2, ALERT, edge=CREAM, ew=.16, r=.2)
                ink(p, 'DEADLINE', xx, 14.1, 1.8, CREAM)
            if i != N('sto2'):
                store_ship(p, x1, .3 + .2 * math.sin(t * 1.7), t * 1.3, '#c9574a', flags[0], .86, .9 * math.sin(t * 1.3))
            water(p, t, -50, 50, -.6, -18, speed=5, amp=.26, streaks=120, light='#5a9ad0', mid='#1f4a8a', deep='#0a1638')
            if i != N('sto2'):
                for n in range(9):
                    A.splash(p, x1 - 8.5 + .5 * n, -.4, t + .17 * n, 1.7, seed=n)
                    A.splash(p, x2 - 8.5 + .5 * n, -.4, t + .21 * n, 1.7, seed=n + 20)
        if i != N('sto2'):
            for xx in (x1, x2):
                for q in (-2.6, 1.6):
                    f.puffs(xx + q * .86, 13.6, 7, 9, 2.0, 1.5, '#c8b8d8', .22, .35, -7, seed=int(q * 10) + 50)
        f.bloom(.5, 188)
        f.big(N('sto1'), 'TWO COMPANIES', 150, 125, WHITE, delay=.4)
        f.big(N('sto2'), '1988', 150, 140, GOLD, delay=.2)
        f.big(N('sto3'), '$4.2 BILLION', 150, 135, GOLD, delay=.9)
        f.big(N('sto4'), 'A RIVAL', 150, 145, RED, delay=.35)
        f.big(N('sto5'), 'THEY KEPT GOING', 150, 125, RED, delay=2.6)
    else:
        seven = i == N('sto7')
        sink = f.k(N('sto7'), .5, 2.6)
        f.view(*f.track([(N('sto6'), (1.6, 5.3, 48)), (N('sto7'), (0, 2.6, 50))], 1.0), 560)
        night_river(f, 1)
        with f.world() as p:
            y, tilt = .6 - 7.5 * sink, -13 * sink
            store_ship(p, 0, y, f.t * (1 - sink), '#c9574a', '' if seven else '$6.6 BILLION', 1., tilt, 1.)
            with p.at(0, y, tilt):                                                              # barrel after barrel of debt
                for n in range(18):
                    k = eo(cl(f.since(N('sto6'), .5) * 2.2 - n * .09))
                    q = -5.6 + 1.42 * (n % 10 if n < 10 else (n - 10) + .5)
                    yy = -1.15 + (1.1 if n >= 10 else 0) + .3 * (abs(q) > 6)
                    p.box(q - .62, yy, q + .62, yy + 1.02, '#a8202c', k, edge='#4a0c14', ew=.07, r=.2)
                    ink(p, 'DEBT', q, yy + .26, .55, CREAM, k, fit=1.1)
            water(p, f.t, -50, 50, -1.3, -18, speed=2, amp=.24, streaks=110, light='#5a9ad0', mid='#1f4a8a', deep='#0a1638', a=.66)
            if seven:
                for n in range(16):
                    u = (f.t * .7 + n * .063) % 1
                    p.disc(-6 + 12 * ((n * .618) % 1), mix(-7, -1.4, u), .18 + .3 * ((n * .37) % 1), None, sink * (1 - u) + .01, edge=FOAM, ew=.07)
                k = f.k(i, 1.9, .4)
                p.box(-20 + 3, 7.9, -6.5, 10.3, ALERT, k, edge=CREAM, ew=.14, r=.2)
                ink(p, 'JANUARY 1990', -11.75, 8.45, 1.5, CREAM, k, fit=9.4)
        f.bloom(.5, 188)
        f.big(N('sto6'), '97% BORROWED', 150, 130, RED, delay=1.6)
        f.big(N('sto7'), 'BANKRUPT', 150, 150, RED, delay=1.8)


# --- the street ------------------------------------------------------------------------------------------------------------------------------------
def house(p, x, y, s, tone, roof, lit=1., door='#8a3a34', a=1., turn=0.):
    with p.at(x, y, turn, s):
        p.box(-3.4, 0, 3.4, 4.6, p.shade(-3.4, 0, 3.4, 0, [(0, shade(tone, 1.1)), (1, shade(tone, .84))]), a, edge=shade(tone, .45), ew=.1)
        for v in np.arange(.6, 4.6, .6):
            p.line([(-3.3, v), (3.3, v)], shade(tone, .74), .05, .7 * a)
        p.box(1.7, 5.2, 2.6, 8.2, '#a8583c', a, edge='#5a2a1c', ew=.08)
        p.poly([(-4.1, 4.5), (0, 8.0), (4.1, 4.5)], roof, a, edge=shade(roof, .5), ew=.1)
        p.disc(0, 5.8, .62, mix_hex('#3a4a66', '#ffe0a0', lit), a, edge=CREAM, ew=.14)
        for q in (-2.1, 2.1):
            p.box(q - .85, 1.7, q + .85, 3.6, mix_hex('#3a4a66', '#ffe0a0', lit), a, edge=CREAM, ew=.16)
            p.line([(q, 1.7), (q, 3.6)], CREAM, .1, a)
        p.box(-.75, 0, .75, 2.9, door, a, edge=CREAM, ew=.14)
        p.disc(.45, 1.4, .1, BRASS, a)


def for_sale(p, x, y, word='FOR SALE', tone=ALERT, s=1., a=1.):
    with p.at(x, y, 0, s):
        p.line([(0, 0), (0, 4.6)], CREAM, .2, a)
        p.line([(-.2, 4.3), (2.9, 4.3)], CREAM, .2, a)
        p.box(.2, 2.3, 3.0, 4.0, tone, a, edge=CREAM, ew=.1)
        ink(p, word, 1.6, 2.8, .85, CREAM, a, fit=2.5)


STREET = [('#d8e4e0', '#4a5a7a'), ('#f0d8a8', '#8a4a3a'), ('#c8d8a8', '#4a6a5a'), ('#e8b8a0', '#5a4a6a'), ('#b8cce0', '#7a4a3a'), ('#f4ecd8', '#3f6a7a')]


def couple(p, n, x, y, h=5., face=-1, a=1., **k):
    someone(p, n, x - .5, y, h, face=face, a=a, **k)
    someone(p, n + 3, x + .75, y, h * .95, face=face, a=a)


def s_house(f, i0):
    i = f.i
    if i == N('hou1'):
        f.view(mix(-5, 2, f.k(i, 0, 4)), 3.7, 54, 560)
        f.sky([(-8, '#f4c8a0'), (1, '#ffe4b8'), (9, '#9fcfe8'), (20, '#5a9ad0')])
        with f.world() as p:
            p.poly([(-60, -4)] + [(x, 4.4 + 1.5 * math.sin(x * .2)) for x in np.arange(-60, 61, 2.)] + [(60, -4)], '#8fc0a0')
            p.box(-60, -9, 60, .2, '#6aa868')
            for n in range(7):
                x = -31 + 10.4 * n
                tone, roof = STREET[n % 6]
                house(p, x, .2, 1., tone, roof)
                p.box(x + 4.7, .2, x + 5.3, 3.2, '#6a4a34')
                for d, q in ((-.9, 3.6), (.9, 3.9), (0, 4.9)):
                    p.disc(x + 5 + d, q, 1.35, '#4f9a5c')
            for_sale(p, 5.2, .1, s=.95)
            p.box(-60, -2.4, 60, -.8, '#c8c0b4')
            lv = -3.0 + 2.5 * f.k(i, 1.2, 2.2)                                          # it comes down the road
            p.box(-60, -12, 60, -1.9, '#6a6a74')
            water(p, f.t, -60, 60, lv, -12, speed=3.2, amp=.14, streaks=120, a=.93)
            A.drift(p, f.t, -24, 24, lv, -6, 3, 9, seed=5)
        f.bloom(.35, 222)
        f.big(i, 'ONE SUNDAY', 160, 135, WHITE, delay=.1)
    elif i == N('hou2'):
        f.view(*[mix(u, v, f.k(i, 1.2, 1.1)) for u, v in zip((-5.5, 4.6, 84), (1.5, 4.0, 58))], 560)
        f.sky([(-8, '#f4c8a0'), (1, '#ffe4b8'), (9, '#9fcfe8'), (20, '#5a9ad0')])
        with f.world() as p:
            p.box(-60, -9, 60, 0, '#6aa868')
            p.poly([(-15, 7.2), (-7, 13.2), (1, 7.2)], '#8a4a3a', edge='#4a2418', ew=.16)          # the house is open on this side
            p.box(-14, 0, 0, 7.3, '#f4e0b4', edge='#8a6a3a', ew=.3)
            p.box(-13.7, .1, -.3, 7.0, p.shade(0, 7, 0, 0, [(0, '#fff6dc'), (1, '#ffe4a8')]))
            p.lamp(-7, 5.6, 7, (1, .88, .55), .4)
            for x in (-12.9, -10.5, -4.6, -2.2):                                                 # the nice kitchen
                p.box(x - 1.05, 4.5, x + 1.05, 6.6, '#3f8f86', edge='#1a4a44', ew=.08)
                p.disc(x + .7, 4.8, .1, BRASS)
            p.box(-13.6, .1, -.5, 2.6, '#3f8f86', edge='#1a4a44', ew=.1)
            p.box(-13.7, 2.5, -.4, 2.95, '#fffdf4', edge='#b8a888', ew=.07)
            p.box(-8.9, .1, -6.1, 2.5, '#c8d0d4', edge='#4a565c', ew=.1)
            p.box(-8.5, .5, -6.5, 1.8, '#2a343c')
            p.poly([(-8.8, 6.6), (-6.2, 6.6), (-5.9, 4.9), (-9.1, 4.9)], '#c8d0d4', edge='#4a565c', ew=.08)
            for q in (-8.2, -6.8):
                p.disc(q, 3.1, .5, '#4a565c', squash=.4)
            p.box(-3.7, 3.0, -2.9, 3.5, '#e8503a', r=.1)
            for e in (-.3, 0, .3):
                p.line([(-3.3, 3.5), (-3.3 + e, 4.3)], '#4f9a5c', .1)
            guest(p, -4.6, .1, 5.5, top='#2f3a5a', tie=ALERT, coat=True, hair='#5a3018', face=1, near=(-3.0, 4.0))
            for n in range(12):                                                                  # and everybody else
                k = eo(f.k(i, 1.3 + .1 * n, .3))
                if k < .05:
                    continue
                x = 2.2 + 2.25 * (n % 6) + 1.1 * (n // 6)
                couple(p, n, x, -1.0 - 1.5 * (n // 6) + .1 * abs(math.sin(f.t * 3 + n)), 4.9, face=-1, a=k)
        f.bloom(.35, 222)
        f.big(i, '12 OTHER COUPLES', 150, 115, WHITE, delay=1.6)
    elif i == N('hou3'):
        f.view(0, 3.9, 84 + f.since(i), 560)
        f.sky([(-6, '#1a1c3c'), (6, '#3a3a6a'), (14, '#1a1c3c')])
        ring_ = math.sin(f.t * 40) * (math.sin(f.t * 3.2) > -.1)
        with f.world() as p:
            p.box(-30, 0, 30, 14, p.shade(0, 12, 0, 0, [(0, '#3a3f70'), (1, '#6a6a9a')]))
            p.box(-30, -8, 30, 0, '#2a2440')
            p.box(4.6, 5.2, 9.6, 9.6, '#0c1230', edge=CREAM, ew=.24)
            p.disc(8.1, 8.2, .6, '#fdf0d8')
            p.line([(7.1, 5.2), (7.1, 9.6)], CREAM, .14)
            p.line([(0, 14), (0, 8.7)], '#1a1c3c', .09)
            p.poly([(-1.3, 7.9), (1.3, 7.9), (.5, 8.9), (-.5, 8.9)], GOLD, edge='#8a5a14', ew=.08)
            p.lamp(0, 7.4, 7.5, (1, .85, .5), .5)
            A.chair(p, -4.6, 0, 1.)
            A.chair(p, 4.6, 0, 1., -1)
            guest(p, -4.4, .1, 5.9, top=YOU, sit=True, lean=9, near=(-2.3, 3.2), far=(-2.6, 3.1))
            guest(p, 4.4, .1, 5.6, top='#e0a93e', hair='#3a2018', style='long', skin=A.SKIN2, face=-1, sit=True, lean=9, near=(2.4, 3.2), far=(2.7, 3.1))
            p.box(-3.4, 2.45, 3.4, 2.8, '#c9854a', edge=DARKWOOD, ew=.08)
            for q in (-2.8, 2.8):
                p.line([(q, 2.5), (q, 0)], DARKWOOD, .2)
            with p.at(0, 3.05 + .05 * ring_, 3 * ring_):
                p.box(-.95, -.22, .95, .25, '#1c242c', edge='#0a0e12', ew=.06, r=.12)
                p.box(-.8, .12, .8, .24, '#bff4ea')
            p.lamp(0, 3.3, 2.6, (.6, 1, .9), .6)
            for n in range(3):
                u = (f.t * 1.6 + n / 3) % 1
                for e in (-1, 1):
                    p.line([(e * (1.2 + 1.3 * u) * math.cos(q), 3.2 + (1.2 + 1.3 * u) * math.sin(q)) for q in np.linspace(.15, .75, 8)], '#bff4ea', .1, 1 - u)
            A.say(p, .3, 5.9, 'ONE MORE OFFER', f.k(i, 1.1, .3), .95, ALERT, CREAM, tail=(-.2, -1))
        f.bloom(.5, 190)
        f.big(i, 'UNTIL TONIGHT', 150, 125, RED, delay=2.9)
    elif i == N('hou4'):
        f.view(0, 4.6, 58 + 2 * f.since(i), 560)
        f.sky([(-8, '#1a1440'), (4, '#3a2a6a'), (18, '#0c0a24')], .8)
        with f.world() as p:
            p.lamp(0, 10.2, 8, (1, .85, .7), .45)
            A.face_clock(p, 0, 9.9, 2.5, .22 * (1 - .5 * f.k(i, 0, 2)), ALERT)                          # the moon keeps time
            p.box(-40, -12, 40, 0, '#1f2f4a')
            for s_, tone, roof, who in ((-1, '#8a90b0', '#2a2f50', YOU), (1, '#8a90b0', '#2a2f50', SHE)):
                x = 9.4 * s_
                p.box(x - 4.6, 0, x + 4.6, 6.6, tone, edge='#2a2f50', ew=.14)
                p.poly([(x - 5.5, 6.5), (x, 10.8), (x + 5.5, 6.5)], roof, edge='#14183a', ew=.12)
                p.box(x - 2.5, 1.4, x + 2.5, 5.9, '#ffd98a', edge=CREAM, ew=.24)
                p.lamp(x, 3.6, 5.5, (1, .8, .45), .4)
                with p.clip([(x - 2.4, 1.5), (x + 2.4, 1.5), (x + 2.4, 5.8), (x - 2.4, 5.8)]):
                    guest(p, x - s_ * .2, -1.6, 6.6, top=who, hair='#33211c' if s_ < 0 else '#141018', style='short' if s_ < 0 else 'bun', skin=A.SKIN if s_ < 0 else A.SKIN2, face=-s_, near=(x - s_ * 1.3, 3.6), far=(x - s_ * 1.0, 3.3))
            p.line([(-6.6, 4.3), (6.6, 4.3)], ALERT, .09, .55 + .45 * math.sin(f.t * 7), dash=[.6, .4])
            water(p, f.t, -40, 40, -.9, -12, speed=5, amp=.2, streaks=80)
        f.bloom(.55, 185)
    elif i == N('hou5'):
        k = f.k(i, 0, 3.0)
        f.view(0, 0, mix(44, 17, k), 560)
        f.sky([(-40, '#5f9f68'), (0, '#7fb878'), (40, '#5f9f68')])
        with f.world() as p:
            for row in range(-4, 5):
                y = row * 7.6
                p.box(-64, y - 3.9, 64, y - 2.6, '#8a8a94')
                p.line([(-64, y - 3.25), (64, y - 3.25)], CREAM, .1, .8, dash=[1.2, 1])
                for n in range(-9, 10):
                    x = n * 6.4 + (3.2 if row % 2 else 0)
                    if abs(x) * f.z > 1060 or abs(y) * f.z > 640:
                        continue
                    tone, roof = STREET[(n * 5 + row * 3) % 6]
                    house(p, x, y - 2.4, .56, tone, roof, lit=1 if (n * 7 + row) % 3 else .2)
                    sold = cl(f.since(i, .5) * 2.4 - ((n * 13 + row * 29) % 37) / 14)
                    if sold > 0 and (n + row) % 2 == 0:
                        p.box(x + .9, y - 2.3, x + 2.9, y - 1.2, ALERT, sold, edge=CREAM, ew=.07)
                        ink(p, 'SOLD', x + 1.9, y - 2.1, .7, CREAM, sold)
        f.bloom(.25, 228)
        f.big(i, '14 MILLION SALES', 160, 125, WHITE, delay=1.3, back=True)
    elif i == N('hou6'):
        k = eo(f.k(i, 1.5, .8))
        f.view(0, 0, 66 + f.since(i), 560)
        f.sky([(-9, '#14304a'), (0, '#3f7a9a'), (9, '#14304a')])
        with f.world() as p:
            p.box(-30, -20, 30, -4.4, '#0f2236')
            house(p, -5.4, -4.4, 1.08, '#f0d8a8', '#8a4a3a')
            for n in range(13):                                                                          # the price, in thirteen slices
                red = n == 12
                y = -4.3 + .60 * n
                q = k if red else cl(f.since(i, .2) * 3 - n * .1)
                p.box(3.2, y + (1.6 * (1 - k) if red else 0), 8.4, y + .54 + (1.6 * (1 - k) if red else 0), ALERT if red else '#8fcf98', q, edge=INK, ew=.06)
            p.line([(2.5, 2.9), (9.2, 2.9)], CREAM, .12, 1, dash=[.4, .3])
            ink(p, 'REAL VALUE', 9.5, 2.55, .85, CREAM, align='l')
            ink(p, '+8%', 9.5, 3.5, 1.35, ALERT, k, align='l', edge=CREAM, ew=.06)
        f.bloom(.35, 218)
        f.big(i, 'THE WINNERS PAID EXTRA', 150, 105, WHITE, delay=1.0)
    elif i == N('hou7'):
        f.view(0, 1.5, 52, 560)
        f.sky([(-10, '#2a3a5a'), (1, '#8a90b0'), (10, '#5a6a94'), (20, '#2a3a5a')])
        with f.world() as p:
            for n in range(6):
                x = -15.5 + 6.2 * n
                bad = n in (1, 4)
                k = eo(f.k(i, .7 + .4 * (n == 4), 1.5)) if bad else 0
                for q in (-2, 2):
                    p.line([(x + q * .7, 0), (x + q * .7, -8)], '#4a3424', .3, 1 - k * (q > 0))
                tone, roof = STREET[n]
                house(p, x + .6 * k, .1 - 4.6 * k, .70, tone, roof, lit=1 - k, turn=-17 * k)
            p.box(-40, -.25, 40, .1, '#6a4a34', .0)
            water(p, f.t, -40, 40, -2.2, -16, speed=2.4, amp=.2, streaks=90, a=.86)
            k = f.k(i, 1.6, .4)
            for x in (-9.3, 9.3):
                post(p, x + 1.9, -2.4, 'LOAN', ALERT, CREAM, 1.2 + 3.4 * eo(k), .8)
        f.bloom(.35, 215)
        f.big(i, 'SOME WENT UNDER', 160, 125, RED, delay=1.3)
    else:
        f.view(mix(-1.5, 2.5, f.k(i, .8, 2.4)), 3.0, mix(74, 54, f.k(i, .8, 2.2)), 560)
        f.sky([(-16, '#5a7ab0'), (1, '#ffd0a0'), (10, '#e88a8a'), (22, '#5a4a8a')])
        with f.world() as p:
            for k, (x0, top, tone) in enumerate(((18, -6, '#4a5a94'), (24, -2, '#3a4a80'))):
                p.poly([(x0, -60), (x0 + 1, top - 3), (x0 + 5, top), (x0 + 12, top + 2), (x0 + 30, top + 1), (x0 + 30, -60)], tone)
            A.falls(p, f.t, 14.5, -1.4, 40, out=7)
            bob = .15 * math.sin(f.t * 1.8)
            tl = 1.2 * math.sin(f.t * 1.4) - 2.5
            with p.at(1.0, -.5 + bob, tl):                                                                 # the house is on a raft
                p.box(-8.5, -.8, 8.5, .1, '#8a5a34', edge=DARKWOOD, ew=.12)
                for q in np.arange(-8, 9, 1.5):
                    p.disc(q, -.5, .52, '#a8703f', edge=DARKWOOD, ew=.07)
                house(p, -3.4, .1, 1., '#f0d8a8', '#8a4a3a')
                for_sale(p, 4.9, .1, 'SOLD', '#1f8a74', .95)
                hop = .22 * abs(math.sin(f.t * 5))
                guest(p, 2.4, .1 + hop, 4.9, top=YOU, near=(3.5, 5.6 + hop), far=(1.5, 2.6))
                guest(p, 4.2, .1 + .2 * abs(math.cos(f.t * 5)), 4.7, top='#e0a93e', hair='#3a2018', style='long', skin=A.SKIN2, face=-1, near=(3.9, 5.4 + hop), far=(5.0, 2.6))
                p.poly(curve([(3.4, 5.6), (3.4, 6.6), (3.6, 7.3), (3.9, 7.3), (4.1, 6.6), (4.1, 5.6)], 6), '#1f6a3f', edge='#0c2f1c', ew=.07)
                p.box(3.42, 5.9, 4.08, 6.5, GOLD)
                for n in range(16):
                    u = (f.t * 1.1 + n * .0625) % 1
                    an = 1.57 + .9 * math.sin(n * 2.3)
                    p.disc(3.75 + 3.4 * u * math.cos(an), 7.4 + 4.0 * u * math.sin(an) - 3 * u * u, .13 + .07 * (n % 3), '#fff6d0', 1 - u)
            water(p, f.t, -40, 14.5, -1.35, -18, speed=4.6, amp=.2, streaks=110)
        f.rain(60, 2.0, .09, '#ffd25a', 12, -1, -10, 12, .9, seed=5, slant=.1)
        f.bloom(.45, 200)


# --- dry land ----------------------------------------------------------------------------------------------------------------------------------------
def dog(p, x, y, t, s=1.):
    with p.at(x, y, 0, s):
        for n, q in enumerate((-.95, -.7, .65, .9)):
            p.line([(q, .95), (q + .22 * math.sin(t * 9 + n * 1.6), .05)], '#8a5a34' if n % 2 else '#a8703f', .2)
        p.poly(curve([(-1.2, 1.3), (-.8, 1.65), (.8, 1.65), (1.15, 1.4), (.9, .85), (-.9, .85)], 7), '#c08a4e', edge='#6a4424', ew=.05)
        p.line(curve([(-1.1, 1.45), (-1.6, 1.9 + .2 * math.sin(t * 14)), (-1.75, 2.3)], 6, False), '#c08a4e', .17)
        p.poly(curve([(.8, 1.7), (1.0, 2.35), (1.5, 2.4), (2.05, 1.95), (1.95, 1.7), (1.3, 1.5)], 6), '#c08a4e', edge='#6a4424', ew=.05)
        p.poly(curve([(1.0, 2.3), (.75, 1.8), (1.0, 1.65), (1.2, 2.2)], 5), '#8a5a34')
        p.disc(2.0, 1.95, .1, INK)
        p.disc(1.5, 2.1, .07, INK)


def note(p, x, y, s, turn, number, a=1., reason=0.):
    with p.at(x, y, turn, s):
        A.card(p, 0, 0, 7.4, 5.6, '#fffdf2', '#c9b68e', a=a)
        ink(p, 'MY NUMBER', 0, 1.35, .95, '#8a8470', a)
        ink(p, number, 0, -.85, 1.9, ALERT, a)
        if reason > 0:
            ink(p, 'BECAUSE A 20 IS WORTH 20', 0, -2.15, .72, INK, reason, fit=6.6)


def s_out(f, i0):
    i = f.i
    if i == N('out1'):
        f.view(mix(8, 6, f.k(i, 0, 2)), 2.6, 52, 560)
        f.sky([(-40, '#0a1a3a'), (-6, '#1d4478'), (14, '#122a5c'), (34, '#060f2a')], .8)
        gorge(f, 12)
        night_hall(f, people=False)
        with f.world() as p:
            A.falls(p, f.t, 11.9, -.35, 62, out=10)
            water(p, f.t, -66, 11.9, lambda x: -.05 * max(0, x - 2), -15, speed=6, amp=.26, streaks=90)
            A.boat(p, 1.5 + .7 * math.sin(f.t * 1.3), .9 + .25 * math.sin(f.t * 2.4), -3 + 2 * math.sin(f.t * 1.9), f.t, 1.4)
            for n, (x, y) in enumerate(((-8.6, 6.6), (4.4, 8.4), (16.5, 5.0))):                          # every sign points somewhere else
                k = eo(f.k(i, .4 + .3 * n, .3))
                with p.at(x, y, (-8, 6, 14)[n] + 3 * math.sin(f.t * 3 + n)):
                    d = (1, -1, 1)[n]
                    p.poly([(-d * 2.4, -.9), (d * 1.6, -.9), (d * 2.8, 0), (d * 1.6, .9), (-d * 2.4, .9)], '#1f8a74', k, edge=CREAM, ew=.12)
                    ink(p, 'EXIT?', -d * .2, -.45, 1.15, CREAM, k)
        f.bloom(.5, 185)
    elif i == N('out2'):
        f.view(0, 1.6, 50, 560)
        f.sky([(-30, '#0a1a3a'), (-4, '#2a5a8a'), (14, '#16305c'), (30, '#060f2a')], .6)
        lv = lambda x: -.02 * (x + 20) - .055 * max(0, x + 4) ** 1.35
        with f.world() as p:
            A.falls(p, f.t, 16.5, lv(16.5), 30, out=5)
            water(p, f.t, -40, 16.5, lv, -30, speed=8, amp=.34, streaks=130, foam=2.2)
            for n, (x, word) in enumerate(((-11.0, 'I CAN STOP.'), (.4, 'ANYTIME.'), (11.0, 'JUST ONE MORE.'))):
                y = lv(x) + .75 + .2 * math.sin(f.t * 2.6 + n)
                slope = math.degrees(math.atan2(lv(x + 2) - lv(x - 2), 4))
                A.boat(p, x + .3 * math.sin(f.t * 2 + n), y, slope + 2 * math.sin(f.t * 2.3 + n), f.t + n * .4, 1.5, s=.66, looks=None if n == 1 else (n * 2 + 1, n + 5), number=(7, 12) if n == 1 else (31 + n, 44 + n))
                A.say(p, x + .6, y + 5.5, word, f.k(i, .5 + .7 * n, .25), 1.05, tail=(.1, -1))
                for q in range(4):
                    A.splash(p, x + 4 - 1.8 * q, lv(x + 4 - 1.8 * q) + .2, f.t * 1.2 + .2 * q, 1.1, seed=q + 9 * n)
        f.shake(3)
        f.bloom(.5, 188)
        f.big(i, 'TOO LATE HERE', 150, 125, RED, delay=.3)
    elif i == N('out3'):
        landscape(f, f.k(i, .1, 1.9), True)
        f.big(i, 'UP HERE', 150, 145, GREEN, delay=1.5)
    elif i in (N('out4'), N('out7')):
        seven = i == N('out7')
        f.view(*f.track([(N('out4'), (.2, 3.5, 90)), (N('out7'), (1.8, 3.6, 62))], .01), 560)
        f.cx += .12 * f.since(i)
        meadow(f)
        with f.world() as p:
            p.poly([(-40, -12), (-40, 1.1), (-8, .9), (4.2, .7), (5.4, -.6), (7, -1.3), (40, -1.5), (40, -12)], p.shade(0, 1, 0, -6, [(0, '#8fc070'), (.12, '#c9a870'), (1, '#6a5232')]))
            grass(p, -28, 4.0, .8, 4)
            water(p, f.t, 4.7, 40, -.35, -1.5, speed=1.3, amp=.06, streaks=30, a=.62, light='#9fead8', mid='#5fcfc0', deep='#4fb8a8', foam=.25)
            if not seven:
                p.box(2.7, -1, 3.2, 6.0, WOOD, edge=DARKWOOD, ew=.08)                                       # a post on dry land
                n_ = '$' + '19'[:int(2.99 * f.k(i, 1.2, .9))]
                note(p, 2.95, 4.7, .62, 1, n_)
                p.disc(2.95, 6.2, .14, ALERT)
                hx = .85 + .9 * f.k(i, 1.2, .9) + .1 * math.sin(f.t * 22)
                guest(p, -1.4, .78, 6.1, top=YOU, near=(hx, 4.15), far=(-2.0, 3.4), lean=5)
                p.line([(hx - .2, 4.5), (hx + .75, 4.05)], GOLD, .16)
                A.boat(p, 12.6, .35 + .06 * math.sin(f.t * 2), .8 * math.sin(f.t), f.t, you=False, she=False, s=.8)
            else:
                x = .8 - .95 * f.since(i)                                                                # somebody else bids, you take the dog out
                A.boat(p, 11.2, .55 + .06 * math.sin(f.t * 2), .8 * math.sin(f.t), f.t, you=False, she=False)
                someone(p, 6, 10.3, .2, 5.9, sit=True, dress=False, face=-1, near=(8.5, 4.2), far=(8.8, 2.6))
                note(p, 8.1, 4.7, .30, 6, '$19')
                A.boat(p, 11.2, .55 + .06 * math.sin(f.t * 2), .8 * math.sin(f.t), f.t, you=False, she=False, a=.0001)
                p.poly(curve([(3.9, .8), (5.1, 1.8), (6.4, 1.65), (16.2, 1.6), (18.4, 2.4), (16.6, .2), (12, -.3), (7, -.2)], 6), WOOD, .0)
                guest(p, x, .82, 6.0, top=YOU, face=-1, step=.55 * math.sin(f.t * 5.2), near=(x - 1.5, 3.3), far=(x + .6, 3.2))
                p.line([(x - 1.6, 3.3), (x - 3.4, 2.4)], ALERT, .08)
                p.c.save()
                p.c.translate(x - 4.9, 0)
                p.c.scale(-1, 1)
                dog(p, 0, .8, f.t, 1.0)
                p.c.restore()
                for n in range(3):
                    u = (f.t * .5 + n / 3) % 1
                    ink(p, '~', x - 1.0 - .8 * u, 7.3 + 1.3 * u, 1.3, INK, .8 * math.sin(math.pi * u), turn=20 * math.sin(n + f.t))
        f.bloom(.3, 226)
        f.big(N('out4'), '1. WRITE IT DOWN', 150, 120, WHITE, delay=.1)
        f.big(N('out7'), '3. LET SOMEBODY ELSE BID', 150, 105, WHITE, delay=.1)
    elif i == N('out5'):
        f.view(0, 0, 100 + 3 * f.since(i), 540)
        f.sky([(-6, '#c9a870'), (0, '#e8cc98'), (6, '#c9a870')])
        with f.world() as p:
            for n in range(9):
                p.line([(-12, -5 + 1.25 * n), (12, -5 + 1.25 * n + .2 * math.sin(n))], '#b8945c', .06)
            k = f.k(i, 1.1, 1.0)
            note(p, 0, .1, 1.42, -2, '$19', 1, k)
            x = mix(mix(5.4, -4.2, f.k(i, .65, .4)), 4.6, k)
            p.line([(x, -2.3), (x + 2.4, .6)], GOLD, .46)
            p.line([(x, -2.3), (x + .22, -2.02)], INK, .3)
            p.disc(x + 2.9, .5, .75, A.SKIN, edge=shade(A.SKIN, .6), ew=.07)
            p.line([(x + 3.3, .2), (x + 8, -3.4)], YOU, 1.5)
        f.bloom(.25, 230)
    elif i == N('out6'):
        f.view(mix(-3.5, 3.0, f.k(i, 1.2, 1.1)), 4.6, 58, 560)
        meadow(f)
        with f.world() as p:
            p.box(-60, -12, 60, 0, '#c9b68e', edge='#8a7a56', ew=.1)
            for x0, tone, word in ((-8.2, ALERT, 'AUCTION'), (8.2, '#1f8a74', 'STORE')):
                p.box(x0 - 5.0, 0, x0 + 5.0, 2.7, '#a8683a', edge=DARKWOOD, ew=.12)
                p.box(x0 - 5.3, 2.5, x0 + 5.3, 2.95, '#c9854a', edge=DARKWOOD, ew=.08)
                for q in (-4.9, 4.9):
                    p.box(x0 + q - .15, 2.9, x0 + q + .15, 7.6, WOOD)
                for n in range(8):
                    q = x0 - 5.5 + 1.375 * n
                    p.poly([(q, 8.9), (q + 1.375, 8.9), (q + 1.375 + .1, 7.3), (q + .69, 6.95), (q - .1, 7.3)], tone if n % 2 else CREAM, edge=shade(tone, .6), ew=.05)
                p.box(x0 - 2.5, 8.9, x0 + 2.5, 10.4, tone, edge=CREAM, ew=.1, r=.15)
                ink(p, word, x0, 9.2, 1.05, CREAM)
                camera(p, x0 - .4, 3.95, .95, 0)
            for n in range(4):                                                                          # here they fight for it
                x = -14.6 + 2.1 * n if n < 2 else -5.0 + 2.1 * (n - 2)
                top, skin, hair, style = A.LOOKS[n * 2]
                A.held(p, x, -1.6, 5.4, 22 + 17 * n, top, .7 + .3 * math.sin(f.t * 5 + n * 2), face=1 if n < 2 else -1, skin=skin, hair=hair, style=style, r=.75)
            k = eo(f.k(i, 1.9, .35))                                                                       # and here it has a price
            with p.at(10.9, 4.3, -6 + 3 * math.sin(f.t * 2), .5 + .5 * k):
                p.poly([(-1.7, 0), (-1.1, .85), (1.9, .85), (1.9, -.85), (-1.1, -.85)], GOLD, k, edge=DARKWOOD, ew=.09)
                p.disc(-1.2, 0, .14, DARKWOOD, k)
                ink(p, 'PRICE', .4, -.38, .95, INK, k)
            x = mix(-1.6, 3.4, f.k(i, 1.0, 1.2))
            guest(p, x, -1.9, 5.9, top=YOU, step=.5 * math.sin(f.t * 7) * (0 < f.k(i, 1.0, 1.2) < 1), near=(x + 1.5, 3.0), face=1)
        f.bloom(.3, 226)
        f.big(i, '2. LOOK NEXT DOOR', 130, 110, WHITE, delay=.1)
    elif i == N('out8'):
        f.view(0, 3.4, 62 + 2 * f.since(i), 560)
        dim_hall(f, .5)
        with f.world() as p:
            p.lamp(0, 7.4, 7, (1, .4, .35), .4)
            A.face_clock(p, 0, 7.1, 2.5, max(.02, .3 - .1 * f.since(i)), ALERT)
            water(p, f.t, -40, 40, -1.4, -14, speed=6, amp=.3, streaks=90)
            A.boat(p, 0, -.2 + .2 * math.sin(f.t * 3), 2 * math.sin(f.t * 2.3), f.t, 1.5, stroke=False, you=False, she=False)
            for s_, tone, n, hair, style, skin in ((-1, SHE, 12, '#141018', 'bun', A.SKIN2), (1, YOU, 7, '#33211c', 'short', A.SKIN)):
                A.held(p, 4.3 * s_, -.5 + .2 * math.sin(f.t * 3), 6.0, n, tone, .85 + .15 * math.sin(f.t * 6 + s_), face=-s_, hair=hair, style=style, skin=skin, sit=True)
            A.boat(p, 0, -.2 + .2 * math.sin(f.t * 3), 2 * math.sin(f.t * 2.3), f.t, 1.5, you=False, she=False)
            for n in range(5):
                A.splash(p, 7 - 2.6 * n, -1.2, f.t + .2 * n, 1.1, seed=n)
        f.bloom(.5, 188)
    elif i == N('out9'):
        gone = f.k(i, 1.0, .9)
        f.view(mix(0, 1.4, gone), 3.9, mix(64, 78, f.k(i, .8, 2)), 560)
        dim_hall(f, mix(.5, .15, gone))
        with f.world() as p:
            water(p, f.t, -40, 40, -1.4, -14, speed=mix(6, .8, gone), amp=mix(.25, .06, gone), streaks=70)
            y = -.2 + .1 * math.sin(f.t * 2)
            guest(p, -3.4, y - .35, 5.9, top=SHE, hair='#141018', style='bun', skin=A.SKIN2, sit=True, near=(-2.0, y + 2.6), a=1 - gone)
            guest(p, 1.4, y - .35, 5.9, top=YOU, sit=True, near=(3.0, y + 2.4), far=(2.9, y + 2.2), lean=5)
            A.boat(p, 0, y, 0, f.t, you=False, she=False)
            p.lamp(5.4, y + 3.4, 4, (.7, 1, .75), .4)
            A.bill(p, 5.5, y + 2.7, .72, 6 + 2 * math.sin(f.t * 2))
            A.say(p, 2.0, 7.3, 'DO I WANT IT?', f.k(i, 1.9, .3), 1.0, tail=(-.2, -1))
        f.bloom(.45, 195)
        f.big(i, 'TAKE THE RIVAL AWAY', 130, 100, GOLD, delay=.9)
    else:
        f.view(0, 0, 74, 540)
        f.sky([(-8, '#2a0f14'), (0, '#8a2a2a'), (8, '#2a0f14')])
        t = f.since(i)
        hit = abs(math.sin(t * 3.2)) ** .6
        with f.world() as p:
            A.rays(p, 0, .6, 18, f.t, '#ffb08a', .10)
            for s_, tone, n in ((-1, SHE, 12), (1, YOU, 7)):                                               # two paddles used as swords
                with p.at(s_ * 7.0, -5.8, s_ * mix(22, 36, hit)):
                    p.line([(0, -2), (0, 7.8)], DARKWOOD, .62)
                    p.line([(0, -2), (0, 7.8)], '#c98a4e', .42)
                    p.line([(0, -4), (0, 1.0)], shade(tone, .6), 1.9)
                    p.disc(0, 1.6, .85, A.SKIN if s_ > 0 else A.SKIN2, edge=shade(A.SKIN2, .6), ew=.08)
                    with p.at(0, 9.1, -s_ * mix(22, 36, hit)):
                        A.disc_paddle(p, 0, 0, 1.75, n, tone)
            if hit > .9:
                for n in range(14):
                    an = n * .449 + f.t
                    p.line([(1.2 * math.cos(an), 1.6 + 1.2 * math.sin(an)), (2.9 * math.cos(an), 1.6 + 2.9 * math.sin(an))], '#fff0c0', .14, .95)
        f.shake(7 * (hit > .9))
        f.bloom(.5, 190)
        f.s.text('NOT BUYING', 380, 200, 120, WHITE, f.k(i, 1.0, .2), fit=560)
        f.s.text('FIGHTING', 1540, 200, 140, RED, f.k(i, 2.1, .2), fit=560)


def landscape(f, k, back=False):
    """The same course as in the beginning, this time by day and uphill."""
    bed = lambda x: 10 * (1 - ss((x + 70) / 60)) + 2.0 * (1 - ss((x + 20) / 60)) - 9 * ss((x - 20) / 26) - 3 * ss((x - 46) / 12)
    x = mix(44, -57, k)
    f.view(x, bed(x) + 3.0, mix(22, 42, k), 560)
    f.sky([(-20, '#8fd0c0'), (6, '#ffe9c0'), (20, '#8fc8e8'), (44, '#3f8ac8')])
    with f.world() as p:
        p.disc(-46, 25, 2.4, '#fff4cc')
        p.lamp(-46, 25, 11, (1, .95, .7), .4)
        for row, (tone, amp, base) in enumerate((('#8fb8c8', 6, 10), ('#6aa8a0', 5, 6))):
            p.poly([(-120, -40)] + [(q, base + amp * math.sin(q * .05 + row * 2) + 1.6 * math.sin(q * .17 + row) - .07 * (q + 50)) for q in np.arange(-120, 121, 3.)] + [(120, -40)], tone)
        ground = [(q, bed(q) - 1.1) for q in np.linspace(-90, 58, 90)]
        for n in range(36):
            q = -88 + n * 4.0
            h = 2.4 + 1.6 * math.sin(n * 2.7) ** 2
            p.poly([(q - .9, bed(q) - .6), (q, bed(q) + h), (q + .9, bed(q) - .6)], ('#2f8a5f', '#3f9f68', '#267a50')[n % 3])
        water(p, f.t, -90, 58, bed, -60, speed=5, amp=.14, streaks=170, foam=.8, n=160, light='#6fe0c8')
        p.poly(ground + [(59, -60), (-90, -60)], p.shade(0, 12, 0, -30, [(0, '#b8a068'), (.3, '#8a6c44'), (1, '#4a3826')]))
        for d in range(1, 9):
            p.line([(q, v - 2.4 * d - .5 * math.sin(q * .21 + d * 2) - .08 * d * math.sin(q * .9 + d)) for q, v in ground], ('#c9b070', '#7a5c38', '#a88450')[d % 3], .2 + .1 * (d % 3), .5)
        A.falls(p, f.t, 58, bed(58), 50, out=9)
        for q, word in ((-61.5, '$1'), (-16, '$9'), (10, '$18')):
            post(p, q, bed(q) - 1, word, CREAM, INK, 6.0, 1.0)
        q = -54
        p.box(q - 4.4, bed(q) - .2, q + 3.0, bed(q) + .35, '#c9854a', edge=DARKWOOD, ew=.08)                 # a landing stage at the very start
        guest(p, q - 1.6, bed(q) + .35, 5.2, top=YOU, face=1, near=(q - .2, bed(q) + 5.7 + .3 * math.sin(f.t * 5)))
        for e in (-1.3, -.5):                                                                                 # dry shoes
            p.box(q + 1.6 + e, bed(q) + .35, q + 2.1 + e, bed(q) + .7, ALERT, r=.1)
    f.bloom(.35, 222)


# --- the same boat at home ------------------------------------------------------------------------------------------------------------------------------------
LOVE = '#e0a93e'


def partner(p, x, y, h, **k):
    guest(p, x, y, h, **{**dict(top=LOVE, hair='#3a2018', style='long', skin=A.SKIN2, face=-1), **k})


def dishes(p, x, y, s=1., a=1., t=0., apart=0.):
    """Plates, a pan and a cup that nobody wants to wash. apart lets them float away."""
    r = np.random.default_rng(5)
    for n in range(7):
        u, v, e = r.random(3)
        dx, dy = (u - .5) * (.5 + 13 * apart) + .2 * math.sin(t + n) * apart, .30 * n * (1 - apart) + .10 * math.sin(t * 1.6 + n) * apart
        with p.at(x + dx * s, y + dy * s, (e - .5) * (12 + 50 * apart), s):
            p.disc(0, 0, 1.25 - .06 * n, CREAM if n % 2 else '#bfe0e6', a, edge='#6a7f84', ew=.07, squash=.17)
            p.disc(0, .03, .8 - .05 * n, '#e4d8bc' if n % 2 else '#9cc8d0', a, squash=.15)
    with p.at(x + s * (.1 + 4.6 * apart), y + 2.25 * s * (1 - apart) + .1 * math.sin(t * 1.3) * apart, 8 * math.sin(t) * apart, s):
        p.box(-.42, 0, .42, .85, ALERT, a, edge='#8a1f2c', ew=.06, r=.1)
        p.disc(.55, .45, .25, None, a, edge=ALERT, ew=.12)


def kitchen_wall(f, warm=1.):
    f.sky([(-8, '#0c2a2c'), (1, '#3f7f7a'), (12, '#7ab0a0')])
    with f.world() as p:
        p.box(-30, 0, 30, 15, p.shade(0, 13, 0, 0, [(0, mix_hex('#2a4a5a', '#9cc8b4', warm)), (1, mix_hex('#4a6a74', '#dcecd0', warm))]))
        for x in np.arange(-30, 30, 1.5):                                                            # tiles
            for y in np.arange(3.1, 5.4, .75):
                p.box(x + (.75 if int(y * 4) % 2 else 0), y, x + 1.42 + (.75 if int(y * 4) % 2 else 0), y + .68, mix_hex('#5a7a84', '#f4f8ec', warm), .55)
        p.box(-3.1, 5.9, 3.1, 10.4, '#0c1838', edge=CREAM, ew=.26)
        p.disc(1.7, 9.2, .5, '#fdf0d8')
        for x in (-3.1, 0, 3.1):
            p.line([(x, 5.9), (x, 10.4)], CREAM, .16)
        for x in (-10.8, -7.6, 7.6, 10.8):
            p.box(x - 1.45, 6.4, x + 1.45, 10.2, mix_hex('#2f4a5a', '#3f8f86', warm), edge='#1a4a44', ew=.1)
            p.disc(x + (1.0 if x < 0 else -1.0), 6.9, .12, BRASS)


def s_kitchen(f, i0):
    i = f.i
    done = f.k(N('kit5'), 1.5, .8)
    f.view(*f.track([(N('kit1'), (0, 4.5, 66)), (N('kit2'), (0, 4.4, 86)), (N('kit3'), (0, 4.5, 74)), (N('kit4'), (0, 3.7, 76)), (N('kit5'), (0, 3.9, 84))], .9), 560)
    f.cx += .25 * math.sin(f.t * .5)
    kitchen_wall(f, mix(.75, .18, f.k(N('kit3'), 0, 1.2)) + .75 * done)
    t = f.t
    level = f.track([(N('kit1'), (.15,)), (N('kit2'), (.9,)), (N('kit3'), (1.7,)), (N('kit4'), (.4,)), (N('kit5'), (.2,))], 1.4)[0] - .7 * done
    with f.world() as p:
        p.lamp(0, 10.8, 9, (1, .85, .5), .30 + .25 * done)
        if i < N('kit4'):
            p.box(-30, 0, 30, 2.9, '#3f8f86', edge='#1a4a44', ew=.1)                                     # the counter and the sink
            for x in np.arange(-28.5, 29, 3.):
                p.box(x - 1.3, .3, x + 1.3, 2.5, None, edge='#1a4a44', ew=.09)
            p.box(-30, 2.8, 30, 3.2, '#fffdf4', edge='#b8a888', ew=.07)
            p.box(-2.4, 2.5, 2.4, 3.1, '#8a98a0', edge='#4a565c', ew=.08)
            p.line(curve([(1.6, 3.2), (1.6, 5.2), (.9, 5.6), (.5, 5.0)], 7, False), '#8a98a0', .22)
            k3 = f.k(N('kit3'), .3, 1.5)
            if i < N('kit3'):
                p.lamp(0, 4, 4, (1, .5, .35), .35)
                dishes(p, 0, 3.3, .92, 1, t)
            talk = math.sin(t * 7) * (i >= N('kit2'))
            guest(p, -5.0, 0, 6.0, top=YOU, lean=4 * (i >= N('kit2')), near=(-3.3, 4.2 + .5 * talk), far=(-5.9, 3.0))
            partner(p, 5.0, 0, 5.8, lean=4 * (i >= N('kit2')), near=(3.3, 4.2 - .5 * talk), far=(5.9, 3.0))
            if i == N('kit3'):
                dishes(p, 0, mix(3.3, level + .22, min(1, k3 * 2)), .95, 1, t, k3)
        else:                                                                                            # the kitchen table has become the boat
            y = level + 1.15 + .15 * math.sin(t * 2.2) * (1 - done)
            still = 1 - done
            for s_, who in ((-1, guest), (1, partner)):
                sx = 3.7 * s_
                ph = t * 5 * still + (0 if s_ < 0 else math.pi)
                hand = (sx - s_ * mix(.9, 1.5, done) + .5 * math.cos(ph) * still, y + mix(2.6, 1.7, done))
                kw = dict(top=YOU, face=1) if s_ < 0 else {}
                who(p, sx, y - .35, 5.9, sit=True, lean=7 * still, near=hand, far=(sx - s_ * .8, y + mix(3.1, 1.6, done)), **kw)
            p.poly(curve([(-7.6, y + 1.7), (-7.0, y + .2), (-5, y - .9), (5, y - .9), (7.0, y + .2), (7.6, y + 1.7), (0, y + 1.05)], 9), p.shade(0, y + 1.7, 0, y - 1, [(0, '#dca868'), (1, '#8a5228')]), edge=DARKWOOD, ew=.11)
            for x in (-3.6, 3.6):                                                                          # it still has the drawers of a table
                p.box(x - 1.6, y - .45, x + 1.6, y + .65, '#c98a4e', edge=DARKWOOD, ew=.08)
                p.disc(x, y + .1, .16, BRASS)
            for s_, tone in ((-1, YOU), (1, LOVE)):                                                         # wooden spoons for paddles
                sx = 3.7 * s_
                ph = t * 5 * still + (0 if s_ < 0 else math.pi)
                if s_ < 0:
                    a = (mix(sx + .9 + .5 * math.cos(ph) * still, -3.6, done), mix(y + 2.9, y + 1.45, done))
                    b = (mix(sx + 1.9 + 1.5 * math.cos(ph), .6, done), mix(y - 1.7 + .6 * math.sin(ph), y + 1.35, done))
                else:
                    a = (sx - .9 + .5 * math.cos(ph) * still, y + 2.9)
                    b = (sx - 1.9 + 1.5 * math.cos(ph) * still, y - 1.7 + .6 * math.sin(ph) * still)
                p.line([a, b], DARKWOOD, .36)
                p.line([a, b], '#e0b070', .22)
                an = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
                with p.at(b[0], b[1], an):
                    p.disc(0, 0, 1.0, '#e0b070', edge=DARKWOOD, ew=.09, squash=.66)
                    p.disc(.1, 0, .66, '#c08a4a', squash=.6)
                p.disc(*a, .22, A.SKIN if s_ < 0 else A.SKIN2, edge='#6a4430', ew=.04)
        water(p, t, -30, 30, level, -12, speed=mix(2.6, .7, done), amp=mix(.14, .05, done), streaks=80, a=.84)
        if i in (N('kit2'), N('kit3')):                                                                     # every sentence costs a coin
            for n in range(5):
                u = (f.since(N('kit2'), .5 + .55 * n) * .8) % 2.2
                s_ = -1 if n % 2 else 1
                if f.since(N('kit2'), .5 + .55 * n) > 0 and u < 1:
                    coin(p, s_ * (-3.4 + 1.2 * u), 6.0 + 1.6 * math.sin(math.pi * min(1, u * 1.1)) - (6.0 - level) * u ** 2.2, .36)
        if i == N('kit2'):
            for n, (word, s_) in enumerate((('YOU SAID TONIGHT.', -1), ('I SAID LATER.', 1), ('LATER WHEN?', -1))):
                q = f.k(i, .5 + .95 * n, .2) * (1 - f.k(i, 1.5 + .95 * n, .2))
                A.say(p, 4.2 * s_, 7.9, word, q, .78, tail=(.3 * s_, -1))
        if i == N('kit5'):
            A.say(p, -2.2, 7.9, "I DON'T NEED TO WIN THIS.", f.k(i, 2.0, .3), .86, '#d8ffe4', tail=(-.5, -1))
    f.bloom(.4, 205)
    f.big(N('kit1'), 'YOUR KITCHEN', 160, 130, WHITE, delay=.7)
    f.big(N('kit3'), 'WHAT DISHES?', 160, 130, WHITE, delay=1.3)
    f.big(N('kit4'), 'WHO STOPS FIRST?', 160, 125, RED, delay=1.0)


# --- back to the twenty -----------------------------------------------------------------------------------------------------------------------------------
def letter_page(f, i, who, tone, lines, big_, bg):
    f.view(0, 0, 84 + 2.5 * f.since(i), 540)
    f.sky([(-8, bg[0]), (0, bg[1]), (8, bg[0])])
    with f.world() as p:
        for n in range(8):
            p.line([(-14, -5 + 1.5 * n), (14, -5 + 1.5 * n)], shade(bg[1], .88), .07)
        with p.at(0, -.1, -2 if tone == YOU else 2):
            A.card(p, 0, 0, 14.2, 7.8, '#fffdf2', '#c9b68e')
            p.disc(-5.6, 2.5, .85, tone)
            p.disc(-5.6, 2.5, .62, CREAM)
            ink(p, '7' if tone == YOU else '12', -5.6, 2.08, .9, INK)
            ink(p, who, -4.3, 2.1, 1.05, tone, align='l')
            for n, line_ in enumerate(lines):
                k = f.k(i, .7 + .75 * n, .5)
                with p.clip([(-7, -4), (-7 + 14 * k, -4), (-7 + 14 * k, 4), (-7, 4)]):
                    ink(p, line_, -6.2, .55 - 1.45 * n, 1.15, INK, align='l', fit=12.6)
        p.line([(6.6, -3.4), (9.4, .6)], tone, .4)
        p.line([(6.45, -3.6), (6.7, -3.25)], INK, .25)
    f.bloom(.25, 230)
    f.big(i, big_, 118, 92, tone if tone == YOU else '#8fa8ff', delay=.1)


def s_end(f, i0):
    i = f.i
    if i == N('end1'):
        f.view(mix(-1.5, 1.2, f.k(i, 0, 4)), 3.9, 70, 560)
        f.sky([(-8, '#071f22'), (0, '#c9b68e'), (12, '#efe2c4')])
        with f.world() as p:
            p.box(-40, 0, 40, 16, p.shade(0, 14, 0, 0, [(0, '#d8c59c'), (1, '#f8ecd0')]))
            for x in range(-38, 40, 4):
                p.line([(x, 0), (x, 3)], '#c4ad7c', .08)
            p.box(-40, 2.9, 40, 3.2, '#b8985a')
            board(p, 0, 7.6, 15, 4.6)
            ink(p, 'AFTERWARD', 0, 6.8, 2.2, CREAM, fit=13)
            p.poly([(-16, 16), (-9, 16), (6, 0), (-6, 0)], '#fff6d8', .25)                                    # morning light
            p.box(-40, -.9, 40, 0, '#a86a38', edge=DARKWOOD, ew=.08)
            p.box(-40, -20, 40, -.9, '#3c2a20')
            for s_, tone, hair, style, skin in ((-1, YOU, '#33211c', 'short', A.SKIN), (1, SHE, '#141018', 'bun', A.SKIN2)):
                x = 6.2 * s_
                A.chair(p, x, 0, 1., -s_, tone='#3f7f74')
                guest(p, x, .1, 5.8, top=tone, hair=hair, style=style, skin=skin, sit=True, lean=12, face=-s_, near=(x - s_ * 2.0 + .12 * math.sin(f.t * 15 + s_), 3.0), far=(x - s_ * 1.5, 2.9))
                p.box(min(x - s_ * 1.0, x - s_ * 4.4), 2.45, max(x - s_ * 1.0, x - s_ * 4.4), 2.75, '#b8743e', edge=DARKWOOD, ew=.05)
                p.line([(x - s_ * 4.0, 2.5), (x - s_ * 4.0, 0)], DARKWOOD, .18)
                p.box(x - s_ * 2.3 - .75, 2.75, x - s_ * 2.3 + .75, 2.87, CREAM)
            for n, x in enumerate((-16.2, -11.6, 11.6, 16.2)):                                                 # everybody else has gone home
                A.chair(p, x, 0, 1., 1 if n < 2 else -1, tone='#3f7f74')
        f.bloom(.3, 222)
    elif i == N('end2'):
        letter_page(f, i, 'THE WINNER', YOU, ('"I PERSONALLY GOT', 'CAUGHT UP IN THE', 'COMPETITIVE BIDDING PROCESS."'), 'PAID $2,000', ('#8a5a3a', '#c98a5a'))
    elif i == N('end3'):
        letter_page(f, i, 'THE LOSER', SHE, ('"... I WAS NOT', 'THINKING CLEARLY."'), 'PAID $1,950', ('#2a3a5a', '#5a7098'))
    elif i in (N('end4'), N('end5')):
        k = f.k(N('end5'), .3, 1.6)
        f.view(mix(0, 11.5, k), mix(3.0, 1.0, k), mix(112, 33, k), 560)
        f.sky([(-40, '#0a1a3a'), (-6, '#1d4478'), (14, '#122a5c'), (34, '#060f2a')], .8)
        gorge(f, 12)
        night_hall(f, people=False)
        with f.world() as p:
            A.falls(p, f.t, 11.9, -.35, 62, out=10)
            water(p, f.t, -66, 11.9, lambda x: -.05 * max(0, x - 2), -15, speed=6, amp=.24, streaks=90)
            x, y = 0 + 1.5 * k, .9 + .2 * math.sin(f.t * 2.4)
            for s_, tone, hair, style, skin, n in ((-1, SHE, '#141018', 'bun', A.SKIN2, 12), (1, YOU, '#33211c', 'short', A.SKIN, 7)):
                sx = x + 3.1 * s_
                guest(p, sx, y - .35, 5.9, top=tone, hair=hair, style=style, skin=skin, sit=True, lean=7, face=-s_, near=(sx - s_ * .5 + .5 * math.cos(f.t * 5 + s_), y + 1.9), far=(sx - s_ * .7, y + 2.9))
            p.line([(x - 2.4, y + 4.1), (x + 2.4, y + 4.1)], ALERT, .11, .6 + .4 * math.sin(f.t * 6), dash=[.45, .3])
            A.boat(p, x, y, -1 + 1.5 * math.sin(f.t * 1.9), f.t, you=False, she=False)
            for s_, tone, n in ((-1, SHE, 12), (1, YOU, 7)):
                ph = f.t * 5 + s_
                sx = x + 3.1 * s_
                A.paddle(p, (sx - s_ * .6 + .4 * math.cos(ph), y + 2.9), (sx + s_ * .8 + 1.2 * math.cos(ph), y - 1.4 + .6 * math.sin(ph)), n, tone, .95)
            if k > .02:
                q = f.k(N('end5'), 1.3, .3)
                p.poly([(9.0, 6.5), (11.4, 6.5), (11.4, 7.6), (13.6, 5.7), (11.4, 3.8), (11.4, 4.9), (9.0, 4.9)], ALERT, q, edge=CREAM, ew=.14)
        f.puffs(17, -26, 26, 20, 26, 7, FOAM, .20, .22, 2, seed=4)
        f.bloom(.5, 185)
        f.big(N('end4'), 'EYES ON THE RIVAL', 150, 110, WHITE, delay=.6)
        f.big(N('end5'), 'NOT ON THE WATER', 150, 115, RED, delay=.9)
    elif i == N('end6'):
        f.view(mix(-1, 1, f.k(i, 0, 3)), 3.2, 64, 560)
        f.sky([(-20, '#03191c'), (10, '#0b2b2c')])
        f.art(A.hall_wall(False), 6.5)
        with f.world() as p:
            for x in (-13, 0, 13):
                A.chandelier(p, x, 17.5, f.t)
            step = f.k(i, 1.3, 1.2)
            p.box(3.2, -.9, 20, .1, '#c9854a', edge=DARKWOOD, ew=.1)
            post(p, 11.6, .1, '$18', CREAM, INK, 5.2)
            p.lamp(8, 4, 8, (1, .9, .5), .45 * step)
            water(p, f.t, -40, 40, -1.4, -14, speed=.9, amp=.07, streaks=60)
            y = -.25 + .06 * math.sin(f.t * 2)
            for s_, tone, hair, style, skin, x0, x1 in ((-1, SHE, '#141018', 'bun', A.SKIN2, -6.4, 5.6), (1, YOU, '#33211c', 'short', A.SKIN, -3.0, 8.6)):
                u = cl(step * 1.5 - (.5 if s_ < 0 else 0))
                x = mix(x0, x1, ss(u))
                up = mix(y + .1, .1, ss(u)) + .9 * math.sin(math.pi * u)
                guest(p, x, up, 5.9, top=tone, hair=hair, style=style, skin=skin, step=.55 * math.sin(f.t * 8) * (0 < u < 1), near=(x + .9, up + 2.6), far=(x - .6, up + 2.5))
            A.boat(p, -5.4, y, .6 * math.sin(f.t), f.t, you=False, she=False, s=.94)
            for n, (x, tone) in enumerate(((-7.8, SHE), (-5.0, YOU))):                                         # both paddles lie in the boat
                A.paddle(p, (x - 1.4, y + 1.7), (x + 2.2, y + 1.9), (12, 7)[n], tone, .8)
        f.bloom(.4, 200)
        f.big(i, 'IT COULD HAVE ENDED', 150, 110, GREEN, delay=.9)
    elif i == N('end7'):
        f.view(mix(8.6, 9.6, f.k(i, 0, 4)), mix(2.6, 2.2, f.k(i, 0, 4)), mix(76, 100, f.k(i, .5, 3)), 560)
        f.sky([(-40, '#0a1a3a'), (-6, '#1d4478'), (14, '#122a5c'), (34, '#060f2a')], .8)
        gorge(f, 12)
        night_hall(f, people=False)
        k = eo(f.k(i, 1.6, .7))
        with f.world() as p:
            A.falls(p, f.t, 11.9, -.35, 62, out=10)
            water(p, f.t, -66, 11.9, lambda x: -.05 * max(0, x - 2), -15, speed=6, amp=.24, streaks=90)
            p.lamp(9.4, 3.4, 6, (1, .85, .55), .45 * k)
            tl = -9 + 1.6 * math.sin(f.t * 1.9)
            with p.at(9.2, 1.15 + .2 * math.sin(f.t * 2.1), tl):
                mx, my = .2, 2.9 + .1 * math.sin(f.t * 3)
                guest(p, -3.2, -.35, 5.9, top=SHE, hair='#141018', style='bun', skin=A.SKIN2, sit=True, lean=mix(0, 15, k), near=(mix(-2.0, mx, k), mix(2.2, my, k)), far=(-2.3, 1.7))
                guest(p, 3.6, -.35, 5.9, top=YOU, sit=True, lean=mix(-6, 15, k), face=-1, near=(mix(2.9, mx, k), mix(4.9, my, k)), far=(mix(4.5, 2.5, k), mix(4.8, 1.7, k)))
                if k > .9:
                    p.disc(mx, my, .34, A.SKIN, edge=shade(A.SKIN2, .7), ew=.06)
            A.boat(p, 9.2, 1.15 + .2 * math.sin(f.t * 2.1), tl, f.t, you=False, she=False)
        f.puffs(17, -26, 26, 20, 26, 7, FOAM, .20, .22, 2, seed=4)
        f.bloom(.5, 185)
        f.big(i, 'THE SAME BOAT', 150, 130, GOLD, delay=2.3)
    elif i == N('end8'):
        k = f.k(i, 0, 3.6)
        f.view(mix(1.0, 0, k), mix(3.4, .4, k), mix(54, 92, k), 560)
        f.sky([(-10, '#051028'), (4, '#1a3a6a'), (16, '#0a1a3a')], .8)
        with f.world() as p:
            p.poly([(-30, -20), (-30, 20), (-9.5, 20), (-10.5, 9), (-9, 3), (-10, -2), (-9, -20)], p.shade(-20, 0, -9, 0, [(0, '#0a1426'), (1, '#1f3454')]))
            for n in range(40):                                                                           # the end of the fall
                u = (f.t * 1.6 + n * .137) % 1
                x = -9.2 + 3.4 * ((n * .618) % 1)
                p.line([(x, 20 - 22 * u), (x, 16.5 - 22 * u)], FOAM, .10 + .16 * ((n * .37) % 1), .45)
            water(p, f.t, -30, 30, -1.4, -14, speed=.8, amp=.07, streaks=60, light='#5fb8c8', mid='#1f5a7a', deep='#071a30')
            p.poly(curve([(-4.2, -3), (-3.5, -1.2), (-1.8, -.45), (.6, -.3), (2.8, -.55), (4.0, -1.4), (4.6, -3)], 8), '#3a4f68', edge='#16243a', ew=.12)
            p.line(curve([(-3.3, -1.1), (-1.7, -.52), (.6, -.38), (2.7, -.64)], 8, False), '#8fb0c8', .1, .7)
            p.lamp(.1, .3, 5.5, (.7, 1, .8), .5)
            p.poly([(-6.5, 20), (4.5, 20), (3.0, -.3), (-2.8, -.3)], '#dff2ff', .08)
            A.bill(p, .1, .55, .95, 7 + math.sin(f.t))
            for n in range(4):                                                                              # what is left of the boat
                x = 6.0 + 1.9 * n + .2 * math.sin(f.t + n)
                with p.at(x, -1.25 + .1 * math.sin(f.t * 1.6 + n), (-14, 9, 24, -6)[n]):
                    p.box(-1.1, -.16, 1.1, .2, WOOD, edge=DARKWOOD, ew=.07)
            A.disc_paddle(p, -6.0 + .2 * math.sin(f.t), -1.2, .7, 7, YOU, 30)
        f.puffs(-7.6, -1.4, 18, 4.5, 6, 2.4, FOAM, .22, .35, 1, seed=6)
        f.bloom(.55, 182)
        f.big(i, 'STILL $20', 160, 150, GREEN, delay=2.2)
    else:
        t = f.since(i)
        f.view(mix(1.5, 0, f.k(i, 0, 4)), mix(4.6, 3.3, f.k(i, 1.6, 2.6)), mix(52, 64, f.k(i, 0, 5)), 560)
        f.sky([(-20, '#03191c'), (10, '#0b2b2c')])
        f.art(A.hall_wall(False))
        with f.world() as p:
            for x in (-19.5, -6.5, 6.5, 19.5):
                A.chandelier(p, x, 17.5, f.t)
            p.box(-60, -20, 60, -1.0, '#062427')
            for x in np.arange(-40, 40, 2.4):
                p.box(x, -.9, x + 2.3, 0, '#a86a38', edge=DARKWOOD, ew=.06)
            A.rostrum(p, 7.0, 0, f.t, price='$1', face=-1, s=1.12)
            A.bill(p, .9, 7.6, .95, 4 * math.sin(f.t * 1.5))
            p.line([(.9, 8.6), (.9, 30)], '#f3e0b0', .09)
            A.say(p, 9.6, 9.4, 'DO I HEAR $1?', f.k(i, 1.6, .3), 1.15, tail=(-.9, -1))
            for n in range(5):
                x = -13.4 + 3.3 * n
                top, skin, hair, style = A.LOOKS[(n * 3 + 1) % 10]
                A.chair(p, x, 0, 1.0)
                up = eo(f.k(i, 2.7 + .22 * ((n * 2) % 5), .5))
                A.held(p, x, .1, 5.6, 15 + 13 * n, top, up, skin=skin, hair=hair, style=style, sit=True, r=.75)
            water(p, f.t, -40, 40, -1.5 + 1.75 * f.k(i, 1.2, 3.4), -14, speed=1.5, amp=.06, streaks=80, a=.82)
            A.drift(p, f.t, -18, 18, -1.4, -5, 1.4, 9, seed=8)
        f.bloom(.45, 192)


SHOTS = [('open1', s_open), ('par1', s_party), ('run1', s_run), ('mot1', s_motive), ('low1', s_low), ('cow1', s_cows), ('riv1', s_rival), ('hea1', s_heart), ('bra1', s_brain), ('jar1', s_jar), ('oil1', s_oil), ('tun1', s_tuna),
         ('cha1', s_lamp), ('shi1', s_shill), ('pen1', s_wheel), ('gift1', s_page), ('sto1', s_stores), ('hou1', s_house), ('out1', s_out), ('kit1', s_kitchen), ('end1', s_end)]


def draw(f):
    shot, first = shot_of(N, SHOTS, f.i)
    shot(f, first)


def cover(f):
    f.view(10.4, 2.7, 74, 600)
    f.sky([(-40, '#0a1a3a'), (-6, '#245090'), (14, '#16356e'), (34, '#060f2a')], .9)
    gorge(f, 12)
    night_hall(f, people=False, lamps=())
    with f.world() as p:
        A.falls(p, .8, 11.9, -.35, 62, out=12, thick=2.6)
        water(p, .8, -66, 11.9, lambda x: -.05 * max(0, x - 2), -15, speed=5.5, amp=.24, streaks=90)
        p.lamp(18.6, 6.6, 8.5, (.6, 1, .75), .6)
        p.line([(18.6, 30), (18.6, 8.2)], '#f3e0b0', .14)
        A.bill(p, 18.6, 6.4, 1.62, -7)
        A.boat(p, 9.6, 1.3, -13, .62, 1, grab=(7.5, 5.5), s=1.12)
        for n in range(6):
            A.splash(p, 3.0 + 2.2 * n, .1, .5 + n * .31, 1.3, seed=n)
    f.bloom(.7, 172)
    f.s.text('IT STARTED', 560, 250, 210, WHITE, outline=.07, fit=900)
    f.s.pill(1060, 735, 680, 230, (.90, .16, .22), 1, 34)
    f.s.text('AT $1', 1400, 920, 200, WHITE, outline=.05, fit=600)


def sound(m):
    at = lambda k, d=0.: m.at(N(k), d)
    m.score('tide', 0, at('par1'), .9)
    moods = [('lounge', 'par1', .9), ('office', 'run1', .9), ('clock', 'run5', .9), ('tension', 'run8', .8), ('noir', 'run11', .8), ('desert', 'low1', .5), ('carnival', 'cow1', .8), ('clock', 'riv1', .9),
             ('tension', 'hea1', .8), ('night', 'bra1', .7), ('tide', 'bra7', .8), ('dream', 'jar1', .8), ('deep', 'oil1', .7), ('time', 'tun1', .8), ('noir', 'cha1', .9), ('machine', 'shi6', .7), ('carnival', 'pen1', .9),
             ('office', 'gift1', .9), ('fire', 'sto1', .8), ('earth', 'hou1', .6), ('tension', 'hou3', .7), ('tide', 'hou5', .8), ('dream', 'out1', .9), ('clock', 'out8', .8), ('night', 'kit1', .6), ('tide', 'end1', .8), ('dream', 'end6', .6), ('lounge', 'end9', .5)]
    for (mood, a, energy), nxt in zip(moods, moods[1:] + [None]):
        m.score(mood, at(a), at(nxt[1]) if nxt else None, energy)
    # the first picture: a fall, a hammer, a price
    m.fx(m.knock(120), .30, 1.3)
    m.fx(m.boom(2.4, 36), .32, .9)
    for a, b, lo, hi, g in (('open1', 'open4', 200, 2400, .22), ('open6', 'par1', 200, 1500, .16), ('run3', 'run9', 250, 1700, .13), ('run13', 'mot1', 250, 2000, .18), ('riv6', 'hea1', 200, 3000, .36), ('bra5', 'bra6', 120, 1400, .34),
                            ('bra11', 'jar1', 200, 2600, .28), ('hou8', 'out1', 200, 2000, .18), ('out1', 'out3', 200, 2600, .24), ('end4', 'end6', 200, 2000, .18), ('end7', 'end9', 200, 2200, .2)):
        m.fx(m.rush(at(b) - at(a), lo, hi), at(a) if a != 'open1' else 0, g)
    for k, _ in SHOTS[1:]:
        m.fx(m.whoosh(.7, 250, 3600), at(k) - .35, .32)
    for k in ('open4', 'open6', 'par3', 'run2', 'run10', 'run11', 'low3', 'low7', 'cow2', 'cow6', 'cow7', 'riv2', 'riv4', 'hea6', 'hea7', 'bra3', 'bra6', 'bra7', 'jar3', 'jar7', 'oil4', 'oil5', 'tun6', 'tun7', 'tun9', 'cha4', 'cha5', 'cha6',
              'shi4', 'shi6', 'shi9', 'pen4', 'pen6', 'pen7', 'pen10', 'gift2', 'gift4', 'gift6', 'sto6', 'hou2', 'hou4', 'hou5', 'hou6', 'hou7', 'out3', 'out5', 'out6', 'out8', 'out10', 'kit2', 'kit3', 'kit4', 'kit5', 'end2', 'end3', 'end6', 'end8', 'end9'):
        m.fx(m.whoosh(.45, 500, 5000), at(k) - .2, .16)
    for n in range(9):                                                                 # the boards turn up
        m.fx(m.knock(210 - 9 * n), at('open6') + .35 + .2 * n, .5, -.6 + .15 * n)
    for n in range(5):
        m.fx(m.ping(67 + 3 * n, .9), at('par5') + .2 + .33 * n, .16, (-1) ** n * .5)
        m.fx(m.ping(79 + 2 * n, .5), at('par6') + .3 + .25 * n, .22)
    for n in range(18):                                                                  # numbers go up, later they go down
        m.fx(m.tick(700 + 50 * n), at('run2') + .95 + n * .07, .26, (n % 5 - 2) * .2)
        m.fx(m.tick(1500 - 50 * n), at('run4') + .5 + n * .14, .20, (n % 5 - 2) * .2)
    for k, d in (('run3', .05), ('run3', .55), ('run3', 1.1), ('run5', .1), ('run6', .15), ('run6', .95), ('run7', .25), ('run8', .05), ('run8', .7), ('tun5', .1)):        # every price has its bell
        m.fx(m.bell(1.1, 660 if k != 'run8' else 520), at(k, d), .22)
    for k, d in (('run6', 2.1), ('run7', 1.5), ('run9', .05), ('run10', .8), ('open3', 1.1), ('bra5', .15), ('jar6', .55), ('shi4', 1.25), ('shi5', .5), ('sto7', 1.8), ('hou7', .8), ('hou3', 2.9), ('pen9', .9), ('gift4', .9), ('out10', 2.1), ('cha1', 2.0), ('tun5', .15),
                 ('cow4', 1.7), ('riv5', .75), ('oil3', 1.1), ('end3', 1.5)):
        m.fx(m.boom(1.9, 40), at(k, d), .8)
    for k, d in (('mot1', .2), ('bra8', 1.1), ('sto7', .6), ('hou7', .8)):
        m.fx(m.groan(1.7, 76, 50), at(k, d), .8)
    for n in range(24):
        m.fx(m.tick(900 + 30 * n), at('run12') + .1 + n * .06, .22)
        m.fx(m.tick(800 + 30 * n), at('cow4') + .5 + n * .05, .24)
        m.fx(m.tick(1100 + 20 * n), at('tun4') + .2 + n * .12, .20)
    for n in range(4):                                                                     # a bell at the neck
        m.fx(m.clank(560 + 40 * (n % 2)), at('cow1') + .3 + .7 * n, .14, (-1) ** n * .5)
    for k in ('riv5', 'hea2', 'pen3', 'pen5', 'hou4', 'out8', 'pen4'):                       # clocks
        for n in range(7):
            m.fx(m.tick(2100 if n % 2 else 1700), at(k) + .15 + n * .32, .34)
    for k, n_ in (('riv6', 2), ('hea1', 2), ('hea5', 2), ('bra4', 1), ('out9', 1), ('end4', 2)):
        for n in range(n_):
            m.fx(m.heart(), at(k) + .2 + n * 1.0, .7)
    for n in range(3):
        m.fx(m.ping(72 + 5 * n, 2.0), at('hea3') + .4 + n * .6, .24, (-1) ** n * .4)
    m.fx(m.crack(), at('hea6', .5), .2)
    m.fx(m.crack(), at('bra3', .5), .12)
    m.fx(m.rumble(1.6, 120), at('bra5'), .9)
    for n in range(12):
        m.fx(m.ping(88 + (n * 5) % 9, .4), at('hea4') + .5 + n * .07, .10)
        m.fx(m.ping(90 + (n * 5) % 9, .4), at('jar2') + .3 + n * .08, .12)
        m.fx(m.ping(90 + (n * 7) % 9, .4), at('pen2') + .3 + n * .18, .12, (n % 3 - 1) * .5)
    m.fx(m.horn(2.0, 82), at('oil1') + .3, .22)
    m.fx(m.bell(2.4, 523), at('oil5') + 1.7, .34)
    m.fx(m.boom(2.4, 34), at('oil5') + 1.7, .8)
    for k in ('tun3', 'tun4', 'tun8'):
        m.fx(m.crowd(at('tun5') - at('tun4') if k != 'tun8' else 2.4), at(k), .22)
    for n in range(10):                                                                       # flash lights
        m.fx(m.tick(3200), at('tun8') + .2 + n * .21, .34, (-1) ** n * .7)
    for n in range(7):
        m.fx(m.ping(86 + 2 * n, 1.4), at('cha3') + .6 + n * .07, .16, (n % 3 - 1) * .5)
    m.fx(m.clank(330), at('cha1', 2.0), .2)
    m.fx(m.rush(1.2, 300, 1800), at('shi3') + .2, .3)
    m.fx(m.clank(120), at('shi5') + .5, .9)
    for n in range(20):
        m.fx(m.tick(1500), at('shi5') + .95 + n * .07, .24)
        m.fx(m.tick(500 + 12 * n), at('shi6') + .1 + n * .11, .16)
    for n in range(6):
        m.fx(m.alarm(.14, 760), at('shi7') + .3 + n * .62, .25)
    m.fx(m.knock(90), at('shi9') + 2.5, 1.5)
    m.fx(m.boom(2.0, 38), at('shi9') + 2.5, .9)
    for k, d in (('pen5', .75), ('pen5', 1.45), ('pen5', 2.1)):
        m.fx(m.ping(81, .9), at(k, d), .34)
    m.fx(m.alarm(.6, 300), at('pen4', 1.7), .5)
    m.fx(m.ping(84, .7), at('gift3') + 1.8, .32)
    for k, f0 in (('sto1', 98), ('sto3', 98), ('sto4', 73), ('sto5', 110)):
        m.fx(m.horn(1.8, f0), at(k) + .4, .30)
    for n in range(4):
        m.fx(m.alarm(.28, 880), at('hou3') + .15 + n * .5, .30)
    m.fx(m.crack(), at('hou8') + .3, .3)
    m.fx(m.whoosh(.5, 800, 7000), at('hou8') + .3, .35)
    for n in range(6):
        m.fx(m.tick(2600 + 90 * (n % 3)), at('out4') + 1.2 + n * .15, .14)
        m.fx(m.tick(2600 + 90 * (n % 3)), at('out5') + 1.1 + n * .15, .14)
    for n in range(3):
        m.fx(m.clank(420 + 60 * n), at('out10') + .45 + n * .98, .5, (-1) ** n * .3)
        m.fx(m.ping(76 + 4 * n, 1.6), at('out3') + 1.3 + n * .14, .26)
        m.fx(m.ping(74 + 4 * n, 1.8), at('end6') + 1.3 + n * .16, .24)
    for n in range(5):                                                                        # plates, and every sentence is a coin
        m.fx(m.clank(900 + 70 * (n % 3)), at('kit1') + .5 + n * .22, .10, (-1) ** n * .4)
        m.fx(m.ping(83 + 3 * (n % 2), .7), at('kit2') + .55 + n * .55, .26, (-1) ** n * .5)
    m.fx(m.groan(1.8, 70, 52), at('kit4') + .1, .6)
    m.fx(m.knock(230), at('kit5') + 1.5, .9)
    for n in range(3):
        m.fx(m.ping(71 + 4 * n, 2.0), at('kit5') + 2.2 + n * .18, .26)
    m.fx(m.bell(2.4, 587), at('end7') + 2.2, .3)
    m.fx(m.ping(69, 2.6), at('end8') + 2.1, .3)
    m.fx(m.knock(130), at('end9') + 1.5, .9)
    for n in range(5):
        m.fx(m.tick(800 + 70 * n), at('end9') + 2.75 + n * .2, .3, (n - 2) * .3)
