# Banteay Srei (mission 20): quality review, round 1

Reviewer: a fresh Fable reviewer who did not build the stage. Date 2026-12-14. Build: worktree
`.claude/worktrees/banteay-srei` (branch `claude/banteay-srei`), played in the real game on port
8955, mission index 19, in a browser tab of the reviewer's own (closed at the end). No server was
started or stopped, and nothing in the game's code or art was changed.

How it was looked at: the game's own loop was held in that tab and every tick was the game's own
`tick`, called by hand. The hero came out of the entry door (the game's own way in from mission 19)
and walked the whole road once with a held key, jumping at walls and gaps. He stopped before seven
covers until their raiders had leapt, and raiders were knocked out with the game's own `knockOut`
about 170 ticks after they came on screen. He was kept at full health. Every frame was drawn by
the game's own `renderFrame` onto a canvas of the reviewer's at the game's full size (768 by 432).
All five zones were also looked at screen by screen with the camera set by hand, 192 px apart. The
fall was kept every 10 ticks from 0 to 190, the hoist every 22 ticks from 0 to 506. The boss was
seen at the start, in six moves started by hand with the game's own `startMove` (Crescent Dash,
Crossbow Bolt, Fire Pot, Burning Leap, Fire Line, Ash Tempest), in the War Drum his own brain
opens with at half health, through his fall, the loot time and ALL CLEAR.

