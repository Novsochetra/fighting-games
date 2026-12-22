# Engine notes: enemies and the boss pair

Read from the code at 745beed1 (2026-12-21). Paths are under `apps/web/games/steel-and-dust-2/` (then `steel-and-dust/`)
unless they start with `docs/`, `tools/` or `concepts/`. **Today** = works with data only.
**Change** = engine work, with the smallest version. Snippets marked _proposed_ do not exist yet and
have not been run.

## 0. Verdicts

- Three raiders: today with stand-ins (types + moves + recoloured sheets). Their own ideas (brick volley, hanging about under props, a raider's hook) need four small changes (section 3).
- Two lions, one bar: **impossible today**, about 250 new lines plus one- to four-line hooks in about 12 files (section 5). The hard parts are not the bar but: the last blow landing on the "wrong" lion,
  the no-knock-out ending, and damage counted twice.
- Lion frames: **cut the painted lions into parts and render puppet frames by script**, with the painted `roar-b` and `pounce` as key poses. A tried repaint of the tiger still reads as a grey
  tiger: striped, long, thin-legged, no mane (section 6).
- `sp-boss-stone` cannot be used beside the lions: it is painted at half their resolution.

## 1. How an enemy is made

| Piece              | File                                                                                       | Gotcha                                                                                                                                                                       |
| ------------------ | ------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| type (stats)       | `src/data/enemies/types/<group>.js`, spread in `enemy-types.js`                            | key = kind                                                                                                                                                                   |
| sheet table        | `src/data/enemies/enemy-sprites.js` `sheet(file, spec, size)`                              | 133 of 150 code lines used                                                                                                                                                   |
| grid PNG           | `assets/sprites/enemies/<file>.png`                                                        | row per strip, cell per frame                                                                                                                                                |
| packed PNG + atlas | `python3 tools/pack_enemy_sheets.py` writes `packed/` and `src/data/enemies/atlas/<id>.js` | rerun after any sheet change or `enemy-atlas.test.js` fails; needs PIL (use `~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3`; system python has none) and npx prettier |
| moves              | `src/data/enemies/moves/<x>-moves.js`, spread in `enemy-moves.js`                          | ids starting with a capital `A` are treated as aerial                                                                                                                        |
| kit (boss)         | `src/data/enemies/boss-kits/<x>.js` + `index.js`, keyed by **kind**                        |                                                                                                                                                                              |
| ultimate colours   | `src/art/boss-colors.js` `BOSS_ULT_COLORS[kind]` `{dim,title,ring}`                        | also read by `roar.warnAt`: a kind missing here **crashes** there                                                                                                            |
| body               | `src/data/enemies/boss-bodies.js`                                                          | own units                                                                                                                                                                    |

Loading is automatic: `missionEnemyKinds` (`src/data/missions/mission-enemies.js`) = wave kinds +
`reinforcements` + `packKind` of kit moves. A kind reached any other way (a twin, `turnRaiders`) is
not listed; `boss-long-run.test.js` fails on an unlisted kind that walks on.

### Type fields

`name, sprite, hp, speed` (px/tick, 0.45-1.5), `range` (px), `palette, weapon, guardPose` (fallback
skeleton, but `weapon` also picks swing sounds; `'none' | 'knife' | 'hammer' | 'shield'`),
`voicePitch, material` (`metal stone sandstone shell sand`: what flies off when struck),
`scale` (raiders: hit boxes only, **never the drawing**; bosses: both), `armor` (absorbs non-launching
hits under 13), `shield, attackMove, lunge + lungeMove, ranged + rangedMove + keepAway:[near,far],
blink, dropsIn + dropStrip, thief, surfaces, hurtShape:[behind,top,width,height]`,
boss only: `boss:true, halfWidth, head:{ahead,up}, reach:{swipe,slam,charge}, strips:{moveId:strip},
fxStyle:'sea', rootGlow:'amber'`.

### Sheets and pixel density

`RENDER_SCALE` 2; view 384 x 216 world px; hero 32 world px tall (about 64 screen px).
Sheet px per own unit = `2 * density`; screen px per sheet px = `scale / density`. **1:1 when
`scale === density`** (tiger 1.5/1.5). Own unit (body-point, hitbox, hurtShape) x `scale` = world px.

| Cell        | w x h     | feet    | density | used by                        |
| ----------- | --------- | ------- | ------- | ------------------------------ |
| REGULAR     | 128 x 80  | 64,76   | 1       | raiders (bodies 62-64 px tall) |
| TALL_RAIDER | 128 x 96  | 64,92   | 1       | roller                         |
| BIG_BOSS    | 256 x 160 | 128,156 | 1       | ox, queen, furnace             |
| TIGER_BOSS  | 320 x 192 | 160,186 | 1.5     | khla                           |

The plan's "64 x 64" is the raider's body, not the cell. Raiders' lowest painted row = `feetY`;
bosses' = `feetY + 2`, also on airborne frames (`kulen-art.test.js` is the pattern).

Strips: every sheet needs `idle 4, walk 8, attack N/strike, hurt 4, ko 9`. `ko`: 0 stands, 1-4 fly
back (also every juggle), 5-8 land and lie (also down and get-up, played back). A missing strip falls
back to `attack` silently.

### Art limits held by tests

- Boss sheet: at most 100 colours, no half-clear pixels, average "lone pixel" share at most 0.30 (`boss-art-pixel-art.test.js`, add the kind to `BOSS_EFFECTS`). Measured on the lion paintings at
  native size: 32 colours gives 0.22 / 0.20 / 0.28 / 0.19 (roar, roar-b, watch, pounce); at 48 the
  Watcher is already 0.34. **Quantise to 32, no dither.**
- An effect strip: at most 32 colours, no soft alpha, lone share at most 0.5.
- No frame touches its cell edge with more than 3 px (`boss-frames-cut-off.test.js`, a list).
- **All packed sheets together under 64 MB unpacked: today 58.7** (`enemy-sheet-memory.test.js`). Tiger 6.4 MB, ox 2.8, khan 2.1, an average raider 0.4-0.55. So never copy the tiger's sheet twice
  as a recolour (+12.9). Two lion sheets (about 2.5 each) + three raiders (about 1.5) reach about
  65: raise `MOST_MEGABYTES` to 72 with a reason. It counts every road's sheets; a run holds two
  roads' at most.

### Moves

`defineMove({name, frames:[startup, active, recovery], damage, hitbox:[ahead,top,w,h] | null,
knockback:[x,y], ...})`. Useful fields: `knockdown, launch, sustain + forward` (a rush), `armor, quiet`
(no warn sound), `strip, frameAt` (tick each frame starts), `frameOrder, loopFrames:[first,last,ticks]`,
`lane` (red lane on the ground, px or `'roots'`), `laneBothWays, wallNext, leapAt, landing, vanish:[from,to]`
(no hurt box, no shove, no shadow; the frame is still drawn), `then` (move it turns into on its last
tick), `continues` (no second call-out), `exposed` (double damage, never flinches), `stars, quakes:[ticks],
roar, roots, bossUltimate`.

- `kit` moves with `frameAt`: the strip's frame count must equal the highest frame used + 1 (`boss-kits.test.js`). A move that uses only part of a strip needs its own row (why the tiger has
  `dive` beside `pounce`). `then` moves are not checked by that test; add yours.
