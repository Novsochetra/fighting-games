# The new sanctuary and the stone horses (from "Neak Pean island", 00:08)

- `chatgpt/rework/il-sanctuary.png` is good and is in the Island now. `il-sanctuary-2.png` is weaker (harder outlines, a row of equal petals): not used.
- `chatgpt/rework/il-horse.png`: left the larger statue on its whole plinth (yours, Pools), right the smaller one on the broken plinth (mine, in the Island now).
- The squares of both paintings drift by half a square from one side to the other. Pixelize at a fixed width loses eyes and jaws there. `scripts/np_even.py` finds each square: `even('il-sanctuary', 219)`, `even('il-horse', 126)`; the number is how many pixels
  the whole painting becomes across. For a smaller sanctuary give a smaller number, look at the heads, and try two or three numbers next to it.
- The Island's tone: `np_zone_island_temple.py` (`noon`: `SUN`, `OPEN`) and `np_zone_island_horse.py` (`OCHRE`: brown ochre, with only 0.13 of air).
