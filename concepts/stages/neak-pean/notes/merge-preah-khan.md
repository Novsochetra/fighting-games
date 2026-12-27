# How a later mission joins: Preah Khan behind Neak Pean, as the worked example

Preah Khan is the fifth and last mission for players, index 24 of all, behind Neak Pean. The join is done; this note keeps what it taught, for whoever joins the
next one. Paths are under `apps/web/games/steel-and-dust-2/`. Missions are found by their theme, never by a number.

## The order, step by step

| What                                                    | How it stands, and what a new mission does                                                                                                                                                                                   |
| ------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `src/data/missions/index.js`                            | A new mission goes to the END of `MISSION_SPECS`. Never between two others: saved runs hold the index                                                                                                                        |
| `src/data/missions/road.js`                             | `RELEASED` is the order players get, by theme: `phnomDa`, `samborPreiKuk`, `bengMealea`, `neakPean`, `preahKhan`. A mission that is not finished stays out of it and is open in the map tour alone                           |
| `game.json`, `index.html`, `README.md`                  | `leaderboard.missions` is 5, and the texts name the roads. They change in the same commit as `RELEASED`                                                                                                                      |
| the spec's `entry`                                      | the end door of the mission before it: Preah Khan's is `neakPeanDoorOut`. Look at the first screen: that door has never stood at the start of a road                                                                         |
| `test/unit/data/mission-order.test.js`                  | one more line, theme and index                                                                                                                                                                                               |
| `assets/audio/announcer/mission-<n>-start`, `-complete` | `<n>` counts from 1 over all missions: `mission-24-*` are Neak Pean's, `mission-25-*` Preah Khan's. Only the map tour plays them, as players hear the place on their own road                                                |
| `src/data/road-sheets.js`                               | the sheets that one road alone draws, by theme. They load near that road. Leave out what other roads draw too, and every door                                                                                                |
| `test/regression/fixtures/`                             | record the new mission's own runs (`scenario-preahKhan.json`, `scenario-preahKhanTemple.json`, `scenario-krut.json`): health and loot follow the index. No other recording may change; if one does, the join broke that road |
| the version in the root `package.json`                  | a new mission is minor, over the version of the branch it joins at that hour                                                                                                                                                 |

The spec files keep the number they were begun under (`23-preah-khan-*.js`). It means nothing.

## Two limits a new mission may run into

- `test/regression/bugs/enemy-sheets-per-mission.test.js`: a run holds the enemy sheets of its own road and of the next one, 26 MB at the most. Neak Pean's road with
  Krut behind it takes 25.5.
- `test/regression/bugs/enemy-sheet-memory.test.js`: all enemy sheets together, 96 MB at the most. A new boss with a large sheet goes over it. Make the sheet smaller
  first (fewer frames, no empty margin), then raise the limit in the same commit and say why.

## Where two missions had one name for two things

Two branches that grow side by side invent the same words. These were the clashes, and how they stand now:

| Name                            | Now                                                                                                                    |
| ------------------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| `density` and `finer` of a boat | `finer` is Neak Pean's (a picture finer than the world), `density` counts sheet pixels                                 |
| `brains/enemy/turns.js`         | whose turn it is to strike; `pass-turn.js` is a raider who lets another go first                                       |
| `mayStrike`, `helperMayStrike`  | the first in `turns.js`, the second in `bosses/helpers.js`; the second is asked first, as it counts ticks              |
| `heroToFight`                   | one feature for `crew` and `raidersFindAWay`                                                                           |
| `drawHullLaps`, `drawRaftLaps`  | Neak Pean's hulls, Preah Khan's rope raft                                                                              |
| `drawRoadCrates`                | one, in `src/render/road-crates.js`                                                                                    |
| `crate` of a zone               | where its ration lies; `crate: -117` on Preah Khan's wall lies before the zone                                         |
| a boss who does not die         | `yields.from` says when it begins: `'start'` for Krut, `'falseNagaStops'` for the False Naga                           |
| a boss's health held at a line  | one feature, `src/sim/bosses/held.js`                                                                                  |
| `fxStyle`                       | each style needs its line in `shockwaves.js`, or the waves turn into broken rock                                       |
| `ai.place`, `ai.waited`         | two things each. They never meet, as no road has both `crew` and `raidersApart`; a road that wants both must part them |

## How to do it without losing anything

1. Merge in a copy first. Where both sides added lines, both stay, the older mission's first.
2. Then look through the files that show no clash and still need both sides: `zone-extras.js`, `boss-bar.js`, `draw-in-front.js`, `ride-riders.js`, `boat-pictures.js`,
   `lake-prop-sets.js`, `doors-new-roads.js`, `mission-ambushes.test.js`, `enemy-strips.test.js`.
3. Pictures and sounds must be in the joined tree byte for byte. A clip or a sheet that both sides changed is chosen by hand.
4. Prove it: the recorded runs of every older mission are equal, then `npm run check`.
5. Play it: from "Continue" on the mission before, through its boss, the gate, the first screen of the new one, to its boss and "All clear". Then once on a real phone:
   a run on the mission before asks ahead for the new one's sheets.
