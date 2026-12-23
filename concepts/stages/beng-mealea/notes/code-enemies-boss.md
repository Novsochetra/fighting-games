# How enemies and bosses are built (notes for the Beng Mealea builder)

Read-only survey of the worktree `beng-mealea-f2577c` at 745beed1, plus the two sibling worktrees
(uncommitted). All paths below are relative to the worktree root
`~/Documents/workspace/personal/fighting-games/.claude/worktrees/beng-mealea-f2577c/`
and `G` = `apps/web/games/steel-and-dust-2`.

Units: **s** = sprite/sheet pixel, **w** = world pixel. `RENDER_SCALE = 2` (`G/src/config.js`), so
1 s = 0.5 w for a sheet of `density` 1 drawn at size 1. View 384 × 216 w, the road is row 184.

---

## 0. The ten facts that matter most

1. An enemy kind = one entry in `ENEMY_TYPES` (`G/src/data/enemies/types/*.js`, spread in
   `enemy-types.js`). Its `sprite` names a row in `ENEMY_SPRITES` (`enemy-sprites.js`) and a key in
   `ENEMY_ATLAS` (`atlas/index.js`); the two key sets must be equal (`test/unit/data/enemy-atlas.test.js`).
2. A **stand-in** is just a type that spreads an old type and keeps (or recolours) its sheet:
   `lurker: { ...FOOT_SOLDIERS.assassin, name: 'Lurker', sprite: 'lurker' }`. A recoloured copy is a
   palette shift of the indexed grid PNG **and** the packed PNG, plus an atlas alias
   `lurker: assassin` written by hand (`concepts/stages/banteay-srei-20/scripts/bs_raiders.py`,
   `concepts/stages/bokor/scripts/bk_boss_fog.py`). No repacking needed.
3. A boss is a type with `boss: true` + (optionally) a kit in `BOSS_KITS`
   (`boss-kits/index.js`). The kit brain is `G/src/sim/brains/enemy/boss-kit.js`; moves are data in
   `moves/*-moves.js`; every per-tick effect of a move is a **cue** in
   `G/src/sim/bosses/move-cues.js` (`[isNow(move,time), play(game,boss,move,time)]`).
4. The Storm Djinn **does not fly**: its body stays on the road (`y` = floor). It looks afloat
   because the art is a torso on a sand whirl. "Floater" is only a movement (drift to and fro), and
   its "vanish" is `slipAway` → `blinkTo` (instant teleport with a `tornado` burst at both ends,
   sfx `warp`). A real hovering head needs either art that floats inside its frame (recommended, see
   §5) or new code.
5. A boss **stun** is just a move: `quiet`, `damage 0`, `hitbox null`, a long `active`, `loopFrames`
   over a daze/hurt strip, `stars: { every, up, ahead }` (cue `circleStars`). It is started by
   `wallNext` (a sustain rush meeting the arena wall), by `then` (end of a move), or by code
   (`startMove(game, boss, 'sunBroken')`). `exposed: true` makes every blow land, for double damage,
   without knocking it out of the move.
6. Every move of a kit that has `frameAt` must name a strip **present in the stand-in sheet** with
   exactly `max(frameAt index)+1` frames (`test/unit/data/boss-kits.test.js`). A stand-in boss on the
   Djinn's sheet can only time moves on `idle 4, walk 8, attack 9, hurt 4, ko 9, slam 9, charge 8,
thunderFist 8, dustDevil 8, eyeOfStorm 12`. Moves without `frameAt` play `move.strip ?? id` or fall
   back to `attack`.
7. Tests force: every enemy type appears in some wave (`missions.test.js` "meet every enemy type");
   every boss type is exactly one mission's own boss (count of boss types == distinct mission
   bosses); the Bayon Guardian (hp 360) keeps the highest base hp; each ultimate has
   `bossUltimate`, `armor`, `startup >= 60`, a `BOSS_ULT_COLORS[kind]`, and `ultimate.below <
