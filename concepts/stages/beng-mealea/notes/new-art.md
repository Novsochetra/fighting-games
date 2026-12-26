# The painted look

The mission's owner turned down its first art, which scripts had drawn: stone like cement, wood and
ground plainly made by a program. The layout stayed. Since then every picture of the six zones, the
boss and the animals comes from a painting. The scripts named here only cut, join, scale, match
colours and pack. The older `bm_scene_*` and `bm_props_*` scripts drew what is gone: do not run them,
as they write their old pictures back into the game.

The requests are in `chatgpt/rework-*.md` and the paintings that came back in `chatgpt/rework/`, each
at the game's own scale. `chatgpt/rework/before/` holds the few old pictures that are only recoloured
(the foam and the rings on the water).

## Build order

Run each from the root of the repo as `python3 concepts/stages/beng-mealea/scripts/<name>.py`, and
`tools/painted_boxes.js` with Node after a zone.

- **Naga Causeway**: `bm_new_road`, `bm_new_sky`, `bm_new_far`, `bm_new_things`, `bm_new_goods`,
  `bm_new_ferry`, `bm_new_water`, `bm_new_door`
- **The Moat Crossing**: `bm_new_stones`, `bm_new_quay`, `bm_new_lake` (after `bm_new_sky`),
  `bm_new_afloat`, `bm_new_boats`, `bm_new_foam`
- **The Rubble Field**: `bm_new_field_things`, `bm_new_field`, `bm_new_field_water`, `bm_new_forest`,
  `bm_new_goods`, `bm_new_spans`
- **Gallery Roofs**: `bm_new_roofs_things`, `bm_new_roofs_breaks`, `bm_new_roofs`,
  `bm_new_roofs_water`, `bm_new_field_water`, `bm_new_roofs_view`, `bm_new_roofs_fall`
- **The Passages**: `bm_new_passages`, then its `_view`, `_water`, `_things`, `_gloom`, `_lift` (after
  `_things`) and `_bats`, then `bm_new_goods`
- **The Fallen Sanctuary**: `bm_new_court` (after `bm_new_passages_lift`, whose rope it lays), then its
  `_gate`, `_things`, `_light` and `_view`
- **The Ap**: `bm_new_ap` (see `ap-sheet.md`)
- **The animals**: `bm_new_life`, which copies the painted ones of the neighbouring missions
