# Mission 17: Koh Ker (draft)

Steel & Dust 2, the jungle pyramid. From the cliff of Preah Vihear the road drops into the dry forest
of the north, to a king's lost capital the trees took back a thousand years ago: Koh Ker (កោះកេរ).
Its great temple is a steep pyramid of seven tiers that stands above the canopy. Raiders are
stripping it: they pry the carved stones off the tiers, lower them on hoists and cart them out by
ox-cart, and all that is left of the statues is their feet on the pedestals. It is the last morning
of the dry season, and the first storm of the rains builds all day. The hero walks out of a laterite
rest house in the green-gold morning, fights along the cart road through the outer ruins, crosses
the moat on its broken causeway and through the Red Gate, rides the raiders' treadwheel hoist onto
the pyramid, and fights up it tier by tier while the trees fall away below him and the storm climbs
the sky. On the bare top, under the raiders' great crane, the Stone Breaker (Me Thmor, មេថ្ម) waits,
and the storm breaks over the fight.

The mission is new for the game in four ways:

- **a real climb.** The stage goes up from the forest floor to above the canopy: three lift rides
  with the screen scrolling up, and ground that rises inside every zone,
- **the sky gets bigger.** The Jungle Road has a roof of leaves and a few gaps of sky. On the moat
  the sky opens. On the tiers the treetops are at eye level, then under the hero's feet. On the top
  there is nothing but sky,
- **enemies that hide.** A raider crouches behind an ox-cart, a fallen lintel, a supply stack, and
  vaults out when the hero comes near,
- **storm light.** A day that turns: soft green-gold morning, hot white midday, then the last hard
  sun against a wall of slate-blue thundercloud, with lightning and rain on the top. Preah Vihear
  was a red sunset lit from the right; this is lit from the upper left and ends cold and blue.

Ta Prohm is also a jungle temple. This one must not look like it: Ta Prohm was wet, mossy, grey-green
stone under silver roots in honey light. Koh Ker is dry forest, rust-red laterite and red brick,
honey-buff sandstone streaked with charcoal lichen, and above the trees bare bleached stone under a
storm.

## Only the looters, never the temple

- The enemies are the game's own raiders, here as looters. No real army, no modern weapon.
- Nothing holy is hit or stood on, as on Kulen and Preah Vihear. The fight is on earth, causeway,
  tier paving and the raiders' own timber. The cover the raiders hide behind is cover, not a
  breakable. What breaks is the raiders' own: crates, jars, their palisade, their hoist.
- Carvings are leaf scrolls and lotus petals: no figures, no faces. A looted statue is shown only
  as an empty pedestal with two broken stone feet, which is how the real place was left.
- No flag, banner, sign or text. Cloth is tarp and hide; every prompt that has a tarp or a rope end
  in the wind says "no flags".

## Zones

The mission always goes up. Each zone has its own kind of ground and its own light.

| Zone          | Screens        | Ground                                                                                                                                          | Light                                                                               | New in the game                                         |
| ------------- | -------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------- | ------------------------------------------------------- |
| Jungle Road   | 2.5            | rust-red laterite earth held by roots: a root bank, a dry gully under a fallen trunk, the platform of a brick ruin, the looters' yard           | soft green-gold morning from the upper left, blue-green shade, mist low on the road | the entry building; raiders that hide behind cover      |
| The Moat      | 3.5            | a broken laterite causeway over water: gaps, pier stumps, a bamboo bridge on the water, an islet of fallen sanctuaries, the Red Gate's platform | bright late morning, teal shade, glints on the water                                | water under the fight; the pyramid whole across it      |
| Hoist ride    | 1 wide, 3 up   | the deck of a treadwheel hoist, 100 w wide                                                                                                      | turns from late morning to white midday                                             | the first lift: the trees close round, then fall below  |
| Lower Tiers   | 3              | sandstone tier paving with a grass lip: a torn gap with a looters' tunnel under it and scaffold decks over it, a higher terrace                 | hard white-gold midday, short teal shadows                                          | the treetops at eye level; a cave in the pyramid's core |
| Pedestal ride | 1 wide, 4 up   | the flat top of a looted pedestal on a crane hook, 88 w wide                                                                                    | turns from midday to storm light                                                    | the canopy sinks out of sight; the wind starts          |
| Upper Tiers   | 3              | bare bleached stone: a fallen corner over open air, a bamboo bridge, hanging blocks, the last stair                                             | hard sun against a slate-blue storm wall, wind from the right                       | lightning on the iron-tipped mast                       |
| Last ride     | 1 wide, 1.5 up | the pedestal again                                                                                                                              | the first rain                                                                      | a short ride into the storm                             |
| The Summit    | boss           | the top platform's paving, the great empty pedestal as a step, the crane over it                                                                | the last fierce sun under the thunderstorm, then rain                               | a boss the lightning arms                               |

## The three rides

A ride is a short zone, one screen wide, as on Preah Vihear: the lift stays near the middle of the
screen and everything behind it scrolls down. The hero can walk, jump and fight on it. It starts
when the zone's last raider is down and every hero stands on it (the lantern lights and the bell
rings: Preah Vihear's `pv-lift-signal` and `pv-fx-lift-ready`, used again).

### Hoist ride (after The Moat, about 14 seconds)

A plank deck (`kk-lift-deck`) in a timber tower against the pyramid's first tier. A great
treadwheel (`kk-treadwheel`) at the tower's foot turns as it rises.

