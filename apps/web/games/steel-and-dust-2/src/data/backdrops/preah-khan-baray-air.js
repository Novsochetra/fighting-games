import { blownLeaves } from './preah-khan-weather.js';

const KITES = {
  ...{ kind: 'vultures', plane: 'back', count: 2, drift: 0.05, turn: 0.006 },
  ...{ x: 96, y: 66, radius: 40 },
};

// the city's drain still drips
const DRIPS = {
  ...{ kind: 'trickle', plane: 'front', drops: true, drift: 1, ride: false },
  emitters: [
    { x: 1490, y: 180, fall: 17 },
    { x: 1503, y: 182, fall: 15 },
  ],
};
// fish and flies on what is left of the lake
const RINGS = {
  ...{ kind: 'puddleRings', plane: 'front', ride: false },
  spots: [
    { x: 738, y: 180 },
    { x: 800, y: 183 },
    { x: 862, y: 179 },
    { x: 1378, y: 182 },
    { x: 1424, y: 180 },
  ],
};

// one dust devil, small on the far plain, while the bull sets out: the zone's own ones, that go by the deck, come later
export const FAR_DEVILS = [{ size: 'lake', y: 140, camera: [-120, 110], screen: [366, 312] }];

export const BARAY_AIR = [KITES, DRIPS, RINGS, blownLeaves({ count: 5, speed: 1.3 })];
