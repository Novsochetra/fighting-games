# How Neak Pean joins the others as mission 25

The user, 2026-12-22: Neak Pean is mission 25 and must not take the place of Sambor Prei Kuk or any other mission.
Checked that day against the four other worktrees, by file and by a dry-run join (`git merge-file`, nothing written).

| Number | Mission         | Branch                                  | Key        |
| ------ | --------------- | --------------------------------------- | ---------- |
| 21     | Phnom Da        | `claude/phnom-da-9a7b6e`                | `phnomDa`  |
| 22     | Sambor Prei Kuk | `claude/sambor-prei-kuk-c25080`         |            |
| 23     | Preah Khan      | `claude/preah-khan-kampong-svay-ac5eb2` |            |
| 24     | Beng Mealea     | `claude/beng-mealea-f2577c`             |            |
| 25     | Neak Pean       | `claude/neak-pean`                      | `neakPean` |

Join them in that order, Neak Pean last.

## What was found

- Sambor Prei Kuk and Neak Pean add no file of the same name with different content. 60 of 144 shared files are the same
  bytes (the engine both took from Phnom Da); 50 of the others join by themselves; 54 need a hand, as both add a line at the
  same spot. Keep BOTH lines there; never take one side whole.
- With Phnom Da 26 files need a hand, with Preah Khan 45, with Beng Mealea 19.
- Files Neak Pean copied from Phnom Da (`scratchpad/from-pd.json`; `pd-*` pictures, `floods.js`, `flood-*.js`,
  `strip-looks.js`, `strip-rims.js`) have moved on there: take Phnom Da's newest, then put back the few lines that
  `changed-shared-files.md` lists.
- The best scores are saved by name, with no mission number, so a player loses nothing.

## By hand at the join

1. `src/data/missions/index.js`: imports and `MISSION_SPECS` in the order of the table.
   `test/unit/data/mission-order.test.js` fails if a mission stands in another's place, is lost, or shares a number.
2. The announcer's calls are named by number. Every branch has the same `mission-21-*.mp3` ("All clear!" at its end, as each is
   the last on its own). In the joined game 21 to 24 say no "All clear!"; 24's and 25's calls are ready in `../audio/`
   (`np_announcer.py`), 22's and 23's lie with Preah Khan.
3. Counts of missions ("twenty-one") in the game's `README.md`, `game.json`, `index.html` and `docs/architecture.md`: every branch
   says twenty-one; joined it is twenty-five, and the list of places names all.
4. `test/unit/data/missions.test.js` and the regression recordings: written again after the join, as they go by place.
5. The way in: Neak Pean's first door is the one Beng Mealea's road ends at, no longer `banteaySreiDoorOut`.
6. The version: one minor step above what the main road then has.
