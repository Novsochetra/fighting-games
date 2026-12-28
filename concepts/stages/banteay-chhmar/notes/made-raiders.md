# The two quarry raiders

`sawyer` (Stone Sawyer) and `crater` (Crate Bearer) replace the stand-ins. Paths are under `apps/web/games/steel-and-dust-2/` unless they start with
`concepts/`. Shared files changed: section of `changed-shared-files.md` of the same name.

## Art

`concepts/stages/banteay-chhmar/scripts/`, in this order:

    ~/flux3-env/bin/python bc_raiders.py sawyer crater [--look <folder>]   # the five sheets, a few minutes
    ~/flux3-env/bin/python bc_raider_fx.py                                 # bcSack, bcCrateBurst
    ~/flux3-env/bin/python ../../../../tools/pack_enemy_sheets.py sawyer crater craterCracked craterSplit craterBare

- A puppet cut from one painted pose each (`bc_sawyer_parts.py` from `sawyer-fight`, `bc_crater_parts.py` from `crate-walk`), posed in the `*_moves.py`
  files and shrunk as one (5.5 and 5.7 painted pixels to one). Saw, hook, sack, crate, cracks and wakes are drawn pixel by pixel
  (`bc_raider_draw.py`, `bc_raider_crate.py`). The fall and lying frames of the sawyer and of the armed bearer are painted poses turned.
- Sheets: 160x96 cells, feet (72, 92). Standing heights: sawyer 55, bearer 62 with the crate, bare 56; grunt 61, knife 54, bomber 57.
- Walk: a planted foot goes back as far as he moves (sawyer 3 ticks a frame at speed 0.75, bearer 5 at 0.5, bare 3 at 0.9).

## How they fight

| Who    | Move (strip)             | What                                                                                                |
| ------ | ------------------------ | --------------------------------------------------------------------------------------------------- |
| sawyer | `sawJab` (attack)        | the saw drawn back to the hip, its end driven ahead                                                 |
| sawyer | `sawSweep` (sweep), 38%  | saw dragged behind (sparks), across low (`low`: a jump clears it, a shield does not), past the body |
| sawyer | `sawLunge` (lunge), far  | tell: saw over his head, a glint and a sound; then a leap and a skid                                |
| bearer | `hookStrike` (attack)    | hook heaved up behind, brought down in a long step, with a wake                                     |
| bearer | `cratePush` (push), 38%  | crate drawn in, driven out; throws the hero back                                                    |
| bearer | `stoneToss` (toss), far  | a sack of stone in an arc (projectile `stoneSack`)                                                  |
| bare   | `barePunch`, `bareShove` | a straight fist; a shoulder charge                                                                  |

The crate (`src/sim/combat/crate-shield.js`): a blow from the front while he holds it up (idle, walking, winding up) counts, one in 14 ticks. After one he
wears `craterCracked`, after two `craterSplit`; the third is spent on the crate: it bursts, he reels (`crateReel`, no hit) and from then on takes
`def.bare` (no shield, speed 0.9, bare sheet and moves). Light blows are blocked as by any shield meanwhile; heavy ones get through and count too.

A type with more sheets names them in `otherSprites`, so its road loads them. A sheet with a `getup` strip plays it; one with a `block` strip shows it
while a blow is turned.

## Weak

- The enemy sheets of the whole game now unpack to 69.5 MB against the test's 64 (`enemy-sheet-memory`): these five add 3.3 MB, so it was over
  without them too. The cheapest cut here is `craterSplit` (0.75 MB): list one stage in `crate`.
- The walk's passing frames put one leg nearly behind the other; at game size it reads as a step, but the legs are the least clear part.
- Backing off plays the walk reversed at 0.7 of the speed, so the feet slip a little then, as other raiders' do.
- The bare-handed bearer is darker and smaller to read than the armed one; his guard holds both fists close to his chest.
- The sawyer's far arm is mostly hidden behind his body, so on some frames the far grip of the saw seems to float.
- No sounds of their own: the game's `armor`, `warn` and `break`.
- Not seen: both raiders in a live fight with several others and a real player at the pad; the films were staged (one raider, moves forced).
