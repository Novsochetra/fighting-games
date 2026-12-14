# Mission 18: Bokor Mountain (draft)

Steel & Dust 2, the ghost hill in the fog. From Koh Ker the road runs south to the coast and up a
high hill that stands over the sea. On its top is an old hill station nobody has lived in for a
lifetime: a weathered grand hotel, a small stone chapel, a ruined wooden pagoda, and a cliff road
that winds up to them. The cloud sits on the hill most days, and the raiders have learned to live
in it: they light the station's old lamps to find each other, and they come out of the fog and go
back into it. The hero climbs the cliff road in the grey afternoon, rides the raiders' cargo cable
car into the cloud, crosses the heath past the chapel and the pagoda, fights up the hotel's
terraces in the rain, falls through its ballroom floor into the cellars, rides the hotel's goods
lift up through every floor, and comes out on the roof above the fog at blue hour, where the
Lamplighter (Me Chongkieng, មេចង្កៀង) waits with the one lantern that is still his to put out.

The mission is new for the game in four ways:

- **the fog is the enemy's cover.** A bank of fog rolls in from the right, hides the far side of
  the screen, and raiders step out of it. Then it rolls back. It is an effect layer, never paint,
- **raiders hide.** Some of the obstacles on the road have a raider crouched behind them who leaps
  out when the hero comes close. A crow on the obstacle flies off a moment before: the tell,
- **warm light is information.** In a cool grey world a lamp is the only warm thing. A raider's
  lantern shows through the fog before he does; the boss is found by his lantern,
- **down and up inside one building.** A fall through a floor, a zone under a ceiling, and a ride
  up through the floors of the hotel to its roof.

It is quiet and eerie, not horror: no skulls, no bones, no blood, no ghosts with faces. The
"ghosts" are raiders in rain capes and pale wooden masks, and pale lights that drift in the fog.

## An empty hill station of no name

The real hill has real buildings with real names. The stage is an old hill station in general:

- No prompt names a place, a hotel, a casino, a church or a car. Each says "an old abandoned grand
  hill hotel", "a small old abandoned stone hill chapel", "an abandoned old motor car of the
  1930s … an invented car of no real make".
- Our hotel is our own design, and not the real one's: a long front with an arcade of eleven
  round arches, two floors of shuttered windows with iron balconies, a roof balustrade, and two
  end pavilions with steep slate roofs. The real hotel has none of the last.
- No sign, no name over a door, no crest, no clock, no number on a door or a key, no label on a
  trunk, a tin or a drum, no badge or number plate on the car, no letters on the weather vane. No
  flags and no banners anywhere. Cloth is plain: dust sheets, tarps, one torn curtain.
- The enemies are the game's own raiders. No uniform, no real army, no modern weapon.
- Nothing holy is hit or stood on. The chapel, the pagoda, the spirit houses and the candle
  shrines stand behind the fight and never break. The chapel prompt asks for no cross, no statue
  and no grave; the pagoda has an altar table with candles and no statue. The only statues are a
  stone lion and garden urns.
- Look at every painting for a sign, letters, a badge or a face before it is used.

## Zones

Four fights and the boss. Each zone has its own kind of ground and its own light.

| Zone            | Screens      | Ground                                                                                          | How it ends                                          | New in the game                             |
| --------------- | ------------ | ----------------------------------------------------------------------------------------------- | ---------------------------------------------------- | ------------------------------------------- |
| Cliff Road      | 3            | an old stone-paved road in three switchback heights on retaining walls, a gully, a culvert cave | the **cable car** carries him up into the cloud      | the first hiding raiders; the sea far below |
| Cable car ride  | 1 wide, 5 up | the plank deck of an open cargo cable car, 96 w wide                                            | the car stops at the head station                    | the screen whites out in fog half way up    |
| Chapel Heath    | 3            | wet bedrock and tussock grass in terraces, a stream gully, the pagoda's knoll                   | the hotel's gate breaks                              | the fog tide; ghost lights                  |
| Hotel Terraces  | 3            | the hotel's stair, two terraces, broken balconies, a collapsed section                          | the ballroom floor breaks and he **falls**           | rain; a chandelier to drop                  |
| The Cellars     | 3            | flagstone floors at three heights under a brick vault, a flooded cistern                        | the **goods lift** carries him up through the hotel  | daylight in shafts through holes; steam     |
| Goods lift ride | 1 wide, 6 up | the plank deck of the hotel's goods lift, 100 w wide                                            | the lift stops in its head-house on the roof         | the hotel's floors pass behind the fight    |
| Roof Terrace    | boss         | roof tiles over a deep cornice, two raised skylight bases                                       | the Lamplighter; then the beacon house, the end door | above the fog under the moon                |

Bokor starts on Koh Ker's end door turned round, at the left end of the Cliff Road; it is tinted
to the road's silver light in code. Bokor's own end door is the beacon house at the far end of
the roof (`bk-door-end`).

## The two rides and the fall

A ride is a short zone, one screen wide. The hero stands on a lift, the lift stays near the middle
of the screen and everything behind it scrolls down. He walks, jumps and fights on its floor. It
waits until the zone is clear and until every hero stands on it (the engine's `exit: lift`).

**How a ride starts.** The station's lamp lights, its bell swings (`bk-lamps`), and the game's own
"ready" ring lies on the lift's floor (Preah Vihear's `pv-fx-lift-ready`, tinted amber: no new
art). The hero walks on. No button, no new move.

### Cable car ride (after the Cliff Road, about 12 seconds)

An open cargo deck in an iron frame, hung by two arms from a two-wheel carriage on a cable
(`bk-cablecar`). The raiders haul their loot up the hill on it.

| Layer                              | Art                                                                            | How it moves                                              |
| ---------------------------------- | ------------------------------------------------------------------------------ | --------------------------------------------------------- |
| sky                                | `bk-sky-road`, then `bk-sky-heath`                                             | still; swapped inside the white-out                       |
| far ridges, in the open left third | `bk-road-far`                                                                  | sinks slowly                                              |
| the cliff, the right two thirds    | `bk-shaft-cliff`, `bk-tile-rock-fill`                                          | scrolls down at the ride's speed                          |
| life on the cliff                  | `bk-tile-road-ledges`, `bk-tile-road-dress`, `bk-fx-waterfall`, `bk-life-crow` | with the cliff                                            |
| the car: deck and back rail        | `bk-cablecar`                                                                  | still; sways a little                                     |
| fighters                           |                                                                                |                                                           |
| the cable                          | a line in code through the wheels; `bk-lift-gear`'s cable wheel turns          | still                                                     |
| fog                                | `bk-fx-fog-veil`, `bk-fx-fog-low`, `bk-fx-fog-wisps`                           | thin at first; one thick band passes downward half way up |
| the top                            | `bk-cable-stations` (the head)                                                 | comes down into view and stops                            |