phaseTwo.below`; `ENEMY_MOVES` keys equal an exact ordered list in `test/unit/data/moves.test.js`.
8. Colours drawn on the canvas live only in `G/src/art/**` (lint `local/no-raw-hex`). Code-drawn
   light must stay on the screen-pixel grid (`snap`, `fillRows`, `fineLine`, `inLight`; never
   `arc`, gradients, `rotate`) or `boss-effects-off-grid.test.js` fails: it plays every move of
   every `BOSS_KITS` kind automatically (add `ap: <mission index>` to its `MISSION_OF` so her
   ultimate plays too).
9. Sounds: `game.io.sfx(key, big, { vol, x, dir, rate })`; an unknown key is **silent** (no error).
   New synth sounds go in a `LIVE_SOUNDS` file and in the exact key list of
   `test/unit/audio/live-sounds.test.js`.
10. Both siblings touch the same shared files (enemy-types, enemy-moves, enemy-sprites, atlas index,
    boss-kits index, boss-bodies, boss-colors, move-cues, boss-kit.js, enemy-animation.js,
    knock-out.js, loot-time.js, live-sounds + its test, the regression lists). Keep our additions
    to one-line spreads/entries and new files, so the merges stay trivial.

---

## 1. Enemy types (stats)

`G/src/data/enemies/enemy-types.js` only spreads groups:

```js
export const ENEMY_TYPES = {
  ...FOOT_SOLDIERS,
  ...RANGED,
  ...HEAVIES,
  ...BOSSES,
  ...BEAST_BOSSES,
  ...WARLORD_BOSSES,
  ...TEMPLE_BOSSES,
  ...JUNGLE_RAIDERS,
  ...LAKE_BOSSES,
  ...SKY_BOSSES,
  ...SUMMIT_BOSSES,
  ...HILL_BOSSES,
  ...ISLAND_BOSSES,
  ...CITADEL_BOSSES,
  ...CITADEL_RAIDERS,
};
```

Add one file `types/<name>.js` (e.g. `types/heap-raiders.js`, `types/ghost-bosses.js`) and one
spread line. Siblings added `FLOOD_BOSSES, RIVER_RAIDERS` (Phnom Da) and `TEMPLE_RAIDERS,
STONE_BOSSES` (Sambor Prei Kuk) at the end.

### Raider fields (`types/foot-soldiers.js`, `ranged.js`, `heavies.js`, `jungle-raiders.js`)

```js
knife: {
  name: 'Red Cutter',        // shown nowhere for raiders but tests/labels
  sprite: 'cutter',          // ENEMY_SPRITES / ENEMY_ATLAS key
  hp: 32, speed: 0.95,       // speed is walk vx per tick at factor 1
  range: 22,                 // melee: attacks when distance <= range + 4
  palette: 'cutter',         // only for the skeleton fallback before the sheet loads
  weapon: 'knife',           // 'none' | 'knife' | 'hammer' | 'shield': swing/hit sounds, fallback
  voicePitch: 1.07,          // rate of voiceHurt/voiceDie
  lunge: true, lungeMove: 'pounce',  // 4%/tick at 40..72 px (sibling adds lungeChance)
  attackMove: 'crosscut',    // default 'stab' (knife) or 'punch'
  guardPose: { frontArm: 1.2, frontForearm: 0.2, weaponAngle: 0.1 }, // skeleton fallback
},
```

Other raider flags in use: `material` ('metal' | 'stone' | 'sandstone' | 'shell' | 'sand' →
`G/src/sim/fx/material-bursts.js`, what flies off when hit), `blink` (assassin: within 40 px, 5%,
teleports 26 px behind the hero with a **sand** puff, `brains/enemy/blink.js`), `shield` (blocks
light hits from the front, `sim/combat/guard.js`), `armor` (shrugs blows < 13 dmg on the ground,
`sim/combat/hit-reaction.js absorbsHit`), `ranged` + `rangedMove` + `keepAway: [tooClose, tooFar]`
(`brains/enemy/slinger.js`), `scale` (**a raider's scale grows only its boxes, not its drawing**:
`spriteSize = def.boss ? fighter.scale : 1` in `render/fighters/enemy-sprites.js`), `hurtShape`
(`[behind feet, top, width, height]` in w at scale 1), `dropsIn` + `dropStrip` (vineman),
`thief` (macaque).

Brains: `G/src/sim/brains/enemy/think-enemy.js` → boss → `thinkBoss`; else blink, climb, then
`thinkMelee` (`melee.js`: token holder closes to `range-4`, others circle at `ai.spacing`) or
`thinkSlinger`.

### Our three raiders as stand-ins (plan: vaulter→assassin, sawyer→scrapper, thornman→shield)

```js
// G/src/data/enemies/types/heap-raiders.js (name it as you like)
import { FOOT_SOLDIERS } from './foot-soldiers.js';
import { HEAVIES } from './heavies.js';

// until their own frames are drawn each fights as the raider whose frames it wears
export const HEAP_RAIDERS = {
  vaulter: { ...FOOT_SOLDIERS.assassin, name: 'Pole Vaulter', sprite: 'vaulter' },
  sawyer: { ...FOOT_SOLDIERS.scrapper, name: 'Sawyer', sprite: 'sawyer' },
  thornman: { ...HEAVIES.shield, name: 'Thorn Bearer', sprite: 'thornman' },
};
```

- With `sprite: 'assassin'` etc. no art is needed at all (they look like the old raiders). With
  their own ids you need `ENEMY_SPRITES.vaulter = sheet('vaulter.png', <same strips as
assassin>)`, `ENEMY_ATLAS.vaulter = assassin` (alias), and both `assets/sprites/enemies/vaulter.png`
  and `assets/sprites/enemies/packed/vaulter.png` as palette-shifted copies (only the palette
  changes, so the atlas pieces stay valid; `enemy-atlas.test.js` compares grid vs packed pixel by
  pixel).
- The vaulter on `assassin` inherits `blink: true` (sand puff, `FX_COLORS.mirage` colours): consider
  `blink: false` and `attackMove: 'spear'` (34 px jab, `moves/melee-moves.js`) for "strikes from far
  with the pole". Better stand-in once Phnom Da merges: their `poler` (Pole Raider) already vaults:
  `lungeMove: 'poleVault'` with `leapAt: 12` (reuses the Gnoll's `leap` cue, which marks the landing
  spot), `airStrip: 'hop'`, sheet 176 × 128 s feet (80, 96). See §9.
- "Where the Thorn Bearer falls the hurdle stays as a low fence": needs a hook in
  `G/src/sim/combat/knock-out.js knockOutEnemy` that pushes a fence (`createFences([{x,y}])[0]`,
  `G/src/sim/hazards/fences.js`) into `game.fences`. The Sawyer cutting a span needs a new brain;
  the plan's stand-in is a plain `scrapper`.
- Every new kind must be in some wave's `kinds` (not only `reinforcements`), or
  `missions.test.js` "meet every enemy type somewhere on the way" fails.

---

## 2. Sheets and atlas (frames, counts, sizes, anchor)

`G/src/data/enemies/enemy-sprites.js`:

```js
const REGULAR   = { frameWidth: 128, frameHeight: 80,  feetX: 64,  feetY: 76 };
const BOSS      = { frameWidth: 192, frameHeight: 112, feetX: 96,  feetY: 108 };
const TALL_BOSS = { frameWidth: 192, frameHeight: 160, feetX: 96,  feetY: 156 };  // djinn
const WIDE_BOSS = { frameWidth: 256, frameHeight: 112, feetX: 128, feetY: 108 };
const BIG_BOSS  = { frameWidth: 256, frameHeight: 160, feetX: 128, feetY: 156 };  // = the Ap's 256×160
const HUGE_BOSS = { frameWidth: 384, frameHeight: 240, feetX: 192, feetY: 236, density: 1.5 };
const TIGER_BOSS= { frameWidth: 320, frameHeight: 192, feetX: 160, feetY: 186, density: 1.5 };
const TALL_RAIDER={ frameWidth: 128, frameHeight: 96,  feetX: 64,  feetY: 92 };
const LONG_BOSS = { frameWidth: 404, frameHeight: 168, feetX: 202, feetY: 162, density: 1.5 };

// "attack 9/4" = a strip of 9 frames whose frame 4 holds while the hitbox is out
function sheet(file, spec, size = REGULAR) { /* row = order in spec */ }
const bossStrips = (a, s) => `idle 4, walk 8, attack 9/${a}, hurt 4, ko 9, slam 9/${s}, charge 8`;

assassin: sheet('assassin.png', 'idle 4, walk 8, attack 9/5, hurt 4, ko 9'),
scavenger: sheet('scavenger.png', 'idle 4, walk 8, attack 9/4, hurt 4, ko 9'),
bulwark:  sheet('bulwark.png',  'idle 4, walk 8, attack 9/5, hurt 4, ko 9'),
djinn:    sheet('djinn.png', `${bossStrips(4, 5)}, thunderFist 8/3, dustDevil 8/4, eyeOfStorm 12/6`, TALL_BOSS),
djinnFog: sheet('djinn-fog.png', /* same strips */, TALL_BOSS),   // Bokor's greyed stand-in
khanAsh:  sheet('khan-ash.png', `${bossStrips(5, 4)}, warHorn 8/5, crescentDash 10/4, tempest 12/5`, BOSS),
lurker:   sheet('lurker.png', 'idle 4, walk 8, attack 9/5, hurt 4, ko 9'),  // recolour of assassin
```

- `feetX, feetY` is the anchor: the pixel of the frame that stands on `(fighter.x, fighter.y)`.
  Sheets face right; `facing -1` mirrors. `density` = sheet pixels per world pixel / 2 (1.5 = drawn
  half as fine again, for big bosses).
- Drawn size: `scale = size / (RENDER_SCALE * density)`; `size` is `fighter.scale` for a boss, 1 for
  a raider. So a REGULAR raider frame is 64 × 40 w; the hero is 60 s / 30 w tall.
- Strip conventions (`G/src/sim/enemy-animation.js`, `assets/sprites/enemies/README.md`):
  - `idle` 4 frames, loop, 9 ticks each; `walk` 8 loop, 6 ticks, played backwards when backing off;
  - `attack` 9: frame 0 stance, wind-up to the strike frame, hold while active, recover;
  - `hurt` 4 at 4 ticks; `ko` 9: 0 stands, 1-4 fly (picked by `vy`), 5-8 land and lie (get-up plays
    8→5);
  - hop/jump: walk frame 1 rising, 0 falling (sibling adds `airStrip`); dropping in: attack frame 1;
  - boss sheets add `slam 9`, `charge 8`, then one row per own move named as the move id or the
    move's `strip`.
- A move picks its strip: `move.strip ?? move.id`, else `'attack'`; a type may remap
  (`strips: { slam: 'spikeLine' }` in `ISLAND_BOSSES.yutthka`). With `frameAt` the strip plays on its
  own timeline (`timelineFrame`): `frameAt[i]` = tick frame i starts; `loopFrames: [first, last,
ticksEach]` loops while active; `frameOrder` reorders.
- Packing: grid sheets in `G/assets/sprites/enemies/<file>`, the game loads
  `G/assets/sprites/enemies/packed/<file>`. `python3 tools/pack_enemy_sheets.py` (repo root; needs
  node to read the table, runs prettier) rewrites **every** `atlas/<id>.js` and `atlas/index.js`
  from `ENEMY_SPRITES` — it would replace the hand-written aliases (`djinnFog: djinn`, `lurker:
