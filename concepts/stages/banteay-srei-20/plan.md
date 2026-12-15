# Mission 20: Banteay Srei, the rose-stone citadel (draft)

Steel & Dust 2, the finale. A small temple of warm rose-red sandstone, carved finer than any
other, stands inside two walls and a moat among rice fields and sugar palms. The raiders have made
it their last stronghold, and they are doing more than hiding in it: they are prying its carvings
loose, packing them in straw and hauling them out. The hero comes off the boat from Koh Rong in
the last dark before sunrise and fights inward, ring by ring, while the sky turns from teal to red
to gold. In the innermost court, under the three towers, the raiders' king waits on his war wagon
with the sun rising behind him. The Ash King (Sdach Pheh, ស្ដេចផេះ) falls as the sun clears the
towers, the fires go out, and the game ends in the first full daylight of the whole story.

What makes it the finale:

- **It goes inward and it goes up and down.** Over the moat, up onto the wall, down through a
  broken floor into a burning yard, up a hoist onto the sanctuary terrace, and into the court. No
  zone is a flat walk.
- **Raiders hide.** Big things stand on the road (a cart, a boat, a toppled statue, a stack of
  carved blocks) and behind some of them a raider waits and leaps out. New for the game.
- **Fire is part of the ground.** Burning oil, fire along a roof, beams that fall burning, fire
  pots that leave a patch of flame. More effects than any mission before it, every one its own
  picture on black.
- **The dawn moves.** Five skies in one mission, and the light on the stone changes with them.
- **A boss on a machine.** Phase one he fights from a war wagon; phase two it burns and he comes
  down on foot.

## Only the temple

- The stone is always asked for as **"warm rose-red and coral-terracotta sandstone, the red-orange
  of fired clay"**. Krea's magenta key cuts pink, so no prompt asks for pink, and every one says
  "no pink, no purple". Red stone in blue shade mixes to purple, so every keyed stone prompt also
  says "its shaded sides dark brick-brown and deep teal".
- No prompt names the temple or a country. Each says "an ancient Khmer temple citadel".
- Carvings are leaf scrolls, lotus petals and flame shapes: "no figures and no faces". The
  guardian statues are "a kneeling stone guardian statue with a simple round lion-like head worn
  smooth": round shapes, no readable deity.
- Nothing holy is hit or stood on. The towers, the library, the gates, the guardians, the shrine
  and the carvings are never broken. What breaks is the raiders' own: crates, jars, fire baskets,
  mantlets, the siege cart, the crane, the war wagon. When a crate of loot is smashed, the carving
  inside stays whole (`bs-breakables-crates`, `bs-hoist-load`).
