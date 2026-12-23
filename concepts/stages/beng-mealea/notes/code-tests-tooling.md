# Beng Mealea: tests, checks, recordings and how to look at it live

Read at HEAD `745beed1` (v1.28.7, 20 missions, Banteay Srei last) on branch `claude/beng-mealea-f2577c`.
`G` = `apps/web/games/steel-and-dust-2/`. Line numbers are at that HEAD. **[run]** marks what was run while
writing this (the two scripts of section 9 and 6, the commit gate's dry run, Node and Chrome checks); no
test, npm script or server was run. The sibling Sambor Prei Kuk session ran a stub mission 21 through the
whole suite and wrote `.claude/worktrees/dreamy-khayyam-9f7b41/concepts/stages/sambor-prei-kuk/notes/tests-and-tools.md`
(read-only for us): what it says agrees with what is here, and it has more on the Phnom Da merge.

## 0. Read this first

1. **Our place in `MISSIONS` is not 24 on this branch.** At HEAD there are 20 missions, so a spec appended
   to `MISSION_SPECS` (`G/src/data/missions/index.js:24-45`) is index 20, `mission.number` 21: banner
   "Mission 21", zone labels `Zone 21-n` (`layout.js:99`), announcer clips `mission-21-*.mp3`, boss
   health `bossHpOn(20, hp)` (+4% a road, `G/src/data/boss-toughness.js:8`). Phnom Da (21), Sambor Prei
   Kuk (22) and Preah Khan (23) are uncommitted in their worktrees and append to **the same lists**; after
   they merge we are index 23, number 24, and our clips, fixtures and `at(-n)` lines are made again.
   Never write 20, 21 or 24 in code or tests: `MISSIONS.findIndex((one) => one.theme === 'bengMealea')`.
2. **The commit gate refuses every commit in this worktree as it is configured** **[run]**:
   `.git/worktrees/beng-mealea-f2577c/config.worktree` sets `core.hooksPath` to the main checkout's
   absolute `.githooks`, and `tools/claude-hooks/commit-problems.js:36` wants exactly `.githooks`. The
   dry run answered `deny: Point git back at the project hooks first: git config core.hooksPath .githooks`.
   Plain `git config core.hooksPath .githooks` writes the shared `.git/config` (already `.githooks`) and
   does **not** fix it; `git config --worktree core.hooksPath .githooks` does (the siblings' worktrees
   are the same). Section 10.
3. **Beng Mealea becomes the last road**, so Banteay Srei stops being it: `pheh-kit.test.js:48`
   (`expect(CITADEL).toBe(MISSIONS.length - 1)`) fails, `scenario-pheh.json` changes after the boss falls
   ("All clear" becomes "Mission complete", then the walk out of the door), mission 20's clear call must
   lose "All clear!", and `hud-under-clear-menu.test.js` and `gate-run.test.js:60` now run on our road and
   Banteay Srei's door.
4. **Entry door.** The plan opens on Preah Khan's end door turned round (`pk-door-end`). Preah Khan is not
   on this branch, so `missions.test.js:130-138` and `props-layout.test.js:21-28` demand
   `entry: 'banteaySreiDoorOut'` (the road before's `endWall` + `Out`), or an `OWN_ENTRY` line
   (`missions.test.js:128`, `props-layout.test.js:19`) for `'Beng Mealea'`. Pick one knowingly; it
   changes again at the merge.
5. **Budgets with little room**: all enemy sheets unpacked are **58.7 MB of 64**
   (`regression/bugs/enemy-sheet-memory.test.js:14`; checked here with PIL over
   `G/assets/sprites/enemies/packed/*.png`: `khla` 6.4, `naga` 3.8, `croc-king` 3.3). Sambor Prei Kuk's
   tree raises the 64 to 72 for its lions; Phnom Da adds four sheets. A road's sheets plus the next road's
   must stay under 24 MB (`enemy-sheets-per-mission.test.js:12`). A 256 x 160 boss on a sheet of its own
   is the risk: pack it (`tools/pack_enemy_sheets.py`) and keep frames few.
6. **Rules over every mission that bite this plan**: every `boss: true` type must be some road's `boss`
   and every enemy type must stand in a wave (`missions.test.js:149-160`); the Ap's base `hp` must stay
   **under 360** (the Bayon Guardian must be the strongest boss, `enemy-sprites.test.js:61`; the Ash King
   is 350); the Bayon must be the longest road (`missions.test.js:216`, 7476 px; ours at four 3-screen
   zones and a boss is 300 + 4 x (1152 + 300) + 384 = 6492, but a 2-screen raft zone and a hoist zone push
   it to about 8250). Phnom Da rewrote that rule to "the last road is the longest".
7. Prettier checks every `.md`, `.json` and `.mjs` under `concepts/`, and ESLint every `concepts/**/*.mjs`
   (150 lines a file, 40 a function, complexity 10). These notes and the two scripts below pass both
   **[run]**.

## 1. Shell set-up for every command

Each Bash call starts fresh; the profile's `node`/`npm` functions load Node 20 (no `Promise.withResolvers`,
a loading test fails). Run every command from the worktree root:

```sh
unset -f node npm npx; export PATH=/opt/homebrew/opt/node@22/bin:$PATH; hash -r
export TMPDIR=/private$TMPDIR VITEST_MAX_WORKERS=4
cd ~/Documents/workspace/personal/fighting-games/.claude/worktrees/beng-mealea-f2577c
node -v   # v22.23.1
```

- `TMPDIR` is `/var/folders/.../T/`, a link; three tooling tests (`commit-gate`, `bundle-dev-pages`)
  fail on it. `/private$TMPDIR` is right only while it starts `/var/`; `$(cd "$TMPDIR" && pwd -P)/` is
  safe either way.
- `VITEST_MAX_WORKERS` is read by vitest 5.0.5 (in `node_modules/vitest/dist`); `--maxWorkers 4` is the
  same on the command line. Other sessions load this Mac; long simulations can pass 5000 ms and fail as
  timeouts (`tonle-sap-fish-leaps`, naga-eleven's `camera-jolts`): run them again alone or add
  `--testTimeout 60000`.
- `node_modules` is a real folder in this worktree (vitest, eslint, prettier, tsc, vite in `.bin`). Never
  install packages.

## 2. What runs, and what the check is

| Script (root `package.json`) | Runs                                                                         |
| ---------------------------- | ---------------------------------------------------------------------------- |
| `npm run check`              | `lint && format:check && typecheck && test && build`; CI (`ci.yml`) runs it  |
| `npm run lint`               | `eslint . && stylelint "apps/**/*.css"`                                      |
| `npm run format:check`       | `prettier --check .` (`.prettierrc`: single quotes, width 100, trailing ",") |
| `npm run typecheck`          | `tsc -p tsconfig.json`: the arcade only, `apps/web/games/**` is excluded     |
| `npm test`                   | `vitest run`: projects `unit`, `integration`, `regression`                   |
| `npm run test:regression`    | `vitest run --project regression`                                            |
| `npm run build`              | the arcade into `dist/`, the game bundled (`bundle-game` test checks it)     |

`vitest.config.js`: a project's files are `apps/**/test/<project>/**/*.test.{js,ts,tsx}` and
`tools/**/test/<project>/...`; default environment is node; `@/` is the arcade's `src/`.

The game's test folders: `G/test/unit/` (audio, boot, data, dev/tour, input, lib, online, pad, platform,
render, sim, ui), `G/test/integration/` (audio, dev/tour, render, sim, ui), `G/test/regression/` (audio,
bugs, past-fixes, `recorded-scenarios.test.js`, fixtures) and `G/test/support/` (helpers, scenarios).

### Commands for the game alone

A word after `vitest run` matches part of a file's path, `-t` part of a test's full name.

| What                                                               | Command                                                                                                                   |
| ------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------- |
| every Steel & Dust test (about 760 files, 110 s loaded)            | `npx vitest run apps/web/games/steel-and-dust-2`                                                                          |
| one project of it                                                  | `npx vitest run --project unit apps/web/games/steel-and-dust-2`                                                           |
| every list and layout rule over all missions (77 files, 7 s)       | `npx vitest run apps/web/games/steel-and-dust-2/test/unit/data`                                                           |
| the lists a new road edits (3 s)                                   | `npx vitest run missions.test props-layout tile-road lake-obstacles campfires catalog-entry announcer-calls mission-enem` |
| our own files, any project                                         | `npx vitest run beng-mealea ap-kit`                                                                                       |
| our road in play                                                   | `npx vitest run --project integration beng-mealea-route gate-run rides ride-preview autopilot boss-long-run`              |
| boss art and memory                                                | `npx vitest run --project regression boss-art boss-frames boss-effects boss-boxes enemy-sheet tint-memory`                |
| recorded runs, ours and the one before (3 s)                       | `npx vitest run --project regression recorded-scenarios -t "the (bengMealea\|ap\|pheh) run"`                              |
| all 36 recorded runs (20 s)                                        | `npx vitest run --project regression recorded-scenarios`                                                                  |
| the arcade's bundling of the game (after adding a module, 25 s)    | `npx vitest run bundle-game independence`                                                                                 |
| lint the files touched (2 s)                                       | `npx eslint <files>` and `npx prettier --check <files>`                                                                   |
| whole repo, before calling it done (about 6 min tests, 8-10 total) | `npm run check`                                                                                                           |

Times are the Sambor session's, measured on this Mac with other agents working. In the table `\|` is a
plain `|` (escaped for the table); copy the command from section 6.

## 3. Rules every mission is held to (ours is tested with no edit)

These loop over `MISSIONS`, `PAINTED_BACKDROPS`, `ENEMY_TYPES`, `ENEMY_SPRITES` or `BOSS_KITS`:

- `unit/data/missions.test.js`: theme exists in `PAINTED_THEMES`; a `drop` ambush only with `canopy`/`perches`; no ambush in a boss zone; a lock wave may only be a `boat` or `hide` ambush; **in a `lake` zone every wave comes by boat, elsewhere none**; mid-bosses met on an earlier road; zones in order, `zone.right - zone.left >= 384`; wave `at` inside its zone, at most 4 kinds; last wave locks; one zone of 2+ screens; crates rations only; last zone's boss = `mission.boss`
- `unit/data/props-layout.test.js`: entry door (section 0.4); every road closes on a door but `tonleSap`, `taProhm`, `preahVihear` (`:33`); our door's steps rise to its doorway's sill; an entry door from `DOOR_SPRITES` is turned round, steps on the right
- `unit/data/backdrops.test.js`: `PAINTED_BACKDROPS` keys = `PAINTED_THEMES` keys, each used by a mission; every layer 216 tall, at least 256 wide, parallax in (0, 1); fronts parallax over 1; `cliff` 8-16 wide; `deep` as wide as `ground`; emitters inside `near`; each ambient effect draws something with the theme's colors
- `unit/data/tile-road-rules.test.js` (zones with `tiles`): every surface on the 8 px grid; each lock wave on 112 px of level ground (`FIGHT_RUN`); a boss's screen level for 112 px round its middle; `tile` decks a multiple of 16 wide; other decks drawn by `PLATFORM_SPRITES`, the backdrop's `decks` or `PROP_SPRITES`; every deck at most 56 px over the highest footing within 48 px
- `unit/data/tile-road-scenes.test.js` (`tileKits`): every zone names a `scene` with a `plate` and a kit from `tileKits`; every plate, layer, front, back texture, deck and dress piece is a PNG on disk; kit atlases 128 wide, 128 tall (autotile 128/144/176); dress only from the road's `dress` list
- `unit/data/zone-scenes.test.js`: only for a road with `scenes` and no `crossSection: false`: today exactly `['tonleSap', 'phnomKulen']` (`:23`)
- `unit/data/mission-enemies.test.js`: every kind a road can call is a known enemy with a sheet; the boss's sheet is in `missionEnemySheets(index)`
- `unit/data/announcer-calls.test.js`: exactly two MP3s a mission in `G/assets/audio/announcer/`, nothing else there, each 4 to 60 KB (section 7)
- `unit/data/catalog-entry.test.js`: `game.json` `leaderboard.missions` = `MISSIONS.length`; `maxPointsPerSecond` at least 3x the fastest-scoring fixture
- `unit/data/boss-kits.test.js`, `enemy-sprites.test.js`, `enemy-atlas.test.js`: a kit's moves exist with strips frame for frame; strips inside the sheet; an atlas for every sheet; base `hp` under the Guardian's 360
- `unit/data/moves.test.js:47`: `Object.keys(ENEMY_MOVES)` equals a written list in order: **add our moves' ids** where they are spread
- `integration/sim/boss-long-run.test.js`: every mission, every Shade: world lists stay bounded (slow)
- `integration/sim/enemies.test.js:40`: every enemy type closes in and attacks
- `integration/sim/gate-run.test.js:60`: the hero climbs into every road's door but the last's, alone
- `integration/dev/tour/ride-preview.test.js:21`: every ride of every road previews halfway with its own `exit.art`
- `regression/bugs/raised-road-over-a-void.test.js`: renders every road at its highest ground: no stretched last row of `ground.png`; a `deep` body laid at world rows
- `regression/bugs/enemy-sheets-per-mission.test.js`: a road holds its own and the next road's sheets only, under 24 MB
- `regression/bugs/enemy-sheet-memory.test.js`: all sheets under 64 MB unpacked, each at least 25% painted
- `regression/bugs/boss-boxes-fit-art.test.js`: every `BOSS_BODIES` entry: swipe and slam boxes reach the art of their strike frames
- `regression/bugs/tint-memory.test.js:64`: tinted copies under 2 000 000 px (a huge boss frame counts)
- `regression/bugs/hud-under-clear-menu.test.js`: **the last road**: its boss spawned, `knockOut`, loot, clear; no HUD over the clear menu
- `regression/audio/sound-bank.test.js`: `SOUND_TAKES` equals the hand-made `fixtures/sound-bank.json`; `-u` does not rewrite it. New sounds go in `src/audio/live/` (and `unit/audio/live-sounds.test.js`'s list), not `SOUND_TAKES`
- `apps/web/arcade/test/integration/build-steps/bundle-game.test.js`: a `.js` under `G/src/` that no entry imports fails "leaves the modules out"
- `apps/web/arcade/test/integration/independence.test.js`: the game loads nothing outside its folder but `apps/web/packages/`

These count `MISSIONS.length` themselves and need nothing: `unit/audio/announcer.test.js`,
`unit/ui/credits.test.js`, `unit/ui/share-card.test.js`, `unit/render/wipe-timing.test.js`,
`unit/render/backdrop.test.js`, `unit/online/board-data.test.js`, `unit/sim/wind.test.js`.

## 4. Written lists that must change (fail until edited)

| File (`G/test/...`) and line                              | Edit                                                                                                                                          |
| --------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| `unit/data/missions.test.js:23-26`                        | "the twenty missions", `toHaveLength(20)`, `.size).toBe(20)`: one more, words too                                                             |
| same `:32`, `:48-59`                                      | the long `it` name and `'bengMealea'` after `'banteaySrei'`                                                                                   |
| same `:76-98`                                             | one `['Beng Mealea', <ambush>]` per ambush wave in road order (`hide`, `boat`, `drop`...), after `...Array(8).fill(['Banteay Srei', 'hide'])` |
| same `:118`                                               | only if a lock wave of ours is an ambush of a new kind                                                                                        |
| same `:128`                                               | `OWN_ENTRY`, if we open on a door of our own (section 0.4)                                                                                    |
| same `:162-169`                                           | every `MISSIONS.at(-n).boss` moves one down; add `expect(MISSIONS.at(-1).boss).toBe('ap')`                                                    |
| same `:216`                                               | "the Bayon longest" if our road is longer than 7476 px                                                                                        |
| `unit/data/props-layout.test.js:19`, `:33`                | `OWN_ENTRY` as above; the gates list if our end is not a door that stands open                                                                |
| `unit/sim/pheh-kit.test.js:46-49`                         | drop `expect(CITADEL).toBe(MISSIONS.length - 1)`, rename "is the last road's own boss" (both siblings did)                                    |
| `unit/data/moves.test.js:47-166`                          | our enemy moves' ids, in `ENEMY_MOVES` order                                                                                                  |
| `unit/data/lake-obstacles.test.js:9-24`, `:29`            | `'Beng Mealea'` in the list if we lay `breakables`, `fences` (the thorn fences) or `fallingPlanks`; no road but the lake has `drift`/`gyro`   |
| `unit/data/campfires-layout.test.js:17`                   | `CAMPS` if a zone has `campfires`                                                                                                             |
| `unit/data/oil-fires-layout.test.js:33`                   | only if we lay `oilFires`                                                                                                                     |
| `unit/data/moat-rules.test.js:55-62`                      | only for plain `moats` (the causeway's breaches, if laid as moats; a moat must end 402 px before its zone's right wall, never in a boss zone) |
| `unit/data/lakes.test.js:30-34`, `landings.test.js:31-35` | only if the raft crossing is laid as a `lake` zone with landings (then every wave there must come `boatIn`)                                   |
| `unit/data/zone-scenes.test.js:23`                        | only if we use `scenes` without tile kits                                                                                                     |
| `unit/audio/live-sounds.test.js:23-`                      | the list of live sounds, if we add a family                                                                                                   |
| `regression/bugs/enemy-sheet-memory.test.js:14`           | `MOST_MEGABYTES` only by the lead's decision, with a why comment (Sambor's tree: 72)                                                          |
| `regression/bugs/boss-art-pixel-art.test.js:11-26`        | `ap: ['<each fx strip of hers>']` in `BOSS_EFFECTS` (opt-in: unlisted bosses are not checked)                                                 |
| `regression/bugs/boss-frames-cut-off.test.js:11-23`       | `'ap'` in `CHECKED` (opt-in)                                                                                                                  |
| `regression/bugs/boss-effects-off-grid.test.js:33-47`     | `ap: <our index>` in `MISSION_OF` (opt-in); better a lookup by theme than a number                                                            |
| `integration/dev/tour/autopilot.test.js:9`                | our index in `NEW_MISSIONS` (Phnom Da added `20`): the autopilot must walk and fight our road to the boss with no stuck spot                  |
| `unit/data/enemy-sprites.test.js:52`                      | `standIns` only if the Ap is one of `TEMPLE_BOSSES` drawn from another boss's sheet                                                           |
| `test/regression/fixtures/scenario-pheh.json`             | record again (section 6)                                                                                                                      |

Not tests but checked by hand or by `catalog-entry`: `G/game.json` (description "twenty painted
missions", `leaderboard.missions: 20`), `G/index.html:18,26`, `G/README.md:110`, `docs/architecture.md`
("The game is twenty missions"), root `package.json` version (minor: `npm version minor
--no-git-tag-version`, one minor over whatever merged before us). README, `game.json` and `index.html` are
single long lines: every sibling edits them, so write our sentence last.

## 5. Tests the mission must add

`docs/testing.md` wants unit, integration and regression for every change. Copy the newest road's.

**Unit**

- `G/test/unit/data/beng-mealea.test.js`, after `unit/data/banteay-srei.test.js` (49 lines): covers big
  enough to crouch behind (`width >= 30`, `height >= 36`), every `hide` wave behind a cover of its own
  zone with the road's tell, at least three covers left empty; the boss (`ENEMY_TYPES.ap.boss`, its
  `sprite`, `hp` under 360, `mission.zones.at(-1).boss === 'ap'`); old timber gives way and new timber
  holds (the spec's data), thorn fences only where the plan puts them.
- `G/test/unit/sim/ap-kit.test.js`, after `unit/sim/pheh-kit.test.js` (182 lines): each move of her kit
  started and played (swoop, lash, wisps, lights out and kindling behind the hero, stones), phase two.
- one unit file per new engine module (a giving board, the ferry ride, the light that leads), mirroring
  `src/` (`src/sim/hazards/x.js` is tested in `test/unit/sim/x.test.js`; render under `test/unit/render/`).
- `G/test/unit/data/moves.test.js` list, as section 4.

**Integration**

- `G/test/integration/sim/beng-mealea-route.test.js`, after `integration/sim/banteay-srei-route.test.js`:
  `clearedGame(index)` (zone's waves spent, covers emptied), `walkRight` with a player's own keys (jump
  where the floor ahead rises or falls more than 8 px), `it.each` over the four fight zones "walked across
  with a walk and a jump, unhurt", `it.each` over each ride (`openExit`, stand on `exit.x + exit.width / 2`,
  `runTicks(game, exit.brace + exit.ride + 4)`, next zone reached, hp kept), "never runs on the spot" on a
  ride, "every zone climbs at least three heights", and "ends in the court with the boss and the door on
  one flat line" (`DOOR_RUN = 120`, `mission.props.at(-1).kind === mission.endWall`). Helpers:
  `G/test/support/route-walker.js` (`routeGame`, `startAt`, `walkTo`, `hop`, `riseAt`) and
  `support/ride-game.js` (`stand`, `clearedZoneGame`).
- `G/test/integration/render/beng-mealea-scenes.test.js`, after `integration/render/ta-prohm-scenes.test.js`:
  each zone rendered on a `RecordingCanvas` with `FakeImage`, its plate and tile kit drawn
  (`log.some((call) => call.includes('img(<file>)'))`).
- per new mechanic a sim test (giving boards under a raider and the hero, the ferry carrying both heroes in
  co-op, the hoist), as `integration/sim/koh-rong-route.test.js`, `rides.test.js`, `tonle-sap-boats.test.js`.
- `autopilot.test.js` and `boss-effects-off-grid.test.js` entries (section 4). If the autopilot cannot
  cross a new thing, `G/dev/tour/src/autopilot/steer.js` learns it, with `G/test/unit/dev/tour/autopilot/steer.test.js`.

**Regression**

- `G/test/support/beng-mealea-scenario.js` and two lines in `support/late-scenarios.js` (section 6).
- `boss-art-pixel-art`, `boss-frames-cut-off` entries (section 4).
- every tour note fixed gets a test that fails first, named after its place, as
  `regression/bugs/ta-prohm-roof-notes.test.js`, `kulen-road-notes.test.js` ("as the notes from the map
  tour found them").

## 6. Recorded runs (fixtures)

`G/test/regression/recorded-scenarios.test.js` plays every entry of `SCENARIOS`
(`G/test/support/scenarios.js`; ours come in by `support/late-scenarios.js`) and compares each with
`G/test/regression/fixtures/scenario-<key>.json` by `toMatchFileSnapshot`:

- `Math.random = seededRandom(scenario.seed)`; `Math.sin`/`cos` swapped for `support/portable-trig.js`, so
  this arm64 Mac gives the x64 bits CI records with. In new simulation code keep to `+ - * /`, `sqrt`,
  `sin`, `cos`: `exp`, `pow`, `atan2`, `tan` are still native and may differ in CI.
- `createScenarioGame(hero, mission, partner)` (`support/game-driver.js:39`: training on, `selectMission`),
  then `runScenario` (`support/run-scenario.js`): `driver.act('play')`, a bot (`support/bot.js`) that walks
  right, jumps walls and fights; `scheduled` keys `fill` (ULT), `w1`-`w4` (weapons), `mute`, `pause`,
  `debug`; a sample (`support/snapshot.js`: mode, zone, wave, arena, score, banner, hint, boss hp, player,
  enemies, digests of the world) every `sampleEvery` ticks, a frame digest (`support/recorded-view.js`,
  `RecordingCanvas`, `FakeImage`) every `renderEvery`. Drawing takes random numbers too, so the frame
  cadence is part of the run.
- `spawnBossAt: 30` spawns `scenario.boss` at the **start of the road** (`spawnEnemy(game, boss, 1)`), not
  in the hollow court.
- New world state of ours goes into `snapshot.js` only as a conditional spread, so no older fixture moves:
  `...(game.thing?.length && { thing: digest(...) })` (both siblings did so).

Ours, after `support/banteay-srei-scenario.js`:

```js
import { MISSIONS } from '../../src/data/missions/index.js';

const BENG_MEALEA = MISSIONS.findIndex((mission) => mission.theme === 'bengMealea');

export const BENG_MEALEA_SCENARIO = {
  mission: BENG_MEALEA,
  seed: 2424,
  ticks: 4800,
  sampleEvery: 30,
  renderEvery: 240,
  scheduled: { 600: ['fill'], 1200: ['w3'], 2400: ['w2'], 3000: ['fill'], 3600: ['w4'] },
};

export const AP_SCENARIO = {
  mission: BENG_MEALEA,
  boss: 'ap',
  seed: 2425,
  ticks: 4800,
  sampleEvery: 30,
  renderEvery: 120,
  spawnBossAt: 30,
  scheduled: { 600: ['fill'], 1200: ['w2'], 2400: ['w3'], 3600: ['fill'] },
};
```

and in `late-scenarios.js`: `bengMealea: BENG_MEALEA_SCENARIO, ap: AP_SCENARIO`. The file names are the
keys: `scenario-bengMealea.json`, `scenario-ap.json`.

**Recording.** `npm run test:regression -- -u` (what `CLAUDE.md` names) rewrites every differing file
snapshot of every app: a slip elsewhere would be recorded as right. Record only ours and the one that must
change, then look at the diff:

```sh
npx vitest run --project regression recorded-scenarios -t "the (bengMealea|ap|pheh) run" -u
git status --short -- apps/web/games/steel-and-dust-2/test/regression/fixtures
git diff --stat -- apps/web/games/steel-and-dust-2/test/regression/fixtures
npx vitest run --project regression recorded-scenarios      # all 36 others must still pass unchanged
```

Which fixtures change when we are added: our two new files; `scenario-pheh.json` only from the tick the
Ash King falls (first difference `"banner": "All clear"` to `"Mission complete"`, then the clock, HUD and
the walk to the door; the Sambor session saw exactly this on its stub); nothing else. Any difference before
that tick, or in another file, is a bug of ours. After the sibling merges: ours again (banner "Mission 24",
boss health `bossHpOn(23, hp)`), and the boss run of whichever road is then just before us, not `pheh`.
`catalog-entry.test.js:22` reads every fixture: no run may score faster than a third of
`maxPointsPerSecond`.

**Picking a seed** that takes the bot as far as the run should go (Ta Prohm's 1521 is "one whose bot gets
that far"): this plain Node script plays exactly the recorded run, frame cadence included, outside vitest.
**[run]** on Ta Prohm, seeds 1520-1522 at 6000 ticks: seed 1521 ends in zone 2 at x 3183 in mode `play`,
the same as the last sample of `scenario-taProhm.json`; 0.5 s a seed. Save it as
`concepts/stages/beng-mealea/scripts/seeds.mjs` (lint and Prettier clean) and run from the worktree root:
`node concepts/stages/beng-mealea/scripts/seeds.mjs bengMealea 4800 2400 30`.

```js
// which seeds take the recorded bot furthest along a road; run from the worktree root:
//   node seeds.mjs <theme> <ticks> <first seed> <how many>
import { pathToFileURL } from 'node:url';

const root = pathToFileURL(`${process.cwd()}/apps/web/games/steel-and-dust-2/`);
const load = (file) => import(new URL(file, root));
const { MISSIONS } = await load('src/data/missions/index.js');
const { createGameDriver, createScenarioGame } = await load('test/support/game-driver.js');
const { portableCos, portableSin } = await load('test/support/portable-trig.js');
const { seededRandom } = await load('test/support/seeded-random.js');
const { createRecordedRenderer } = await load('test/support/recorded-view.js');
const { runScenario } = await load('test/support/run-scenario.js');

const [theme, ticks = '4800', first = '1', count = '20'] = process.argv.slice(2);
const mission = MISSIONS.findIndex((one) => one.theme === theme);
const scheduled = { 600: ['fill'], 1200: ['w3'], 2400: ['w2'], 3000: ['fill'], 3600: ['w4'] };

// the same run the regression test records: the bot, the schedule and a frame drawn every 240 ticks,
// as drawing takes random numbers too
function furthest(seed) {
  Object.assign(Math, { random: seededRandom(seed), sin: portableSin, cos: portableCos });
  const scenario = {
    mission,
    seed,
    ticks: Number(ticks),
    sampleEvery: 30,
    renderEvery: 240,
    scheduled,
  };
  const game = createScenarioGame(undefined, mission);
  const { samples } = runScenario(createGameDriver(game, createRecordedRenderer()), scenario);
  const zone = Math.max(...samples.map((sample) => sample.zone));

  return { seed, zone, x: Math.round(samples.at(-1).player.x), mode: samples.at(-1).mode };
}

for (let seed = Number(first); seed < Number(first) + Number(count); seed++) {
  console.log(JSON.stringify(furthest(seed)));
}
```

Change `scheduled`, the 240 and the hero (`createScenarioGame('<hero>', ...)`) to match the scenario you
record; for the boss run add `spawnBossAt: 30, boss: 'ap'` and `renderEvery: 120`.

## 7. Announcer clips

`G/src/data/mission-handoff.js` names the calls by **number**: `mission-NN-start`, `mission-NN-complete`.
`unit/data/announcer-calls.test.js` wants both files for every mission and nothing else in
`G/assets/audio/announcer/`; `unit/audio/announcer.test.js:71` loads the last mission's. `tools/announcer_voice.py`
(Kokoro) knows only "one" to "thirteen"; missions 14-20 are macOS `say` stand-ins made by
`concepts/stages/koh-rong/scripts/announcer_say.py <number> <word> <last|more> [voice=Daniel]` (needs
ffmpeg; `last` ends the clear call with "All clear!"):

```sh
P=~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3
$P concepts/stages/koh-rong/scripts/announcer_say.py 21 twenty-one last   # ours, on this branch
$P concepts/stages/koh-rong/scripts/announcer_say.py 20 twenty more       # Banteay Srei loses "All clear!"
```

After the merges ours is `24 twenty-four last` and 23 `more`; delete our `mission-21-*` then (the 21 clips
are Phnom Da's). No test hears "All clear!": listen to the last two.

## 8. Looking at it live

**Dev server.** `.claude/launch.json` of this worktree (untracked) has `beng-mealea`:
`bash -c "unset -f node npm npx; export PATH=/opt/homebrew/opt/node@22/bin:$PATH && PORT=9075 npm run dev"`,
port 9075 (`preview_start` with name `beng-mealea`, or that command in the background). Ports in use by
others now: 8765 (`phnom-kulen` worktree), 8975 (Phnom Da), 8985 (Sambor Prei Kuk), 9065 (Preah Khan).
`WebSocket server error: Port 24678 is already in use` is Vite's reload socket, harmless; the game's
modules are served as they are on disk, so a reload shows a change. Only `npm run dev` serves loose
modules, the tour, `PUT /api/dev/scene` and `/api/dev/note`.

- the game: `http://localhost:9075/games/steel-and-dust-2/`
- the map tour: `http://localhost:9075/games/steel-and-dust-2/dev/tour/`

**No URL parameters.** Neither page reads a mission, zone or x from its address. In the tour: the Mission
select (starts on mission 13, `FIRST_NEW_MISSION = 12` in `dev/tour/src/panel.js:5`; ours is listed by
itself once it is in `MISSION_SPECS`), Shade, **Start mission**, a button per zone (seeks to the zone's
start, or where its ride lands), the timeline under the game (click or drag to seek, a ride's stripe to
scrub the ride, zoom), P pause or play, `.` one tick while paused, ← → one screen, Speed 1-4x, "Skip this
fight", checkboxes Autopilot, "Raiders fall at once" (quick fights), "Stop at the mission's end"; the list
of spots the autopilot got stuck at, each with "Go there".

The same from the tour page's console or a script **[run]** (on 9065 with Banteay Srei: zone 2, then road
x 3604):

```js
const frame = document.getElementById('game').contentWindow;
const roads = frame.__steelAndDust.missions;
const index = roads.findIndex((road) => road.theme === 'bengMealea');
const pick = document.querySelector('[data-do="mission"]');
pick.value = String(index);
pick.dispatchEvent(new Event('change'));
document.querySelector('[data-do="autopilot"]').click(); // off: the hero stays where he is put
document.querySelectorAll('[data-zones] button')[2].click(); // starts the mission, seeks to zone 2
// later, to a road x (a point on the 300 px after a zone with an exit is that far into its ride):
const { seekAlong } = await import('/games/steel-and-dust-2/dev/tour/src/timeline/ride-preview.js');
seekAlong(window.__tour.game, roads[index], roads[index].zones[2].left + 400);
window.__tour.time.steps = 1; // when paused, draws the tick
```

Handles: `window.__tour = { tour, time, game }` (`dev/tour/src/main.js`), and in the frame
`window.__steelAndDust = { game, act, audio, menus(), gamepad, view(), missions }` (`G/src/main.js:127`).

**Tour modules** (`G/dev/tour/src/`):

- `start-mission.js` `startMission(handle, index, heroId)`: a fake `game.checkpoint`, then
  `act('continueSaved')`, `act('hero-<id>')`: the real menus' way in, entry door and all.
- `timeline/seek.js` `seekTo(game, mission, x)`: enemies, shots and arena gone, `stage.zoneIndex` by x,
  hero on the floor at x (`placeHero`), camera at x - 0.42 of the screen.
- `timeline/ride-preview.js` `seekAlong(game, mission, x)`; `seekRide(game, mission, { zone, share })`
  plays the ride's ticks silently up to `share`; `shownX`, `rideShown`.
- `timeline/road.js` `rideStretches`, `zoneStartX(mission, i)`, `zoneIndexAt`, `nameAt`, `rideLabel`.
- `time-control.js` wraps the frame's `requestAnimationFrame`: `time.paused`, `time.steps`, `time.speed`.
- `autopilot/drive.js` `drive(game, memory, { quickFights })` each frame: walks right, jumps walls and
  water (`steer.js` `wallAhead`), fights the nearest foe, walks onto a lift or a giving floor and waits,
  smashes after 90 still frames, **nudges the hero 40 px on** after 300 (noted as a stuck spot); knocks
  foes out after 600 frames without damage; `keepAlive` keeps every Shade at full health.
- `editor/*` (Edit scene, E): pick and drag dress, covers, decks, jars, fences, painted layers (blocks and
  back walls when ticked); **"Save to the mission files" writes the spec files** through
  `apps/server/src/dev/scene/` (only plain literals in the spec's own folder; a number made by a helper
  such as `col(n)` is refused with 422). Unsaved steps live in `sessionStorage`.
- `notes/*` (Note, N): draw a box, write, **Save note makes a real ticket** in tracker project SAD
  ("Tour note: ..."). Neither is a dry run.

**Hidden browser pane.** When the built-in browser pane is hidden the page reports `document.hidden`, the
game pauses and frames throttle to about 1 a second: screenshots go stale. Look at it in headless Chrome
(section 9), or drive ticks by hand.

## 9. A picture of a zone at an x, in headless Chrome

No Puppeteer or Playwright in `node_modules`. This script talks to Chrome over its DevTools socket with
Node 22's own `WebSocket`. **[run]** on port 9065 (the Preah Khan worktree, whose game is this HEAD's):
`--mission banteaySrei --at 0:200,2:400,1:1300:1,4:200:90`, 20 s for four shots, the frames right (zone 1
x 1300 is the fall into the galleries, mid-ride; zone 4 with `--foes` is the Ash King's entrance). Save it
as `concepts/stages/beng-mealea/scripts/shot.mjs` (ESLint and Prettier clean as that path).

```sh
node concepts/stages/beng-mealea/scripts/shot.mjs --port 9075 --mission bengMealea \
  --at 0:200,0:600,2:400:1 --out /private/tmp/claude-501/s/435537941025/scratchpad/shots
```

- `--mission`: theme key, or the mission's number (21 on this branch). `--at zone:x[:ticks]`, zone from 0,
  x from the zone's left wall (may be negative or run into the 300 px after it, which is the zone's ride).
- `--ticks` (40) played before the frame; `--foes` lets waves and the boss come (off: enemies, banner,
  hint and arena cleared every tick); `--hero` (`moss`, `firefly`, `antler`, `blue`, `ember`,
  `bokator`, `angkor`); `--out` (`shots`); `CHROME=` another browser, such as
  `~/Library/Caches/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-mac-arm64/chrome-headless-shell`.
- Files `z<zone>-x<x>-t<ticks>.png`, 768 x 432, the game canvas's own pixels (2 a road px); a line each
  with camera x, hero x and y, zone.
- It is the real game page, its own HUD and renderer; each shot reseeds `Math.random` and seeks afresh, so
  two runs of one spot draw the same frame. `game.fadeIn = 0` before drawing: the mission's opening reveal
  counts down by drawn frames, and without that line the first shots were the dark wipe.
- "waited too long": no server on that port, or a module fails to load (open the page, read the console).

```js
// pictures of the real game at given road spots, from headless Chrome over its DevTools socket, with
// Node 22's own WebSocket and no packages; a dev server must be running:
//   node shot.mjs --port 9075 --mission bengMealea --at 0:200,2:400:1 [--foes] [--hero moss] [--out dir]
// --at is zone:x[:ticks], x from the zone's left wall; an x past the zone's right wall (by up to 300)
// is that far into the zone's ride. Each shot starts the road afresh on the same random numbers
import { spawn } from 'node:child_process';
import { mkdirSync, mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { parseArgs } from 'node:util';

const CHROME = process.env.CHROME ?? '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const DEFAULTS = { port: '9075', mission: 'banteaySrei', at: '0:200', ticks: '40', hero: 'moss' };
const STRINGS = Object.entries({ ...DEFAULTS, out: 'shots' }).map(([name, value]) => [
  name,
  { type: 'string', default: value },
]);
const OPTIONS = { ...Object.fromEntries(STRINGS), foes: { type: 'boolean', default: false } };
const { values: args } = parseArgs({ options: OPTIONS });
const TOUR = ['start-mission', 'timeline/ride-preview'].map((name) => `dev/tour/src/${name}.js`);
const GAME = ['sim/tick', 'render/render-frame', 'render/scene-loaded'].map(
  (name) => `src/${name}.js`,
);
const FLAGS = ['--headless=new', '--remote-debugging-port=0', '--mute-audio', '--no-first-run'];
// a page Chrome thinks is in the background gets its timers and frames slowed down
const AWAKE = ['--disable-background-timer-throttling', '--disable-renderer-backgrounding'];

// runs in the page: waits for the title, starts the mission as the tour does and for its road to load
async function setUp({ modules, mission, hero }) {
  const until = async (test) => {
    for (let i = 0; i < 900 && !test(); i++) {
      await new Promise((done) => setTimeout(done, 100));
    }

    if (!test()) {
      throw new Error(`waited too long for ${test}`);
    }
  };

  await until(
    () => globalThis.__steelAndDust?.view() && globalThis.__steelAndDust.game.mode === 'title',
  );
  const loaded = await Promise.all(
    modules.map((file) => import(`/games/steel-and-dust-2/${file}`)),
  );
  const handle = globalThis.__steelAndDust;
  const road = handle.missions.find((one) => one.theme === mission) ?? handle.missions[mission - 1];
  globalThis.shot = Object.assign({ handle, road }, ...loaded);
  globalThis.shot.startMission(handle, road.index, hero);
  await until(
    () => handle.game.mode === 'play' && globalThis.shot.sceneLoaded(handle.view(), handle.game),
  );

  return road.zones.map((zone) => [zone.label, zone.left, zone.right, zone.exit?.kind ?? null]);
}

// runs in the page, all in one go so the game's own frame loop cannot tick or draw in between
function takeShot({ zone, x, ticks, foes }) {
  const { handle, road, seekAlong, runTick, renderFrame } = globalThis.shot;
  const { game } = handle;
  const clear = () => {
    game.fighters = game.fighters.filter((fighter) => fighter.side !== 'enemy');
    Object.assign(game, { banner: null, arena: null, hint: null });
    game.stage.spawnQueue = [];
  };

  let seed = 1;
  Math.random = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  seekAlong(game, road, road.zones[zone].left + x);
  const { io } = game;
  game.io = { ...io, sfx: () => {} };
  for (let i = 0; i < ticks; i++) {
    game.player.hp = game.player.maxHp;
    game.tickCount++;
    runTick(game);
    if (!foes) {
      clear();
    }
  }

  game.io = io;
  // the reveal at a mission's start counts down by drawn frames, and the game's loop draws none here
  game.fadeIn = 0;
  renderFrame(game, handle.view());
  const hero = [game.player.x, game.player.y].map(Math.round);
  const data = globalThis.document.getElementById('game').toDataURL();

  return { camera: Math.round(game.camera.x), hero, zone: game.stage.zoneIndex, data };
}

function startChrome() {
  const profile = mkdtempSync(join(tmpdir(), 'shot-'));
  const own = [`--user-data-dir=${profile}`, '--window-size=1280,800', 'about:blank'];
  const chrome = spawn(CHROME, [...FLAGS, ...AWAKE, ...own]);
  const socketUrl = new Promise((resolve, reject) => {
    let text = '';
    chrome.stderr.on('data', (data) => {
      text += data;
      const found = text.match(/ws:\/\/\S+/);
      if (found) {
        resolve(found[0]);
      }
    });
    setTimeout(() => reject(new Error(`Chrome did not start\n${text}`)), 20000);
  });

  return { chrome, profile, socketUrl };
}

async function connect(socketUrl) {
  const port = new URL(socketUrl).port;
  const pages = await (await fetch(`http://127.0.0.1:${port}/json`)).json();
  const socket = new WebSocket(pages.find((page) => page.type === 'page').webSocketDebuggerUrl);
  await new Promise((resolve) => socket.addEventListener('open', resolve, { once: true }));
  const waiting = new Map();
  socket.addEventListener('message', ({ data }) => {
    const message = JSON.parse(data);
    waiting.get(message.id)?.(message);
  });

  let lastId = 0;
  const send = (method, params = {}) =>
    new Promise((resolve) => {
      waiting.set(++lastId, resolve);
      socket.send(JSON.stringify({ id: lastId, method, params }));
    });

  return { socket, send };
}

// calls one of the page functions above with its arguments and hands back what it returns
async function inPage(send, call, input) {
  const expression = `(${call})(${JSON.stringify(input)})`;
  const params = { expression, awaitPromise: true, returnByValue: true };
  const { result, exceptionDetails } = (await send('Runtime.evaluate', params)).result;
  if (exceptionDetails) {
    throw new Error(exceptionDetails.exception?.description ?? exceptionDetails.text);
  }

  return result.value;
}

// an evaluate sent while the page is still navigating dies with the old document
async function openGame(send) {
  await send('Page.navigate', { url: `http://127.0.0.1:${args.port}/games/steel-and-dust-2/` });
  const ready = () =>
    globalThis.document.readyState === 'complete' && globalThis.location.pathname.includes('steel');
  for (let i = 0; i < 300 && !(await inPage(send, ready).catch(() => false)); i++) {
    await new Promise((done) => setTimeout(done, 100));
  }
}

async function shoot(send, spot) {
  const [zone, x, ticks = Number(args.ticks)] = spot.split(':').map(Number);
  const { data, ...where } = await inPage(send, takeShot, { zone, x, ticks, foes: args.foes });
  const file = join(args.out, `z${zone}-x${x}-t${ticks}.png`);
  writeFileSync(file, Buffer.from(data.split(',')[1], 'base64'));
  console.log(file, JSON.stringify(where));
}

async function main() {
  const { chrome, profile, socketUrl } = startChrome();
  try {
    const { socket, send } = await connect(await socketUrl);
    await openGame(send);
    const zones = await inPage(send, setUp, { modules: [...TOUR, ...GAME], ...args });
    console.log(JSON.stringify(zones));
    mkdirSync(args.out, { recursive: true });
    for (const spot of args.at.split(',')) {
      await shoot(send, spot);
    }

    socket.close();
  } finally {
    chrome.kill();
    setTimeout(() => rmSync(profile, { recursive: true, force: true, maxRetries: 5 }), 500);
  }
}

await main();
```

Two more tools that already exist, read-only for us:

- `.claude/worktrees/preah-khan-kampong-svay-ac5eb2/concepts/stages/preah-khan-kampong-svay/scripts/shoot.mjs`:
  the same through the **tour page**, with modes `screens` (a shot every `--step` px of every zone),
  `at --x <road x,...>`, `ride --zone n --shares 0.1,0.5,0.9` and `play` (the autopilot plays and a
  picture is kept every `--every` ticks). Its `--x` is a road x; its `--mission` an index.
- `.claude/worktrees/dreamy-khayyam-9f7b41/concepts/stages/sambor-prei-kuk/scripts/shots.mjs`: holds the
  game's own `requestAnimationFrame` and pumps it, adds a phone shot (844 x 390, density 2, touch
  controls) and 3x enlargements; `--at zone:x:ticks`, `--frames`, `--step`.

A contact sheet of a folder of shots (`~/flux3-env/bin/python` has PIL; the system python has not):

```sh
~/flux3-env/bin/python - /private/tmp/claude-501/s/435537941025/scratchpad/shots <<'PY'
import glob, sys
from PIL import Image
files = sorted(glob.glob(f'{sys.argv[1]}/z*.png'))
sheet = Image.new('RGB', (4 * 384, (len(files) + 3) // 4 * 216))
for i, file in enumerate(files):
    sheet.paste(Image.open(file).convert('RGB').resize((384, 216)), (i % 4 * 384, i // 4 * 216))
sheet.save(f'{sys.argv[1]}/sheet.png')
PY
```

## 10. Committing: the gate, step by step

`.githooks/pre-commit` runs `node tools/claude-hooks/require-review.js || exit 1`, then `npm run check`
(8 to 10 minutes). `.claude/settings.json` adds: PreToolUse `tools/claude-hooks/commit-gate.js` on every
Bash/Edit/Write (refuses `--no-verify`, `-n`, a `core.hooksPath` of one's own, a commit while the hook
files have unstaged edits, `git revert`/`cherry-pick` without `--no-commit`, `git am`, writes into the
review records, `gh api` writes of code); PostToolUse `review-comments.js` (lists every comment an edit or
commit added, for the why-only rule); SubagentStop `record-review.js` on `guideline-reviewer`.

1. Once per worktree: `git config --worktree core.hooksPath .githooks` (section 0.2). Check with
   `git config --get core.hooksPath` = `.githooks`.
2. Run what the hook will run first, so the commit does not fail at minute 9: the shell set-up of
   section 1, then `npm run check`, or at least lint, `prettier --check` on the touched files and every
   Steel & Dust test.
3. Stage only our own files (`git add <paths>`; never `node_modules`, never another session's).
4. Run the `guideline-reviewer` subagent (Agent tool, `subagent_type: "guideline-reviewer"`,
   `.claude/agents/guideline-reviewer.md`). It runs `git write-tree` itself and `git diff --cached`, checks
   comments (a why only), function layout (blocks, blank lines, variables where first used), one job,
   names, where files live, the test mix, updated recordings, the version; it ends with
   `VERDICT: pass <tree>` or `fail`. The hook writes the verdict to
   `$(git rev-parse --git-common-dir)/claude-review/<tree>` (`/Users/.../fighting-games/.git/claude-review/`);
   nothing else may write there.
5. Fix each finding, stage, run the reviewer again. A pass counts only for exactly the staged tree:
   staging anything more needs a new review.
6. Commit with Node 22 and the real temp folder, no hook flags:
   `unset -f node npm npx; export PATH=/opt/homebrew/opt/node@22/bin:$PATH; hash -r; TMPDIR=/private$TMPDIR git commit -m "..."`
   (message ends with the `Co-Authored-By` line). `require-review.js` acts when `CLAUDECODE` is set (it is
   in Claude Code's shell) and no merge is in progress; then `npm run check` must pass.
7. Merges and rebases need no review; `git merge --squash`, `revert --no-commit`, `cherry-pick
--no-commit` and `git apply --index` results are reviewed like any change.

## 11. When the siblings merge before us

Their diffs append to the same lines we do: `MISSION_SPECS`, `missions.test.js` (count, themes, ambushes,
`at(-n)`), `moves.test.js`, `lake-obstacles.test.js`, `boss-art-pixel-art`, `boss-frames-cut-off`,
`boss-effects-off-grid`, `autopilot.test.js`, `snapshot.js`, `game.json`, `index.html`, `README.md`,
`mission-20-complete.mp3` (both re-voiced it `more`). Resolve "theirs first, ours last", then: our `entry`
to Preah Khan's end door + `Out` (with the morning tint key), counts to twenty-four, `at(-n)` again, clips
`24 last` and `23 more`, Preah Khan's own "is the last road" line and boss run re-recorded, our two runs
re-recorded, every other fixture unchanged, version one minor over the merged one.
