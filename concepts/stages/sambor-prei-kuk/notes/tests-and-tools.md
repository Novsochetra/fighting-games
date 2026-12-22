# Tests, lists and tools for a mission after Banteay Srei

Read at HEAD `745beed1` (v1.28.7, 20 missions, Banteay Srei last). Game paths are from
`apps/web/games/steel-and-dust-2/` (`G`). What was checked by running it is marked **[run]**: a stub mission 21
was put in a clean copy of the repo and every game test was run on it.

## 0. The surprises

1. **The Bayon must be the longest road** (`G/test/unit/data/missions.test.js:216`, 7476 px). A zone costs its
   screens x 384 plus 300 px of road in front. Eight zones come to about 9840 px, so this rule has to be rewritten
   (say "longest of the first twelve"); it is a test only, nothing in the engine needs it.
2. **Enemy sheets have about 5 MB left for the whole game**: 58.7 MB of the 64 MB that
   `G/test/regression/bugs/enemy-sheet-memory.test.js:14` allows, unpacked, and Phnom Da eats from the same rest. The
   tiger's sheet (`khla`) alone is 6.4 MB. See section 4.
3. **Every enemy type must stand in a wave**, and **every `boss: true` type must be some road's `boss`**
   (`missions.test.js:149-160`). A second lion with `boss: true`, or a helper kind that is only summoned, fails. See
   section 3.
4. **A loose module fails the arcade's build test.** A `.js` under `G/src/` that no entry reaches is left unbundled, and
   `apps/web/arcade/test/integration/build-steps/bundle-game.test.js` ("leaves the modules out") fails **[run]**.
5. **Banteay Srei stops being the last road**: its recorded boss run changes from "All clear" to "Mission complete", its
   spoken clear call loses "All clear!", its hero now walks out of its door, and `pheh-kit.test.js:46` says it is last.
6. `package.json` "version", `game.json` `leaderboard.missions` and the announcer clips are the three
   places a person forgets; the last two have a test, the version has none.

## 1. Every place that changes

### 1a. The mission's own entries in shared files (one or two lines each)

| File at HEAD                                    | What                                                                                                                                           |
| ----------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| `src/data/missions/index.js:21`, `:44`          | import from `./specs/22-sambor-prei-kuk.js`; entry last in `MISSION_SPECS`. **Order here is the order of the game**                            |
| `src/art/painted-themes/index.js:16`, `:44`     | import (alphabetical), `samborPreiKuk: SAMBOR_PREI_KUK`                                                                                        |
| `src/data/backdrops/index.js:16`, `:51`         | the same                                                                                                                                       |
| `src/data/doors.js:139-148`                     | `samborPreiKukDoor: { file, width, feetY, opening: [left, top, right, bottom], steps: [foot, head], shownPast? }`, in picture px (2 a road px) |
| `assets/sprites/props/doors/`                   | `sambor-prei-kuk.png` and `sambor-prei-kuk-out.png` (the turned one); `door-sprites.js` makes `samborPreiKukDoor` and `samborPreiKukDoorOut`   |
| `src/data/door-sprites.js:50-56`                | only for an entry door in another light: `<kind>NightOut`, `MistOut`, `DuskOut` or `DawnOut`                                                   |
| `src/data/missions/props-layout.js:11-16`       | `ENTRY_LIGHTS`: the spec's `entryAtNight`, `entryInMist`, `entryAtDusk`, `entryAtDawn`. A noon or gold one is a new key                        |
| `src/data/enemies/enemy-types.js:17-33`         | spread of the new `types/*.js` file                                                                                                            |
| `src/data/enemies/enemy-sprites.js:78-92`       | a `sheet('<file>.png', 'idle 4, walk 8, attack 9/5, hurt 4, ko 9')` for each new sprite id                                                     |
| `src/data/enemies/atlas/index.js:50-55`         | the sprite id's packed atlas (or the atlas of the sheet it is a recolour of)                                                                   |
| `src/data/enemies/enemy-moves.js:18`, `:43`     | a boss's or raider's own moves                                                                                                                 |
| `src/data/enemies/boss-kits/index.js:15`, `:42` | boss kind to kit                                                                                                                               |
| `src/art/boss-colors.js:22`                     | `singha: { dim, title, ring }`; **without it the first ultimate crashes** in `src/sim/bosses/announce.js:15` **[run]**                         |
| `src/audio/live/live-sounds.js`                 | a new sound family, also named in `test/unit/audio/live-sounds.test.js`                                                                        |
| `src/art/wall-debris.js:3`                      | only if the road ends on a wall that is smashed; a door that stands open needs none                                                            |
| `assets/audio/announcer/`                       | `mission-NN-start.mp3`, `mission-NN-complete.mp3`; see 1c                                                                                      |

