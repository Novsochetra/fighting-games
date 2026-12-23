# Beng Mealea: the new game parts, and the shape each one has

Read `design.md` first, then `code-enemies-boss.md`, `code-mission-structure.md` and
`shared-engine.md` (what came from the sister missions). Every part here lives in files of its own
and hooks into a shared file with one line. A zone that names none of these fields plays exactly as
it does today, so no recorded run changes.

The rules of play behind all of them:

- **A thing that can hurt says so first**, by something seen and heard, for at least half a second.
- **What hurts the hero hurts raiders too**, and pays: ring outs, crushes and drops score.
- **Nothing takes the road away**: under every span there is a floor with a way out.
- The world is random only through the game's own `Math.random` calls in the simulation, never while
  drawing.

## 1. Old spans in a run (`fallingPlanks`, from Phnom Da)

One span: `fallingPlanks: [[middle, rise]]`. A run: end to end, 64 w apart. Ours differs in two
small ways, both opt-in on the road's planks art: over dry ground the boards land and lie there
(rubble lumps, dust), and `after: ticks` lets the next place wait that long behind the feet, so the
run at the end of the Rubble Field is a run and not one trap.

Both are fields of the span's picture (`bmOldSpan` in `src/data/heap-prop-sprites.js`; a road takes it with
`lakeProps: 'bengMealea'`): `lands: { frame }` (the frame of its boards lying on a floor) and `after: 60`; its
`scenes` and `runs` pick the sheet by the zone's scene and the length of the run (`render/scene/span-art.js`). Over water the boards still go in with a splash. Raiders on a span that
drops on dry ground go down with it (14 damage, 200 points each, "Dropped!"), and whoever stands under it is
struck (raiders 24, the hero 8): it shakes for 50 ticks first.

## 2. The derrick's block (`derricks`)

```js
derricks: [{ at, top, length, reach, beat, first: 'right', wave: 0, art: 'dress/derrick-block' }];
```

`at`, `top`: the pulley's offset and rise. `length`: from the pulley down to the block's **foot**, so at
rest its foot is at rise `top - length`; put that 3 to 6 w over the floor it swings over. `reach`: how far
it swings to each side (its foot is then about `reach`^2 / (2 `length`) higher). `beat`: ticks there and
back (200 is fair; its fastest is 6.3 `reach` / `beat` w a tick, a hero runs 2.5). `first`: the side it goes
to first. `wave`: the wave it is loosed in, the zone's first left out. `last`: the wave after which it dies
away, left out once the zone is won. `art`: a picture in the backdrop's
`fx`, sling and all, its foot row the stone's; left out, `dress/derrick-block`; until it is in, a plain
block is drawn. The derrick itself is dress, its jib's pulley at (`at`, `top`).

A roped stone swings across the terrace like a pendulum: `x = pivot + reach * sin(2 * pi * t / beat)`,
its height from the rope's length. It hangs still until its wave comes, then a raider lets it go (creak,
the rope tightens, the block shakes for 40 ticks) and it builds up to its whole swing in half a beat. It
strikes whoever it comes at once a pass, with the foundry hammer's two blows (`HAMMER_SLAM`): a raider goes
flying the way it swings and it scores. Only its leading side strikes, nobody is hit as it leaves him.
Toward the ends of its swing (under 0.68 of its fastest) it only hangs, and whoever is under it then is
spared till he is clear of it: that is the time to pass on foot, or he jumps it as it comes low. A hero can
stand on it nowhere. Once the zone is won it dies away in two beats.
`raise` (optional): it waits wound up that many w higher, over everybody's heads, is let down as it is loosed
and wound up again as it dies away. `sway` (optional): how far it turns to each side while it only hangs there,
grit falling off its ropes at each turn. It is drawn behind the fighters, so it never hides one.
Drawn: rope from the jib to the block as twisted rope pixels, a shadow on the floor that grows as it comes
low, dust when it brushes the paving. Sound: `blockCreak` at each end, `blockWhoosh` through the middle.

## 3. The Sawyer (`sawyer`)

A raider with `sawMove: 'sawPost'`. While a whole old span lies in his reach (`SAW_REACH` 160 w) and
he is not being hit, he walks to its nearer end, kneels and saws for 150 ticks: sawdust, a rasp every
stroke, the span trembles more and more. Then it shakes and drops as if stood on. A blow makes him
stop and he starts over. Otherwise he fights: `sawHack` (wide, slow, knocks down). He may be placed
at his post from the start (`standing`). Only one Sawyer works on a span. A run of spans he leaves whole
until a hero is out on it: it is there to be run over.