assassin`) with separate files. Atlas format, per strip row, per frame:

```js
// written by tools/pack_enemy_sheets.py from djinn.png
export const PIECES = [ [ [145, 294, 64, 83, 60, 77], /* [sx, sy, w, h, leftInCell, topInCell] */ ... ], ... ];
```

- Sheets load per mission (`render/fighters/enemy-sheets.js keepMissionEnemies`): the mission's
  kinds (`data/missions/mission-enemies.js`: waves + reinforcements + a boss's `packKind`) and the
  next mission's. A kind spawned another way (ambush, ride fight, phase-two raiders) loads lazily on
  first draw (skeleton until then) and fails `boss-long-run.test.js` if it is not listed.
- Memory: all packed sheets ≈ 58.7 MB today against `MOST_MEGABYTES = 64` in
  `test/regression/bugs/enemy-sheet-memory.test.js` (Sambor's branch raises it to 72). A Djinn
  recolour adds 2.1 MB (`packed/djinn.png` 599 × 920, indexed); an own BIG_BOSS sheet ~2-4 MB. Per
  mission held (own + next) must stay < 24 MB (`enemy-sheets-per-mission.test.js`).

---

## 3. Moves

`G/src/data/enemies/enemy-moves.js` spreads move tables through `normalizeMoves` (sets `id`,
`cancelWindow`). Order matters: `test/unit/data/moves.test.js` "give enemies their own moves"
checks `Object.keys(ENEMY_MOVES)` against an exact list → append our ids at its end in spread
order. Siblings append `...RIVER_MOVES, ...YEAK_MOVES` and `...TEMPLE_MOVES` (before CROC) `,
...SINGHA_MOVES, ...PAIR_MOVES` — expect to rebuild that list at merge.

`G/src/data/moves/define-move.js`:

```js
defineMove({ frames: [startup, active, recovery], damage, ...spec });
// → { startup, active, recovery, hitstop: 5..11 by damage, hitstun: 12 + damage, ...spec }
```

Move fields the engine reads (grep the names to find their handlers):

| field                                                              | effect                                                                        | handled in                                                             |
| ------------------------------------------------------------------ | ----------------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| `hitbox: [ahead, top, w, h]` (w, top negative = up)                | swing box, scaled by `fighter.scale`; a boss's `def.reach[move.id]` overrides | `sim/combat/boxes.js`                                                  |
| `knockback: [x, y]`, `knockdown`, `launch`, `knockAway`            | reaction                                                                      | `sim/combat/hit-reaction.js`                                           |
| `forward`                                                          | lunge step at strike; with `sustain` a rush every active tick                 | `sim/fighters/attack-state.js`                                         |
| `sustain` + `wallNext: { move, onlyOnMiss, turn, soft }`           | rush; at the arena wall turns into `move`                                     | `attack-state.js sustainRush`, `sim/bosses/wall-hit.js`                |
| `then: 'moveId'`                                                   | starts that move on the last tick                                             | `sim/bosses/burrow.js surfacesNow` (generic)                           |
| `armor`                                                            | blows don't interrupt while winding up/active                                 | `hit-reaction.js absorbsHit`                                           |
| `exposed`                                                          | every blow lands ×2 and never knocks it out of the move                       | `sim/combat/apply-hit.js`, `hit-damage.js`                             |
| `quiet`                                                            | no `warn` sfx at start                                                        | `sim/fighters/actions.js startMove`                                    |
| `bossUltimate` (+`continues`)                                      | world dims, name called at tick 0                                             | `bosses/announce.js`, `render/fighters/boss-ultimate.js`               |
| `calloutUp`                                                        | height of the called-out name (default 56 up)                                 | `announce.js`                                                          |
| `lane` (number, `'reach'`, `'spikes'`, `'roots'`) + `laneBothWays` | red danger lane with arrows during wind-up                                    | `render/fighters/danger-zone.js`                                       |
| `glint: tick`                                                      | sword glint burst                                                             | `move-cues.js`                                                         |
| `stars: { every, up, ahead }`                                      | daze stars ring (bursts) while active                                         | `move-cues.js circleStars`                                             |
| `vanish: [from, to]` (also `underground`)                          | out of every reach (no hurt box, no shadow, not solid)                        | `boxes.js isOutOfReach`                                                |
| `leapAt: tick`                                                     | jumps onto the hero's spot, marks it                                          | `bosses/pack-hunt.js leap`                                             |
| `afterimages` + `ghost: 'fxColorName'`                             | tinted echoes while hitbox active                                             | `sim/fighters/motion-effects.js`                                       |
| `projectile: 'bolt'                                                | 'sand'...`                                                                    | fires an enemy shot at strike                                          | `attack-state.js` |
| `shockwave`, `quakes: [ticks]`                                     | ground shockwave / shake                                                      | `attack-state.js`, `move-cues.js`                                      |
| `rockfall: { count, every }`                                       | boulders drop on the hero / random spots after startup                        | `bosses/rockfall.js`                                                   |
| `blink` (+`vanish`)                                                | Pharaoh: steps out at the far end                                             | `bosses/mirage.js blinkEndToEnd`                                       |
| `mirages: { count, firing }`                                       | Pharaoh copies (**pharaoh-only**, see §6 risk)                                | `bosses/mirage.js`                                                     |
| `globs: { count, gap, puddle }`                                    | Cobra spit fan (mouth hard-coded for her)                                     | `hazards/venom-globs.js`                                               |
| `devils`, `thunderBolt`, `storm`                                   | Djinn's skills                                                                | `hazards/dust-devils.js`, `thunder-bolts.js`, `bosses/eye-of-storm.js` |

The Djinn's own table (`moves/djinn-moves.js`) as the model for a timed move:

```js
thunderFist: defineMove({
  name: 'Thunder Fist', frames: [36, 6, 34], damage: 0, hitbox: null,
  lane: 300, thunderBolt: true,
  frameAt: [0, 8, 18, 36, 42, 50, 60, 70],          // 8 entries = thunderFist 8 frames
}),
eyeOfStorm: defineMove({
  name: 'Eye of the Storm', frames: [80, 300, 70], damage: 0, hitbox: null,
  armor: true, bossUltimate: true,
  storm: { waves: STORM_WAVES, bigAt: 290 },
  loopFrames: [6, 8, 6],
  frameAt: [0, 8, 16, 26, 36, 46, 80, 86, 92, 380, 400, 420],   // 12 = eyeOfStorm 12
}),
// a Djinn-body stand-in move on a strip it does have (moves/khleng-moves.js):
kiteGale: defineMove({ name: 'Kite Gale', frames: [60, 6, 40], damage: 0, hitbox: null,
  strip: 'dustDevil', devils: 3, armor: true, bossUltimate: true,
  frameAt: [0, 10, 22, 36, 60, 66, 80, 92] }),