What happens on the way up:

1. The road and the car wreck fall away. The sea opens on the left. Crows wheel past.
2. Two Fog Stalkers leap from a ledge onto the deck.
3. A pylon arm passes (`bk-lift-gear`): the car jolts and everyone staggers a step.
4. The cloud. The screen goes white for a second; only the car's lantern and a raider's lantern
   show, warm, through it. A Lantern Bearer has come aboard inside it.
5. Out of the band into grey light. The sea is gone. The head station comes down with its lamp
   lit, and a ghost light drifts behind it.

### The fall (after the Hotel Terraces)

The last five blocks of the loggia are the ballroom's floor (`bk-floor-break`). When the zone is
clear it cracks under the heroes and gives way (the engine's `exit: fall`, as in Ta Prohm's
yard). They land on a heap of rubble in the cellars, under the hole, in a shaft of light, and bats
burst out past them.

### Goods lift ride (after the Cellars, about 15 seconds)

The hotel's old goods lift: an open plank deck in an iron frame, two end posts under a cross-head
beam with a pulley wheel, a hand lever, a bell (`bk-goods-lift`). No cage.

| Layer                 | Art                                                         | How it moves                                         |
| --------------------- | ----------------------------------------------------------- | ---------------------------------------------------- |
| the shaft's back wall | `bk-tile-cellar-fill`, `bk-shaft-hotel`, then `bk-sky-roof` | scrolls down; the sky comes in behind the head-house |
| the far guide rail    | `bk-tile-lift-frame`                                        | scrolls down                                         |
| lamps in the rooms    | `bk-fx-light`, `bk-fx-flame`                                | with the wall                                        |
| the deck              | `bk-goods-lift`                                             | still; shakes when it starts and stops               |
| fighters              |                                                             |                                                      |
| the near guide rail   | `bk-tile-lift-frame`, darkened                              | scrolls down, a little faster (1.15)                 |
| bats, dust            | `bk-life-bats`, `bk-fx-fog-wisps`                           | cross as the attic passes                            |
| the top               | the head-house of `bk-roof-skyline`, `bk-lift-gear`         | comes down into view and stops                       |

What happens on the way up: the kitchen passes, and a Trunk Porter steps onto the deck from it;
the lobby passes with its dusty chandelier, and Stalkers jump in from the stair; the corridor
passes with one lit wall lamp, and a Lantern Bearer throws from a doorway; the attic passes and
the bats pour out through the shaft; then cold air, the moon, the roof.

**Game code the rides need:** nothing new. Both are the engine's `lift` exit with new art
(`cableCar`, `goodsLift`); the fall is its `fall` exit with new art. New for this mission are the
fog tide, hiding waves, rain, and lamps with halos (see "Left to code" in `prompts.md`).

## Mood and light

One light, always from the **upper left**: the pale sky over the sea, behind the hero as he walks
away from it. It gets greyer as he climbs into the cloud, bluer in the rain, and turns to
moonlight above the fog. Every prompt says where the light comes from.

| Where                     | Time                   | Light, as the prompts say it                                                            | Shadow          | Warm accents                                                 | Sky plate        |
| ------------------------- | ---------------------- | --------------------------------------------------------------------------------------- | --------------- | ------------------------------------------------------------ | ---------------- |
| Cliff Road, lower ride    | overcast afternoon     | soft silver-white overcast daylight from the upper left                                 | cool blue-green | one street lamp, a spirit house's candles, a campfire        | `bk-sky-road`    |
| upper ride, Chapel Heath  | inside the cloud       | pale grey-silver daylight from the upper left through thin cloud                        | teal-grey       | lamp posts, candles on the chapel's sill and at the pagoda   | `bk-sky-heath`   |
| Hotel Terraces            | rain, late afternoon   | cool blue-grey rain-washed daylight from the upper left                                 | deep teal       | five lit windows, lamps under the loggia                     | `bk-sky-heath`   |
| The Cellars, lift shaft   | under the ground       | cool pale blue-green daylight falling from the upper left (through holes)               | slate-teal      | wall candles, candles in bottles, a lamp in the lift hall    | `bk-cellar-back` |
| Roof Terrace              | blue hour, the moon up | clear cold moonlit blue-grey light from the upper left, a pale silver rim on left edges | blue-teal       | the roof's lamp posts, the Lamplighter's lantern, the beacon | `bk-sky-roof`    |
| things used in every zone | —                      | soft cool silver daylight from the upper left; tinted per zone in code                  | blue-green      | —                                                            | —                |

