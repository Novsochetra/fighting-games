import { numbered } from './beng-mealea-frames.js';

// the still water the galleries stand in, from what is still seen of the field's to the end
const FOOT = {
  ...{ frames: numbered('roofs-water', 3), period: 15 },
  ...{ x: 385, foot: 216, blend: 'source-over' },
};

// a drop gathers under a roof and falls into the rain that stands there; it rests a long while between
const REST = 14;
const DRIP = numbered('drip-short', 9);
const dripping = (x, y, phase) => ({
  frames: [...DRIP, ...Array(REST).fill(DRIP[0])],
  x,
  y,
  period: 4,
  phase,
});

const motes = (x, y, phase) => ({
  ...{ frames: numbered('motes-gold', 4), x, y, period: 13, phase },
  ...{ blend: 'lighter', alpha: 0.8 },
});

export const ROOFS_LOOPS = [
  FOOT,
  dripping(536, 158, 0),
  dripping(596, 158, 51),
  dripping(1088, 166, 23),
  // in the evening that comes in at the broken ends of the halls
  motes(312, 146, 0),
  motes(752, 158, 21),
  motes(1034, 170, 9),
  { frames: numbered('smoke', 8), x: 804, foot: 92, period: 9, blend: 'source-over', alpha: 0.6 },
];

export const ROOFS_RINGS = {
  kind: 'puddleRings',
  plane: 'road',
  spots: [
    { x: 536, y: 197 },
    { x: 596, y: 197 },
    { x: 1088, y: 208 },
  ],
};
