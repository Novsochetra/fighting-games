import { colsFrom } from './24-beng-mealea-grid.js';

// the raiders' lamps her light troubles. Each has the picture of its unlit stand in the zone's dressing
// and its flame over it, at `flame` [across, up] from the stand's middle and foot; the zone's air lights
// them in this order (beng-mealea-lamps.js), and its `lamps` say where each burns
const POLE = { piece: 'pass-lamp-pole', flame: [0, 69] };
const BLOCK = { piece: 'pass-lamp-block', flame: [0, 30] };
const BOWL = { piece: 'pass-lamp-bowl', flame: [0, 8] };
const HANGING = { piece: 'pass-lamp-hang', flame: [0, 12] };
const BRACKET = { piece: 'pass-lamp-bracket', flame: [0, 33] };
const COURT = { piece: 'heap-lamp-court-dark', flame: [-1, 23] };
const GATE = { piece: 'heap-lamp-gate', flame: [-1, 23] };

const standing = (col, { piece, flame: [across, up] }, places) => ({
  dress: places.map(([column, , raise = 0]) => [col(column), piece, raise]),
  // [x, its piece, the rise of its foot]
  stands: places.map(([column, floor, raise = 0]) => [col(column), piece, floor + raise]),
  flames: places.map(([column, floor, raise = 0]) => [col(column) + across, floor + raise + up]),
});

const joined = (lamps) => ({
  dress: lamps.flatMap(({ dress }) => dress),
  flames: lamps.flatMap(({ flames }) => flames),
});

const pixels = (x) => x;

// [x, the floor's rise there, how high over it on something], each in the middle of a round of light that is
// painted on the wall (`pass-road`): one on the shelf, one by the door, one before the squeeze and one in it, one
// that hangs out of the vault and one on the wall over the stair
export const PASSAGES_LAMPS = joined([
  standing(pixels, BOWL, [[146, 16, 54]]),
  standing(pixels, POLE, [[222, 16]]),
  standing(pixels, BLOCK, [[603, 0]]),
  standing(pixels, BOWL, [[681, 0]]),
  standing(pixels, HANGING, [[877, 40, 54]]),
  standing(pixels, BRACKET, [[946, 24, 14]]),
]);

// the court's: on either end of its high left lintel, on the floor, on the low right one and on the pillar
// broken off behind that, so they climb toward the gate and none stands on its stair: the hoist stands over
// the rim's left end
export const COURT_LAMPS = standing(colsFrom(8), COURT, [
  [6.8125, 16, 40],
  [9, 0, 56],
  [9.9375, 0],
  [13.625, 0, 40],
  [15.4375, 0, 64],
]);

// the gate's own, dark until she is beaten: on its porch, beside its door
export const GATE_LAMP = standing(pixels, GATE, [[316, 32, 14]]);
