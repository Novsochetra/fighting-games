# The Conduit, as composed

Painted anew on 2026-12-26: every stone, board and thing is cut from a painting. Built for its own look: the jade shade
wins, and red brown is seen only where a flame falls or day comes in. Before and after: `painted-conduit.jpg`, and for
round 5 `round5/after-conduit.jpg`.

## Height map (blocks, rise; `at(b) = b * 16 + 4`)

| Blocks        | Ground                                                          | Over it, under it                                                                       |
| ------------- | --------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| to 6          | 48 landing, a heap of fallen blocks                             | hole of day b 1-5; an arch of the old drain under it                                    |
| 7-18          | 32 first vault: two niche lamps, wave 1                         | roof in steps 160 to 128; shelf 80 (`npDrainShelf64`, loot) over b 14-17; arch under it |
| 19, 20-25     | 16, then 0 the sump, water at 8                                 | the lintel 64 (`npDrainLintel96`) b 20-25; second hole of day b 22-24                   |
| 26-28, 29-34  | 16, 32 the squeeze                                              | roof down to 88: the cracked sandstone lintel in the vault, shored with timbers         |
| 35, 36, 37-48 | 48, then 40 the lotus basin, water at 44, wave 2                | widest hole b 38-42 over the wall of roots; two arches under it                         |
| 49, 50        | 24, water at 28: two small falls; the water curtain on its beat | roof 120, the vault's tooth the curtain comes from under                                |
| 51-56         | 0 the cistern, water at 8                                       | roof 160; boardwalk 64 (`npDrainWalk160`) b 52-61, loot; solid brick under it           |
| 57-69         | 16 landing and raft, wave 3                                     | the well, open to the top                                                               |

The zone's own water is low (-12) and runs through the arches; the rest are `flood.basins`. `wind` is the
curtain's push (BEAT's numbers, only under it, b 49-50): downstream, no harm.

## Planes

1. `conduit-light` (.03) and `conduit-hall` (.25): the drowned halls. 2. `conduit-drain` (.6): the drain wall, bay by bay,
   shut behind the camp, the squeeze and the well's torch; three wide openings (landing,
   sump, behind root hall and bell). 3. The road's plane is **dressing**, so it goes with the ground on both rides:
   `cz-stone` first, one picture (offsets -48 to 1156) of every floor, the vault and the old drain's mouths, over the tiles
   of `np-drain`; then the pieces. 4. `conduit-fore` (1.2): one dark thing to a screen (jar, root, frieze), all under row 184.

## What is painted, and from which picture

| In the game                                               | From                                                                | Script (`np_zone_conduit_*`) |
| --------------------------------------------------------- | ------------------------------------------------------------------- | ---------------------------- |
| `dress/cz-stone`: floors                                  | `rework/d-wall` (coping stones, courses), `d-kit`                   | `_stone`, `_floor`, `_cells` |
| `dress/cz-stone`: vault                                   | `chatgpt/broken-roof`, cut along its own stones                     | `_vault`                     |
| `dress/cz-stone`: the drain's mouths                      | `rework/d-arches`                                                   | `_drains`                    |
| tiles `np-drain`, `np-drain-back`                         | `rework/d-wall` in the dark                                         | `_kit`                       |
| `dress/cz-rootwall`                                       | `rework/d-roots`                                                    | `_roothall`                  |
| `decks/npDrainShelf64`, `npDrainWalk160`                  | `chatgpt/stages` (first stall), `chatgpt/boardwalk` (first walk)    | `_wood`                      |
| `decks/npDrainLintel96`                                   | the lotus frieze of `drowned-things`, two feet of `d-roots`         | `_carved`                    |
| `dress/cz-timbers`                                        | `np-drain-near`                                                     | `_wood`                      |
| `cz-bell`                                                 | `chatgpt/drowned-things`; the bell's rope `np-hoist-gear`           | `_things`, `_carved`         |
| `cz-cover`                                                | the old jars of `rework/e-things`, the toppled one `drowned-things` | `_things`                    |
| `cz-heap`, `cz-pillar`                                    | `chatgpt/drain-wall`                                                | `_things`                    |
| `cz-block-a`, `-b`                                        | the torn ends of `rework/d-kit`                                     | `_things`                    |
| `cz-roots-40`, `-64`                                      | the hair roots of `cd-roots-*` (`np_small_plants.py`), greyed       | `_things`                    |
| the curtain's lip, in `cz-stone`                          | `rework/d-falls`, row 2                                             | `_lip`, `_vault`             |
| the thin fall's spout, in `cz-rootwall`                   | `rework/d-sides`                                                    | `_roothall`                  |
| `fx/conduit-{seep,swell,dribble,burst,pour,ebb,rootfall}` | `rework/d-falls`: rows 1 and 2; feet `d-flood`                      | `_falls`, `_threads`, `_lip` |
| `conduit-drain`                                           | `chatgpt/drain-wall`; the wide arch's crown is its plain bay        | `_wall`, `_openings`         |
| its two candle niches, and `fx/conduit-warm-niche-*`      | `rework/d-throat-b`                                                 | `_niches`, `_flames`         |
| `conduit-hall`, `conduit-light`                           | `rework/d-halls`, with the shaft of light painted in it             | `_halls`                     |
| `conduit-fore`                                            | `chatgpt/root-kerb`, `drowned-things`                               | `_fore`                      |
| `cz-frog`, `cz-turtle`                                    | `np-life-small`                                                     | `_life`                      |
| `fx/conduit-wallnet-*`                                    | `np-fx-caustics`, `np-fx-caustics-b`                                | `_caustics`                  |

