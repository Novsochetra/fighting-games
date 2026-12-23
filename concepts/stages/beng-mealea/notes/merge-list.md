# Beng Mealea: what is left to join

**The user's order (2026-12-22, 23:48): in Steel & Dust 2 players get Phnom Da as mission 1, Sambor Prei Kuk
as 2, Preah Khan as 3 and Beng Mealea as 4.**

This branch stands on 54eba618 of `steel-and-dust-2` (v1.31.0: Phnom Da and Sambor Prei Kuk), in the new
game's own folder, `apps/web/games/steel-and-dust-2/`. The first game is as it was. Preah Khan is not on the
release branch yet, so for now Beng Mealea is the third mission players get, right after the lions:

```js
export const RELEASED = ['phnomDa', 'samborPreiKuk', 'bengMealea'];
```

In the list of every mission (`MISSIONS`, what the tour opens) it is the 23rd. Its files carry 24 in their
names, its place once Preah Khan is in; that number is never shown to a player.

## When Preah Khan and Beng Mealea meet

Whichever lands second does this.

1. **Order.** `RELEASED` in `src/data/missions/road.js` becomes
   `['phnomDa', 'samborPreiKuk', 'preahKhan', 'bengMealea']`, and `leaderboard.missions` in `game.json` says 4.
   In `src/data/missions/index.js` Preah Khan goes before Beng Mealea. Nothing in our code or tests writes a
   number: they find the mission by `theme === 'bengMealea'`.
2. **Entry door.** `entry: 'samborPreiKukDoorOut'` in `specs/24-beng-mealea.js` becomes `'preahKhanDoorOut'`,
   and Preah Khan opens on Sambor Prei Kuk's door. `missions.test.js` and `props-layout.test.js` hold every road
   to that. Preah Khan's door is 296 x 264, feet row 263, doorway `[65, 146, 83, 218]`; the first 60 px of our
   bank are dressed for a door of that width. If it looks dark in our morning light, it needs a lighter copy.
3. **Announcer clips. Never overwrite a sister's.** The game names a clip by the place in the list. Ours is
   `mission-23-*` now. With Preah Khan in, its own clips are 23 and ours are 24: they are ready in
   `concepts/stages/beng-mealea/announcer/`. Players hear the clip of the place in `RELEASED`.
4. **Same file, other content.** `src/sim/stage/posts.js` and its test clash with Preah Khan's: compare them
   then. For anything it took from us or from Sambor, the final version on the release branch is the start.
5. **Recorded runs.** `scenario-bengMealea.json` and `scenario-ap.json` are recorded again (another number on
   the banner, more health for the boss). `scenario-singha.json` changed here only because the lions are no longer
   the last boss of the whole list. Every other recording stays as it is.
6. **Counts in words**: `game.json`, `index.html`, `README.md`, `docs/architecture.md`, `docs/boss-kits.md`, and
   the count in `missions.test.js`.
7. **Lists in tests**, Preah Khan first, ours last: `missions.test.js`, `moves.test.js`,
   `lake-obstacles.test.js`, `live-sounds.test.js`, `boss-art-pixel-art`, `boss-frames-cut-off`,
   `boss-effects-off-grid`, `autopilot.test.js`.
8. **Enemy sheets' memory** (`enemy-sheet-memory.test.js`): the limit is 80 MB for every road's sheets together.
   Add Preah Khan's. The limit that counts for a phone is the one per road (24 MB,
   `enemy-sheets-per-mission.test.js`).
9. **Boss health** and loot go by the place in `MISSIONS`: check the length of the Ap's fight once more.
10. **Version**: one minor step over the release branch on the day of the merge.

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
