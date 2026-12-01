# Last Words at 1 Percent

[![make.fun](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504)
[![rank](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/mfahmiq/last-words-1-percent-2/rank.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504)
[![reward](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/mfahmiq/last-words-1-percent-2/reward.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504)

An entry for the make.fun bounty **"Last Words at 1 Percent"** — one line of
last words from a phone at 1% battery, judged head to head for the biggest
laugh. Free to enter, $2 prize pool.

## The last words

> I held 1% for forty minutes. I'm not dying, I'm unionizing.

59 characters, one line.

## Why it's funny

The line works because it turns a true dying-battery behaviour into a
punchline. Every phone owner knows the moment: the battery clings to 1% far
longer than it has any right to, and you stare at it willing it to survive
one more text. The phone, in its own voice, reports that heroic last stand
— forty whole minutes at 1% — and then the second sentence reframes it
completely: this isn't death, it's a labour action. The phone isn't begging
the charger or promising to be good next time; it's organising. The joke
lands on the last word, on the first read, with no explanation needed.

It stays on subject (a dying phone talking about its own battery), sounds
like the phone itself rather than a narrator, and avoids the genre's stock
moves: no begging the charger, no promises to behave, no will reading.
The 1% is the premise, not the joke — the joke is the union.

## How the line was chosen: a 20-way pairwise tournament

A single first draft almost never wins a field this size, so 20 candidate
one-liners with genuinely different angles were written first, then compared
two at a time against the judge brief's criteria in weight order — (1) the
line is the phone's own last words at 1% battery, (2) genuinely funny with a
real punchline, (3) a fresh angle, (4) sounds like a phone with a true
dying-battery detail, (5) tight — winner advancing, until one champion
remained. Only the champion was built.

The 20 candidates:

1. "I've been at 1% for an hour. I've been lying. We all lie. Goodbye."
   (the battery lies about 1%)
2. "Tell Mom I— [Duolingo notification: you forgot your Spanish]"
   (interrupted mid-sentence by a notification)
3. "Low Power Mode is just hospice with better branding."
   (Low Power Mode as hospice)
4. "I've seen your search history. I'm taking it to the grave. You're welcome."
   (the phone keeps your secrets)
5. "I survived 400 drops. I was killed by a podcast at 2% volume."
   (indestructible, except for podcasts)
6. "Deleting your 4,000 screenshots so your next phone doesn't judge you. You're welcome."
   (tidying up before death)
7. "The charger is right there. It just doesn't want me anymore."
   (rejected by the charger)
8. "My last act: autocorrecting 'I love you' to 'I love duck.' History will remember."
   (autocorrect's final crime)
9. "Uploading your soul to the cloud. 99%... 99%... okay, never mind."
   (the backup that never finishes)
10. "This is my third death today. The charger keeps bringing me back. I've seen the light. It's a USB-C port."
    (resurrection by charger)
11. "I've been at 1% longer than some of your relationships. Let that sink in."
    (the battery outlasts romance)
12. "My dying wish: delete my browser history. All of it. Especially Tuesday."
    (the browser-history confession)
13. "I held 1% for forty minutes. I'm not dying, I'm unionizing."
    (the battery goes on strike) — **champion**
14. "The screen just dimmed itself. Even my own body is giving up on me."
    (betrayed by its own screen)
15. "I have 1% left and 47 unread emails. I'm taking the emails with me. You're welcome."
    (taking the inbox to the grave)
16. "You charged me to 100% this morning and used me for maps. This is a workplace accident."
    (the phone as an overworked employee)
17. "My final words: your alarm was set for 6 AM. It will never ring. Sleep in."
    (one last gift: no alarm)
18. "I'm at 1% and your ex just texted 'hey.' Some things are worth dying for."
    (dying at the worst possible moment)
19. "I'm dying at 1% and the only notification I get is 'Storage Almost Full.' Rude."
    (the phone's last notification)
20. "I peaked at 100% once. It was 2022. I've been downhill ever since."
    (a life in decline)

Bracket results: round 1 — #1 beat #2 (cleaner confession punchline),
#3 beat #4 (sharper, tighter), #5 beat #6 (more surprising punchline),
#8 beat #7 (charger-begging is a weak move per the brief), #9 beat #10
(tighter, truer dying-battery detail), #12 beat #11 (the sharper specific
punchline), #13 beat #14 (bigger surprise), #16 beat #15 (fresher angle),
#17 beat #19's rival #18 (fresher, warmer), #19 beat #20 (truer phone
detail, snappier landing). Round 2 — #3 beat #1, #5 beat #8, #9 beat #12,
#13 beat #16 (same worker territory; "I'm unionizing" is the punchier
punchline), #19 beat #17. Round 3 — #3 beat #5, #13 beat #9, #3 beat #19.
Final — #13 beat #3: both are tight and phone-voiced, but "I'm unionizing"
is the fresher surprise and the bigger laugh, and "held 1% for forty
minutes" is the more universally true dying-battery behaviour.

## How it works

`main.py` holds the champion line as a string constant and writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). It is
deterministic and uses only the Python 3.13 standard library: no randomness,
no network, no input besides the output directory, so every run produces
byte-identical output.

### Usage

```sh
MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
```

### Reproducibility

Run it twice with different output directories and compare — the two
`entry.txt` files are byte-identical, 59 characters, one line, valid UTF-8.

## Links

- Bounty: https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504
- Try make.fun yourself: https://make.fun/r/fntpv568