```

---

## 4. Boss kits (moves, phases, telegraphs)

### Shape (`G/src/data/enemies/boss-kits/*.js`)

```js
export const DJINN_KIT = {
  movement: 'floater',                                  // key of BOSS_MOVEMENT
  close: { range: 44, moves: ['swipe', 'slam'] },       // random pick when distance < range
  skills: [                                             // first that passes canUse && random < chance
    { move: 'thunderFist', range: [60, 320], chance: 0.04, cooldown: 200 },
    { move: 'dustDevil', range: [50, 400], chance: 0.025, cooldown: 600 },
    // optional flags: alone (no raiders standing), noMirages, airborne (hero in the air)
  ],
  ultimate: { move: 'eyeOfStorm', below: 0.4, every: 1500 },   // only on its own mission
  phaseTwo: {
    below: 0.5, pace: 1.25, cooldown: 0.7,              // walk pace ×, skill cooldowns ×
    swaps: { dustDevil: 'dustDevils' },                 // skill id → move played instead
    // chains: { crescentDash: 2 }  plays it N times in a row
    // opener: 'warDrum'            plays once on crossing below
  },
};
// boss-kits/index.js
export const BOSS_KITS = { ..., lamplighter: DJINN_KIT, pheh: PHEH_KIT };   // add  ap: AP_KIT
```

Brain order each think (`sim/brains/enemy/boss-kit.js thinkKitBoss`): opener → chain → (cooldown:
move only) → hero down: stand → ultimate (`isMissionBoss`, hp share ≤ below, every) → skills → close
move → `BOSS_MOVEMENT[kit.movement]`. `endMove` sets `ai.cooldown` 30-60 ticks × difficulty.
`bossTurned(boss)` = below `phaseTwo.below` (used by Bokor's lamps and Koh Rong's `turnRaiders`).
Sibling additions (uncommitted): `greeting: 'moveId'` (plays once when the fight starts, Phnom Da),
close moves also honour `phase.swaps` (Sambor).

### Movements (`sim/brains/enemy/boss-movement.js`)

`duelist, bulldozer, bull, lurker, slither, scuttle, packHunter, floater, juggernaut, illusionist,
colossus, glider, warden, stalker`. The floater:

```js
function floater(boss, { game, distance, pace }) {
  if (distance < 44 && slipAway(game, boss)) return; // 8% a tick, once per 240 ticks
  if (distance > 160) walk(boss, 1, pace);
  else if (distance < 80) walk(boss, -1, 0.9 * pace);
  else {
    ai.drift++;
    walk(boss, Math.floor(ai.drift / 50) % 2 ? -1 : 1, 0.6 * pace);
  }
}
// blink.js
export function slipAway(game, boss) {
  // "vanish": an instant teleport
  blinkTo(game, boss, { x: escapeX(game, boss), puff: whirl }); // hero.x ± 110 toward more room
  ai.slipReadyAt = game.tickCount + 240;
}
// whirl = addBurst({ sprite: 'tornado', ..., scale: bodySize(boss, 0.5) }) + sand dust; sfx 'warp'
```

### Telegraphs a player gets for free

- `startMove` plays sfx `warn` for every non-`quiet` boss move.
- `render/fighters/windup.js`: a red wash blinks over the sprite in the last 10 ticks of any wind-up
  (not for `underground`, `guard`, `collapseAt`); `enemy-markers.js` a "!" over `def.head`
  (`bodyPoint`) or the skeleton's head — **give a floating boss `head: { ahead, up }`** or the "!"
  sits at skeleton height.
- `render/fighters/danger-zone.js`: during a boss wind-up, a red bar on the floor: the `lane`
  (charge/rush/wave, `laneBothWays`), else the swing box's floor span (slam +40 px each side);
  skipped for `leapAt`/`skyDive` (those mark their landing with a `pounceMark`).
- Float text cues, e.g. Kulen roar's `'Jump!'` (`bosses/khla.js warnOfRoar`).

### Arena data (zone spec of the boss zone)

`boss: 'kind'`, `bossWaitsAt: x` (placed there, met as the zone is entered; reached by a ride the
boss is **placed while the ride runs**, `sim/stage/ride.js placeWaitingBoss`), `bossBounds: [from,
to]` (`sim/stage/boss-deck.js`), `turnRaiders: [[kind, x]]` (leap in at phase two), `platforms`
(lintels to escape onto, Banteay Srei court), `covers`. Mission: `boss`, `reinforcements`.
Bokor's roof lamps light as the hero comes and go out at phase two
(`render/scene/ambient/lamp-intro.js lampShare` uses `bossTurned`) — the model for "the court's
lamps go out".

### Boss of 18 Bokor and 20 Banteay Srei (stand-ins already shipped)

```js
// types/hill-bosses.js — Bokor's Lamplighter: Djinn body, kit and greyed sheet
lamplighter: { name: 'Me Chongkieng', sprite: 'djinnFog', ...BOSS_BODIES.djinn, material: 'sand',
  hp: 320, speed: 0.7, range: 38, palette: 'brute', weapon: 'none', voicePitch: 0.8, scale: 1.5,
  armor: true, boss: true, guardPose: GUARD },
// boss-kits/index.js:   lamplighter: DJINN_KIT,
// types/citadel-bosses.js — Banteay Srei's Ash King: Khan body + burnt recolour, own kit
pheh: { name: 'Sdach Pheh', sprite: 'khanAsh', ...BOSS_BODIES.khan, hp: 350, speed: 0.65,
  range: 40, palette: 'brute', weapon: 'knife', voicePitch: 0.7, scale: 1.8, armor: true, boss: true,
  guardPose: GUARD },
// boss-kits/pheh.js — new moves (moves/pheh-moves.js) played on Khan's strips:
//   warDrum strip 'warHorn', fireLine strip 'crescentDash', ashTempest strip 'tempest',
//   emberCleave strip 'slam', firePot (no strip → attack), burningLeap (leapAt, no strip)
```

---

## 5. The Ap: what exists vs what is new

Plan (`plan.md` "The boss: the Ap"): swoop, hair lash, wisps, lights out (kindle behind the hero),
stone fall, false lights (ultimate, < 40%), phase two at 50% (lamps out, mist, more lights-out,
swoops in twos), caught on thorns = 3 s stun, ending as a warm bead that goes through the gate.
Art (`prompts.md`): `bm-boss` 256 × 160 s frame, head 44 s tall, face centre at (128, 50), hair to
y 120; `bm-boss-parts` faces 44 × 48 s, locks 16 × 80 s, bead 8 s; `bm-fx-ap-glow` disc 96 s and
56 s, ribbons 24 × 120 s (3 sway frames hanging from one top point), stub 24 × 40 s;
`bm-fx-ap-moves` streak 160 × 60, arc 140 × 70, wisps 10-20, burst 48, rings 96/32, column
40 × 160 s. Reference pictures only; her animated frames come later.

### Stand-in mapping onto the Djinn's sheet (all strips exist, tests pass)

| Plan move                            | Engine pattern to reuse                                                                                                                            | Strip on `djinn`                                    | New code                                                                    |
| ------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------- | --------------------------------------------------------------------------- |
| Floating, vanish when crowded        | `movement: 'floater'` + `slipAway`                                                                                                                 | idle/walk                                           | none (puff is a sand `tornado`; recolour later)                             |
| Swoop (in twos at phase 2)           | sustain rush like `hornRush`/`jawsRush` (`lane: 384`, `forward`, `afterimages`, `ghost`) + `phaseTwo.chains: { apSwoop: 2 }`                       | `charge` 8 (no `frameAt`, it cycles)                | thorn catch cue (below)                                                     |
| Hair lash                            | close move with a wide level `hitbox` and `lane: 'reach'` (`laneBothWays`)                                                                         | `slam` 9/5 (or `attack` 9/4)                        | none; Phnom Da's `sheltered: true` (stone in the way blocks it) once merged |
| Wisps (3 in a fan, burst on landing) | Cobra `globs` fan (`spitVenom`)                                                                                                                    | `thunderFist` 8 + `frameAt`                         | `MOUTH` is hard-coded for the Cobra: pass a mouth or write `ap-wisps.js`    |
| Lights out → kindle behind the hero  | `vanish: [a, b]` + a cue at `b` that sets `x = hero.x + side*26` (as `tryBlink.landingX`) and `placeOnGround`; long `recovery` = the punish window | `dustDevil` 8 + `frameAt`                           | cue `kindleBehind`; renderer should hide/dim her while `isOutOfReach`       |
| Stone fall (3 stones, marked)        | `rockfall: { count: 3, every: N }` → `dropBoulder` (landing shadow)                                                                                | `eyeOfStorm` 12 or none                             | none for the stand-in                                                       |
| False lights (ult)                   | `bossUltimate`, `armor`, startup ≥ 60, decoys                                                                                                      | `eyeOfStorm` 12 + `loopFrames`                      | decoys: **not** `castMirages` (§6); new `ap-lights.js`                      |
| Caught on thorns (3 s)               | a daze move started by code                                                                                                                        | `hurt` 4, `loopFrames: [0, 1, 10]` like `sunBroken` | the trigger                                                                 |
| End: bead to the gate                | sibling `yields` (Phnom Da) / `fallText` (Sambor)                                                                                                  | —                                                   | knock-out/loot-time hook (§8)                                               |

Kit sketch (ids are suggestions; keep `ultimate.below < phaseTwo.below`):

```js
// G/src/data/enemies/boss-kits/ap.js
export const AP_KIT = {
  movement: 'floater',
  close: { range: 48, moves: ['swipe', 'hairLash'] },
  skills: [
    { move: 'apSwoop', range: [90, 400], chance: 0.04, cooldown: 260 },
    { move: 'apWisps', range: [70, 320], chance: 0.035, cooldown: 240 },
    { move: 'lightsOut', range: [0, 400], chance: 0.02, cooldown: 560 },
    { move: 'stoneFall', range: [60, 400], chance: 0.02, cooldown: 700 },
  ],
  ultimate: { move: 'falseLights', below: 0.4, every: 1500 },
  phaseTwo: { below: 0.5, pace: 1.25, cooldown: 0.6, chains: { apSwoop: 2 } },
};

// G/src/data/enemies/moves/ap-moves.js (stand-in strips of the Djinn)
apSwoop: defineMove({ name: 'Swoop', frames: [36, 110, 18], damage: 12, hitbox: [0, -44, 30, 26],
  knockback: [4, -3], knockdown: true, sustain: true, forward: 4.6, lane: 384, strip: 'charge',
  afterimages: true, ghost: 'apGhost', catchesOnThorns: true }),
apCaught: defineMove({ name: 'Caught', frames: [0, 180, 12], damage: 0, hitbox: null, quiet: true,
  exposed: true, strip: 'hurt', loopFrames: [0, 1, 10], stars: { every: 16, up: 50 },
  frameAt: [0, 4, 8, 12] }),
```

`ghost: 'apGhost'` needs `FX_COLORS.apGhost` (afterimage tint, `render/fighters/enemy-fighter.js`).
A move only started by code (`apCaught`, a kindle) is not walked by `boss-kits.test.js` (it walks
close/skills/swaps/ultimate/`wallNext` targets; Sambor's branch adds `opener` and `then`), so its
`frameAt`/strip is unchecked there: test it in the Ap's own kit test.

### Type sketch

```js
// G/src/data/enemies/types/ghost-bosses.js
import { BOSS_BODIES } from '../boss-bodies.js';
const GUARD = { frontArm: 1.35, frontForearm: -0.95, weaponAngle: -2.4 };
// until her own frames are drawn the Ap floats and vanishes in the Storm Djinn's body
export const GHOST_BOSSES = {
  ap: {
    name: 'The Ap',
    sprite: 'djinnAp' /* or 'djinnFog' */,
    ...BOSS_BODIES.djinn,
    hp: 330 /* < 360, the Bayon Guardian stays the toughest */,
    speed: 0.75,
    range: 38,
    palette: 'brute',
    weapon: 'none',
    voicePitch: 1.3,
    scale: 1.5,
    armor: true,
    boss: true,
    guardPose: GUARD,
  },
};
```

- Base hp grows +4% per mission index (`data/boss-toughness.js bossHpOn`; at index 23 ×1.92).
- `BOSS_ULT_COLORS.ap = { dim, title, ring }` in `G/src/art/boss-colors.js` (required: the
  ultimate's dim crashes without it, and the kit test checks it).
- Do **not** add `BOSS_BODIES.ap` until `ENEMY_SPRITES.ap` exists: `boss-boxes-fit-art.test.js`
  walks every `BOSS_BODIES` key as a sheet id and checks `reach.swipe/slam` against the strike
  frames and `hurtShape[1]` against the idle art top (`(feetY - topRow) / (2 * density)`).

### Her own sheet later: floating, hit boxes

- Draw her in `BIG_BOSS` frames (256 × 160, feet (128, 156)) with the face at (128, 50): the
  frame's empty lower part is the float. Feet stay on the road in the sim, exactly like the Djinn.
  At `scale` 1.5 the face is ~80 w over the road; hair tip (y 120) ~27 w up.
- Hero ground swings reach ~36-52 w up (`data/weapons/sword/*.js` hitboxes). A `hurtShape` of
  about `[behind, 64, width, 46]` (top 64 w, bottom 18 w at scale 1) leaves her hair in reach and
  her face reachable when she comes low. A per-move hurt box ("comes low to lash") needs a one-line
  engine change in `sim/combat/boxes.js hurtBox`, e.g. `fighter.move?.hurtShape ?? def.hurtShape`
  (with a test).
- `sim/fighters/separate.js` pushes heroes off a boss by `hurtShape` width (×0.75) regardless of
  height: a hero cannot stand under her unless that is skipped for her.
- A gentle bob is render-only: translate the draw (as `render/fighters/surfacing.js` does) by
  `Math.round(Math.sin(tick / 20) * 2)`; bob the glow and ribbon by the same amount. Never call
  `Math.random` while drawing (replays).

### Glow disc and ribbon drawn in code

Hook: `G/src/render/fighters/enemy-fighter.js drawSpriteEnemy` already calls
`drawGuardianBehind(painter, sheets, { fighter, at, floor, tickCount })` before the body and
`drawGuardianOver(painter, { fighter, tickCount })` after it. Add an `ap-light.js` beside it and two
calls (or extend those two functions), gated by a type flag (e.g. `def.lantern`):

```js
// G/src/render/fighters/ap-light.js (sketch)
import { AP_COLORS } from '../../art/ap-colors.js'; // new art file: no hex outside src/art
import { bodyPoint } from '../../sim/fighters/body-point.js';
import { isOutOfReach } from '../../sim/combat/boxes.js';
import { PIXEL, ellipseRows, fillRows, fineLine, inLight, snap } from '../fx/fine-pixels.js';

const FACE = { ahead: 0, up: 53 }; // her own units (w at scale 1), read from the art
const CHIN = { ahead: 2, up: 40 };

// the ribbon is a pure function of the clock and her motion: it trails away from where she goes
export function ribbonPoints(fighter, tick, { links = 10, step = 5 } = {}) {
  /* → [{x, y}] */
}

