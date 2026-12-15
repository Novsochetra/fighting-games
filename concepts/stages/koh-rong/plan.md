# Mission 19: Koh Rong (draft)

Steel & Dust, the island at night. From the fog of Bokor the road comes down to the sea, and the
sea raiders hold the island across the water. They have relit the old lighthouse on its hill as a
false beacon: boats steer for it, break on the rocks, and the raiders take what washes in. The hero
lands on the white sand as the sun goes down, crosses the fishing village on stilts in the blue
hour, runs the long pier under a full moon, rides the raiders' boat hoist up the headland, climbs
the jungle hill to the lighthouse, and goes down through the rock in its old lamp lift to the sea
cave where their ship is moored. On its deck waits the Anchor Chief (Me Yutthka, មេយុថ្កា), a giant
in a brass diving helmet. All night the sea answers every touch: where a foot, a wave, a hull or a
fish stirs it, it lights electric blue.

The mission is new for the game in four ways:

- **the sea glows.** Plankton light under every step in the shallows, along every small wave, round
  every pile and hull. It is never painted into a sprite: seven pictures on flat black, drawn
  additive, and it is also how the player reads the water (a boat's wake, a diver's trail, where the
  boss swims),
- **the light changes through the mission.** Orange dusk, blue hour, full moon: three skies before
  the boss, with lanterns lighting one by one as the sun goes,
- **raiders hide.** Fifteen obstacles are big enough to crouch behind, and behind some of them a
  raider waits, gives himself away for a moment, and jumps out,
- **a lift that goes down, and a deck that rocks.** The second ride sinks through the hill; the boss
  arena tilts with the swell.

Tonle Sap already has a village on stilts, at night, in a storm on a lake. This one must not look
like it: no rain, no storm cloud, no navy sky, no lake, no long naga boats. A clear sky full of
stars, a teal sea, white sand, round granite, palm thatch and silver driftwood, and blue fire in
the water.

## Only the island

- The enemies are the game's own raiders, here as sea raiders: krama scarves, rope, shark hide,
  brass. No real navy, no uniform, no modern weapon, no engine on the boss's ship.
- No flag, no banner, no pennant, no sign, no painted eyes or symbols on a bow, no text. Sails are
  furled and plain rust-brown. Every prompt that could grow a flag says "no flags".
- No ladders, and nothing that reads as one: stilt houses have plank stairs, masts have single ropes
  ("no rope ladders, no ratlines"), the shaft's guide rails have "no rungs", pier framing is "as tall
  as a standing man so it reads as framing and not as a ladder".
- Nothing woven is see-through: nets are "rolled net bundles drawn as solid heaps", fish traps and
  crab pots are "solid shapes with no see-through gaps".
- Nothing holy is hit or stood on: the two spirit houses, the candle shrine and the offerings are
  dressing only.
- Look at every painting for a flag, a rope ladder, letters, or an eye on a boat before it is used.

## Zones

| Zone            | Screens        | Ground                                                                             | New in the game                                        |
| --------------- | -------------- | ---------------------------------------------------------------------------------- | ------------------------------------------------------ |
| Sunset Beach    | 3              | white sand, dunes, a tidepool gully, giant granite boulders, a rock shelf          | dusk light; raiders behind obstacles; the first glow   |
| Stilt Village   | 3              | plank decks at five heights over the sea, hanging decks, bobbing punts             | lanterns light as the hero comes; glow under the decks |
| Long Pier       | 2.5            | a heavy pier on piles, a low landing, a broken span, moored boats                  | raiders arrive by boat on a glowing wake               |
| Hoist ride      | 1 wide, 4 up   | the deck of a fishing punt hung in rope slings, 96 w wide                          | the lift carries the hero; the sea cliff scrolls by    |
| Lighthouse Hill | 3              | a cliff path: rock-cut stairs, terraces, a rope bridge, a hollow, floating shelves | moonlit jungle, fireflies, the beam overhead           |
| Lamp lift ride  | 1 wide, 4 down | an iron and plank lift deck on two chains, 80 w wide                               | a ride that goes down; the screen scrolls up           |
| The Cove        | boss           | the raiders' ship: stern deck, main deck, fore deck; then a stone quay             | a deck that rocks; the sea all round it glows          |

## The two rides

A ride is a short zone, one screen wide. The hero stands on a lift, the lift stays near the middle
of the screen, and everything behind it scrolls. He can still walk, jump and fight on its floor.
The lift waits until the zone is cleared and every hero stands on it.

**How a ride starts.** When the zone's last raider is down the signal lantern lights and the ship's
bell swings (both in `kr-tile-pier-dress-a`), and a ring of gold light lies on the lift's floor with
three arrows: pointing up at the hoist, down at the lamp lift (`kr-fx-lift-ready`).

### Hoist ride (after the Long Pier, about 12 seconds, up)

The raiders haul stolen boats up the headland. Their hoist is a flat fishing punt hung level in two
rope slings under a spreader beam (`kr-hoist`), on ropes from a timber crane on the cliff's rim.

| Layer                           | Art                                                                   | How it moves                                    |
| ------------------------------- | --------------------------------------------------------------------- | ----------------------------------------------- |
| sky                             | `kr-sky-moon`                                                         | still                                           |
| the bay, in the open left third | `kr-pier-far`, `kr-village-far`                                       | sink and get smaller as the punt climbs         |
| the surf far below              | `kr-fx-glow-surf` at a quarter size                                   | sinks; flares when a wave hits the cliff's foot |
| bats                            | `kr-life-wings`                                                       | pour out of a crack and cross the screen        |
| the cliff, the right two thirds | `kr-shaft-cliff`, then `kr-tile-hill-fill` behind `kr-tile-hill-face` | scrolls down at the ride's speed                |
| ledges                          | `kr-tile-hill-ledges`, vines of `kr-tile-hill-dress-a`                | with the cliff; raiders stand on them           |
| the punt: deck and far side     | `kr-hoist`                                                            | still; sways a little                           |
| fighters                        |                                                                       |                                                 |
| the punt's near side, ropes     | `kr-hoist` (lowest rows), ropes drawn in code                         | still                                           |
| the top                         | `kr-hoist-head`                                                       | comes down into view and stops                  |

