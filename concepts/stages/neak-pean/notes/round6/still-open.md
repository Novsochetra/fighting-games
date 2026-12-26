# Still open after the cut-in of the last paintings (26 December, 20:25)

Judges' marks of the parts: covers 8, causeway 8.5, pools + conduit + rides 8.5, gallop 8.5, falling water 8. The False Naga is in work (`snake-*.md`).

**Wait for ChatGPT (limit until 23:44):** x-leap-d, x-leap-e, x-end-c (boss; x-slap-d is not needed any more) · cw-sledge-b, o-silt-b, cw-crates-wreck, d-roof-hole, o-creepers-b, g-hat-man-b, g-basket-b (scenery and people).

**Small things without a new painting (one pass after round 6's judges, together with theirs):**

- Edge sluice (0:340, about 388): the water ends in an upright edge on the left; a tuft of weed or a stone of the painting over it. A dark row of 2 px under the beam.
- Causeway weir (2:120): dark painted water inside each arch down to the sill.
- Pools, way in (3:-20): a dark gap of 3 or 4 rows under the cap stone, wet darker stone at both sides.
- Conduit root wall (4:560): the second thread is loose dashes: take a 'thin' bundle or leave it out.
- Edge, small basin (about 0:700): the foam round a hero's legs lies over the stone (render/scene/flood/flood-marks.js is shared: clip for this mission only).
- Dyke left end (0:452 to 508) soft and brown beside the sharp courses.
- A full wave of raiders before the pale feet of the falls: 2:120, 3:-20, 0:340.

**Tests that failed when the parts ended:** neak-pean-scenes-water.test.js (cw-isle-2 is 784 wide, 872 needed; order of the planes in neak-pean-scene-causeway.js: the island's step was changed), neak-pean.test.js (pictures no longer used: cw-gold, ed-spray, pool-fish-gold and maybe more: to S/unused/).

**Settled by the owner (26 December):** the lift net of the Gallop and the folded nets in the canoes stay ("Keep the net").

**Lead, 26 December, 23:05:** an orange rim round the two dark raiders of the Gallop (`kindTints`) was tried in the game: it reads as a sticker, so it is gone from data, code and tests. Raiders get no outline.
`scenario-pheh.json` differs only because Neak Pean now comes after that mission: from its win on ("All clear" became "Mission complete") the run walks into our first zone. Before that point one thing differs: its boss is announced as "Boss" and no longer as "Final boss", as it is no longer the last mission (checked call by call against HEAD). Record it last.