A spec only names him: `kinds: ['sawyer']` or `standing: [['sawyer', at, raise]]`. He needs firm ground as
high as the span for 16 w past its end, a level way to it and no fence between; a run is cut at its outer
ends. A blow turns him on the hero for 130 ticks, while he saws and while he watches. Through, he stands and
watches it go. A bar on the span fills as he saws. On his knee nobody moves him: others are pushed aside and
raiders on the walk pass him; pushed off his post after all, he stops and starts over. No blow stops his
`sawHack` once he heaves: step away and strike as he drags it back.

## 4. Thorn fences and the Thorn Bearer (`thornman`)

Fences are the engine's `fences` (three blows) with the thorn art. New: whoever is thrown or knocked
back into one is pricked (6 damage, thorns fly; raiders score as a trap does), once a throw.

`thornman`: `shield: true` from the front, walks slowly behind his hurdle, `thornShove` (10 w forward,
knocks back 4, light damage), turns slowly, so he is beaten from behind, from above or by a heavy
blow. Where he falls his hurdle stays standing as a thorn fence with two blows left in it, never more
than two such hurdles on a screen, never in a doorway or on an exit. It is his own hurdle, thorns to the
side he faced (`bmHurdle`), and never set down on a hero: it stands against him, on the bearer's side.

In the court the two fences are thickets of two shapes: a sheet may name the `next` one, which a fence with
another before it in its zone wears.

A fence is thorny by its picture (`thorns: true` on `bmThornFence`); a hurdle always is. He walks on at the
hero before the others, turn or no turn, and takes 44 ticks to come round (`slowTurn`). A road's own fence holds
everyone but a Vaulter on his pole, at every height. A hurdle holds only the heroes on its own floor, not who is on
a deck over it or on the floor under it: raiders hop over it (`brains/enemy/stakes.js`), as none of them breaks one
down and with the hero past it a wave would never end. A road fence with a deck over it that leads past it asks for
the same: `fences: [[offset, 0, { ownFloor: true }]]` (the last one of the Passages, under its shelf). Where
it cannot stand (a door, a lift, a span, a boat, water, a drop or a wall within 9 w, another fence within
28 w, no room between him and the hero) it bursts.

## 5. The Pole Vaulter (`vaulter`)

As Phnom Da's Pole Raider but restless: jab from far (34 w), and when the hero comes within 30 w he
vaults AWAY over him or back over a breach (`poleHop`), then comes again. Crosses breaches and
missing spans on his pole (`airStrip: 'hop'`). His vault in is marked on the floor. Fewer hit points
than a knife man's brother: 34.

`vaultIn` from 54 to 128 w, marked for 34 ticks; `poleHop` over the hero, 64 w past him, or back over a gap
within 40 w behind him. He crosses gaps up to 108 w wide and 24 w or more deep, water or dry, whose far bank
is no more than 8 w lower or 48 w higher and 28 w long, and stands at the lip when the hero is not past it.
**No other raider clears more than about 60 w** (`leap.js`): over the 80 w breach the rest drown by
themselves, so send them in from the hero's side.

A zone may say `throwsDown: 70`: its slingers then throw at a hero that far under them (left out: 50). The mission
says `throwersClimb: true`: whoever throws walks and climbs to where he has a throw, and does not wait in a pit
(`brains/enemy/get-in-line.js`).

## 6. Her light (`lure`)

```js
lure: { from, stops: [{ at, rise, until: 'loot' | 'stones' | 'fright' | number, behind: true }], out }
lureBelow: [{ from, to, rise }],                                                // a bay between two walls
```

One pale jade light that goes ahead of the heroes, up to 190 w before the first of them who can still
fight, which is 30 w inside the screen's right edge (260 would be off it). From 180 w she minds him and
slips away, the quicker the nearer he comes: about 145 w before one who runs, never under 80. It is all
one eased motion (`lure-steer.js`: her pace changes by 0.24 w a tick at most); she drifts, sinks and rises
like something breathing, hesitates, and waits at her stops. If he turns back she comes after him a little.
She kindles at `from` when a hero is 190 w from it (or before him, where he comes in further on). At a stop she hangs over (`at`, `rise`) until a hero is
within 150 w, and then until

