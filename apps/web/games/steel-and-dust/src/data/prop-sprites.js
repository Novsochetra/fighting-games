import { DOOR_SPRITES } from './door-sprites.js';

// the tower over the pool that closes the Tonle Sap is a sprite in assets/sprites/props/, drawn at
// the fighters' density; it hangs from its left end, its feet sunk a little into the road so it looks
// planted. The next road's way in is that tower broken open, standing at the start with its left
// edge on the road's edge; the closing tower stands whole on screen at the end of the road, its
// paint (`paintedRight`) up to the screen's edge, both known before its image loads.
// A broken wall's `doorway` is the opening the hero goes through, [left, top, right, bottom] in the
// sprite's own pixels, a black hole painted in it (`dark`) the hero steps into and fades in. A door
// seen from the side (`side`) is up its sill's step from the road, and the hero goes in behind its
// far jamb. Ta Prohm ends at a doorway its roots sealed, which they open once its boss sleeps,
// Preah Vihear at the cliff's edge, and every other road at a door (door-sprites.js)
const DOORWAYS = {
  poolDoorBroken: { opening: [64, 240, 89, 364], dark: true, side: true },
  tpDoorBroken: { opening: [40, 86, 82, 164] },
  pvOpenEdgeBroken: { opening: [58, 83, 96, 187] },
};

// a wall whose door stands back from its left edge (the pool's tower, its door in a porch over a
// low step) is struck at its door's jamb, `face` pixels in, not at that edge. A wall that must not
// end in a straight cut at the stage's end runs on past it by its `bleed`, so a shake never bares
// the sky beside it
const SPRITES = {
  // the raiders' log dam on the river of Lingas: its feet are the middle of its plank deck, which
  // the dam's walkway on the road runs along
  kulenDam: { file: 'kulen-dam.png', width: 182, paintedRight: 181, feetX: 89, feetY: 88 },
  // Preah Vihear ends at the cliff's lip over open air: its closing wall is a clear picture but
  // for a fleck of slate at its foot, standing in the air below the edge, so no gate of an older
  // road is ever seen and the scaffold ride carries nothing up into view
  pvOpenEdge: { file: 'pv-open-edge.png', width: 168, paintedRight: 167, feetX: 141, feetY: 187 },
  pvOpenEdgeBroken: {
    file: 'pv-open-edge.png',
    width: 168,
    paintedRight: 167,
    feetX: 141,
    feetY: 187,
  },
  poolDoor: {
    file: 'pool-door.png',
    width: 226,
    paintedRight: 218,
    bleed: 8,
    feetX: 20,
    feetY: 383,
    face: 56,
  },
  poolDoorBroken: {
    file: 'pool-door-broken.png',
    width: 226,
    paintedRight: 218,
    bleed: 8,
    feetX: 20,
    feetY: 383,
  },
  // the Great Tree's court is closed by a doorway its roots have sealed, which draw back once the
  // Root Guardian sleeps; the fallen trunk is the road to the court
  tpDoor: {
    file: 'tp-door.png',
    width: 122,
    paintedRight: 122,
    feetX: 0,
    feetY: 180,
    opensWithBoss: true,
  },
  tpDoorBroken: { file: 'tp-door-broken.png', width: 122, paintedRight: 122, feetX: 0, feetY: 180 },
  tpTrunk: { file: 'tp-trunk.png', width: 784, paintedRight: 784, feetX: 0, feetY: 80, reach: 400 },
};

export const PROP_SPRITES = {
  ...Object.fromEntries(
    Object.entries(SPRITES).map(([kind, sprite]) => [kind, { ...sprite, doorway: DOORWAYS[kind] }]),
  ),
  ...DOOR_SPRITES,
};
