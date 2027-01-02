import { DOOR_SPRITES } from './door-sprites.js';

// a wall that closes a road is a sprite in assets/sprites/props/, drawn at the fighters' density. It
// stands whole on screen at the end of the road, its paint (`paintedRight`) up to the screen's edge,
// known before its image loads.
// A broken wall's `doorway` is the opening the hero goes through, [left, top, right, bottom] in the
// sprite's own pixels. Ta Prohm ends at a doorway its roots sealed, which they open once its boss sleeps,
// Preah Vihear at the cliff's edge, and every other road at a door (door-sprites.js)
const DOORWAYS = {
  tpDoorBroken: { opening: [40, 86, 82, 164] },
  pvOpenEdgeBroken: { opening: [58, 83, 96, 187] },
};

const SPRITES = {
  // the raiders' log dam on the river of Lingas: its feet are the middle of its plank deck, which
  // the dam's walkway on the road runs along
  kulenDam: { file: 'kulen-dam.png', width: 178, paintedRight: 178, feetX: 88, feetY: 76 },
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
  // the Great Tree's court is closed by a doorway its roots have sealed, which draw back once the
  // Siege Brute is beaten; the fallen trunk is the road to the court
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
