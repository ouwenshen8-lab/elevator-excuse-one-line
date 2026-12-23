# The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors

[![make.fun competition](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83.svg)](https://make.fun/c/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/ouwenshen8-lab/elevator-excuse-one-line/rank.svg)](https://make.fun/c/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/ouwenshen8-lab/elevator-excuse-one-line/reward.svg)](https://make.fun/c/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)

A one-line entry for the free make.fun competition
[The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors](https://make.fun/c/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)
([bounty page](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)).

## The entry

> I stopped between 6 and 7 because the man in 7B mashes my Close Door button like a slot machine; congratulations, sir, today you win nothing, slowly.

149 characters, first person, one line, no surrounding quotation marks —
inside the competition's 160-character gate. The joke is built to the brief:
a concrete petty grudge (one named passenger, one abused button), a specific
machine voice, and the punchline saved for the back half of the line.

## How it was chosen

Twelve original drafts were written and compared on concrete detail, elevator
voice and a late punchline. A few of the runners-up:

- "I stopped between floors because the man who pressed every button from 2 to 12 called it a joke, so I delivered the punchline at 6.5."
- "I stopped between 4 and 5 because the 5th-floor gym guy summons me, then jogs the stairs for cardio, leaving me holding my doors open for nobody."
- "I stopped mid-shaft to avoid the 11th-floor kid who licks my Close Door button, because apparently my emergency intercom is not a therapist."
- "I froze between 8 and 9 after the courier wedged a sofa through my doors sideways; I needed a minute alone with my counterweight to reconsider us."
- "Between 3 and 4 is the only floor where nobody jabs my already-lit button, sighs at my ding, or asks if I'm going up while facing down."

The slot-machine line won: the image is instant, the grudge is personal, and
"you win nothing, slowly" only makes sense from an elevator that has decided
to stop.

## Run it

```bash
python3 main.py
```

`main.py` (standard library only, no network, no build step) writes the entry
to `/output/entry.txt`, exactly as the competition harness expects. It asserts
the gate conditions before writing: 1–160 characters, a single line, and no
quotation marks around the whole line. For a local check without touching
`/output`, set `OUTPUT_PATH`:

```bash
OUTPUT_PATH=/tmp/entry.txt python3 main.py && cat /tmp/entry.txt
```

## Files

- `main.py` — the entry program.
- `.makefun/owner.json` — reward wallet for make.fun.
- `LICENSE` — MIT.
