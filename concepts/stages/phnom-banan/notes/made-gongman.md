# The Gong Bearer (gongman)

Type `gongman` (`types/gong-bearer.js`): hp 88, speed 0.46, range 24, scale 1.12 (boxes), shield with
a top at 18, slow to turn (20 ticks).

## Sheet

`assets/sprites/enemies/gongman.png` (+ `packed/`, `data/enemies/atlas/gongman.js`): 160x96 frames,
feet at (72, 92), 66 px tall standing (prow 66, oarsman 65), sixteen colours. Strips: idle 4, walk 8,
attack 9 (strike 5), hurt 4, ko 9, hop 2, push 8 (strike 3), beat 12 (strokes 2, 5, 8), getup 3,
block 2, turn 1.

Make it again (all from `chatgpt/gongman-move.png` and `gongman-fight.png`):

    cd concepts/stages/phnom-banan/scripts && ~/flux3-env/bin/python pb_gongman.py
    ~/flux3-env/bin/python tools/pack_enemy_sheets.py gongman      # from the repo root

Every pixel and the colour set come from the user's Pixelize: `pb_raider_poses.py` cuts, turns and
moves whole painted parts at the painting's size, `pb_raider_sheet.py` runs all poses of a raider
through Pixelize in one go and stands them in the cells. Nothing is drawn.

## How he plays

- Light blows (under 12 damage) from the front ring off the gong while he stands, walks or shoves:
  bronze ring and sparks, `gongRing`. Behind, from a jump over 18 px, a heavy, launching or low blow,
  or while he swings or beats: through.
- Up close (20 px) the shove `gongShove` (push strip), else the overhead `gongSwing` (40 ticks of tell).
- 60 to 200 px off, every 7 to 10 s, `gongBeat`: strokes at ticks 36, 68, 102, each louder with a wider
  ring. The third calls `callBatStream(game)`; where no bats live the other raiders walk 1.5 times as
  fast for 3 s. A stagger ends the move, so the strokes after it never sound. One beats at a time.

Game code: `brains/enemy/gong-bearer.js`, `bosses/gong-cues.js`, `fx/gong-ring.js`,
`render/fx/sound-ring.js`, `data/gong-bearer.js` (numbers), `art/gong-colors.js`,
`audio/live/gong-sounds.js`, `moves/gong-moves.js`. Tests: `gong-bearer.test.js` in unit/data,
unit/sim and integration/sim. Shared edits: `changed-shared-files.md`.

## Weak

- His shield follows the engine's rule, so a blow of 12 damage or more breaks through the gong.
- The painted walk is a shuffle: four poses, each shown twice.
- The thrown frames are one painted pose turned. The blow is the painted lunge with the painted mallet
  in the near fist, the gong hung low, partly behind his legs.
- The third stroke's shout uses the painted "struck" pose (head thrown back).
- The stair zone's spec writes no `batStream` yet, so his third stroke there only calls the raiders
  on. The direction wants one flurry over the gold sky: `batStream: { sky: true }` in
  `specs/26-phnom-banan-stair.js` should give it (its owner's edit; not tried).

## State of the checks (when this was written)

The gong tests, `enemy-atlas`, `enemy-sprites`, `missions`, `enemy-animation` and the `enemies`
integration test passed, and ESLint on my own files. Failing, from the whole team's work:
`moves` and `live-sounds` (the bat boss's names not listed), `phnom-banan` (buffalo pictures),
`enemy-sheets-per-mission` (a Neak Pean picture missing) and `enemy-sheet-memory` (76 MB of a 64 MB
limit; his sheet is 0.73 MB of it). Over ESLint's limits with everyone's lines, mine two each:
`enemy-sprites.js`, `move-cues.js` (150 lines) and `thinkEnemy` (complexity 11): they need splitting.
