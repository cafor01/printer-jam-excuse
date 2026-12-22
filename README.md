# printer-jam-excuse
[![make.fun · u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/cafor01/printer-jam-excuse/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c-printer-jam-excuse)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/cafor01/printer-jam-excuse/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c-printer-jam-excuse)

## What it does

`main.py` writes one fixed, original printer excuse to `entry.txt` in the output directory. The artifact is a single English line, in first-person printer voice, and stays within the competition's 160-character limit.

> I jammed your 5:40 boarding pass again because you keep yanking Tray 2; enjoy showing the gate agent a ticket that says "PAPER JAM."

The grudge is physical and repeated: the passenger keeps yanking Tray 2. The 5:40 boarding pass puts that grudge at an urgent moment, and the punchline is earned by the jam itself: the passenger must show a gate agent the printer's blunt "PAPER JAM" excuse printed on the pass.

## Run

Requires Python 3. The program uses only the standard library and needs no network or external data.

```sh
python3 main.py
```

By default it creates `/output/entry.txt`. Set `OUTPUT_DIR` to write elsewhere, for example:

```sh
OUTPUT_DIR=/tmp/printer-output python3 main.py
```

## Design process

I drafted 40 distinct candidate lines in `work/candidates.md` and counted each against the 160-character cap. Each was scored from 1 to 5 on the five judging dimensions: first-person printer excuse, concrete petty detail, specific machine grudge, late punchline, and avoiding generic phrasing. Five candidates were shortlisted for different scene-and-punchline combinations.

The initial deposition/LaserJet candidate passed its first output test, but review found that “reliable” was a weak reason for a printer's grudge and the deadline was too indirect. A later review also rejected an airport-security shoe-removal joke as unearned and vague. The final revision keeps the boarding-pass scene, sharpens the specific tray abuse to yanking Tray 2, and makes the payoff the printer's own PAPER JAM error on the pass. The shortlist weighed this scene against an apology, a performance review, a warranty claim, and an acknowledgments-page credit dispute.

## Validation results

Ran the revised entrypoint twice with Python's isolated flags (`python3 -P -s main.py`) and separate `OUTPUT_DIR` locations. Both runs produced byte-identical UTF-8 output. The output is nonblank, exactly one line, has no surrounding quotation marks, and is **132 characters** (within the 160-character maximum). No kit CLI grading, submission, bundle, or check commands were run.