- No flags, no banners, no signs, no text. Raider cloth is tents and awnings only. There are no
  cloth poles in this mission (Preah Vihear's read as flagpoles).
- No ladders: the hero cannot climb one.
- The hero's green (`#24be59`) is his alone: leaves are dark olive and gold-green, the rice is
  ripe gold.

## Zones

| Zone              | Screens      | Its own ground                                                                                                         | How it ends                                         | New on the screen                                              |
| ----------------- | ------------ | ---------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------- | -------------------------------------------------------------- |
| Moat Causeway     | 3            | an earth dike, then a laterite causeway over water, broken in the middle: piers, a hanging deck, a plank bridge, boats | a raider gate under the outer gate pavilion         | hidden raiders; raiders poling in on boats                     |
| Gate Wall         | 3            | a paved way, block steps onto the top of the enclosure wall, a hollow under it, a breach, a sunk court                 | the floor past the great gate gives way: a **fall** | the wall-walk high over the plain; the looting seen from above |
| Burning Galleries | 3            | gallery floor, a rubble terrace onto the gallery's roof, hanging decks over fire, a scaffold tower, the siege yard     | the **block hoist** carries him up the terrace wall | fire as ground; beams that fall burning                        |
| The hoist         | 1 wide, 3 up | a plank deck on four chains, 104 w wide                                                                                | it stops at the treadwheel on the terrace's edge    | the screen scrolls up out of the smoke into gold light         |
| Library Terraces  | 2            | carved terraces at three heights, a lintel on pillars, the library's plinth                                            | a walk through the inner gate                       | the cleanest, brightest zone: the temple as it should be       |
| Sanctuary Court   | boss         | a wide paved court, a gallery stub overhead, two lintel ledges, a plinth with the end door                             | the Ash King, then the door                         | the three towers and the risen sun                             |

## Mood and light

One sun, always on the **right**, ahead of the hero, and it comes up as he goes in. Fire is the
second light, low and orange. Shadows are teal-blue, the far side of the colour wheel from the
stone, so the rose-red glows without going pink. Every prompt has one of these, word for word, or
the same light said for its own kind of picture (a rim on a front layer, "from the right on each"
on a sheet of small things).

| Where                     | Time                         | Light, as the prompts say it                                                                                                                                                                                 | Sky plate                                                 |
| ------------------------- | ---------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------- |
| Moat Causeway             | the last dark before sunrise | "lit by the first red-gold light of dawn low from the right and by warm orange torchlight, with cool deep teal-blue shadows on the left sides and undersides"                                                | `bs-sky-first-light`                                      |
| Gate Wall                 | red dawn                     | "lit by low red-gold dawn sunlight from the right with long cool deep teal-blue shadows on the left sides and undersides"                                                                                    | `bs-sky-red-dawn`                                         |
| Burning Galleries         | dawn under smoke             | "lit by hot orange firelight from the lower right and a dull red dawn glow from above, with cool deep teal-blue shadows on the left sides and undersides"                                                    | `bs-sky-smoke`                                            |
| Library Terraces          | sunrise                      | "lit by bright warm gold sunrise light from the right with clear cool deep teal-blue shadows on the left sides and undersides"                                                                               | `bs-sky-sunrise`                                          |
| Sanctuary Court           | the sun is up                | "lit by blazing gold-white sunrise light low from the right with a hot gold rim on the right edges and ember-orange firelight from below, with cool deep teal-blue shadows on the left sides and undersides" | `bs-sky-court`, then `bs-sky-sunrise` when the king falls |
| things used in every zone | —                            | "lit by warm red-gold dawn light from the right with cool deep teal-blue shadows on the left sides and undersides"; tinted per zone in code                                                                  | —                                                         |

- **Colour grade, zone by zone.** Teal and ember (the moat) → crimson-orange and rose (the wall) →
  umber, soot and hot orange (the galleries) → clear gold and coral (the terraces) → white-gold,
  crimson and fire (the court) → clear morning (the end). The stone is the same stone all the way;
  the grade is what the light does to it.
- The sun's disc is painted only in `bs-sky-court`, once, right of the middle, so it sits between
  the middle and the right tower of `bs-court-sanctuary`.
- No flame, glow, spark, smoke wisp, mist or light shaft is painted into a plate or onto a sprite
  (cards and mocks are whole pictures and may show them). Fire holders are painted unlit, or with
  "small hard-edged flames only and no glow"; the flame on them is `bs-fx-flame-small` in code.
  The two exceptions are layers of their own: the smoke ceiling that is the sky of
  `bs-sky-smoke`, and the hard-edged smoke columns of `bs-burn-smoke`.
- Paint it lit, tint it in code. No prompt says "night" or "dark"; the moat is "the last minutes
  before sunrise" and everything in it is asked lit.
- Smoke and flames lean to the **left**: the morning air comes from the sun, into the hero's face.

## Zone maps

**How to read them.** One character is one block, 16 w wide; one line is 16 w of height. A screen
is 24 characters wide. A `=` in the row marked +16 is a walk surface 16 w above the zone's base;
what stands on a surface is drawn in the row above it.

```
=  top strip, the walk line     #  fill                       |  wall face, pier or post
/  \  stair run, steps of 8 w   ~  floating ledge or pier top   -  plank bridge, hanging deck
:  chain                        v  underside: teeth and roots   .  hollow with a back wall
w  the moat                     b  a moored boat                _  timber deck
H  hiding obstacle: a raider waits behind it      h  the same kind of thing, cover only
B  breakable    L  loot    X  fire or a falling beam    *  torch, fire niche, fire basket
A  arch or pillar    S  guardian statue (never broken)    o  offering
G  a gate, behind the fight    E  raider gate (closes the fight)    x  floor that gives way
O  the hoist's treadwheel    [_____]  the hoist    Y  the library    K  the siege throne
D  the end door    W1  where a wave is fought
```

**What the hero can do, and so what the maps may ask.** He walks, jumps and drops. He walks up a
step of 8 w (every `/`), jumps onto anything up to two blocks higher (32 w), jumps a gap of two and
a half blocks (40 w), and drops any height. Every fight is on a flat run of at least seven blocks
(112 w), most on eleven or more. Height is for flavour, loot, short cuts and the raiders' perches,
never a wall in the middle of a fight.

### Moat Causeway (72 blocks, 3 screens): across the water

```
 +96
 +80                                        ::                        GG
 +64                               L        L:               ~~       GG   E
 +48                              ~~~       --                     *  GG   E
 +32                       *   B        *            * B  H    *//===========
 +16     h   B   H  L   *//==============  ~  ~ -----===========#############
   0 ====================################  |  |  bbb ########################
 -16 ####################################ww|ww|wwwwww########################
 -32 ####################################ww|ww|wwwwww########################
wave         W1 ---------  W2 (boats) ---            W3 ------------------
beat 1       2           3   4           5           6            7
     |screen 1               |screen 2               |screen 3
```

| Beat | Where | What happens                                                                                                                                                                                                                                                                                                         | What the player feels                                     |
| ---- | ----- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------- |
| 1    | 0–7   | Out of Koh Rong's door (turned round) onto an earth dike between rice fields. Teal sky, one red-gold band ahead, mist on the water, frogs, a kingfisher on a post. Across the moat: the wall, torches, two smoke columns, three tower tops. Nobody.                                                                  | Quiet, and a long way to go.                              |
| 2    | 8–19  | Wave 1 on twelve flat blocks of dike. A straw stack (`h`) is only a straw stack. The overturned ox-cart (`H`) is not: dust jumps behind it and a Lurker vaults over. A jar, loot.                                                                                                                                    | The first scare: from now on he looks at every big thing. |
| 3    | 20–23 | Two walked steps up onto the causeway between two torches. The row of lotus-bud posts starts (`bs-posts-run`).                                                                                                                                                                                                       | The way in.                                               |
| 4    | 24–35 | Wave 2 on the causeway, water on both sides. Raiders pole in on rafts and jump onto the stones (`boatIn`). A ruined lintel on two piers holds loot two blocks up.                                                                                                                                                    | Open, pressed from both sides.                            |
| 5    | 36–47 | The broken span: twelve blocks of open moat. Over it: a jump to a pier, a jump to the next (or up onto the raiders' deck on chains, with loot), then a plank bridge. A moored boat under the bridge catches a fall; elsewhere the water costs health. The kingfisher dives. Torch flames stand doubled in the water. | Nerve, and the prettiest screen of the zone.              |
| 6    | 48–58 | The far causeway. Wave 3 starts: Fire-pot Throwers on a ledge over the road, and a boat hauled up on the stones (`H`) with a Lurker behind it.                                                                                                                                                                       | Fire from above, a knife from the side.                   |
| 7    | 59–71 | Two steps up to the terrace of the outer gate (`bs-gate-east`). Wave 3 ends here, shut in by the raider gate (`bs-endwall`). It breaks, bats pour out of the passage, and the sky behind the gate has gone red.                                                                                                      | The first wall is his.                                    |

### Gate Wall (72 blocks, 3 screens): up onto the wall

```
+112                                 L
 +96                                 ~~       ::                  GG
 +80                             B        *   ::    B *           GG
 +64                         ================ --  ======          GG
 +48                       ==####vvvvvvvvvvvv    =######==        GG    E
 +32  A  A               ==######......*....A   =#########== B H    b   E
 +16  A  A * B  H   S *==########..L........A  =############==============xxx
   0 ==================##########==============###########################
 -16 #####################################################################
 -32 #####################################################################
wave       W1 --------         W2 ----------                W3 --------
beat 1     2           3       4             5    6         7            8
     |screen 1               |screen 2               |screen 3
```

| Beat | Where | What happens                                                                                                                                                                                                                                         | What the player feels                                            |
| ---- | ----- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------- |
| 1    | 0–5   | Through the gate passage: dark pillars pass in front (`bs-gate-pillars-front`), a shaft of red light lies on the paving.                                                                                                                             | Inside.                                                          |
| 2    | 6–17  | Wave 1 on the paved way between the posts. A guardian still kneels on its plinth (`S`); its twin lies toppled (`H`), and a Lurker is behind it. Lintels roped on skids stand by the road: the first sign of what the raiders are doing.              | Anger. They are taking the place apart.                          |
| 3    | 18–25 | Four block steps, each a jump, up onto the top of the enclosure wall.                                                                                                                                                                                | The climb, and the sky opening.                                  |
| 4    | 26–39 | The wall-walk, 64 w up: wave 2 on fourteen flat blocks with the whole citadel below on the right (gallery roofs, the three towers, the smoke) and the rice plain small on the left. A floating block two up holds loot. Stokers and a Stone Breaker. | The best view in the game so far, and a fight on a narrow place. |
| 5    | 40–44 | The breach. A raider deck on chains hangs in it: hop, hop. Or drop to the ground, walk left through an arch into the hollow under the wall-walk (a fire niche, loot, hanging roots), and come back up three fallen blocks.                           | A choice and a secret.                                           |
| 6    | 45–54 | The far wall-walk, a Fire-pot Thrower's nest, then two block steps down.                                                                                                                                                                             | Catching breath, looking down into the court.                    |
| 7    | 55–68 | The sunk court of the great gate (`bs-gate-great`): wave 3 on twelve flat blocks, closed by the raider gate. The fallen pediment (`H`) hides a Lurker; a mantlet is the raiders' cover. Nobody can be thrown out of a sunk court.                    | The zone's arena under its finest building.                      |
| 8    | 69–71 | Through the great gate. The gallery floor beyond is cracked; it gives way and he falls into the smoke.                                                                                                                                               | A jolt, then heat.                                               |

### Burning Galleries (72 blocks, 3 screens): through the fire

```
 +96                                     :: ::              ::       :     :|
 +80                                     :: :: L            ::       :     :|
 +64                             X   X   :: --___           ::       :     :|
 +48           X    X       ============ --   | |         X --       :     :|
 +32    A            A    ==##..........      | |         X       oH :     :|
 +16    A   B     H  A B==####..L..X.... X  X | | B  H  b X    B ====[_____]|
   0 ===================######===================================############
 -16 ########################################################################
 -32 ########################################################################
wave        W1 --------                          W2, W3 --------
beat 1      2           3     4         5        6               7   8
     |screen 1               |screen 2               |screen 3
```

| Beat | Where | What happens                                                                                                                                                                                                                                                                                                                       | What the player feels                                                         |
| ---- | ----- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------- |
| 1    | 0–6   | The landing: dust, sparks going up, the sky a ceiling of smoke. A long gallery of pillars, half its roof gone.                                                                                                                                                                                                                     | Lost for a second. The air itself is orange.                                  |
| 2    | 7–18  | Wave 1 between the pillars. Two roof beams fall burning, a shadow first (`X`). A stack of carved blocks roped for hauling (`H`) hides a Lurker.                                                                                                                                                                                    | Danger from above and from behind things at once.                             |
| 3    | 19–24 | A terrace of rubble, three jumps, onto what is left of the gallery's roof.                                                                                                                                                                                                                                                         | Up, out of the worst of it.                                                   |
| 4    | 25–34 | Ten blocks of roof. Fire comes up through two holes in it (`X`) and runs along its edge (`bs-fx-firewall`). Under the roof the gallery burns behind its stone windows; it can be walked from the far end, through the flames, for the loot inside.                                                                                 | A hot, narrow run with a dare under it.                                       |
| 5    | 35–43 | A gap with burning oil on the ground. Two raider decks hang over it on chains, the second higher, and lead to the top of a scaffold tower with loot.                                                                                                                                                                               | Rhythm: hop, hop, up.                                                         |
| 6    | 44–59 | The siege yard: waves 2 and 3 on sixteen flat blocks. The roofed siege cart (`H`) hides a Lurker and can then be smashed. A block crane holds a carving on its chain (`X`): a blow to the winch drops it on who stands under it. Fire-pot Throwers on a hanging deck, Mantlet Guards on the ground, crates of carvings everywhere. | The big fight before the top: chaos, then mastery.                            |
| 7    | 60–63 | One step up to the hoist's stone footing. A stack of loot crates (`H`, and this time nobody is behind it), and beside it a candle and a few marigolds somebody left.                                                                                                                                                               | Tension that is not paid off, and a small sign that the place is still loved. |
| 8    | 64–71 | The block hoist against the terrace wall. The lantern lights.                                                                                                                                                                                                                                                                      | The last way up.                                                              |

### The hoist (1 screen wide, 3 screens up, about 10 seconds)

A plank deck on four chains (`bs-lift`) between two timber frames (`bs-shaft-frame`) against the
terrace's great wall (`bs-shaft-wall`). The deck stays near the middle of the screen and everything
behind it scrolls down. The hero can still walk, jump and fight on it.

| Layer                  | Art                                                       | How it moves                                                            |
| ---------------------- | --------------------------------------------------------- | ----------------------------------------------------------------------- |
| sky                    | `bs-sky-smoke`, then `bs-sky-sunrise`                     | still; cross-faded while the wall covers most of it                     |
| smoke                  | `bs-burn-smoke`, `bs-fx-embers`                           | sinks and thins                                                         |
| the terrace wall       | `bs-shaft-wall`, then `bs-tile-terrace-fill`              | scrolls down; sooty and fire-lit at its foot, clean and gold at its top |
| the frames' far posts  | `bs-shaft-frame`                                          | scroll down                                                             |
| the counterweight      | `bs-lift-gears`                                           | comes down past the deck on its own chain at half way                   |
| the deck               | `bs-lift`                                                 | still; jolts when a beam hits a frame                                   |
| fighters               |                                                           |                                                                         |
| the frames' near posts | `bs-shaft-frame`, darkened                                | scroll down a little faster (1.15)                                      |
| the top                | `bs-lift-head`, the treadwheel of `bs-lift-gears` turning | comes down into view and stops                                          |

What happens on the way up: sparks rise with him; a burning beam falls past (`bs-fx-falling`, a
shadow first); fire arrows come in level from a plank landing on the left; a Lurker drops onto the
deck from a frame; the smoke thins, the wall turns from orange to gold, and the first clean
sunlight of the mission falls on the deck. At the top the treadwheel stops and a gangway leads onto
the terrace.

The lift's ready cue is the game's own: Preah Vihear's signal lantern and floor ring
(`pv-lift-signal`, `pv-fx-lift-ready`). No new art.

### Library Terraces (48 blocks, 2 screens): the temple as it should be

```
 +96                              YYY
 +80                         L    YYY
 +64                        ~~~    ~~
 +48                      S     B      H h     A  A
 +32  O                  ==================\\ *A  A*
 +16  O o  S  H   B   S==####################========
   0 ==================##############################
 -16 ################################################
 -32 ################################################
wave       W1 --------     W2 ------------
beat 1     2           3   4               5   6
     |screen 1               |screen 2
```

| Beat | Where | What happens                                                                                                                                                                                                                                                                                      | What the player feels                |
| ---- | ----- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------ |
| 1    | 0–5   | Off the hoist. Clear gold light, clean carved stone, a white frangipani, butterflies, petals on the paving, an offering tray. The smoke is below him now, and the plain is gold to the horizon.                                                                                                   | Relief, and what is at stake.        |
| 2    | 6–17  | Wave 1 on twelve flat blocks between two kneeling guardians. An offering shrine on its pedestal (`H`) hides a Lurker.                                                                                                                                                                             | A fight in a beautiful place.        |
| 3    | 18–21 | Two moulded steps up, each a jump, a guardian on the upper one.                                                                                                                                                                                                                                   | Ceremony.                            |
| 4    | 22–37 | The library court: wave 2 on sixteen flat blocks in front of the library (`bs-library`), the finest building of the mission. Fire-pot Throwers stand on its plinth; a lintel on two pillars holds loot; a stack of loot crates (`H`) hides the last Lurker before the boss; a giant urn is cover. | The hardest wave, in the best light. |
| 5    | 38–41 | A short stair down. War drums start.                                                                                                                                                                                                                                                              | The pull forward.                    |
| 6    | 42–47 | The inner gate: dark pillars pass in front, fire niches on both sides, and the sun's first edge shows between the towers ahead.                                                                                                                                                                   | The last door before the last fight. |

### Sanctuary Court (36 blocks): under the three towers

```
 +96            S    S    S
 +80            S    S    S
 +64                  ~~~
 +48   =====                         DD
 +32   A   A      ~~~                DD
 +16   A   A * h        KKKK  H *//======
   0 ============================########
 -16 ####################################
 -32 ####################################
beat 1       2                   3
     |screen 1               |screen 2
```

| Beat | Where | What happens                                                                                                                                                                                                                                                                                                        | What the player feels                   |
| ---- | ----- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------- |
| 1    | 0–7   | In under a stub of gallery roof on two pillars. The three towers, the sun on the horizon between two of them, fire baskets, the war drum. Three quiet seconds. The siege throne rolls out of the tower's shade.                                                                                                     | The end of the road.                    |
| 2    | 8–27  | The fight, on twenty flat blocks. The gallery stub is shelter from the fire arrows that rain when he beats the drum. The fallen pediment (`h`) is cover from the crossbow's bolts. Two lintel ledges, 32 and 64 w up, lead onto the wagon's deck. In phase two Lurkers leap from behind the toppled guardian (`H`). | Everything the mission taught, at once. |
| 3    | 28–35 | Two steps up to a plinth and the end door: a small sanctuary hall, its doorway lit from inside (`bs-door-end`). When the king falls the fires go out, doves cross the towers, the lotus is open, and the hero walks in.                                                                                             | Peace. The end of the game.             |

## Hiding obstacles

Each is at least 36 w tall and 30 w wide, a solid thing a man can crouch behind. `H` in the maps
hides a raider; the same pictures stand elsewhere with nobody behind them, so the player never
knows.

| Obstacle                   | Art                   | Where                               | Who is behind it                                             |
| -------------------------- | --------------------- | ----------------------------------- | ------------------------------------------------------------ |
| overturned ox-cart         | `bs-hide-field`       | Moat Causeway, the dike             | a Lurker: the mission's first                                |
| rice straw stack           | `bs-hide-field`       | the dike, before the cart           | nobody                                                       |
| boat hauled up on its side | `bs-hide-field`       | the far causeway                    | a Lurker                                                     |
| toppled guardian statue    | `bs-hide-stone`       | Gate Wall, the paved way; the court | a Lurker; in the court, the Lurkers the king's drum calls    |
| fallen pediment            | `bs-hide-stone`       | the great gate's court; the court   | a Lurker; in the court it is the hero's cover from the bolts |
| stack of carved blocks     | `bs-hide-stone`       | Burning Galleries, the gallery      | a Lurker                                                     |
| raider siege cart          | `bs-siege-cart-break` | the siege yard                      | a Lurker; then the cart can be smashed                       |
| stack of loot crates       | `bs-hide-camp`        | the hoist's foot; the library court | nobody at the hoist; a Lurker at the library                 |
| offering shrine            | `bs-hide-camp`        | Library Terraces, the first terrace | a Lurker; the shrine is never hit                            |
| giant stone urn            | `bs-hide-camp`        | the library court                   | nobody: cover                                                |

**How an ambush reads.** Nothing shows until the hero is about 60 w away. Then a glint twice (the
game's `glint.png`), pebbles and a puff from behind the thing, a one-pixel shake, and the raider
vaults over it in a burst of dust and straw (`bs-fx-dust`) and comes down swinging. The tell is
about a second: fair, and still a jolt.

**Game code it needs (later).** A fourth ambush beside `dropIn`, `burrowIn` and `boatIn`
(`src/data/missions/ambushes.js`): `hideIn(kinds)`, tied to a named obstacle. Until then the
obstacle's top is a perch and the wave is a `dropIn`: the engine already lets a raider wait "on a
ledge in sight" and leap off it.

## Things that are alive

- **Water.** Mist lies on the moat (`bs-fx-mist`) and thins as he crosses. Torch flames stand
  doubled in it (`bs-fx-glow`). Frogs leap in as he passes, carp jump, a turtle sits on a log, a
  pond heron lifts off (`bs-life-moat`). A kingfisher sits on a post, dives, and flies off with a
  fish (`bs-life-kingfisher`). Lotus leaves bob when a body falls in; the flowers are closed at
  first light and open in the ending (`bs-life-lotus`). Splashes, ripples, wakes (`bs-fx-water`).
- **Fire.** Every torch, niche, basket and lamp flickers (`bs-fx-flame-small`) with a halo and a
  pool of light on the floor (`bs-fx-glow`). Big fires roll (`bs-fx-flame-big`), fire runs along
  roofs and oil (`bs-fx-firewall`), sparks rise from all of it and embers fall (`bs-fx-embers`).
  Fire shows through the gallery's stone windows. Smoke columns lean left and climb
  (`bs-burn-smoke`).
- **Air.** Ash drifts across the galleries; marigold and frangipani petals cross the terraces
  (`bs-fx-petals-ash`). Bats leave the outer gate as it breaks, a gecko sits on the wall,
  butterflies work the frangipani, and when the king falls doves come back over the towers
  (`bs-life-birds`).
- **Light.** Low shafts through each gate's doorway and between the towers, a patch of light on
  the paving, a rim streak along stone edges (`bs-fx-light`). At the end, rays fan out between the
  towers and a sweep of gold crosses the court (`bs-fx-sunrise`).
- **Small things on the tiles**, on every screen: rice tufts, reeds, pebbles, a mooring peg, a
  torch stake, candles and marigolds (the moat); grass, a fern in a joint, a nest, loose blocks,
  oil lamps (the wall); ash, coals, charred beams, broken tiles, an oil spill (the galleries); a
  potted lotus, petals, a palm-rib broom, an oil lamp (the terraces); and the two story sheets,
  what the people leave (`bs-dress-offerings`) and what the raiders leave (`bs-dress-raiders`).

## Hazards

| Hazard       | Where                                | What it does                                               | Art                                    |
| ------------ | ------------------------------------ | ---------------------------------------------------------- | -------------------------------------- |
| the moat     | Moat Causeway                        | a fall costs health and puts the hero back on the stones   | `bs-moat-water`, `bs-fx-water`         |
| fire pot     | from the far causeway on             | bursts and leaves a patch of fire for two seconds          | `bs-fx-fire-arrows`, `bs-fx-firewall`  |
| falling beam | Burning Galleries, the hoist         | a shadow, then a burning beam                              | `bs-fx-falling`, `bs-fx-flame-small`   |
| roof fire    | the gallery roof                     | flame comes up through two holes in turn                   | `bs-fx-flame-big`                      |
| burning oil  | the gallery gap; any smashed oil jar | a strip of fire on the ground                              | `bs-breakables-jars`, `bs-fx-firewall` |
| hoist load   | the siege yard                       | a blow to the winch drops the block on who stands under it | `bs-hoist-load`                        |
| fire arrows  | the hoist, the court                 | a volley from off screen; shelter under the gallery stub   | `bs-fx-fire-arrows`                    |

Already in the game and used again with no new art: the powder keg, the campfire.

## Enemies

Old raiders come back (`knife`, `assassin`, `scrapper`, `sentry`, `sling`, `stoker`, `shield`,
`bomber`, `brute`, `juggernaut`, `monk`). Four new ones and the boss. All are the game's own
invented raiders: krama scarves, leather, timber, rope and bronze. The batch asks for **reference
and key-pose pictures only**; walk loops come later from PixelLab.

| Id        | Name             | Size    | What it does                                                                            | Stands in until its frames exist |
| --------- | ---------------- | ------- | --------------------------------------------------------------------------------------- | -------------------------------- |
| `lurker`  | Lurker           | 64×64   | waits behind an obstacle and leaps out with two rice sickles; fast, light               | `assassin`                       |
| `firepot` | Fire-pot Thrower | 64×64   | lobs clay fire pots from a perch; each leaves a patch of fire                           | `bomber`                         |
| `mantlet` | Mantlet Guard    | 64×64   | walks behind a plank shield as tall as his shoulder; hit him from behind or from above  | `shield`                         |
| `breaker` | Stone Breaker    | 64×64   | the looter who pries carvings loose: a slow overhead hammer blow that cracks the ground | `brute`                          |
| `pheh`    | the Ash King     | 256×160 | boss                                                                                    | the Gravel Khan's body (`khan`)  |

### The boss: the Ash King (Sdach Pheh, ស្ដេចផេះ)

The raiders' king, the one every warlord of the sixteen missions before answered to. A very tall
man in a cuirass of dark bronze scales and a short charcoal-grey mantle, under a bronze helm with a
crest of five flame-shaped tongues: he has taken the temple's flame gable for his crown. He
carries a long-handled war axe with a curved blade set in a hooked haft (the Khmer _phkak_) and a
bronze fire basket on a chain.

Why a man and not a guardian of the temple: a guardian would be a holy thing for the hero to
smash, and this stage hits nothing holy. And the last boss of the story should be the one who gave
the orders.

**Phase one: the siege throne** (`bs-boss-throne`). A four-wheeled war wagon with a studded front
shield, a great crossbow, his chair on a raised deck, fire pots and a war drum.

| Move      | What he does                                              | Warning                                          | Art                                              |
| --------- | --------------------------------------------------------- | ------------------------------------------------ | ------------------------------------------------ |
| Bolt      | the crossbow shoots a burning bolt level across the court | the bow creaks back, a glint                     | `bs-fx-fire-arrows`, lance in `bs-fx-boss-light` |
| Fire pots | three pots in three arcs; each leaves a patch of fire     | he lifts the first                               | `bs-fx-fire-arrows`, `bs-fx-firewall`            |
| Roll      | the wagon rolls across the court and back                 | the wheels grind, dust at the hubs               | wheel dust and wagon shadow in `bs-fx-boss`      |
| Drum      | he beats the war drum: fire arrows rain on the open court | three rings from the drum, shadows on the paving | drum lines in `bs-fx-boss`, `bs-fx-fire-arrows`  |

The hero shelters from the rain under the gallery stub and from the bolt behind the fallen
pediment, climbs the two lintel ledges while the wagon stands, and fights the king on its deck.

**Phase two** (half health): the wagon burns (`bs-boss-throne-break`, `bs-fx-flame-big`) and he
comes down on foot. The sun stands clear of the horizon and the plate is lifted toward white-gold
in code.

| Move         | What he does                                                              | Warning                                 | Art                                                              |
| ------------ | ------------------------------------------------------------------------- | --------------------------------------- | ---------------------------------------------------------------- |
| Axe cleave   | a wide cut in front of him                                                | he draws the axe back over his shoulder | slash arc in `bs-fx-boss`, fire arc in `bs-fx-boss-light`        |
| Censer whirl | whirls the burning fire basket round him on its chain                     | the chain rattles out                   | ring in `bs-fx-boss` and `bs-fx-boss-light`                      |
| Fire line    | drags the basket along the paving: a line of fire runs the court's length | sparks at his feet                      | `bs-fx-firewall`, burning trail in `bs-fx-boss-light`            |
| Leap         | leaps onto a lintel ledge and comes down on the hero                      | his shadow                              | landing dust in `bs-fx-boss`, flame pillar in `bs-fx-boss-light` |
| Call         | strikes the gong: Lurkers leap from behind the toppled guardian           | the gong's ring                         | `bs-court-props`                                                 |

**The end.** The helm falls and rolls (`bs-boss-weapons`); he drops to his knees. The fire baskets
go out one by one, the smoke thins, `bs-sky-court` fades to `bs-sky-sunrise`, rays fan between the
towers (`bs-fx-sunrise`), doves cross, petals fall. Nobody is killed on a temple's paving: he
kneels, beaten. The hero climbs the steps and goes in at the end door. Then `bs-card-ending`.

## Tile kit

One block is 16 w. A walked step is half a block (the stair run), a jumped step one block. Each
zone's pieces are painted in that zone's light from the right.

| Piece                        | Moat Causeway                                                    | Gate Wall                                    | Burning Galleries                                     | Terraces and Court                                       |
| ---------------------------- | ---------------------------------------------------------------- | -------------------------------------------- | ----------------------------------------------------- | -------------------------------------------------------- |
| top strip with its lip       | `-moat-top`: a laterite kerb with dry grass and palm leaf strips | `-wall-top`: a rose-red coping over laterite | `-burn-top`: a scorched slab edge with ash and embers | `-terrace-top`: a torus moulding over a lotus-petal band |
| left and right end caps      | `-moat-caps`                                                     | `-wall-caps`                                 | `-burn-caps`                                          | `-terrace-caps`                                          |
| inner fill                   | `-moat-fill`: laterite                                           | the moat's                                   | the terrace's, sooted in code                         | `-terrace-fill`: smooth rose-red blocks                  |
| underside                    | `-moat-under`: roots, water weed, drops                          | the moat's                                   | `-burn-under`: charred beam ends, soot                | `-terrace-under`: stone teeth, dry roots                 |
| jumped steps, up and down    | `-moat-steps`                                                    | `-wall-steps`                                | `-burn-steps`: rubble                                 | `-terrace-steps`                                         |
| floating pieces 1, 2, 3 wide | `-moat-ledges`: piers that stand in the water                    | `-wall-ledges`                               | `-burn-ledges`: fallen roof slabs                     | `-terrace-ledges`                                        |
| vertical face                | `-moat-face`                                                     | the moat's                                   | the terrace's, sooted                                 | `-terrace-face`                                          |
| small dressing               | `-moat-dress`                                                    | `-wall-dress`                                | `-burn-dress`                                         | `-terrace-dress`                                         |

(Every name starts with `bs-tile`.) Shared by every zone: `-blocks-carved` (eight single blocks
to drop into any wall), `-rubble` (broken blocks and fallen carvings), `-arches` (a corbel arch, a
pillar, a stump and a lintel on piers: the last two are platforms), `-backwall` (the teal-blue
back of every hollow), `-bridge` and `-bridge-ends`, `-hanging` (decks on chains), `-braziers`
(fire niches, bracket baskets, standing torches, fire bowls), `-stairs-run` (the walked flights).

The kit goes into the game the way Ta Prohm's and Preah Vihear's did: one atlas a zone
(`kit-bs-moat.png` and so on), named by the zone's `tiles`.

## Layers, zone by zone

| Zone              | 0.03                                  | 0.1–0.25                                                                   | 0.45 near                                                                     | 1.0 play plane                                                                                                | front                                                                  |
| ----------------- | ------------------------------------- | -------------------------------------------------------------------------- | ----------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| Moat Causeway     | `bs-sky-first-light`                  | `bs-moat-far` 0.12, `bs-burn-smoke` 0.15 (two columns), `bs-moat-mid` 0.25 | `bs-moat-near`, `bs-gate-east`                                                | the moat kit, `bs-posts-run`, `bs-moat-water`, `bs-moat-boats`, the bridge, the hanging deck, `bs-hide-field` | the front run of `bs-posts-run`, `bs-moat-front` 1.3, `bs-fx-mist` 1.1 |
| Gate Wall         | `bs-sky-red-dawn`                     | `bs-wall-far` 0.12, `bs-burn-smoke` 0.15, `bs-wall-mid` 0.25               | `bs-wall-near`, `bs-gate-great`                                               | the wall kit, `bs-posts-run`, `bs-hide-stone`, `bs-endwall`                                                   | `bs-gate-pillars-front` 1.2, `bs-stone-front` 1.3                      |
| Burning Galleries | `bs-sky-smoke`                        | `bs-burn-far` 0.12, `bs-burn-smoke` 0.2, `bs-burn-mid` 0.25                | `bs-burn-near`                                                                | the burn kit, `bs-tile-arches`, the hanging decks, `bs-siege-cart-break`, `bs-hoist-load`, `bs-lift`          | `bs-burn-front` 1.3, `bs-fx-embers` 1.3                                |
| The hoist         | `bs-sky-smoke`, then `bs-sky-sunrise` | `bs-burn-smoke`                                                            | —                                                                             | `bs-shaft-wall`, `bs-shaft-frame`, `bs-lift`, `bs-lift-head`                                                  | near posts 1.15                                                        |
| Library Terraces  | `bs-sky-sunrise`                      | `bs-moat-far` 0.12 and `bs-wall-mid` 0.25, both hazed gold                 | `bs-terrace-near`, `bs-library`, `bs-court-sanctuary` coming into view at 0.3 | the terrace kit, `bs-hide-camp`, `bs-lift-head`                                                               | `bs-gate-pillars-front` 1.2, `bs-stone-front` 1.3                      |
| Sanctuary Court   | `bs-sky-court`                        | `bs-burn-smoke` 0.1 (one thin column)                                      | `bs-court-sanctuary` 0.3, `bs-court-props`                                    | the terrace kit, `bs-hide-stone`, `bs-boss-throne`, `bs-door-end`                                             | `bs-stone-front` 1.15                                                  |

Every layer is made for side-scrolling: a clear outline, pieces standing apart with gaps, nothing
cut by the picture's edge, the lowest part of each plate pale and plain behind the fighters, and
front layers kept below row 150.

## The end door

Koh Rong ends on its own door, and this mission starts on that door turned round, so this batch
holds only Banteay Srei's END building: the final exit, a small sanctuary hall on the plinth at
the court's right end (`bs-door-end`, four seeds). It follows the door rules to the letter:
three-quarter view from the front left, steps on the left rising to a porch, the left side wall
holding the only open doorway, the front wall turning away to the right with no door, and the
sentence about one flat level ground line with nothing under it. Its inside is "deep warm brown
shadow with one tiny gold oil lamp flame far inside, not pure black": for the last door of the
game the dark has a light in it.

## Assets and what each one is for

The whole list, with sizes and how to cut each, is in `prompts.md`. In short:

| Group                         | Jobs | For                                                                                                                           |
| ----------------------------- | ---- | ----------------------------------------------------------------------------------------------------------------------------- |
| sky plates and cards          | 9    | five skies (the court's twice), the mission card, the summary, the ending picture                                             |
| Moat Causeway                 | 6    | far, middle, near, front, the moat's water, boats                                                                             |
| Gate Wall                     | 5    | far, middle, near, the stone front layer, the gate pillars that pass in front                                                 |
| Burning Galleries             | 5    | far, middle, near, front, the smoke columns                                                                                   |
| Library Terraces              | 3    | near, the library (twice)                                                                                                     |
| Sanctuary Court               | 3    | the three towers (twice), the king's camp                                                                                     |
| set pieces                    | 6    | the outer gate, the great gate (twice), the raider gate, the row of posts, the hoist's head                                   |
| tile kits                     | 28   | moat 8, wall 5, galleries 6, terraces and court 9                                                                             |
| shared kit pieces             | 9    | carved blocks, rubble and fallen carvings, arches, back wall, bridge and its ends, hanging decks, fire holders, the stair run |
| small dressing                | 2    | what the people leave, what the raiders leave (and four more sheets inside the kits)                                          |
| breakables and hazards        | 5    | crates, jars and fire basket, mantlet, siege cart, block crane                                                                |
| hiding obstacles              | 4    | stone (twice), field, camp                                                                                                    |
| effects on magenta            | 7    | debris, falling beams, dust, arrows and pots, the boss's, ash and petals, water                                               |
| fire, light and mist on black | 9    | two flames, a fire wall, embers, glows, shafts, mist, the boss's light, the sunrise                                           |
| life                          | 4    | kingfisher, the moat's animals, lotus, doves, bats and a gecko                                                                |
| loot                          | 1    | food and treasure                                                                                                             |
| zone mocks                    | 4    | moat, wall, galleries, court: targets for composition, nothing is cut from them                                               |
| the block hoist               | 6    | the wall plate, the frames (twice), the lift (twice), wheels and chain                                                        |
| raiders                       | 4    | Lurker, Fire-pot Thrower, Mantlet Guard, Stone Breaker                                                                        |
| boss                          | 6    | the Ash King (twice), the siege throne (twice), its broken states, his weapons                                                |
| the end door                  | 4    | one prompt, four seeds                                                                                                        |

130 jobs: one batch, `scripts/batch1.json`, seeds 3001–3099. Ten are `-b` second seeds and the
door has three more. The range has 99 seeds, so past 3099 the count starts again at 3001 on other
prompts.

## Rules from the missions before

- **One batch, one pod session.** No test round. The risky prompts are in the batch twice, the
  second time as a `-b` job on the next seed; the door has four seeds.
- **Body only.** Raiders, the boss, the war wagon and the hoist say "no flames, no glow, no smoke
  … nothing touching the edges of the picture".
- **Nothing woven or meshed.** Open timber frames are fine: wide gaps key clean.
- **A broken thing is one thing in two or three states, left to right**, or two rows.
- **Light effects go on flat black**, not magenta.
- **Undersides are drawn large**: "only about ten big blocks across … a thick band across the top
  third", in 16:9, as the fix rounds of Ta Prohm and Preah Vihear had to ask.
- Pink behind a sheet is often off magenta: run `purekey.py` before `key`. It takes strong pink in
  the paint for background too, which is why the stone is never asked pink and the lotus and the
  frangipani are white.

## Not decided

- **Dawn or dusk.** The brief allowed either. This plan uses dawn, because Koh Rong is at night
  and because ending the whole game at sunrise is the better last picture. If the user wants dusk,
  the same art serves: the words "dawn" and "sunrise" become "dusk" and "sunset" and the order of
  the sky plates is turned round.
- **The boss's name.** "Sdach Pheh" (ស្ដេចផេះ, "king of ash") is a guess at good Khmer: check it.
- **The siege throne.** A boss on a war wagon is new for the game and needs code (a platform that
  rolls and can be stood on). If that is too much, he fights on foot from the start and the wagon
  stands burning at the back of the court as scenery.
- **`hideIn`.** The hidden raiders need a new ambush kind; `dropIn` from the obstacle's top is the
  stand-in.
- **An ending picture.** `bs-card-ending` is in the batch for a screen after the last boss. The
  game may not have such a screen yet.
- **The guardians.** They are asked as round worn shapes with lion-like and monkey-like heads. If
  any comes with a readable face or as a figure, it is not used.
- **Bake the tiles or draw them live**: as on the last two missions, the export script decides.