Nothing to do for these, which count `MISSIONS` themselves: title and clear cards ("Mission N", "All clear"), summary,
wipe, music, credits, share text (`src/ui/share/share-text.js:10,22`), saved run (`src/data/saved-run.js:9`), device
board (`src/data/leaderboard.js:27`), online board (`src/online/read-board.js:18`), preload of the next road
(`src/render/scene/backdrop.js:60`), boss health (+4% a mission by index), tour and tour editor (their lists come from
`MISSION_SPECS`; `dev/tour/src/panel.js:5` only picks which mission is selected at first), the offline download (it
lists every file of the game folder but `*.md`, `dev/`, screenshots, social and trailer art).

### 1b. Words and numbers a player sees

| File                                                        | What                                                                                                                     |
| ----------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------ |
| `game.json:5` (description), `:26` (`leaderboard.missions`) | "twenty painted missions"; "Banteay Srei for the last fight"; "twenty-six kinds of raiders"; `"missions": 20`            |
| `index.html:18`, `:26`                                      | meta description and `og:description`: the count, and the road's end                                                     |
| `README.md:110`                                             | "Twenty missions, one long road": the count, "ends at **Banteay Srei**", a sentence for us (one line of 6700 characters) |
| `docs/architecture.md:1370`                                 | "The game is twenty missions"; describe engine options we add in the same part                                           |
| root `package.json`, `package-lock.json`                    | `npm version minor --no-git-tag-version`. Phnom Da also raises a minor, so ours is one more than what is on the branch   |

The arcade itself (`apps/web/arcade/`), `sitemap.xml` and the root `README.md` name no mission: nothing to change.

The server reads `leaderboard.missions` (1 to 99, `apps/server/src/catalog/leaderboard-rules.js:6,42`). A cleared run
must have reached exactly that number (`apps/server/src/leaderboard/read-score.js:42`), so a player on an old cached copy of the game who
clears mission 20 after the deploy has the post refused. That was so for each mission before.

### 1c. Announcer

`test/unit/data/announcer-calls.test.js:20` wants exactly two MP3s a mission, no other file there, each 4 to 60 KB. The
stand-ins are macOS `say`:

```sh
~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 \
  concepts/stages/koh-rong/scripts/announcer_say.py 21 twenty-one last   # "... Complete! All clear!"
  # and `20 twenty more` again, so mission 20 no longer says "All clear!"
```

`last` or `more` is that script's third word; Bokor's older copy always says "All clear!". Clips are named by **number**: when Phnom Da takes 21, ours are
made again as 22 (the number is spoken). No test hears a wrong "All clear!"; check it by hand.

### 1d. Tests that must change (each failed with the stub **[run]**, or is a list of names)

