# Enemy sprites

Thirty-five enemies. Thirty-two were designed and animated with PixelLab; the two temple bosses
and the Scorpion Queen were drawn new by an image model (Boss kits, below), the temple bosses having first been recolors of two of them. The first sixteen came from one batch of 64×64 side-view concepts
(`concepts/enemies/` at the repo root, `01` to `16`), and their three bosses were redrawn at 96×96
first. The thirteen added with the missions (`17` to `29`: seven bosses at 96×96, six raiders at
64×64) were drawn with Create Image (Pro), styled after the first batch.

Each strip is a PixMiniMax animation of the concept, facing right, generated on a frame the size of
the sheet's frame with the concept standing on the feet line, so the strips need no resizing. Every
strip but `ko` is pinned back to the concept's feet where the model drifted, and the sheets are
indexed PNGs.

Each PNG holds one enemy, one row per strip. `src/data/enemies/enemy-sprites.js` gives the frame size,
the feet position and each strip's row, frame count and strike frame:

| Strip    | Frames | What it shows                                                        |
| -------- | ------ | -------------------------------------------------------------------- |
| `idle`   | 4      | breathing loop                                                       |
| `walk`   | 8      | walk loop                                                            |
| `attack` | 9      | frame 0 is the stance, then the wind-up, the strike and the recovery |
| `hurt`   | 4      | recoil and recover                                                   |
| `ko`     | 9      | 0 stands, 1-4 fly backward, 5-8 land and lie still                   |
| `lunge`  | 9      | Red Cutter only: crouch, then a running lunge                        |
| `slam`   | 9      | bosses: wind-up and a strike into the ground                         |
| `charge` | 8      | bosses: a running loop                                               |

Regular enemies use 128×80 frames with the feet at x=64, y=76; bosses use 192×112 with the feet at
x=96, y=108.

## Packed sheets

The game does not load these grid sheets: most of every cell is empty, and a browser keeps every
pixel of a sheet it draws, so the grid sheets would take 251 MB once unpacked (the Naga Raja's
alone 42 MB). It loads `packed/`, where each frame is cut to its paint with a clear pixel round it
and identical frames are kept once, in the sheet's own palette (40 MB for all 31). After changing a
sheet here, run

    python3 tools/pack_enemy_sheets.py

which rewrites `packed/` and `src/data/enemies/atlas/` (where each piece sits in its cell);
`test/unit/data/enemy-atlas.test.js` fails until you do. Hit splashes and flashes the model painted onto hurt and knock-out frames were removed.
Where a generated knock-out landed early or late, its frames were picked to fit the 1-4 / 5-8 split.

## Boss kits

A boss with a kit of its own (`docs/boss-kits.md`) has more rows under the seven above, one per move
of its own, named as the move is. Each plays on the move's own timeline (`frameAt`), so its strike
frame only has to lie inside the strip. A boulder or a mace held overhead does not fit a 192×112 frame, so `colossus.png` and `ironhorn.png`
have 192×160 frames with the feet at y = 156: their first seven rows are the old ones moved 48px down. The Cobra's tail laid
along the floor reaches past a 192px frame, so `cobra.png` has 256×112 frames with the feet at x = 128: its first seven rows
are the old ones moved 32px right. The Gnoll's club raised high in his leap does not fit either, so `gnoll.png` has 192×160 frames too, and so does `djinn.png`, for the storm over the Djinn's raised hands. The Queen's sting reaches far ahead and her tail stabs straight up as she
bursts out, so `queen.png` has 256×160 frames with the feet at x = 128, y = 156, and so does `furnace.png`, for the flail swung overhead and swept far along the floor, and `pharaoh.png`, for the sun over his staff and the staff thrust far ahead. They are drawn by an image model, then lifted off their
background, cut into frames, shrunk to the boss's idle height, stood on the feet line and folded
into the sheet's own palette.