Shots are in `round-1/` (120 files). `z1…z5-pan-cam<cameraX>` and `join…-pan-…` are whole frames
with the camera set by hand, `…-walk-…`, `…-fight-…` and `…-sheet` whole frames from the walk,
`amb-z<zone>-x<world x>` a cover from tell to leap (sixteen cells at twice the game's pixel),
`fall-…` and `hoist-…` the rides (the labels are the ride's ticks), `boss-1…8` the boss,
`zoom-01` to `zoom-16` close crops at three to six times the size. World x is the game's own; a
zone's offset is world x less its left wall (Moat 300, Wall 1752, Galleries 3204, Terraces 4656,
Court 5724). Screen positions are in the game's pixels (384 by 216).

**Result: FAIL. Fourteen marks of the forty-two are under 8. The Gate Wall and the Library Terraces
are very good and close. The Sanctuary Court and the two rides are not yet at the bar: the court
has a support that reads as a ladder, a sky darker than the zone before it and no daylight after
the king falls; the fall and the hoist are bare tile walls where the plan promised events.**

## Final scores

| Zone              | Environment | Composition | Visual effects | Lighting | Colour grading | Tile map and terrain |
| ----------------- | ----------- | ----------- | -------------- | -------- | -------------- | -------------------- |
| Moat Causeway     | 8.5         | 8           | **7.5**        | 8        | 8              | **7.5**              |
| Gate Wall         | 9           | 8.5         | **7.5**        | 8.5      | 9              | 8                    |
| Burning Galleries | 8.5         | **7.5**     | 8              | 8        | **7.5**        | **7.5**              |
| Library Terraces  | 9           | 8.5         | 8              | 8.5      | 8.5            | 8                    |
| Sanctuary Court   | 8           | **7.5**     | **7.5**        | **7**    | **7**          | **7**                |

| Ride      | Environment | Composition | Visual effects | Lighting | Colour grading | Tiles and edges |
| --------- | ----------- | ----------- | -------------- | -------- | -------------- | --------------- |
| The fall  | **7**       | **7.5**     | **7**          | **7.5**  | 8              | **7**           |
| The hoist | **7**       | **7**       | **6.5**        | **7.5**  | 8              | **7**           |

## The user's rules, one by one

| Rule                                                                     | Verdict                                                                                                                                                                                                                                                                                                                    |
| ------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Rose stone warm, never purple, no magenta fringes                        | **Met.** Counted on 23 cameras over the whole road: 0.00% magenta pixels, 0.00% pixels with blue at or over red. No fringe seen in any crop.                                                                                                                                                                               |
| No ladders, nothing that reads as one                                    | **Broken once.** The court's higher lintel (world ≈ 5920–5968) stands on a column of six red blocks with dark gaps between them: rungs (`zoom-13-z5-lintel-pillar-cam5724`, `z5-pan-cam5724` screen 200, 120–165).                                                                                                         |
| Doors flat on one ground line; entry is Koh Rong's end door turned round | **Met.** The entry is the keeper's storehouse on the dike's line (`zoom-01-entry-door-cam0000`, `entry-sheet`). The end door stands on the plinth's one line (`zoom-14-z5-end-door-cam5724`). Two small things: the storehouse is still in cold daylight white, and the end door's hall is cut by the screen's right edge. |
| Terrain never flat                                                       | **Met** in four zones (piers, a hanging deck, a plank bridge, a boat, block steps, the wall-walk, a hollow, a breach, a roof, decks, a scaffold, three terraces, lintels). The court is one flat floor with two lintels and a plinth, which is right for a boss.                                                           |
| Obstacles with raiders hidden behind them                                | **Met.** Seven covers played from tell to leap; all work and all read (`amb-z1-x550-cart`, `amb-z2-x1952-guardian`, `amb-z2-x2704-pediment`, `amb-z3-x3436-blocks`, `amb-z3-x4004-siege-cart`, `amb-z4-x4856-shrine`, `amb-z4-x5216-crates`).                                                                              |
| Small assets on the tiles                                                | **Met** in every zone but the rides (see "What is good").                                                                                                                                                                                                                                                                  |

## What is good and should not be touched

- The Gate Wall is the best zone: the red dawn sky, the gallery roofs and towers behind, the
  toppled guardian and the frangipani, the wall's face with its door, fire niches, grilles, carved
  panels, vines and a lizard (`zoom-05-z2-wall-face-tiles-cam1920`), the hollow with its torch and
  chest (`z2-hollow-set-by-hand-cam2340`), and the great gate over the sunk court
  (`z2-raiders-on-gate-dark-wing-set-by-hand-cam2520`).
- The Library Terraces: clean gold light, the treadwheel, the offering shrine, the stone lantern,
  bowls, marigolds and frangipani (`zoom-11-z4-terrace-dressing-cam4656`), the library itself
  (`z4-pan-cam4848`).
- The moat's small things: the spirit house, the stilt house, rice sheaves, the kingfisher on its
  post, lotus on the water, the moored boat under the bridge, the hauled-up boat
  (`zoom-02-z1-dike-dressing-cam0192`, `z1-pan-cam0768`, `z1-pan-cam0960`).
- Both walked joins: the front pillars hide the change of sky, so no seam shows in the sky at any
  camera (`join1-walk-sheet`, `join4-walk-sheet`).
- The fire: oil fires, the gallery's fire, torches and fire niches all move (26–32% of their
  pixels change in 30 ticks). The Ash Tempest fills the court's floor (`boss-7-ash-tempest-t150`).
- Fighters read everywhere they were tried. Mean brightness of a raider's box against the same
  box empty: the Lurker 42 on 75 before the great gate's dark wing, 39 on 81 before the moat's dark
  bush, 55 on 116 before the library's dark wing; the weakest place is inside the burning gallery
  (Lurker 47 on 68), still a gap of 21.

## Marks under 8, with fixes

### Moat Causeway

**Visual effects 7.5.**

- The two smoke columns over the citadel never move: 0.0–0.3% of their pixels change in 200 ticks
  (world ≈ 640–700, `z1-pan-cam0384`, `z1-fight-w1-cart` 530 ticks later, the same shape). Give
  them a slow rise and a lean to the left, as the plan says.
- The water is all but still (1.4–1.7% in 30 and 200 ticks; `z1-pan-cam0768`). The plan asks for
  mist on the water and torch flames doubled in it; neither shows.
- The cover's tell is one flat dark-brown lump with two dots (`amb-z1-x550-cart`, cells `tell+3`
  to `glint`). It reads as a tuft of hair, not dust. Make it lighter, dithered and rising.

**Tile map and terrain 7.5.**