export function drawApBehind(painter, { fighter, tickCount }) {
  if (isOutOfReach(fighter) || fighter.move?.unlit) return;
  const { context } = painter;
  inLight(context, () => {
    for (const band of AP_COLORS.disc) {
      // [{ color, size, alpha }]
      context.globalAlpha = band.alpha;
      context.fillStyle = band.color;
      fillRows(context, {
        ...bodyPoint(fighter, FACE),
        rows: ellipseRows(band.size * fighter.scale, band.size * fighter.scale),
      });
    }
    const points = ribbonPoints(fighter, tickCount);
    points.slice(1).forEach((to, i) => fineLine(context, { from: points[i], to, width: 2 }));
  });
  context.globalAlpha = 1;
}
```

- Models to copy: `render/fx/light-star.js drawHalo` (stepped bands, gold — make a `bands` param
  or a jade copy), `render/fighters/reformed-glow.js` (rim copies of the sprite, stepped
  `RIM_LEVELS`, motes from `flicker(seed, beat)`), `render/fighters/reform-light.js` (columns,
  rays via `fineLine`).
- A verlet rope already exists (`G/src/sim/pose/scarf.js`, 7 links, anchored on the skeleton's
  neck): usable for a sim-side ribbon anchored at `bodyPoint(fighter, CHIN)`, but keep any array on
  a fighter ≤ 32 long (`boss-long-run.test.js FIGHTER_LIST_LIMIT`). The regression snapshot does
  not record extra fighter fields (`test/support/snapshot.js`), so fixtures don't change.
- Painted `bm-fx-ap-glow` pieces: as an `FX_SPRITES` strip (`G/src/data/fx-sprites.js`, PNG in
  `G/assets/sprites/fx/<name>.png`, one row) they load at boot for every mission
  (`render/fx/fx-sheets.js loadFxSheets`); drawn additively with
  `inLight(context, () => drawFxFrame(...))` (black adds nothing). Backdrop `fx` pieces load per
  theme but `drawSpriteEnemy` gets no backdrop today.
- The boss zone's `enemyTint` (multiply) also tints bosses (`render/fighters/zone-tint.js`; only
  `raiderTint` spares them): do not tint a light.

### Stun on thorns (stand-in: "she is stunned when a swoop ends at a fence")

- Fences: `G/src/sim/hazards/fences.js` (from zone specs' `fences`, `data/missions/hazards-layout.js`),
  `FENCE = { halfWidth: 8, reach: 24, hits: 3, cooldown: 10, shake: 8 }` (`data/lake-hazards.js`).
  `updateFences` holds **every** fighter (bosses too, except state `ult`) on its side until
  broken; `strikeFence(game, fence)` counts a blow; `fencesIn(game, area)`; hero blows strike them in
  `hazards/lake-strikes.js`; drawn by `render/scene/lake-props.js drawFences` from the mission's
  `lakeProps` set (the thorn art goes there).
- So a swoop is stopped at a thicket by `holdBack` anyway; `sustainRush` only notices the arena
  wall. Add a cue (own file, spread once into `CUES`):

```js
// G/src/sim/bosses/ap-cues.js (sketch)
const swooping = (move, time) =>
  Boolean(move.catchesOnThorns) && time >= move.startup && time < activeEnd(move);
