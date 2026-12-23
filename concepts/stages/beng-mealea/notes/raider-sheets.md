# The three raiders' own sheets: what the code plays, and the lines to change

Their sheets are in and the code plays them. A strip a sheet lacks falls back to `attack` (to `walk` in the
air), so a new one may come in parts.

Units: **s** = sheet pixel, **w** = world pixel, 2 s = 1 w. A tick is 1/60 s. `attack 9/4` is a strip of
9 frames whose frame 4 is the blow: the frames before it share the wind-up evenly, it holds while the
blow is out, the rest share the recovery. "Ahead" is to the right of the feet point, as every sheet
faces right.

## The rows, in this order

| Raider     | Strips                                                                 | Frame, feet                                                              |
| ---------- | ---------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| `vaulter`  | `idle 4, walk 8, attack 9/4, hurt 4, ko 9, vault 14/11, hop 2, rise 2` | 216 x 212, feet (116, 118): 94 s under his feet for the pole he hangs on |
| `sawyer`   | `idle 4, walk 8, attack 9/4, hurt 4, ko 9, saw 8, rise 2`              | 160 x 104, feet (72, 100)                                                |
| `thornman` | `idle 4, walk 8, attack 9/5, hurt 4, ko 9, fall 9, rise 3`             | 160 x 104, feet (72, 100)                                                |

Another frame size is fine, as long as the feet point goes into the table of sprites with it. Raiders are
not scaled: what is drawn is what is seen.

## What every raider has

| Strip    | Ticks a frame                                                                 | Shows                                                                                                         |
| -------- | ----------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| `idle` 4 | 9, loops                                                                      | the ready stance, one breath                                                                                  |
| `walk` 8 | 6, loops; backwards as he backs off                                           | the run, or the plod                                                                                          |
| `hurt` 4 | 4, holds the last                                                             | 0 struck, 1 to 3 finding his feet                                                                             |
| `ko` 9   | 1 to 4 by his speed in the air (up fast, up, down, down fast); 5 to 8, 4 each | 0 stands, 1 to 4 thrown backward, 5 to 8 lands on his back and lies; 8 back to 5, 10 ticks, is his getting up |

Two things only these three sheets have (`heap-sheets.js`, read by `enemy-animation.js`), so that no older raider plays
otherwise: `rise`, the crouches the last 6 of the 16 ticks of getting up show, and `springFrame: 2`, the first frame of `ko` his body goes back to as it springs once from the floor.

- **`rise`** of the Vaulter and the Sawyer: 0 sat up on one hand and one knee, 3 ticks, the pole's end or the saw's tip
  still on the floor; 1 is `vault` 13 or `saw` 0 again, which costs nothing on the packed sheet.
- **`rise`** of the Thorn Bearer, 2 ticks each: 0 on one knee, the hurdle at 55 degrees across his chest; 1 pushing it,
  at 25; 2 is `attack` 3 again.

A blow's light in the air is drawn into its frame (the Vaulter's streaks and the Sawyer's arc, frame 4 alone, and the
Thorn Bearer's streaks from between the thorns, frame 5 alone, and the dust his hind foot kicks up, 5 and 6), so
the three types say `ownSmear: true` in `heap-raiders.js`: the code then draws no smear of its own over them.

## The Pole Vaulter

- **`attack`** is `farJab`, 30 + 4 + 24 ticks: 0 stance; 1 to 3 the pole drawn far back and he
  after it, on to his hind leg, 3 the deepest, 7 or 8 ticks each; **4 the jab**, 4 ticks: the pole level, its tip **80 s ahead**, 28 to 46 s over the floor; 5 to 8
  back to the stance, 6 ticks each.
