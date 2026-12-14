# the words of prompts.md round its tables; make_batch.py fills in the counts and the tables
HEAD = '''# Beng Mealea, round 1: the whole stage

{jobs} Krea jobs in `scripts/batch1.json` (names `bm-…`, seeds {first}–{last}), in order from low
risk to high risk inside each part of the stage, to run as one batch in one pod session: there is
no test run and no later round. The {twins} riskiest prompts are in it twice, the second time as a
`-b` job on the next seed, so the better of the two is picked without going back to the pod.

They cover every zone of `plan.md` back to front (sky, far, middle, near, play plane, foreground),
a tile kit of its own for every ground (earth bank, causeway, new and old boardwalk, rubble,
gallery roof, passage, the heap: top edge with its lip, end caps, fill, underside, steps, floating
pieces, wall faces, a sheet of small dressing), the three things that carry the hero on (the rope
ferry, the scaffold, the block hoist) and the plates that pass behind them, the spans and the roof
that give way, the hiding obstacles, things to break, mist, light and ghost light on black, things
that are alive, loot, three new raiders, the boss's reference pictures, the end door, and one mock
screen per zone. All of it is our own design on a real temple's stone: no character, vehicle, logo
or picture of another game is asked for.

No job uses `init`. `scripts/make_batch.py` wrote both `scripts/batch1.json` and this file from
`scripts/batch_parts/`: change a prompt there and run `python3 scripts/make_batch.py` again, so
the two never drift apart.

```bash
python3 concepts/runpod/comfy_pod.py up        # prints the pod's COMFY_URL when it is ready
cd concepts/stages/beng-mealea
export COMFY_URL=https://<pod>-8188.proxy.runpod.net
export COMFY_PASSWORD=$(cat ../../runpod/.comfy-password)
python3 scripts/gen.py scripts/batch1.json
python3 scripts/fetch.py scripts/batch1.json
python3 ../../runpod/comfy_pod.py down         # the pod bills until this runs
```

At about 13 s a painting on the pod, the batch takes about {minutes} minutes. Paintings land in
`~/ComfyUI-Shared/output/beng-mealea/`. Nothing has been run.

Always set `COMFY_URL`: without it `gen.py` queues on the local ComfyUI, which is not to be used.
`scripts/gen.py`, `scripts/fetch.py` and `scripts/template.json` are Bokor's, with the output
folder changed to `beng-mealea` and nothing else.

**Seeds.** Mission 23 has the range 23001–23999. Every job has a seed of its own, in batch order,
and a `-b` twin has the seed after its first job's.

## Rules in every prompt

- **Paint it lit, and say from where.** The light comes from the **upper left** in every picture,
  so the hero, the raiders and every prop sit in every zone without being painted again. What
  changes from zone to zone is the light's colour and what it falls through. Every prompt has one
  of these, word for word, or the same light said for its own kind of picture (a rim on a front
  layer, "on each" on a sheet of small things):
  - Naga Causeway and the raft crossing: "clear rain-washed green-gold morning sunlight from the
    upper left with cool jade-green shadows on the right sides and undersides",
  - the Rubble Field: "soft leaf-filtered green-gold forest daylight from the upper left with deep
    moss-green shadows on the right sides and undersides",
  - Gallery Roofs: "warm gold late-afternoon sunlight from the upper left with cool blue-green
    shadows on the right sides and undersides",
  - the Passages and the hoist's shaft: "cool pale blue-white daylight falling from the upper left
    through gaps overhead with slate-blue shadows on the right sides and undersides, mid-bright
    and not dark",
  - the Fallen Sanctuary: "pale blue-jade blue-hour light from the upper left with a thin pale
    silver-aqua rim on the left edges and deep blue-green shadows on the right sides and
    undersides, mid-bright and not dark",
  - things used in every zone, and the end door: "soft green-gold daylight from the upper left
    with cool jade-green shadows on the right sides and undersides"; code tints them to the zone.

  Seven sheets are light itself and say so instead (`bm-fx-dapple`, `bm-fx-light`, `bm-fx-flame`,
  `bm-fx-fireflies` and the three `bm-fx-ap-…` sheets).

- **Blue-grey sandstone, deep green moss, and two timbers.** Stone is "weathered blue-grey
  sandstone … pale cream and sage lichen patches and deep green moss". Warm things are few:
  amber where a raider's lamp burns, orange marigolds, the red of a krama. "No pink, no purple" is
  in all {jobs} prompts; the blue-hour sky adds "no violet".
- **Old timber is silver-grey and gives way; new timber is honey-gold and holds.** Every prompt
  that shows timber says which, in the same words: "old silver-grey weathered timber, cracked and
  furred with pale lichen and green moss" or "new honey-gold sawn timber and thick yellow-green
  bamboo poles lashed with tan rattan rope". The player learns it on the causeway and is tested on
  it to the end.
- **No black areas.** Shade is deep blue-green; in the Passages it is slate-blue. No prompt sets
  its scene at "night" or "dusk" or calls a place "dark": the Passages are "mid-bright and not
  dark", the court is the "blue hour … mid-bright and not dark". Doorways and windows show "solid
  deep slate-blue shadow, not see-through and not black" or "warm shadowed grey-brown and not
  black". Bats and the buffalo are "not pure black".
- **Wet, after rain.** Puddles on every floor, drops on every underside, moss in every joint.
  Leaves are "deep green, olive and yellow-green" with "no bright emerald green" (the Moss Shade's
  `#24be59` is his alone).
- **No mist, glow, halo, sun shaft or leaf dapple in a plate or on a sprite.** They are fourteen
  pictures on flat black, drawn additive (`lighter`) in code. A lit lamp on a keyed sheet shows "a
  small bright amber flame and no halo painted round" it. Only the two cards and the six mocks may
  show mist and light: nothing is cut from them.
- **Body only.** The raft, the hoist, the raiders and the boss say "no fog, no mist trails, no
  rain, no glow … nothing touching the edges of the picture".
- **A real temple: leaves and petals only.** Every prompt that shows carved stone says "the only
  carving is leaf scrolls and lotus petals, no figures, no faces". No Buddha image and no deity is
  asked for anywhere. A looted statue is "one empty moulded stone pedestal and nothing on it". The
  naga balustrade and the stone lion are guardian figures: they stand behind the fight, whole, and
  are never hit or stood on; the hoods are "calm and still, the mouths closed". Offerings and the
  spirit house stand behind the fight and never break.
- **Everything the raiders built is our own.** Their boardwalk, scaffold, raft, hoist, derrick and
  thorn fences are invented; no real walkway or building of the site is copied. No flags, no
  banners, no signs, no labels, no letters. No guns, no coins, no crystals, no warning stripes:
  the loot is food, a bell, a bracelet, beads and a jar of fireflies.
- **The Ap is a light, and clean.** She is "shown only as the floating head of a woman and her
  hair with nothing below it … no neck and no body show at all", her face "solid and not
  see-through", with "no crown, no jewellery" (she is a ghost of folk tales, not a figure off a
  temple wall) and "no red anywhere". Her glow and the ribbon of light under her chin are never
  painted on her: they are `bm-fx-ap-glow`, on black, "a ribbon of pure light … nothing solid in
  it".
- **Nothing woven, meshed or see-through.** The scaffold is "thick upright bamboo poles … with
  wide open gaps … no netting, no fine lattice"; the thorn fence and the Thorn Bearer's hurdle are
  "a dense solid … mass with no holes to see through"; balusters stand "in front of solid …
  shadow"; the counterweight is "a box of solid planks and not a woven basket"; the cart has
  "solid wooden disc wheels"; roots are "thick roots with wide gaps and no fine mesh".
- **A thing that gives way is one thing in three states, left to right**, the same width and the
  same top line in all three.
- **A hiding obstacle is big and solid**: "as tall as the chest of a standing man and wider than
  it is tall … solid with no holes to see through" (36 w tall and 30 w wide or more in the game).
- **The door stands on one flat line.** Both door prompts carry, word for word: "the steps and the
  building stand together on one flat level ground line along the very bottom, nothing under them,
  no roots, no rocks, no leaf piles, no slope, the bottom edge is a straight horizontal line", and
  "no plants at its foot".
- **No ladders.** Every way up is walked or jumped: ramps are "low steps … a square cleat nailed
  across as the edge of every step … no rungs, no ladders"; the posts and the hoist's masts say
  "no rungs, no pegs".
- **Nothing keyed may be pink.** Lotus flowers are cream-white, jasmine white, marigolds orange,
  the krama red, the egret "cream-white and not pure white". Check the pale things (lotus, egret,
  her face) for a pink fringe after keying.
- **No text anywhere.**
- `gen.py` adds the magenta sentence and the style line itself.

## Sizes

As on Bokor. **w** is a world pixel: the view is 384 × 216 w, the road's surface is row 184,
every backdrop layer is 216 rows tall. **s** is a sprite pixel, half a world pixel: fighters,
props, platforms and effects are stored twice as fine. The hero is 60 s tall, 30 w on screen. One
block of the tile kit is 16 w.

A `21:9` painting is 1568 × 672, so `key 0.3214` gives 504 × 216. A `16:9` is 1368 × 768, a `1:1`
is 1024 × 1024, and a `9:16` is 768 × 1368, which at 0.5 is 384 × 684 w: one screen wide and a
little over three screens tall. Every keyed sheet goes through `purekey.py` first (it and
`match.py` are in `../phnom-kulen/scripts/`), then `painting_layers.py key <scale>`, `pieces`
where it holds more than one thing, and the palette fold (48 colours a layer, 32 a sprite).
Sprites then go through `match.py` with `strength=0`. The `key` scales in the tables are a start.
Pictures on black are never keyed: they are scaled, cut by brightness and drawn additive.

## The jobs

Parallax 1.0 is the play plane. `once` means drawn one time at its place. The second column is
the seed, or the two seeds where the job has a `-b` twin. The tables are in the batch's own
order.

'''