All twelve boss sheets are then finished as pixel art, so they sit beside the raiders: a row the
image model drew came out a shrunk painting (some 250 colors, over half its pixels matching no
neighbour). Rows already drawn as pixel art (a few dozen colors, few lone pixels) are kept as they
are and their colors seed a small sheet palette; the other rows are mapped onto it (14 to 40 more
colors picked by k-means in Lab), grey left from a background is taken into the glow round it,
lone pixels close in color to their neighbours are merged into flat clusters, and the body gets a
one-pixel dark outline. Fire, glows, sparks and thin streaks keep their own colour to the edge: an
edge pixel mostly surrounded by glow is never outlined, the grey a background left round a glow
is dropped from its edge and recoloured inside it, and the charred lump the image model left in
the Furnace Knight's sweep along the road (`fireFlail` 6, behind his back foot) was cut out. His
flames (`attack`, `ko`, `slam`, `fireFlail`, `slagPot`, `meltdown`) were streaked with washed-out
white and peach where the image model blended a pale smear over its background: every such pixel
inside a flame, and the background grey left there, takes the colour of his own fire ramp for its
brightness (dark red to pale yellow, two steps darker on a flame's edge) before the sheet is
outlined, so the outline sees it as fire; `fx/lava.png` was burned the same way. A regression test keeps
every boss sheet under 100 colors with under 0.3 of its pixels alone.

| Sheet      | Rows added                                                                                       |
| ---------- | ------------------------------------------------------------------------------------------------ |
| `khan.png` | his `ko` and `slam` rows redrawn, his first sheet's being cut off at its edges; `warHorn` 8 (blows a ram's horn), `crescentDash` 10 (crouch, lunge, slash; redrawn, its blade was cut off at the right), `tempest` 12 (three low swings) |
| `colossus.png` | his `slam` row redrawn, his first sheet's having its raised fists cut off at the top; `boulderLob` 10 (tears up a boulder, hurls it), `spikeLine` 8 (a stomp), `landslide` 12 (pounds the ground twice, roars) |
| `ironhorn.png` | `hornRush` 10 (paws, runs, skids), `uppercut` 8, `dazed` 6 (a loop; the stars are `fx/stars.png`), `stampede` 12 (rears, stomps, runs, skids) |
| `cobra.png` | her `ko`, `slam` and `charge` rows redrawn, her first sheet's being cut off at its edges (her palette was full, so colors in her old rows less than 5 levels apart were merged to make room); `venomSpit` 8 (rears back, spits), `coilLash` 10 (whips the tail round and along the floor), `hypnoticGaze` 12 (rises, hood flared, eyes glowing and flashing, lunges) |
| `gnoll.png` | his `attack`, `ko` and `slam` rows redrawn, his first sheet's being cut off at its edges; `packCall` 8 (crouches, howls at the sky), `leapingMaul` 10 (crouches, leaps with the club overhead, smashes it down), `bloodFrenzy` 12 (hunches with red eyes, cackles, lunges; frame 8 is unused and left empty, see `docs/boss-kits.md`) |
| `djinn.png` | his `ko` and `slam` rows redrawn, his first sheet's being cut off at its edges (his palette was full, so colors in his old rows less than 5 levels apart were merged to make room); `thunderFist` 8 (fists crackling, a punch trailing lightning), `dustDevil` 8 (whips sand round himself, pushes it out), `eyeOfStorm` 12 (raises his arms into a storm, drives lightning down) |
| `furnace.png` | his `attack` (swipe), `ko` and `slam` rows redrawn too, his first sheet's being cut off at its edges (the `ko` row's last lying frame is used twice); `fireFlail` 10 (whirls the flail overhead, sweeps it along the floor), `slagPot` 8 (lifts a pot of slag over his head, hurls it; the flying pot was keyed out, it is `fx/slag.png`), `meltdown` 10 (opens the chest furnace, fires, blazes between lances, then red hot and cooling; the image's later beam frames were drawn over each other's bodies, so only the first firing frame is kept, its flame trimmed to a ragged tip, the blazing frame is used twice and the lances are `fx/beam.png`) |
| `pharaoh.png` | `mirage` 9 (raises the staff, dissolves into a spiral of gold sand, steps out of it crouched, stands; the copies pop on its frames 3-5), `scarabCarpet` 8 (raises the staff, thrusts it low, the orb pulsing; the scarabs are `fx/scarab.png`), `curseOfSun` 12 (raises the staff in gold ribbons, the sun over it pulsing, 4-7 a loop, then points the orb at the hero; 7 repeats 5, so the sun sways back over his staff rather than jumping as the loop starts again). His first seven rows were drawn again after his skill art by an image model (his skill frames and each old strip as the pose to follow), the frames shrunk to his stance height (80 pixels from head to soles), folded into the colors of his skill rows and stood on his feet line: by the middle of his feet, by his head in `walk` and `charge`. The `attack` 5 arc and the `slam` 5-7 burst are his old ones moved onto the new frames (the burst rising from the staff's foot, kept off the orb); `ko` 1-4 fly at the heights of his old fall and `ko` 8 repeats 7 |
| `ox.png` | his first seven rows set into the big frame (256×160) with their feet where they stood; `chainHook` 9 (swings the chain overhead and throws it, the hammer at his side; drags the hero in with the hammer held across him, raises it over his shoulder, the frame `execution` 1 is, and chops), `guardCounter` 8 (raises the hammer across his chest, 2-3 the held guard, 3 the same as 2 so the hammer never blinks away; the counter thrust, slams it down, stands), `execution` 12 (raises the hammer, spins with it, 4-6 a loop, leaps with it overhead, drives it into the road, wrenches it free). The image model drew his weapon as a hammer in some frames, a bearded or double-bitted axe in others and not at all in a few: every head was redrawn as the block hammer of his first rows, and the three rows were dropped a pixel onto his feet line. The fist and knee cut flat in `chainHook` 4-5 were rounded off, the slit keyed through his neck in `hurt` 0 was closed, the lying `ko` frames rest on the road, and the smear of his `attack` 5 ends in the hammer's head |
| `guardian.png` | all ten rows his own, drawn new (a mossy four-faced temple golem with gold veins), in 256×160 frames: the seven shared rows (his `attack` a straight punch, his `slam` both fists into the road) and `stoneGaze` 8 (eyes kindling and flaring), `figRoots` 8 (fists into the ground, gold-veined roots bursting round him), `fourFaces` 12 (raises his arms as gold climbs him from the feet, 4-5 a glowing loop, lowers them into prayer as the gold drains, stands), `crumble` 8 (falls to rubble; played back to reform). The image model drew each strip at its own size, place and idea of his body, so he jumped and changed as his moves began; the sheet was then reworked pixel by pixel round one stance (the old `stoneGaze` frame 0, moved to where his idle stood): every strip scaled and shifted onto it, every move starting and ending on that very frame, `idle` rebuilt from it (a 2px breath and a pulse of his veins), the `walk` given its upper body over the old legs with a heavy bob and swinging fists, the other strips' heads, fists and planted feet replaced by its own where they had drifted, and `fourFaces` 1-10 animated from it with PixMiniMax (the first draw had turned him into a slim figure) and gilded in code. Straight cuts of other frames' bodies, specks and smears were removed, and every frame was finished the same way: a contrast curve, his veins kindled, the silhouette tidied and a 1px dark outline. Folded into one 255-color palette (no color moved more than 10 levels) |
| `naga.png` | drawn new, not recolored, and half as fine again as the other sheets (`density` 1.5, so she stays sharp drawn big): all ten rows are hers, in 384×240 frames with the feet at x = 192, y = 236, each strip shrunk from the source images so its stance stands as tall as her idle (129 px) and laid over the frame before by its coil. Her `attack` (slash; the arc is in frame 4) and `slam` rows were redrawn body-only; `tidalCoil` 9 (leans back, rears up, crashes her coil flat, rises), `sevenHeads` 8 (fans her hoods, strikes forward in frames 4 and 5, in turn; in those two frames her face turns left), `rainbowNaga` 12 (raises her empty hand, rises with both arms up, 4-7 a loop, points her dagger, sags); the water, the orb and the spirits are `fx/` strips. Her five redrawn strips lost the grey matte left round their outline and along the road, and the white trapped between hoods and arms; her `idle` is now four of her move stances (`attack` 0 and 8, `slam` 8 and 0) breathing, so she no longer changes shape as a move starts, and `tidalCoil` 7-8 are full-size frames (`slam` 7, `attack` 0) instead of ones drawn a tenth small; the kris is back in her hand in `sevenHeads` 1 and `rainbowNaga` 10. Her `walk`, `hurt`, `ko` and `charge` were drawn again by an image model after her stance (her first design's spire crown and pale hood gone), shrunk so her head, shoulders and hood match her stance, folded into her new strips' colors and stood on her ground line: `walk` by her upper body, `hurt` and `charge` by the front of her coil, `ko` 2-4 at the heights of her old fall and `ko` 8 repeating 7; `hurt` is frames 1, 2, 7 and 8 of a nine-frame image (2-3 the near-identical sag her Spent rocks on), and a mauve charm the model put in her empty hand in `walk` was painted back to her skin |
| `queen.png` | all eleven rows hers, drawn new by ChatGPT (a queen's body growing from the front of an obsidian scorpion, violet hair, a venom-green sting, so she stands out on her own orange stage) from the prompts and images in `concepts/enemies/scorpion-queen/`, and baked by `tools/queen_sheet/bake.py`: the seven shared rows, `burrow` 12 (digs in until only the stinger shows, 0-7; then her mound tunnelling, a loop, 8-11), `emerge` 8 (bursts up, stinger stabbing straight up), `tailSting` 9 (whips the tail over her head and stabs ahead), `hiveSwarm` 12 (rears, shrieks, eyes and stinger blazing venom green, 5-7 a loop, slams the pincers down). Each strip is shrunk so its stance stands as tall as her idle and lined up by her planted rear legs (the thrown, lying, dug-in and bursting poses where ChatGPT drew them beside the strip's stance). ChatGPT kept her strikes close to her body, so the claw of `attack` 3-4 and the tail of `tailSting` 4-5 are drawn out to the reach her blows have in the game; and it redrew her whole body in every pose, so her `walk` and `charge` keep their first frame's body over each frame's own legs instead of shimmering: each frame's legs are moved under that body and joined to it along the path through her waist where the two drawings agree, so no line shows there. Her `idle` keeps its first frame whole and only her venom pulses (frames 0-3 step the sting's greens 0, 1, 2, 1 up their ramp): lifting part of a flat sprite to breathe stretched a row wherever the line ran, kinking a leg, thickening an outline or smearing her hair. Folded into one 84-color palette |
| `khla.png` | the Kulen Tiger, all its own, in 320×192 frames drawn half as fine again (`density` 1.5) with the feet at x = 160, y = 186: a side-view tiger with a broken collar and chain converted from the RunPod concept with PixelLab's `image_to_pixelart`, then each strip a PixMiniMax animation of it: `idle` 4, `walk` 8, `attack` 8 (strikes a paw out far ahead; frames 1-2 and 4-8 of a second take, frame 3's slash arc lay over its head), `hurt` 4, `ko` 9, `slam` 8 (rears and crashes both paws down; the image's frame 5 had dust columns over its head and is left out), `pounce` 13 (crouches, its rump wiggling, leaps, lands), `roar` 9, `charge` 8 (its walk: it never charges), `leap` 9 (roar 2-5 and pounce 2-6: it springs up onto its ledge) and `dive` 6 (pounce 7-12: it drops back down). Its frames off the ground keep its body where it stood, as the leap carries it; the blood, hit sparks and dust the model drew over its body were peeled off by their colours, the dust's rims eaten from their ends; folded into 96 colours |
| `yeak.png` | the Yeak of Phnom Da, built by `concepts/stages/phnom-da/scripts/pd_yeak.py` from twenty poses of one giant painted by ChatGPT (`concepts/stages/phnom-da/chatgpt/yeak-*.png`), put onto game pixels by Pixelize at one width, in one palette, the frames between them whole-pixel shifts. 264×184 frames with his standing spot at x = 124; row 124 is the causeway's top, which hides him from the belt down, so only 16 rows of him lie under it. `idle` 6, `walk` 8, `attack` 10 (the level sweep, strike frame 5), `hurt` 4, `ko` 9, `slam` 10 (strike frame 6), `charge` 1 (the walk's first frame, never played), `blockThrow` 12, `floodStamp` 7, `highWater` 15 (the club into the flood 0-6, his roar 7-10, the club on the stones 11-14: his ultimate and his greeting play it too), `rise` 4, `yield` 8. The last two strips are him across the flood, as tall as the stone twin beside the door, his soles on row 124: `climb` 9 (in gold light 0-3, which runs off him 4-7) and `stone` 12, the gold running up him and what it leaves |