- **`vault`** is played by both his vaults. He is in the air for 34 ticks, at most 87 s up. The two times
  are the ticks each frame begins at:

  | Frame  | Shows                                                      | `vaultIn` | `poleHop` | His feet over the floor |
  | ------ | ---------------------------------------------------------- | --------- | --------- | ----------------------- |
  | 0      | the pole's nose put down ahead, knees bent                 | 0         | 0         | 0                       |
  | 1      | its foot planted 35 s ahead, body coiled                   | 6         | 4         | 0                       |
  | 2      | flung off his toes, arms long, the pole bowed ahead of him | 12        | 8         | 0, rising to 20 s       |
  | 3      | knees to his chest, leaning back, the pole still bowed     | 14        | 10        | 20 to 43 s              |
  | 4      | the pole straight again, his legs swinging up past it      | 17        | 13        | 43 to 62 s              |
  | 5      | near its end, his legs ahead of him                        | 20        | 16        | 62 to 76 s              |
  | 6      | tipping over it, feet highest, on one straight arm         | 23        | 19        | 76 to 83 s              |
  | 7      | over the top, level on his back                            | 26        | 22        | 83 to 87 s              |
  | 8      | past it, the pole off the floor and trailing after him     | 29        | 25        | 87 to 80 s              |
  | 9      | hips down and knees in, the pole on its way over his head  | 34        | 30        | 80 to 63 s              |
  | 10     | dropping, legs under him, the pole up over his head        | 39        | 35        | 63 s, falling to 0      |
  | **11** | lands in a deep crouch: the blow of `vaultIn`, for 6 ticks | 46        | 42        | 0                       |
  | 12     | still crouched: the moment to catch him                    | 56        | 49        | 0                       |
  | 13     | rising into the stance                                     | 68        | 55        | 0                       |

- In frames 1 to 7 the pole's foot stays on one spot of the road: each frame has it where the spot is at its middle
  tick, for a hop of 92 w, so it is 3 w off that at most, and up to 5 in 3, as he goes up fastest. His head and his chest rise in every frame up to 7. The pole leans about 16, 21
  and 45 degrees in 6 to 8.
- **He keeps the pole at a family of angles**: aslant at 60 degrees with its end between his feet in `idle`, `attack` 0
  and 8 and `hurt` 3, nose up at 21 to 23 degrees in `walk` and `attack` 1 and 7.
- **His pole and the Sawyer's saw stay in one hand through `ko` 0 to 4**, at 10 to 30 degrees from 2 on: as he
  springs once from the floor the code plays 2, 3, 4 again, so a weapon turning over in the air would run backwards.
- **His head goes back by steps**: about 45 degrees in `hurt` 0 and 1 and `ko` 0 and 1, 65 in `ko` 2, 80 in 3, flat from
  4 on. Up to `ko` 3 his crop falls over the krama on to his brow, or he looks bald, his eye is shut and his mouth open.
  In 2 and 3 his far arm is flung up ahead of his face with ground between the two, and his near one lies low, so
  neither covers it.
- **`hop` 2**: 0 going up, knees tucked, the pole held level; 1 coming down.
- He flies the way he faces: a vault back over a breach is the same strip, turned round.

## The Sawyer

- **`attack`** is `sawHack`, 32 + 5 + 34 ticks: 0 stance; 1 to 3 the saw heaved up behind his head, 8 ticks
  each (the tell: high and still on 3); **4 hacked down**, 5 ticks, the blade's end **60 to 68 s ahead**; 5
  to 8 dragging it back, 8 or 9 ticks each. No blow stops him in 0 to 4.
- **`saw` 8** is `sawPost`: 0 goes down on one knee (8 ticks), 1 sets the blade (8); **2 to 5 loop, 5 ticks
  each, for 150 ticks**: 2 pushing, 3 pushed far out, 4 drawing, 5 drawn back to his hip; 6 lifts the
  blade out (7), 7 rises (7). He kneels on the bank beside the span, whose boards are level with his feet:
  the teeth should meet the **floor line 24 to 36 s ahead** of his feet point, where the code cuts the
  board, throws the dust and sounds a rasp as frame 2 begins. Draw no post, no dust and no span.
- He keeps the saw in every frame, and through `ko` 0 to 6 his near hand stays closed on it: in 5 it is 3 s off the floor
  before his legs, in 6 it slaps down flat, in 7 and 8 it lies there under his open hand. Only the far arm is flung up.
- He walks with it hanging from both hands, 20 to 29 degrees down and ahead, teeth down, his near hand within 1 s of where
  it is in `idle`: as he stops only the blade comes up. In `walk` his shoulders turn 1 s against his hips; the blade's end,
  the hat and the hammer come a frame late. The end rides high over the near leg's step (0 to 3) and low over the far leg's
  (4 to 7), so no two frames are alike above the belt.

## The Thorn Bearer