On the way up: the pier's lamps drop away and the whole bay shows its glowing edge; Harpooners on
two ledges throw; a Reef Diver drops from an overhang onto the deck; Coconut Crabs climb down the
rock and over the punt's side; a wave hits the foot of the cliff and for a moment the punt is lit
blue from below; the crane and its lantern come into view. Falling out on the open side costs health
and puts the hero back on the deck.

### Lamp lift ride (after the Lighthouse Hill, about 12 seconds, down)

The lighthouse was supplied from the sea: a shaft goes down through the hill to a cave, with an old
iron lift in it (`kr-lamplift`), two chains to one ring, a brass lantern over the deck. The hero's
first blow on its brake lever lets it go.

| Layer               | Art                                                         | How it moves                                   |
| ------------------- | ----------------------------------------------------------- | ---------------------------------------------- |
| the shaft           | `kr-shaft-rock` twice, `kr-tile-hill-fill` darkened between | scrolls **up**                                 |
| things on its wall  | `kr-shaft-dressing`: lamp niches, brackets, roots, bats     | with the wall; each niche lights as it passes  |
| the counterweight   | `kr-shaft-dressing`                                         | passes upward, twice as fast as the wall       |
| the lift            | `kr-lamplift`                                               | still; jolts when the chain jams               |
| fighters            |                                                             |                                                |
| the lighthouse beam | `kr-fx-moon`                                                | a pale pulse down the shaft every four seconds |
| the grotto          | `kr-shaft-grotto`, then `kr-sky-cove` through its mouth     | rises into view and stops                      |
| the cave's light    | `kr-fx-glow-rings`, `kr-fx-glow-specks`                     | blue ripples on the water and on the ceiling   |

On the way down: raiders slide down the chains onto the deck; bats pour up past it; the chain jams,
the lift hangs for a breath and then drops a body's length (shake); the rock opens, blue light
comes up from below, and the ship lies moored in the cave's mouth. The lift stops level with a
plank landing (built from the pier kit), and a gangplank leads onto the ship.

**Game code the rides need:** the `lift` exit already rides up (Ta Prohm, Preah Vihear). A ride
down is the same exit with its layers scrolling the other way; if that is not in the engine, start
from the `fall` exit's camera and keep the lift's floor.

## Mood and light

One light, always from the **upper right**, ahead of the hero: first the sun going down into the
sea, then a waxing moon high in the same quarter of the sky. Every prompt says where its light
comes from, with one of these four, word for word:

| Where                                       | Time      | Light, as the prompts say it                                                                                          | Shadow         | Sky plate                    |
| ------------------------------------------- | --------- | --------------------------------------------------------------------------------------------------------------------- | -------------- | ---------------------------- |
| Sunset Beach                                | dusk      | low warm orange-gold sunset light from the right                                                                      | cool deep blue | `kr-sky-dusk`                |
| Stilt Village                               | blue hour | soft cool blue evening light from the upper right                                                                     | deep teal-blue | `kr-sky-bluehour`            |
| Long Pier, hoist, Lighthouse Hill, the ship | full moon | bright cool blue-white moonlight from the upper right with moonlit blue-grey mid-tones                                | deep teal-blue | `kr-sky-moon`, `kr-sky-cove` |
| things used in every zone                   | —         | bright cool blue-white moonlight from the upper right with lamp-lit warm brown wood; tinted warm on the beach in code | deep teal-blue | —                            |

- Where a picture holds a lamp or a lit window, the light sentence adds "warm amber lantern light on
  the wood near each lamp", and nowhere else (a strip asked for lamp light paints lamps on itself).
- **Paint it lit.** Krea paints "night" near black. No keyed prompt says "night" or "dark wood":
  they say "moonlit blue-grey", "lamp-lit warm brown", "mid-bright and never black", "the shade deep
  teal-blue and never black". The three night plates say "luminous deep teal-blue that is never
  black". The darkness of the night is a tint in code, and it stays light enough behind the hero.
- **Colours.** Dusk: orange, gold, coral, olive, deep blue. Night: teal, silver-blue, blue-grey,
  with amber lamps and electric cyan sea glow. "No pink, no purple" is in every prompt but one: the
  dusk sky plate, which is not keyed, may be "dusky violet-blue" at its top (the user's orange and
  purple dusk) and says "no bright pink, no magenta" instead. Every keyed dusk sprite adds "no
  violet".
- **The hero's green** (`#24be59`) is his alone: leaves are "olive and deep teal-green" or "deep
  teal-green and blue-green … no bright emerald green"; the sea glow is cyan-blue with "no green";
  fireflies are warm gold-yellow with "no green".
- **No effect in a plate or on a sprite.** Glow, beam, halo, mist, moon shafts and the surf's light
  are sixteen pictures on flat black. Lit lamps are painted as warm glass with "no halo and no
  rays". The sea strips say "no glowing plankton".
- Zone grades in code, over the paintings: beach `#f4b878` haze, village and pier `#5f9fb0`, hill
  the same with a green-teal multiply of 0.1, cove a lift of 0.1 from below in `#1fc8ff` while the
  swell passes.

## The sea's glow

The rule the player learns: **the sea lights where something touches it.**

