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

// the last two pillars of the court, behind the fight: her hair winds round them (sim/bosses/ap-lash.js),
// so one farther in would leave a place under a ledge where nothing of hers comes
const PILLARS = [
  [128, 'heap-pillar-0', 20],
  [255, 'heap-pillar-1'],
];

// a lintel fallen between the second of them and the great fig, behind both
const FALLEN = [277, 'heap-tipped', -2];

// the end of a long lintel, up over the heap's step, and a low slab, each with thorns grown up under it.
// Their pictures are as wide as they are walked on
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
  dress: [FALLEN, ...PILLARS, ...COURT_LAMPS.dress, ...GATE_LAMP.dress, ...SANCTUARY_DRESS],
};