| Layer                        | Art                                     | How it moves                                      |
| ---------------------------- | --------------------------------------- | ------------------------------------------------- |
| sky                          | `kk-sky-moat`, then `kk-sky-tiers`      | still; swapped while the wall covers it           |
| treetops                     | `kk-canopy-sea`                         | starts above the deck, sinks past it to eye level |
| the pyramid's wall           | `kk-shaft-low`, `kk-tile-tier-backwall` | scrolls down                                      |
| the tower's far posts        | `kk-tile-lift-frame`                    | scrolls down                                      |
| the deck                     | `kk-lift-deck`                          | still; shakes when a block hits it                |
| fighters                     |                                         |                                                   |
| the tower's near posts       | `kk-tile-lift-frame`, darkened          | scrolls down, a little faster (1.15)              |
| boughs at the screen's edges | `kk-road-canopy`, `kk-tiers-front`      | pass downward in the first half                   |
| the top                      | `kk-hoist-head`                         | comes down into view and stops                    |

What happens on the way up: the wheel groans and the moat drops away; boughs close in from both
sides and parakeets burst out of them; Pry Raiders on the first terrace lever blocks off the lip
(a shadow warns on the deck); two Lurkers swing in on ropes from the boughs; the deck clears the
crowns and the whole canopy lies level with the hero's feet, with the first grey anvil in the sky.

### Pedestal ride (after the Lower Tiers, about 14 seconds)

A looted pedestal on a pallet, slung under the hook of a bamboo derrick (`kk-lift-pedestal`,
`kk-derrick`). No tower: it hangs in the open and sways.

| Layer              | Art                                           | How it moves                                             |
| ------------------ | --------------------------------------------- | -------------------------------------------------------- |
| sky                | `kk-sky-tiers`, then `kk-sky-storm`           | still; swapped while the wall covers it                  |
| treetops           | `kk-canopy-sea`                               | sinks from eye level to the bottom of the screen and out |
| the pyramid's wall | `kk-tile-tier-backwall`, then `kk-shaft-high` | scrolls down; the stone turns from honey to bleached     |
| the pedestal       | `kk-lift-pedestal`                            | still; sways a few degrees, more as the wind rises       |
| fighters           |                                               |                                                          |
| leaves on the wind | `kk-fx-leaves`                                | start to cross from the right to the left                |
| far lightning      | `kk-fx-lightning` (cloud flash)               | flickers in the storm wall near the end                  |
| the top            | `kk-derrick` (its boom)                       | swings the pedestal in over the terrace                  |

What happens on the way up: raiders drop from the terraces that pass; a Stone Porter rides the
counterweight box down past the hero and swings at him; the last crown sinks under the screen; the
light goes hard and the wind comes; thunder.

### Last ride (after the Upper Tiers, about 7 seconds)

The pedestal again, on the second derrick, up the last tier. `kk-shaft-high`'s upper half scrolls
past, the first fat drops fall (`kk-fx-rain`), a bolt hits the summit's mast above, and the gantry
crane comes down into view. No fight on it: a held breath before the boss.

## Mood and light

One sun, always on the **upper left**, behind the hero. The storm comes from the **right**, ahead
of him. Every prompt says where the light comes from.

| Where                                 | Time                                | Light, as the prompts say it                                                         | Shadow          | Sky plate      |
| ------------------------------------- | ----------------------------------- | ------------------------------------------------------------------------------------ | --------------- | -------------- |
| Jungle Road                           | early morning                       | soft green-gold morning sunlight slanting from the upper left                        | cool blue-green | `kk-sky-road`  |
| The Moat, lower hoist shaft           | late morning                        | bright warm late morning sunlight from the upper left                                | cool teal-blue  | `kk-sky-moat`  |
| Lower Tiers, upper hoist shaft        | midday                              | hard white-gold midday sunlight from high on the upper left, short shadows           | cool teal-blue  | `kk-sky-tiers` |
| Upper Tiers, The Summit, upper shafts | early afternoon, the storm arriving | fierce white-gold storm light from the upper left, a hot pale gold rim on left edges | deep teal-slate | `kk-sky-storm` |
| things used in every zone             | —                                   | warm white-gold sunlight from the upper left; tinted per zone in code                | cool teal-blue  | —              |

- No sun disc is painted anywhere. The storm wall is painted only in `kk-sky-storm`; `kk-sky-tiers`
  has its first anvil in the top right corner.
- The colours are rust-red, honey-buff, olive and sage, white-gold, teal and slate-blue. A storm
  pulls a painting toward purple and black, so the storm plates say "no violet" and "no black
  areas" and the riskiest has a second seed. Brick is "rust-red and burnt-orange". Lotus, orchids
  and the egret are white: nothing keyed is pink.
- No mist, light shaft, glow, lightning or rain is painted into a plate or onto a sprite. They are
  pictures on flat black, drawn additive in code: `kk-fx-light`, `kk-fx-lightning`, `kk-fx-rain`,
  `kk-fx-boss-light`, and Ta Prohm's `tp-fx-mist` and `tp-fx-motes`, used again.
- Paint it lit, tint it in code. No prompt says "dark" or "night". The tunnel's back wall is "cool
  teal-blue shade … not black".
- The hero's green (`#24be59`) is his alone: leaves are olive, sage and bottle green with
  straw-gold dry ones.

## The storm

- **Jungle Road, The Moat:** still air. Mist lies on the road, haze on the water, leaves hang.
- **Lower Tiers:** heat. A first breath moves the grass on the lips. Cumulus climbs.
- **Pedestal ride, Upper Tiers:** the wind comes from the right, against the hero. Grass, tarp
  corners, rope ends and flames lean to the left; leaves stream to the left; the storm wall fills
  the right of the sky and flickers. Every so often a bolt hits the raiders' iron-tipped mast.
- **The Summit:** thunder. In the boss's second phase the rain comes, slanting to the left, and the
  lightning comes down on the crane.

## Zone maps

**How to read them.** One character is one block, 16 w wide; one line is 16 w of height. A screen
is 24 characters wide and 13 lines tall. The number at the left is how high a fighter's feet are
when he stands in that line; the ground under him is drawn in the line below. "Where" in the
tables counts blocks from the zone's left end.

