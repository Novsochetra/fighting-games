import { frames } from './neak-pean-air-kit.js';

// the conduit's own light, made by concepts/stages/neak-pean/scripts/np_zone_conduit_*.py
const added = (name, count, look) => ({
  frames: frames(`conduit-${name}`, count),
  blend: 'lighter',
  ...look,
});

// the water's light on the painted wall: the wall is a layer of its own, so this goes with it
export const WALLNET = added('wallnet', 8, {
  period: 10,
  x: 433,
  y: 0,
  parallax: 0.6,
  alpha: 0.45,
});

// the day through the two holes in the road's own roof, and where it lands: on the slab over the sump,
// on the sump's water, and on the water under the great roots
export const DAY = [
  added('day-sump', 1, { x: 378, y: 0 }),
  added('day-stone', 1, { x: 392, y: 119 }),
  added('day-water', 2, { period: 24, x: 384, y: 177 }),
  added('day-roots', 1, { x: 643, y: 0 }),
  added('day-water', 2, { period: 24, phase: 11, x: 680, y: 138 }),
];

// what the floor breaks off in at either side of the well
export const WELL_LIPS = [
  { frames: ['conduit-well-lip'], x: 1026, y: 172 },
  { frames: ['conduit-well-lip-right'], x: 1126, y: 172 },
];

// the lamp on the raiders' shelf, on the shelf's edge and the jar beside it
export const SHELF_LAMP = added('warm-lamp', 3, { period: 7, phase: 4, x: 247, y: 77 });

const CANDLE = frames('ride/np-flame', 4);

// the candles in the drain wall's two niches (np_zone_conduit_niches.py), which stand on its layer
const candle = (x, y, phase) => [
  added('warm-niche', 3, { period: 7, phase, x, y, parallax: 0.6 }),
  { frames: CANDLE, period: 6, phase, x, y: y + 16, parallax: 0.6 },
];

export const NICHES = [...candle(155, 57, 0), ...candle(630, 58, 9)];

export const CONDUIT_LIGHT_FX = [
  'conduit-well-lip',
  'conduit-well-lip-right',
  ...frames('conduit-wallnet', 8),
  ...['sump', 'stone', 'roots'].map((part) => `conduit-day-${part}-0`),
  ...frames('conduit-day-water', 2),
  ...['niche', 'lamp'].flatMap((flame) => frames(`conduit-warm-${flame}`, 3)),
  ...CANDLE,
];
