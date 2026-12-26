import { FLOCK_FX } from './phnom-da-flock.js';

const playing = (count, ...names) =>
  names.flatMap((name) => Array.from({ length: count }, (_, frame) => `${name}-${frame}`));

// the road's light and water in sets, so a scene can be seen to need one; the rides load their own
// (a run-off in one piece, `runoff-64-0`)
const FX_SETS = {
  falls: [
    ...['runoff-mid-8', 'runoff-mid-12', 'runoff-mid-16', 'eave'].map((name) => `${name}-0`),
    ...[8, 12, 16, 24, 32].map((width) => `lip-${width}`),
    ...playing(4, 'froth-20', 'froth-30', 'spray'),
  ],
  touched: [
    ...playing(4, 'ring'),
    ...['straw', 'leaves', 'twig', 'pod'].map((name) => `drift-${name}`),
  ],
  rain: playing(3, 'rain-ring'),
  fire: [
    ...playing(4, 'flame-candle', 'ember'),
    ...['candle', 'lamp', 'torch', 'fire'].map((name) => `halo-${name}`),
    ...['lamp', 'torch', 'fire'].map((name) => `pool-${name}`),
    ...playing(4, 'reflect-lamp', 'reflect-torch'),
  ],
  day: [
    ...['shaft-gold-a', 'shaft-gold-b', 'shaft-gold-c', 'sun-fan', 'halo-sun'],
    ...playing(4, 'water-light-band'),
  ],
  // the last is the puff of straw a raider leaps out of (`hideTell`)
  mist: ['mist-0', 'mist-1', ...playing(4, 'steam-wisp'), 'tide-part-3'],
};

export const PHNOM_DA_FX = [...Object.values(FX_SETS).flat(), ...FLOCK_FX];
