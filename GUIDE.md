# How to add a Short or a film

This channel cuts one mind trick open, so you see the machine before it works on you: manipulation, scams, famous experiments, persuasion, the traps in shops, apps and groups. Everything is drawn by our own code, spoken by a local voice and checked by tests. No paid service is used, and none may be added.

The model to copy for quality is `shorts/slot-machine.py`. Copy its care, never its story, its objects or its order of scenes.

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

- An ordinary American must recognise the situation at once: a cancel button, a compliment, a salesman, a silent partner, a spam email.
- It must be worth cutting open: hidden gears, a trap, a building, a chain of causes.
- It must have a turn: the fact that reverses what people expect. And a way out: one thing the viewer can do.
- We show how a trick works on the person it works on, so that it stops working. Never instructions for using it on somebody. Never "how to manipulate", "how to control", "make them obey".
- Never diagnose the viewer or their partner ("your ex is a narcissist"). Describe behaviour. Never tell people to cut everybody off.
- Leave out: suicide and self-harm, graphic abuse, abuse of children, politics, living private people, conspiracy claims, medical advice.
- Famous studies are often shakier than their legend (Stanford prison, 38 witnesses, power posing, ego depletion, the marshmallow test). Use them only when the correction is the story.

Ideas (cross one out by adding it to the queue). A = sources already opened, B = open the original paper first:
Shorts: the cloned grandson's voice (A), who invented "Stockholm syndrome" and never asked the hostages (B), the hurried students on the way to the Good Samaritan talk (B), Asch and the one ally (B), being ignored by a computer (B), the identical personality profiles of 1948 (B), the man who sold the Eiffel Tower (B), the ski trip you already paid for (B), the small sticker and the big sign (B), the absurd request first (B), the second mint (B), the wheel that anchors your guess (B), where "love bombing" comes from (B), the prophecy that failed (B), the shelf you built yourself (B), flattery you see through (B), fake countdown timers, the slow supermarket music, the mall that makes you lose your way, the free sample, the good cop, the reply that ends "no offense", the unlimited vacation nobody takes, the horoscope of the office test.
Films: inside a casino without its roof (far away from the slot machine Short), Madoff's seventeenth floor, how a stranger online becomes the love of your life, did 38 people really watch, Milgram's switch with the part textbooks skip, the fake stock exchange of Denver, was the Stanford prison staged, the man who sold a country that did not exist in 1822 (B), Ponzi's office in Boston, 1920 (B), the diamond field that was salted in 1872 (B), the rumor that emptied a Japanese bank in 1973 (B), the radio panic of 1938 that mostly did not happen (B), ninety minutes in a timeshare sales room (B), a supermarket seen from above (far away from the slow music Short) (B), an evening with a medium, sentence by sentence (far away from the identical profiles) (B), the pop-up that says your computer is infected, minute by minute (B), the auction that takes your brakes off (B).

## 3. Research first

- Open the pages. A search snippet is not a source. Prefer the original paper, courts, FTC, FBI, museums, universities, then encyclopedias.
- A Short needs at least three facts with sources on at least two different pages, a film at least eight pages. Every number, date and name that is spoken or drawn needs one. List them in `SOURCES` as (what it proves, link).
- Say how sure it is: "in this study", "about", "the FTC alleged", "the story goes". Never invent dialogue, patients, quotes or studies.
- Say so in `ABOUT` when the picture is a metaphor and not anatomy, and when something is simplified.

## 4. Write it to be heard

- Short: 25 to 60 seconds, 10 to 18 lines, as long as the subject needs. Film: 8 to 14 minutes, 130 to 230 lines, 7 to 13 chapters.
- The first line starts within 0.12 s, has at most 12 words and names something the viewer does, feels or knows, with a surprise in it. No greeting, no "in this video", no "did you know", no question as a title.
- Every line is a new picture and gives a reason to hear the next one. Plain words, short sentences, spoken American English. Talk to one person: "you".
- A film shows a scene that is already going wrong in the first 10 seconds, then says what will be opened. A new gear or question every minute. Give it one idea that surprises even people who know the subject.
- A Short ends on a line that runs into its own first line.
- Caption markup: `*gold*` for the word that matters, `|` for a caption break, at most 8 words per caption in a Short and 11 in a film. Give a spoken version when numbers must be read in a special way.
- Do not ask for likes or subscriptions. Do not mention other videos.

## 5. Draw it

- `studio/cut.py` is the kit: `Art` for prepared drawings, `f.art(..., keep=)` to peel a skin away, `f.world()` for live vector drawing, `f.track()` for the camera, `f.fire`, `f.puffs`, `f.cloud`, `f.rain`, `f.burst`, `f.big` for a headline, `f.hud` for a counter, `f.label`, `f.tag`, `f.arrow`, `f.veil`, `f.bloom`. `studio/mind.py` has `curve`, `rim`, `figure` (plain people), `heart`, `mix_hex`.
- Time everything from the lines: `f.k(line, delay, span)` and `f.since(line)`. Never from fixed seconds, because the voice decides the length.
- The first frame already shows the finished, dramatic picture, large, with a headline of two to four words. Something moves in the first half second.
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