| Test                                                                          | What to change                                                                                                              |
| ----------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| `test/unit/data/missions.test.js:23-26`                                       | the count, twice, and the words                                                                                             |
| same `:48-59`                                                                 | `'samborPreiKuk'` at the end of the themes                                                                                  |
| same `:76-98`                                                                 | `...Array(n).fill(['Sambor Prei Kuk', 'hide'])`, one per ambush wave, in road order (`'boat'` waves of the raft too)        |
| same `:162-169`                                                               | every `MISSIONS.at(-n).boss` moves by one; ours is `at(-1)`                                                                 |
| same `:216`                                                                   | the Bayon as the longest road                                                                                               |
| `test/unit/data/catalog-entry.test.js:14`                                     | nothing; it checks `game.json`                                                                                              |
| `test/unit/data/lake-obstacles.test.js:15-24`, `:29`                          | our name among the roads with `breakables`, `fences` or `fallingPlanks`. No road but the lake may have `drift` or `gyro`    |
| `test/unit/data/campfires-layout.test.js:17`                                  | our name in `CAMPS` if a zone has `campfires`                                                                               |
| `test/unit/data/oil-fires-layout.test.js:37`                                  | only if we lay `oilFires` (it counts 3 in the whole game)                                                                   |
| `test/unit/data/moves.test.js:~155-166`                                       | our moves' ids, in the order they are spread                                                                                |
| `test/unit/sim/pheh-kit.test.js:46-49`                                        | "is the last road's own boss": drop the `MISSIONS.length - 1` line                                                          |
| `test/unit/data/moat-rules.test.js:57`                                        | only for plain `moats` of ours (not a `pool`, nor a gap open to the air, nor the lake): it lists them by name               |
| `test/unit/audio/live-sounds.test.js`                                         | the list of live sounds                                                                                                     |
| `test/regression/fixtures/scenario-pheh.json`                                 | record again; see section 2                                                                                                 |
| new: `test/unit/data/sambor-prei-kuk.test.js`                                 | copy `banteay-srei.test.js` (covers, tells, empty covers, the boss)                                                         |
| new: `test/integration/sim/sambor-prei-kuk-route.test.js`                     | copy `banteay-srei-route.test.js` (each zone walked by a player's own keys, each ride, heights, the end door's flat ground) |
| new: `test/support/sambor-prei-kuk-scenario.js`, and `late-scenarios.js:1,16` | the road's run and the boss's run                                                                                           |

A rule that goes over all missions tests ours with no edit. The ones that bite:

- `missions.test.js:130-138`: a sequel road's `entry` is the last road's `endWall` + `Out` (or is listed in `OWN_ENTRY`, `:128`).
- `:111-123`: no ambush in a boss zone; a lock wave (the last of a zone) may only be an ambush by `boat` or `hide`;
  **in a `lake` zone every wave comes by boat, in any other none does**.
- `:177-185`: a mid-boss is never the road's own boss, and has been met on a road before.
- `:187-204`: at most 4 kinds a wave; `wave.at` inside the zone. `:207`: at least one zone of 2 screens. `:219`: rations only.
- `tile-road-rules.test.js`: every surface on the 8 px grid; a lock wave starts on 112 px of level ground; a boss's
  screen is level for 112 px round its middle; `tile` decks are a multiple of 16 wide; a deck is at most 56 px
  above the highest footing within 48 px of it.
- `tile-road-scenes.test.js`: every zone names a scene with a far plate and a kit; every plate, layer, deck and piece is on disk; no piece unlisted.
- `backdrops.test.js:36-45`: themes and backdrops are the same list, each used by a mission; layers are 216 tall and at
  least 256 wide, parallax above 0 and under 1; each ambient effect has colors in the theme and draws something.
- `moat-rules.test.js:41`: a plain moat ends 402 px before the zone's right wall and never lies in a boss zone (a `pool` and a gap in the air are outside this rule).
- `lakes.test.js`, `landings.test.js`, `exits.test.js`, `covers-layout.test.js`, `root-hazards-layout.test.js`: read when you use that field.
- `gate-run.test.js:60-83`: the hero climbs into every road's door but the last's by himself. **Ours is only tested once another road follows it**, so
  test ours in the route test; Banteay Srei's now is, and passes **[run]**.
- `boss-effects-off-grid.test.js`: every boss plays each move of its kit with every draw on whole screen pixels (no
  `rotate`, no fraction). `boss-long-run.test.js` and `enemies.test.js` run every boss and kind.

## 2. Recorded runs (fixtures)

`test/regression/recorded-scenarios.test.js` plays each entry of `SCENARIOS` (`test/support/scenarios.js`, ours come in by
`late-scenarios.js`) with a seeded bot on a recording canvas, and compares with `fixtures/scenario-<key>.json`.

