# Prop sprites

The pieces set on a painted road, one PNG per kind in `src/data/prop-sprites.js`, drawn at half
scale like the fighters; `feetX`, `feetY` is the pixel set on the road.

Every road but the Tonle Sap's ends at a door in `doors/` (`src/data/door-sprites.js`): a building
seen three-quarters on from the left, steps rising from the road to a black doorway in its left
wall, which faces them and stands open, and its long wall turning away to the right with no door in
it. The hero climbs the steps and runs straight into the doorway, fading into the dark, and
the next road starts on the same building turned round (`<name>-out.png`), which the hero comes out
of and down. Each door's `opening` marks its doorway in its pixels, its sill on the porch, and
`steps` the columns its steps climb, from the road to the porch; measure them again when a door is
redrawn. `tools/side_doors.py` cuts them from Krea paintings (`concepts/stages/side-doors/`) and
prints those numbers; the Bayon's twin is also drawn in the Tonle Sap's night. Phnom Da's tower is
taken apart and built again shorter, so the whole of it stands on the screen round a doorway of the
usual height, by `concepts/stages/phnom-da/scripts/pd_door.py`. Sambor Prei Kuk's is cut from a painting of its
own batch (`OWN_PAINTINGS`), its indigo turned to the terrace's slate by
`concepts/stages/sambor-prei-kuk/scripts/sp_zone_terrace_slate.py`.

The Tonle Sap closes on the gate tower over Croc's Pool, which stands whole on screen at its end
until the hero smashes its door in, goes up its sill's step and in behind its far jamb; the Kulen
road starts on it burst in, its left edge on the road's edge. A tower and its broken sprite must stay
the same width, as the broken one is drawn over the same columns when the door is smashed.

| Sprite | Where | `feetX`, `feetY` | Made with |
| --- | --- | --- | --- |
| `pool-door.png` | closes Tonle Sap, at the end of Croc's Pool | 20, 383 | Krea on the RunPod pod, `r8b-door-side-s2808` (`concepts/stages/tonle-sap/scripts/batch22.json`): a Khmer gate tower seen from the side, its door in a porch turned to the hero over one low step, cut by `tools/tonle_sap_round8.py` at 0.44 through the plinth's top course, so it stands on its own stone down to the water, and folded and tinted to the night by `tools/pool_door.py`, which runs its right edge on 8 pixels past the stage's end, mirrored (`bleed`), so a shake never bares the sky beside it. It is 192 screen pixels tall above the road, so its top, which Krea painted off the picture's edge, rises past the screen's top. The hero strikes it at the door's jamb (`face` 56), not at the step's end, and goes up its sill's step and in behind its far jamb (`side`) |
| `pool-door-broken.png` | the same door burst in | 20, 383 | Built by `tools/pool_door.py` from `pool-door.png`'s own pixels: the leaves between the jambs turned to the doorway's darkest colour, splintered stubs left at each jamb and a few lit plank ends thrown on the step, the stone untouched, so it stands on the same pixels when drawn over the whole one |
| `doors/neak-pean.png`, `neak-pean-out.png` | closes Neak Pean, on the Island's step down; the twin turned round, for the road after it | 95, 206 | the ChatGPT painting `i-gate`: the old laterite gate with its sandstone frame, garland and hanging lamp, cut by `concepts/stages/neak-pean/scripts/np_door.py`, the lake seen through its doorway |
| `doors/banteay-chhmar.png`, `-out.png`, `-gate.png` | the west gate, closes Banteay Chhmar; the twin turned round; nine frames of its doorway opening | feetY 191, 114 wide (`src/data/doors.js`) | the ChatGPT painting `west-gate`, cut by `concepts/stages/banteay-chhmar/scripts/bc_door.py` |
| `doors/phnom-banan.png`, `phnom-banan-out.png` | closes Phnom Banan, on the Five Towers' paving; the twin turned round, for the road after it | 105, 249 | Krea, `pb-door-end-b`: the gate tower on its plinth, put on the game's pixels at two a world pixel and cut by `concepts/stages/phnom-banan/scripts/pb_door.py`: its jambs lengthened to a doorway 74 sprite pixels tall, courses taken out of its tiers and plinth so it stands under the screen's top, lit for the evening (blue-teal shade, a gold rim from the left), and dressed pixel by pixel with a lamp far inside, turned balusters in its window, a standing lamp, moss, creepers and dry grass. The game lights the standing lamp and the doorway once the boss has yielded (`pb_door_fx.py`) |
| `doors/banteay-srei-dawn.png`, `-out.png` | the small rose gate, its doorway in the side wall, closes Banteay Srei at dawn on the central platform; the twin turned round | 87, 219 | ChatGPT's painting, cut by `concepts/stages/banteay-srei-28/scripts/road_gates.py` through Pixelize |
| `doors/banteay-srei-village.png`, `-out.png` | the village's thatched gate, its doorway in the side wall, the way in of the same road | 103, 199 | the same script |