`np_zone_conduit.py [kit|stone|layers|dress|light|falls|small|water]` builds all of it. The runnel over the step is
`np_water_conduit.py`, the raft's chamber `np_rides_well.py`. After a change of the vault run `np_rides.py hoist` too (its
uppermost 40 rows, `crown()`, are the foot of the hoist's shaft; round 5 left them as they were).

## Light

- One ruler, `_tone.py`: `day()` says how much of the beams and flames reaches each pixel, `toned()` lets that light onto a
  painting in eight hard steps by a multiply, so the painter's own colours stay. **Change the terrain, roof or hollows and run
  `np_zone_conduit.py stone light` again.**
- **Two beams of day stand before the road**, in the sump and in the root hall, from `rework/d-light` (`_day.py`, `fx/conduit-day-*`, `DAY` in
  `neak-pean-air-conduit-light.js`). `SHAFTS` in `_tone.py` stays low: raised to 0.85 the stone hardly looked different under the beams, and
  42,000 of its pixels would have changed.
- Three steps of value: dark squeeze, bright root hall, dim cistern; then the well.

## Round 5: what was taken away, calmed and joined

- Out: the three computed beams, the shade and mist sheets, the clay pipe and its fall, the fluted drum, the windlass, the green
  pot, bowl, basket, mushrooms, gecko, maul, cook pot with its fire and smoke, the broad leaf, the loose frieze, the lotus, fern
  and bud in front, the leaves in the air. The jar on the boardwalk is a crate with the same loot.
- The root hall's picture stands 14 rows higher (`_roothall.py`, `taller()`), so trunk and vault leave through the screen's top;
  its light bark is a step darker.
- The wall keeps the painter's colours at two fifths, greyer and with the hall's air over it; the halls are paler and less teal.
- The roof's carved slab is seen once, over the squeeze; elsewhere plain courses of the same painting (`_vault.py`, `REFACED`).
- Curtain: drops gather in the lip's notch (`seep`), it spills (`swell`), threads run down (`dribble`), pours, and falls away thread
  by thread (`ebb`). Same beat, same push.

## Still weak

- The front water is the brightest band of the zone (foot 0.38 to 0.47, wanted 0.22 to 0.30): the water artist's.
- Rides': one black square stone of `np-hoist-mouth` hangs over the sump (offsets 337 to 381); `np-well-lap` begins with an upright
  cut end on the roof at offset 780; `conduit-well-lip` is redder than the laterite beside it; the sluice gate looks new.
- The curtain is 22 wide and made of 9 wide threads side by side, till `w-falls-b.png` gives a whole body of 28.
- Not played with two players, nor on a phone.