```
=  top strip, the walk line     #  fill                       |  wall face
/  stair up, steps of 8 w       \  stair down                 _  scaffold deck, crane beam
~  floating ledge, hung block   -  bridge (trunk, bamboo)     :  rope or chain
v  underside: teeth and roots   w  water                      .  hollow
C  ox-cart of looted stone      K  collapsed brick shrine     F  fallen lintel on its jamb
P  toppled pillar on its basin  Q  pried blocks on a sledge   R  raider supply stack
Y  crated pedestal on a sledge  b  hide wind-break            !  a raider hides behind this cover
T  great tree    t  termite mound   p  pedestal with stone feet   o  low obstacle
G  the Red Gate, behind the fight   E  the palisade (closes the fight)   A  arch, prop, crane leg
S  the great stair, behind      s  the spout    c  candles, offering    h  the planked shaft mouth
*  lamp, fire bowl   B  breakable   L  loot   X  hazard   [D]  a door building   [__]  a lift
<  the storm wind blows this way            W1  where a wave is fought
```

**What the hero can do, and so what the maps may ask.** He walks, jumps and drops. He walks up a
step of 8 w (every `/`), jumps onto anything up to two blocks higher (32 w), jumps a gap of two
and a half blocks (40 w), and drops any height. No ladder anywhere. Every fight is on a flat run
of at least ten blocks (160 w). Height is for flavour, loot, short cuts and the ambush, never a
wall in the middle of a fight.

**The whole mission is one climb into the storm:**

| Part          | Height gained                | Sky                                   | New on the screen                                  |
| ------------- | ---------------------------- | ------------------------------------- | -------------------------------------------------- |
| Jungle Road   | +32 w, then down to the bank | gaps of lemon and aqua between crowns | a roof of leaves; the pyramid's tip over the trees |
| The Moat      | +48 w                        | hot blue, cumulus piling              | the pyramid whole; water                           |
| Hoist ride    | three screens                | turns to white midday                 | the canopy closing in, then level with the feet    |
| Lower Tiers   | +64 w                        | huge, the first anvil top right       | treetops at eye level                              |
| Pedestal ride | four screens                 | turns to storm                        | the canopy sinking away; wind                      |
| Upper Tiers   | +80 w                        | the storm wall on the right           | the forest tiny below; lightning                   |
| Last ride     | a screen and a half          | rain starts                           | the gantry                                         |
| The Summit    | the top                      | storm all round                       | nothing higher                                     |

The play plane is always lit on its left and top edges and stands as a clear shape: against pale
haze on the road, against bright water and sky on the moat, against the pale back wall on the
tiers, and against pale canopy haze on the top. Nothing dark sits behind the fighters.

### Jungle Road (2.5 screens): out of the door, into the trees

```
 +64
 +48                         L               L
 +32                        ~~              ~~~    B R!  X L
 +16                       T          B K!        ===========\\
   0 [D]     B   C!   t //======----==============#############\\
 -16 ===================######.    =#############################
 -32 #########################*L  =##############################
 -48 #########################====###############################
wave         W1 -------              W2 ---------  W3 -------
beat 1      2           3     4     5             6          7
     |screen 1               |screen 2               |screen 3
```

| Beat | Where | What happens                                                                                                                                                                                                          | What the player feels                                     |
| ---- | ----- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------- |
| 1    | 0–6   | The hero comes down the steps of the laterite rest house (`kk-door-entry`). Mist on the road, shafts through the leaves, butterflies, a hornbill crossing far off. Over the trees, small and pale: the pyramid's top. | Quiet. "That is where I am going."                        |
| 2    | 7–18  | Wave 1 on the cart road. The looters' ox-cart stands loaded with carved stone, its oxen grazing behind it. The leaf tuft over the cart twitches: the first Lurker vaults out.                                         | The stage's new trick, shown once, alone, on open ground. |
| 3    | 19–24 | A walked rise onto a bank held by the roots of a forest giant; a root ledge above it with loot.                                                                                                                       | The ground starts to rise.                                |
| 4    | 25–30 | A dry gully. Over it, the fallen trunk of a giant (`kk-bridge-trunk`). Under the bank's overhang, a hollow with a spirit shrine, a lamp and loot; three block steps climb out the far side.                           | A choice and a secret.                                    |
| 5    | 31–44 | Wave 2 on the platform of a ruined brick sanctuary, the tower in strangler roots behind. A collapsed shrine hides a Lurker; a slinger stands on a fallen lintel across two stumps.                                    | Pressure from above and from behind cover at once.        |
| 6    | 45–55 | Wave 3 in the looters' yard: a supply stack (a Lurker), a tripod hoist with a block hanging over the path (cut its rope on them), crates.                                                                             | Their stuff, used against them.                           |
| 7    | 56–59 | Steps down to the moat's bank. The roof of leaves ends.                                                                                                                                                               | The sky opens.                                            |

### The Moat (3.5 screens): the pyramid across the water

```
+112                                                                              : :  ||
 +96                                                                              : :  ||
 +80                                                                              : :  ||
 +64                                                                              : :  ||
 +48                                                                 B  C!  p  * [___] ||
 +32              ~~~                       L P! A      *  GGG * E//=====================
 +16            B     F!      B            ========== s===========#######################
   0   p p  //============  ===== =      ==########vv  ##################################
 -16 =======##############ww#####w#----==##########wwww##################################
 -32 #####################ww#####w#wwww############wwww##################################
 -48 #####################ww#####w#wwww############wwww##################################
wave           W1 -------                  W2 -----    W3 ------     W4 -------
beat 1        2           3            4             5 6            7            8
     |screen 1               |screen 2               |screen 3               |screen 4
```