| What touches it                     | What shows                                                   | Art                                           |
| ----------------------------------- | ------------------------------------------------------------ | --------------------------------------------- |
| a foot in wet sand or shallows      | a ring that spreads and fades, six frames                    | `kr-fx-glow-step`                             |
| a small wave on the sand or a rock  | a line of light that slides in and out                       | `kr-fx-glow-surf`                             |
| the swell on a pile, a rock, a hull | a ring at the waterline that pulses; a streak along a hull   | `kr-fx-glow-rings`                            |
| a foot in a tidepool                | the pool lights and twinkles for two seconds                 | `kr-fx-glow-rings`, `kr-tile-beach-tidepools` |
| anything that falls in              | a crown of light over the plain splash, then droplets        | `kr-fx-glow-splash` over `kr-fx-water`        |
| wet feet on planks                  | four footprints that fade                                    | `kr-fx-glow-rings`                            |
| fish, jellyfish                     | darting trails, slow pulsing bells                           | `kr-fx-glow-trails`, `kr-life-shore`          |
| a raiders' boat                     | a long wake seen before the boat: the boat ambush's warning  | `kr-fx-glow-trails`                           |
| a diver under the decks             | a slow trail between the piles: his tell                     | `kr-fx-glow-trails`                           |
| the open sea, after a wave          | a faint field of sparkle                                     | `kr-fx-glow-specks`                           |
| the boss                            | his trail under the ship, the wave he calls, the slam's ring | `kr-fx-boss-light`, `kr-fx-glow-wash`         |

It starts on the last screen of the beach, as the sky turns blue: first one wave's edge, then the
hero's own footprints. From the hill the two bays far below are thin glowing lines. In the cave the
water's light ripples on the rock ceiling.

## Zone maps

**How to read them.** One character is one block, 16 w wide; one line is 16 w of height. A screen is
24 characters wide and 13 lines tall. The number at the left is how high a fighter's feet are when
he stands in that line; the ground under him is drawn in the line below.

```
=  top strip, the walk line      #  fill: sand, rock, the ship's hull    ^  dune slope
/ \  stair, steps of 8 w         _  plank deck                           i  pile or stilt
~  floating slab or hanging deck -  rope bridge, gangplank               :  rope or chain
v  underside: roots, floats      w  the sea (it glows where touched)     t  tidepool
n  a moored boat or punt (bobs)  c  a boat's cabin                       o  stepping rock
O  giant boulder (flat top)      A  arch or passage to walk under        F  the waterfall
H  hiding obstacle               B  breakable   L  loot   X  hazard      *  lantern or fire
P  coconut palm                  h  house behind the fight               T  spirit house
E  raider gate (closes a fight)  S  the lighthouse   K  the hoist's crane   M  mast
D  a door                        [__]  a lift       W1  where a wave is fought
```

**What the hero can do, and so what the maps may ask.** He walks, jumps and drops. He walks up a
step of 8 w (every `/`), jumps onto anything up to two blocks higher (32 w), jumps a gap of two and
a half blocks (40 w), and drops any height. No ladder anywhere. Every fight is on a flat run of at
least seven blocks; height is for flavour, loot, short cuts and the raiders' perches, never a wall
in the middle of a fight. A fall into the sea costs health and puts the hero back on the last deck.

### Sunset Beach (3 screens): the light goes

```
 +48                                             L              L
 +32                                            OOO      ~~    ~~~
 +16  DDD                 P  HHH P  P B         OOOOO  B   HHH    B
   0  DDD  B  HHHHH  B   ==============      OO OOOAA==============        *
 -16 ==================^^##############^^  L ========##############====owo___
 -32 ####################################tttt##########################wwwwww
 -48 ##################################################################wwwwww
wave       W1 ---------   W2 ---------                W3 ---------
beat 1     2           3                 4   5       6             7
     |screen 1               |screen 2               |screen 3
```

| Beat | Where | What happens                                                                                                                                                                                                                     | What the player feels               |
| ---- | ----- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------- |
| 1    | 0–5   | Out of Bokor's door, turned round, onto white sand. The sun is on the sea's edge, the palms are black against orange, the headland and its unlit lighthouse stand far off on the right. A sea eagle glides.                      | Warm, wide, a breath after the fog. |
| 2    | 6–17  | Wave 1 on twelve flat blocks of sand. A fishing boat lies hauled up on its side (H): a raider comes over it. Ghost crabs scatter from every step.                                                                                | The first surprise, on easy ground. |
| 3    | 18–35 | A dune up to the palm grove: wave 2 on fourteen blocks. Raiders drop from the palm crowns; one bursts through the mat door of the thatch hut (H); coconuts fall where a shadow grows. Long shafts of low sun between the trunks. | Look up, look round.                |
| 4    | 36–39 | The gully: a dip with tidepools, an egret, loot. The pools hold the orange sky.                                                                                                                                                  | A quiet treat.                      |
| 5    | 40–47 | The boulders: a low slab, a tall one three blocks up with loot on top, a leaning pair to walk under.                                                                                                                             | Play: height as a toy.              |
| 6    | 48–61 | The rock shelf above the water: wave 3 on fourteen blocks, Harpooners on two floating slabs, Coconut Crabs out of the cracks, a raider behind the great boulder (H). The sky is turning blue.                                    | Pressure from above and below.      |
| 7    | 62–71 | Wet sand. The first small wave comes in and its edge lights blue; then the hero's own footprints do. Two stepping rocks to the village's first deck, where one lantern is lit.                                                   | Wonder, and the way on.             |

### Stilt Village (3 screens): lamps over the water

```
 +64
 +48              hhhh            hhhh hhhh        L
 +32               B              hhhh hhhh    //______\\
 +16              ____     ~~   *  HHH  B HH //  vvvvvv  \\             E
   0    *  B  HHH*      ~~     ______________              \\  B X  B   E  *
 -16 ___________________       i  i  i  i  i     L  *    //__________________
 -32 i  i  i  i  i  i  i nn nn i  i  i  i  i  ___________    i  i  i  i  i  i
 -48 wwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwww
 -64 wwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwww
wave       W1 ---------         W2 ---------                 W3 -------
beat 1     2            3      4             5               6           7
     |screen 1               |screen 2               |screen 3
```

