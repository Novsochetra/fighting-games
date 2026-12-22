import { clamp } from '../lib/scalar.js';

export const MATCH_SIZE = 40;
const FARTHEST_PARTNER = 0.014;
const DITHER_COST = 0.16;

const toLinear = (channel) => {
  const value = channel / 255;

  return value <= 0.04045 ? value / 12.92 : ((value + 0.055) / 1.055) ** 2.4;
};

// Oklab: equal steps in it look equally far apart to an eye.
function toPerceptual(color) {
  const [red, green, blue] = color.map(toLinear);
  const long = Math.cbrt(0.4122 * red + 0.5363 * green + 0.0514 * blue);
  const medium = Math.cbrt(0.2119 * red + 0.6807 * green + 0.1074 * blue);
  const short = Math.cbrt(0.0883 * red + 0.2817 * green + 0.63 * blue);

  return [
    0.2105 * long + 0.7936 * medium - 0.0041 * short,
    1.978 * long - 2.4286 * medium + 0.4506 * short,
    0.0259 * long + 0.7828 * medium - 0.8087 * short,
  ];
}

const gapBetween = (first, second) =>
  (first[0] - second[0]) ** 2 + (first[1] - second[1]) ** 2 + (first[2] - second[2]) ** 2;

function nearestTone(target, tones) {
  let nearest = 0;
  for (let i = 1; i < tones.length; i++) {
    if (gapBetween(tones[i], target) < gapBetween(tones[nearest], target)) {
      nearest = i;
    }
  }

  return nearest;
}

function tryPartner(target, main, tone) {
  const reach = tone.map((value, i) => value - main[i]);
  const length = gapBetween(tone, main);
  const along = reach.reduce((sum, value, i) => sum + (target[i] - main[i]) * value, 0);
  const share = clamp(along / length, 0, 0.5);
  const mixed = main.map((value, i) => value + reach[i] * share);

  return { share, miss: gapBetween(mixed, target) + length * share * DITHER_COST };
}

export function ditherPair(target, tones) {
  const nearest = nearestTone(target, tones);
  const main = tones[nearest];
  let best = { partner: nearest, share: 0, miss: gapBetween(main, target) };

  for (let i = 0; i < tones.length; i++) {
    if (i === nearest || gapBetween(tones[i], main) > FARTHEST_PARTNER) {
      continue;
    }

    const tried = tryPartner(target, main, tones[i]);
    if (tried.miss < best.miss) {
      best = { partner: i, ...tried };
    }
  }

  return { nearest, partner: best.partner, share: best.share };
}

export function paletteMatch({ colors }) {
  const cells = new Uint8Array(MATCH_SIZE ** 3 * 4);
  const tones = colors.map(toPerceptual);

  for (let index = 0; index < MATCH_SIZE ** 3; index++) {
    const steps = [
      index % MATCH_SIZE,
      Math.floor(index / MATCH_SIZE) % MATCH_SIZE,
      Math.floor(index / MATCH_SIZE / MATCH_SIZE),
    ];
    const target = toPerceptual(steps.map((step) => (step / (MATCH_SIZE - 1)) * 255));
    const { nearest, partner, share } = ditherPair(target, tones);
    cells.set([nearest, partner, 255 * share], index * 4);
  }

  return { cells };
}
