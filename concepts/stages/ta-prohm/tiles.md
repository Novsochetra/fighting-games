# Ta Prohm (mission 15): tile kits from block sheets

The Temple Yard's ground no longer comes from this plan: it is cut from a ChatGPT picture
(`chatgpt/prompts.md`), and the other three zones are to follow it.

The four kits in the game (`kit-tpYard`, `kit-tpTunnel`, `kit-tpRoof`, `kit-tpTree`) were cut from
many separate paintings that never agreed: the yard's sandstone tops over red laterite fill and grey
undersides, the court's cream tops over green and teal stone. `scripts/batch-blocks.json` (written by
`scripts/tp_blocks_batch.py`) paints each kit as one picture, as Koh Ker's batch 2 does: a rounded
block cut 3 × 3, a frame for the inside corners, a bar, a small block, the top lip and the underside
fringe, in one palette and the zone's light (late afternoon, from the upper left), the block's
inside quiet and low in contrast so it repeats without showing seams.

| Kit        | Sheet                   | Seeds        |
| ---------- | ----------------------- | ------------ |
| `tpYard`   | `tp-tile-yard-blocks`   | 15001, 15002 |
| `tpTunnel` | `tp-tile-tunnel-blocks` | 15003, 15004 |
| `tpRoof`   | `tp-tile-roof-blocks`   | 15005, 15006 |
| `tpTree`   | `tp-tile-tree-blocks`   | 15007, 15008 |

Run it as any batch: `COMFY_URL=… python3 scripts/gen.py scripts/batch-blocks.json`, then
`python3 scripts/fetch.py scripts/batch-blocks.json` into `~/ComfyUI-Shared/output/ta-prohm/`.

Before the sheets reach the game, the cutter needs a Ta Prohm copy: Koh Ker's `kk_blocks.py` reads
Koh Ker's ramps and paintings folder. The back walls (`back-niches`, `back-roots`, `back-earth`,
`back-gallery`) and the decks are not tile kits and stay as they are.