| Beat | Where | What happens                                                                                                                                                                                                                 | What the player feels                       |
| ---- | ----- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------- |
| 1    | 0–5   | The first walkway. Lanterns light one by one as he passes; a cat watches from a roof; rings of light pulse round every stilt below.                                                                                          | Welcome, and watched.                       |
| 2    | 6–18  | Wave 1 on thirteen blocks of boardwalk. A raider waits behind the stack of fish traps (H); a Harpooner stands on a porch deck two blocks up.                                                                                 | The village is not empty.                   |
| 3    | 19–25 | The gap: six blocks of open sea. Over the top by two hanging decks, or low by two punts that bob and dip under his weight and light the water at each dip.                                                                   | A choice, and the sea close under his feet. |
| 4    | 26–39 | The square, one block up: wave 2 on fourteen blocks. One raider cuts his way through the sail drying on its frame (H), one comes round the rainwater jars (H), two drop from the thatch.                                     | The fight the zone is about.                |
| 5    | 40–55 | Up the stairs to a roof walk three blocks up (loot, the whole bay in view), or down to the low landing under it, a block over the water, among hanging floats and dried fish (loot, a lamp, the glow lapping at the planks). | Two ways, both pretty.                      |
| 6    | 56–67 | The fish market deck: wave 3 on eleven blocks, shut in by the raiders' gate. A slow trail of light moves under the planks, stops, and a Reef Diver comes up through the hatch (X).                                           | The glow as a warning.                      |
| 7    | 68–71 | The gate breaks. The pier runs out straight toward the headland, and the moon is up.                                                                                                                                         | A reveal.                                   |

### Long Pier (2.5 screens): the open sea

```
 +80              :                                        :    :
 +64              :                                        :    :
 +48              :                                        :    :
 +32              :L                             L         :    :
 +16              ~~~                            B         :    :
   0     *   HHH B        *    ~~ ~~  B  HHH *  BB  B HHH *[____]
 -16 _________________\\______      _____________________________
 -32 i   i   i   i   i  \\  Li   cc i   i   i   i   i   i   i   i
 -48 i   i   i   i   i   i_____nnnnni   i   i   i   i   i   i   i
 -64 wwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwww
 -80 wwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwww
wave      W1 --------               W2 (boats) -   W3 -----
beat 1    2           3             4           5  6       7
     |screen 1               |screen 2               |screen 3
```

| Beat | Where | What happens                                                                                                                                                                                           | What the player feels                      |
| ---- | ----- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------ |
| 1    | 0–4   | Full moon, a silver path on the water, the headland and the lit lighthouse ahead. Fish leap and leave trails.                                                                                          | Exposed and beautiful.                     |
| 2    | 5–16  | Wave 1 on twelve blocks. A raider throws off the tarp of a crate stack (H). A pallet hangs from the crane two blocks up, with loot.                                                                    | Cargo as cover, for both sides.            |
| 3    | 17–30 | A stair goes down to the low landing, two blocks under the deck; ahead the span is broken, six blocks gone. Low: over a moored fishing boat's deck and its cabin roof. High: over two hanging pallets. | The pier at two heights.                   |
| 4    | 31–42 | Wave 2 comes by sea: three long wakes of light, then the boats, then raiders over the side onto twelve blocks of deck. One was behind the barrels all along (H).                                       | The mission's picture: boats on blue fire. |
| 5    | 43–45 | Crates stacked as steps, loot on the top one.                                                                                                                                                          | A breath.                                  |
| 6    | 46–53 | The pier head under the cliff: wave 3 on eight blocks, a raider out of the net shed's half door (H), Harpooners on a moored boat's cabin roof.                                                         | Cornered against the rock.                 |
| 7    | 54–59 | The hoist: a punt in rope slings. The lantern lights, the bell rings.                                                                                                                                  | One way on: up.                            |

### Lighthouse Hill (3 screens): the climb

```
+176                                                               **
+160                                                               SS
+144                                                               SS
+128                                                               SS E
+112                                                L         B HH SS E [___]
 +96                                                ~~  T* //================
 +80                                                 //====##################
 +64                  L                         A  //########################
 +48                 ~~~     F        HHHB *XHH A//##########################
 +32             HHH B       F     //============############################
 +16  KK     //============------==##########################################
   0  KK   //###########     F  =############################################
 -16 ======#############L*   F =#############################################
 -32 ###################=======##############################################
 -48 ########################################################################
wave           W1 --------           W2 --------             W3 -----
beat 1     2   3           4         5           6     7     8          9
     |screen 1               |screen 2               |screen 3
```

| Beat | Where | What happens                                                                                                                                                                                                                   | What the player feels         |
| ---- | ----- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------- |
| 1    | 0–5   | Off the punt at the crane. Far below, two bays drawn in thin blue light and the village's lamps. Fireflies.                                                                                                                    | How far he has come.          |
| 2    | 6–9   | The first rock-cut stair, with nobody on it.                                                                                                                                                                                   | Rising.                       |
| 3    | 10–21 | Terrace A: wave 1 on twelve blocks under moon shafts through the leaves. A raider waits behind the fig-wrapped boulder (H); fireflies scatter from it a moment before. A shelf floats two blocks up with loot.                 | The jungle hides things.      |
| 4    | 22–29 | The gully. A rope bridge crosses it beside a thin waterfall. Or drop to the pool ledge three blocks down and walk left into the hollow under terrace A: a candle shrine, loot, roots overhead; three block steps lead back up. | A choice and a secret.        |
| 5    | 30–43 | Terrace B, the raiders' camp: wave 2 on twelve blocks round their fire (X). One raider comes out of the tarp lean-to (H), one out of the banana clump (H). The path then passes under a giant leaning boulder.                 | Their place, taken from them. |
| 6    | 44–49 | The long stair, six steps, with a shelf beside it for loot. The beam passes overhead for the first time.                                                                                                                       | The goal is close.            |
| 7    | 50–53 | A landing with a spirit house and a lit candle. The sea on three sides.                                                                                                                                                        | Peace.                        |
| 8    | 54–66 | The lighthouse yard: wave 3 on nine blocks under the tower, shut in by the gate, the beam sweeping. A raider behind the lamp-oil casks (H); an owl on the wall.                                                                | The zone's own arena.         |
| 9    | 67–71 | The shaft mouth and its iron wheel. The lantern lights.                                                                                                                                                                        | Down, for once.               |

