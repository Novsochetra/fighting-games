# The hand repairs of mermaid, prow and animals, checked by a second pair of eyes (judge A)

Paths are under the game's `assets/`; `dress/`, `fx/` and `ride/` under `assets/backdrops/neak-pean/`. Before, by the artist, and as it is now: `polish-check-mermaid.jpg`. Every changed picture was
compared before and after, enlarged and at game size; the Edge, the Gallop, the Causeway, both rides and the mermaid's fight were
filmed and walked in the running game. Most of the work holds. No frame jumps, and nothing was lifted.

## Better

- `sprites/enemies/maiden.png`: faces with an eye and a brow, silk that is quiet, scales in rows, no red crumbs in the hands. She reads
  as painted and matte before the temple.
- `sprites/fx/isleDeep.png`, `maidenTurn.png`: one clear head, a hand with fingers. `isleBreach.png`: calmer stones.
- `sprites/enemies/prow.png`: kerchief, face and eye in nearly every pose, legs that can be read, one board with calm bands. The cracked
  and split boards join.
- `sprites/lake/`: `np-rower`, `np-hat-man`, `np-elder` (no green in the arms), `np-pole-boy` (bamboo, no ruler line), `np-climb`,
  `np-gift` and `np-marigolds` (flowers, not glowing noise), `np-raft-lamp`, `np-fish`, `np-leap-fish`. The rafts of `sprites/boats/`.
- The carp of the well (`ride/np-carp-*`): gold, not neon; eye, scales and gill. They leap well in the running game.
- Egrets: eye, dark legs, whole heads; the body keeps its place as they fly. Kingfisher, frogs, hens, squirrel, turtle, swallows clearer.

## Worse, and mended

- `sprites/enemies/maiden.png`, 4044 pixels:
  - the new cut had put black, brown and skin crumbs in the fins and their outline. The painter's reds and golds are back.
  - green skirt cloth had turned gold, brown or skin (worst leap 4 and 5, dive 2, slap 5, dance 1 and 6). Green again.
  - about 80 single black dots in the red silk are gone.
  - fingers were a checkerboard (rest 0, end 1, 2 and 6), brown (slap 7) or black (end 3). They part now. Hands of push 4, dive 1,
    call 0 and leap 1 too.
  - end 8 had been given an open mouth with teeth where the painter had closed lips. Closed again. Rise 0 and dance 9: brow, lash, eye.
- `sprites/boats/np-log-raft-break.png`, `np-log-raft-wreck.png`: the hanging weed had turned brown while the whole raft's stays olive,
  so it changed colour as the raft broke. Olive again.

Mended too, an old fault the repair had left: `sprites/lake/np-buffalo.png` was smooth with a shiny patch, plastic beside
`np-buffalo-turn.png`. The turned one's own hide, tone by tone, now lies on his flank in all four frames, in the colours he had.

## Worse, and left

- `fx/air-leap-up`: a little of the tail's fork is lost under a heavy outline. It cannot be seen at game size.
- `sprites/boats/np-log-raft.png`: the clay pot is a touch smoother. It still belongs.

## Still bad

- `sprites/enemies/maiden.png`, slap 0 and 1: only the new cut, a weaker face than the frames after it. New painting (`m-slap-d`).
- The same sheet, crown in bolts, push, call, slap, leap and dance: loose gold blotches, where idle, rest and end have carved tiers. The
  crown changes its pattern between strips. By hand.
- The same sheet, trunk in the idle: the scales read a little as checkered noise. By hand.
- The same sheet, dance on the paving: the small red fin is a bright red spot at the waterline, right of her trunk. Tone.
- `sprites/enemies/prow.png`, the walk: only cleaned, the steps are as they were. New painting (`prow-walk-c`).
- The same sheet, hurt 0 and 1, ko 0: the thrown-back head has no clear eye. By hand.
- `fx/air-egret-mid-stand-*`, at the start of the Edge (0:0, screen 85, 315): he stands in the far paddies, as white and as large as
  the egret on the stair, so he seems to stand on air. Tone.
- `dress/frog-*` on the Edge (0:900, 0:1050): lime green, half hidden under a jar. Take out, or move and tone.
- `dress/hen-*` by the gate (0:1020, 0:1050): she loses her head behind the deck's post. Take out, or move her a few pixels left.
- `sprites/lake/np-gold.png`, the mermaid gliding beside the raft (Gallop): hair is one flat green shape, a green band on the crown;
  with the bed's reflections over her she is muddy. By hand.
- `sprites/fx/maidenCarp.png`: another, darker hand than the mended carp. New painting (`m-carp`).
- `sprites/lake/np-boy.png`: not touched. New painting (`gallop-boy-small`).
- The tow rope over the buffalo's flank (Gallop, as he comes in at the left): a stiff two-tone dashed line that stops at his chest in
  the open air. By hand.

## Checked

- `np_touch.py check`: nothing missing. `packed/maiden.png` is still 1498 x 364; no other packed sheet changed. The packed prow did not grow.
- `maiden`, `prow-raider`, `lake-sprites`, `lake-life` and `enemy-sprites` unit files pass. No code was changed.
- After the last mends only the ending and the buffalo were filmed again; slap 7 and rest 0 were looked at enlarged, not in the fight.
