# The new boss of Neak Pean: the False Naga (26 December, 19:45)

The owner looked at the painted mermaid and said: "just to let you know i don't want this boss i want futuristic alient scientific boss bro". Of four designs they chose **B, the machine snake**: `chatgpt/rework/alien-b.png` (in the arena: `notes/round6/alien-bosses.png`). Sovanmacha goes out of the mission whole: figure, fish, laugh, dance, bow, gift, words, gold shape in the lake.

## Who it is

Neak Pean means "the entwined serpents": two stone nagas hold the island. A machine from another world sank into the deepest pool, copied the shape of the nagas and pumps out the healing water. The raiders dredge for it. Name in the game: **False Naga**. In code `falseNaga`, files `false-naga-*.js`, sheet `falseNaga` (`sprites/enemies/falseNaga.png`), strips in `src/data/enemies/false-naga-sheet.js`. No line of text says "mermaid", "gold", "she" or "Sovanmacha" any more. It is an "it". It is a machine: it does not laugh, bow, wave or give. It is beaten, breaks, falls and sinks, and the water is free.

Colour: dark indigo, dull gunmetal, bone plates, and one orange-red light (eye, blade edges, gaps of the plates). Against jade water and sandstone it is the darkest and hottest thing on the screen.

## The fight: keep its bones

The fight of the mermaid was measured with 54 bot fights and works: places behind the paving, beats, marks, `kept`, rests that count double, the leap with its safe middle, slabs, three marks for three shots, columns with a dry gap that moves on, 40 to 60 s. **Keep these rules, timings and numbers; change who does it, how it looks, sounds and ends.**

| Mermaid                         | False Naga                                                                                                                                                                                  |
| ------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| glide: a gold shape under water | a long dark shape with one orange eye and glowing seams (`x-swim`)                                                                                                                          |
| rise                            | comes up straight like a machine that wakes: hood shut and dark, the eye burns, the hood snaps open (`x-rise`; going down is the same backwards: hood shuts, it sinks straight down)        |
| push of water                   | **bite**: the neck shoots out at chest height, jaw wide, and snaps shut (`x-bite`); no jet                                                                                                  |
| tail slap, wave                 | **blade tail**: the three-bladed tail comes up behind, stands in a bow over the hood, falls on the stones; the wave rolls (`x-slap-a`, `x-slap-b`)                                          |
| kerb rest, double blows         | **overheated**: neck and head lie on the kerb, vents open, steam, eye nearly out: "hit me now" (`x-rest`)                                                                                   |
| three drops                     | **hot shots**: it winds up, light in the throat, spits three times; boiling water with a hot heart (`x-bolts`, `x-shot`)                                                                    |
| golden carp                     | **drones**: small flying eel machines at knee height, called by a light signal of the hood (`x-call`, `x-drone`)                                                                            |
| leap from pool to pool          | the whole long snake flies over the paving in a bow (`x-leap-a`, `x-leap-b`)                                                                                                                |
| fish carry the slabs off        | two drones under each slab                                                                                                                                                                  |
| dance, jade dusk                | **overload**: the hood a burning fan, light out of every gap, it sways, the pool stands up in columns (`x-over-a`, `x-over-b`)                                                              |
| veil of water, shed water       | its plates turn blows aside: a short dull clang and a few hard sparks; no veil                                                                                                              |
| laugh, bow, gift, wave          | **it breaks**: jolts, lights go out one after the other, the neck falls over the kerb, lies dead, slides under; the slabs and the chest come up with the freed water (`x-end-a`, `x-end-b`) |

Sounds: no instruments and no melody (the owner rejected code-made instruments before): shaped noise, hiss, thud, metal scrape, a low hum that rises before a blow. Every blow has its own sound before it lands.

Foreshadowing on the way: where the lake showed the golden mermaid (the Gallop under the raft, far down in the Causeway, golden carp in the Pools and the Conduit), the player now sees the long dark shape with the orange eye, or one drone that flits off. Few and quiet; it must make them ask "what was that?".

## Art rules

FIRST RULE of `notes/pixel-craft.md`: plain cuts of ChatGPT paintings. Nobody draws on the snake or its drones, by hand or by script; no part is turned, bent or joined. A gap in the motion is a new order with the two neighbouring key poses as input pictures ("the drawing between figure 1 and 2 of `x-slap-a.png`"), Priority 1, in `chatgpt/rework/wanted/snake-<name>.md`, in the manner of `wanted/done/snake-*.md`. At most TEN such orders in all; the painters take them within minutes while they are awake.

One pixel of the sheet is one pixel of the 384 by 216 screen, as with the mermaid. Upright it is about 122 px from the coil's foot to the tip of the hood, about 100 of them over the water; its head must stay under the clock. The top of the coil is the line of the paving's top and of the water. Enemy sheets together stay under their limit of 64 MB: the mermaid's sheet goes out, so this one may be about 2.3 MB unpacked.

## Who does what

- FIGHT: code, moves, rules, words, sounds, ending, tests. Reads the strips from `false-naga-sheet.js`.
- BODY: the snake's own sheet, `false-naga-sheet.js`, points (jaw, blades, vents), `notes/round6/snake-strips.md` (which frame is which, its anchor, how the poses follow each other). Orders the drawings between.
- HELPERS: drones, shots, the shape in the deep, effects renamed and toned, foreshadowing in the other zones.
- Then a director joins the three, films the fight and tunes it; a fresh judge marks it; a mender cures it.

Strips to begin with (three drawings each, more when drawings between arrive): `idle rise bolts bite slap rest hurt call over leap end`.

## The lead's look at the running fight (26 December, 21:05): for the DIRECTOR, the judge and the mender

The snake is the best figure of this mission. Keep the drawing as it is. Three things of the SCENE to settle:

1. **Bone on gold.** At the middle place, in the leap and in the bite its bone plates lie over the pale gold sanctuary and the pale stone horse: the same tone, so head and jaw are lost there. The story has the cure: the machine drinks the healing water, so while it lives the island is ROBBED of its gold. From its entrance on the far island (sanctuary, stone nagas, stone horse, steps) stands one to two steps darker and cooler, in calm grey-green and mauve stone, the sky a little duller, as if a cloud stood before the sun; the paving, the tree and the gate keep their tones. When it is dead and the water runs free the noon comes back in gold, all at once with the water. This makes the end a reward that the player sees. Do it with the island's own pictures (a second palette of the same painting, whole pixels, laid over in a few hard steps or a slow change of 60 to 90 ticks), never with a flat dark veil over everything, and never on the paving where the marks and the wave must be read. If a second set of pictures costs too much memory, a tone table over the far layers does it too. Look at it at the middle place, in the leap and at the end, beside the screen of today, and keep it only if the head reads better at a glance.
2. **The hero when hit** is a white figure under a red screen while its neck lies over him: see that one finds him again at once.
3. **Its size at rest**: at rest and at the end it lies low behind the kerb; see that a player understands at a glance "strike now" (steam, open orange plates, head on the stones).
