// the air of Koh Ker's tiers. The storm's wind on the high zones goes left, against the hero:
// leaves and grit on it, and streaks of it behind the fighters
export const stormWind = ({ leaves, streaks, speed }) => [
  { kind: 'leaves', plane: 'front', count: leaves, drift: 1.2, wind: -speed, fleck: true },
  {
    kind: 'gusts',
    color: 'windStreaks',
    plane: 'back',
    count: streaks,
    speed: speed * 1.6,
    length: 16,
    top: 30,
    bottom: 180,
    drift: 1,
    alpha: 0.45,
  },
];

// sheet lightning inside the storm cloud over the right two thirds of the sky, every three to nine
// seconds (`period` 360: once in the first half of each six seconds)
export const cloudFlash = ({ height = 100, alpha = 0.35 } = {}) => ({
  kind: 'cloudFlash',
  plane: 'back',
  period: 360,
  x: 128,
  y: 0,
  width: 256,
  height,
  alpha,
  wash: 0.04,
});

const ROW = { emitters: [80, 230, 370].map((x) => ({ x, y: 76 })) };

export const TIERS_LIFE = [
  {
    kind: 'smoke',
    color: 'stoneDust',
    plane: 'back',
    drift: 1,
    emitters: [
      { x: 400, y: 124 },
      { x: 470, y: 136 },
    ],
  },
  { kind: 'shimmer', plane: 'back', drift: 0.7, tileWidth: 420, height: 32, width: 90, ...ROW },
  {
    kind: 'flames',
    plane: 'front',
    drift: 1,
    size: 3,
    round: true,
    emitters: [
      { x: 436, y: 179 },
      { x: 684, y: 147 },
    ],
  },
];

// dust streaming off a terrace's torn edge into the wind, to the left
export const edgeDust = (x, y) => ({
  kind: 'smoke',
  color: 'edgeDust',
  plane: 'back',
  drift: 1,
  lean: -1,
  emitters: [{ x, y }],
});

// the flash in the storm cloud over a high zone, and the dust off its torn left edge (`y`, its walk
// line)
export const stormEdge = (y, flash) => [cloudFlash(flash), edgeDust(100, y)];

// the Jungle Road's air: shafts through the leaves, mist, motes, the hollow's lamp alight
export const ROAD_AIR = [
  {
    kind: 'shafts',
    plane: 'back',
    world: true,
    slope: 0.4,
    fade: [0.2, 0.08],
    shafts: [
      { x: 60, width: 14, floor: 184 },
      { x: 156, width: 18, floor: 176 },
      { x: 388, width: 12, floor: 136 },
      { x: 546, width: 20, floor: 136 },
      { x: 800, width: 14, floor: 120 },
    ],
  },
  { kind: 'mist', plane: 'back', y: 160, height: 24, drift: 0.2, strength: 1.2 },
  {
    kind: 'flames',
    plane: 'front',
    emitters: [{ x: 436, y: 175 }],
    drift: 0.4,
    size: 3,
    round: true,
  },
  { kind: 'motes', plane: 'back', count: 26, drift: 0.3, top: 40, bottom: 176 },
  { kind: 'motes', plane: 'front', count: 10, drift: 0.9, top: 40, bottom: 190 },
  { kind: 'butterflies', plane: 'back', count: 6, top: 110, bottom: 176, drift: 0.5 },
  { kind: 'birds', plane: 'back', period: 1100, y: 34 },
  { kind: 'leaves', plane: 'front', count: 8, drift: 0.9, wind: 0, fleck: true },
];
