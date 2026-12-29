# The three raiders through Pixelize: paused 2026-12-28

## Done

- `hanger`, `smoker`, `gongman` and the thrown pot (`fx/smokePot.png`) are made anew, packed and in the game's folders.
  Pixelize makes the pixels and the colours: 48 colours in one run for all poses of a raider, of which the script keeps 16.
  The script then gives grain pixels a neighbour's colour out of those 16.
- Nothing is drawn any more. Every row is a painted pose, cut, turned or moved whole. Frame size, feet point, rows and
  frame counts are as they were. Gone with the drawn parts: swooshes, flashes, dust, wisps, embers and the pot's loose cord.
- Before Pixelize three things are done to the painting: its own outline is made thicker in its own dark colour; the
  hanger's grey far arm and leg go brown; the kerchief's reds (gongman) and the herbs' greens (smoker) become one red and
  one green, else they come out as skin and grey.
- Scripts: `pb_raider_poses.py`, `pb_raider_sheet.py`, `pb_hanger.py`, `pb_smoker.py`, `pb_smoker_pot.py`, `pb_gongman.py`.
  The old part scripts are deleted in the working tree, but still staged: whoever commits must stage the deletions.
  `pb_true_raiders.py` now does only the boat and props. `pb_one_sheet.py` got an `agent` argument.

| sheet    | colours  | lone pixels before | now   | in the game's memory |
| -------- | -------- | ------------------ | ----- | -------------------- |
| hanger   | 16 -> 16 | 0.5 %              | 3.3 % | 0.7 MB               |
| smoker   | 16 -> 16 | 0.7 %              | 3.7 % | 0.6 MB               |
| gongman  | 16 -> 16 | 0.1 %              | 2.1 % | 0.4 MB               |
| smokePot | 14 -> 15 | 1.9 %              | 4.2 % | not measured         |

## Left

1. Watch them in the game (`play.sh`): not done. They were only looked at as sheets.
2. Before/after sheets at 4x, and a look beside the plain bandit: not done. The old sheets are in
   `/private/tmp/claude-501/s/475458786769/scratchpad/backup/raiders/`, which a restart of the Mac can clear.
3. The whole test run once more, alone. The raiders' own tests pass (10 files, run alone at 22:26), but
   `enemy-sheet-memory` is red: 99.7 of 96 MB for all sheets, 100.7 before; the limit was not raised. For the rest: `tools/test.sh` writes one log for all helpers, so its last numbers may be another's.
4. The user has not seen them yet.

## Weak

- The hanger climbs, throws and gets up in poses painted for something else; his somersault is one falling pose turned.
- The smoker and gongman get up from the falling pose set on the ground; both walks are four poses, each shown twice.
- Paintings to order: hanger hand over hand on the rope, tucked ball, throwing and hauling the rope, on one knee; smoker
  with the fan half raised, on hands and knees; gongman's blow with the gong held aside, and getting up.