The path gains 112 w, half a screen, so the camera follows the ground up here as on Preah Vihear's
Gate Stairs.

### The Cove (boss): the deck

```
 +96             M
 +80             M                  M
 +64             M                  M
 +48             M   ~~~            M
 +32             M          ~~      M
 +16       c *   M                         DDD
   0      =====\   HHH   XX   B * /====>   DDD
 -16 ____-######==================##### -======
 -32 iwwiw#############################ww######
 -48 wwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwww######
beat 1          2                        3
     |screen 1               |screen 2
```

| Beat | Where | What happens                                                                                                                                                                                                                                 | What the player feels     |
| ---- | ----- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------- |
| 1    | 0–10  | Off the lift onto a plank landing in the cave, over the gangplank onto the ship's stern. The mooring line parts. The ship drifts out under the arch into open water, the lighthouse high behind on the left, the moon ahead.                 | The quiet before.         |
| 2    | 11–34 | The fight, on eighteen flat blocks of main deck between two raised decks. The deck tilts with the swell. A spar and a pallet hang overhead; deck cargo (H) and the hold's hatch (X) let raiders out in phase two; there is sea at both ends. | A duel on a moving floor. |
| 3    | 35–41 | When he falls, the ship comes to rest against a stone quay. A gangplank drops. On the quay stands the keeper's storehouse: the END door (D).                                                                                                 | Landfall.                 |

## Hiding obstacles

Each is at least 36 w tall and 30 w wide (the hero is 30 w), solid, and reads as something to
crouch behind. They stand at the back of the play plane: fighters pass in front, and a hidden raider
is drawn behind his obstacle until he jumps.

| Zone    | Obstacle                                      | Hides a raider | How he comes out                        | Art                                               |
| ------- | --------------------------------------------- | -------------- | --------------------------------------- | ------------------------------------------------- |
| Beach   | fishing boat hauled up on its side, 80 × 40 w | yes, wave 1    | vaults the hull                         | `kr-obstacles-beach`                              |
| Beach   | palm-thatch hut with a mat door, 48 × 48 w    | yes, wave 2    | bursts through the mat                  | `kr-obstacles-beach`, mat in `-sprung`            |
| Beach   | great granite boulder, 48 × 44 w              | yes, wave 3    | round its side                          | `kr-obstacles-beach`                              |
| Village | stack of fish traps, 55 × 42 w                | yes, wave 1    | kicks the top traps off                 | `kr-obstacles-village`, traps in `-sprung`        |
| Village | sail drying on a frame, 60 × 48 w             | yes, wave 2    | cuts through it                         | `kr-obstacles-village`, slashed sail in `-sprung` |
| Village | man-high rainwater jars, 50 × 40 w            | yes, wave 2    | round its side                          | `kr-obstacles-village`                            |
| Pier    | tarped crate stack, 48 × 44 w                 | yes, wave 1    | throws the tarp off                     | `kr-obstacles-pier`, tarp in `-sprung`            |
| Pier    | pyramid of barrels, 55 × 40 w                 | yes, wave 2    | over the top; one barrel rolls          | `kr-obstacles-pier`, barrel in `-sprung`          |
| Pier    | net shed with a half door, 60 × 50 w          | yes, wave 3    | kicks the door open                     | `kr-obstacles-pier`                               |
| Hill    | fig-wrapped boulder, 48 × 45 w                | yes, wave 1    | round its side; fireflies scatter first | `kr-obstacles-hill`                               |
| Hill    | tarp lean-to, 55 × 40 w                       | yes, wave 2    | the frame falls                         | `kr-obstacles-hill`, frame in `-sprung`           |
| Hill    | banana clump, 45 × 48 w                       | yes, wave 2    | leaves fly                              | `kr-obstacles-hill`, leaves in `-sprung`          |
| Hill    | lamp-oil casks under a tarp, 45 × 40 w        | yes, wave 3    | throws the tarp off                     | `kr-obstacles-hill`                               |
| Ship    | deck cargo under a tarp                       | yes, phase two | throws the tarp off                     | `kr-junk`, tarp in `-sprung`                      |
| Ship    | the hold's hatch                              | yes, phase two | the lid flies open                      | `kr-boat-deck-props`                              |

Not every one hides somebody every time: on a second play the raider is behind a different one of
the zone's obstacles, so the player learns to watch all of them.

**The tell.** For about a second before he jumps: a pair of eyes or a blade glints at the
obstacle's edge (`kr-fx-ambush`), the obstacle shakes, fireflies or ghost crabs near it scatter.
Then the alarm burst, the loose part flies (`kr-obstacles-sprung`), and he lands where the hero
stood.

