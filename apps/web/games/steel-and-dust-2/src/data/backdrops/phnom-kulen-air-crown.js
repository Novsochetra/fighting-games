const LEFT = -296;

// how much of its light the wreck still has while its hunter sleeps
const ASLEEP = 0.3;

// his end puts it out for good, and the first stars come out over it
function shipLight(game) {
  const { duel, yielding } = game?.boss ?? {};

  return yielding ? duel.shipLight : Math.max(ASLEEP, duel?.shipLight ?? 0);
}

// [x, y, how bright]
const STARS = [
  [22, 30, 0.7],
  [64, 9, 1],
  [97, 46, 0.5],
  [141, 21, 0.8],
  [178, 60, 0.5],
  [204, 12, 0.6],
  [236, 38, 1],
  [271, 17, 0.5],
  [302, 55, 0.7],
  [331, 26, 0.9],
  [356, 7, 0.6],
  [371, 44, 0.5],
];

export const FIRST_STARS = [
  { kind: 'firstStars', stars: STARS, power: (game) => game?.boss?.duel?.stars ?? 0 },
];

// the last of the day lies low over the bowl
export const DUSK_HAZE = [
  { kind: 'mist', y: 136, height: 52, drift: 0.24, strength: 0.9, color: 'dusk' },
];

// along each of the four lines in the hull: [from, to], a light every so many columns
const LINES = [
  [456, 71, 470, 86],
  [470, 86, 507, 100],
  [537, 106, 606, 119],
  [509, 127, 607, 139],
  [507, 149, 566, 155],
];
const APART = 15;

function lightsAlong([x, y, toX, toY], line) {
  const count = Math.max(1, Math.round((toX - x) / APART));

  return Array.from({ length: count }, (_, i) => {
    const share = (i + 0.5) / count;

    return {
      ...{ x: LEFT + Math.round(x + (toX - x) * share), y: Math.round(y + (toY - y) * share) },
      ...{ rx: 17, ry: 9, ink: 'star', pulse: 420, phase: line * 60 - i * 24, alpha: 0.75 },
    };
  });
}

// the two lamps that still burn on the rim
const LAMPS = [
  [31, 102, 0],
  [1121, 102, 150],
].map(([x, y, phase]) => ({
  ...{ x: LEFT + x, y, rx: 26, ry: 22, ink: 'star', pulse: 360, phase, alpha: 0.7 },
}));

export const CROWN_AIR = [
  {
    ...{ kind: 'softLights', plane: 'road', lit: true },
    ...{ lights: LINES.flatMap(lightsAlong), power: shipLight },
  },
  { kind: 'softLights', plane: 'road', lit: true, lights: LAMPS },
  {
    ...{ kind: 'motes', plane: 'front', color: 'dusk' },
    ...{ count: 14, drift: 0.9, top: 30, bottom: 180 },
  },
];
