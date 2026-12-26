# The Prow Bearer (raider type `prow`)

Every picture of him is a whole pose ChatGPT painted (`chatgpt/rework/p-*.png`). The scripts cut, size, place and pack; none
draws, turns or bends any of him, and nothing on him is drawn by hand: the repairs of 2026-12-26 are taken out again (the owner's
rule). Painting, hand-drawn sheet and the sheet of now side by side, with two screens: `round5/own-prow.jpg`; why this cut and not
the older one: `round5/own-prow-choice.png`.

## Files (under `apps/web/games/steel-and-dust-2/` unless they begin `concepts/`)

- Art: `assets/sprites/enemies/prow.png`, `packed/prow.png`, `src/data/enemies/atlas/prow*.js`
- Type and strips: `src/data/enemies/types/prow-raiders.js` (`PROW_SHEET_STRIPS`); frame, anchor, pace and his look without the
  board (`looks.bare`) or with a worn one (`looks.worn`): `src/data/enemies/neak-pean-sheets.js`
- Moves: `src/data/enemies/moves/prow-moves.js` (which frame at which tick; where he puts a foot down in his charge and drags the board)
- What flies off him: `src/data/gear-pieces.js`, `src/sim/fx/{loose-gear,kept-gear,beside-bearer}.js`
- Tests: `test/unit/data/prow-raider`, `test/unit/sim/prow-{board,beats,board-wear}`, `test/unit/sim/fx/loose-gear`,
  `test/unit/render/fighters/board-cracks`, `test/integration/sim/prow-raider`

## Sizes and anchors

160x118 frames, feet at x 72, y 110, two sheet px to a world px, 40 inks in all, taken from the paintings, hard edges. The board is 68 sheet px long in
every pose; that fixes the size each picture is cut at (`STEP` numbers in `np_prow_poses.py`), and his head comes out alike.
His type keeps `scale` 1.12: raiders are drawn at 1 whatever it says (only bosses are drawn by it), so it never touched his
pixels, only his boxes.

| With the board                                                                                  | Whatever its wear                                                    | Without it (`bare-…`)                            |
| ----------------------------------------------------------------------------------------------- | -------------------------------------------------------------------- | ------------------------------------------------ |
| idle 4, walk 8, attack 9 (blow 5), hurt 4, worn-hop 3, worn-rush 10, getup 7, block 3, loose 10 | turn 1, reel 2, dead 7, hop 3, rush 10, oar 9, halfHigh 7, halfLow 9 | idle 4, walk 5, attack 9, hurt 4, hop 3, getup 5 |

The first column comes twice more as `cracked-…` and `split-…`: the painter's worn board, laid over the whole one of each pose.
Two frames wear none, `getup` 3 (he lifts the board aslant) and `loose` 4 (its back). Where the worn board is narrower than the whole
one the darkest ink fills the gap (24 to 53 of about 990 px); no crack is drawn.
The packer keeps equal pieces once, so they cost little: packed he is 1.6 MB in memory.

## How he fights

- A blow from the front stops on the board while he stands, walks or charges. It cracks at two light blows, is nearly split at
  four, and breaks at the sixth.
- **Once broken it is gone for good (the owner said yes on 2026-12-26: do not bring it back).** Before, it came back split. Its two halves fly (they float on water), he reels, takes
  the paddle in both hands and fights on with the bare poses: no guard, no charge (`bereft` in his type). Every number is as it was.
- Paddle Swing: the paddle stands behind his head from tick 11 to 28 (the tell), comes up at 28, over at 32, strikes at 34, is low at 39.
- Board Charge: crouch and shake, then two strides with man and board leaning into the run: a foot down at 32, 44 and 56 (dust), the
  board's end dragged between (grit), a skid on his heels.
- A leap: he pushes off, flies with his feet tucked up, lands low for 9 ticks (`landsFor`) and only then goes on.
- Knocked down or knocked out he falls bare: board and paddle fly off, each turning through the painted views of `p-board-c` and
  `p-board`, never by turning one picture. They stop turning as their lowest corner strikes, and the board is laid down over two
  drawings. Knocked down alive they come to rest where the painted get-up takes them up again (`kept-gear.js`).

## He and the other raiders of this road (round 5, 2026-12-26)

The numbers are in `src/data/missions/specs/25-neak-pean-crew.js`, each rule is one small file in `src/sim/brains/enemy/`, and no other road
asks for them. Pictures: `round5/after-raiders.jpg`; how it plays: `played-2.md`.

- **First met alone.** Edge, second wave: he comes over the tree bank by himself, sets his board down and stands behind it for two seconds
  (`alone`, `braces: 120`; `braced.js`). The wave before him has to be down, and the next waits for him.
- **Last of a wave he comes out.** While others stand he bides his time. Alone, he keeps up with the hero, does not step back, and swings
  after 36 ticks at most, and the swing bares him (`lastWaits`, `last-one.js`). So he holds no ride up from behind his board.
