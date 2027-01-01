# How to add a Short or a film

This channel cuts one mind trick open, so you see the machine before it works on you: manipulation, scams, famous experiments, persuasion, the traps in shops, apps and groups. Everything is drawn by our own code, spoken by a local voice and checked by tests. No paid service is used, and none may be added.

The model to copy for quality is `shorts/slot-machine.py`. Copy its care, never its story, its objects or its order of scenes.

## 0. What the first ten Shorts taught us (1 January 2027)

| Short | Length | Look of the first picture | Views |
|---|---|---|---|
| slot-machine (can't leave someone who hurts you) | 29 s | dark, one big head, one red thing glowing | 906 |
| cloth-mother | 41 s | dark, two big figures | 596 |
| gaslight-origin | 41 s | dark house, one lamp | 360 |
| cloned-voice-phone | 37 s | bright, small figures | 160 |
| because-copier, repeat-a-lie, doctors-smoke-camels, project-iliad, spam-filter, bugs-bunny | 35 to 42 s | bright or crowded, tiny figures | 27 to 127 |

The narrator is the same voice as on FactShock, where the median is 842, so the voice is not the problem. Three things are, and every new Short must get all three right:

1. **Subject: two people who love, need or hurt each other.** No companies, ads, prices, emails, cults or con men. Finished Shorts of that kind lie in `parked/`; don't put them back into the queue, and don't use their subjects again.
2. **Short: 24 to 32 seconds, 75 to 90 words. The checks refuse more than 34.**
3. **Dark and simple.** The channel is called Dark Psychology, so it must look like it at first sight: night or a dark room, one big person or object, one thing that glows. No sunny pastel worlds, no children's-book look, no crowds of tiny figures. `ONE_LIGHT = dict(tint=(r, g, b))` above `LINES` puts one light on the subject and lets the rest fall into a coloured dark; give neighbours different tints. Design the scene dark from the start, the switch only helps.

Seven more Shorts of this kind, then compare the views after 48 hours again.

## 1. Nothing repeats (the most important rule)

YouTube does not pay channels whose videos look like one template with swapped words. The owner has asked for this rule himself, twice.

- One subject, one video, for ever, also not once as a Short and once as a film.
- Every video opens a different object (`OBJECT`): a Victorian house, a sieve, a parcel, a door. No object comes back.
- Do not take subjects of the sister channel MysteryLoop (real mysteries told by the thing that does not fit): D.B. Cooper, Lake Peigneur, the Mechanical Turk, the Mary Celeste, the Winchester House, the Star Dust airliner, the Gardner museum theft, the Devil's Kettle falls, the lost Faberge egg, the blimp L-8, the Flannan Isles lighthouse, the Baychimo, the Loch Ness photo, Derinkuyu, the pigeon message in the chimney, Oak Island, the stolen World Cup, the Bloop, the Max Headroom broadcast, the stolen Boeing 727, the Voynich manuscript, Kryptos, the Antikythera mechanism, the stolen Mona Lisa, Roanoke, the Loretto staircase, Amelia Earhart, the USS Cyclops, Coral Castle, the Roman dodecahedra, Moai transport, the Cardiff Giant, the Kentucky meat shower, the dancing plague, eels, the Marfa lights, Blood Falls, the Wow signal, the Eltanin antenna, the Copper Scroll.
- The head cut open like a hollow, and the gloved hand, belong to a few videos only: at most one in ten.
- Five kinds of episode (`KIND`), and never the same kind twice in a row:
  `inside the trick` (one tactic as a working machine), `why you do this` (the viewer's own reaction), `case file` (one documented con, cult, trial or experiment), `everyday trap` (prices, apps, shops, offices), `is it you` (what people do without seeing it as manipulation).
- Every video has its own place, colours, music mood, first sentence, turn and last sentence. Do not start with the same words as another video. Do not reuse a script skeleton ("In 19xx, a psychologist...").
- The order in `queue.json` is the order on the channel. Neighbours must differ in kind, colours and mood.

## 2. Choose the subject

Every trick has a machine behind it, and we cut it open. **The machine must sit between two people the viewer knows:** you and a partner, ex, parent, sibling, friend, boss or coworker. Our Shorts about people who love, need or hurt each other got 190 to 901 views in their first days, those about companies, ads and facts 43 to 101. That is few videos, so it is a strong hint and not proof.

- It needs a moment with a sting: silence, unfairness, being replaced, used or compared, feeling guilty for nothing. Kindness and quiet discoveries without a conflict did badly.
- Test before writing: would somebody send it to a friend and write "this is you" or "this is him"? If not, drop it.
- It must be worth cutting open: hidden gears, a trap, a building, a chain of causes.
- It must have a turn: the fact that reverses what people expect. And a way out: one sentence the viewer could say or do tonight.
- Mix for a week of 14 Shorts: all about people (love 5, ex 2, family 3, friends 2, work 2). No traps, cases or wild cards until section 0 says otherwise. Never two about the same relationship side by side, and never the same `KIND` twice in a row.
- We show how a trick works on the person it works on, so that it stops working. Never instructions for using it on somebody. Never "how to manipulate", "how to control", "make them obey".
- Never diagnose the viewer or their partner ("your ex is a narcissist"). Describe behaviour. Never tell people to cut everybody off.
- Leave out: suicide and self-harm, graphic abuse, abuse of children, politics, living private people, conspiracy claims, medical advice.
- Famous studies are often shakier than their legend (Stanford prison, 38 witnesses, power posing, ego depletion, the marshmallow test). Use them only when the correction is the story.

Stop doing:

- Titles about a company, an ad, an email or a number of doctors.
- Openings with trivia, a quiz question, a year or "a professor once".
- Crowds of tiny figures, or machines with more than three parts, in the first frame.
- Titles that give the turn away.
- Subjects that only work if the viewer already knows Milgram, Asch or Homer.
- Copying another channel's title form or objects.

How we judge it: after 14 Shorts of this kind, compare the views after 48 hours. If the people Shorts reach a median of 300 and the others stay near 100, traps go down to one a week. If both stay near 100, the subject was not the problem: look at the swipe rate, the voice and the first second.

### Shorts to make, in this order

A = a source page was opened. R = research first, open the paper itself (the names are from memory). Even with A, open the page again and check every number before using it. The object belongs to its subject. An idea is taken once its file is in `shorts/queue.json`.

1. **The More You Push, the Quieter They Get.** A castle drawbridge that every knock winds up. A: [demand and withdraw, 74 studies](https://magazine.tcu.edu/2019/fall/understanding-the-silent-treatment/). *Being made now. Not next to `snubbed-by-a-computer`.*
2. **Why "We Need to Talk" Ruins Your Whole Day.** A jack-in-the-box that never opens. A: [uncertainty and stress](https://www.ucl.ac.uk/news/2016/mar/uncertainty-can-cause-more-stress-inevitable-pain). *Being made now.*
3. **The Kid Your Parents Go Easier On.** A birthday cake with unequal layers. A: [parental favoritism](https://www.apa.org/news/press/releases/2025/01/parental-favoritism). A pattern, not a rule: say "tended to". *Being made now.*
4. **Why You Keep Checking Your Ex's Profile.** A submarine with its periscope at their window. A: [464 people](https://pmc.ncbi.nlm.nih.gov/articles/PMC3472530). It cannot say which came first. *Being made now.*
5. **The Reliable One Gets All the Work.** A glowing power strip with twenty plugs. A: [people with high self-control](https://www.fuqua.duke.edu/duke-fuqua-insights/fitzsimons-go-getter).
6. **Why Your Best Friend's Good News Stings.** A winners' podium with a trapdoor. A: [self-evaluation maintenance](https://en.wikipedia.org/wiki/Self-evaluation_maintenance_model); open the 1980 paper too.
7. **You Both Think You Do More Around the House.** A washing machine loaded from two sides. A: [overclaiming](https://anderson-review.ucla.edu/wp-content/uploads/2021/03/Caruso-et_al_Undoing_Egocentrism_JPSP2006.pdf). One of the two can still really be doing more.
8. **Why You Want the One Who Keeps You Guessing.** A daisy with clockwork. A: [47 women at one university](https://www.eurekalert.org/news-releases/713616). Say that it is small. Far away from `slot-machine`.
9. **Your Mom Calls You by the Dog's Name for a Reason.** A hallway coat rack. A: [misnaming](https://today.duke.edu/2016/04/misnaming-study). Light.
10. **Half Your Friends Might Not Call You a Friend.** A seesaw with one empty side. A: [one class of 84](https://pmc.ncbi.nlm.nih.gov/articles/PMC4803335).
11. **The Most Loyal Worker Gets the Free Work.** A punch clock behind a family portrait. A: [managers and an invented employee](https://dibs.duke.edu/news/managers-exploit-loyal-workers-over-less-committed-colleagues/).
12. **The Person Who Knows You Best Still Gets You Wrong.** A translation booth. A: [24 couples](https://news.uchicago.edu/story/couples-sometimes-communicate-no-better-strangers-study-finds).
13. **They Liked You More Than You Think.** A taxi with a courtroom on the back seat. A: [the liking gap](https://faculty.wharton.upenn.edu/wp-content/uploads/2020/05/The-Liking-Gap-in-Conversations.pdf).
14. **Call Someone a Liar and You Look Like One.** A slide projector that shines on its owner. A: [trait transference](https://www.sciencedaily.com/releases/1998/03/980319071139.htm).
15. **One Rude Coworker Can Infect the Whole Office.** A water cooler. A: [90 students who negotiated](https://archive.news.ufl.edu/articles/2015/07/its-official-workplace-rudeness-is-contagious.html).
16. **The Loudest Person in the Meeting Wins.** A pipe organ with one pipe that drowns the rest. A: [68 students in teams](https://newsroom.haas.berkeley.edu/job-competence-simply-matter-speaking/). Not near `room-that-tilts`.
17. **You Don't Need Better Friends. You Need 200 Hours.** A parking meter between two chairs. A: [time to friendship](https://news.ku.edu/news/article/2018/03/06/study-reveals-number-hours-it-takes-make-friend).
18. **Why Your Ex Looks Better Now That It's Over.** A film cutting room. R: fading affect bias (Walker, Skowronski).
19. **One Mean Sentence Can Erase a Good Day.** A balance scale. R: negativity bias (Baumeister 2001; Gottman). Do not oversell "5 to 1".
20. **Why You Turn 15 Again at Your Parents' House.** An elevator with one button. R: old family roles; if there is no proper name for it, say so.
21. **"After All I've Done for You".** A suitcase somebody else packed with bricks. R: guilt induction (Vangelisti; Baumeister 1994).
22. **That Childhood Memory Might Be Your Sister's.** A dollhouse with two front doors. R: disputed memories in twins (Sheen, Kemp, Rubin 2001). Three weeks away from `bugs-bunny-disneyland`.
23. **The Thing Your Family Never Talks About.** An elephant in the living room, cut open. R: secrecy (Slepian 2017).
24. **The Friend Who Only Calls When They Need You.** A fire extinguisher behind glass. R: communal and exchange relationships (Clark, Mills 1979).
25. **Why You Laugh at Your Boss's Bad Jokes.** A canned-laughter machine. R: surface acting.
26. **Your Coworker Really Thinks It Was Their Idea.** A lost-and-found office where labels fall off. R: cryptomnesia (Brown, Murphy 1989).
27. **The Nicer You Are, the More They Ask.** A toll booth with a broken barrier. R: pressure to say yes (Flynn, Lake 2008; Bohns).
28. **You Don't Miss Them. You're Afraid of the Empty Chair.** A vending machine with one item left. R: fear of being single (Spielmann 2013). Not in the same week as `train-that-burns-receipts`.
29. **When Love Moves Too Fast, Look Down.** A hot-air balloon with no ladder. R: "love bombing"; the research is thin, so describe behaviour only.
30. **The Oldest Kid Never Stops Being the Parent.** A circus tent held up by its smallest pole. R: parentification. Calmly, no neglect or abuse scenes.

Not now, see section 0 (all R): who invented "Stockholm syndrome" and never asked the hostages, the small sticker and the big sign, the absurd request first, the second mint, the shelf you built yourself, the mall that makes you lose your way, the free sample, the good cop, the reply that ends "no offense", the unlimited vacation nobody takes.

### Films to make, in this order

The first ten seconds are one small domestic moment (a broken glass, a door, a phone face down). The study comes after minute one. Do not reuse the objects of the Shorts.

1. **Same Parents, Same House, Two Different Childhoods.** One family house sliced twice, her version and his. Favoritism is A (Short 3), sibling memory R.
2. **How Two People Who Love Each Other Stop Talking.** A house where one door disappears every year. A (Shorts 1, 7 and 12), more needed.
3. **The Kid Who Raised Everyone Else.** A tall building on the shoulders of its smallest floor. R.
4. **How a Stranger Online Becomes the Love of Your Life.** A phone as an office tower with a script on every floor. R: start at the FTC and the FBI.
5. **Your Job Calls You Family. Then It Sends the Bill.** A company dinner table with clockwork underneath. A (Shorts 5 and 11), more needed.
6. **Nobody Joins a Cult. They Join This.** A warm living room whose back rooms get smaller. R. Far away from `saucer-living-room`.

Later (all R): inside a casino without its roof (far away from the slot machine Short), Madoff's seventeenth floor, did 38 people really watch, was the Stanford prison staged, the man who sold a country that did not exist in 1822, Ponzi's office in Boston, 1920, the diamond field that was salted in 1872, the rumor that emptied a Japanese bank in 1973, the radio panic of 1938 that mostly did not happen, ninety minutes in a timeshare sales room, a supermarket seen from above (far away from the slow music Short), an evening with a medium, sentence by sentence (far away from the identical profiles), the pop-up that says your computer is infected, minute by minute, the auction that takes your brakes off.

## 3. Research first

- Open the pages. A search snippet is not a source. Prefer the original paper, courts, FTC, FBI, museums, universities, then encyclopedias.
- A Short needs at least three facts with sources on at least two different pages, a film at least eight pages. Every number, date and name that is spoken or drawn needs one. List them in `SOURCES` as (what it proves, link).
- Say how sure it is: "in this study", "about", "the FTC alleged", "the story goes". Never invent dialogue, patients, quotes or studies.
- Say so in `ABOUT` when the picture is a metaphor and not anatomy, and when something is simplified.

## 4. Write it to be heard

**Length.** A Short: 24 to 32 seconds, 75 to 90 words, 9 to 11 lines (the checks refuse more than 34 seconds). The second line makes the sting worse; it never explains where, when or who. To shorten a finished Short, replace a line by `('', None, 0)`: it is skipped, and the numbers of the other lines stay valid. A film: 8 to 14 minutes, 130 to 230 lines, 7 to 13 chapters.

**Facts in a Short.** One study, at most two numbers. The scientist, the year and the place go into the description, or into one short line after second 10.

**Shape of a Short.** The moment (0 to 4 s), the object opens (4 to 9), how it works (9 to 18), the one fact (18 to 23), the turn (23 to 28), the way out. The last line runs into the first. Vary the words and the scenes every time: this is an order, not a text to fill in.

**Title.** Everyday words with the hurt inside. No study, no company, no year, no question. At most 4 in 10 begin with "Why", never two in a row. Five patterns, change between them:

| Pattern | Example |
|---|---|
| The more, the more | The Nicer You Are, the More They Ask |
| Why you do a thing you hide | Why You Laugh at Your Boss's Bad Jokes |
| Quiet unfairness | The Reliable One Gets All the Work |
| Both of you are wrong | You Both Think You Do More Around the House |
| A reveal about people near you | Your Coworker Really Thinks It Was Their Idea |

**First line.** It starts within 0.12 s and has at most 12 words: a moment the viewer can see, then a small wrong note. "You're good at this. That's your punishment." "That joke wasn't funny. You laughed first." No name, year, place or study, no greeting, no "in this video", no "did you know".

**Every line.** A new picture, and a reason to hear the next one. Plain words, short sentences, spoken American English. Talk to one person: "you".

**A film** shows a scene that is already going wrong in the first 10 seconds, then says what will be opened. A new gear or question every minute. Give it one idea that surprises even people who know the subject.

**Captions.** `*gold*` for the word that matters, `|` for a caption break, at most 8 words per caption in a Short and 11 in a film. Give a spoken version when numbers must be read in a special way.

Do not ask for likes or subscriptions. Do not mention other videos.

## 5. Draw it

- `studio/cut.py` is the kit: `Art` for prepared drawings, `f.art(..., keep=)` to peel a skin away, `f.world()` for live vector drawing, `f.track()` for the camera, `f.fire`, `f.puffs`, `f.cloud`, `f.rain`, `f.burst`, `f.big` for a headline, `f.hud` for a counter, `f.label`, `f.tag`, `f.arrow`, `f.veil`, `f.bloom`. `studio/mind.py` has `curve`, `rim`, `figure` (plain people), `heart`, `mix_hex`.
- Time everything from the lines: `f.k(line, delay, span)` and `f.since(line)`. Never from fixed seconds, because the voice decides the length.
- The first frame of a Short: ONE object, at least 60% of the width, already cut open, with the wrong part glowing. One or two people who can be read on a phone; a figure smaller than a thumb stays out. A headline of two to four words that says the feeling, not the mechanism (THEY WENT QUIET, not DEMAND AND WITHDRAW), and nothing else to read except the caption.
- One movement in the first half second, and it is the trick itself: the crank turns, the bridge jerks up. Test: shrink the frame to 150 pixels, look for one second, say what it is. If you need "and", there is too much in it. Crowds and wide views come later.
- Change the view, the scale or the light on every line. Nothing stays still. Let the headline and the counter carry the number the narrator says, never a different number at the same moment.
- Fill the frame. No small subject in an empty room, no plain grey background: light, depth, a floor, things in the distance.
- Keep the caption strip free (y 1330 to 1460 in a Short, 930 to 1010 in a film) and the lowest quarter of a Short free of anything important. Words never overlap words.
- People are plain, faceless figures. No realistic faces, no blood, no wounds, no weapons pointed at people. No logos, brand colours, known characters, film scenes or famous paintings.
- The cover is composed on purpose: one huge cut-open object, one glowing part that is wrong, two to four words that add to the title instead of repeating it. It must be readable at the size of a thumbnail.
- The channel page cuts 150 px off the top and the bottom of a Short cover. Keep every word of the cover between y 170 and 1750.
- `sound(m)` places effects on the lines. Give every cut, impact and number a sound, and choose a mood that differs from the last videos. `m.score(...)` knows deep, space, earth, time, desert, fire, night, machine, noir, carnival, clock, lounge, tension, dream, office, tide.

## 6. Check it

```sh
python -m pip install -r studio/requirements.txt       # needs ffmpeg, libcairo2, fontconfig, gcc
python -m studio.film shorts/NAME.py sheet             # look at every line, then fix, then look again
python -m studio.film shorts/NAME.py at 0 3.2 11       # full-size frames of the doubtful moments
python -m studio.film shorts/NAME.py cover
python -m studio.film shorts/NAME.py voice             # every line is spoken and heard back
python -m studio.film shorts/NAME.py make              # the whole video with all checks
python -m unittest tests.test_stock
python stock.py
```

Look at the pictures yourself. Fix overlapping words, empty halves, tiny subjects, objects that float, sink through floors or leave the frame, and anything that contradicts the narration. Then add the name to `shorts/queue.json` or `films/queue.json`.

## 7. YouTube rules we follow

- [Repetitive and mass-produced content](https://support.google.com/youtube/answer/1311392) earns nothing: no templated storylines, no interchangeable videos, no slideshows, no reused footage or music. The whole channel is judged.
- [Advertiser-friendly content](https://support.google.com/youtube/answer/6162278): controlling relationships may be discussed calmly and without graphic detail. No strong language, no shock pictures in covers.
- The narrator is never a doctor or therapist and gives no treatment advice. When a video is about abuse, the description says that help exists (in the US: National Domestic Violence Hotline, 1-800-799-7233).
- Titles and covers promise only what the video shows. The description says that the voice is AI-generated and names the sources.
