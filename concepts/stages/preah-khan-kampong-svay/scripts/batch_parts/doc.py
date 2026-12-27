# the words of prompts.md round its tables; make_batch.py fills in the counts and the tables
HEAD = '''# Preah Khan of Kampong Svay: the Krea paintings and their words

The first art of this mission: {jobs} Krea jobs in `scripts/batch1.json` (names `pk-…`, seeds 22001–{last}), in the order of the
tables below. The {twins} riskiest prompts are in it twice, the second time as a `-b` job on the next seed. `scripts/batch-fringe.json` has 12 more, the fringes that
hang under the grounds (seeds from 22901), and a second round painted 66 (names `-r2`, `-r2b`). Together they are 216 paintings, and they are in no commit.

**Most of them are not in the game.** Its scenery is cut from ChatGPT's paintings (`chatgpt/prompts.md`) and its small moving things are PixelLab's
(`pixellab/orders.md`). `build/picks.md` lists the few of these paintings that scripts still cut from, Krut before all. The three raiders were painted
and are not used, nor are the block sheets of the ground (`pk-tile-<zone>-blocks`): the ground is cut from ChatGPT's strips (`build/kits.md`). So read the
columns "Layer or use" and "How to cut" as what each was ordered for, not as what is on the screen.

`scripts/make_batch.py` wrote both `scripts/batch1.json` and this file from `scripts/batch_parts/`: change a word there, run
`python3 scripts/make_batch.py` again and format the two files, so they never drift apart.

## Paint one again

`concepts/runpod/` (the script that rents a machine, and its password) is not in the repository. Without it, any ComfyUI with the Krea 2 models that
`scripts/template.json` names will do: put its address into `COMFY_URL` and leave out the lines of the pod.

```bash
python3 concepts/runpod/comfy_pod.py up        # prints the pod's COMFY_URL when it is ready
cd concepts/stages/preah-khan-kampong-svay
export COMFY_URL=https://<pod>-8188.proxy.runpod.net
export COMFY_PASSWORD=$(cat ../../runpod/.comfy-password)
python3 scripts/gen.py scripts/batch1.json     # or a file with only the jobs you want
python3 scripts/fetch.py scripts/batch1.json
python3 ../../runpod/comfy_pod.py down         # the pod bills until this runs
```

At about 13 s a painting on the pod, the whole batch takes about {minutes} minutes. Paintings land in
`~/ComfyUI-Shared/output/preah-khan-kampong-svay/`. Always set `COMFY_URL`: without it `gen.py` queues on the ComfyUI of the machine itself, which
takes minutes for each. The same words and seed give the same painting.

**Seeds.** This mission owns the seeds 22001–22999. A job keeps the seed it was first given (`scripts/seeds.json`, which `make_batch.py` reads and
adds to), and a new job takes the seed after the highest ever given. So taking a job out moves no other job's seed, and no seed comes twice.

## Rules in every prompt

- **Flat from the side, no tops.** The game's camera looks straight at the side of everything.
  "Straight side view" alone lets the painter turn a crate or a raft until its top shows, so
  `make_batch.py` passes every prompt through `../flat_view.py`, which adds "flat with no
  perspective, only the front faces are visible and the top surfaces are not visible" to each prop,
  vehicle and deck, and "flat with no perspective" to each building and background piece. The doors
  and the boss stay a little turned on purpose. A painting that shows a top or a second side is
  rejected.
- **Paint it lit, and say from where.** One sun, on the **right**, ahead of the hero: he walks
  west into the late afternoon, and the sun sinks as he goes. Light falls on right sides and top
  edges; shadows lie on left sides and undersides and reach to the left. Every prompt has one of
  these, word for word, or the same light said for its own kind of picture (a rim on a front
  layer, "on each" on a sheet of small things):
  - Laterite Road: "hot white-gold dry-season afternoon sunlight from the upper right with dusty
    teal-blue shadows on the left sides and undersides",
  - the Dry Baray and the three open skies: "low amber-gold late afternoon sunlight from the right
    with long dusty teal shadows on the left sides and undersides",
  - the Outer Wall, the landing terrace and the lily moat: "low orange late afternoon sunlight from
    the right with a hot gold rim on the right edges and deep dusty teal shadows on the left sides
    and undersides",
  - the Fallen Galleries and the fall's shaft: "warm amber sunlight slanting in low from the upper
    right with cool dusty teal-green shade on the left sides and undersides, mid-bright and not
    dark",
  - the Garuda Court: "dull copper-orange dust-storm sunlight from the right with a thin hot
    orange rim on the right edges and deep umber-teal shadows on the left sides and undersides,
    mid-bright and not dark",
  - things used in every zone, the elephant, the carts, the raft and the end door: "warm gold
    afternoon sunlight from the upper right with dusty teal shadows on the left sides and
    undersides"; code tints them to the zone.

  Raiders and the boss face right, so the sun is on their fronts: "rim light … on his front" and
  shade "on his back". Five sheets are light itself and say so instead (`pk-fx-light`, `pk-fx-flame`,
  `pk-fx-water`, `pk-fx-sparks`, `pk-fx-boss-light`).
- **Rust-red, straw-gold, ochre and grey-buff, with dusty teal shade.** Laterite is rust-red,
  sandstone grey-buff, dry mud pale grey-tan, grass and bamboo straw-gold. "No pink, no purple" is
  in all {jobs} prompts; every plate that is not keyed adds "no violet", and two of the skies "no
  red": an orange sky drifts to pink and to blood red.
- **One ground, one painting.** A zone's ground comes from its one block sheet only
  (`pk-tile-<zone>-blocks`); no other job paints a
  piece of walkable ground. What else is walked on is a built thing with a name and a shape of its
  own (the bridge, the landing terrace and its stair, the scaffold, the rope bridge, the roof that
  breaks, the decks, the raft), never a tile. Each zone has one palette, said word for word in its
  block sheet and, after "in the same colours as the ground tiles of its zone", in every stone job
  that joins its tiles (its back wall, its built set pieces, its dressing sheet):
  - Laterite Road: "rust-red laterite, red-brown earth, ochre dust, straw-gold dry grass and deep
    dusty teal-blue shade, not black",
  - the Dry Baray: "pale grey-tan dry mud, chalk-white cracked crust, clay-brown bands, bleached
    straw and deep dusty teal shade, not black",
  - the Outer Wall: "rust-red laterite, grey-buff sandstone, ochre sand, hot orange-gold highlights
    and deep dusty teal shade, not black",
  - the Fallen Galleries: "grey-buff sandstone, ochre stains, charcoal-grey lichen, warm amber
    highlights and cool dusty teal-green shade, not black",
  - the Garuda Court: "ochre wind-blown sand, grey-buff sandstone, rust-red laterite kerbs,
    copper-orange highlights and deep umber-teal shade, not black".

  A block sheet says "one single painting", "every piece in the same colours … and in the same
  light", "the same border thickness and rounding on every piece", the stones "the same size on
  every piece", "the fill evenly patterned so it repeats", "straight sides and level tops between
  the rounded corners" and "nothing standing on the pieces". It never asks for a grid, a number, a
  tile line or a label: a model draws them, and the cutter finds the grid itself.
- **No black areas.** Shade is deep dusty teal. No prompt says "night" or "dusk": the galleries
  and the court are "mid-bright and not dark". Doorways show "warm brown shadow and not
  black"; cracks are "teal-brown and not black"; kites, mynas and buffalo are "not pure black".
- **Dry.** Nothing is wet but the baray's last pool and the moat. Leaves are "dusty olive, sage
  and straw-gold dry leaves" with "no bright emerald green" (the Moss Shade's `#24be59` is his
  alone); only the lily pads are fresh green, "sage and olive".
- **No dust, haze, smoke, glow or light shaft in a plate or on a sprite.** They were asked for as
  twelve pictures on flat black. A lit torch on a keyed sheet shows
  "a small bright flame and no halo painted round it". Only the two cards and the six mocks may
  show dust: nothing is cut from them. The elephant and the carts say "no dust, no dust trails".
- **Body only.** The elephant, the carts, the raft, raiders and the boss say "no dust, no dust
  trails, no motion lines, no glow … nothing touching the edges of the picture … whole and
  complete".
- **The temple is real; what the raiders built is ours.** Laterite ramparts and bridges of narrow
  corbel arches, sandstone galleries with curved roofs carved like tiles, false windows of turned
  balusters, colonettes, lintels and flame-shaped pediments, lotus-bud towers: the temple's own
  era and shapes. The scaffold, the carts, the stages, the barricades, the crane and the ferry are
  the raiders' and the villagers' and our own design.
- **Carving is leaf scrolls and lotus petals.** Every carved stone says "carved only with leaf
  scrolls and lotus petals, no figures, no faces". Niches hold "an empty lotus pedestal". Three
  things are the exception, each on purpose and each whole, calm and never near a blow: the Garudas
  of the court's wall (`pk-court-wall`, `pk-garuda-figure`, and as "simple pale shapes" in
  `pk-moat-far`), the stone elephants (`pk-damrei`) and the frieze of geese (`pk-landing-west`),
  and the face tower far off (`pk-stung`). The Garuda prompts say
  "whole, calm … serene and dignified … no damage to the figures, no ropes".
- **Nothing holy is hit or stood on.** The spirit house, the stone elephants, the island temple,
  the face tower, the shrine niche, the Garuda wall and the court's last doorway stand behind the
  fight and never break. What breaks is the raiders' own. No skulls, no bones, no blood: the dry
  bed has shells and dead reeds, and its dressing sheet says "no bones, no skulls".
- **Animals are never hurt.** The elephant, the oxen and the buffalo say "calm and unhurt, no
  wounds, no chains, no goad marks". The elephant was tied with a rope, and the rope is broken.
- **No flags, no signs, no marks.** Crates, sacks and iron bars say "no marks and no letters";
  hides and cloth are plain; the krama strip on a spear is "a plain strip of cloth and not a
  flag"; the road post is "plain … no letters on it". The loot has "no coins, no gems".
- **Nothing woven, meshed or see-through.** Decks are open, with "no roof, no canopy, no nets";
  hides are "stretched tight and solid … no holes"; tubs are "solid wooden"; windows are "turned
  stone balusters carved solid on the wall and not see-through"; ropes are "drawn as solid bands";
  the scaffold's bays and the wheels' spokes are thick, with flat magenta between them.
- **A broken thing is one thing in two or three states, left to right**, or two things in two
  rows.
- **A hiding obstacle is big and solid**: "as tall as a standing man's chest and wider than it is
  tall … solid with no holes to see through" (36 w tall and 30 w wide or more in the game).
- **The door stands on one flat line.** Both door prompts carry, word for word: "the steps and the
  building stand together on one flat level ground line along the very bottom, nothing under them,
  no roots, no rocks, no leaf piles, no slope, the bottom edge is a straight horizontal line", and
  "no plants at its foot".
- **No ladders.** The scaffold and the loading stage say "every bay … square and as tall as a
  standing fighter so it reads as a scaffold and not as a ladder" and "no rungs"; the tile sheets
  all say "no ladders".
- **Krea draws key poses, not loops.** The elephant's walk and the oxen's trot are four key poses
  each, for another tool to animate from. The four loops in the batch (`pk-fx-dust-part`,
  `pk-fx-dust-devil`, `pk-life-leaves`, and the flames) are each "the same thing in N frames".
- **No text anywhere.**
- `gen.py` adds the magenta sentence and the style line itself.

## Sizes

**w** is a world pixel: the view is 384 × 216 w, the road's surface is row 184. **s** is a sprite pixel, half a world pixel: fighters, props and effects are
stored twice as fine. The hero is 60 s tall. A `21:9` painting is 1568 × 672, a `16:9` 1368 × 768, a `1:1` 1024 × 1024 and a `9:16` 768 × 1368.

Look at every painting before it is used, for a letter, a flag, a ladder, a figure or a face where none was asked, pink, black shade, or a Garuda that is not
whole and calm.

## The jobs

Parallax 1.0 is the play plane. `once` means drawn one time at its place. The second column is
the seed, or the two seeds where the job has a `-b` twin. The tables are in the batch's own
order.

'''