- Startup draws: "!" for the first 12 ticks, a blinking red wash in the last 10, and a red ground zone if there is a hitbox (not with `leapAt`/`skyDive`) or lane. For a move that is no blow, use
  `frames:[1, n, m]` and `quiet: true`.
- `then` turns the boss to face the hero before the next move starts (`surface` in `burrow.js`).

## 2. How missions 17-20 made theirs (no new frames at all)

| Mission         | Boss kind     | Body                                                         | Kit                                                    |
| --------------- | ------------- | ------------------------------------------------------------ | ------------------------------------------------------ |
| 16 Preah Vihear | `khleng`      | djinn                                                        | djinn's floater, own `kiteGale` (`khleng-moves.js`)    |
| 17 Koh Ker      | `thmor`       | colossus                                                     | `COLOSSUS_KIT` as is                                   |
| 18 Bokor        | `lamplighter` | `djinnFog` (greyed sheet)                                    | `DJINN_KIT` as is                                      |
| 19 Koh Rong     | `yutthka`     | colossus sheet, `fxStyle:'sea'`, `strips:{slam:'spikeLine'}` | colossus minus boulderLob, no ultimate                 |
| 20 Banteay Srei | `pheh`        | `khanAsh` (recoloured)                                       | own kit and 7 moves on khan's strips (`pheh-moves.js`) |

Raiders of 20 (`types/citadel-raiders.js`) are one-line spreads:
`lurker: { ...FOOT_SOLDIERS.assassin, name: 'Lurker', sprite: 'lurker' }`. The recolour scripts
`concepts/stages/banteay-srei-20/scripts/bs_raiders.py` and `bs_boss.py` change **only the PNG palette**
of both the grid and the packed sheet, so frames and atlas stay valid; `bk_boss_fog.py` does the same
with a grey share. Copy steps: write `sp_raiders.py` (map of `source: (name, colour function)`), run it,
add the `sheet()` lines with the _same strips_, run `pack_enemy_sheets.py` (writes the new atlas files
and `atlas/index.js`), eslint.

