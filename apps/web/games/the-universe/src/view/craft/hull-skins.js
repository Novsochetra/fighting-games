import { lerp } from '../../sim/core.js';
import { faceSkin, laid, limbSkin } from '../sculpt/skins.js';

// The ship's nose is ahead, along z, so its bodies are limbs laid down: a ring's front is their top.
const lying = ([x, along, up]) => [x, up, along];

const body = (rows, square) =>
  rows.map(([y, wide, front, back, depth = 0, x = 0]) => ({
    y,
    wide,
    front,
    back,
    depth,
    x,
    square,
  }));

function bodySkins(rings) {
  return {
    round: laid(limbSkin(rings), lying),
    above: laid(faceSkin(rings, 1), lying),
    below: laid(faceSkin(rings, -1), lying),
  };
}

export const hull = bodySkins(
  body(
    [
      [6.95, 0.16, 0.08, 0.08, -0.3],
      [6.8, 0.34, 0.2, 0.16, -0.29],
      [6.2, 0.68, 0.42, 0.32, -0.25],
      [5.2, 1.04, 0.72, 0.5, -0.18],
      [4, 1.36, 0.98, 0.68, -0.1],
      [2.6, 1.6, 1.2, 0.84, -0.04],
      [0.8, 1.76, 1.36, 0.98],
      [-1.4, 1.8, 1.46, 1.06],
      [-3.4, 1.7, 1.42, 1.04],
      [-4.8, 1.45, 1.2, 0.95],
      [-5.2, 1.15, 0.95, 0.75],
    ],
    2.9,
  ),
);

export const spine = bodySkins(
  body(
    [
      [1.7, 0.5, 0.3, 0.6, 1.1],
      [1.35, 0.8, 0.85, 0.6, 1.1],
      [0.7, 0.98, 1.08, 0.6, 1.1],
      [-1, 1.06, 1.1, 0.6, 1.1],
      [-3.2, 1.04, 1, 0.6, 1.1],
      [-4.7, 1, 0.84, 0.6, 1.1],
      [-5.55, 0.92, 0.7, 0.5, 1.1],
      [-5.75, 0.7, 0.45, 0.3, 1.1],
    ],
    3.4,
  ),
);

export const canopy = bodySkins(
  body(
    [
      [5.15, 0.12, 0.06, 0.2, 0.52],
      [4.9, 0.36, 0.34, 0.2, 0.5],
      [4.3, 0.66, 0.84, 0.3, 0.5],
      [3.4, 0.86, 1.28, 0.3, 0.52],
      [2.4, 0.93, 1.56, 0.3, 0.55],
      [1.5, 0.9, 1.62, 0.3, 0.55],
      [0.9, 0.84, 1.5, 0.3, 0.55],
    ],
    2.3,
  ),
);

export const shoulder = (side) =>
  bodySkins(
    body(
      [
        [1.75, 0.26, 0.22, 0.22, -0.12, side * 1.72],
        [1.6, 0.44, 0.38, 0.36, -0.12, side * 1.8],
        [0.7, 0.74, 0.68, 0.64, -0.1, side * 1.98],
        [-1, 0.9, 0.84, 0.82, -0.08, side * 2.05],
        [-3.4, 0.9, 0.84, 0.86, -0.1, side * 2.05],
        [-4.6, 0.8, 0.72, 0.76, -0.14, side * 1.95],
        [-4.95, 0.6, 0.5, 0.52, -0.16, side * 1.85],
      ],
      4,
    ),
  );

const spread =
  (side) =>
  ([along, span, up]) => [side * span, up, along];

const wingRing = ([y, x, wide, front, depth]) => ({ y, x, wide, front, depth, square: 1.9 });

const wingRings = [
  wingRing([1.6, -1.35, 2.45, 0.3, -0.12]),
  wingRing([2.9, -1.6, 2.08, 0.26, -0.08]),
  wingRing([5, -1.96, 1.5, 0.18, 0.02]),
  wingRing([7.3, -2.32, 0.98, 0.13, 0.14]),
];

export const wing = (side) => ({
  round: laid(limbSkin(wingRings), spread(side)),
  above: laid(faceSkin(wingRings, 1), spread(side)),
  below: laid(faceSkin(wingRings, -1), spread(side)),
});

function chordAt(span) {
  const next = Math.max(
    1,
    wingRings.findIndex(({ y }) => y >= span),
  );
  const [from, to] = [wingRings[next - 1], wingRings[next]];
  const share = (span - from.y) / (to.y - from.y);

  return { middle: lerp(from.x, to.x, share), half: lerp(from.wide, to.wide, share) };
}

// -1 is the trailing edge, 1 the leading one
export function onWing([share, span]) {
  const { middle, half } = chordAt(span);

  return [middle + share * half, span];
}

export const pod = (side) =>
  laid(
    limbSkin(
      body(
        [
          [-0.75, 0.13, 0.26, 0.26],
          [-0.95, 0.21, 0.42, 0.4],
          [-3.5, 0.22, 0.46, 0.44],
          [-3.75, 0.17, 0.36, 0.34],
        ].map(([y, ...sizes]) => [y, ...sizes, 0.16, side * 7.42]),
        5,
      ),
    ),
    lying,
  );
