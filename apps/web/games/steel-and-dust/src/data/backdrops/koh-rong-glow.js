import { glowSteps, lights, seaGlow, sprite } from './koh-rong-lights.js';

// none of it plays on the hoist's ride, where it would hang in the air over the cliff
export const HILL_GLOW = [
  { kind: 'fireflies', plane: 'front', count: 16, drift: 0.3, top: 60, bottom: 176 },
  { kind: 'fireflies', plane: 'back', count: 12, drift: 0.2, top: 40, bottom: 160 },
  // the campfire's pool in the fire's own deep orange, which comes out amber on the teal moss
  lights([sprite('pool-ember', [570, 146], 0.9, 0.25), sprite('halo-ember', [570, 130], 0.7, 0.3)]),
  lights([sprite('beam-cone', [1030, 0], 0.95, 0.06)]),
  lights([{ ...sprite('splash-1', [452, 184], 0.6), pulse: 40 }]),
  { kind: 'mist', plane: 'back', y: 104, height: 14, drift: 0.12, strength: 0.35 },
].map((effect) => ({ ...effect, ride: false }));

const hull = (x, i) => ({ ...sprite('streak', [x, 193], 1), pulse: 90 + i * 17 });
const uplight = (x, i) => ({ ...sprite('pool-wide', [x, 182], 0.7), pulse: 120 + i * 23 });

const SPARKS = ['glint', 'spark-a', 'spark-b'];
const spark = (x, i) => ({
  ...sprite(SPARKS[(i * 2) % 3], [x, 185 + ((i * 5) % 4)], 0.6 + (i % 3) * 0.15),
  pulse: 41 + ((i * 17) % 37),
});

export const COVE_GLOW = [
  ...seaGlow(-300, 700, 1.2),
  glowSteps([[0, 384]]),
  lights([40, 96, 136, 176, 216, 256, 296].map(hull)),
  lights([60, 130, 190, 250, 300].map(uplight)),
  lights([18, 61, 79, 133, 171, 219, 236, 291, 334].map(spark)),
  // the main yard's lantern has no halo of its own up there, which under the timer read as a second
  // moon (round 4, row 21)
  lights([
    sprite('halo-amber', [40, 128], 0.7, 0.25),
    sprite('pool-amber', [40, 146], 0.8, 0.2),
    sprite('pool-amber', [200, 160], 0.6, 0.2),
    sprite('reflect-long', [40, 197], 0.55, 0.35),
    sprite('reflect-long', [200, 198], 0.4, 0.35),
  ]),
  lights([{ ...sprite('soft-glow', [200, 120], 0.3), pulse: 150 }]),
  lights(
    [
      [150, 34],
      [196, 24],
      [238, 40],
      [272, 22],
      [352, 30],
    ].map((at, i) => ({
      ...sprite('twinkle-b', at, 0.8),
      width: 5,
      height: 5,
      pulse: 90 + i * 23,
    })),
    'back',
  ),
  { kind: 'mist', plane: 'front', y: 182, height: 16, drift: 0.2, strength: 0.55 },
];

export const COVE_SWELL = [
  lights(
    [64, 120, 176, 232, 288].map((x, i) => ({
      ...sprite('ring-pool', [x, 186], 1),
      pulse: 60 + i * 11,
    })),
  ),
  lights(
    [90, 150, 210, 270].map((x, i) => ({
      ...sprite('pool-wide', [x, 176], 0.9),
      pulse: 70 + i * 13,
    })),
  ),
];