- **Colours.** Cool blue-green, teal, slate and grey. Stone is grey-blue; plaster is pale
  grey-green fallen to red-brown brick; iron is dark teal-grey gone rust-orange; leaves are deep
  teal-green and olive. Two warm things only: **amber**, where a lamp or a candle burns, and
  **rust-orange lichen**, which grows on every wall of the station. Never pink or purple, never
  bright emerald (the hero's own), no black areas: shade is deep teal.
- **Paint it lit, add the air in code.** No plate and no sprite has fog, mist, rain, a halo or a
  light shaft in it. They are thirteen pictures on flat black, drawn additive. No prompt says
  "night", "dark" or "dusk": the roof is "moonlit blue-grey … mid-bright and not dark".
- **Aqua is the stage's own glow.** Pale aqua ghost lights drift in the fog far off
  (`bk-fx-ghost-lights`). They lead to loot. In the boss's second phase they are his false
  lanterns. Amber is true, aqua is false: the whole mission teaches it before the boss asks it.
- **Everything is wet.** Puddles on every floor, drops on every underside, rain streaks on every
  wall, glints on every edge.

## The fog

Fog is a set of layers on black, drawn additive, and a rule of play:

| Layer        | Art                                 | Where                                                              | What it does                                                                  |
| ------------ | ----------------------------------- | ------------------------------------------------------------------ | ----------------------------------------------------------------------------- |
| ground fog   | `bk-fx-fog-low`                     | every outdoor zone, behind the fighters and in front of their feet | always there; hides feet and the foot of every obstacle                       |
| veil         | `bk-fx-fog-veil`                    | whole screen, two depths                                           | thin; makes far layers pale; thicker zone by zone                             |
| the fog tide | `bk-fx-fog-wall`                    | from the Chapel Heath on                                           | rolls in from the right over the right third of the screen, holds, rolls back |
| parting      | `bk-fx-fog-part`, `bk-fx-fog-wisps` | on a raider                                                        | where he steps out of the tide or leaps from hiding                           |
| fog sea      | `bk-fx-fog-sea`                     | Roof Terrace                                                       | lies round the roof, behind the balustrade and in front under the roof's end  |

**The fog tide.** A lamp post in sight flickers and lights: the fog is coming. The front slides in
from the right with three tongues along the ground. While it holds, the wave's raiders walk out of
it one at a time, each with a swirl; a Lantern Bearer's amber light shows inside it first. A hero
who walks into it is not hurt: he just cannot see, and neither can the player. When the wave is
down it slides back. On the Cliff Road there is no tide yet, only ground fog in the gully. On the
terraces the rain thins it. In the cellars there is none (steam instead). On the roof it is the
boss's.

## Zone maps

**How to read them.** One character is one block, 16 w wide; one line is 16 w of height. A screen
is 24 characters wide and 13 lines tall. The number at the left is how high a fighter's feet are
when he stands in that line; the ground under him is drawn in the line below. "Where" in the
tables counts blocks from the zone's left end. The maps were drawn by a script from the height of
every column, so the heights are real.

```
=  top strip, the walk line     #  fill                     /  \  stair run, steps of 8 w
~  floating shelf, balcony or chimney top   -  bridge or catwalk   _  timber deck on posts
v  underside or ceiling         x  floor that breaks         w  flood water
:  cable or chain               |  the roof's end            %  sea of fog
C  the car        K  water tank     d  oil drums     f  fountain    r  fallen roof
s  stone lion or a slinger on a shelf   h  furniture   t  luggage trolley   p  piano
b  barrels        o  boiler, boulder or rubble step    n  laundry cart      c  cover (chimney), cairn
H  the chapel     P  the pagoda     A  culvert arch  F  waterfall   u  urn   w  well (on the heath)
*  lamp, candles or fire   B  breakable   L  loot   X  hazard   E  the gate (closes the fight)
D  a door (Koh Ker's at the start, the beacon house at the end)   [__]  a lift
<  the fog tide comes in        W1  where a wave is fought
```

**What the hero can do, and so what the maps may ask.** He walks, jumps and drops. He walks up a
step of 8 w (every `/`), jumps onto anything up to two blocks higher (32 w), jumps a gap of two
and a half blocks (40 w), and drops any height. No ladder anywhere. Every fight is on a flat run
of at least seven blocks (112 w), most on eleven or more. Height is for flavour, loot, short cuts
and the raiders' perches, never a wall in the middle of a fight. Every zone keeps its walk heights
between −16 and +64 w and its shelves at +96 or lower, so the camera never has to move up.

**The whole mission is one climb into the cloud and out of its top:**

| Part            | Height gained            | Sky                                | New on the screen                       |
| --------------- | ------------------------ | ---------------------------------- | --------------------------------------- |
| Cliff Road      | +64 w                    | silver overcast, the sea below     | hiding raiders; ground fog in the gully |
| Cable car ride  | five screens             | goes grey in the white-out         | the cloud itself                        |
| Chapel Heath    | up to +64, down to +16   | grey, inside the cloud             | the fog tide; ghost lights              |
| Hotel Terraces  | up to +64, down to +32   | grey; rain                         | lit windows; the chandelier             |
| the fall        | one screen down          | —                                  | bats                                    |
| The Cellars     | 0 to +32 under a ceiling | none: daylight in shafts           | steam; flood water                      |
| Goods lift ride | six screens              | the moon at the top                | the hotel's floors                      |
| Roof Terrace    | the top                  | blue hour, the moon, the fog below | the fog as the boss's weapon            |

### Cliff Road (3 screens): the way up

```
+112                                                                     : :
 +96                                                     L               : :
 +80                                F                    ~~              : :
 +64                                F            s          * B  dd B  *[___]
 +48                                F           ~~~    ======================
 +32                        *       F     B  KKK     ==######################
 +16                     //=======----- =============########################
   0 D       B    CCC  //####A L    F  =#####################################
 -16 ==================######==========######################################
 -32 ########################################################################
wave       W1 ---------                  W2 --------       W3 -------
beat 1     2           3     4    5      6           7     8           9
     |screen 1               |screen 2               |screen 3
```

| Beat | Where | What happens                                                                                                                                                                                                                   | What the player feels                                                      |
| ---- | ----- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------- |
| 1    | 0–5   | Koh Ker's door behind. The sea lies far below on the left under a silver sky. A spirit house with lit candles by the road. Nothing to fight.                                                                                   | Height, quiet, cold air after the jungle.                                  |
| 2    | 6–17  | Wave 1 on the lower road, twelve flat blocks. The abandoned car stands at 13–15 with a crow on its roof. The crow flies off; a Fog Stalker leaps over the bonnet.                                                              | The first "it was hiding". From now on every big thing is looked at twice. |
| 3    | 18–21 | A walked flight of four steps up the retaining wall. An iron street lamp at its top is lit.                                                                                                                                    | Rising; the first warm light.                                              |
| 4    | 22–28 | The upper road. Under it, seen from the gully, the culvert cave.                                                                                                                                                               | —                                                                          |
| 5    | 29–33 | The gully: the road has slid away, a thread waterfall falls behind, ground fog lies in it. Over the top on a plank bridge; or drop in, walk left into the culvert (a candle, loot), and come back up the one-block step at 34. | A choice and a secret; the first fog.                                      |
| 6    | 35–47 | Wave 2 on the landslide stretch. The rusted water tank on its side (40–42) hides a raider; a slinger stands on a rock shelf two blocks up (43–45).                                                                             | Pressure from above and from behind cover at once.                         |
| 7    | 48–53 | Two jumped blocks up to the top road. A floating shelf two blocks above it holds loot.                                                                                                                                         | Height as a treat.                                                         |
| 8    | 54–65 | Wave 3 at the raiders' road camp, twelve flat blocks: a campfire, crates, a stack of oil drums (60–61) with a raider behind it. The first Lantern Bearer: his fire pools on the road.                                          | Fire in a wet grey world.                                                  |
| 9    | 66–71 | The cable car's station. The lamp lights, the bell swings, the cable goes up into the cloud.                                                                                                                                   | One way on: up, into that.                                                 |

### Chapel Heath (3 screens): the fog comes in

```
+112                                      PP
 +96               H                     PPPP  L
 +80               H                     PPPP ____
 +64             HHHHH                 B   rrr  c
 +48             HHHHH                ============              s      E
 +32            *   fff  B       c  ==############==           ~~~     E
 +16           ============-----====################==  w * ss    * B  E
   0  [_] *  ==############ oL  ######################=======================
 -16 ========##############=====#############################################
 -32 ########################################################################
fog            <<<<<<<<<<<<           <<<<<<<<<<<<    <<<<<<<<<<<<<<<<<
wave           W1 ---------           W2 ---------    W3 ----------
beat 1       2 3           4    5     6           7   8              9
     |screen 1               |screen 2               |screen 3
```

| Beat | Where | What happens                                                                                                                                                                                                                                                                   | What the player feels                                                   |
| ---- | ----- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------- |
| 1    | 0–7   | The head station, inside the cloud. Everything far is pale. The chapel's bell tower is a shape ahead; one aqua light drifts beside it and goes out.                                                                                                                            | Unease. What was that?                                                  |
| 2    | 8–9   | One rock step.                                                                                                                                                                                                                                                                 | —                                                                       |
| 3    | 10–21 | Wave 1 on the chapel's terrace, twelve flat blocks, the chapel behind with a candle on its sill and an owl in its belfry. A lamp post lights: the fog tide rolls in from the right for the first time and raiders walk out of it. The toppled fountain (15–17) hides one more. | The mission's rule, learned: watch the fog's edge, and watch the lamps. |
| 4    | 22–26 | The stream gully under a single-arch stone footbridge. Below: a stepping stone, frogs, loot. Either way on.                                                                                                                                                                    | A breath.                                                               |
| 5    | 27–32 | A cairn with a krama tied round it, candle stubs. Rock steps up.                                                                                                                                                                                                               | This place is still looked after.                                       |
| 6    | 33–44 | Wave 2 on the pagoda's knoll, twelve flat blocks, the highest ground of the zone, the ruined pagoda behind. A fallen pavilion roof (38–40) hides a raider. A timber deck on posts (41–44) holds loot two blocks up; fighters pass under it.                                    | The fog from above: it lies below the knoll like water.                 |
| 7    | 45–48 | Rock steps down to the hotel's drive.                                                                                                                                                                                                                                          | Going down into it.                                                     |
| 8    | 49–65 | Wave 3 on the drive, in the thickest fog yet: a well (only a well), lamp posts, the headless stone lion (55–56) with a Stalker behind it, a slinger on a rock shelf. The hotel's gate is chained.                                                                              | Tested on everything so far.                                            |
| 9    | 66–71 | The gate breaks. The hotel's front fills the screen through the fog, five windows lit. Rain starts.                                                                                                                                                                            | The reveal.                                                             |

### Hotel Terraces (3 screens): the rain

```
+112
 +96                               L                     vvvvXvvvvvvvvv
 +80                               ~~                        :
 +64              s             *B    tt  B
 +48             ~~~    ~~~   ==============  ~  ====\\
 +32           *     hhh  B ==##############     ######\\ *    ppp  B *
 +16         //=============################ L o ########==============xxxxx=
   0   u   //###############################=====############################
 -16 ======##################################################################
 -32 ########################################################################
rain light ----------------   heavy ----------------     none (under a roof)
wave           W1 ----------    W2 ---------             W3 ----------
beat 1     2   3            4   5           6    7       8             9
     |screen 1               |screen 2               |screen 3
```

| Beat | Where | What happens                                                                                                                                                                                                                         | What the player feels                  |
| ---- | ----- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------- |
| 1    | 0–5   | The forecourt: a stone urn, puddles, light rain. The whole front of the hotel across the screen, a torn curtain blowing out of one window, a grey cat on a sill.                                                                     | Awe. It is huge and it is empty.       |
| 2    | 6–9   | The grand stair, walked.                                                                                                                                                                                                             | Rising.                                |
| 3    | 10–22 | Wave 1 on the lower terrace, thirteen flat blocks. Raiders stand on two broken balconies two blocks up. A stack of furniture under a dust sheet (16–18) hides one.                                                                   | Fights on two levels.                  |
| 4    | 23–26 | Two jumped steps to the upper terrace.                                                                                                                                                                                               | —                                      |
| 5    | 27–38 | Wave 2 on the upper terrace in heavy rain, twelve flat blocks. A luggage trolley piled with trunks (33–34) hides a raider; the first Trunk Porter walks behind his trunk. A balcony two blocks up holds loot.                        | Weight: a shield to get round.         |
| 6    | 39–43 | The collapsed section, five blocks wide. Over the top: a jump to a one-block balcony that shakes and falls a moment after it is stood on, then a jump off. Or down into the pit (loot in the rubble) and back up by the rubble heap. | Nerve, or a secret.                    |
| 7    | 44–51 | A landing, then the stair down into the loggia. The rain stops at its roof; lamps burn under it.                                                                                                                                     | Shelter. Warm light, for once.         |
| 8    | 52–65 | Wave 3 in the loggia, fourteen flat blocks, the arcade wall behind. A grand piano under a dust sheet (58–60) hides a raider, who throws the sheet off. A brass chandelier hangs at 56: a blow to its chain drops it.                 | The zone's own arena, and a toy in it. |
| 9    | 66–70 | The ballroom floor. It cracks, sags and gives way.                                                                                                                                                                                   | Down.                                  |

### The Cellars (3 screens): under the hotel

```
 +96 v  vvvvvvvvvvvvv  vvvvvvvvvvvvv  vvvvvvvvvvvvvvvvvvv  vvvvvvvvv  :  :
 +80                                                                  :  :
 +64                                               L                  :  :
 +48                                      vvvv     ~~                 :  :
 +32                         * X ooo  B           *    nn  B          :  :
 +16  o                     ============        ==============        :  :
   0 === * B bbb  ---  ---==############== L  ==##############== *   [____]
 -16 ###==========wwwwLwww################====##################=============
 -32 #############========###################################################
light ^^             ^^             ^^                   ^^      lamp
wave    W1 ------           W2 ---------        W3 ----------
beat 1  2         3         4           5       6             7      8
     |screen 1               |screen 2               |screen 3
```

| Beat | Where | What happens                                                                                                                                                                                           | What the player feels                           |
| ---- | ----- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------- |
| 1    | 0–2   | The landing, on a rubble heap under the hole, in a shaft of pale light. Dust; bats burst past. Drips.                                                                                                  | A hush after the noise.                         |
| 2    | 3–12  | Wave 1 in the wine cellar, ten flat blocks. A pyramid of barrels (8–10) hides a raider. Wall candles, wine racks.                                                                                      | Close quarters under a low roof.                |
| 3    | 13–20 | The flooded cistern under a hole in the vault: still teal water one block deep, a catwalk on chains broken in the middle (a 32 w jump). Loot lies in the water; wading is slow.                        | The risk is small, the temptation is the point. |
| 4    | 21–34 | Wave 2 in the boiler room, twelve flat blocks, one step up. A steam pipe (26) vents every few seconds and knocks back whoever stands in it. The boiler (28–30) hides loot, not a raider.               | A hazard both sides can use; a false alarm.     |
| 5    | 35–40 | Down into the squeeze: the vault comes down to 48 w over the floor. Drips, a candle in a bottle, loot.                                                                                                 | Held breath.                                    |
| 6    | 41–56 | Wave 3 in the kitchens, fourteen flat blocks: a range, copper pots, a furniture barricade. A laundry cart heaped with sheets (50–51) hides a raider. An iron shelf on chains holds loot two blocks up. | The last push under the ground.                 |
| 7    | 57–63 | Down to the lift hall. A lamp. The shaft goes up into the dark.                                                                                                                                        | —                                               |
| 8    | 64–69 | The goods lift. The lamp lights, the bell swings.                                                                                                                                                      | Up, at last.                                    |

### Roof Terrace (boss): above the fog

```
 +96
 +80
 +64               ~~
 +48          ~~
 +32                       D
 +16      *             * DDD
   0 [_] === KK   c  * ===DDD
 -16 ====###===========###===|%
 -32 ########################|%
fog  <<<<<<<<<<<<<<<<<<<<<<<<
beat 1   2                3
     |screen 1
```

| Beat | Where | What happens                                                                                                                                                                                                                                                                                                                                                                                | What the player feels                     |
| ---- | ----- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------- |
| 1    | 0–3   | Out of the lift's head-house into cold clear air. The moon, the sea with a silver path on it, a level sea of fog all round the roof. Three quiet seconds. Then the roof's lamps light one by one from the far end, and the Lamplighter walks out of the fog with his lantern.                                                                                                               | The top of the cloud. Beauty, then dread. |
| 2    | 4–20  | The fight: eleven flat blocks between two raised skylight bases one block high. The water tank (8–9) and the chimney stack (13) are cover from his lantern sweep. The flat tops of two tall chimney stacks stand out of the hero's reach (the `~` in the map; the stacks are behind the fighters): he hops up to throw from them. The fog comes in over the roof's end when his bell rings. | A duel with someone who owns the fog.     |
| 3    | 21–23 | The beacon house, dark. When he falls, the fog draws back off the roof, the beacon's lamp lights and sweeps the cloud, and its door is the way on.                                                                                                                                                                                                                                          | Release. A light that is ours.            |

## Tile kit

The user's reference pictures (`concepts/stages/tile-reference/`, `5-user-terrain.webp` above all)
show ground built from many pieces at many heights: block platforms with a grassy lip, steps and
terraces, overhangs with things hanging under them, caves, pillars and arches, plank bridges,
decks on chains, a lift shaft. This batch holds that kind of kit for each of Bokor's five zones,
in our own design and this stage's own wet stone, brick and iron. The references are for style and
for the list of pieces only; nothing of their layout is copied.

**One block is 16 w** (32 s). A walked step is half a block (8 w); a jumped step is one block.
Every built sheet says "every stone block the same size" or "every brick course level … on one
regular pixel grid"; the natural ones say "equal square units".

| Piece                  | Cliff Road                                                        | Chapel Heath                             | Hotel Terraces                                       | The Cellars                               | Roof Terrace                                                                                                       |
| ---------------------- | ----------------------------------------------------------------- | ---------------------------------------- | ---------------------------------------------------- | ----------------------------------------- | ------------------------------------------------------------------------------------------------------------------ |
| top strip with its lip | `-road-top` (twice): cracked paving, a mossy kerb, puddles, ferns | `-heath-top`: tussock grass, scrub, moss | `-terrace-top` (twice): chequer tiles over a cornice | `-cellar-top`: worn flagstones, a trickle | `-roof-top`: roof tiles over a deep cornice                                                                        |
| end caps               | `-road-caps`: the road slid away                                  | `-heath-caps`: rounded rock              | `-terrace-caps`: collapsed, an iron beam end         | `-cellar-caps`: stepped brick             | `-roof-caps`: the roof's corner, a balustrade stump                                                                |
| fill                   | `bk-tile-rock-fill`                                               | `bk-tile-rock-fill`                      | `-terrace-fill`: plaster fallen to brick             | `-cellar-fill`: brick                     | the terrace's                                                                                                      |
| underside              | `-road-under`: ferns, roots, drops                                | `-heath-under`: roots, pitcher plants    | `-terrace-under`: plaster teeth, beam ends           | `-cellar-ceiling`: the vault, two pipes   | the terrace's                                                                                                      |
| steps                  | `-road-steps`: one block, two blocks, a walked flight             | `-heath-steps`: one, two, three blocks   | `-terrace-stairs` (twice): a grand flight of twelve  | `-cellar-steps`                           | —                                                                                                                  |
| floating pieces        | `-road-ledges`: rock shelves                                      | `-heath-ledges`: rock shelves            | `-terrace-ledges`: broken balconies on brackets      | `-cellar-ledges`: iron catwalks on chains | two chimney tops: a cut of `-roof-top` on a tall stack from `bk-roof-skyline`, the stack drawn behind the fighters |
| vertical faces         | `-road-face`: retaining wall, a pier                              | cut from `-heath-caps`                   | `-terrace-face`: wall corners, a pier                | `-cellar-face`: wall ends, a vault pier   | the terrace's                                                                                                      |
| supports               | `-road-arches`: culvert arch, pier, drain, lintel                 | `bk-bridge-stone`                        | `bk-hotel-arcade`                                    | —                                         | —                                                                                                                  |
| small dressing         | `-road-dress`                                                     | `-heath-dress`                           | `-terrace-dress`                                     | `-cellar-dress`                           | `-roof-dress`                                                                                                      |

(Every name starts with `bk-tile`.) Each zone's pieces are painted in that zone's light.

### Batch 2: each kit from one block sheet

The strips above never agree: colour, stone size and light drift from cell to cell, and the map
reads patched. Batch 2 (`scripts/batch2.json`, written by `bk_blocks_batch.py`) paints each kit as
**one picture**, `bk-tile-<kit>-blocks` with a second seed `-b`, as Koh Ker's batch 2 does: a
rounded block cut 3 × 3, a frame for the inside corners, a bar, a small block, the top lip and the
underside fringe, all in one palette and the zone's light, the block's inside asked quiet and low
in contrast so it repeats without showing seams.

| Kit          | Sheet                    | Seeds        | Replaces from batch 1                                                                                               |
| ------------ | ------------------------ | ------------ | ------------------------------------------------------------------------------------------------------------------- |
| `bk-road`    | `bk-tile-road-blocks`    | 18001, 18002 | `-road-top` (both), `-road-caps`, `-rock-fill`, `-road-under`, `-road-steps`, `-road-ledges`, `-road-face`          |
| `bk-heath`   | `bk-tile-heath-blocks`   | 18003, 18004 | `-heath-top`, `-heath-caps`, `-heath-under`, `-heath-steps`, `-heath-ledges`                                        |
| `bk-terrace` | `bk-tile-terrace-blocks` | 18005, 18006 | `-terrace-top` (both), `-terrace-caps`, `-terrace-fill`, `-terrace-under`, `-terrace-ledges`, `-terrace-face`       |
| `bk-cellar`  | `bk-tile-cellar-blocks`  | 18007, 18008 | `-cellar-top`, `-cellar-caps`, `-cellar-fill`, `-cellar-ceiling`, `-cellar-steps`, `-cellar-ledges`, `-cellar-face` |
| `bk-roof`    | `bk-tile-roof-blocks`    | 18009, 18010 | `-roof-top`, `-roof-caps`                                                                                           |

Kept from batch 1: the dressing sheets, `-road-arches`, the grand flight (`-terrace-stairs`, a
landmark) and `-lift-frame`. The cutter is Koh Ker's (`kk_blocks.py`): it reads Koh Ker's ramps
and paintings folder, so Bokor needs its own copy pointed at `bk_cut.py` and Bokor's ramps before
these sheets can go into the game.

- **Small things on the tiles.** Five dressing sheets of twelve things each (ferns, pitcher
  plants, puddles, mushrooms, kerb stones, candle stubs, fallen shutters, an empty suitcase, a
  cafe chair, bottles, a drip bucket, slates, a fallen weather vane …), `bk-dress-raiders` (who
  holds the hill), `bk-dress-offerings` (whose hill it is), and `bk-lamps`. No run of tiles
  should show bare for more than three blocks.
- **Story.** Raider things sit at the three camps (the road's end, the drive, the kitchens).
  Offerings sit at the quiet beats: the spirit house at the road's start, the chapel's sill, the
  cairn, the pagoda's stair, one candle cluster on the roof.
- **Life on the tiles.** Drips from every underside (`bk-fx-drips`), ripples on puddles
  (`bk-fx-rain`), flames on every candle (`bk-fx-flame`), frogs, snails and geckos
  (`bk-life-small`), crows on the obstacles (`bk-life-crow`).
- **Shared with other missions.** The plank bridge over the road's gully is Preah Vihear's
  (`pv-tile-bridge`), tinted cool. The lift's "ready" ring is Preah Vihear's too.
- **Zone mocks.** `bk-mock-road`, `-heath`, `-terraces`, `-cellars`, `-roof` are whole screens
  painted the way the maps say, with the hero small in them, fog and rain and all. They are the
  look to build toward, not game art: nothing is cut from them.

## Layers, zone by zone

| Zone           | 0.03                 | 0.12–0.25                                | 0.45 near                                  | 1.0 play plane                                                                                           | front                                          |
| -------------- | -------------------- | ---------------------------------------- | ------------------------------------------ | -------------------------------------------------------------------------------------------------------- | ---------------------------------------------- |
| Cliff Road     | `bk-sky-road`        | `bk-road-far` 0.12, `bk-road-mid` 0.25   | `bk-road-near`                             | the road kit, `bk-bridge-stone` (the half), `bk-hide-car`, `bk-hide-road`, `bk-cable-stations`           | `bk-road-front` 1.3, ground fog 1.15           |
| Chapel Heath   | `bk-sky-heath`       | `bk-heath-far` 0.12, `bk-heath-mid` 0.25 | `bk-church`, `bk-pagoda`, `bk-heath-near`  | the heath kit, `bk-bridge-stone`, `bk-platforms`, `bk-hide-heath`, `bk-gate-break`                       | `bk-heath-front` 1.3, ground fog, the fog tide |
| Hotel Terraces | `bk-sky-heath`       | `bk-heath-far` 0.12                      | `bk-hotel-facade` (with `bk-life-curtain`) | the terrace kit, `bk-hotel-arcade` behind the loggia, `bk-hide-hotel`, `bk-chandelier`, `bk-floor-break` | `bk-hotel-front` 1.2, rain 1.3                 |
| The Cellars    | `bk-cellar-back` 0.6 | —                                        | `bk-cellar-near` 0.8                       | the cellar kit, `bk-cellar-water`, `bk-hide-cellar`, `bk-goods-lift`                                     | `bk-cellar-front` 1.2                          |
| Roof Terrace   | `bk-sky-roof`        | `bk-fx-fog-sea` 0.06                     | `bk-roof-skyline` 0.3                      | the roof kit, `bk-roof-props`, `bk-door-end`                                                             | `bk-roof-front` 1.15, fog sea 1.1              |

Every layer is made for side-scrolling: a clear outline, pieces standing apart with gaps, nothing
cut by the picture's edge, the lowest part of each plate pale and plain behind the fighters, and
front layers kept below row 150 or above row 60.

## Obstacles that hide a raider

The user asked for obstacles that make the stage alive, some with an enemy behind them who jumps
out. A hiding obstacle is 36 w tall and 30 w wide or more, solid, and looks like something one
can crouch behind.

| Zone           | Obstacles (art)                                                                                                        | Which hide a raider              |
| -------------- | ---------------------------------------------------------------------------------------------------------------------- | -------------------------------- |
| Cliff Road     | the abandoned car (`bk-hide-car`); the water tank on its side, a landslide heap, a stack of oil drums (`bk-hide-road`) | the car, the tank, the drums     |
| Chapel Heath   | the toppled fountain, a fallen pavilion roof, the headless stone lion, a well head (`bk-hide-heath`)                   | the fountain, the roof, the lion |
| Hotel Terraces | stacked furniture under a dust sheet, a luggage trolley, a sheeted grand piano (`bk-hide-hotel`)                       | all three                        |
| The Cellars    | a pyramid of barrels, a boiler, a laundry cart (`bk-hide-cellar`)                                                      | the barrels, the cart            |
| Roof Terrace   | a chimney stack, a water tank (`bk-roof-props`)                                                                        | none: they are the hero's cover  |

Eleven of the sixteen hide someone. The well, the landslide and the boiler do not, so the player
never knows. The tell is the same every time: a crow on the obstacle takes off, the obstacle
shakes once, the raider leaps over or round it with a swirl of fog. The raider is a Fog Stalker
unless the wave says otherwise. In the engine this is a new kind of ambush beside `dropIn`,
`burrowIn` and `boatIn` (`hideIn`, the wave names its obstacle); until it exists the wave is a
`dropIn` whose perch is the obstacle.

## Things that are alive

Crows on every roof, lamp and obstacle; they wheel past the cable car (`bk-life-crow`). Bats under
the vault and in the attic (`bk-life-bats`). Frogs and snails on wet stone, geckos and moths at
every lamp, a grey cat on the hotel's sills, a rat in the cellars, an owl in the chapel's belfry
(`bk-life-small`). A torn curtain blowing out of a window (`bk-life-curtain`). Lanterns that swing
(`bk-lamps`), candle and lamp flames (`bk-fx-flame`). Thread waterfalls (`bk-fx-waterfall`), drips
(`bk-fx-drips`), rain, splashes, ripples and gutter streams (`bk-fx-rain`), steam from the boiler
room's pipe (`bk-fx-fog-wisps`). The fog itself, always moving left. Ghost lights far off
(`bk-fx-ghost-lights`). The sea, still, far below.

## Hazards

| Hazard          | Where                                  | What it does                                                     | Art                                  |
| --------------- | -------------------------------------- | ---------------------------------------------------------------- | ------------------------------------ |
| the fog tide    | Chapel Heath on                        | hides the right third of the screen while a wave comes out of it | `bk-fx-fog-wall`, `bk-fx-fog-part`   |
| burning oil     | wherever a Lantern Bearer is; the boss | a thrown lantern leaves a pool of fire for three seconds         | `bk-fx-boss`                         |
| falling balcony | Hotel Terraces                         | the one-block balcony falls a moment after it is stood on        | `bk-tile-terrace-ledges` (`crumble`) |
| chandelier      | the loggia                             | a blow to its chain drops it on who stands below                 | `bk-chandelier`                      |
| flood water     | The Cellars                            | slow wading; raiders on the catwalk have the high ground         | `bk-cellar-water`                    |
| steam pipe      | The Cellars                            | vents every few seconds; a short knock-back, no great hurt       | `bk-fx-fog-wisps` (the jet)          |
| the floor       | end of the Hotel Terraces              | breaks when the zone is clear: the way down                      | `bk-floor-break`                     |

Already in the game and used again with no new art: the powder keg, the campfire, the rolling
boulder (down the Cliff Road's flight in wave 2).

## Enemies

Old raiders come back: `grunt`, `knife`, `sling`, `assassin`, `shield`, `bomber`, the Dust Ghoul
(`ghoul`) and the Dust Hound (`hound`) out of the fog, and Kulen's `macaque` after the loot on the
terraces. Three new ones and one boss, all the game's own invented raiders: krama scarves, oilskin
and straw rain capes, leather, rope and brass. Until their frames are drawn each uses an existing
kind.

| Id            | Name            | Stand-in                          | Size      | What it does                                                                                        |
| ------------- | --------------- | --------------------------------- | --------- | --------------------------------------------------------------------------------------------------- |
| `stalker`     | Fog Stalker     | `assassin`                        | 64 × 64   | waits in the fog or behind an obstacle, leaps out with two sickles, steps back into the fog         |
| `lampman`     | Lantern Bearer  | `bomber`                          | 64 × 64   | throws oil lanterns that burn where they land; his own lantern shows through the fog before he does |
| `porter`      | Trunk Porter    | `shield`                          | 64 × 64   | walks behind a travel trunk as a shield, then throws it                                             |
| `lamplighter` | the Lamplighter | `djinn` (its body and its vanish) | 256 × 160 | boss: sweeps a lantern on a long pole, throws lanterns, rings the fog in, steps through it          |

### The boss: the Lamplighter (Me Chongkieng, មេចង្កៀង)

The raiders' chief on the hill, and the one who lit the station's old lamps again so his people
could find each other in the cloud. Very tall and gaunt, in a long patched grey-teal oilskin coat
with a high collar, a wide straw rain hat and a plain pale wooden half mask. He carries a
lamplighter's iron pole twice his height, its top bent to a hook, with one big brass storm lantern
on it; five small oil lanterns hang at his belt, and a bronze hand bell.

Why him: he is the stage's two colours as one person, a single warm light walking in cold fog.
After a kite, a tiger and a crocodile he is a quiet boss: he is hard to find, not hard to hear.
And he keeps the enemy the game's own raiders: no ghost, nothing holy, nobody real.

| Move                   | What he does                                                                                                                                                             | Warning                                                           | Art                                                  |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------- | ---------------------------------------------------- |
| Lantern sweep          | a wide level arc of the pole in front of him                                                                                                                             | the lantern swings back                                           | the amber arc in `bk-fx-boss-light`                  |
| Lantern toss           | three small lanterns thrown in a fan; each bursts into a pool of burning oil for three seconds                                                                           | he unhooks them from his belt                                     | `bk-fx-boss`, the burst in `bk-fx-boss-light`        |
| The bell               | rings it: the fog tide comes in over the roof's end and two Fog Stalkers walk out of it                                                                                  | three silver arcs spread from the bell                            | `bk-fx-boss-light`, `bk-fx-fog-wall`                 |
| Fog step               | covers his lantern, vanishes in a ring of fog, and comes out of the fog behind the hero                                                                                  | his lantern's amber disc shows in the fog a moment before he does | the fog ring in `bk-fx-boss-light`, `bk-fx-fog-part` |
| Lights out (below 40%) | every lamp on the roof goes out and the fog covers it; five lights circle the hero, four aqua and one amber. Strike the amber one to end it; an aqua one bursts into oil | the lamps go out one by one                                       | `bk-fx-ghost-lights`, `bk-fx-light`                  |

The hero shelters from the sweep behind the water tank or the chimney stack (`bk-roof-props`), and
hits the Lamplighter in the moment after a fog step, when his lantern has given him away.

**Phase two** (half health): the roof's lamps are out, the fog stays over both ends of the roof,
aqua lights drift as false lanterns, and he fog-steps more.

**The end:** his lantern breaks and goes dark (`bk-boss-weapons`). He goes down on one knee. The
fog draws back off the roof; the moon, the sea. The beacon's lamp lights. Nobody falls off the
roof.

The batch asks for **reference pictures only**: `bk-boss` (standing idle, body only on magenta,
twice), `bk-boss-cast` (the wide sweep pose) and `bk-boss-weapons`. His animated frames come later
from another tool.

## Assets and what each one is for

The whole list, with sizes and how to cut each, is in `prompts.md`. In short:

| Group                                    | Jobs | For                                                                                                       |
| ---------------------------------------- | ---- | --------------------------------------------------------------------------------------------------------- |
| sky plates and cards                     | 6    | three skies (the moonlit one twice), mission card, summary picture                                        |
| Cliff Road                               | 15   | far, middle, near, front; the road's tile kit, the rock fill, the culvert; the cable car's two stations   |
| Chapel Heath                             | 13   | far, middle, near, front; the chapel (twice), the pagoda; the heath's tile kit                            |
| Hotel Terraces                           | 17   | the hotel's front (twice), the arcade, front; the terrace kit; the floor, the gate, the chandelier        |
| The Cellars                              | 12   | back wall, near, front; the cellar kit; the flood water                                                   |
| Roof Terrace                             | 6    | skyline, props, front; the roof kit                                                                       |
| platforms, bridge, lamps, story dressing | 5    | used in every zone                                                                                        |
| breakables                               | 4    | crate and trunk, jar and urn, armchair and cabinet, the furniture barricade                               |
| hiding obstacles                         | 6    | the car (twice) and four sheets: fourteen obstacles                                                       |
| effects on magenta                       | 2    | debris; the boss's lanterns and burning oil                                                               |
| fog, rain and light on black             | 15   | five kinds of fog (two of them twice), rain, drips, waterfall, light, flame, ghost lights, boss light     |
| life                                     | 4    | crow, bats, small animals, the curtain                                                                    |
| loot                                     | 1    | food, treasure and the lantern charm                                                                      |
| rides                                    | 9    | the cliff, the cable car (twice), the hotel shaft (twice), the goods lift (twice), guide rails, lift gear |
| end door                                 | 3    | the beacon house: two seeds, and a taller one                                                             |
| raiders                                  | 3    | Fog Stalker, Lantern Bearer, Trunk Porter                                                                 |
| boss                                     | 4    | idle (twice), sweep pose, his things                                                                      |
| zone mocks                               | 5    | one screen per zone: the look to build toward                                                             |

130 jobs, 14 of them second seeds.

## Rules kept from Kulen, Tonle Sap, Ta Prohm and Preah Vihear

- **One batch, one pod session.** No test round. The risky prompts are in the batch twice.
- **Body only.** Lifts, raiders and the boss say "no fog, no glow … nothing touching the edges".
- **Nothing woven, meshed or see-through.** No cage on a lift, no grating on a catwalk, no
  scrollwork on a gate, no glass that shows what is behind it.
- **A broken thing is one thing in two or three states, left to right**, or two things in two rows.
- **Light and fog go on flat black**, not magenta: pale fog on magenta would take a pink fringe.
- **Nothing keyed may be pink.** Lotus buds are cream-white, marigolds orange, the krama red,
  pitcher plants green and rust.
- Krea draws key poses well, not loops. The four loops in the batch (`bk-fx-fog-part`,
  `bk-fx-waterfall`, `bk-fx-drips`, `bk-life-curtain`) are each "the same thing in N frames".
- **No ladders.** No prompt asks for one; the lift's guide rails say "no rungs".

## Round 1

`scripts/batch1.json`: 130 jobs, names `bk-…`, seeds 2801–2899. Run it once on a pod, never on the
local ComfyUI; the commands are at the top of `prompts.md`. Paintings land in
`~/ComfyUI-Shared/output/bokor/`. Nothing has been run.

## Not decided

- **Seeds.** The range given to this mission holds 99 seeds; the batch has 130 jobs. The last 31
  jobs start the count again at 2801 (a different prompt on the same seed paints a different
  picture). Say if the range should be widened instead, or the batch cut to 99.
- **The boss's name.** "Me Chongkieng" (មេចង្កៀង, "lantern chief") is a guess at good Khmer:
  check it. In English he is the Lamplighter.
- **The end door is a beacon house**, the hill station's old sea lamp, at the far end of the
  hotel's roof. It was chosen so that it also reads well turned round at the start of Koh Rong (a
  beacon by a shore). If the Koh Rong designer wants something else there, the roof's stair-head
  pavilion is the other choice, with the same prompt and "a small roof pavilion".
- **A cross on the chapel.** The prompt asks for none: the bell tower, the pointed windows and
  the round window say "chapel". If the user wants a plain stone cross on the gable, it is one
  phrase.
- **The cable car goes straight up.** The engine's lift rides scroll up and down only, so the car
  rises beside the cliff and its cable is drawn level through its wheels. A slanted ride would be
  new engine work.
- **Koh Ker's door at the start** stands on a cliff road in silver light. If it reads wrong
  there (a jungle temple door on a mountain road), set it back a little, in the near layer.
- **The zone mocks** are five jobs that make no game art. They can go if the pod's time matters
  more than seeing each zone as one picture first.
- **Hiding as its own ambush kind** (`hideIn`) and **the fog tide** are new engine work; the plan
  names a stand-in for each.