- `'loot'`: every breakable within 56 w of the stop is broken,
- `'stones'`: every falling block within 56 w of it has fallen,
- `'fright'`: two raiders have run from her there (and 40 ticks more), or 300 ticks have passed since the
  next wave came. The first two ordinary raiders who see her at such a stop always run, and as the hero
  comes near it calls up to two of the next wave's `standing` raiders who can see her off their posts:
  place two within 60 w of it and it always happens,
- a number: so many ticks have passed (30 with no `until`),

or he has gone 60 w past it. She draws back before him while she waits. `behind: true` keeps her behind the
zone's tiles, decks and dress on her way to that stop, at it, and till she is 56 w past it. At `out` she goes
through the wall.
Leave 190 w between two stops where he should see her travel. Rises: 30 to 60 over the floor there reads
best (she lights the floor under her up to 120 w down); never put a stop inside a wall. She hurts nobody.
What she does:

- lamps within 90 w of her burn low and pale and gutter: section 9,
- a raider of an ordinary kind (no boss, armour or shield) who sees her within 70 w while he is not in a
  blow may break and run (`brains/enemy/spooked.js`: one in three, once each, at most two a wave): he drops
  his loot, says nothing, starts back from her for 14 ticks with a pale `!` over his head, runs the way the
  hero came from at 2.4 w a tick, whatever his own walk, over walls and gaps, and is gone at the
  screen's edge. He counts as beaten and scores half (150). Stuck for 45 ticks, he fights again,
- bats and moths follow her.

`lureBelow` is only drawn: the first time a hero stands within 130 w of the bay and 24 w or more over
`rise`, a light kindles by its left wall, behind the decks. It waits there for him, goes on up to 55 w
before him as he crosses, lingers near the right wall and goes in. It flees one who climbs down to it.

Pictures, all in the backdrop's `fx`: `her-light-0..3`, `her-wait-0..3`, `her-halo`, `her-halo-small`,
`her-pool`, `moth-0..3`. Each has a stand-in in code. The trail behind her and the faint light she lays on
whoever is near are always code. Sound: `lureBreath`, `lampGutter`.

## 7. Wading (`shallows` with `wade`)

`shallows: [[from, to, { wade: 0.67, rise: -12, water: 'flood' }]]`: feet in seen water. Whoever walks there
on the ground goes at that pace, heroes and raiders; jumps, dashes and blows are free. `rise`: the water's
line, -12 (a pool's) left out; the ground there must lie under it (floor -16 is 4 w deep, `rise: -8` makes
it 8). `water`: the name of its own colours in the theme (`flood: { body, line, glint }`, as `pool`) and the
end of its pictures' names (`ring-flood-0..5`, `splash-large-flood-0..8`); left out, `pool`, `ring-0..5`
and `splash-large-0..8`. The
theme needs a `pool` in any case. The water ends at the span's deepest floor, so split it at a stub of stone. Rings at every
step, a splash where someone lands, `wetStep` and `wetLand` for sounds, no dust. Decks over it are dry.

## 8. Weak roof stones (`slabs` with their own art)

`slabs: [[offset, rise, width]]` and `slabArt: 'dress/roof-weak'` on the zone. Each is a deck of its own over
an open bay: `offset` its middle, `rise` over the **floor of the bay** under it, `width` as its picture is
drawn (72 left out). `slabArt` is a name in the backdrop's `fx` with four frames, laid by their middle with
their top row on the walk line: `-0` whole, `-1` cracked, `-2` the stones that fall, `-3` the broken ends
that stay. Nobody drops through them by himself. A dive, a raider thrown on them or a hero who stays on them
for a fifth of a second (`SLAB.holds`) cracks them (half a second, blinking), so who runs on is over, then they go: a raider falls hurt (20) with the bonus of the Bayon's slabs, a hero
unhurt, onto the gallery's floor, which is real ground; the block steps out are the spec's. What lay on the
stones (coins, a ration, a chest) falls with them (`items/drop-with-floor.js`). The `-2` stones come down
till their foot (21 rows under the walk line, `SLAB.foot`) is on the floor there, and burst with dust.

## 9. The lamps