```js
import { MISSIONS } from '../../src/data/missions/index.js';

const CITY = MISSIONS.findIndex((mission) => mission.theme === 'samborPreiKuk');

export const SAMBOR_PREI_KUK_SCENARIO = {
  mission: CITY,
  seed: 2220,
  ticks: 4800,
  sampleEvery: 30,
  renderEvery: 240,
  scheduled: { 600: ['fill'], 1200: ['w3'], 2400: ['w2'], 3000: ['fill'], 3600: ['w4'] },
};

export const SINGHA_SCENARIO = {
  mission: CITY,
  boss: 'singha',
  seed: 2221,
  ticks: 4800,
  sampleEvery: 30,
  renderEvery: 120,
  spawnBossAt: 30,
  scheduled: { 600: ['fill'], 1200: ['w2'], 2400: ['w3'], 3600: ['fill'] },
};
```

- `spawnBossAt` puts the boss at the **start of the road** (`spawnEnemy`), not in his zone: a boss that needs his
  terrace, plinths or a partner must stand it, or have a run that starts in his zone.
- `scheduled` keys: `fill` (ULT bar), `w1` to `w4` (weapons), `mute`, `pause`, `debug`.
- Record only yours: `npx vitest run --project regression recorded-scenarios -t "samborPreiKuk|singha|pheh" -u` (about 4 s).
  Without `-t`, `-u` rewrites every run, so a slip in another mission is recorded as right. `git diff --stat -- '*fixtures*'` must then list only our two
  new files and `scenario-pheh.json`.
- `scenario-pheh.json` changes only after the boss falls **[run]**: the first difference is `"banner": "All clear"` to
  `"Mission complete"`; then the clock and HUD, and the hero's walk to the door. Any change before that is a bug of ours.
- A run holds the mission **number** (`"banner": "Mission 21"`, the HUD) and boss health by index (4% a mission), so ours are recorded
  again when Phnom Da comes before us.
- Runs are the same on arm64 and x64 only since the test swaps `sin` and `cos` (`portable-trig.js`). Other `Math` functions
  that round (`exp`, `pow`, `atan2`) in new simulation code can differ in CI: keep to `+ - * /`, `sqrt`, `sin`, `cos`.
- `catalog-entry.test.js:22` reads every fixture: a run may not score more than a third of `maxPointsPerSecond` (1000) a second.
- An engine change for us must leave all the older fixtures as they are: run the whole file with no `-u` (20 s alone).

## 3. Two lions and the lists

- `missions.test.js:160`: number of road bosses = number of types with `boss: true`. `:150`: kinds in waves = all kinds.
  Both failed on this branch's `singhaMoss` when I ran them at 23:18 (45 kinds in waves, 46 types; 21 road bosses, 22 boss types).
- Smallest honest change: keep the partner out of "road bosses", with a field on the type (say `partOf: 'singha'`)
  that both tests leave out: `bossTypes.filter(([, type]) => !type.partOf)`, and the same for `allKinds`. No engine change.
  The other way, one type and the second body made by the boss's own code, keeps both tests as they are.