function catchOnThorns(game, boss) {
  const ahead = {
    x: boss.x + boss.facing * 12 * boss.scale - 6,
    y: boss.y - 40,
    width: 12,
    height: 40,
  };
  const [fence] = fencesIn(game, ahead);
  if (!fence) return;
  strikeFence(game, fence); // each catch counts as a blow: three and it's gone
  game.io.sfx('thorns', false, { x: fence.x });
  startMove(game, boss, 'apCaught'); // quiet, exposed, stars, 180 ticks
}
export const AP_CUES = [[swooping, catchOnThorns] /* kindleBehind, wisps, lights */];
// move-cues.js:  ...BAYON_CUES, ...KULEN_CUES, ...AP_CUES,   (siblings add YEAK_/SAMBOR_ here)
```

- Other stun precedents: `wallNext: { move: 'dazed', onlyOnMiss: true, soft: true }` (Ironhorn,
  Croc King), `then: 'nagaSpent'` / `then: 'overheated'` (`exposed`, double damage),
  `startMove(game, boss, 'sunBroken')` from `bosses/sun-curse.js`, Sambor's `crushed` →
  `bosses/pinned.js pinUnder` (type field naming the stun move). A **hero** stun is different:
  `bosses/khla.js stun` sets `hero.state = 'hurt'`, `stateTime = ticks` + a `stars` burst.

---

## 6. Hazards: sim and sprites

A boss hazard is an entry in `game.projectiles`:

```js
game.projectiles.push({
  kind: 'stormStrike',
  x,
  y,
  direction: 1,
  speed: 0,
  side: boss.side,
  time: 0,
  damage,
  hitTargets: new Set(),
  ...ownFields,
});
```

Registering a new kind (all four, or it crashes or never hits):

1. rules: `SHOT_RULES[kind] = { range /* lifetime in ticks */, area: (shot) => box, hit: { knockback,
knockdown, hitstop, hitstun, ... }, enemyWeapon: 'none', armed?: (shot) => bool, breaksOnHit?,
rehitEvery?, groundOnly? }` — put them in an `X_RULES` file spread into
   `G/src/sim/hazards/shot-rules.js` (like `STORM_RULES` in `storm-rules.js`);
2. flight: `FLIGHT[kind] = (game, shot) => {}` in `G/src/sim/hazards/flights.js` (own floor; set
   `shot.dead`);
3. drawer: `BOSS_HAZARD_DRAWERS[kind] = (painter, shot, fxSheets) => {}` in
   `G/src/render/fx/boss-hazards.js`; flat things in `ON_GROUND`, spot marks in `GROUND_MARK`,
   light over fighters in `LIGHT_OVER` (`G/src/render/fx/hazards.js`);
4. strip: `FX_SPRITES[name] = { frameWidth, frameHeight, frames, ticks, anchorX, anchorY }` (anchor
   = the pixel on the effect's point, bottom-centre for ground things), PNG
   `G/assets/sprites/fx/<name>.png`, drawn by

```js
drawFxFrame(painter, sheets, { name, frame: fxFrameAt(name, time), x, y, scale = 1, facing = 1, tint });
```

One-shot effects that strike nothing: `addBurst(game, { sprite, x, y, scale, direction, behind,
follow })` (`G/src/sim/summons/bursts.js`), e.g. `stars`, `glint`, `tornado`, `howl`, `impact`.
Spot marks: `markPounce(game, { x, y, side, life })` (shadow growing on the spot),
`drawStrikeMark` (blinking red bar, `render/fx/storm-hazards.js`). Code-drawn hazard looks:
`render/fx/face-beam.js`, `beam-flares.js`, `pillar-burst.js`, `rune-ring.js`, `root-crack.js`.

Body points: effects leave from `bodyPoint(boss, { ahead, up })` (own units, grow with scale,
`sim/fighters/body-point.js`) and size with `bodySize(boss, size)`. Several spawners hard-code
another boss's point (`venom-globs.js MOUTH`, `thunder-bolts.js FIST`, `boulders.js RELEASE`); the
Kulen raider shows the fix — pass it in: `lobBoulder(game, fighter, ROCK)`.

**Risk:** `castMirages`/`drawMirages` draw strips `'mirage'` and `'scarabCarpet'`
(`render/fighters/mirages.js mirageFrame`) — on any sheet without them a popped or casting copy
crashes `drawEnemyFrame` (`sprite.strips[name].row` of undefined). Build the false lights as their
own objects.

Lists stay bounded in a 2400-tick fight (`boss-long-run.test.js`): projectiles ≤ 40, summons ≤ 80,
particles ≤ 500, effects ≤ 80, floaters ≤ 60.

---

## 7. Sounds (`G/src/audio`)

- Call: `game.io.sfx(key, big, { vol, x, dir, rate })`; `big` picks `<key>Big` when the bank has it.
  `audio/play-sound.js`: bank sound (pre-synthesised takes) or live sound; otherwise nothing.
- Bank keys (`audio/bank/definitions.js`): `swingFists… swingAxeBig, blunt, blade, pierce, heavy,
armor, jump, land, dash, dashAir, warp, release, break, shatter, ko, boom, voiceHurt, voiceDie,
voiceHero, voiceBoss, voiceBossKo, ult, ultHit, step, coin, clink, gem, …`.
- Live keys (`audio/live/live-sounds.js` spreads `MENU_, EVENT_, HANDOFF_, SUMMARY_, SIGNATURE_,
BOSS_, ELEMENT_, HEAVY_, TEMPLE_, WARDEN_, BAYON_, MOAT_, AMBUSH_, HAZARD_, TRAP_SOUNDS`).
  Useful as they are: `warn, bossUltimate, hypnosis` (glassy tones), `mirage, curse, sunBreak,