| Beat | Where | What happens                                                                                                                                                                                                            | What the player feels                    |
| ---- | ----- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------- |
| 1    | 0–8   | The bank: two pedestals with only stone feet on them, a mooring post, dragonflies. Across the water, the whole pyramid, seven tiers, with tiny cranes on it and cloud piling behind.                                    | Awe, and anger at the empty pedestals.   |
| 2    | 9–20  | Wave 1 on the causeway, water on both sides. A fallen lintel leans on its jamb (a Lurker); a slinger on a lintel across two stumps; a monitor lizard slides off into the water.                                         | Fighting on a road with edges.           |
| 3    | 21–33 | The broken spans: a jumped gap, a short run, then the wide gap: one pier stump to hop to, and a bamboo bridge lying low on the water. A fish jumps. A fall is a splash, a little health, and back on the last pier.     | Nerve, with a soft landing.              |
| 4    | 34–47 | The islet of toppled sanctuaries: shore, two block steps, then wave 2 on ten flat blocks. A toppled pillar on its basin (a Lurker), a doorway that stands alone, roots hanging to the water under the islet's overhang. | A fight in a graveyard of buildings.     |
| 5    | 48–49 | A jumped gap. A stone spout in the gate platform's wall pours into the moat (`kk-life-spout`); white lotus; an egret takes off.                                                                                         | A breath.                                |
| 6    | 50–62 | The Red Gate: wave 3 on its platform, the brick tower behind, fire baskets lit, the raiders' bamboo palisade across the passage. Break the palisade to go on.                                                           | The zone's own arena under its landmark. |
| 7    | 63–75 | The inner court, two walked steps up: wave 4 among the looters' loot, a second ox-cart (a Lurker), crated carvings, a Stone Porter.                                                                                     | The size of the theft.                   |
| 8    | 76–83 | The pyramid's first tier fills the right of the screen. The hoist's wheel stands still, the lantern lights.                                                                                                             | One way on: up.                          |

### Lower Tiers (3 screens): level with the treetops

```
+128                                                SS                  :: ||
+112                                                SS                  :: ||
 +96                                                SS              L   :: ||
 +80                                               c  *            ___  :: ||
 +64                               B     X   o  B  ====   B R!   o     [__]||
 +48                             ==================####======================
 +32                 L         __############################################
 +16                ___      __  vvvvvv######################################
   0         B   Q!        __      A   ######################################
 -16 ======================       * R!L######################################
 -32 ######################============######################################
wave        W1 ---------           W2 ----------         W3 ---------
beat 1      2              3       4               5     6             7
     |screen 1               |screen 2               |screen 3
```

| Beat | Where | What happens                                                                                                                                                                                                                                                                                                  | What the player feels            |
| ---- | ----- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------- |
| 1    | 0–6   | Off the hoist onto the terrace. The canopy lies level with the hero's feet; the tiers still to climb stand behind in three steps against a huge sky.                                                                                                                                                          | Height, for the first time.      |
| 2    | 7–21  | Wave 1 on the terrace. A stack of pried blocks on a sledge (a Lurker); a slinger on a scaffold deck; a Pry Raider on the terrace above levers a block down (its shadow warns).                                                                                                                                | Looking up as well as ahead.     |
| 3    | 22–33 | The torn tier. The looters have ripped the facing off and dug into the red core. Over: three scaffold decks step up to the higher terrace. Under: drop into the tunnel, lamps and timber props, a supply stack at its end (a Lurker in the dark) and the zone's best loot; come back out the way you went in. | A secret with teeth.             |
| 4    | 28–45 | Wave 2 on the higher terrace, 18 flat blocks. A tripod hoist holds a block over the middle. A squirrel runs the wall; geckos.                                                                                                                                                                                 | The big fight, clean and wide.   |
| 5    | 46–49 | The great stair, face-on behind: too steep and too broken to climb. On its landing, one block up, candles and an offering somebody still brings.                                                                                                                                                              | Quiet. The place is still loved. |
| 6    | 52–65 | Wave 3 in the crane yard: a supply stack (a Lurker), column drums, a slinger on a high scaffold deck, a Stone Porter.                                                                                                                                                                                         | Pressed from three heights.      |
| 7    | 66–71 | The derrick. A looted pedestal hangs on its hook a hand above the paving. The lantern lights.                                                                                                                                                                                                                 | "I ride their loot."             |

### Upper Tiers (3 screens): above the trees

```
+144                        : :                                         :: ||
+128                        : :                                         :: ||
+112                        : :                                         :: ||
 +96                        : :                                         :: ||
 +80                        : :                               B  b!  * [__]||
 +64                        : :                          //==================
 +48                        : L                        //####################
 +32                        : ~~                     //######################
 +16                        ~         B   X   Q!   //########################
   0          B  Y!   o            ================##########################
 -16 =====================------== ##########################################
 -32 ###################vv    ~ ## ##########################################
 -48 ###################   ~~   ## ##########################################
wind <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<
wave        W1 --------             W2 ----------           W3 -------
beat 1      2           3          4               5       6           7
     |screen 1               |screen 2               |screen 3
```

| Beat | Where | What happens                                                                                                                                                                                                                                                                                                                                             | What the player feels                       |
| ---- | ----- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------- |
| 1    | 0–6   | Bare stone. The forest is a flat sea far below; the storm wall stands across the right of the sky and flickers. The wind is in the hero's face.                                                                                                                                                                                                          | Exposed.                                    |
| 2    | 7–18  | Wave 1. A crated pedestal on a sledge (a Lurker); grass flat to the left; swifts.                                                                                                                                                                                                                                                                        | The same trick in a new wind.               |
| 3    | 19–29 | The fallen corner: the tier has slid away and there is open air under it. Over: a bamboo bridge to the one pier left standing, then a hop. Above the bridge two stone blocks hang on a crane's chains, the higher with loot. Below: two broken ledges of the tier beneath, a way round for a hero knocked off the bridge. A fall past them costs health. | The first look straight down.               |
| 4    | 30–45 | Wave 2 round the raiders' iron-tipped mast. The mast hums, glows, and a bolt hits it: whoever stands near is hurt, raiders too. Pried blocks on a sledge (a Lurker).                                                                                                                                                                                     | The storm as a weapon for whoever reads it. |
| 5    | 46–53 | The last stair: eight walked steps, the sky ahead all storm.                                                                                                                                                                                                                                                                                             | Climbing into it.                           |
| 6    | 54–65 | Wave 3 on the sixth tier: a hide wind-break (a Lurker), a bell, lashed crates, vultures.                                                                                                                                                                                                                                                                 | The last guard.                             |
| 7    | 66–71 | The second derrick, the pedestal on its hook. The first drops fall.                                                                                                                                                                                                                                                                                      | A held breath.                              |