- The hurdle stands before him in `idle`, `walk`, `attack` and `hurt`, its middle **26 s ahead** of his
  feet, its foot on the floor or just off it: when he falls the code leaves it standing right there.
- In `idle` the hurdle gives by 1 s above its upper rope, a frame after his chest, and the ends of his krama, his kilt's hem and
  his club follow as late.
- In `walk` foot, hurdle and weight come down in 0 and 4; the hurdle's top rolls on by 1 s in 1 and 5 and comes back to
  him in 3 and 7 as its foot swings ahead by 1 s, 3 degrees in all, stepped behind its two ropes so the canes stay
  whole. The thorns bend a frame late, his head sinks after his chest and leans with the hurdle's top, so his face keeps
  clear of the canes by the same 3 s, and his near elbow gives by 1 s as he hauls (`bm_raider_thornman_walk.py`).
- **`walk`** also plays on the spot, forward, while he shuffles round to a hero behind him (44 ticks): small
  heavy steps.
- **`attack`** is `thornShove`, 30 + 5 + 26 ticks: 0 stance; 1 to 4 the hurdle pulled in to his chest, weight
  on the back foot, 6 ticks each; **5 the shove** at full arm's length, the thorns' tips **50 to 54 s
  ahead**, 5 ticks, while he slides 20 s forward, his head back between his shoulders with the glare and the bared teeth
  clear of the canes, and the light 6 to 8 s past the thorns; 6 to 8 back behind it, 9 ticks each.
- His hood never has a colour of his face, or he looks bald: `tan_shade` with a little `tan` at the upper left, one brown
  seam and a dark edge round the face.
- His kilt is one drawing (`bm_raider_thornman_kilt.py`), 25 s by 15 s in every frame he stands in; only its hem follows
  his legs.
- **`ko` 9: without the hurdle** from frame 1 on. The code leaves it standing, or bursts it, that very tick, and draws
  it after the crates, as he stood before them (`drawLeftHurdles` in `lake-props.js`). In 3 and 4 his club swings out
  behind his hip, half hidden by it (`bm_raider_thornman_thrown.py`): hung before his belly it was a third leg.
- **`fall` 9: the same nine poses with the hurdle in his arms**, for a blow that throws him and does not
  finish him. Without this row he is thrown on `ko`, his hurdle gone and back again.

## Props that go with them (`src/data/heap-prop-sprites.js`)

In already: `bmThornFence` (whole, half broken, stumps) and the old spans, one alone in three lights
(`bmOldSpan`, `scenes`: whole, cracked, breaking, its boards lying) and runs of two and three (`runs`, eight
frames a place, then the boards lying). A plank takes the sheet of its zone's scene, or of the run it is in,
by itself. The cut, the bar that fills and the trembling are drawn by code over the first frame.

`bmHurdle`, 3 frames: as he leaves it, snapped by a blow, broken down; turned the way he faced. The first is the
hurdle of his sheet pixel for pixel (`density: 2`), set down where he held it, so nothing changes as he falls.
`bm_raider_left_hurdle.py` writes it; run it again when his hurdle changes.

## When a sheet is drawn anew

1. The grid PNG goes to `assets/sprites/enemies/<id>.png`. Another frame size, feet point or strip changes its
   line in `src/data/enemies/heap-sheets.js`:

   ```js
   const VAULTER = { frameWidth: 216, frameHeight: 212, feetX: 116, feetY: 118 };
   const WORKING_RAIDER = { frameWidth: 160, frameHeight: 104, feetX: 72, feetY: 100 };
   ```

2. `bm_raider_pack.py` (in `../scripts`, Node on the path) writes `packed/<id>.png` and
   `src/data/enemies/atlas/<id>.js` of these three and leaves the others alone.
3. `npx vitest run heap-raiders heap-props enemy-atlas enemy-sprites lake-sprites enemy-sheet`. The packed
   Vaulter is 20.41 % painted, his pole being long and aslant: `enemy-sheet-memory.test.js` asks 20 % of him, and
   25 % of everyone else.

If a drawing wants other times, they are `frameAt` (the tick each frame begins) and `loopFrames` in
`src/data/enemies/moves/heap-moves.js`. The blows themselves are `frames` and `hitbox` there, and those are
tuned.