```js
// zone spec: where each flame burns, left to right
lamps: [[at, rise], [at, rise]],
lampsOut: true,             // the court: three seconds after the heroes come they go out from the right
gateLamp: [at, rise],       // dark till she is beaten and at rest
// the zone's air: every light and flame that belongs to a lamp says which, by its place in that list
{ kind: 'lightSprites', plane: 'front', lights: [
  { name: 'halo-lamp', x, y, alpha: 0.9, lamp: 0, cold: 'her-halo-small' },
  { name: 'pool-lamp', x, y, alpha: 0.8, lamp: 0 },
  { name: 'halo-lamp-large', x, y, alpha: 1, lamp: 'gate' } ] }
{ kind: 'loops', plane: 'front', loops: [{ frames: FLAME, x, foot, period: 6, lamp: 0 }] }
// the zone's scene, beside `ambient` and `afterBoss`: air that is there only while a court lamp burns
whileLit: [{ kind: 'fireflies', ... }],
```

A light with a `lamp` burns as that lamp does (`ambient/lamp-glow.js`): full, guttering low while her light
is near (then `cold`, a picture laid in its middle, shows; heard once till she has gone past 140 w), going
out, dark, or lit at the gate. The
court's go out 18 ticks apart, each with a breath of smoke (`smoke-out-0..6`, or code) and `lampOut`, and
22 fireflies are startled off as the first one goes; put the court's own fireflies in `whileLit` and again
in `afterBoss`. The gate's lights (`lampLit`, or the sound of a boss whose end lights it: `apLamp`) once `isYielding(game)` is false after her fall, so the end of
the Ap holds it back until her light is home by staying out of the phase `rest`.

## 10. The Ap (`ap`)

A floating head with long hair, a disc of light behind her, a ribbon of light under her. Never a
body, never red, never a scream. She is quick, quiet and fair.

**Body.** She hangs about 34 w over the floor, bobs, and drifts toward the hero at a walk. Her hair's
end can be struck from the ground; her face needs a jump or a moment when she is low. While she is
`unlit` nothing can hit her and she hits nobody.

| Move          | Tell (ticks)                                                       | What it does                                                                                                        | Answer                                     |
| ------------- | ------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------- | ------------------------------------------ |
| `apSwoop`     | 40: hair streams back, her light narrows to a streak, a level mark | dives across the court at head height and climbs out at the far side                                                | jump, duck under a ledge, or a thicket     |
| `hairLash`    | 34: comes low, hair lifts and spreads                              | sweeps a wide level arc before her at waist height, twice in phase two                                              | jump it, stand behind a pillar, then hit   |
| `apWisps`     | 30: eyes open wide                                                 | three wisps in a fan, each bursts where it lands                                                                    | stand between them                         |
| `lightsOut`   | 24: light shrinks                                                  | she is gone; fireflies scatter from one spot, a ring of light closes there for 45 ticks; she kindles, mostly behind | leave the ring, then she is open for 60    |
| `stoneFall`   | 45: eyes wide, hair spread                                         | three stones rise in columns of light and drop one after another on their shadows                                   | walk out of the shadows                    |
| `falseLights` | ultimate, under 40 %                                               | five pale lights circle the hero; one has a ribbon and the fireflies keep away from it: she is that one             | strike the true one: she falls out stunned |

**Thorns.** A swoop that crosses a standing thicket catches: her ribbon snaps to a stub, thorn sparks,
she hangs there for 180 ticks with her eyes shut and every blow lands double (`apCaught`), or till she
has lost 7 % of her health. It costs the thicket one of its three blows. She swoops from the side she is
on, so a hero with a thicket between them has her on it, under a lintel too; for five moves after she
swoops only where the way is open (`AP_THORNS.wary`).

**Phase two** at half: a low mist, swoops in twos, she goes out more often, one lash more.

**The end.** No knock-out: she stops, her light shrinks to one small warm bead, drifts to the gate,
lights its lamp and goes in: the bead fades (`AP_BEAD.goesIn`) only as the flame comes up (`LAMPS.kindle`). The
fireflies come back. Then the loot, as always.

A blow on her washes her gold only in part (`goldWash: 0.38` on her type), or her pale face is a yellow blot.

Health 330 at most (the Bayon Guardian keeps the most). She is met with "The Ap" on the name card.
She makes glassy, breathing sounds and no shout.

**Drawn by code** (`render/fighters/ap-light.js`): the disc in stepped bands on the pixel grid, the
ribbon as a trailing line of light that follows where she was, thinner and longer in a swoop, a stub
when caught, both gone while unlit; a soft pale pool on the floor under her that shows where she is.