**In the engine.** `ambushes.js` has `drop`, `burrow` and `boat`. Hiding is a fourth kind beside
them, `hideIn(kinds)`, built on `drop` (which can already wait on a perch in sight and leap from
it): the perch is the obstacle's place, the wait is behind it instead of on it. Until it exists,
`dropIn` with the obstacle's top as the perch plays almost the same. The other three are used too:
`drop` from the palm crowns and the thatch roofs, `burrow` for a Reef Diver under wet sand or under
the planks (the mound is `kr-fx-sand`, or the swimmer's trail), `boat` for the pier's second wave.

## Tile kit

One block is 16 w (32 s), a little over half the hero's height; a walked step is half a block, a
jumped step one block. Every natural sheet says "everything sized in the same equal square units on
one regular pixel grid", so pieces from different sheets fit. The references in
`concepts/stages/tile-reference/` are for style and for the list of pieces only; nothing of their
layout is copied.

| Piece                                  | Sunset Beach                                               | Stilt Village                                                   | Long Pier                                           | Lighthouse Hill                                            | The ship                                           |
| -------------------------------------- | ---------------------------------------------------------- | --------------------------------------------------------------- | --------------------------------------------------- | ---------------------------------------------------------- | -------------------------------------------------- |
| top strip with its lip, tiles sideways | `-beach-top`: a white sand lip with shells and beach grass | `-village-deck-top`: plank ends on a lashed beam                | `-pier-top`: plank ends, a bolted kerb, a deep beam | `-hill-top`: a lip of moss, ferns and leaves               | `-boat-deck`: the deck's edge over the hull's side |
| end caps                               | `-beach-caps`: crumbling bank, roots                       | `-village-caps`: left, right and broken ends on a post          | `-pier-pieces`: the broken span's two ends          | `-hill-caps`: ragged cliff ends                            | `-boat-ends`: the raised stern and bow             |
| fill                                   | `-beach-fill`: layered sand, shells, stones                | `-village-piles`: posts and a braced pair, open between         | `-pier-piles`: thick piles and an X-braced bay      | `-hill-fill`: granite blocks, earth, roots                 | the hull courses of `-boat-deck`                   |
| underside                              | `-beach-under`: palm roots, sand clumps, seaweed           | `-village-under`: rope loops, glass floats, dried fish          | the village's                                       | `-hill-under`: stone teeth, roots, vines, drips            | —                                                  |
| wall face, tiles upward                | the hill's, tinted warm                                    | the pile posts                                                  | the piles                                           | `-hill-face`: two cliff sides, a boulder stack             | —                                                  |
| steps, stairs, slopes                  | `-beach-slopes`: dunes up and down, rock steps             | `-village-stairs`: stairs, a box step, a gangplank              | `-pier-pieces`: a stair down, crate steps           | `-hill-steps`: rock-cut stairs, block steps                | the two steps of `-boat-ends`                      |
| floating platforms                     | `-beach-ledges`: granite slabs 1, 2, 3 wide                | `-village-platforms`: two hanging decks, a trestle deck, a punt | the hanging pallet of `-pier-pieces`; `-pier-boats` | `-hill-ledges`: mossy shelves 1, 2, 3 wide                 | the hanging spar of `kr-boat-deck-props`           |
| high ground, caves                     | `-beach-boulders`: four flat-topped boulders, one an arch  | —                                                               | —                                                   | `-hill-arch`: leaning boulder, cave mouth, pillar and roof | —                                                  |
| bridges, water                         | `-beach-tidepools`                                         | —                                                               | —                                                   | `-hill-bridge`, `-hill-bridge-ends`, `-hill-waterfall`     | —                                                  |
| small dressing                         | `-beach-dress-a`, `-b`                                     | `-village-dress-a` (lamps), `-b`                                | `-pier-dress-a`, `-b`                               | `-hill-dress-a`, `-b`                                      | `kr-boat-deck-props`                               |

(Every name starts with `kr-tile` unless it is written in full.) Thirty-two kit jobs and eight
sheets of small things, in the one batch.

- **Small things on the tiles** are what the user asked for most. Ninety-six of them on eight
  sheets, each sheet twelve sprites on its own foot line: shells, a starfish, an urchin, coral,
  seaweed, a glass float, driftwood; beach grass, creeper, sprouting coconuts, a small anchor; five
  lamps each dark and lit; fish baskets, drying trays, squid strings, a stove, a crab bucket;
  bollards, cleats, chain, the bell, the signal lantern; fish crates with ice, casks, scales, oyster
  shells; ferns, mushrooms on a log, an orchid, hanging vines, moss; a candle shrine, an offering,
  a cairn, the raiders' cold fire. Two to four a screen, never two alike side by side; vines and
  floats hang under ledges and decks.
- **Step-downs are their own pieces**, never mirrors: a mirror would be lit from the left.
- **Timber over water.** Deck strips, piles, caps and boats say "no water, no waves, no reflections,
  no glow" and are cut flat at the waterline. The sea is its own strip (`kr-water-dusk`,
  `kr-water-night`), a band of wavelets goes in front (`kr-water-front`), and the glow goes on top.

## Layers, zone by zone

| Zone            | 0.03                         | 0.12–0.25                                    | 0.45 near                           | 1.0 play plane                                                                               | front                                                |
| --------------- | ---------------------------- | -------------------------------------------- | ----------------------------------- | -------------------------------------------------------------------------------------------- | ---------------------------------------------------- |
| Sunset Beach    | `kr-sky-dusk`                | `kr-beach-far` 0.12, `kr-beach-mid` 0.25     | `kr-beach-near`                     | beach kit, `kr-obstacles-beach`, `kr-water-dusk` in the gully and at the end                 | `kr-beach-front` 1.3                                 |
| Stilt Village   | `kr-sky-bluehour`            | `kr-village-far` 0.12, `kr-village-mid` 0.25 | `kr-village-near`                   | village kit, `kr-obstacles-village`, `kr-endwall`, `kr-water-night` under it all             | `kr-timber-front` 1.3, `kr-water-front`              |
| Long Pier       | `kr-sky-moon`                | `kr-pier-far` 0.12                           | `kr-pier-near`                      | pier kit, `kr-tile-pier-boats`, `kr-obstacles-pier`, `kr-hoist`, `kr-water-night`            | `kr-timber-front` 1.3, `kr-water-front`              |
| Hoist ride      | `kr-sky-moon`                | `kr-pier-far`, `kr-village-far` sinking      | —                                   | `kr-shaft-cliff`, the hoist, `kr-hoist-head`                                                 | the punt's near side                                 |
| Lighthouse Hill | `kr-sky-moon`, 30 rows lower | `kr-hill-far` 0.12, `kr-hill-mid` 0.25       | `kr-hill-near`, `kr-lighthouse`     | hill kit, `kr-obstacles-hill`, `kr-endwall`, `kr-lamplift-head`                              | `kr-hill-front` 1.3, the leaning boulder's near half |
| Lamp lift ride  | —                            | —                                            | —                                   | `kr-shaft-rock`, `kr-shaft-dressing`, the lift, `kr-shaft-grotto`                            | —                                                    |
| The Cove        | `kr-sky-cove`                | `kr-cove-stacks` 0.25                        | `kr-cove-arch` 0.6, `kr-boat-masts` | `kr-junk` (or the ship kit), `kr-boat-deck-props`, the quay from the pier kit, `kr-door-end` | the arch's near leg 1.2, `kr-water-front`            |