### The Summit (boss): under the crane

```
+112  ::                      X
 +96  ::   ____________________
 +80  ::   A          ::      A
 +64  ::   A          ::      A
 +48  ::   A          ::      A
 +32  ::   A          ~~      A
 +16  ::   A                  A   D
   0 [__]  A * ====      h  B A  [D]
 -16     ======####====================
 -32     ##############################
wind <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<
beat 1      2                    3
     |screen 1               |screen 2
```

| Beat | Where | What happens                                                                                                                                                                                                                                           | What the player feels                      |
| ---- | ----- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------ |
| 1    | 0–6   | The pedestal swings in over the edge. The top: worn paving, the raiders' gantry crane over all of it, a carved block on its chains, the storm on every side. Three seconds of wind. Then the Stone Breaker lets go of the winch and picks up his maul. | The top of everything.                     |
| 2    | 7–27  | The fight, on fourteen flat blocks with the great empty pedestal as a step at the left (stand on it and his shockwave passes under). The hanging block is his to drop and the mast is the lightning's to hit.                                          | A duel with a mountain, then with the sky. |
| 3    | 28–33 | When he is down the sun breaks through. The summit sanctuary's door stands open (`kk-door-end`).                                                                                                                                                       | Out of the storm.                          |

## Enemies that hide

The user asked for obstacles with an enemy hidden behind them who jumps out. Here it is one raider's
whole job, the **Leaf Lurker**, and one family of art, the cover sheets.

- **Cover** is solid, never broken, and at least 36 w tall and 30 w wide, so a crouched raider is
  fully behind it: an ox-cart of looted stone, a collapsed brick shrine, a great termite mound
  (`kk-cover-road`); a fallen lintel on its jamb, a toppled pillar on its basin, pried blocks on a
  sledge (`kk-cover-stone`); a supply stack, a crated pedestal, a hide wind-break (`kk-cover-camp`).
- **The tell.** A cover with a Lurker behind it shows a tuft of his leaf cape over its top
  (`kk-fx-ambush`), which twitches every two seconds; two glints blink beside it when the hero is
  within 120 w. A cover with nobody behind it shows nothing. A player who watches is never cheated.
- **The leap.** When the hero comes within 70 w, or hits the cover, leaves burst up, birds scatter
  from the nearest crown, and the Lurker vaults over the top (`kk-lurker-poses`) and lands with a
  stab. A hero who strikes first, through the cover's top, knocks him out of hiding dazed.
- **In the game today** this is the drop ambush off a perch in sight (`dropIn`, `src/data/ambush.js`:
  "climb", "leap", "grit"), with the cover as the perch. Its own kind, `hideIn(kinds, cover)`,
  with the tell and the first-strike daze, is the piece of code this mission adds.

| Zone        | Covers with a Lurker (`!`)                                                | Covers with nobody              |
| ----------- | ------------------------------------------------------------------------- | ------------------------------- |
| Jungle Road | ox-cart (wave 1), collapsed brick shrine (wave 2), supply stack (wave 3)  | termite mound                   |
| The Moat    | fallen lintel (wave 1), toppled pillar (wave 2), ox-cart (wave 4)         | pried blocks on the islet shore |
| Lower Tiers | pried blocks (wave 1), supply stack in the tunnel, supply stack (wave 3)  | crated pedestal                 |
| Upper Tiers | crated pedestal (wave 1), pried blocks (wave 2), hide wind-break (wave 3) | a second wind-break             |

## Tile kit

One block is 16 w, as on Preah Vihear. Every zone's ground is built from its own kit; all names
start with `kk-tile`.

