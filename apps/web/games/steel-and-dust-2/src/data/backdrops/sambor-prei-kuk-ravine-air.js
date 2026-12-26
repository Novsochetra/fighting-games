import { KITES } from './sambor-prei-kuk-wings.js';

// what moves in the ravine's heat: kites over it, heat off its bed, the wind on its rims, seeds off
// the fig at its end
export const RAVINE_STIR = [
  {
    ...{ kind: 'shimmer', plane: 'back', drift: 1, width: 90, height: 40, alpha: 0.5 },
    // off its bed, and off the bare rim behind the raiders' lookout
    emitters: [
      ...[300, 360, 500, 840, 900].map((x) => ({ x, y: 196 })),
      ...[700, 780].map((x) => ({ x, y: 138 })),
    ],
  },
  { ...KITES, count: 3, turn: 0.011, x: 220, y: 58, radius: 40, drift: 0.2 },
  {
    ...{ kind: 'gusts', plane: 'back', color: 'windStreaks' },
    ...{ count: 15, speed: -2.4, length: 34, top: 100, bottom: 198, drift: 0.8, alpha: 0.7 },
  },
  { kind: 'motes', plane: 'front', count: 10, drift: 1.4, top: 50, bottom: 186 },
  { kind: 'sandDrift', plane: 'front', count: 30, top: 120, bottom: 190, wind: 0.4, drift: 1 },
  {
    ...{ kind: 'leaves', plane: 'front', count: 14, drift: 1.1, wind: 0.3 },
    ...{ color: 'seeds', fleck: 'chaff' },
  },
];