Every layer is made for side-scrolling: a clear outline, pieces standing apart with gaps, nothing
cut by the picture's edge, the lowest quarter of each plate pale and plain behind the fighters, and
front layers kept below row 150 or above row 60.

## Things that are alive

- **Sea.** The glow, in every form above. Fish leap and leave trails; flying fish skip by the pier;
  jellyfish of light drift under the village.
- **Shore.** Ghost crabs run from every step; hermit crabs; an egret in the tidepools; a sea eagle
  over the beach at dusk; a gull asleep on a bollard that flies when the fight comes near.
- **Village.** A cat on a roof, a dog that wakes, a hen, a gecko by a lamp, moths round every lit
  lantern, glass floats that swing under the eaves.
- **Hill.** Fireflies everywhere, fruit bats across the moon, an owl on the yard wall, the thin
  waterfall and its spray, the raiders' fire (`kr-fx-flame`), palm crowns that sway (in code).
- **Light.** Lanterns that light as the hero comes; the lighthouse beam turning; moon shafts through
  the leaves; shooting stars; lamp reflections that wobble on the water.

## Hazards

| Hazard          | Where               | What it does                                                          | Art                                                      |
| --------------- | ------------------- | --------------------------------------------------------------------- | -------------------------------------------------------- |
| falling coconut | palm grove          | a shadow grows on the sand, a coconut falls and splits                | `kr-fx-sand`                                             |
| the sea         | village, pier, ship | a fall costs health and puts the hero back on the last deck           | `kr-fx-glow-splash`, `kr-fx-water`                       |
| bobbing punts   | village, pier       | a punt dips under a fighter and drifts a little                       | `kr-tile-village-platforms`, `kr-tile-pier-boats`        |
| the hatch       | fish market deck    | a Reef Diver comes up through it; his trail warns first               | `kr-fx-glow-trails`                                      |
| boat raid       | pier                | raiders arrive on boats; their wakes warn first                       | `kr-fx-glow-trails`; the game's own raider boats, tinted |
| the campfire    | raiders' camp       | burns whoever is thrown into it (already in the game)                 | `kr-fx-flame`                                            |
| the swell       | the ship            | the deck tilts; loose casks roll downhill                             | code, `kr-breakables-a`                                  |
| the wave        | the ship            | a wall of glowing water crosses the deck and pushes everyone along it | `kr-fx-glow-wash`, `kr-fx-boss`                          |

## Enemies

Old raiders come back (`knife`, `grunt`, `jackal`, `assassin`, `sling`, `shield`, `bomber`, and
`macaque` after the loot on the hill). Three new ones and one boss; until their frames are drawn
each uses an existing kind.

| Id          | Name         | Size    | What it does                                                                                     | Stands in  |
| ----------- | ------------ | ------- | ------------------------------------------------------------------------------------------------ | ---------- |
| `harpooner` | Harpooner    | 64×64   | throws barbed harpoons from a perch; on a hit the line tugs the hero a step toward the water     | `sentry`   |
| `diver`     | Reef Diver   | 64×64   | the one who hides: behind obstacles, under wet sand, under the decks; two quick cuts and away    | `assassin` |
| `crab`      | Coconut Crab | 64×48   | low and armoured, comes out of cracks and down cliffs, pinches and holds                         | `scorpion` |
| `yutthka`   | Anchor Chief | 256×160 | boss: anchor slam, chain sweep, harpoon lance, calls the wave, dives and comes up the other side | `colossus` |

### The boss: the Anchor Chief (Me Yutthka, មេយុថ្កា)

The raiders' captain, a wrecker who walks the sea bed in a salvaged brass diving helmet to strip
the boats his false light has sunk. A giant: barrel chest, a long coat of grey shark hide with a
collar of shark teeth over a patched canvas diving suit, lead weights on a rope belt, brass-toed
boots. His weapon is a ship's anchor on a length of chain, and a barbed harpoon lance in his other
hand.

Why him: after a beast in the water (the Crocodile King) and a man in the air (the Kite Lord), this
is a man of the deep, heavy where the Kite Lord was light. The round helmet gives him an outline
nobody else in the game has, and his best move is the stage's own idea: he goes into the sea, and
the sea shows where he is.

| Move        | What he does                                                                  | Warning                                  | Art                                                         |
| ----------- | ----------------------------------------------------------------------------- | ---------------------------------------- | ----------------------------------------------------------- |
| Anchor slam | brings the anchor down in front of him; the deck jumps, casks roll            | he lifts it over his head                | `kr-boss-slam`, ring in `kr-fx-boss` and `kr-fx-boss-light` |
| Chain sweep | swings the anchor low on its chain across half the deck: jump it              | he lets out chain                        | `kr-boss-slam`, arc in `kr-fx-boss`                         |
| Lance       | throws the harpoon lance; it sticks in the deck and is a step up for a moment | he leans back                            | `kr-boss-slam`, streak in `kr-fx-boss`                      |
| The wave    | strikes the rail with the anchor: a wall of glowing water crosses the deck    | the sea beside the ship brightens        | `kr-fx-glow-wash`                                           |
| Deep dive   | steps off the side, swims under the ship, and bursts up over the other rail   | his trail of light passes under the deck | `kr-fx-boss-light`, `kr-fx-glow-splash`                     |

