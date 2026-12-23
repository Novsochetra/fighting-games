import { colsFrom } from './24-beng-mealea-grid.js';

// the raiders' lamps her light troubles. Each has the picture of its unlit stand in the zone's dressing
// and its flame over it, at `flame` [across, up] from the stand's middle and foot; the zone's air lights
// them in this order (beng-mealea-lamps.js), and its `lamps` say where each burns
const POLE = { piece: 'pass-lamp-pole-dark', flame: [-5, 46] };
const BLOCK = { piece: 'pass-lamp-block-dark', flame: [-2, 21] };
const BRACKET = { piece: 'pass-lamp-shelf-dark', flame: [-5, 16] };
const COURT = { piece: 'heap-lamp-court-dark', flame: [-1, 23] };
const GATE = { piece: 'heap-lamp-gate', flame: [-1, 23] };

const standing = (col, { piece, flame: [across, up] }, places) => ({
  dress: places.map(([column, , raise = 0]) => [col(column), piece, raise]),
  flames: places.map(([column, floor, raise = 0]) => [col(column) + across, floor + raise + up]),
});

const joined = (lamps) => ({
  dress: lamps.flatMap(({ dress }) => dress),
  flames: lamps.flatMap(({ flames }) => flames),
});

const passages = colsFrom(4);

// [column, the floor's rise there, how high over it on something], each on a clear piece of floor, as
// they are the light he goes by. No two in a row are the same: a pole, a bowl on a fallen block, one on
// a bracket in the wall
export const PASSAGES_LAMPS = joined([
  standing(passages, POLE, [[8.4, 16]]),
  standing(passages, BRACKET, [[14.9, 16, 46]]),
  standing(passages, BLOCK, [[23, 0]]),
  standing(passages, POLE, [[36.8, 0]]),
  standing(passages, BLOCK, [[42.2, 0]]),
  standing(passages, BRACKET, [[53.8875, 40, 42]]),
  standing(passages, POLE, [[59.5, 8]]),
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
export const GATE_LAMP = standing(colsFrom(8), GATE, [[18.5, 32, 14]]);