reform, rainbow, thorns, roar, gust, zap, thunder, splash, crumble, creak, timber`.
- A new live sound is `(live, start) => { … }` built from `audio/live/layers.js` (`thump`, `hiss`,
  `blip`, `click`), e.g. `bossUltimate` in `audio/live/boss-sounds.js`:

```js
function bossUltimate(live, start) {
  thump(live, { start, from: 80, to: 45, duration: 0.5, volume: 0.36 });
  const wind = { type: 'bandpass', from: 300, to: 2400, resonance: 3 };
  hiss(live, { start, ...wind, attack: 0.5, duration: 1.1, volume: 0.09 });
}
```

Put ours in a new `audio/live/<beng-mealea>-sounds.js`, spread it once into `LIVE_SOUNDS`, and add
each key to the sorted list in `test/unit/audio/live-sounds.test.js` (Sambor adds `towerGroan,
  towerFall` there). Each live sound must start at `start` and reach the effects bus (same test).

- What a boss plays without new code: `warn` at each move start (unless `quiet`), `boom` + shake at
  the name card, `bossUltimate` at the ultimate call, swing sounds by `weapon` (`'none'` →
  `swingFists`, `sim/combat/sounds.js`), its hit sounds by weapon (hammer→`heavy`, knife→`blade`,
  else `blunt`), `voiceBoss` / `voiceBossKo` at `rate = voicePitch` (`shout`), `ko` + haptic
  `bossKnockOut` at the end. `voiceBoss` is a male growl (`audio/bank/shouts-boss.js`); a high
  `voicePitch` only speeds it up — the Ap may want to stay silent (a type flag checked in
  `sim/combat/sounds.js shout`) or a new shout set.
- Music: one `'boss'` song for every boss (`audio/music/song-for.js`). Announcer mp3s are per
  mission (`assets/audio/announcer/mission-NN-start|complete.mp3`), not per boss.

---

## 8. Intro, name card, end

- Name card: `G/src/sim/stage/spawn-enemy.js meetBoss → announceBoss`:

```js
showBanner(game, { text: boss.def.name, color: COLORS.red, time: 140, sub: bossTitle(game, boss) });
// sub: 'Final boss' (own boss of the last mission) | 'Boss' | 'Mid-boss'; then sfx 'boom', shake(3, 20)
```

Also `growBossHp` (`bossHpOn`) and `game.boss = enemy`. The HUD bar shows `def.name` and hp
(`render/hud/alerts.js drawBossBar`, hidden while `entering`). Names go through a 3 × 5 Latin
pixel font, upper-cased (`render/text/glyphs.js`, `draw-text.js`): no Khmer, so "The Ap" (shown as
THE AP), as `Sdach Pheh` and `Me Chongkieng` are romanised.

- Entrances: walk in from the side (`entering`), wait on the spot (`bossWaitsAt`), rise from water
  (`surfaces: true`, `sim/stage/surfacing.js`, drawn by `render/fighters/surfacing.js`). Nothing
  descends from above yet; Phnom Da's `greeting` kit move is the cleanest place for a descent
  (play a move whose cue lowers a draw offset). Over a ride, `placeWaitingBoss` puts her in the court
  while the hoist is still rising — the plan's "three quiet seconds, lamps out, then she comes"
  needs her placed late or hidden (`vanish` on the greeting).
- The ultimate's call-out: `announceBossUltimate` — ring at `CHEST {ahead 6, up 26}`, name at
  `up: move.calloutUp ?? 56`; for a head ~53 w up at scale 1 use `calloutUp` ≈ 80.
- End: `knock-out.js knockOutEnemy` (5000 points, ring, sparks, shout 'die', `bossDown`) →
  `loot-time.js startLootTime` → banner `` `${boss.def.name} down` `` + "Grab the loot", all raiders
  fall. Siblings: Phnom Da `def.yields = { banner }` (no burst, a bow and a walk to his pedestal,
  `sim/bosses/yield.js`), Sambor `def.fallText`. "Her light shrinks to a bead and drifts to the
  gate" is that kind of hook plus a code-drawn bead.

---

## 9. What the siblings did (read only, uncommitted)

Phnom Da (`worktrees/vigilant-bardeen-a18cf5`):

- `types/river-raiders.js`: `diver` (Reed Diver: `fishSpear`, lunge `spearRush`, `dives`),
  `poler` (Pole Raider: `poleJab`, lunge `poleVault` `leapAt: 12`, `lungeChance: 0.03`), `oarsman`
  (`shield`, `oarSweep`, lunge `oarChop`, `scale 1.12`); all `airStrip: 'hop'`.
  Sheets: `diver: 'idle 4, walk 8, attack 9/4, hurt 4, ko 9, hop 2'` in `REACHING_RAIDER` 160 × 96
  feet (72, 92); `poler: …, hop 2, vault 10/7` in `VAULTING_RAIDER` 176 × 128 feet (80, 96) ("the
  pole hangs down under his feet"); `oarsman: …, hop 2, chop 9/5` 160 × 96 feet (68, 92).
- `types/flood-bosses.js yeak`: own sheet (`wading-sheet.js`, 264 × 184 feet (124, 124), `pace`),
  `BOSS_BODIES.yeak` (`halfWidth`, `head`, `hurtShape`, `reach`), kit `boss-kits/yeak.js` with
  `greeting: 'guardianRoar'`, `phaseTwo.opener: 'highWater'`; type flags `wades`, `turns`,
  `surfaces: { ticks, depth, line }`, `yields: { banner }`, `fxStyle: 'flood'`; cues
  `sim/bosses/yeak-cues.js` spread as `...YEAK_CUES`; `sheltered: true` moves stopped by a stone
  (`sim/combat/shelter.js`, checked in `resolve-hits.js`); render tweaks in `enemy-fighter.js`
  (thinner flash/telegraph over a giant). Regression lists extended: `boss-art-pixel-art`
  (`yeak: [8 fx strips]`), `boss-effects-off-grid` (`yeak: 20`), `boss-frames-cut-off` (`'yeak'`);
  `pheh-kit.test.js` no longer asserts Banteay Srei is last.

Sambor Prei Kuk (`worktrees/dreamy-khayyam-9f7b41`):

- `types/temple-raiders.js`: `hodman` (`...JUNGLE_RAIDERS.roller`, `rangedMove: 'brickThrow'`,
  `throwsDown`), `shorer` (`...HEAVIES.juggernaut`, `beamSwing`, lunge `ram`, `loiters`,
  `lungeRange`), `hauler` (`...JUNGLE_RAIDERS.vineman`, `hookRake`, lunge `ropeHook`, `tugMove`,
  a `hook` table of fist points per frame). Sheets `TALL_RAIDER`, `TIMBER_RAIDER` 160 × 104 feet
  (80, 100), `HOOK_RAIDER` 128 × 112 feet (64, 108). The pattern for a new raider built on an old
  one: spread the old type, override name/sprite/moves.
- `types/stone-bosses.js`: two lions with one health (`singha` + `singhaMoss`, `twin`,
  `fightsAlone`, `rests`, `fallText`, `crushed: 'lionStunned'`, `head`, `mouth`, `ringLook`),
  sheets `LION_BOSS` 256 × 160 feet (128, 154) `density 1.5`, strips `'idle 4, walk 8, attack 8/3,
