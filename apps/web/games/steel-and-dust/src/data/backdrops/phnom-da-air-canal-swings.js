import { FERRY_LAMP, STORM_ON_HER, STUB_LAMP } from './phnom-da-air-canal-lamps.js';

// the storm's wind on the lamps and on the hems of the thatch (cut out of their pictures by
// `pd_zone_canal_wind.py`): a pixel or two right with each gust and back, each on a beat of its own
const swing = (name, order) => order.map((frame) => `canal-${name}-${frame}`);

const AFLOAT = { order: [0, 0, 1, 1, 2, 1, 1, 0], period: 6 };
const STAGE = { order: [0, 1, 1, 2, 1, 0, 0, 0], period: 7, phase: 20 };

const LAMPS = [
  { ...AFLOAT, name: 'ferry-lamp', x: FERRY_LAMP.x, y: 139, aboard: true },
  { ...STAGE, name: 'stage-lamp', x: 75, y: 141 },
  {
    name: 'stub-lamp',
    order: [0, 1, 2, 2, 1, 0, 0, 1],
    x: STUB_LAMP.x + 1,
    y: STUB_LAMP.y - 8,
    period: 6,
    phase: 11,
  },
];
const FERRY_HEM = {
  order: [0, 1, 2, 1, 0, 1, 3, 4, 3, 4, 2, 1],
  period: 6,
  x: 91,
  y: 152,
  aboard: true,
};
const HEMS = [
  { ...FERRY_HEM, name: 'ferry-fringe' },
  // and as it hangs under the storm, over that, while her own picture there comes on (`dusk`)
  { ...FERRY_HEM, name: 'ferry-fringe-dusk', comesOn: STORM_ON_HER },
  { name: 'shelter-fringe', order: [0, 1, 0, 1, 2, 3, 2, 1], period: 9, x: 35, y: 147 },
];
const lit = { name: 'pool', y: 179, blend: 'lighter', alpha: 0.46 };
const POOLS = [
  { ...AFLOAT, ...lit, x: FERRY_LAMP.x, aboard: true },
  { ...STAGE, ...lit, x: 74 },
];

const loopsOn = (plane, hung) => ({
  kind: 'loops',
  plane,
  loops: hung.map(({ name, order, ...loop }) => ({ frames: swing(name, order), ...loop })),
});

export const CANAL_SWINGS = [loopsOn('road', [...LAMPS, ...HEMS]), loopsOn('front', POOLS)];

export const SWING_SPRITES = [
  ...['ferry-lamp', 'stage-lamp', 'stub-lamp', 'pool'].flatMap((name) => swing(name, [0, 1, 2])),
  ...['ferry-fringe', 'ferry-fringe-dusk'].flatMap((name) => swing(name, [0, 1, 2, 3, 4])),
  ...swing('shelter-fringe', [0, 1, 2, 3]),
];