The hero stands on the raised stern or fore deck to let the wave pass under him, and hits the
Anchor Chief while his anchor is stuck in the planks after a slam.

**Phase two** (half health): the swell is higher, the tilt wider, his porthole is lit amber
(`kr-fx-boss-light`), raiders come out of the hatch and from behind the deck cargo, and he dives
twice in a row.

**The end:** the helmet cracks (`kr-boss-weapons`), he sits down hard against the mast, and the
anchor goes over the side with a last great ring of light. The ship drifts onto the quay.

The batch asks for **reference pictures only**: `kr-boss` (idle, twice), `kr-boss-slam` (three key
poses) and `kr-boss-weapons`. No glow, no water and no lit porthole on the body. His frames come
later from another tool.

## The end door

Koh Rong starts on Bokor's door turned round, so only its END door is designed here: `kr-door-end`,
four seeds. It is the lighthouse keeper's storehouse on the stone quay: whitewashed stone, a clay
tile roof, teal shutters, a brass lantern. It follows the twelve doors of
`concepts/stages/side-doors/scripts/batch3.json` (three-quarter view from the front left, steps on
the left, the only doorway in the left side wall, the front wall turned away with no door) and adds
the sentence the brief asks for, word for word, so the steps and the building end on one straight
row like `doors/pine-ridge.png`, with nothing under them. Nothing is asked "at its foot": the
lantern is on the wall and the glass float hangs under the eave.

## Assets

The whole list, with sizes and how to cut each, is in `prompts.md`.

| Group                              | Jobs | For                                                                       |
| ---------------------------------- | ---- | ------------------------------------------------------------------------- |
| skies and cards                    | 8    | four skies (two of them twice), mission card, summary picture             |
| sea strips                         | 3    | the sea at dusk and under the moon, a band of wavelets                    |
| tile kit                           | 32   | beach 8, village 6, pier 4, hill 11, ship 3                               |
| small things on the tiles          | 8    | two sheets of twelve for each of the four zones                           |
| far, middle, near and front layers | 14   | beach 4, village 4, pier 2, hill 4                                        |
| the cove                           | 3    | sea stacks, the cave's arch, what stands on the deck                      |
| hiding obstacles                   | 6    | four zone sheets (the beach twice) and the parts that fly                 |
| breakables                         | 4    | fish crate and cask, jar and coconuts, barricade, gate                    |
| effects on magenta                 | 4    | debris, sand, plain water, the boss                                       |
| sea glow on black                  | 8    | step, splash, rings, trails, specks, surf (twice), the wave               |
| light on black                     | 8    | lamps, flame, moon and beam, dusk, fireflies, lift cue, ambush tell, boss |
| life                               | 3    | shore, wings, village                                                     |
| loot                               | 2    | food, treasure and the pearl                                              |
| set pieces                         | 4    | the ship and the lighthouse, each twice                                   |
| the two lifts and their stations   | 7    | hoist (twice), lamp lift (twice), two heads, shaft dressing               |
| tall shaft plates                  | 5    | the sea cliff (twice), the rock shaft, the grotto (twice)                 |
| raiders                            | 3    | Harpooner, Reef Diver, Coconut Crab                                       |
| boss                               | 4    | idle (twice), key poses, weapons                                          |
| end door                           | 4    | one door, four seeds                                                      |

130 jobs, 14 of them second seeds.

## Rules kept from the earlier missions

- **One batch, one pod session.** No test round; the risky prompts are in it twice.
- **Body only.** Lifts, raiders and the boss say "no glow, no water drops, no splashes" and "nothing
  touching the edges of the picture".
- **A broken thing is one thing in two or three states, left to right**, or two things in two rows.
- **Edge-on means edge-on**: "only the front edge … is visible and its top surface is not visible".
- **Light effects go on flat black**, not magenta.
- Pale things on magenta take a pink fringe (the lighthouse, the door, white sand, the egret, the
  frangipani): run `purekey.py` before `key`.
- Krea draws key poses well, not loops: the life sheets are poses to pick from.

## Not decided

- **The boss's name.** "Me Yutthka" (មេយុថ្កា, "anchor chief") is a guess at good Khmer: check it.
- **The diving helmet.** It is the most machine-like thing a boss has worn. If it sits wrong beside
  the Kite Lord's hide and bamboo, the same body works with a helmet of riveted bronze plates and a
  shark's jaw.
- **Where the end door stands.** Here the ship drifts to a stone quay and the door is the keeper's
  storehouse on it, so mission 20 starts from a building on flat ground. The other way is the
  ship's own cabin as the door, which is closer to the fight but hard to keep on a flat ground line.
- **A lift that goes down.** The engine rides up and falls down today. The lamp lift needs a ride
  down, or it becomes a `fall` with a lift's floor.
- **Hiding as its own ambush kind** (`hideIn`), or `dropIn` from the obstacle's top.
- **Whether the ship drifts** during the fight (the sea stacks scroll by behind a locked arena) or
  lies still in the cove.
- **How dark the night is.** The paintings are asked mid-bright; the tint is a number in code.
  Tonle Sap's night is the darkest the hero has stayed readable in.
- **Seeds.** The range has 99 seeds and the batch 130 jobs, so the seeds run 2901–2999 and then
  again 2901–2931. Thirty-one seeds are used twice, each time with a different prompt.
