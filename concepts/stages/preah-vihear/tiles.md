# Preah Vihear (mission 16): tile kits from block sheets

The four kits in the game (`kit-pv-foot`, `kit-pv-stairs`, `kit-pv-cause`, `kit-pv-edge`) were cut
from batch 2's many separate paintings, which came in different hues and stone sizes
(`scripts/tiles.py` relights and repaints them toward one material): the causeway's red laterite
beside blue stone, the stairs' warm tops on grey-blue courses. `scripts/batch-blocks.json` (written by
`scripts/pv_blocks_batch.py`) paints each kit as one picture, as Koh Ker's block sheets do: a rounded
block cut 3 × 3, a frame for the inside corners, a bar, a small block, the top lip and the underside
fringe, in one palette and the zone's light. The light is from the **right**, as everywhere in this
mission (a sun that sinks redder zone by zone), and what grows is dry: the green is the hero's alone.

| Kit         | Sheet                   | Seeds        |
| ----------- | ----------------------- | ------------ |
| `pv-foot`   | `pv-tile-foot-blocks`   | 16001, 16002 |
| `pv-stairs` | `pv-tile-stairs-blocks` | 16003, 16004 |
| `pv-cause`  | `pv-tile-cause-blocks`  | 16005, 16006 |
| `pv-edge`   | `pv-tile-edge-blocks`   | 16007, 16008 |

Run it as any batch: `COMFY_URL=… python3 scripts/gen.py scripts/batch-blocks.json`, then
`python3 scripts/fetch.py scripts/batch-blocks.json` into `~/ComfyUI-Shared/output/preah-vihear/`.

Before the sheets reach the game, the cutter needs a Preah Vihear copy: Koh Ker's `kk_blocks.py` reads
Koh Ker's ramps and paintings folder. The decks, the stairs' set pieces and the dressing are not tile
kits and stay as they are.
