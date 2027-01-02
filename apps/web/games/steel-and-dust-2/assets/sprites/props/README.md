# Prop sprites

The pieces set on a painted road, one PNG per kind in `src/data/prop-sprites.js`, drawn at half
scale like the fighters; `feetX`, `feetY` is the pixel set on the road.

Every road but Ta Prohm's and Preah Vihear's ends at a door in `doors/` (`src/data/door-sprites.js`): a building
seen three-quarters on from the left, steps rising from the road to a black doorway in its left
wall, which faces them and stands open, and its long wall turning away to the right with no door in
it. The hero climbs the steps and runs straight into the doorway, fading into the dark, and
the next road starts on the same building turned round (`<name>-out.png`), which the hero comes out
of and down. Each door's `opening` marks its doorway in its pixels, its sill on the porch, and
`steps` the columns its steps climb, from the road to the porch; measure them again when a door is
redrawn. `tools/side_doors.py` cuts them from Krea paintings (`concepts/stages/side-doors/`) and
prints those numbers. Phnom Da's tower is
taken apart and built again shorter, so the whole of it stands on the screen round a doorway of the
usual height, by `concepts/stages/phnom-da/scripts/pd_door.py`. Sambor Prei Kuk's is cut from a painting of its
own batch (`OWN_PAINTINGS`), its indigo turned to the terrace's slate by
`concepts/stages/sambor-prei-kuk/scripts/sp_zone_terrace_slate.py`.

A wall the hero smashes and its broken sprite must stay the same width, as the broken one is drawn
over the same columns when it is smashed.

| Sprite | Where | `feetX`, `feetY` | Made with |
| --- | --- | --- | --- |
| `doors/tonle-sap.png`, `tonle-sap-out.png` | closes the Tonle Sap, on the bank behind the boss's screen; the twin turned round, for the Kulen road | 286 | the ChatGPT painting `way-out` put on the game's pixels in Pixelize, laid at two sprite pixels a world pixel: a round hatch in a torn piece of the ship's hull, its door swung open to the right. Its lamp is a light of the pool's scene, so the picture itself is unlit |
| `doors/neak-pean.png`, `neak-pean-out.png` | closes Neak Pean, on the Island's step down; the twin turned round, for the road after it | 95, 206 | the ChatGPT painting `i-gate`: the old laterite gate with its sandstone frame, garland and hanging lamp, cut by `concepts/stages/neak-pean/scripts/np_door.py`, the lake seen through its doorway |
| `doors/banteay-chhmar.png`, `-out.png`, `-gate.png` | the west gate, closes Banteay Chhmar; the twin turned round; nine frames of its doorway opening | feetY 191, 114 wide (`src/data/doors.js`) | the ChatGPT painting `west-gate`, cut by `concepts/stages/banteay-chhmar/scripts/bc_door.py` |
| `doors/phnom-banan.png`, `phnom-banan-out.png` | closes Phnom Banan, on the Five Towers' paving; the twin turned round, for the road after it | 105, 249 | Krea, `pb-door-end-b`: the gate tower on its plinth, put on the game's pixels at two a world pixel and cut by `concepts/stages/phnom-banan/scripts/pb_door.py`: its jambs lengthened to a doorway 74 sprite pixels tall, courses taken out of its tiers and plinth so it stands under the screen's top, lit for the evening (blue-teal shade, a gold rim from the left), and dressed pixel by pixel with a lamp far inside, turned balusters in its window, a standing lamp, moss, creepers and dry grass. The game lights the standing lamp and the doorway once the boss has yielded (`pb_door_fx.py`) |
| `doors/banteay-srei-dawn.png`, `-out.png` | the small rose gate, its doorway in the side wall, closes Banteay Srei at dawn on the central platform; the twin turned round | 87, 219 | ChatGPT's painting, cut by `concepts/stages/banteay-srei-28/scripts/road_gates.py` through Pixelize |
| `doors/banteay-srei-village.png`, `-out.png` | the village's thatched gate, its doorway in the side wall, the way in of the same road | 103, 199 | the same script |