## Phnom Da's raiders

Twelve poses each, painted by ChatGPT in two pictures after a Krea painting of the raider
(`concepts/stages/phnom-da/chatgpt/`), and laid out by
`concepts/stages/phnom-da/scripts/pd_raiders.py`. A pose is shrunk to the size of the other raiders
with its creases kept and its outline laid round it again, one whole pixel; what falls between two
poses is moved by whole pixels (a breath, a leg drawn in) or turned before it is shrunk. Sixteen
colors each (`pd_raider_inks.py`). `hop` has two frames, up and down, for a leap out of the water, over
a gap or off a ledge (`airStrip` in the raider's type).

| Sheet         | Strips |
| ------------- | ------ |
| `diver.png`   | the Reed Diver, in 160×96 frames with the feet at x = 72, y = 92: `idle` 4, `walk` 8 (a run), `attack` 9 (draws his fish spear back, thrusts), `hurt` 4, `ko` 9, `hop` 2 (spear over his head) |
| `poler.png`   | the Pole Raider, in 176×128 frames with the feet at x = 80, y = 96, room under them for the pole he hangs on: `idle` 4, `walk` 8, `attack` 9 (a jab as long as his pole), `hurt` 4 (the pole jolts out of his hands), `ko` 9, `hop` 2, `vault` 10 (plants the pole, goes up it and over, lands, 7 the landing) |
| `oarsman.png` | the Oar Brute, in 160×96 frames with the feet at x = 68, y = 92: `idle` 4 (behind the oar's blade), `walk` 8 (the blade before him), `attack` 9 (a sweep), `hurt` 4, `ko` 9, `hop` 2, `chop` 9 (the oar over his head, down onto the floor) |

## Phnom Kulen's raiders

Made the same way, in PixelLab: each one's stance pixelized from its RunPod concept, then each strip
a PixMiniMax animation of it on its frame, stood on the feet line (y = 76, x = 64), the hit sparks,
slash arcs, speed lines and dust the model drew peeled off.

| Sheet          | Strips                                                                                                                                                                                                        |
| -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `vineman.png`  | the Vine Raider: `idle` 4, `walk` 8, `attack` 8 (machete chop; the image's frame 3, all slash arc, is left out), `hurt` 4, `ko` 9, `rope` 4 (hangs from his rope, swaying; the game draws the rope on above his hand) |
| `roller.png`   | the Boulder Thrower, in 128×96 frames with the feet at y = 92 for the rock heaved over his head: `idle` 4, `walk` 8, `attack` 10 (lifts a rock, heaves it overhead, throws, 8 the release; the flying rock is the boulder effect), `hurt` 4, `ko` 9 |
| `macaque.png`  | the Thief Monkey, a 32-pixel monkey on all fours: `idle` 4, `walk` 8, `attack` 9 (rears up and claws), `hurt` 4, `ko` 9, `steal` 5 (snatches loot off the road); the Fig Monkey of Sambor Prei Kuk wears it too and throws figs on `attack`                                                |
| `hodman.png`   | the Brick Hod of Sambor Prei Kuk, in 128×96 frames with the feet at y = 92: `idle` 4, `walk` 8, `attack` 7 (stance, back to the basket, a brick drawn up, over, 4 lets go, through, back; the volley plays 1 to 5 three times), `hurt` 4, `ko` 9 |
| `shorer.png`   | the Shore Man, in 160×104 frames with the feet at x = 80, y = 100 for his timber: `idle` 4, `walk` 8, `attack` 9 (heaves it over his shoulder, 4 the swing), `hurt` 4, `ko` 9, `ram` 9 (levels it, runs 2 to 7, digs in) |
| `hauler.png`   | the Rope Hauler, in 128×112 frames with the feet at y = 108 for the hook whirled over his head: `idle` 4, `walk` 8, `attack` 9 (rakes with the hook), `hurt` 4, `ko` 9, `throw` 11 (1, 2, 9 the whirl, 3 thrown, 4, 5 hauling in, 6 to 8 the rake, 10 thrown up at loose brick; the game draws the rope and hook in flight) |
| `singha.png`, `singha-moss.png` | the two stone lions of Sambor Prei Kuk, the Roarer (orange lichen) and the Watcher (moss), in 256×160 frames drawn half as fine again (`density` 1.5) with the feet at x = 128, y = 154: `idle` 4, `walk` 8 (holds the ground at 0.58 px a tick), `attack` 8 (3 the paw struck out), `hurt` 4, `ko` 9, `slam` 8 (rears to 4, 5 the crash), `pounce` 12 (0 to 3 crouched, 4 the push, 5 to 8 in the air, 9 lands), `roar` 9 (3 to 7 with its jaws wide), `stone` 7 (0 alive, the grey climbs to 5, a statue; 6 the statue with a garland), `dazed` 4, `dive` 6 (0 to 2 falling, 3 lands, 5 crouched and panting) |

## Sambor Prei Kuk's raiders

`hodman.png`, `shorer.png` and `hauler.png` are put together by
`concepts/stages/sambor-prei-kuk/scripts/sp_raiders.py` out of one painting each: head, body, arms and
load are cut from it at full size and turned and set down frame by frame, over the legs of the monk's
walk and the knock-outs of the Boulder Thrower, the Furnace Stoker and the Vine Raider, recoloured. The
poses are the tables at the top of `sp_raiders_<name>.py`. `sp_raiders_pack.py` packs these three alone.

## Sambor Prei Kuk's lions

`concepts/stages/sambor-prei-kuk/scripts/sp_lions.py` draws and packs `singha.png` and
`singha-moss.png`. A standing lion is cut from its painting into parts (`sp_lions_cuts.py`), what each
part hid is painted in, and every frame bends them on bones (`sp_lions_poses.py` holds the poses);
the leap is one painting bent. `sp_lions_view.py <folder>` shows every strip large and playing.

## The Prow Bearer

`prow.png` (Neak Pean) has 160×118 frames with the feet at x = 72, y = 110. Its rows are
`PROW_SHEET_STRIPS` (`src/data/enemies/types/prow-raiders.js`): him with his striped bow board, what
flies off him (`loose`, `oar`, `halfHigh`, `halfLow`), and him without the board (`bare-idle` and so
on), which he fights on as once it has broken. Under them come the cracks his board takes, one set of
rows for each stage (`cracked-idle`, `split-idle` and so on), laid over him frame for frame. Every
frame is a pose ChatGPT painted whole (`concepts/stages/neak-pean/chatgpt/rework/p-*.png`):
`np_prow.py` in `concepts/stages/neak-pean/scripts/` cuts them so that the board is always 68 pixels
long, stands them on one line and gathers them into one palette, and never turns or bends any of him.
`worn-hop` and `worn-rush` are his leap and his charge with the board upright: no worn board was painted
leaning, so he goes on in them once it has cracked (`looks.worn` in `neak-pean-sheets.js`).

`boarders.png` is the Spear Diver and the Oarsman leaping aboard the hoist, in 160×96 frames:
`diverWait` 4, `diverLeap` 7, `oarsmanWait` 4, `oarsmanLeap` 7 (two to gather, up, tucked, reaching,
squat, rising), put together from their own sheets by `np_boarders.py` in the same folder.

## The False Naga

`falseNaga.png` (Neak Pean) has 560×500 frames with the anchor at x = 360, y = 260: the middle of its
coil, on the row of the coil's top, which lies on the paving's top and on the water; the coil's foot
under it stands in the pool. `density` 1.5 at scale 1.5, so two sheet pixels are a pixel of the
384×216 screen, as in the heroes' sheets. Its strips are `FALSE_NAGA_STRIPS`
(`src/data/enemies/false-naga-sheet.js`), in that order, one row each. Every frame is a pose ChatGPT
painted whole (`concepts/stages/neak-pean/chatgpt/rework/x-*.png`): `np_false_naga.py` cuts them at
one size, a square cell of the painting to a pixel, hangs each by its coil and puts them on one
palette of the painter's own colours, and never draws, turns or bends a part of it. In `leap` its
body runs through one bow that stands still from frame to frame: the anchor is the middle between the
bow's two feet, 57 screen pixels from each, on the row of the water. In `end` 6 and 7, where it slides
under, the neck is cut behind the anchor, where the pool stands up round it. Its frames are packed in
bands of 20 rows (`bands`, `tools/sheet_bands.py`), as its neck and its blades reach far from its
coil.

## Preah Khan's raiders

They have no sheets of their own: the raider who waits behind a cover is the Vine Raider (`vineman.png`) come on
foot, the one with the hook is the Rope Hauler (`hauler.png`) and the heavy one is the Bulwark (`bulwark.png`), each
as he is on every road. `test/unit/data/preah-khan-raiders.test.js` holds the mission to that.

## Krut

`krut.png`, the guardian of Preah Khan's walls, is drawn by `concepts/stages/preah-khan-kampong-svay/scripts/pk_krut.py`
from the paintings `pk-boss`, `pk-boss-fly`, `pk-boss-swoop` and `pk-boss-parts`, his wings feather by feather, in
364×296 frames with the feet at (178, 292), half as fine again (`density` 1.5, at scale 1.5, so a sheet
pixel is a screen pixel). Strips: `idle` 8 (the hover), `walk` 8, `attack` 6, `hurt` 3, `ko` 5 (he kneels, and
never lies down), `windup` 3, `gale` 4, `swoop` 4, `rise` 3, `stoop` 3, `land` 4, `perch` 4, `bow` 3, `ascend` 4.
`pk_krut_pack.py` packs it and writes its atlas.

## Banteay Chhmar's raiders

`sawyer.png` (Stone Sawyer) and `crater.png` (Crate Bearer, with `craterCracked`, `craterSplit` and `craterBare` for
his crate as it breaks) are made by `bc_raiders.py` in `concepts/stages/banteay-chhmar/scripts/` from ChatGPT's strips.
`stonespear.png`, `stoneshield.png` and `stonedrum.png`, the soldiers of the carved wall, are made by `bc_soldiers.py`
there.

## The Hive Titan

`hiveTitan.png` (Banteay Chhmar) has 244×244 frames with the anchor at x = 122, y = 152: the middle of its throat for a
head, the floor under a claw. Its rows are `HIVE_TITAN_STRIPS` (`src/data/enemies/hive-titan-sheet.js`): the head's
looks, then the poses of one claw (the other is its mirror). `bc_hive_titan_sheet.py` cuts them from ChatGPT's paintings
(`head-*.png`, `claws-*.png`) through Pixelize, nothing drawn.

## The Roof Hanger

`hanger.png` (Phnom Banan) has 192×96 frames with the feet at x = 72, y = 92: `idle` 4, `walk` 8,
`attack` 9 (one hook), `hurt` 4, `ko` 9, `cross` 6 (both hooks), `pull` 9 (a hook thrown on its
rope and hauled in), `land` 5 (the strike as he comes off his rope), `hop` 2, `drop` 2, `hang` 2
(head down by his ankles), `climb` 4, `flip` 6 and `getup` 3. It is made from two ChatGPT strips of
six poses by `concepts/stages/phnom-banan/scripts/pb_hanger.py`, which brings each pose down to
sixteen inks in whole pixels and makes the other frames from them. The rope that holds him to the
roof is drawn by the game (`src/render/fighters/roof-rope.js`).

## The Gong Bearer

`gongman.png` (Phnom Banan) has 160×96 frames with the feet at x = 72, y = 92: `idle` 4, `walk` 8,
`attack` 9 (the mallet from overhead, 5 the blow), `hurt` 4, `ko` 9, `hop` 2, `push` 8 (the shove
with the gong, 3 the contact), `beat` 12 (strokes on 2, 5 and 8), `getup` 3, `block` 2 and `turn` 1,
sixteen inks. It is made from two ChatGPT strips of six poses
(`concepts/stages/phnom-banan/chatgpt/gongman-*.png`) by
`concepts/stages/phnom-banan/scripts/pb_gongman.py`, which shrinks each pose in whole pixels and
moves its parts for the frames between: the upper body bobs and leans, the legs trade their light
for the other half of the walk, and the mallet arm turns at shoulder and elbow.

## The Smoke Carrier

`smoker.png` (Phnom Banan) has 160×96 frames with the feet at x = 72, y = 92: `idle` 4, `walk` 8,
`lob` 10 (two swings of the pot on its cord, far back, 6 the release), `fan` 11 (raised, then the
sweep), `shove` 7 (the push), `hurt` 4, `ko` 9 (his fan flies from him and lies on the road),
`getup` 3 and `hop` 2, sixteen inks. It is made from two ChatGPT strips of six poses
(`concepts/stages/phnom-banan/chatgpt/smoker-*.png`) by
`concepts/stages/phnom-banan/scripts/pb_smoker.py`, with `pb_smoker_pot.py` for the pot
on its cords: they cut the pot from his hand to swing it, leaning, lifting and crouching the body by whole pixels. The pot in the air
is drawn by the game (`src/render/fx/smoke-pot.js`) and its cloud is the bat stream's
(`src/sim/hazards/smoke-clouds.js`).

## The Signal Tyrant

`tyrant.png` (Banteay Srei at dawn) has 336×268 frames with the feet at x = 174, y = 262, at twice the game's size. Its rows
are in `src/data/enemies/banteay-srei-dawn-sheets.js`. `tyrant_sheet.py` in `concepts/stages/banteay-srei-28/scripts/` makes
it from ChatGPT's paintings (`tyrant-*.png`), toned to the zone's iron and sandstone and brought to 27 colours through
Pixelize, nothing drawn; his effects (`../fx/tyrant*.png`) come from `tyrant-fx.png` the same way.

## The Pressure King

`pressureKing.png` (the Tonle Sap) has 240×168 frames with the soles at y = 162 and the round window over x = 120, one pixel
of the sheet to one of the world (`density` 0.5): `idle` 2, `walk` 2, `harpoon` 2 (aims, fired), `claw` 2 (up, down), `drill` 3
(crouched, running, stuck), `bombs` 1, `pressure` 1, `hurt` 1, `ko` 2 (struck, sat down) and `asleep` 1. Each is a plain cut of
one painting of him, looking left. `concepts/stages/tonle-sap-2/scripts/ts_king_sheet.py` sets them by their soles and their
window and measures where his lamps, muzzle, claw and drill are (`src/data/enemies/pressure-king-spots.js`); it draws nothing.
How he breathes, leans and bounds is the game moving the whole picture by whole pixels.

## The Siege Brute

`siege-brute.png` (Ta Prohm) has 240×152 frames with the feet at x = 128, y = 146, looking left, one pixel of the sheet to one
of the world (`density` 0.5): `idle` 2, `walk` 4, `fist` 2 (up, down), `swing` 4
(lifts, strikes, pressed in the stone, pulled out), `stride` 2 (steps with the fist up), `gun` 2 (aims, fires), `ram` 2 (ready, running), `tank` 1,
`fall` 1, `hot` 1, `hurt` 1 and `ko` 2 (kneels, lies dead). Each is a plain cut of a painting by ChatGPT
(`concepts/stages/ta-prohm/boss-2/chatgpt/`), given the colours of the great tree's bark and brought to 24 colours through
Pixelize; nothing is drawn. `brute_poses.py` and `brute_sheet.py` in `concepts/stages/ta-prohm/boss-2/scripts/` make it, and
`brute_effects.py` makes his effects (`../fx/siege*.png`) from `brute-fx.png` and the `fx-*.png` paintings the same way.
