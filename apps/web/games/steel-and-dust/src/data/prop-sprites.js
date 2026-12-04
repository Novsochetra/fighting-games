import { DOOR_SPRITES } from './door-sprites.js';

// the lake gate that closes the Tonle Sap is a sprite in assets/sprites/props/, drawn at the
// fighters' density; it hangs from its left end, its feet sunk a little into the road so it looks
// planted. The next road's way in is that gate broken open, standing at the start with its left
// edge on the road's edge; the closing gate stands whole on screen at the end of the road, its paint
// (`paintedRight`) up to the screen's edge, both known before its image loads.
// A broken gate's `doorway` is the opening the hero goes through, [left, top, right, bottom] in the
// sprite's own pixels. A gate whose doors hang open (`open`) is too tall to jump: the hero runs on
// through the bay between its posts. Every other road ends at a door (door-sprites.js)
const DOORWAYS = {
  lakeGateBroken: { opening: [28, 40, 80, 112], open: true },
};

const SPRITES = {
  // the raiders' log dam on the river of Lingas: its feet are the middle of its plank deck, which
  // the dam's walkway on the road runs along
  kulenDam: { file: 'kulen-dam.png', width: 182, paintedRight: 181, feetX: 89, feetY: 88 },
  lakeGate: { file: 'lake-gate.png', width: 108, paintedRight: 107, feetX: 90, feetY: 110 },
  lakeGateBroken: {
    file: 'lake-gate-broken.png',
    width: 108,
    paintedRight: 107,
    feetX: 20,
    feetY: 110,
  },
};

export const PROP_SPRITES = {
  ...Object.fromEntries(
    Object.entries(SPRITES).map(([kind, sprite]) => [kind, { ...sprite, doorway: DOORWAYS[kind] }]),
  ),
  ...DOOR_SPRITES,
};