- The hanging deck's two chains run from the deck to the top of the screen through open sky, 136
  px, held by nothing (world 932–972, `z1-pan-cam0768`, screen 165–205, 0–135). Hang it from a
  timber gantry on the two piers, or from a beam in view.
- A hard vertical cut in the ground half way along the first join: the moat's brick stops and the
  wall's paler block begins on one column, with courses that do not line up (world ≈ 1602,
  `zoom-04-join1-ground-seam-cam1344`). The front pillar stands 60 px to its right and hides
  nothing of it. Move the cut under the pillar or blend three tiles.

### Gate Wall

**Visual effects 7.5.**

- The smoke column over the towers is still (0.4–0.8%; world ≈ 2050, `z2-pan-cam1728`).
- The floor that gives way shows nothing before it goes: no crack, no dust, no sag (world
  2824–2904, `z2-fall-floor-waiting`, `fall-sheet-a` cells `ride0`–`ride30`). The plan says the
  floor is cracked. Paint the cracks and shed dust while the exit waits.
- The plan's shaft of red light on the paving in the gate passage is not there (world 1752–1850,
  `join1-walk-cam1658`).

Small, no mark lost: the breach's hanging deck has the same chains to the sky (world 2352–2392,
`z2-pan-cam2112`); the brazier's halo at world ≈ 2310 is as big as a sun and stands left of
centre in a zone whose sun is on the right (`z2-wall-walk-breach-x2340`, screen 145, 60).

### Burning Galleries

**Composition 7.5 and colour grading 7.5.**

- The far tree line carries a flat pale sage shape behind every palm, cut to a scalloped outline.
  Against the dark smoke sky it is the brightest and flattest thing on every screen of the zone
  and reads as a cut-out, not as haze (`zoom-08-z3-treeline-backing-cam3396`, `z3-landing-cam3204`
  screen 200–384, 55–115, `z3-pan-cam3780`). Darken it to an umber-orange three steps under the
  sky, dither its top edge, or drop it in this zone. The same shape is teal in the moat
  (`zoom-03-z1-treeline-backing-cam0384`) and cream in the wall and terraces, where it costs less.

**Tile map and terrain 7.5.**

- The gallery's roof is a clean deck with four rubble heaps. The plan's two holes with fire coming
  up and the fire along its edge are not there (world 3588–3748, `z3-roof-x3640`,
  `z3-roof-end-x3745`).
- Three hanging decks and the hoist hang on chains from the sky on two screens, eight chains in
  all with nothing over them (world 3788–3836, 3868–3908, 4068–4116, `z3-pan-cam3588`,
  `z3-pan-cam3780`). Give them the roof's broken beams or a crane arm to hang from.
- No terrace wall stands behind the hoist: the yard's temples run on behind it, so nothing says
  where the hoist goes (world 4260–4356, `z3-pan-cam3972`, `z3-hoist-waiting-x4200`).

Small: the falling beam's warning could not be seen on the ground in 45 ticks of it
(`z3-falling-beam-x3452-sheet`, cells `t5`–`t45`); the smoke columns are still here too (0.1–0.2%).

### Sanctuary Court

**Tile map and terrain 7.** The ladder (rule table above). Rebuild the higher lintel's support as
one carved pillar or two, with no bands across it (world ≈ 5920–5968). The lower lintel's short
legs have the same bands (world ≈ 5864–5912) and the terraces' two (world ≈ 4776, 5016); they are
too short to read as ladders but should change with it.

**Colour grading 7 and lighting 7.**

- The court's sky is dark teal with brown cloud: darker than the terraces before it, which are
  bright morning (`join4-walk-sheet`, cells `cam5204` to `cam5314`; `z5-pan-cam5724`). The dawn
  runs backwards at the last step. The plan asks for white-gold; lift the plate to gold and pale
  blue.
- After the king falls nothing changes: the same dark sky stands behind ALL CLEAR
  (`boss-8-fall-sheet`, `ending-sheet`). The plan's change to the sunrise plate, the fires going
  out and the first full daylight are the mission's ending and are missing.