- **They come down.** A hero further under a raider than 12 px, and nearer beside him than 60 (130 for one who throws), for 90 ticks: he drops
  through the platform or leaps off the ledge (`come-down.js`). It is 12 and not the 40 first asked for: a tread too high to strike from counts too.
- **No twins.** The later of two of a kind within 24 px walks off and gives up his turn (`twins.js`); every raider starts on another
  frame (`sim/stage/crew.js`); nobody walks on the spot against a wall (`face-stop.js`).
- **Inside the picture.** Raiders stay 60 px off the end of the Edge, the Pools and the Conduit, 92 off the Causeway's, and 60 off the left of the last
  screen, the hero 24 more (`keepsIn`). One who walks in from outside comes on until he is in (`come-in.js`); once in, no blow throws him out again.
- **Divers dive.** Swept off his feet by deep water, a diver goes under and comes up at the nearest place after 90 ticks, as hurt as he was.
- **Who comes.** Poler, oarsman, diver and he on every zone. Assassin and Red Cutter only on the Gallop, three waves with a slinger or a cutter
  (Gallop 2 and 3, Conduit 1), two with a bomber (Causeway 3, Pools 2).
- **What they throw.** The bomber's pot and fire are Preah Khan's painted ones (`pkPot`, `pkFlame`, `pkEmber`); a flame stands only where there is floor,
  so the fire ends with its ledge, and what falls past it burns on the ground below. The knife is `rework/np-knife-turn.png`, its eight
  painted turns cut plainly (`np_crew_knife.py`), 25 world px long, bright steel.
- **The divers' reeds.** `np_crew_reed.py` cuts three stalks from `rework/np-reed-tell.png`: hollow, bent, with a dry blade. `sim/hazards/reeds.js`
  gives them out along the road, so no two at one basin are alike, and shows one reed for a wave until the wave is called; the others then come up.

## Who strikes and who waits (round 6, 2026-12-27)

The numbers are in `25-neak-pean-crew.js` (`turns`, `line`, `flanks`, `apart`, `boardApart`, `plainBlows`); only this mission has them.

- **A turn to strike** goes to one within 96 px and on the hero's level, is taken back after 90 ticks without a blow or when the hero changes
  level (`turns.js`). Two at once at most. The slinger and the bomber need none: they throw on a clock of their own, 150 ticks.
- **Who waits stands in a line** on each side of the hero (`line-order.js`, `line.js`): 64 px off, 27 behind each other, 32 behind a board, and
  the side comes on and draws back in turns. A light one with all others on his side leaps over the hero (`flank.js`).
- **Nobody in another**: 24 px, 30 beside the Prow Bearer (`separate.js`).
- **Up and down**: nobody leaps up to where one like him stands (`climb.js`); one with no room behind him comes down sooner (`comesDown.hemmed`,
  `come-down.js`); one who leaps out of hiding while two strike only lands (`leap-down.js`).
- Measured on a hero who stands still, before and after, and on one who fights: `round6/mended-raiders.md`.

Tests: `test/integration/sim/river-crew{,-waves,-last,-turns}`, `road-pot-fire`, `test/unit/sim/brains/{turns,line,flank,climb-crew}`, `test/unit/sim/leap-down`, `test/unit/render/fx/{road-shots,lurkers}`.

## Scripts (`concepts/stages/neak-pean/scripts/`)

- `np_prow_cut.py`: one pose out of a painting, at its size; `np_prow_start.py`: where its cells begin, so that his pupil fills one;
  `np_prow_poses.py`: the table of all poses; `np_prow_inks.py`: his colours
- `np_prow_board.py`: the one upright board of every pose, and its worn stages
- `np_prow_strips.py`: which pose is which frame, and what lies beside it; `np_prow.py`: the sheet

      cd concepts/stages/neak-pean/scripts && ~/flux3-env/bin/python -B np_prow.py
      cd ../../../.. && ~/flux3-env/bin/python tools/pack_enemy_sheets.py prow   # node 22 in PATH

`np_prow.py --look <folder>` writes a trial sheet there instead of the game's.

## Open

- His walk is `p-walk-c`, eight painted steps at 9 ticks each (`pace` in `neak-pean-sheets.js`): the foot he stands on keeps its place within
  one world px. Without the board he still walks at 6.
- Faces of the skid and some bare poses have a brow but no clear eye: `p-rush`, `p-guard` and `p-bare-b` were painted finer than the
  sheet. The cure is new paintings in the size of `p-rush-b`, never a drawn eye.
- With a cracked board he still leaps and charges with it upright: no worn board was painted leaning.
- The two halves and the crack rows have no picture of a half broken lengthwise; the board always breaks across.
- Nobody has fought him with a pad yet; the films are scripted scenes in the real game.
