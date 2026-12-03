# Prop sprites

The walls set on a painted road, one PNG per kind in `src/data/prop-sprites.js`, drawn at half
scale like the fighters; `feetX`, `feetY` is the pixel set on the road. A road's closing wall stands
whole on screen at its end until the hero smashes it open to leave the road, and its way in, the last
road's wall broken open, stands at its start with its left edge on the road's edge. A wall and its
broken sprite must stay the same width, as the broken one is drawn over the same columns when the
wall is smashed. Each broken sprite's `doorway` in `src/data/prop-sprites.js` marks, in its pixels,
where the hero goes through: a door's black hole, which the hero steps into and fades into, or a
fence's broken gap, which the hero jumps over; measure it again when a sprite is redrawn. These are
the temple roads' pieces and how they were made.

| Sprite | Where | `feetX`, `feetY` | Made with |
| --- | --- | --- | --- |
| `temple-gate.png` | closes Angkor Wat and the Bayon | 70, 110 | Create Image (Pro) with `palisade.png` as the style image (job `d77cda6b`, first of four candidates): a weathered sandstone wall with an apsara relief and a many-headed stone naga rearing at its left end; it stands whole on screen at the end of the road |
| `warden-gate-broken.png` | Angkor Wat's way in | 20, 202 | Edit (Pro Flash) of `warden-gate.png`, smashed open (job `54db7833`). The towers were kept from the gate and only columns 44-152 (doors, battlements, rubble) taken from the edit; then snapped to the gate's palette, the door planks set back to its red-brown wood, and a little dawn light added from the right (a warm rim on right- and top-facing edges, a wash growing to the right). It stands at the start of the road, whole on screen to the right of its feet |
| `temple-gate-broken.png` | the Bayon's way in | 16, 110 | Edit (Pro) of `temple-gate.png`, smashed open (job `31061809`): the naga, the cornice and the left of the relief wall still stand, the rest lies in blocks at its foot and the breach is see-through. Given a little dusk light (x0.92/0.87/0.96, 0.12 toward `#6a5288`, a warm `#ca7d56` rim on the edges facing the sun to its right). It stands at the start of the road, whole on screen to the right of its feet |
| `pool-door.png` | closes Tonle Sap, at the end of Croc's Pool | 20, 383 | Krea on the RunPod pod, `r8b-door-side-s2808` (`concepts/stages/tonle-sap/scripts/batch22.json`): a Khmer gate tower seen from the side, its door in a porch turned to the hero over one low step, cut by `tools/tonle_sap_round8.py` at 0.44 through the plinth's top course, so it stands on its own stone down to the water, and folded and tinted to the night by `tools/pool_door.py`, which runs its right edge on 8 pixels past the stage's end, mirrored (`bleed`), so a shake never bares the sky beside it. It is 192 screen pixels tall above the road, so its top, which Krea painted off the picture's edge, rises past the screen's top. The hero strikes it at the door's jamb (`face` 56), not at the step's end, and goes up its sill's step and in behind its far jamb (`side`) |
| `pool-door-broken.png` | the same door burst in | 20, 383 | Built by `tools/pool_door.py` from `pool-door.png`'s own pixels: the leaves between the jambs turned to the doorway's darkest colour, splintered stubs left at each jamb and a few lit plank ends thrown on the step, the stone untouched, so it stands on the same pixels when drawn over the whole one |
