import { lakeLayers, shimmer } from './neak-pean-scene-layers.js';

const LEAD = 534;
const { standing, front } = lakeLayers('cw', LEAD);

// where the camera stands as the island comes a step nearer. Every step is one picture larger than
// the last with its tower on the same column; it comes in whole over the last, which goes after it,
// so the island never leaves the lake, and quickly, as two sizes at once look like a blur
const STEPS = [70, 170, 500, 570, 630, 680, 725];
const SWAP = 4;

// up to its second step the island keeps the far islets' pace, so its tower is out from behind the
// lookout's bamboo sooner; from the third on it goes with the drowned pillars that lead to it.
// [pace, the shift that keeps the tower in its place at a step]
const LAKE_PACE = 0.3;
const PACES = [
  [0.12, -173],
  [0.35, -135],
];

// the ride ends in more gold and over darker water, which stands beside this lake on the other side of the
// landing's tree. So the lake keeps that light till the tree's trunk is off the screen, and turns to its
// own on the way to the weir; the first picture lies on the plate to the pixel
const TRUNK_GONE = -250;
const OWN_LIGHT = 110;
const firstLight = standing('plate-first', 0.03, {
  shiftX: -20.5,
  fadeOut: [TRUNK_GONE, OWN_LIGHT],
});

const goneAt = (camera) => ({ fadeOut: [camera + SWAP, camera + SWAP + 1] });

const paceOf = (step) => {
  const [parallax, shiftX] = PACES[step] ?? [LAKE_PACE, Math.round(-LEAD * LAKE_PACE)];

  return { parallax, shiftX };
};

const nearer = STEPS.map((camera, i) =>
  standing(`isle-${i + 1}`, LAKE_PACE, {
    ...paceOf(i),
    // behind the drowned pillars that lead to it, before the far shore
    order: 0.2,
    ...shimmer(114 + i * 2, 120),
    fadeIn: [camera, camera + SWAP],
    ...(i < STEPS.length - 1 ? goneAt(STEPS[i + 1]) : {}),
  }),
);

// the two zones meet behind the trunk of the giant at the Pools' first kerb, as high as the screen
// (np_zone_pools_stand.py): the open lake to its left and the wood to its right, both whole
const GIANT = 1470;

export const CAUSEWAY_SCENE = {
  cutAt: GIANT,
  plate: { name: 'cw-plate', parallax: 0.03, shiftX: -16 },
  grade: { multiply: ['clear', 0.06], sun: ['paleGold', 0.08, 'left'] },
  layers: [
    firstLight,
    standing('isle-a', 0.04, { ...shimmer(107, 120), ...goneAt(STEPS[0]) }),
    standing('far', 0.12, shimmer(116, 120)),
    ...nearer,
    standing('mid', 0.3, shimmer(141, 100)),
    standing('near', 0.6),
  ],
  fronts: [front(1.25)],
  ambient: [],
};
