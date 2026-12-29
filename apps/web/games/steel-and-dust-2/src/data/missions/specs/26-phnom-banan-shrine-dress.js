import { gridOf } from './26-phnom-banan-grid.js';

const { at } = gridOf(0);

// a painting of the ground reaches 42 under rise 0, the floor its left edge stands on
const TERRACES = [224, 'zs-terraces', -42];

const COLUMNS = [
  [at(15) + 10, 'zs-column', 'behind'],
  [at(29) + 8, 'zs-column', 'behind'],
  [at(35), 'zs-column-twist', 'behind'],
  [at(51) + 4, 'zs-column-twin', 'behind'],
];

// a piece as tall as `tall` hung by hand from a roof at `roof`: over a hollow `'hang'` would take the
// hollow's own underside. `ground` is the rise it hangs over
const fromRoof = (offset, piece, { tall, roof, ground = 0 }) => [
  offset,
  piece,
  roof - tall - ground,
];

const HANGING = [
  [at(8) + 6, 'zs-tooth-short', 'hang'],
  [at(9) + 10, 'zs-tooth-pair', 'hang'],
  [at(12), 'zs-tooth-long', 'hang'],
  [at(13) + 12, 'zs-fern-low', 'hang'],
  fromRoof(at(33) + 12, 'zs-tooth-short', { tall: 10, roof: 136 }),
  fromRoof(at(36), 'zs-fern-low', { tall: 41, roof: 152 }),
  [at(49) + 10, 'zs-tooth-short', 'hang'],
  [at(53), 'zs-tooth-pair', 'hang'],
];

const CAMP = [
  [at(58) + 4, 'dp-prop-56', 'behind'],
  [at(61), 'dp-prop-80', 'behind'],
  fromRoof(at(66) + 8, 'zs-lamp', { tall: 81, roof: 150, ground: 16 }),
  [at(70) + 6, 'zs-barrels', 'behind'],
];

const SMALL = [
  [at(59) - 6, 'cv-cricket'],
  [at(13) + 2, 'zs-spires-22', 'behind'],
  [at(35) + 12, 'zs-spires-22', 'behind'],
  [at(50) + 6, 'zs-spires-34', 'behind'],
  [at(56) + 4, 'zs-spires-34', 'behind'],
];

// stones in the hollows under the floor: the arches spring from behind them
const UNDER = [
  [at(14) + 2, 'zs-foot', -32],
  [at(36) + 4, 'zs-root-a', -28],
  [at(47) + 5, 'zs-root-a', -28],
  [468, 'wf-lime-low-r', -32],
  [752, 'wf-lime-low-r', -40],
  [at(60) + 11, 'zs-root-b', -34],
  [at(70) + 4, 'zs-root-a', -29],
];

// pale stones in the water at the feet of the cliff's dark hole, all with their feet on one line
const HOLE = [
  [38, 'zs-foot-tall', -87],
  [84, 'zs-foot', -87],
  [108, 'zs-foot', -73],
];

// `[offset, piece, where]` each, from the zone's left wall
export const SHRINE_DRESS = [
  TERRACES,
  ...COLUMNS,
  ...HANGING,
  ...CAMP,
  ...SMALL,
  ...UNDER,
  ...HOLE,
];

export const SHRINE_LIGHTS = [
  // candle light on the dais
  {
    kind: 'wash',
    from: at(38),
    to: at(49),
    topRise: 26,
    bottomRise: -4,
    color: 'amber',
    alpha: 0.12,
  },
  { kind: 'wash', from: at(56), to: 1302, color: 'amber', alpha: 0.03, alphaTo: 0.14 },
];
