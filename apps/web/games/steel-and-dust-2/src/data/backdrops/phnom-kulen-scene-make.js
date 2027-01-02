// what one zone's pictures are laid by: `left` is the design's first column from the zone's left wall
// (`designOf`), `art` the zone whose pictures they are. A piece is [name, column, top row], where the
// design has it, and what else its layer does
const HALF_WAY = 0.3;

// a zone's painted rock goes over all that stands behind the fight, and the cave's two broken ends over the rock
// of the zones beside it
export const ROCK_ORDER = 1.01;
export const CAVE_ROCK_ORDER = 1.02;

export function kulenScene({ left, art }) {
  const named = (name) => `pk2-${art}-${name}`;

  // beside the fight, as near as the road itself
  const standing = (pieces, all = {}) =>
    pieces.map(([name, x, top, rest]) => ({
      name: named(name),
      parallax: 1,
      anchor: 'zone',
      once: true,
      shiftX: left + x,
      offsetY: top,
      ...all,
      ...rest,
    }));

  // further off: a piece stands at its design's column as the design's first screen is shown
  const halfWay = (pieces, all = {}) =>
    pieces.map(([name, x, top]) => ({
      name: named(name),
      parallax: HALF_WAY,
      anchor: 'zone',
      once: true,
      fade: true,
      shiftX: Math.round(x + left * HALF_WAY),
      offsetY: top,
      ...all,
    }));

  const far = (rest) => ({ name: named('far'), ...rest });

  return { standing, halfWay, far };
}

// effects drawn just before the first of these layers, over all that is further off and under every
// zone's pieces as near as it is, or one zone's haze would lie on the last things of the zone before
export const withAirBehind = ([first, ...rest], air) => [
  { ...first, airBehind: air, order: first.parallax - 0.01 },
  ...rest,
];

const stalksOn = (left, { from, to, ...rest }) => ({ ...rest, from: left + from, to: left + to });

// columns of the design, as the air counts them from the zone's left wall
export const perchesOn = (left, perches) =>
  perches.map(({ x, stalks, ...perch }) => ({
    ...perch,
    x: left + x,
    ...(stalks && { stalks: stalksOn(left, stalks) }),
  }));