hurt 4, ko 9, slam 8/5, pounce 12, roar 9, stone 7, dazed 4, dive 6'`; kits
  `boss-kits/singha.js` (two kits), cues `...SAMBOR_CUES`; `pair-*.js` director; boss-kits test walks
  `opener` and `then`; enemy-sheet-memory limit raised to 72.
- Preah Khan (`worktrees/preah-khan-kampong-svay-ac5eb2`) has no code changes yet.

---

## 10. Tests that check enemies and bosses (update or extend)

| Test (under `G/test/`)                                                           | What it demands of a new enemy/boss                                                                                                                                                                                                                                                            |
| -------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `unit/data/enemy-atlas.test.js`                                                  | `ENEMY_ATLAS` keys == `ENEMY_SPRITES` keys; packed sheet == grid sheet per frame                                                                                                                                                                                                               |
| `unit/data/enemy-sprites.test.js`                                                | strips fit inside the PNG; strike frame inside the strip                                                                                                                                                                                                                                       |
| `unit/data/boss-kits.test.js`                                                    | kit kinds are bosses; movement exists; moves exist; `frameAt` matches strip frame count, starts at 0, sorted, inside the move; `loopFrames` inside the strip; `wallNext` only on `sustain`; ultimate: `bossUltimate`, `armor`, startup ≥ 60, `BOSS_ULT_COLORS[kind]`, `below < phaseTwo.below` |
| `unit/data/moves.test.js`                                                        | exact ordered list of `ENEMY_MOVES` keys; every `attackMove/lungeMove/rangedMove` exists                                                                                                                                                                                                       |
| `unit/data/missions.test.js`                                                     | every type in some wave; boss types == distinct mission bosses; `MISSIONS.at(-k).boss` list; mission count (20 today)                                                                                                                                                                          |
| `unit/data/mission-enemies.test.js`                                              | every kind of a mission has a sheet; the boss's sheet is listed                                                                                                                                                                                                                                |
| `unit/sim/<boss>-kit.test.js` (e.g. `djinn-kit`, `pheh-kit`)                     | per-boss brain choices with `Math.random = () => 0`; use `MISSIONS.findIndex(m => m.theme === …)`, not a fixed index                                                                                                                                                                           |
| `integration/sim/<boss>.test.js` (e.g. `djinn.test.js`)                          | moves in a real fight: jump/dodge outcomes, hazards hit or miss                                                                                                                                                                                                                                |
| `integration/sim/enemies.test.js`                                                | every type starts some move within 1500 ticks at 60 px                                                                                                                                                                                                                                         |
| `integration/sim/boss-long-run.test.js`                                          | every mission boss, 2400 ticks, all lists bounded, no unlisted kinds, clean restart                                                                                                                                                                                                            |
| `integration/sim/boss-bodies.test.js`                                            | body separation and swing/hurt boxes in a fight                                                                                                                                                                                                                                                |
| `regression/bugs/boss-boxes-fit-art.test.js`                                     | every `BOSS_BODIES` key: reach fits strike frames, hurt top fits idle art                                                                                                                                                                                                                      |
| `regression/bugs/boss-frames-cut-off.test.js`                                    | listed sheets (`CHECKED`): ≤ 3 px on any frame edge — add the Ap's own sheet                                                                                                                                                                                                                   |
| `regression/bugs/boss-art-pixel-art.test.js`                                     | listed sheets ≤ 100 colours, mean speckle ≤ 0.3, **no semi-transparent pixel** (`soft === 0`); listed effect strips ≤ 32 colours, ≤ 0.5, also no soft alpha (a glow must be hard-alpha or opaque-on-black drawn additively) — add `ap: [her fx strips]`                                        |
| `regression/bugs/boss-effects-off-grid.test.js`                                  | every `BOSS_KITS` kind: each kit move played 260 ticks with the boss, its hazards, bursts and code-drawn light drawn every tick; no draw off the pixel grid, > 1000 draws. `MISSION_OF[kind]` sets its mission (unlisted = mission 0, so no ultimate) — add `ap: <index>`                      |
| `regression/bugs/enemy-sheet-memory.test.js`, `enemy-sheets-per-mission.test.js` | < 64 MB all sheets, < 24 MB held per mission                                                                                                                                                                                                                                                   |
| `regression/recorded-scenarios.test.js` + `support/late-scenarios.js`            | add `bengMealea` and `ap` scenarios (shape of `support/banteay-srei-scenario.js`), record with `npm run test:regression -- -u`, review the diff                                                                                                                                                |
| `unit/audio/live-sounds.test.js`                                                 | exact key list; every live sound schedules nodes on the effects bus                                                                                                                                                                                                                            |
| `unit/render/ambient/lamp-intro.test.js`                                         | model for lamps tied to `bossTurned`                                                                                                                                                                                                                                                           |

Scenario shape:

```js
export const AP_SCENARIO = {
  mission: BENG_MEALEA,
  boss: 'ap',
  seed: 2424,
  ticks: 4800,
  sampleEvery: 30,
  renderEvery: 120,
  spawnBossAt: 30,
  scheduled: { 600: ['fill'], 1200: ['w2'], 2400: ['w3'], 3600: ['fill'] },
};
```

---

## 11. Risks and gotchas

- **Mission index**: in this worktree Beng Mealea lands at index 20 (after Banteay Srei); with the
  three siblings merged it is index 23 (slot 24). Never hard-code it in tests. `isFinalBoss` makes
  the sub-title "Final boss" while it is the last mission. `pheh-kit.test.js` asserts Banteay Srei
  is last (the Phnom Da branch relaxes it); `missions.test.js` asserts 20 missions and the
  `MISSIONS.at(-k)` order.
- **Strip names**: a timed stand-in move must use a strip the stand-in sheet has, with the same
  frame count; when her own sheet arrives, move ids/strips can change but the `moves.test.js` order
  list and `boss-kits.test.js` will check them again.
- **Mirages** crash on non-Pharaoh sheets once popped (§6).
- **Hard-coded body points** in reused spawners put effects in the wrong place on another body.
- **Fences hold bosses**: a thorn thicket in the court also blocks her floating walk; teleports
  past it (`slipAway`) are fine (> 24 px takes the new side).
- **Zone `enemyTint`** multiplies over bosses too.
- **No real hover in the engine**: physics (`sim/fighters/physics.js`) drops anything with `y` over
  the floor; the Kulen Tiger stays up only because a cue rewrites `y` every tick of its move
  (`bosses/khla.js holdOnLedge`). Keep her feet on the road and float her in the art and draw offset.
- **Memory**: the sheet budget is nearly spent (58.7 / 64 MB); raising the test limit again is a
  decision for the user.
- **Shared-file merges**: append-only, one line per group, own files for cues/sounds/colours
  (`art/ap-colors.js` rather than editing `fx-colors.js`, which both siblings edit).
- **Lint**: 150 lines a file (blank lines and comments not counted), 40 a function, complexity 10,
  depth 3, 4 params; `move-cues.js` has 140 counted lines and both siblings add 2, so add one import
  and one spread line only.
