import { colsFrom, groundOf } from './24-beng-mealea-grid.js';
import { COURT_LAMPS, GATE_LAMP } from './24-beng-mealea-lamps.js';
import { SANCTUARY_DRESS } from './24-beng-mealea-sanctuary-dress.js';

const col = colsFrom(8);

const RIM = 32;

// a bowl of fallen stones: the hoist's rim at the left, the court, and the last gate's shoulder
const GROUND = [
  [0, RIM],
  [6, 16],
  [7, 0],
  [16, 16],
  [17, RIM],
];

// the outer leg of the left porch and the corner pier of the right one, behind the fight: her hair winds round
// them (sim/bosses/ap-lash.js), so one farther in would leave a place under a ledge where nothing of hers comes
const PILLARS = [
  [118, 'heap-pillar-0', -16],
  [255, 'heap-pillar-1'],
];

// the lintels of the two porches, each with thorns grown up under it. Their pictures are as wide as they are
// walked on
const LEDGES = [
  { at: 107, width: 56, top: 56, kind: 'heapLintelLeft' },
  { at: 216, width: 48, top: 40, kind: 'heapLintelRight' },
];

export const FALLEN_SANCTUARY = {
  boss: 'ap',
  bossWaitsAt: col(15),
  label: 'The Fallen Sanctuary',
  scene: 'sanctuary',
  tiles: 'bm-heap',
  ambience: { insects: 0.18, frogs: 0.08, wind: 0.14, echo: 0.12, calls: { bell: 24 } },
  ground: groundOf(col, GROUND, { end: 384 }),
  platforms: LEDGES,
  fences: [136, 240],
  pillars: PILLARS.map(([at]) => at),
  lamps: COURT_LAMPS.flames,
  lampsOut: true,
  gateLamp: GATE_LAMP.flames[0],
  dress: [...SANCTUARY_DRESS, ...PILLARS, ...COURT_LAMPS.dress],
};