- The three towers are umber and grey, not rose (`z5-pan-cam5724`). Backlit is right, but they
  need a rose-gold rim on their right edges.
- The fan of light that comes with his fall leans from the upper left down to the gong, while the
  sun is low on the right (`zoom-15-z5-light-burst-cam5724`, `boss-8-after-fall-t480`). Turn it to
  come from the right.

**Visual effects 7.5 and composition 7.5.**

- That fan then stands as it is over the middle tower for the rest of the mission, 600 ticks and
  more (`ending-sheet`). Let it sweep or fade into the new daylight.
- The end door's hall is cut by the screen's right edge, about two fifths of it gone
  (`zoom-14-z5-end-door-cam5724`). Move it 30 px left or widen the zone.
- Known and not scored: the king fights in Gravel Khan's body with a sword; there is no war wagon,
  no crossbow and no drum beaten (`boss-2-crossbow-bolt`, `boss-4-half-health-war-drum`).

### The fall

- **Environment 7, tiles and edges 7.** The shaft is the wall kit's fill and nothing else for 70
  ticks (`fall-ride060`, `fall-ride100`). At ticks 120–140 a band of dark blocks hangs across the
  open smoke sky with sky above and below it (`fall-ride130`, screen 0–384, 65–90). Give the shaft
  broken floors, roots and a lit opening, and end it in a ceiling that belongs to the gallery.
- **Visual effects 7, composition 7.5, lighting 7.5.** The burning beams are flat black bars with
  red lines (`fall-ride060`, screen 40–135, 170–180). A brown dither lies over the hero from tick
  60 to 110 and greys him out (`fall-ride100`, screen 150–180, 90–120). Draw the haze behind him
  and give the beams flame and a glow.

### The hoist

- **Visual effects 6.5.** Nothing happens in 520 ticks. No sparks, no falling beam, no fire
  arrows, no Lurker, no counterweight, no treadwheel turning (`hoist-sheet-a`, `hoist-sheet-b`).
- **Environment 7, composition 7.** The wall is the kit's fill from edge to edge for about 250
  ticks, with two thin posts and four small niches (`hoist-ride132`, `hoist-ride286`). The plan's
  `bs-shaft-wall`, frames and gears are not on screen.
- **Tiles and edges 7.** At ticks 66–110 the wall's foot is a band of blocks with the yard's sky
  and trees under it: the wall floats (`hoist-sheet-a`, cells `ride66`–`ride110`). At ticks
  330–420 a square hole in the wall shows the far trees as a flat picture (`hoist-ride418`,
  screen 235–355, 170–216). Tile repeats show: the same crack on every block of a course.
- **Lighting 7.5.** The wall does go from sooty to gold, which is right; the deck and the hero do
  not change with it.

Seen and not scored: the hero held his running pose for the whole ride. He was walked on with a
held key, so this may be the reviewer's driving.

## Small things on passed marks

1. The same curved crack is on every block of one course of the fill, twelve in a row
   (`zoom-12-z4-fill-tiles-cam4848`; also the moat and the wall, `zoom-04-…`).
2. The entry storehouse is cold white in a red dawn (`zoom-01-entry-door-cam0000`).
3. A raider hides behind the offering shrine (`amb-z4-x4856-shrine`); the plan says nothing holy
   is used so. A crate stack would do.
4. The plan's raiders poling in on boats, the raider gates that shut a fight in, and the crane
   that drops its block were not seen anywhere.

## What this review did not cover

- One walk only. Three covers were not played from the tell: the boat (its raider was out before
  the hero stood still, `z1-boat-lurker-out`), the moat's straw and the galleries' crates and the
  terraces' urn (cover only, nobody behind).
- Everything was judged from still frames ticked by hand, with no sound. Motion was counted as the
  share of pixels that change between two frames, with the camera set by hand from the court.
- Screen edges were not counted column by column. The hollow, the gallery's inside and the
  lintels' tops were not walked; raiders were set there by hand.
- Camera positions between a ride's two ends (2904–3204, 4356–4656) cannot be reached and were
  not judged.
