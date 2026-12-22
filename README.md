# printer-jam-excuse
[![make.fun · u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/cafor01/printer-jam-excuse/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c-printer-jam-excuse)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/cafor01/printer-jam-excuse/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c-printer-jam-excuse)

## What it does

`main.py` writes one fixed, original printer excuse to `entry.txt` in the output directory. The artifact is a single English line, in first-person printer voice, and stays within the competition's 160-character limit.

> I jammed your 5:40 boarding pass again because you keep kicking Tray 2; enjoy being told to remove your shoes by a bigger machine.

The tray gives the machine a recurring, physical grudge; the 5:40 boarding pass makes the timing immediate. The last clause flips the passenger's abuse of one machine into submission to a larger one. The shoe-removal instruction is a comic airport-security image, not a claim that printers issue security orders.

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

The initial deposition/LaserJet candidate passed its first output test, but review found that “reliable” was a weak reason for a printer's grudge and the deadline was too indirect. The final revision uses the concrete history of someone kicking Tray 2, puts a boarding pass at risk at 5:40, and lets the punchline land in the second half. The shortlist weighed this scene against an apology, a performance review, a warranty claim, and an acknowledgments-page credit dispute.

## Validation results

Ran the entrypoint twice with Python's isolated flags (`python3 -P -s main.py`) and separate `OUTPUT_DIR` locations. Both runs produced byte-identical UTF-8 output. The output is nonblank, exactly one line, has no surrounding quotation marks, and is **130 characters** (within the 160-character maximum). No kit CLI grading, submission, bundle, or check commands were run.
