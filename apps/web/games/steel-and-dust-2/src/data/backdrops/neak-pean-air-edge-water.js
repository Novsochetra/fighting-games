import { frames } from './neak-pean-air-kit.js';

// shown only while the hero walks between these offsets, as the lake is open to him then: before,
// the paddies and the grove stand where these would lie
const OPEN = [105, 1200];

const onLake = (names, [x, y], { parallax, period, phase }) => ({
  frames: names,
  period,
  phase,
  parallax,
  path: { kind: 'pass', from: [x, y], to: [x, y], when: OPEN },
});

const GLINT = [
  'air-off',
  'air-off',
  'dress/ed-glint-0',
  'dress/ed-glint-1',
  'dress/ed-glint-2',
  'dress/ed-glint-1',
  'dress/ed-glint-0',
  'air-off',
  'air-off',
];

export const sunRoad = () =>
  Array.from({ length: 11 }, (_, i) => {
    const row = 98 + ((i * 29) % 56);
    const spread = 4 + (row - 96) * 0.22;
    const x = Math.round(70 + (((i * 47) % 31) / 30 - 0.5) * 2 * spread);

    return onLake(GLINT, [x, row], { parallax: 0.03, period: 9 + (i % 4), phase: i * 37 });
  });

// rings a fish leaves far out, where the arches under the tree and the gap beside the sluice show the
// lake: one at a time, and long still between
export const farRings = () =>
  [
    [252, 158],
    [172, 130],
    [214, 150],
    [318, 142],
  ].map((spot, i) =>
    onLake([...frames('dress/ed-ring', 6), ...Array(34).fill('air-off')], spot, {
      parallax: 0.03,
      period: 11,
      phase: i * 131,
    }),
  );

const STROKE = ['dress/ed-ripple-0', 'dress/ed-ripple-1', 'dress/ed-ripple-2', 'dress/ed-ripple-1'];

export const ripples = () =>
  [
    [226, 108],
    [292, 114],
    [160, 119],
    [338, 126],
    [264, 133],
  ].map((spot, i) =>
    onLake([...STROKE, 'dress/ed-ripple-0', 'air-off', 'air-off', 'air-off'], spot, {
      parallax: 0.03,
      period: 14 + (i % 3),
      phase: i * 43,
    }),
  );

// drops from the undersides of the culvert and the bays, each ringing on the lake
export const drips = () =>
  [
    [164, 160],
    [236, 158],
    [524, 138, 'ed-drip-far'],
    [596, 138, 'ed-drip-far'],
    [884, 171],
  ].map(([x, y, drop = 'ed-drip'], i) => ({
    frames: [...frames(`dress/${drop}`, 9), ...Array(12).fill('air-off')],
    period: 5,
    phase: i * 47,
    x,
    y,
  }));

// a lamp's amber broken on the water under it
export const shines = () =>
  [[194, 0.95]].map(([x, alpha], i) => ({
    frames: frames('dress/ed-shine', 4),
    period: 9,
    phase: i * 13,
    x,
    y: 197,
    alpha,
  }));

export const mirrors = () =>
  [
    ['pillars', 396],
    ['hut', 788],
  ].map(([name, x], i) => ({
    frames: frames(`dress/ed-mirror-${name}`, 6),
    period: 11,
    phase: i * 17,
    x,
    y: 197,
  }));

// the silt and stones the channel's water ends on, before its foot
export const sill = () => ({ frames: ['dress/ed-sill'], period: 60, x: 404, y: 171 });

// still water touching what stands in it: the jetty's legs, the vaults' pier
export const legRings = () =>
  [1034, 1068, 1101, 1134, 924].map((x, i) => ({
    frames: frames('dress/ed-leg-ring', 6),
    period: 13,
    phase: i * 21,
    x,
    y: 194,
  }));

// light sliding on the water in the far mouth of the culvert, over the buffalo's back and never on it
export const twinkles = () => [
  { frames: frames('dress/ed-twinkle-small', 8), period: 9, x: 221, y: 178 },
];