Boss zone data (`20-banteay-srei-court.js`, `19-koh-rong-cove.js`): `boss: 'kind'`, `bossWaitsAt: px`
(stands there, met as the hero enters), `bossBounds: [from, to]`, `turnRaiders: [[kind, at], ...]` (out
at the kit's phase two), `crumbles` (deck falls at a health share), `rootStrikes`. A boss zone is
always **one screen, 384 px = 24 blocks of 16**. Zone colour on bosses: scene `enemyTint: [tint, alpha,
blend?]`; `raiderTint` is for raiders only.

## 3. The three raiders

Seen in the paintings (1024 square, one art pixel = 8 px, so 95 x 121, 117 x 121 and 104 x 120 art px):
Brick Hod, red check krama, quilted vest, tall wicker basket of orange bricks on his back, brick in his
leading hand. Shore Man, broad, leather apron, mallet at the hip, thick iron-banded timber held level
under his arm. Rope Hauler, lean, rope coils round his chest, a three-pronged steel hook on a rope. All
face right with a teal rim on the front edge. Reduced to 64 px tall with BOX or LANCZOS + hard alpha
they still read very well beside the game's raiders (tried); nearest-neighbour breaks them.

### Types (_proposed_, `src/data/enemies/types/temple-raiders.js`)

```js
export const TEMPLE_RAIDERS = {
  // the roller lobs already; the plan's `sling` throws a knife
  hodman: {
    ...JUNGLE_RAIDERS.roller,
    name: 'Brick Hod',
    sprite: 'hodman',
    hp: 44,
    rangedMove: 'brickThrow',
  },
  shorer: {
    ...HEAVIES.juggernaut,
    name: 'Shore Man',
    sprite: 'shorer',
    attackMove: 'beamSwing',
    lunge: true,
    lungeMove: 'ram',
  },
  // never keep vineman's dropsIn: it makes him fall on a rope on every road
  hauler: {
    ...JUNGLE_RAIDERS.vineman,
    name: 'Rope Hauler',
    sprite: 'hauler',
    dropsIn: false,
    dropStrip: undefined,
    attackMove: 'chop',
  },
};
```

- **Hodman.** `heave: true` lobs one boulder at the strike (`kulen-cues.js` -> `lobBoulder(game, fighter, ROCK)`; `ROCK.release` is the roller's hand, `look: 'stone'`). _Change:_ a cue
  `[(move, t) => move.bricks?.includes(t), throwBrick]` in a new `src/sim/bosses/sambor-cues.js`
  spread in `move-cues.js` (140 of 150 lines used, one spread fits), calling `lobBoulder` with
  `{ release, size: 0.35, damage: 6, look: 'brick' }`. Needs fx strips named `brickBoulder` and
  `brickShards` (`sheetOf` builds the name from `look`). Three throws: `frames: [30, 40, 24], bricks:
[30, 48, 66]`. Each brick re-aims at the nearest hero. Perching on wall tops: today, slingers climb
  platforms by themselves (`perch.js`).
- **Shorer.** `ram` = `charge` with less reach: `frames:[26,34,26], damage 12, hitbox:[8,-34,26,16], sustain, forward: 3, knockdown`, strip `ram`. Gotcha: `tryAttack` in `melee.js` only lunges
  between **40 and 72 px**, chance 0.04. _Change:_ read `def.lungeRange ?? [40, 72]`. "Stands under
  leaning things": impossible today. _Change:_ new `brains/enemy/loiter.js` (20-25 lines): without a
  token, walk to the nearest `game.timberProps` entry with `state === 'standing'` within 120 px and
  stand there; call it from `thinkMelee` when `def.loiters`. He still comes for the hero with a token.
- **Hauler.** The Warden Ox's hook (`hook: { chop }`, `hazards/chain-hook.js`, `chain-pull.js`) works for any enemy that owns the move: it flies 7 px/tick to 196 px, catches at waist height, drags at
  6 px/tick to 22 units ahead, then starts `chop`. Hitting the thrower frees the hero. What is
  ox-only: `FIST_ON_FRAME` (`chain-fist.js`, frames 3-5 of his strip, in his units) and the drawn
  chain and hook. _Change:_ `fighter.def.fist ?? FIST_ON_FRAME` in `chain-fist.js` and in `throwHook`
  (which reads the table straight), and strips `rope`/`grapple` chosen by `owner.def.hookLook` in
  `render/fx/warden-hazards.js`. A `then`-less miss ends by itself. No brain throws it: he needs
  `ranged: true, rangedMove: 'ropeHook', keepAway: [70, 150], range: 150` and is then a slinger who
  never swings; for both, call `rangedMove` from `thinkMelee` past 80 px. "Pulls brick down from above":
  _Change:_ a cue that sets the nearest `game.fallingBlocks` entry with `state: 'hanging'` in 120 px to
  `{ state: 'warning', time: 0 }`; give such blocks a `trigger` past the road's end.

### Raider frames

Per raider 34 frames + one extra strip in 128 x 80 cells (feet 64,76, 32 colours, no soft alpha):
idle 4, walk 8, attack 9/4 (hodman 10/8 in 128 x 96), hurt 4, ko 9; shorer `ram 8`, hauler `throw 8` (fist
frames 3-5). Bodies: hodman and hauler 62-64 px tall, shorer 70 (beam reaching about 40 px ahead of the feet).
Best route: reduce the painting to 64-70 px, quantise, then PixelLab `estimate_skeleton` (0.1
generation) + `animate_with_skeleton_v3` (up to 256 px, 3-15 frames, 3 generations a strip,
`direction: 'east', view: 'side'`); it redraws from the one reference, so keep the 32-colour table and
snap to it. It costs the user's credits: ask first. Free fallback: the puppet of section 6 (loose arms
and legs look poorer on a man than on a stone lion). Until then, palette stand-ins: roller, juggernaut, vineman.

## 4. What the engine does with a boss today

- **Met:** `spawnEnemy`/`spawnWaiting` -> `meetBoss` (`stage/spawn-enemy.js`): health grows `hp * (1 + 0.04 * missionIndex)` (x1.8 at index 20), `game.boss = enemy`, banner (name; sub "Boss", or
  "Final boss" on the last mission), `boom`. No other intro exists; the announcer never names bosses.
- **`game.boss` is one fighter** and is read by: HUD bar, music (`song-for.js`), zone grade and phase-two air (`zone-grade.js`, `scene-air.js`, `sea-strip.js`, `lamp-intro.js`), `bossAwake` for tiles
  (`ground.js`), `crumbles.js`, `boss-deck.js`, `reinforcements.js`, `step.js` (null once removed).
- **Brain:** `think-enemy` -> `boss.js` -> `thinkKitBoss`: opener, chain, cooldown (move only), then ultimate, skill, close move, or `BOSS_MOVEMENT[kit.movement]`. It runs only while the fighter is
  `idle` or `walk`. State is per fighter in `boss.ai.kit`. Bosses use no attack tokens, so two bosses
  would attack at once.
- **Phase two** is a share of `hp / maxHp`; ultimates only for `isMissionBoss` (kind === mission.boss).
- **Hits:** ultimates do half to bosses; armour absorbs hits under 13; a launching or stronger knockdown blow does lift a boss (uses `ko` frames 1-8). "Stun" = a `dazed` move with `stars`; "open" = `exposed`.
- **Death:** `applyHit` -> `knockOut` -> state `ko`, thrown, chest, +5000; `bossDown` starts loot time only if it is `game.boss` **and** the mission's kind; loot time knocks out everyone left;
  a KO'd enemy blinks and is removed after 70 grounded ticks. Loot time ends at 600 ticks or 40 after the last loot.
- **Online:** there is no online play. `src/online/` is the leaderboard and the phone as a pad. Two players = same-screen co-op (`game.partner`); every enemy targets `heroNear(game, itsOwnX)`, so two lions
  split between two heroes by themselves. Old co-op gap: `melee.js` `isReady` tests only `game.player`.
- **Reinforcements:** the boss calls a raider every 420 ticks while under two stand. The plan wants none on the Terrace, but `reinforcements: []` **crashes** (`kinds[0]` undefined -> `ENEMY_TYPES[undefined]
.dropsIn`), and the list is per mission. _Change:_ return early in `callReinforcements` when
  `boss.def.fightsAlone` (keep the mission's list filled).

## 5. Two bodies, one bar: the design (_proposed_)

Two **kinds**: `singha` (the Roarer: `mission.boss`, `game.boss`, owns the health and the ultimate) and
`singhaMoss` (the Watcher). Two kinds because kits, colours and sheets are keyed by kind.

### 5.1 Data

```js
// types/stone-bosses.js
const LION = {
  hurtShape: [19, 33, 38, 33],
  halfWidth: 20,
  head: { ahead: 14, up: 34 },
  material: 'sandstone',
  speed: 0.6,
  range: 44,
  palette: 'brute',
  weapon: 'none',
  voicePitch: 0.45,
  scale: 1.5,
  armor: true,
  boss: true,
  guardPose: GUARD,
  rests: true,
  fightsAlone: true,
  crushMove: 'lionStunned',
  rootGlow: 'amber',
};
export const STONE_BOSSES = {
  singha: { ...LION, name: 'Singha', sprite: 'singha', hp: 345, twin: 'singhaMoss' },
  singhaMoss: { ...LION, name: 'Singha', sprite: 'singhaMoss', hp: 345 },
};
```

`hp` must stay under the Bayon Guardian's 360 (`enemy-sprites.test.js`). Both kinds in `BOSS_ULT_COLORS`
(e.g. `{ dim: '#160e06', title: '#ffb84a', ring: '#fff0c8' }`), `BOSS_KITS`, and the mission's kinds: in
`missionEnemyKinds` add `ENEMY_TYPES[kind].twin` when set.

Zone spec, passed on by `zoneExtras` in `data/missions/layout.js` (offsets + `left`, like `bossBounds`):
`bossWaitsAt: 72, pair: { twinAt: 312, plinths: [72, 312], perch: { at: 192, up: 72 } }, bossWakes: 180`.

### 5.2 Simulation hooks

1. **New `src/sim/bosses/pair.js`** (pairing, health, falling; about 70 lines).

```js
// one bar for two bodies: the Watcher's health is the Roarer's
export function pairUp(lead, twin) {
  for (const key of ['hp', 'maxHp']) {
    Object.defineProperty(twin, key, {
      get: () => lead[key],
      set: (value) => {
        lead[key] = value;
      },
      enumerable: true,
      configurable: true,
    });
  }

  lead.twin = twin;
  twin.twin = lead;
  twin.lead = lead;
}
```

With this, the HUD bar, `healthShare`, `bossTurned`, crumbles, burn, poison and `target.hp -= damage` work
unchanged from either body. `hpLag` stays per body (only the leader's is drawn). 2. **`stage/spawn-enemy.js` `meetBoss`:** after `growBossHp`, if `enemy.def.twin`, find or create the twin (at `pair.twinAt`, else 150 px to the other side inside the screen) and `pairUp`. Do **not** send the
twin through `meetBoss`: it would overwrite `game.boss` and call a second banner. Doing it here
also makes the tests that only call `spawnEnemy(game, missionBoss)` get both. 3. **`stage/ride.js` `placeWaitingBoss`:** it places `wave.kinds[0]` only: place the twin too. `stepWaiting` forces `state: 'idle'` on tick 1, which would show the lions awake on the hoist ride: skip a fighter
whose move is `lionAsleep`. 4. **Asleep and the three quiet seconds:** `placeWaiting` starts `lionAsleep` (`frames: [1, 9999, 1]`, `stone: true, quiet`, strip `stone`, last frame). In `zones.js`, `delayOf` returns
`wave.wakes ?? 1` for a waiting boss (carry `bossWakes` through `bossWave`). Until then `game.boss` is null, so
no bar, no banner and the battle song; then `meetBoss` turns both into `lionWake`. The dove and the lit
eyes are scenery on the same 180 ticks. 5. **Stone takes no harm:** use the block path, not `vanish`, so a blow clangs. In `combat/guard.js` `blocksHit`, first line: `if (target.move?.stone && target.state === 'attack') return true;`
(before the parry test; it must stop ultimates too), and in `block-hit.js` a stone branch: sparks
and `armor` sound, no `target.vx`, no 'shield' hint, float text 'stone'. `blockHit` returns true, so
the hero's combo step still plays, but no damage, score or ULT charge. Burn or poison set before still
ticks: clear both when it sits. 6. **Damage twice:** one swing through both lions takes the shared bar twice, and an ultimate always would. In `combat/hit-damage.js` `enemyDamage`: for an `ultimate` on a boss with a `twin` not in stone, halve
again. Leave ordinary blows (hitting both where they cross is the reward) and tune `hp`. 7. **The last blow:** `knockOut(game, twin)` today would only show "down" (not `game.boss`, not the mission's kind) and **the mission would never end**. In `combat/knock-out.js`:

```js
export function knockOut(game, struck, direction) {
  const fighter = struck.lead ?? struck; // the pair falls through its leader, whoever was struck
  if (fighter.def.rests) {
    restPair(game, fighter); // both: state 'ko', resting, move null, vx = vy = 0, tokens let go
    knockOutEnemy(game, fighter, direction);
    return;
  }
```

Both are `ko` before `startLootTime` runs its sweep, so there is one chest, one +5000 and one banner.
`loot-time.js` writes "`name` down": read `def.fallText ?? ...` ("The lions rest"). `shout(..., 'die')` plays a
boss death cry: skip it for `rests`. 8. **They walk home whole:** `fighters/state-update.js` `updateKnockedOut`: `if (fighter.resting) { walkHome(game, fighter); return; }` before the removal at 70 ticks. State stays `ko`, so every `state !== 'ko'` test, the
bar, the music and the hurt box already treat them as out of the fight, and `game.boss` is never nulled.
`walkHome` (in `pair.js`): shake off (24 ticks), walk 1.4 px/tick to its plinth, hop up, turn to face the
middle, play `stone`, hold the garlanded frame. 384 px takes about 275 ticks; the world still
updates through loot time and the clear card. `render/fighters/draw-fighter.js` `isBlinkedOut`: `&& !fighter.resting`.
`sim/enemy-animation.js`: `ko` with `resting` plays `restStrip` (`walk`, then `stone`) instead of the `ko` frames. 9. **Director, new `src/sim/bosses/pair-director.js`**, called from `updateWorld` in `step.js` beside `updateMirages` (not from `zones.js`: a stone lion is in a move and never thinks, and test arenas skip zones). 10. **`brains/enemy/boss-kit.js` `thinkKitBoss`:** first line `if (boss.twin && followOrder(game, boss)) return;`, and
before `attackOrMove`: if the twin is winding up or striking and no team move runs, only move. Without that,
two bosses strike at once and there is no fair answer. 11. **A dropped pier stuns:** `hazards/falling-blocks.js` `strike` (what a knocked `timberProps` prop drops, reach 36 px each side): after `applyHit`, if `target.def.crushMove`, put it on the floor and
`startMove(game, target, target.def.crushMove)`. Today `STONE_HIT.raider` does 60 damage and throws the lion:
about 10 % of the bar; keep that. The toppling pier itself belongs to the hazards notes; it needs only this
call.

`structuredClone` and JSON copies of `game` are used nowhere in `src/` or `dev/`, so the two-way `twin` link is safe.
`separateFighters` keeps two walking bosses apart (about 43 px) and ignores airborne ones, so crossing pounces pass.

### 5.3 The director

State on the leader: `ai.pair = { stone: 'twin' | 'lead' | null, changeAt, team: null, teamReadyAt }`.

| Phase                 | Rule                                                                                                                                                                                                          |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| one (above 50 %)      | one awake, one stone. Change every 780 ticks, or after 12 % of the bar. At a change the stone one wakes, they do one crossing pounce, then the tired one goes to its plinth and sits. First awake: the Roarer |
| turn (50 %)           | both wake; the Roarer's `opener` is a long roar with quakes; `stone = null` for good                                                                                                                          |
| two                   | both awake, one attacks at a time; a team move every 420 ticks: crossing pounce 2 of 3, roar and leap 1 of 3; roots from the Roarer's slam                                                                    |
| ultimate (below 40 %) | roar and leap three times in a row, then both `lionSpent` (exposed) for 90 ticks                                                                                                                              |

Guards: a lion knocked into the air by a launch, stunned or frozen drops its order (`team = null`); a change waits
until both are `idle`/`walk`; a stone lion is ended by setting `moveTime = activeEnd(move)` (the ox's hook does this), so
its recovery plays the waking frames. Both must be near an end before a crossing: walk them there first (bounds
`arenaBounds`, half width 30 px), then start both moves on the same tick.

### 5.4 Kit and moves

Reuse from the tiger (`khla-moves.js`, `bosses/khla.js`, all generic over `boss`): `leapAt` + `landing`, `springAt`, `ledge`,
`skyDive` (`from`/`to` line), `roar`. `leapAt` flight uses gravity 0.3 and lands exactly at `startup`.

| Move                                    | Data (_proposed_)                                                                                                | Today?                                                                           |
| --------------------------------------- | ---------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- |
| `lionPaw` (close)                       | `[22,5,24]`, dmg 11, `[6,-24,28,24]`, strip `attack`                                                             | yes                                                                              |
| `lionSlam` (close)                      | `[34,6,30]`, dmg 15, `[2,-28,32,28]`, `quakes:[34]`, strip `slam`                                                | yes: a shockwave each side, 86 px from its ends, 12 px high, jump it             |
| `lionPounce`                            | `[72,8,34]`, `leapAt: 42, landing`, dmg 14, `[-8,-26,40,26]`, strip `pounce`                                     | yes, marked spot                                                                 |
| `lionRoar`                              | `[42,30,28]`, strip `roar`, `roarWave: 42`, `roar:{ warnAt: 6, rings:[42,52,62] }`                               | the tiger's roar only stuns at once in a radius. _Change:_ projectile `roarWave` |
| `lionRoots`                             | `[34,30,26]`, `roots:{ count:5, gap:30, every:6, bothWays:true, underHero:40 }, lane:'roots', laneBothWays:true` | yes, with `rootGlow`                                                             |
| `lionPerch` -> `lionDrop`               | `[30,90,1]` then `skyDive`                                                                                       | the tiger hides at y -90 off the screen. _Change:_ a `perch` cue                 |
| `lionCross`                             | `lionPounce` with a fixed target                                                                                 | _Change:_ `leap` takes `boss.ai.leapTo ?? hero x`                                |
| `lionStone` / `lionWake` / `lionAsleep` | `[1,600,30]` / `[1,30,20]` / `[1,9999,1]`, `stone:true`, strip `stone`                                           | needs hook 5                                                                     |
| `lionStunned`                           | `[0,170,1]`, `exposed`, `stars:{every:16,ahead:12,up:34}`, strip `dazed`                                         | yes                                                                              |

New cues go in `src/sim/bosses/singha.js`, exported as `SINGHA_CUES` and spread through `sambor-cues.js`:

- **Roar wave:** copy `crescents.js`: kind `roarWave`, speed 3.4, both ways from the paws, `skimGround` for the floor, 14 px high, range 110 ticks, knockback `[1.2, 0]`, `hitstun: 34`, no knockdown, so it staggers. Each tick, a
  standing prop in its area (`timberPropsIn`) is knocked out with `knockProp` and the wave dies there: that is both
  "stand behind a pier" and "a roar also brings a pier down". Needs entries in `FLIGHT` (`flights.js`), `SHOT_RULES`
  (141 of 150 lines: use a new `sambor-rules.js` spread like `WARDEN_RULES`) and `BOSS_HAZARD_DRAWERS`.
- **Perch:** set `boss.ai.dive = { from: here, to: { x: perch.x, y: perch.y } }` and run an arc over 30 ticks, then hold
  `y` each tick as `holdOnLedge` does (`airborne: true`, `vy: 0`, or gravity pulls it off). At 72 px up (feet) a jumping
  hero may just reach it: check in play. While it waits, show a growing shadow on the hero's place with
  `markPounce`, then the tiger's `diveDown`. If `vanish` is not set it can be hit up there, which is fair.
- **Roar and leap:** the director starts `lionRoar` as the Watcher's drop is 40 ticks from landing.
- **Roots between moves in phase two:** zone `rootStrikes: [{ at, every, first, glow }]` runs for the whole last wave. _Change:_ one optional `turned: true` tested with `bossTurned(game.boss)` in `root-strikes.js` + its layout.

```js
export const SINGHA_KIT = {
  movement: 'bulldozer', // walks in, never backs off; heavy stone
  close: { range: 52, moves: ['lionPaw', 'lionPaw', 'lionSlam'] },
  skills: [
    { move: 'lionRoar', range: [60, 400], chance: 0.03, cooldown: 420 },
    { move: 'lionPounce', range: [90, 300], chance: 0.03, cooldown: 320 },
  ],
  ultimate: { move: 'lionPair', below: 0.4, every: 1500 }, // startup >= 60, armor, bossUltimate
  phaseTwo: {
    below: 0.5,
    pace: 1.2,
    cooldown: 0.7,
    swaps: { lionSlam: 'lionRoots' },
    opener: 'lionWakeRoar',
  },
};
```

Gotcha: `swaps` are applied to **skills only**, never to `close` moves, so `lionRoots` must be a skill (or swapped by a line in
`attackOrMove`). The Watcher's kit: movement `stalker`, skills `lionPounce` and `lionPerch`, `ultimate: null`, the same `phaseTwo.below`.

### 5.5 Render and HUD

- Bar: works as is. Worth 10 lines in `render/hud/alerts.js` `drawBossBar`: two small lion heads at the bar's right end, the stone one grey, so the player sees which can be hurt.
- `drawOrder` keeps list order among enemies, and a boss ultimate dims all drawn before it: push the Watcher before the Roarer (or it is dimmed while leaping at you).
- Struck stone sheds `material: 'sandstone'` chips today. The light cracks of the stone turn belong in the frames; no shader needed.
- Eye glow: two amber pixels in the frames are enough at noon.

### 5.6 Tests to write or touch

- `boss-kits.test.js` covers kits by itself; extend `kitMoves` with `then` and team moves.
- New `test/unit/sim/lion-pair.test.js`: damage to either lowers one bar; the last blow on the **Watcher** starts loot time once
  (one chest, +5000 once); neither is ever removed; stone takes nothing, ultimates included; an ultimate on both costs what it
  costs on one boss; they never wind up together outside a team move; a change never leaves both in stone (soft lock).
- `boss-long-run.test.js` runs it for free (needs both kinds listed, at most 40 projectiles and 16 fighters). It also expects `game.fighters` to be only the player after `restartRun`: fine.
- `boss-frames-cut-off`, `boss-art-pixel-art`, an art test like `kulen-art.test.js` (feet row, planted hind paws, mouth point),
  `enemy-sheet-memory` limit. A recorded run: a scenario like `PHEH_SCENARIO` in `test/support/`, listed in `late-scenarios.js`,
  written with `npm run test:regression -- -u`. `Math.random` calls in the sim are part of recordings: the hooks above must
  draw none for other bosses. Two-player: one run with `partner` set.

### 5.7 Order of work, and a playable fallback

(a) type + kit on sprite `khla` (**the same sheet id for both lions, no copy**, tinted by the scene), hooks 1, 2, 6, 7; (b) stone, director,
home-going; (c) perch, wave, crossing; (d) own sheets; (e) intro, HUD heads. After (a) it is already a fair two-tiger fight. The plan's
one-at-a-time fallback is not simpler: swapping bodies by `blink` still needs the statue drawn and hooks 7-8.

## 6. The lions' frames

### 6.1 What was painted

| Painting         | Art px (pitch)                           | Notes                                                                                               |
| ---------------- | ---------------------------------------- | --------------------------------------------------------------------------------------------------- |
| `sp-boss-roar`   | 115 x 108 (8)                            | the Roarer, mouth open, head level: the master                                                      |
| `sp-boss-roar-b` | 118 x 118 (8)                            | same lion, head higher, chest out: the wind-up key pose                                             |
| `sp-boss-watch`  | 118 x 99 (8)                             | moss, same stance and joints. **Mouth is open and no ear is chipped**, unlike the plan              |
| `sp-boss-pounce` | 164 x 78 (about 7)                       | full leap, Roarer's colours; recolour for the Watcher                                               |
| `sp-boss-stone`  | statue 49 x 60 (about 7.7), three states | **half the lions' resolution** and another face; at 1:1 it is half their size, doubled it is chunky |

At one art px = one screen px (`density 1.5, scale 1.5`) a lion stands 57 x 54 world px: 1.7 heroes tall, wide and heavy. The tiger is
98 x 62. That size suits two of them in a 384 px arena; do not scale by a fraction. If they must be bigger, only 2x is clean (115 px wide: too big).

`sp-card-boss` shows the lions **standing** on slabs. So the stone state can be the standing pose turned to stone on a bare plinth:
no seated art needed. Cut the plinth from `sp-boss-stone` as scenery only if its coarser pixels pass; otherwise a slab from the terrace kit.
Seated lions, as the plan writes, need one new painting (same prompt words, 1024 square, pitch 8, body only).

### 6.2 The choice, tried

- **Tiger repaint** (luminance ramp of `khla.png` to sandstone): motion is excellent, but stripes, whiskers, chain collar, thin legs and
  long tail all stay. Making it a maned barrel-bodied lion means redrawing about 60 frames by hand. `hound` (32 px) is far too small. Rejected.
- **Puppet** from `sp-boss-roar`, 7 parts, 48 colours, ten poses rendered: idle, both steps, roar, crouch, slam-down and spent look painted;
  parts meet in the painting's own dark seams (under the mane's collar, round the shoulder ball, at the haunch). Stiff rotation is
  right for stone. It breaks down past about 15 degrees of body tilt: the rear-up at 26 degrees showed the filler. So rear with `roar-b` and leap with `pounce`.
- **PixelLab** `estimate_custom_skeleton` + `animate_with_skeleton_v3` (custom four-legged rig, `template_id: 'lion'` is offered, up to 256 px) could draw
  better walk frames, but redraws the art: bead curls and lichen may swim between frames. Second choice, for `walk` only, if the user agrees to the credits.

**Recommended: puppet + painted key poses.** One script, `concepts/stages/sambor-prei-kuk/scripts/sp_lions.py`.

### 6.3 The rig (px in the 115 x 108 native Roarer, origin top left)

| Part (draw order) | Polygon                                                                                                                | Pivot |
| ----------------- | ---------------------------------------------------------------------------------------------------------------------- | ----- |
| farHind           | 27,78 48,78 51,108 27,108                                                                                              | 40,80 |
| farFore           | 84,79 104,77 116,96 116,108 84,108                                                                                     | 92,78 |
| tail              | 6,33 34,33 34,41 26,47 20,45 8,53 6,53                                                                                 | 27,46 |
| torso             | what is left, laid over a filler polygon in the seam's navy `(28,23,51)`                                               | 50,60 |
| nearHind          | 4,44 22,41 27,50 28,84 22,90 29,97 29,108 0,108 0,78 5,74                                                              | 17,58 |
| nearFore          | 39,66 48,69 69,70 71,90 84,98 84,108 50,108 49,95                                                                      | 56,69 |
| jaw (with beard)  | 79,37 88,42 100,40 107,38 107,45 95,46 94,56 82,56 80,47 76,42                                                         | 80,40 |
| skull + mane      | 41,40 40,28 44,20 52,8 62,0 108,0 116,24 114,36 106,42 100,45 94,46 93,56 83,56 80,48 72,46 58,47 46,44, minus the jaw | 66,40 |

Method: median of each 8 x 8 block -> native; key magenta and drop the fringe (`r-g > 45, b-g > 30, r > 90`); quantise; for each part enlarge 8x
nearest, rotate, then take the **most common** colour of each 8 x 8 block (half covered or more = solid), so every frame stays hard pixel art in the same colours.
Lessons from the trial: in the trial the two front paws' polygons met at x 82 and claws were left behind when a leg swung (hence 84 above;
check it); give torso and leg tops 3-4 px of painted overlap under the seams rather than flat navy; counter-move the legs by what the body
moves, then set the lowest row on `feetY + 2`; the open jaw needs a painted dark mouth behind it. Pose limits: legs +-14 degrees,
head -14 to +16, jaw to +16, body +-9, body drop to 9 px.

The Watcher: the same script with a second polygon table for `sp-boss-watch` (same joints, about 9 px lower), so its moss and head are its own.
Close its mouth by turning the jaw up 8-10 degrees, and cut a notch in the far ear, if the plan's "quiet one" is wanted.
For its leap, map the pounce's orange (hue 0.04-0.11, saturated) to sandstone and lay moss on the back.

### 6.4 Sheet and frame list (each lion; `singha.png`, `singha-moss.png`)

`const LION_BOSS = { frameWidth: 256, frameHeight: 160, feetX: 128, feetY: 154, density: 1.5 };`
`'idle 4, walk 8, attack 8/3, hurt 4, ko 9, slam 8/5, pounce 12, roar 9, stone 7, dazed 4, dive 6'` = 79 cells, about 45 different pictures.

| Strip      | Frames                                                                                                          | Made from                                     | Drawn size about |
| ---------- | --------------------------------------------------------------------------------------------------------------- | --------------------------------------------- | ---------------- |
| idle 4     | breath: body 0, 1, 1, 0 px, mane 1 px late                                                                      | puppet                                        | 115 x 108        |
| walk 8     | diagonal legs +-12, body bob 1, head +-2                                                                        | puppet                                        | 120 x 109        |
| attack 8/3 | weight back 0-2, near paw struck out 3-4, back 5-7                                                              | puppet, near fore to -34                      | 130 x 108        |
| hurt 4     | head thrown back 10, jaw open, settle                                                                           | puppet                                        | 116 x 110        |
| ko 9       | 0 stand; 1-4 tilted 6-9 with legs hanging; 5-8 `spent` on its belly                                             | puppet                                        | 120 x 112        |
| slam 8/5   | crouch 0-1, up 2-4 (`roar-b`), crash 5, hold 6, rise 7                                                          | painted key + puppet                          | 118 x 118        |
| pounce 12  | crouch 0-3 (rump up), push 4, leap 5-8 (`pounce`, turned -8, 0, 0, +8), land 9-10, stand 11                     | painted key + puppet                          | 164 x 78         |
| roar 9     | draw back 0-2 (`roar-b` at 2), roar 3-7 (head forward, jaw +14/+16 shaking), close 8                            | both                                          | 122 x 118        |
| stone 7    | 0 awake, 1-4 grey climbs from the paws with a lit crack at its edge, 5 stone, 6 stone with the marigold garland | recolour of idle 0 by rows                    | 115 x 108        |
| dazed 4    | head +12 to +16 swaying, eyes half shut                                                                         | puppet                                        | 116 x 100        |
| dive 6     | leap 0-2, land 3-4, crouch 5                                                                                    | reuse of `pounce` (the packer stores it once) | 164 x 78         |

- Waking = `stone` 5 -> 0 by `frameOrder: [5, 4, 3, 2, 1, 0]`. The garland frame 6 is not used by a kit move, so `boss-kits.test.js` would fail on
  strip length if a **kit** move used `stone`; the director's moves are outside the kit, so keep them there or put the garland in its own row.
- `ENEMY_SPRITES` has 17 lines to spare; if both lions and three raiders crowd it, split the table first.
- Mouth point for rings, own units: `{ ahead: 14, up: 23 }` (native x 100, y 38, feet at x 57: `(100 - 57) / 3`, `(108 - 38) / 3`). `MOUTH` in `khla.js` is the
  tiger's `{30, 35}` and is hard-coded in `roarRing`: pass `boss.def.mouth ?? MOUTH`.
- Baked light: cream from the left, teal rim on the front. It flips with `facing`, as all sheets do; it agrees with the Terrace's upper-left noon when the lion faces right.
- Effects: `sp-fx-boss-light` (arcs, ground ring, flash, eyes) is painted soft on black: reduce by its pitch 8, key to hard alpha, 32 colours or fewer.
  `sp-fx-boss` gives stones, chips, a moss ball and three cracked slabs for the landing mark.
- Cost: about 45 pictures x 120 x 115 x 4 = 2.5 MB a lion unpacked. Runs on the Mac, no pod, no credits.

## 7. Wins, defeat, announcer, numbering

- Clear flow after the pair: loot time -> `stageClear` -> way out through the open door, **except on the last mission**, where the hero stays in triumph ("All clear",
  "Final boss"). If Sambor Prei Kuk is the last in `MISSION_SPECS`, the run through the gate pavilion is not seen.
- Files are named 22, the plan says mission 21, and the index decides: appended today it is **number 21, index 20**. The game uses the index for banner, health and announcer files.
- Calls: `assets/audio/announcer/mission-NN-start.mp3` and `-complete.mp3`; a missing file is only silent. `tools/announcer_voice.py` knows numbers to thirteen; missions 14-20 used
  other stand-ins such as `concepts/stages/bokor/scripts/announcer_say.py <number> <word>` (macOS `say`). The last mission's clear call ends "All clear!", so
  mission 20's must be voiced again without it once it is no longer last.
- `game.json` `leaderboard.missions` 20 -> 21 (the server refuses scores past it) and `missions.test.js` (`toHaveLength(20)`).
- Defeat: a fallen hero goes on by Continue with the boss as it stands (a partner is revived in place). Gotcha:
  `knockBackNearby` in `stage/revive.js` sets every enemy within 90 px to `juggle` with `move: null`, **a stone lion too**.
  Skip fighters whose `move?.stone` is set there, or the director loses its sitting lion.

## 8. What the plan asks that is impossible today, in one table

| Wanted                                       | Smallest change                                                            |
| -------------------------------------------- | -------------------------------------------------------------------------- |
| two bodies, one bar                          | `bosses/pair.js` + hooks 1, 2, 6, 7 of section 5.2                         |
| cannot be hit as stone, with a clang         | `combat/guard.js`, `combat/block-hit.js`                                   |
| one stone while the other fights; team moves | `bosses/pair-director.js`, `step.js`, `boss-kit.js`                        |
| whole at the end, walk home and sit          | `knock-out.js`, `state-update.js`, `enemy-animation.js`, `draw-fighter.js` |
| perch on the lintel in sight                 | `perch` cue in `bosses/singha.js`, zone `pair.perch`                       |
| floor-running roar that a pier stops         | `roarWave` shot (`flights.js`, new rules file, `boss-hazards.js`)          |
| pier stuns a lion                            | `falling-blocks.js` `strike` + `def.crushMove`                             |
| no raiders on the Terrace                    | `reinforcements.js` early return; never an empty list                      |
| three quiet seconds, asleep on the ride      | `zones.js` `delayOf`, `ride.js` `stepWaiting` and `placeWaitingBoss`       |
| roots only in phase two                      | `root-strikes.js` + `root-hazards-layout.js` `turned`                      |
| bricks one after another                     | cue `bricks`, `look: 'brick'` strips                                       |
| Shore Man waits under props; long ram        | `brains/enemy/loiter.js`, `lungeRange` in `melee.js`                       |
| a raider's rope hook; pulling brick down     | `def.fist` in `chain-fist.js` and `chain-hook.js`, rope strips, one cue    |
