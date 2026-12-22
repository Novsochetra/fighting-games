import { birdsAcross } from './sambor-prei-kuk-air.js';

const inThePit = (plane, lights) => ({ kind: 'lightSprites', plane, stirs: 1.8, lights });
const shaft = (alpha) => ({ name: 'shaft-day', x: 334, y: -4, alpha, flicker: 0.04 });

// the day down into the rubble pit stands behind its walls and the fight, or it washes out whoever is in
// it; only a breath of it lies on the pit's own stone
export const pitDay = (beam) => [
  inThePit('back', [shaft(0.5), beam]),
  inThePit('behind', [shaft(0.16)]),
];

const leafAt = (from, start, every) => ({
  ...{ frames: [0, 1, 2, 3].map((turn) => `fi-leaf-${turn}`), period: 16, blend: 'source-over' },
  ...{ from, to: from + 34, y: 30, falls: 142, speed: 0.11, start, every },
});

// one fig leaf at a time comes down through the wide light between the root bridge and the tower
export const FIG_LEAVES = {
  ...{ kind: 'seaTrails', plane: 'front', color: 'mote' },
  trails: [leafAt(352, 40, 940), leafAt(396, 420, 1180), leafAt(560, 700, 1340)],
};

const doveAt = (y, start) => ({
  ...{ frames: [0, 1, 2, 1].map((beat) => `dove-fly-${beat}`), period: 6 },
  ...{ from: 700, to: -60, y, speed: 1.3, every: 1900, start },
});

// a pair of doves goes home across the near wood now and then
export const FIG_DOVES = birdsAcross([doveAt(74, 760), doveAt(80, 776)], 0.6);