- `src/data/missions/mission-enemies.js:22-35` decides which sheets a road loads: waves, `reinforcements` and a move's
  `packKind`. A second lion with a sheet of its own that is in none of these pops in as the bare body. If both lions share one sheet, nothing is needed;
  else add the partner there (Phnom Da's branch edits this function too: see 5).

## 4. Budgets

| Budget                                            | Where                                                      | Now                                                              |
| ------------------------------------------------- | ---------------------------------------------------------- | ---------------------------------------------------------------- |
| all enemy sheets unpacked, under 64 MB            | `test/regression/bugs/enemy-sheet-memory.test.js:14`       | **58.7**                                                         |
| each sheet at least 25% painted                   | same `:15`                                                 | pack with `tools/pack_enemy_sheets.py`                           |
| a road's sheets plus the next road's, under 24 MB | `test/regression/bugs/enemy-sheets-per-mission.test.js:12` | 9.1 for Banteay Srei alone; the most is 22.4 (Warden's Fortress) |
| tinted copies, under 2 000 000 px                 | `test/regression/bugs/tint-memory.test.js:64`              | all kinds at once; a very large boss frame counts here           |
| announcer clip                                    | `announcer-calls.test.js`                                  | 4 to 60 KB                                                       |

Unpacked MB is width x height x 4 of the **packed** PNG. Now: `khla` 6.4, `naga` 3.8, `breaker` 2.8, `khanAsh` 2.1, a raider
0.4 to 0.6. Three raiders are about 1.5, so a lion sheet has about 3.5 MB if Phnom Da adds nothing, and it will. Keep both lions on one sheet (a tint or
small overlay for the other), few frames, and tight pieces; else raising the 64 is a decision for the lead: it is a
test's number, and the running game holds only two roads' sheets (under 24).

There is no size test for backdrops. Folders today: Banteay Srei 2.6 MB, Koh Ker 2.8, Koh Rong 3.2, Bokor 3.4; stay near 3 MB, for a player on a phone
waits for the whole road (`missionRoadLoaded`) and an offline save takes the whole game.

## 5. Adding the next mission after this one

- Only `MISSION_SPECS`, `ENEMY_MOVES` and the tests' lists have an order. In `PAINTED_THEMES`, `PAINTED_BACKDROPS`, `DOORS`, `ENEMY_TYPES`,
  `ENEMY_SPRITES`, the atlas, `BOSS_KITS` and `BOSS_ULT_COLORS` it means nothing (ids must differ).
- Find missions by theme, never by number: `MISSIONS.findIndex((one) => one.theme === 'samborPreiKuk')`.
- Its spec's `entry` is `samborPreiKukDoor` + `Out` (`missions.test.js` checks it), with a light key if tinted.
- The counts: `game.json`, `missions.test.js`, `README.md`, `index.html`, `docs/architecture.md`, and `mission-22-complete` without "All clear!".
- The `singha` run is recorded again, since this road is no longer the last ("Mission complete", not "All clear").

## 6. Running tests

```sh
unset -f node npm npx 2>/dev/null; export PATH=/opt/homebrew/opt/node@22/bin:$PATH; export TMPDIR=/private$TMPDIR
```

`TMPDIR` as `/var/...` (a link) breaks three tests of the commit tools. Mac has no `timeout` command. Times are from this Mac while other
agents worked (load 30 to 40); with `VITEST_MAX_WORKERS=2` as well, the short ones take three to four times as long:

| Command                                                                                                | Time  |
| ------------------------------------------------------------------------------------------------------ | ----- |
| `npx vitest run missions.test tile-road lake-obstacles campfires catalog-entry announcer-calls`        | 3 s   |
| `npx vitest run apps/web/games/steel-and-dust-2/test/unit/data` (77 files: every list and layout rule) | 7 s   |
| `npx vitest run sambor` (our own files, any project)                                                   | 2 s   |
| `npx vitest run --project integration sambor-prei-kuk-route gate-run handoff rides boss-long-run`      | 5 s+  |
| `npx vitest run --project regression recorded-scenarios -t "samborPreiKuk\|singha\|pheh"`              | 3 s   |
| `npx vitest run --project regression recorded-scenarios` (36 runs)                                     | 20 s  |
| `npx vitest run apps/web/games/steel-and-dust-2` (758 files, 5077 tests)                               | 110 s |
| `npx vitest run bundle-game` (after adding or renaming a module)                                       | 25 s  |
| `npm run lint` (all; `npx eslint <files>` is 2 s)                                                      | 20 s  |
| `npm test` (1559 files)                                                                                | 6 min |

- A word after `vitest run` matches part of the file's path; `-t` matches part of the test's name.
- On a loaded machine some long simulations pass 5000 ms and fail as **timeouts, not bugs**: `tonle-sap-fish-leaps`, naga-eleven's `camera-jolts` and
  `show-frames`, kit-luy's `same-bill-after-next-door`, `independence`. Those were the only failures of the full run. Run them again alone, or with `--testTimeout 60000`.
- `VITEST_MAX_WORKERS=2` keeps a run small while others work.
- ESLint also covers `concepts/**/*.mjs` (150 lines, 40 a function), and Prettier every `.md`, `.json` and `.mjs` in `concepts/`. Run
  `npx prettier --write concepts/stages/sambor-prei-kuk` before the commit. The `.py` files are free.
- The commit hook runs `npm run check` (lint, format, types, all tests, build), after `tools/claude-hooks/require-review.js`. Allow 8 to 10 minutes.

## 7. Dev server

```sh
PORT=8985 npm run dev        # http://localhost:8985/games/steel-and-dust-2/  and  .../dev/tour/
```

- The port is `PORT` (`apps/server/src/config.js`, default 8765), the host is `HOST` (default 127.0.0.1). This worktree has no
  `.claude/launch.json`; the main checkout's lists one entry a worktree, each `cd <worktree> && PORT=... npm run dev`. There, 8985 is
  the old `tour-editor` entry, which is not running.
- `WebSocket server error: Port 24678 is already in use` is harmless: it is Vite's reload socket, held by the server on 8765. The page
  then does not reload by itself. The game is not built by Vite: its modules are sent as they are on disk, so reload and the change is there.
- Only `npm run dev` serves loose modules, the `packages/`, the tour, `PUT /api/dev/scene` (the tour's editor **writes spec
  files**) and `/api/dev/note` (**makes tickets in the tracker**). Tests of those buttons are not a dry run.
- `node --watch-path` watches only `apps/server/src`.

## 8. The map tour

`/games/steel-and-dust-2/dev/tour/`: the real game in a frame, played by an autopilot. Pick mission, hero, Start; zone buttons and the timeline
seek; P pause, `.` one tick, arrows one screen, N a note (a ticket in tracker SAD), Edit moves pieces and saves them in the spec files.

- `dev/tour/src/start-mission.js` `startMission(handle, index, hero)`: sets `game.checkpoint`, then `act('continueSaved')` and `act('hero-<id>')`.
- `timeline/seek.js` `seekTo(game, mission, x)`: hero on the floor at road `x`, raiders and shots gone, camera on him, zone by `x`.
- `timeline/ride-preview.js` `seekAlong(game, mission, x)`: the same, but an `x` on the 300 px **after a zone with an `exit`** is a point in that ride.
- `time-control.js`: wraps `requestAnimationFrame`, so the game's own loop is paused, stepped or sped up.
- The game's handle is `window.__steelAndDust`: `{ game, act, view(), missions, menus(), audio, gamepad }`.
- The editor finds a mission by its place in `MISSION_SPECS` and a backdrop by its key; it can only save plain literals in files of
  the spec's own folder (`apps/server/src/dev/scene/`). Numbers worked out by a helper such as `col(n)` are not literals: check a save's diff.

## 9. Screenshots: `scripts/shots.mjs`

No tool in the repo did this. Earlier ones were `capture.js` pasted in a browser pane with a small upload server (main checkout,
`concepts/stages/ta-prohm/quality/tools/`, not in git). There is no Puppeteer or Playwright in `node_modules`; this script talks to Chrome over
its DevTools socket with Node 22's own `WebSocket`. It uses `/Applications/Google Chrome.app` with a profile of its own, or the browser in `CHROME`,
as `~/Library/Caches/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-mac-arm64/chrome-headless-shell`.

```sh
S=concepts/stages/sambor-prei-kuk/scripts/shots.mjs
node $S --mission samborPreiKuk --out /tmp/a                          # every zone, a shot a screen, and the rides: about 7 s
node $S --mission samborPreiKuk --at 0:200,3:576 --screens desk       # two places, no phone: 3 s
node $S --mission samborPreiKuk --at 4:1300:1                         # half way down the fall after zone 4 (1152 wide)
node $S --mission samborPreiKuk --at 7:200:400 --foes --frames 6 --step 10   # the boss, 6 frames 10 ticks apart
```

| Option      | Default            | Meaning                                                                                                                                    |
| ----------- | ------------------ | ------------------------------------------------------------------------------------------------------------------------------------------ |
| `--port`    | `8985`             | the running `npm run dev`                                                                                                                  |
| `--mission` | `banteaySrei`      | theme key, or the mission's number                                                                                                         |
| `--at`      | the whole road     | `zone:x` or `zone:x:ticks`, comma between. Zone index from 0; `x` is where the **hero** stands, from the zone's left wall; may be negative |
| `--every`   | `384`              | px between shots with no `--at` (starts at 160)                                                                                            |
| `--ticks`   | `40`               | ticks played before the first frame (60 a second)                                                                                          |
| `--frames`  | `1`                | frames of each place, `--step` (`6`) ticks apart                                                                                           |
| `--foes`    | off                | let the zone's waves and boss come; off, the road is held empty (covers with hidden raiders stay)                                          |
| `--screens` | `desk,phone`       | desk: the canvas; phone: the whole page at 844 x 390, density 2, with the touch controls                                                   |
| `--hero`    | `moss`             | `moss`, `firefly`, `antler`, `blue`, `ember`, `bokator`, `angkor`                                                                          |
| `--out`     | `$TMPDIR/sd-shots` | folder, made if missing; files of the same name are written over                                                                           |

Files: `desk-z<zone>-x<x>-t<ticks>-f<frame>-1x.png` (768 x 432, the canvas's own pixels, 2 a road px), `...-3x.png` (2304 x 1296, no
smoothing) and `phone-z...png` (1688 x 780). Each line printed gives camera x, hero x and y.

- **It is the real game**: its own loop, HUD and renderer, stepped a tick at a time. Every shot starts the road afresh on the same random numbers with the tick count at 0, so two runs give the same bytes **[run]**: a changed PNG is a changed picture.
- A ride is `x` between the zone's width and its width + 300: 1152 to 1452 for three screens. Give it `:1` tick, or it rides on for 40.
- The camera eases after the hero and stops at the zone's walls, as in play. With no `--foes` the arena is the whole zone, not the last wave's locked screen.
- In a lake zone the boats start when the hero comes; `x` past the near bank puts him on a boat and the camera follows it.
- The hero cannot die (his health is filled each tick) but can be knocked about in a `--foes` shot.
- `Gave up waiting for () => run('!!globalThis.shots ...` after 30 s: no server on that port, or a module of the game does not load (open the page and read the console).
- Not covered: a portrait phone, co-op, the state after the boss's fall. For a portrait phone change `SCREENS.phone`.
- Tested on missions 13 and 20, and on this branch's half-built mission.

A contact sheet of the 1x frames:

```sh
~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 - /tmp/a <<'PY'
import glob, sys
from PIL import Image
files = sorted(glob.glob(f'{sys.argv[1]}/desk*1x.png'))
sheet = Image.new('RGB', (4 * 480, (len(files) + 3) // 4 * 270))
for i, file in enumerate(files):
    sheet.paste(Image.open(file).convert('RGB').resize((480, 270)), (i % 4 * 480, i // 4 * 270))
sheet.save(f'{sys.argv[1]}/sheet.png')
PY
```

## 10. What the plan wants that the lists and tests refuse today

| Plan                                                      | Refused by                                           | Smallest change                                                                      |
| --------------------------------------------------------- | ---------------------------------------------------- | ------------------------------------------------------------------------------------ |
| eight zones, about 9800 px                                | `missions.test.js:216`                               | reword that rule; no engine change                                                   |
| a boss of two bodies as two boss types                    | `missions.test.js:150`, `:160`                       | a `partOf` field both tests skip, or one type; section 3                             |
| lions drawn at 256 x 160 each on sheets of their own      | `enemy-sheet-memory.test.js:14`                      | one shared packed sheet of 3 MB or so, or raise the 64                               |
| raiders walking in on the raft's zone                     | `missions.test.js:121` (a `lake` zone: by boat only) | keep all its waves `boatIn`                                                          |
| water in the Ravine's or Dig's last screen or the terrace | `moat-rules.test.js:41` (if laid as `moats`)         | set it further left, or lay it as a `pool` or shallows                               |
| the recorded boss run with plinths and piers              | the bot's boss is spawned at the road's start        | a scenario option that seeks to the boss zone first (`test/support/run-scenario.js`) |