TAIL = '''
## The second seeds

| Job | Why it has a twin |
| --- | ----------------- |
{twin_rows}

`pk-door-end-tall` is a third picture of the door, with a taller tower, on a seed of its own.

## The second round

66 paintings, the first round's weak ones asked for again, most of them "drawn as a flat side elevation like an architect's drawing with no perspective". Their
words are not in `batch1.json`; each picture carries its own (the PNG field `prompt`). These three are still cut from (`build/picks.md`); `gen.py` puts the words
for the magenta and the style behind each:

**`pk-breakables-crates-r2`** (seed 22537, 16:9, magenta): pixel art sheet of 4 separate game sprites, straight side view, each drawn as a flat side elevation like an architect's drawing with no perspective, a straight horizontal line along the top edge, no top surface, no visible lid, rim or opening seen from above, no second side face, no depth, two rows with wide gaps of flat magenta between them: top row a wooden raider supply crate bound with rope, seen exactly from the front, only the front face, the top edge one straight line, a flat square of planks; and a tub of wooden staves full of palm sugar, seen exactly from the side, its rim one straight line with its lid hidden behind it; bottom row a heap of broken crate planks with gourds rolling out, seen from the side as a low pile; and a low heap of loose curved staves lying side by side, seen from the side as a low pile, with round brown cakes of palm sugar spilled among them, no ring, no tub standing; sun-bleached wood, rope and cane lit by warm gold afternoon sunlight from the upper right with dusty teal shadows on the left sides and undersides, no marks and no letters, the shade deep dusty teal and not black, no ladders, no flags, no signs, no symbols, no people, no text, no dust clouds, no haze, no smoke, no glow, no light rays, no pink, no purple, no black areas, clear readable details, dark outlines.

**`pk-breakables-jars-r2`** (seed 22539, 16:9, magenta): pixel art sheet of 4 separate game sprites, straight side view, each drawn as a flat side elevation like an architect's drawing with no perspective, a straight horizontal line along the top edge, no top surface, no visible lid, rim or opening seen from above, no second side face, no depth, two rows, each small with a wide magenta margin on all four sides and wide gaps of flat magenta between them: top row a tall clay water jar seen exactly from the side, a wooden lid seen edge-on as a thin band on its top; and a stand of three round clay pots hanging side by side on a bamboo carrying pole between two forked sticks, every pot seen exactly from the side with its mouth hidden behind its rim, no opening showing; bottom row a low pile of curved clay shards seen from the side, no jar standing; and a bamboo pole snapped in two lying in one straight line on the same flat foot line among clay shards, the two forked sticks fallen beside it, no pots hanging, no stand; warm red-brown clay and straw-gold bamboo lit by warm gold afternoon sunlight from the upper right with dusty teal shadows on the left sides and undersides, no holes facing the viewer, no cast shadows, nothing dark under the pieces, the shade deep dusty teal and not black, no ladders, no flags, no signs, no symbols, no people, no text, no dust clouds, no haze, no smoke, no glow, no light rays, no pink, no purple, no black areas, clear readable details, dark outlines.

**`pk-dress-looters-r2b`** (seed 22534, 16:9, magenta): pixel art sheet of separate small game set dressing sprites of temple looters at work, straight side view, each drawn as a flat side elevation like an architect's drawing with no perspective, a straight horizontal line along the top edge, no top surface, no visible lid, rim or opening seen from above, no second side face, no depth, every block, crate and pedestal seen exactly from the front, only the front face, the top edge one straight line, two rows, each on its own flat foot line: a block of sandstone carved only with leaf scrolls and lotus petals, no figures, no faces, half boxed in a timber crate frame; a low timber stone sledge on two log rollers seen end-on as two circles, with a plain block roped on it; three iron pry bars, a wooden mallet and four wedges leaning upright together; a stack of four empty crates one on another; a tripod of three poles with a pulley block and a hanging rope; a sandstone lintel carved with leaf scrolls lying on two logs with a rope round it; a heap of packing straw and plain hide wraps seen from the side as a low mound; an empty moulded stone pedestal with pale fresh chisel marks on its front; bleached timber, rope, iron and grey-buff sandstone lit by warm gold afternoon sunlight from the upper right with dusty teal shadows on the left sides and undersides, no statues, no marks and no letters on the crates, the shade deep dusty teal and not black, no ladders, no flags, no signs, no symbols, no people, no text, no dust clouds, no haze, no smoke, no glow, no light rays, no pink, no purple, no black areas, clear readable details, dark outlines.
'''