| Piece                                                  | Jungle Road                                                        | The Moat                                                  | Lower Tiers                                                   | Upper Tiers and Summit                                  |
| ------------------------------------------------------ | ------------------------------------------------------------------ | --------------------------------------------------------- | ------------------------------------------------------------- | ------------------------------------------------------- |
| top strip with its lip                                 | `-road-top`: grass, leaves and ferns over laterite earth and roots | `-moat-top`: a sandstone kerb over pitted laterite blocks | `-tier-top` (twice): a cornice overgrown with grass and ferns | `-top-top`: a bare chipped cornice, dry tufts bent left |
| end caps (also the zone's wall face, four blocks tall) | `-road-caps`: turf overhang and roots                              | `-moat-caps`: stepped masonry down to a waterline         | `-tier-caps`: broken, stepped, fig roots                      | `-top-caps` (twice): a sheer drop under a cornice       |
| inner fill                                             | `-road-fill`                                                       | `-moat-fill` (also the pyramid's torn core)               | `-tier-fill`                                                  | `-top-fill`                                             |
| underside                                              | `-road-under`: roots, clods, mushrooms                             | `-moat-under`: wet teeth, moss, drops                     | `-tier-under`: stone teeth, fig roots, liana                  | `-top-under`: stone teeth, a swift's nest               |
| tall wall face, tiles upward                           | the caps                                                           | the caps                                                  | `-tier-face`                                                  | `-top-face`                                             |
| steps and slopes                                       | `-road-steps`                                                      | built from caps and fill                                  | `-tier-steps`, `-stair-run`                                   | `-stair-run`, `-tier-steps` tinted                      |
| floating pieces                                        | `-road-ledges`, `kk-bridge-trunk`                                  | `-moat-piers` (stand in water), `-bridge-bamboo`          | `-tier-ledges`, `-scaffold`, `-hanging`                       | `-top-ledges`, `-hanging`, `-bridge-bamboo`             |
| back wall                                              | `-tunnel-back` (the hollow)                                        | —                                                         | `-tier-backwall`, `-tunnel-back`                              | `-tier-backwall` tinted bleached                        |
| supports and variants                                  | `-supports` (lintel on stumps)                                     | `-supports`                                               | `-supports` (shoring, arch), `-blocks-carved`                 | `-blocks-carved`                                        |

### Batch 2: each kit from one block sheet

Batch 1 painted each kit as six to eight strips (top, caps, fill, under, face, ledges, steps) that
never agreed: colour, stone size and light drift from cell to cell, and `kk_kits.py` folds them
toward the kit's ramps only part of the way. Batch 2 (`scripts/batch2.json`, written by
`kk_blocks_batch.py`) paints each kit as **one picture**, `kk-tile-<kit>-blocks` with a second
seed `-b`: a rounded block cut 3 × 3, a frame for the inside corners, a bar, a small block, the
top lip and the underside fringe, all in one palette and one light, as missions 20 to 27 were
drawn (Phnom Da's `prompts.md`, "Tile kits: one block painting, cut 3 × 3"). The fill is asked
quiet and low in contrast, so it repeats without showing its seams.

| Kit       | Sheet                 | Seeds        | Replaces from batch 1                                                                                      |
| --------- | --------------------- | ------------ | ---------------------------------------------------------------------------------------------------------- |
| `kk-road` | `kk-tile-road-blocks` | 17001, 17002 | `-road-top`, `-road-caps`, `-road-fill`, `-road-under`, `-road-ledges`, `-road-steps`                      |
| `kk-moat` | `kk-tile-moat-blocks` | 17003, 17004 | `-moat-top`, `-moat-caps`, `-moat-fill`, `-moat-under`                                                     |
| `kk-tier` | `kk-tile-tier-blocks` | 17005, 17006 | `-tier-top` (both), `-tier-caps`, `-tier-fill`, `-tier-under`, `-tier-face`, `-tier-ledges`, `-tier-steps` |
| `kk-top`  | `kk-tile-top-blocks`  | 17007, 17008 | `-top-top`, `-top-caps` (both), `-top-fill`, `-top-under`, `-top-face`, `-top-ledges`                      |

Kept from batch 1: the landmarks and the set pieces (`-stair-run`, `-moat-piers`, `-tier-backwall`,
`-tunnel-back`, `-supports`, `-blocks-carved`, `-scaffold`, `-hanging`, the bridges, `-lift-frame`).

`kk_blocks.py` cuts a sheet into the kit's atlas (the rows of `tile-cells.js`, so the game needs no
change): it keys the magenta, folds the whole sheet to 24 colours before cutting (a `-b` sheet onto
the first sheet's colours), tells the pieces apart by shape, scales the block to 48 w and the frame
to the size that puts its wall on a 16 w line, takes the edge and middle windows that repeat best,
lays the lip over every top and the lip's rounded ends over the caps, and leans the result toward
the kit's ramps as batch 1's kits were. `kk_kits.kits()` uses a block sheet's kit as soon as its
painting is in the paintings folder, so `export_game.py` ships it with no other step.
`python3 kk_blocks.py <kit> [sheet] [twin]` writes the atlas and a test ground laid with the game's
own piece rules (`kk_blocks_preview.py`) into `out/blocks/`, to judge a sheet before it ships.
Its tests are in `scripts/test/unit/` and `scripts/test/integration/` (block sheets drawn in code,
`test/sheets.py`): `python3 -m unittest discover -s test/unit` and the same for `test/integration`,
run from `scripts/` with the ComfyUI venv's Python, which has scipy.

- **Light from the left.** Risers and faces that look left are lit; those that look right are in
  shade. Step-downs are painted as their own pieces, never mirrored step-ups.
- **Dressing on top.** Eight sheets of twelve small things each, two a zone (`kk-dress-…-nature` what
  grows and falls, `-things` what people left), four to six pieces a screen and never two alike side by
  side: grass, ferns, roots, pebbles, mushrooms, winged seeds, shells, lotus, candles, offerings,
  pots, lamps, tools, rubble, nests, lichen. The Summit has its own (`kk-summit-props`).
- **Fire.** Fire bowls and their flames are Preah Vihear's (`pv-tile-braziers`, `pv-tile-fx-flame`,
  the flame mirrored on the upper tiers so it leans left).
- **No ladders.** Scaffolds are asked "every bay square and as tall as a standing fighter so it
  reads as a scaffold and not as a ladder".

## Layers, zone by zone

| Zone        | 0.03           | far and middle                          | near                                                                             | 1.0 play plane                                                                                                      | front                                                         |
| ----------- | -------------- | --------------------------------------- | -------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------- |
| Jungle Road | `kk-sky-road`  | `kk-road-far` 0.12, `kk-road-mid` 0.25  | `kk-road-near` 0.45, `kk-life-oxen`                                              | road kit, `kk-door-entry`, `kk-bridge-trunk`, `kk-cover-road`, `kk-cover-camp`, `kk-hoist-block`                    | `kk-road-canopy` 1.2 (top), `kk-road-front` 1.3               |
| The Moat    | `kk-sky-moat`  | `kk-pyramid` 0.12, `kk-moat-mid` 0.25   | `kk-moat-near` 0.45, `kk-red-gate`                                               | moat kit, `kk-moat-water`, `kk-cover-stone`, `kk-barricade-break`, `kk-hoist-foot`, `kk-treadwheel`, `kk-lift-deck` | the water band, the gate's jambs 1.15, `kk-moat-front` 1.3    |
| Lower Tiers | `kk-sky-tiers` | `kk-canopy-sea` 0.2                     | `kk-tiers-above` 0.8, `kk-tile-tier-backwall`, `kk-grand-stair`, `kk-tiers-near` | tier kit, `kk-tile-scaffold`, `kk-tile-hanging`, tunnel pieces, `kk-hoist-head`, `kk-derrick`, `kk-lift-pedestal`   | `kk-tiers-front` 1.3                                          |
| Upper Tiers | `kk-sky-storm` | `kk-canopy-sea` 0.1, low                | `kk-tiers-above` (top wall), `kk-tile-tier-backwall` bleached, `kk-top-near`     | top kit, `kk-tile-bridge-bamboo`, `kk-tile-hanging`, `kk-tile-stair-run`, `kk-derrick`                              | `kk-top-front` 1.3                                            |
| The Summit  | `kk-sky-storm` | `kk-canopy-sea` 0.1, at the very bottom | —                                                                                | top kit, `kk-summit-crane`, `kk-summit-props`, `kk-door-end`                                                        | the crane's near bracing, `kk-top-front` 1.15 at the two ends |

## Set pieces

- **The two doors.** `kk-door-entry`, a laterite rest house the hero walks out of, and
  `kk-door-end`, the summit sanctuary he walks into. Both stand flat on one ground line.
- **The pyramid** (`kk-pyramid`): whole, far, across the moat. The picture of the mission.
- **The Red Gate** (`kk-red-gate`): a red brick gate tower; the fight is on its platform and the
  raiders' palisade closes its passage.
- **The treadwheel hoist** (`kk-hoist-foot`, `kk-treadwheel`, `kk-tile-lift-frame`, `kk-hoist-head`):
  the wheel turns whenever the lift moves.
- **The derricks** (`kk-derrick`) with the pedestal on the hook, at the end of both tier zones.
- **The great stair** (`kk-grand-stair`): behind the Lower Tiers' quiet beat.
- **The gantry crane** (`kk-summit-crane`) over the boss arena, its iron-tipped mast the highest
  thing for a hundred miles.

## Things that are alive

A hornbill crosses the far trees; parakeets burst from a crown when a Lurker leaps; an egret
stands in the moat and takes off; a kingfisher; swifts round the bare tiers (`kk-life-birds`). The
looters' oxen graze by their cart and startle (`kk-life-oxen`). A monitor lizard slides off the
causeway, geckos sit on the tier walls, frogs, a turtle on a log, a fish that jumps, a squirrel
(`kk-life-critters`). Butterflies at the spirit houses, dragonflies over the water, cicadas, gnats
in the light (`kk-life-insects`). The spout pours (`kk-life-spout`); the moat ripples; lotus leaves
bob. Leaves and winged seeds spin down (`kk-fx-leaves`). Candles and lamps burn. The treadwheel
turns. Hanging blocks sway. From the upper tiers on, everything loose leans away from the storm.

## Hazards

| Hazard         | Where                    | What it does                                                                         | Art                                                 |
| -------------- | ------------------------ | ------------------------------------------------------------------------------------ | --------------------------------------------------- |
| hoist block    | Jungle Road, Lower Tiers | a blow to the rope drops the block on who stands under it; then it is a step or loot | `kk-hoist-block`                                    |
| pried block    | hoist ride, Lower Tiers  | a Pry Raider on the tier above levers a block off the lip; a shadow warns            | `kk-fx-blocks`                                      |
| the water      | The Moat                 | a fall is a splash, a little health, and back on the last pier                       | `kk-moat-water`                                     |
| open air       | Upper Tiers              | a fall past the ledges costs health and puts the hero back on the terrace            | `kk-tile-top-caps`                                  |
| lightning mast | Upper Tiers, The Summit  | the mast hums and glows, then a bolt hits it: everyone within 24 w is hurt           | `kk-top-near`, `kk-summit-crane`, `kk-fx-lightning` |
| palisade       | The Moat                 | closes the Red Gate until it is broken down                                          | `kk-barricade-break`                                |

Already in the game and used again with no new art: the powder keg, the campfire, the rolling
boulder, the falling block of Ta Prohm.

## Enemies

Old raiders come back: `knife`, `sling`, `assassin`, `scrapper`, `shield`, `roller`, `juggernaut`,
`macaque` (after the loot on the Lower Tiers), `vulture` (on the Upper Tiers). Three new ones and
one boss, all the game's own raiders.

| Id       | Name              | Size    | What it does                                                                                      | Stand-in until its frames exist         |
| -------- | ----------------- | ------- | ------------------------------------------------------------------------------------------------- | --------------------------------------- |
| `lurker` | Leaf Lurker       | 64×64   | hides behind cover in a cape of dry leaves and leaps out with two sickles                         | `assassin`, as a `dropIn` off the cover |
| `prybar` | Pry Raider        | 64×64   | stands on the tier above and levers a block down at the hero; up close, a long reach              | `roller`                                |
| `porter` | Stone Porter      | 64×64   | turns his back to block with the slab he carries, then swings a stone hammer; the slab breaks off | `shield`                                |
| `thmor`  | the Stone Breaker | 256×160 | boss                                                                                              | `colossus`                              |

### The boss: the Stone Breaker (Me Thmor, មេថ្ម)

The chief of the looters, a man built like the wrestler statues this city was famous for, grey with
stone dust. He carries a maul whose head is a squared block of the pyramid itself, and he works the
gantry crane that lifts the summit's last treasure out of its shaft.

Why him: the Kite Lord was light, fast and in the air. This one is the ground: slow, huge, and
every blow moves stone. A guardian of the temple would be a holy thing to smash; a looter keeps
the enemy the game's own raiders. And he gives the storm something to strike.

| Move         | What he does                                                                                                          | Warning                           | Art                                          |
| ------------ | --------------------------------------------------------------------------------------------------------------------- | --------------------------------- | -------------------------------------------- |
| Maul slam    | brings the maul down: a shockwave runs along the paving both ways; jump it, or stand on the pedestal                  | the pose of `kk-boss-slam`        | shockwave, chunk ring, crack in `kk-fx-boss` |
| Sweep        | a wide low swing in front of him                                                                                      | he draws the maul back level      | maul arc in `kk-fx-boss`                     |
| Paving throw | rips a block out of the floor and lobs it                                                                             | a shadow grows where it will land | `kk-boss-weapons`, shadow in `kk-fx-boss`    |
| Block drop   | kicks the winch: the crane's hanging block drops on a marked spot, then is hauled up again; while it sits it is cover | the chains rattle, a shadow       | the block in `kk-summit-props`               |
| Charge       | a shoulder rush across the arena; if he hits the pedestal or the fallen block he is dazed                             | he paws the ground once           | charge streak in `kk-fx-boss`                |

**Phase two** (half health): the storm breaks. Rain (`kk-fx-rain`), the sky plate pulled 0.2 toward
`#2c4a5c`. A bolt hits the mast, runs down the chain and jumps to his iron-bound maul: its head
crackles (`kk-fx-boss-light`). Now each slam sends a ripple of lightning along the wet paving after
the shockwave, and bolts strike marked spots. He is faster. The pedestal is still safe ground.

**The end:** a last bolt hits the crane, a chain parts, the hanging block comes down on the maul
and breaks it (`kk-boss-weapons`). He drops to his knees. The rain thins, the cloud opens on the
left and a fan of sun comes through (`kk-fx-light`). Nobody is thrown off the pyramid.

The batch asks for **reference pictures only**: `kk-boss` (idle, body only, twice), `kk-boss-slam`
(the maul overhead, twice) and `kk-boss-weapons`. His animated frames come later from PixelLab.

## Assets and what each one is for

The whole list, with sizes and how to cut each, is in `prompts.md`. In short:

| Group                    | Jobs | For                                                                                                                              |
| ------------------------ | ---- | -------------------------------------------------------------------------------------------------------------------------------- |
| sky plates and cards     | 7    | four skies (the storm twice), mission card, summary picture                                                                      |
| Jungle Road              | 8    | far, middle, near, front, the roof of leaves, fill, two dressing sheets                                                          |
| The Moat                 | 11   | the pyramid (twice), middle, near, the Red Gate (twice), front, water, fill, two dressing sheets                                 |
| Lower Tiers              | 11   | canopy sea, the tiers above (twice), near, front, the great stair, fill, back wall, tunnel wall, two dressing sheets             |
| Upper Tiers              | 5    | near, front, fill, two dressing sheets                                                                                           |
| The Summit               | 3    | the gantry crane (twice), arena props                                                                                            |
| tile kit strips          | 29   | tops, caps, undersides, ledges, piers, steps, faces, stair run, carved blocks, supports, scaffold, hanging, bridges              |
| lifts                    | 12   | hoist foot, treadwheel, hoist head, derrick, two tall shaft plates, tower frames (twice), the deck (twice), the pedestal (twice) |
| cover and obstacles      | 6    | three cover sheets (two of them twice), low obstacles                                                                            |
| breakables and hazards   | 4    | crates, jars, the palisade, the hoist block                                                                                      |
| life                     | 5    | birds, oxen, critters, insects, the spout                                                                                        |
| effects on magenta       | 6    | debris, dust, leaves, falling blocks, the ambush, the boss                                                                       |
| light and storm on black | 5    | light, lightning (twice), rain, the boss's lightning                                                                             |
| loot                     | 1    | food, treasure and the storm bead                                                                                                |
| doors                    | 6    | entry and end, three seeds each                                                                                                  |
| raiders                  | 4    | Lurker (and his two ambush poses), Pry Raider, Stone Porter                                                                      |
| boss                     | 5    | idle (twice), slam (twice), weapons                                                                                              |
| zone mock                | 1    | a whole screen of the Lower Tiers to build toward                                                                                |

129 jobs, 19 of them second or third seeds.

## Rules kept from the earlier missions

- **One batch, one pod session.** No test round. The risky prompts are in the batch twice (the
  doors three times), the twin on the next seed.
- **Body only.** Lifts, raiders and the boss say "no glow, no dust, no motion lines" and "nothing
  touching the edges"; effects are their own pictures.
- **Nothing woven or meshed.** No nets, no see-through weaving; open timber and bamboo frames key
  clean.
- **A broken thing is one thing in two or three states, left to right**, or two things in two rows.
- **Light effects go on flat black**, not magenta.
- **Nothing keyed is pink or purple.** Lotus, orchids and the egret are white, the krama is
  brick-red, brick is rust-red and burnt-orange.
- **Doors stand flat.** Both door prompts end with the sentence from the brief, and ask for
  nothing at the building's foot.

## Not decided

- **The boss's name.** "Me Thmor" (មេថ្ម, "stone chief") is a guess at good Khmer: check it.
- **The storm wind's push.** On Preah Vihear the wind pushed fighters toward the right. Here it
  would push to the left, against the hero. The art only leans; whether the wind also pushes on the
  Upper Tiers and the Summit is the user's call (the maps do not need it).
- **Three rides or two.** The last ride is short and has no fight. If three is one too many, the
  Upper Tiers' last stair can run on up to the Summit and the second derrick goes.
- **Lightning that hurts.** The mast's bolt hurts raiders and heroes alike. If that reads as unfair,
  it can stun only, or strike only the mast's top as a show.
- **The END door on a pyramid's top.** Mission 18 opens on it turned round. If Bokor wants a door of
  its own instead, `kk-door-end` still closes this mission.
- **The pillar on its basin** (`kk-cover-stone`) is a linga on its pedestal, toppled by looters. It is
  cover and is never hit or stood on. If it should not be in the fight at all, the cover sheets have
  eight other pieces.
- **Hiding as its own ambush kind** (`hideIn`) or the existing drop off a perch: see "Enemies that
  hide".