TAIL = '''
## The second seeds

| Job | Why it has a twin |
| --- | --- |
{twin_rows}

`bm-door-end-tall` is a third picture of the door, with a stepped roof tower, on a seed of its own.

## The crossings: what carries the hero from one ground to the next

| From            | To              | What carries him                                             | Kind                | In the engine today                                                        |
| --------------- | --------------- | ------------------------------------------------------------ | ------------------- | -------------------------------------------------------------------------- |
| Naga Causeway   | the Rubble Field | the rope ferry: `bm-raft` between the two `bm-ferry-stages` | a ride, level       | a lake zone crossed on one boat; needs the raft and the dugout as new boat kinds |
| the Rubble Field | Gallery Roofs  | the scaffold: `bm-scaffold` over `bm-tile-deck-ramps`        | walked              | ground: a flight of four 8 w steps, +32 to +64                             |
| Gallery Roofs   | the Passages    | the roof gives way: `bm-roof-break`, past `bm-fall-vault`    | a drop              | `exit: fall`, as Ta Prohm's yard and Bokor's ballroom                      |
| the Passages    | the Fallen Sanctuary | the block hoist: `bm-hoist` up `bm-shaft-heap`          | a ride, up          | `exit: lift`, as every lift since Ta Prohm                                 |

- **The rope ferry** (about 13 seconds of water, two screens). The raft's deck is 144 w wide and
  level with both landing stages. The rope is one line in code from the near stage's pulley,
  through the raft's pulley, to the far stage's drum; it dips where the raft hangs on it.
  `bm-moat-surface` lies behind the raft from bank to bank and its lowest rows lie in front of the
  raft at half strength; `bm-fx-water` gives the wake and the glints; `bm-moat-far` and
  `bm-moat-mid` slide by at their own speeds, so the temple grows as he crosses. Raiders come
  alongside in `bm-dugout` and leap from a lone standing length of causeway (`bm-tile-cause-ledges`
  on a column of `bm-tile-cause-cols`).
- **The scaffold** is not a ride: the hero walks up it. Its frame (`bm-scaffold`) is drawn behind
  him; what he walks on is a ramp of `bm-tile-deck-ramps` laid on the map's ground line.
- **The fall.** The last five blocks of roof are `bm-roof-break`. When the zone is clear it
  cracks and gives way; `bm-fx-collapse` pieces and `bm-fx-dust` go with the heroes past
  `bm-fall-vault`, and they land on a heap of vault stones in a shaft of cool light.
- **The block hoist** (about 9 seconds, three screens up). A `9:16` plate at 0.5 is 384 × 684 w.
  From the bottom up: the hoist hall (216 w), `bm-shaft-heap` (684 w), a band of
  `bm-tile-rubble-fill` (120 w), then the rim of `bm-heap-skyline` against `bm-sky-heap`: 1020 w
  at about 110 w a second. The two masts (`bm-tile-hoist-frame`) scroll with the wall; the near
  one is drawn after the fighters, darkened 0.3, at 1.15. Half way up the counterweight of
  `bm-hoist-gear` passes going down at twice the speed and the deck jolts. In the top third the
  wall is tinted toward the blue hour, the raiders' lamps are gone, and `bm-fx-fireflies` and one
  `bm-fx-ap-lure` light drift across the shaft's mouth.
- A plate's top and bottom rows will not match the next picture's. Hide each join behind a cross
  beam of the shoring (a row of `bm-tile-deck-under`), a ledge, or a band of `bm-fx-dust`.

## Terrain: each zone has its own ground

The maps with real heights are in `plan.md`. The shapes are the game's own
(`src/data/missions/ground-shapes.js`) and the tile terrain drawer of Ta Prohm, Preah Vihear and
Bokor: a zone names its kit (`tiles: 'bm-cause'` and so on), gives its `ground` as columns and
heights, its `platforms`, its `blocks` overhead and its `moats`. A fighter walks up a step of 8 w
or less and jumps a taller one, up to 32 w; he jumps a gap of 40 w.

| Zone                 | Ground                                                        | Kit                                                                      | Heights used (w)                                                                    | What makes it not flat                                                                                                                         |
| -------------------- | ------------------------------------------------------------- | ------------------------------------------------------------------------ | ----------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| Naga Causeway        | earth bank, then sandstone paving on columns over water       | `bm-tile-bank-top`, `bm-tile-cause-…`, `bm-tile-stone-fill`, `bm-moat-water` | 0 (bank, stage), +16 (causeway), +32 (terrace); column tops at +16, ledges at +48 and +64 | a walked stair, a breach crossed on column tops or on a pontoon low on the water, a cross-shaped terrace, an old span over a second breach with one bare column under it, a timber stage |
| raft crossing        | the raft's bamboo deck on open water                          | `bm-raft`, `bm-moat-surface`                                             | 0                                                                                   | the deck moves; raiders board from dugouts and from a standing length of causeway                                                              |
| the Rubble Field     | new and old boardwalk on posts over a field of fallen blocks  | `bm-tile-deck-…`, `bm-tile-rubble-…`, `bm-tile-earth-fill`               | 0 (pits, the court), +16, +32 (boardwalk, terrace), +48 (the high deck), +64 (scaffold head); shelf at +64 | a plank ramp, an old span over a pit, a deck with a court to fight in under it, block steps, a terrace, a run of old boards, the scaffold |
| Gallery Roofs        | the ridges of stone vault roofs, with the gallery open below  | `bm-tile-roof-…`, `bm-tile-stone-fill`, `bm-pass-back` in the bays       | 0 (gallery floor in the bays), +32 (side roof), +48, +64; pieces at +80 and +96     | three roofs at three heights, two roofless bays (a trunk over one, an old span over the other), weak roof stones, a roof that breaks           |
| the Passages         | gallery paving under the vault, choked with fallen stone      | `bm-tile-pass-…`, `bm-tile-stone-fill`, `bm-pass-water`                  | −16 (water), 0, +16, +32; plank walk at +16, shelf at +64; the vault's underside at +96, at +48 over the squeeze | a ceiling with gaps, a flooded stretch under a broken plank walk, three halls at three heights, a low squeeze, a hoist shaft |
| the Fallen Sanctuary | the hollow of the heap: great fallen blocks                   | `bm-tile-heap-…`, `bm-tile-rubble-fill`                                  | 0 (the court), +16 (two shoulders); two lintel ledges at +48                        | two shoulders, two ledges reached from them, thorn thickets and leaning pillars on the floor                                                   |

Every fight is on a flat run of seven blocks (112 w) or more. Height is for flavour, loot, short
cuts and the raiders' perches, never a wall in the middle of a fight.

## Where each obstacle, breakable and thing that gives way goes

| Thing                                                              | States | Zones                                             | Hides a raider        | What it does                                                                                  |
| ------------------------------------------------------------------ | ------ | ------------------------------------------------- | --------------------- | --------------------------------------------------------------------------------------------- |
| sledge with a roped block, carved lintel, bamboo stack (`bm-hide-moat`) | 1  | Naga Causeway, waves 1, 2 and 3                   | the sledge, the stack | the lintel is only a lintel: not every obstacle hides one                                     |
| plank stack, gable stone, block cart, sacks (`bm-hide-field`)      | 1      | the Rubble Field                                  | planks, gable, cart   | the gable stone stands in the court under the deck; the raider behind it comes as others drop from above |
| tarp lean-to, roof stones, water jars (`bm-hide-roofs`)            | 1      | Gallery Roofs                                     | lean-to, jars         | the lean-to's raider throws the tarp off as he comes                                          |
| fallen gable, timber crib, tarped crates (`bm-hide-pass`)          | 1      | the Passages                                      | gable, crates         | the crib hides loot instead                                                                   |
| two leaning pillars (`bm-heap-props`)                              | 1      | the Fallen Sanctuary                              | no                    | cover from the Ap's hair lash                                                                 |
| crate, rice sacks; water jar, sugar pots; bamboo bundle, jar rack  | 2      | every zone                                        | no                    | loot or nothing; the jar spills a puddle, the oil a slick                                     |
| barricade of blocks and planks (`bm-barricade-break`)              | 3      | the library terrace, the inner gallery            | no, jumped (28 w)     | the raiders behind it lose their cover                                                        |
| thorn fence (`bm-thorn-fence`)                                     | 3      | the causeway's camp, the roof camp, the inner gallery, the court | no     | closes a camp until three blows break it; in the court it is what snags the Ap                |
| old span (`bm-deck-break`)                                         | 3      | the causeway's second breach, the field (twice), the roofs' second bay | no | shakes, then drops a moment after the hero stands on it: 64 w wide, the engine's falling planks |
| weak roof stones (`bm-roof-weak`)                                  | 3      | the second roof                                   | no                    | a dive or a thrown raider cracks them, and they give way into the gallery below               |
| the roof (`bm-roof-break`)                                         | 3      | end of the Gallery Roofs                          | —                     | breaks by itself when the zone is clear: the fall into the Passages                           |
| timber prop (`bm-timber-prop`)                                     | 2      | the cloister hall of the Passages                 | no                    | one blow knocks it out and its block comes down on whoever is under it                        |
| falling vault stones (`bm-falling-blocks`)                         | 2      | the Passages (the squeeze, the landing)           | no                    | dust trickles, a shadow gathers, the stone drops; the first one stays as a step               |
| the swinging block (`bm-derrick`)                                  | 1      | the library terrace                               | no                    | swings across the terrace on its rope on a beat and knocks down whoever it meets              |

A dove (`bm-life-dove`) sits on every obstacle that hides a raider and flies off half a second
before he leaps: the tell. Never broken and never stood on: the naga balustrade and its hoods, the
stone lion, the library, the spirit house and the offerings, the carved stones of `bm-dress-carved`.

## Left to code, not to a second run

- **Old spans.** A span cut from `bm-tile-deck-old` is the engine's falling planks with
  `bm-deck-break`'s three states, `bm-fx-collapse` pieces and a `bm-fx-dust` puff. The run at the
  end of the Rubble Field is the same thing three times in a row, each span dropping a beat after
  the hero leaves it (new: today one span drops under him and that is all).
- **The Sawyer.** He kneels at a post of an old span and saws; a bar fills over him; when it is
  full the span drops with whoever stands on it. Until that is in the game he is a `scrapper` and
  the span drops the usual way.
- **The ferry.** One boat in a lake zone, the raft; the rope as a line through three pulleys; the
  raiders' boat drawn as `bm-dugout` and poled, not raced (the engine's raider boat is one fixed
  kind today).
- **Over and under.** In each roofless bay of the Gallery Roofs the inside of the gallery is
  `bm-pass-back` tinted cool, with one `bm-fx-shaft-cool` shaft and, far inside, a `bm-fx-ap-lure`
  light that drifts away to the right. In the Passages the gaps of the ceiling show `bm-sky-roofs`
  and hanging roots.
- **Daylight in the Passages.** Under each gap in the ceiling a `bm-fx-shaft-cool` shaft, a pool
  on the floor, motes and drips. Between the gaps the zone is tinted 0.25 toward `#243848`;
  raiders' lamps cut a warm round out of it, and the Ap's light a pale one.
- **The lure.** One `bm-fx-ap-lure` light goes ahead of the heroes in the Passages, a screen
  away. It waits over the loot in the flooded stretch, and it waits in the squeeze, where the
  stones fall. Lamps near it gutter. Raiders in its light turn and run past the heroes.
- **Lamps.** Each lit lamp is its sprite, a `bm-fx-flame` frame and a `bm-fx-light` disc that
  breathes a little; a hanging lamp swings through its three positions. The lamps of the court go
  out one by one when the Ap comes.
- **Sun and leaves.** `bm-fx-shaft-gold` shafts lean across the first three zones;
  `bm-fx-dapple` clusters lie on the boardwalk and the roofs and shift a little; its stripes lie
  on the court under the high deck.
- **Wet.** Puddles in the dressing sheets get a `bm-fx-water` ripple now and then; every underside
  strip gets `bm-fx-drips` at random teeth; `bm-fx-mist-low` lies on the moat and among the blocks
  and is gone by the roofs.
- **Water.** `bm-moat-water` in each breach with `bm-moat-lotus` on its surface and
  `bm-fx-water` glints; `bm-pass-water` one block deep over the flooded stretch.
- **Ropes.** The ferry rope, the hoist's ropes, the derrick's rope and the ropes of the plank
  shelves run on to the screen's edge or to their pulley as lines in the colour of the sprite.
- **Turning wheels.** The pulley wheels of `bm-hoist-gear` turn while the hoist moves.
- **The Ap.** Her head and hair are the sprite; `bm-fx-ap-glow`'s disc is drawn behind her and
  its ribbon under her chin, three frames, swaying. Her hair lash, swoop and wisps are
  `bm-fx-ap-moves`. When she puts her light out the disc and the ribbon go and only
  `bm-boss-parts`' unlit face is drawn. When her ribbon crosses a thorn fence it catches: the stub
  frame, sparks, and she hangs there for three seconds.
- **The tint of everything keyed**, from green-gold on the moat to gold on the roofs, cool blue
  in the Passages and blue-jade in the court.
'''
