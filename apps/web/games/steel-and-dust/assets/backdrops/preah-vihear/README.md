# Preah Vihear backdrops

Mission 16, the mountain temple at the end of the day, always climbing toward a sun on the right that
sinks redder zone by zone. Cut from the Krea-2 paintings in `~/ComfyUI-Shared/output/preah-vihear/`
(kept off the repository) by `concepts/stages/preah-vihear/scripts/export_game.py`, to the build spec
in `concepts/stages/preah-vihear/build-spec.md`:

```sh
~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 concepts/stages/preah-vihear/scripts/export_game.py apps/web/games/steel-and-dust
```

Every file is folded toward the build spec's ramps (slate shadow, sandstone, laterite, light, sunset,
dry growth, timber); anything near the hero's green turns to dry olive, and nothing pink survives the
key.

| File | Size | What it is |
| --- | --- | --- |
| `back-foot.png` | 504×216 | the Cliff Foot's sky: the escarpment across it, the temple a speck on its rim (`pv-sky-foot`) |
| `back-ridge.png` | 504×216 | the golden-hour sky of the Gate Stairs and the Naga Causeway (`pv-sky-ridge`) |
| `back-edge.png` | 504×216 | the sunset over the sea of clouds (`pv-sky-edge`), hazed pale in rows 96–140, turned so the sun sets over the lip |
| `foot-far.png` | 780×216 | the far forest from `pv-foot-far`'s lower right, three depths of dry crowns cut along the line where they meet the paler trees, hazed toward a pale sand |
| `foot-mid.png`, `foot-near.png`, `foot-front.png` | | kapok, tall tree, boulder stack and nest tree, their lower half hazed pale; the shelter, shrine boulder and bamboo; grass, boulders and a stone post with a 1 px rim of the light |
| `stairs-far.png`, `stairs-mid.png`, `stairs-front.png` | | the ridge with its gates climbing right, sinking as the hero climbs; the ruined halls; posts, grass, a log and a boulder, a frangipani bough in the top left |
| `stairs-pillars.png` | 1800×216 | the first gate's two dark pillar stumps passing before the fight at parallax 1.2 |
| `causeway-far.png`, `-mid.png`, `-near.png`, `-front.png` | | the far ridge as a low band with the upper temple's gallery; the gallery and towers; naga fragments, posts and a wind-bent tree; a naga head, grass and shrubs |
| `clouds-far.png`, `clouds-near.png` | 504×216 | the sea of clouds along the foot of the Cliff Edge's view |
| `edge-front.png` | 384×216 | dark boulders and bent grass under the arena's left |
| `kit-pv-foot.png` … `kit-pv-edge.png` | 128×128 | the four tile kits: top, fill, deep, caps, faces and inner corners, underside, what hangs, treads and ledges, back wall (`concepts/.../scripts/tiles.py`); the Cliff Foot's second course and deep rows are quieter and darker in the atlas itself |
| `shaft-cliff-low.png`, `shaft-cliff-mid.png`, `shaft-cliff-high.png` | 384×440 | the cliff the basket rides up at the scale of every other layer, the open air on its left: each plate's ragged edge with `pv-shaft-cliff-wall` behind it to the right edge, the middle the wall alone; owls, a honeycomb, a lamp niche and a swallow nest in it; the upper two fade in over their lowest 12 rows |
| `ride-hawk.png`, `ride-swifts.png`, `ride-mist.png` | 30×27, 130×80, 384×120 | the hawk sailing down the open air, the burst of swifts and the mist band the basket passes (`scripts/ride_life.py`) |
| `ride-vista.png` | 384×125 | the plain far below the basket |
| `basket.png` | 100×102 | the raiders' rope basket; its floor is row 88 |
| `cliff-rim.png` | 300×131 | the cliff's rim the basket arrives at, its grass line on row 74 |
| `dock-wall.png` | 384×370 | the low cliff without its trees, standing behind the Cliff Foot's dock |
| `shaft-wall.png`, `shaft-wall-mid.png`, `shaft-wall-high.png` | 384×440 | the great wall of the top terrace at the same scale, its corner at 288; the middle stretch upside down |
| `shaft-tower-left.png`, `shaft-tower-right.png`, `shaft-posts-near.png` | 50×241, 50×233, 40×177 | the scaffold's two towers behind the deck, and one frame column before it |
| `scaffold-lift.png` | 96×64 | the timber lift's deck; the walk line is row 55 |
| `scaffold-head.png` | 304×185 | the winch house, the gangway and the terrace's paving, its paving on row 75 |
| `wisps-foot.png`, `wisps-ridge.png` | 504×216 | long cloud wisps that drift across the Cliff Foot's and the ridge's skies (`ride_life.py`) |
| `decks/` | | the decks walked on that are not stone: the chained plank decks, the rope bridge's halves, the trestle (`causeway_pieces.py`) |
| `dress/` | | the set pieces behind the fighters (`pieces.py`, `causeway_pieces.py`, `stairs_body.py`) and the kit's dressing (`dressing.py`): among them the naga rail and its ends, the kites, the terraces' buttresses, carved blocks and niches, the grass tufts' frames (straw, and dark on the Cliff Edge), the saffron cloth's frames, the hawk's wingbeats and the scaffold's wall |
| `glow-halo.png` | | a copy of the Tonle Sap's |

Never used: `pv-life-cloth`, `pv-ramps`, `pv-card`, the first `pv-scaffold-head`, `pv-shaft-scaffold`
and `pv-foot-boulders` (the `-fix` redos replace them), the hide stretched on a frame of
`pv-tile-story-raiders` (it reads as a blank sign) and the bamboo pole of `pv-causeway-near` (it
reads as a flagpole).
