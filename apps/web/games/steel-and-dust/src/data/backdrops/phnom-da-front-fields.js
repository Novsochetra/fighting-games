// the plants nearest the eye, as `front_pieces` in pd_zone_fields_front.py prints them: each clump's
// middle, and how long it holds each frame, no two beside one another on one beat
const CLUMPS = [
  [-372, 23],
  [-338, 17],
  [-33, 19],
  [74, 27],
  [234, 21],
  [263, 25],
  [365, 22],
  [497, 18],
  [540, 60],
  [639, 24],
  [681, 20],
  [821, 17],
  [843, 26],
  [906, 29],
  [1076, 19],
  [1251, 23],
  [1357, 21],
  [1385, 25],
  [1464, 60],
];
const PARALLAX = 1.3;
const FRAME = 216;

const swaying = (i) => [0, 0, 1, 2, 2, 1].map((frame) => `dress/fields-front-${i}-${frame}`);

// over everything on the road, leaning right as a gust comes, at a pace of their own as they are near
export const FRONT_PLANTS = {
  kind: 'loops',
  plane: 'over',
  loops: CLUMPS.map(([x, period], i) => ({
    frames: swaying(i),
    x,
    foot: FRAME,
    period,
    phase: i * 41,
    parallax: PARALLAX,
  })),
};

export const FRONT_PICTURES = FRONT_PLANTS.loops.flatMap(({ frames }) => frames);
