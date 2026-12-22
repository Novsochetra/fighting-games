import { gridOf } from '../missions/specs/21-phnom-da-grid.js';

const { at } = gridOf(4);

const frames = (name, count) => Array.from({ length: count }, (_, frame) => `${name}-${frame}`);

// single drops off the roof, each ringing its puddle or the water: (where, the roof's row, how far)
const DROP_BEATS = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 3, 4, 5];
const dropAt = ([x, y, fall], phase) => ({
  frames: DROP_BEATS.map((beat) => `dress/cave-drop-${fall}-${beat}`),
  x,
  y,
  period: 4,
  phase,
});

// three under the arch into the sump, five off the squeeze's roof
const DROPS = {
  kind: 'loops',
  plane: 'road',
  loops: [
    [at(20) + 2, 136, 52],
    [at(20) + 12, 134, 52],
    [at(21) + 5, 136, 52],
    [at(38) + 12, 112, 62],
    [at(39) + 6, 112, 62],
    [at(40) + 10, 112, 62],
    [at(41) + 6, 110, 62],
    [at(42) + 4, 88, 70],
  ].map((spot, i) => dropAt(spot, i * 17 + (i % 3) * 7)),
};

// the drip that fills the basin on the shelf: it lets go of the roof, rings the water, and what runs over
// goes down the stone in two threads
const BLANK = 'dress/cave-skybat-0';
const beats = (...turns) => turns.flatMap(([name, count]) => Array(count).fill(name));
const [HANGS, ...FALLS] = frames('dress/cave-drop-26', 4);
const BASIN = {
  kind: 'loops',
  plane: 'road',
  loops: [
    { frames: [...beats([HANGS, 21]), ...FALLS], x: 764, y: 29, period: 4 },
    {
      frames: beats(['cave-brim-0', 2], ['cave-brim-1', 2], ['cave-brim-2', 2], [BLANK, 18]),
      x: 764,
      y: 51,
      period: 4,
    },
    { frames: frames('cave-runs', 4), x: 764, y: 44, period: 7 },
  ],
};

// bats wheeling for ever in the shaft of day over the sump, where the cave's air moves
const FLOCK = {
  kind: 'loops',
  plane: 'road',
  loops: [{ frames: frames('dress/cave-flock', 8), x: 300, y: 22, period: 6 }],
};

// now and then one bat goes up and out by the great chamber's hole, against the day
const SKY_BAT = {
  kind: 'loops',
  plane: 'road',
  loops: [
    {
      frames: [
        ...Array(48).fill('dress/cave-skybat-0'),
        ...frames('dress/cave-skybat', 11).slice(1),
      ],
      x: 906,
      y: 0,
      period: 4,
      phase: 90,
    },
  ],
};

// moths about the squeeze's lamp, and the incense that climbs out of the cell
const SMALL = {
  kind: 'loops',
  plane: 'road',
  loops: [
    { frames: frames('cave-moths', 12), x: at(36) + 9, y: 94, period: 4 },
    { frames: frames('cave-incense', 8), x: 476, y: 74, period: 7, alpha: 0.6 },
  ],
};

// the fire's smoke, drawn off to the crack, and the landing's lip wet by the rain that falls on it
const CAMP_AIR = {
  kind: 'loops',
  plane: 'road',
  loops: [
    { frames: frames('cave-smoke', 12), x: 221, y: 50, period: 6 },
    { frames: frames('cave-wet', 4), x: 47, y: 134, period: 9, blend: 'lighter', alpha: 0.8 },
  ],
};

// drops from the cell floor's own teeth into the flood under it: a ring now here, now there
const RINGS = {
  kind: 'loops',
  plane: 'front',
  loops: [430, 452, 534, 548, 326, 24].map((x, i) => ({
    frames: [...Array(13 + i * 2).fill('dress/cave-skybat-0'), ...frames('rain-ring', 3)],
    x,
    y: 2 + (i % 3) * 2,
    onWater: true,
    period: 5,
    phase: i * 37,
  })),
};

const drip = (x, y, fall) => ({ x, y, fall });
const DRIPS = {
  kind: 'trickle',
  plane: 'front',
  drift: 1,
  drops: true,
  emitters: [drip(40, 22, 104), drip(150, 60, 92), drip(306, 40, 80), drip(at(33), 60, 76)],
};

// dust turning slowly in the day that comes down the shaft he fell by, the crack and the hole
const MOTES = {
  kind: 'coneMotes',
  plane: 'road',
  count: 11,
  cones: [
    { x: 88, top: 20, bottom: 150, width: 52 },
    { x: at(16) + 6, top: 44, bottom: 176, width: 34 },
    { x: 958, top: 34, bottom: 160, width: 60 },
    { x: 1040, top: 20, bottom: 118, width: 40 },
  ],
};

export const CAVE_LIFE_FX = [
  ...frames('cave-moths', 12),
  ...frames('cave-incense', 8),
  ...frames('cave-smoke', 12),
  ...frames('cave-wet', 4),
  ...frames('dress/cave-flock', 8),
  ...frames('dress/cave-skybat', 11),
  ...frames('cave-brim', 3),
  ...frames('cave-runs', 4),
  ...frames('dress/cave-drop-26', 4),
  ...[52, 62, 70].flatMap((fall) => frames(`dress/cave-drop-${fall}`, 6)),
];

export const CAVE_LIFE = [DRIPS, FLOCK, SKY_BAT, DROPS, BASIN, SMALL, CAMP_AIR, RINGS, MOTES];
