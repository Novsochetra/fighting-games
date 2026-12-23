# Beng Mealea: mission 3, and how Preah Khan joins after it

**The user's order (2026-12-23): players get Phnom Da as mission 1, Sambor Prei Kuk as 2, Beng Mealea as 3 and
Preah Khan as 4.** Beng Mealea was finished first, so it took the third place. Nothing of Preah Khan may be lost.
This replaces the order of 2026-12-22, which had Preah Khan third.

Beng Mealea is on the release branch, `steel-and-dust-2`, since 768ca695 (v1.32.0):

```js
export const RELEASED = ['phnomDa', 'samborPreiKuk', 'bengMealea'];
```

In the list of every mission (`MISSIONS`, what the tour opens) it is the 23rd, index 22, and it stays there. Its
spec files carry 24 in their names, from the older order; that number is never shown to a player.

## When Preah Khan joins

Preah Khan's branch does this, over the release branch as it is then.

1. **Order.** `RELEASED` in `src/data/missions/road.js` becomes
   `['phnomDa', 'samborPreiKuk', 'bengMealea', 'preahKhan']`, and `leaderboard.missions` in `game.json` says 4.
   In `src/data/missions/index.js` Preah Khan goes after Beng Mealea, index 23.
2. **Entry door.** Preah Khan's `entry` becomes `'bengMealeaDoorOut'`; the picture is there
   (`beng-mealea-out.png`, 264 wide, feet row 276, doorway `[118, 168, 150, 248]`). Beng Mealea keeps
   `'samborPreiKukDoorOut'`. `missions.test.js` and `props-layout.test.js` hold every road to that. The first
   screen of Preah Khan was dressed for Sambor Prei Kuk's door: look at it again.
3. **Announcer clips.** A clip is named by the place on the road that is open. Players hear the place in `RELEASED`:
   `mission-03-*` for Beng Mealea, `mission-04-*` for Preah Khan. The whole list is heard only in the tour and with
   `?missions=all`: there 23 is Beng Mealea, and Preah Khan becomes 24. `mission-23-start.mp3` and
   `mission-23-complete.mp3` are the same bytes on both branches, so nothing is lost. A rename would not do: 24 has to
   be spoken as "twenty-four". The two clips in `concepts/stages/beng-mealea/announcer/` were voiced for 24: listen
   to them, they may be all it takes. The last clip of the list ends "All clear!", so 23 is then said again without it.
4. **Files both branches changed** are about 140. Take both sides of each, and read also the ones git calls merged.
   `src/sim/stage/posts.js` is not one of them: Beng Mealea left it as released, so Preah Khan's stands.
5. **Recorded runs.** A run draws "Final boss" only for the last mission of the whole list. That is why
   `scenario-singha.json` was recorded again here, and why `scenario-ap.json` changes once a mission stands after ours.
   Preah Khan's branch lets a run name its own road (`road` in `test/support/*-scenario.js`): give that to the Ap's and
   Beng Mealea's runs too, and no later mission changes them. Singha's then says "Final boss" again, as on that branch.
   Preah Khan's own two runs are recorded again, as its boss gets the health of index 23.
6. **Counts in words**: `game.json`, `index.html`, `README.md`, `docs/architecture.md`, `docs/boss-kits.md`, and
   the count in `missions.test.js`.
7. **Lists in tests**, Beng Mealea first, Preah Khan last: `missions.test.js`, `moves.test.js`,
   `lake-obstacles.test.js`, `live-sounds.test.js`, `boss-art-pixel-art`, `boss-frames-cut-off`,
   `boss-effects-off-grid`, `autopilot.test.js`.
8. **Enemy sheets' memory**: a road loads the next road's sheets too, so Beng Mealea's holds Preah Khan's from
   then on. Both limits may have to go up: all roads together (`enemy-sheet-memory.test.js`) and the most of one road
   (`enemy-sheets-per-mission.test.js`).
9. **Version**: one minor step over the release branch on the day of the merge.

## What the join with Sambor Prei Kuk changed in shared parts

- Both missions had grown the same parts, and one of each was kept: letters with a dark edge (`edged`; a mission
  asks for it with `edgedNames`, a boss with `edgedText`), a boss who calls nobody (`fightsAlone`), air drawn
  behind the fighters (the `behind` plane), who waits in the zone ahead of a ride (always seen), stones thrown up,
  posts, and layers laid beside a cut.
- Files that grew past the size limit were split: `doors-new-roads.js`, `strip-play.js`, `downed-animation.js`.
- Crates: a mission's `crate` may name boards of its own (`board`), other colours, or a picture by scene (`sheets`).

## Kept apart on purpose

- Ferries: Phnom Da's roofed ferry, Sambor's pair of brick rafts, Preah Khan's small villagers' raft with a
  rail and a bell; ours is a long open work raft with a pulley post and carved stones roped on it.
- Falls: ours is the only one where the hero falls into a place he has already looked down into.
- Hoists: ours grows darker and quieter as it climbs and ends under the first stars.
