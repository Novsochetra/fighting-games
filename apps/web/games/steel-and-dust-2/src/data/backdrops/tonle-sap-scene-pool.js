import { ARENA_LEDGES } from './tonle-sap-pool-places.js';
import { breathing, halfWay, sceneOf, waterGlints } from './tonle-sap-scene-make.js';

const LEFT = -576;
const { standing, water } = sceneOf(LEFT);
const at = (x) => LEFT + x;

const WATER = { width: 1088, sides: [-1] };
const STANDING = [
  ['pool-lamp', 14, 82],
  ['pool-fin', 196, 153],
  ['pool-boat', 418, 172],
  ['pool-dock', 602, 3],
  ...ARENA_LEDGES.map(({ name, x, top }) => [name, x, top]),
];

// the storm goes with its king: the last of the rain falls, the clouds grow light, and the first warm light lies low
// over the water
const CLEARING = {
  fade: 240,
  airIn: 240,
  clearsUp: 0.3,
  lowLight: { rows: [96, 192], color: 'firstLight', alpha: 0.72 },
  eases: ['rain', 'rainSplashes'],
};

export const POOL_SCENE = {
  // the storm is far off: now and then the whole sky is a tone lighter for a moment
  plate: {
    name: 'ts-pool-far',
    parallax: 0.03,
    shiftX: -12,
    lifts: { period: 660, strength: 0.24 },
  },
  layers: [
    ...halfWay('ts-pool-middle', { width: 660, top: 24, shiftX: -115, parallax: 0.2 }),
    ...water('pool-water-back', { ...WATER, top: 184, period: 250 }),
    ...standing(STANDING),
  ],
  fronts: water('pool-water-front', { ...WATER, top: 198, period: 200 }),
  ambient: [
    { kind: 'rain', plane: 'back', count: 34, speed: 2.6, length: 6, drift: 0.2, alpha: 0.4 },
    breathing('back', [
      { name: 'ts-pool-lamp-light', x: at(56), y: 90, period: 50 },
      { name: 'ts-pool-dock-lamp-left', x: at(656.5), y: 157, period: 46 },
    ]),
    breathing('front', [{ name: 'ts-pool-way-out-lamp', x: at(1001.5), y: 82, period: 50 }]),
    { kind: 'rainSplashes', plane: 'behind', count: 7, from: at(0), to: at(1088) },
    { kind: 'rain', plane: 'front', count: 14, speed: 4, length: 9, drift: 1.1, alpha: 0.4 },
    ...waterGlints(LEFT, { spans: [[176, 930]], color: 'poolGlints' }),
  ],
  afterBoss: waterGlints(LEFT, { spans: [[176, 930]], color: 'firstLightGlints' }),
  daybreak: CLEARING,
};
