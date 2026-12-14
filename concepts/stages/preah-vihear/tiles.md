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

The kits in the game are cut from these sheets by `scripts/pv_blocks.py`, which runs Koh Ker's cutter
(`kk_blocks.py`, loaded beside this stage's own `kit_cells` and `ramps` by `scripts/koh_ker_cutter.py`)
with what is this stage's own: its paintings, each kit's depth shade (`tiles.KIT_OPTIONS`) and the
ramps it leans toward (`pv_blocks.KIT_RAMPS`). The fringe row hangs from the kit's own fringe paintings
(`scripts/batch-fringe.json`, `pv-tile-<kit>-fringe` to `-h`) where one hangs. A seed the cutter cannot
read is left out: `pv-tile-cause-blocks-b` has no bar, so the causeway is cut from its first seed alone.
`python3 scripts/pv_blocks.py <kit> <game>/assets/backdrops/preah-vihear` writes one kit;
`scripts/export_game.py` takes them through `tiles.kits()`, and `tiles.py`'s strips stay for a kit
without a sheet. The decks, the stairs' set pieces and the dressing are not tile kits and stay as they
are. The tests are in `scripts/test/` (`python3 -m unittest discover -s test/unit -t test/unit`, and so
on for `integration` and `regression`).
