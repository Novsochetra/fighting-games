import { Rng, noise3 } from '../../sim/core.js';
import { apart } from '../vectors.js';

const SPACING = 285;
const FEWEST = 40;
const MOST = 460;
const GOLDEN = Math.PI * (3 - Math.sqrt(5));
const JITTER = 0.3;
const COUNTRY_WIDTH = 1.7;
const COUNTRY_SHARE = -0.2;
const LONGEST_LINK = 1.95;

function scatter(seed, count, isWanted) {
  const random = new Rng(seed, 501);
  const step = Math.sqrt((4 * Math.PI) / count);
  const spots = [];

  for (let i = 0; i < count; i++) {
    const lift = 1 - (2 * (i + 0.5)) / count + random.range(-JITTER, JITTER) * step;
    const y = Math.min(0.999, Math.max(-0.999, lift));
    const turn = i * GOLDEN + (random.range(-JITTER, JITTER) * step) / Math.sqrt(1 - y * y);
    const flat = Math.sqrt(1 - y * y);
    const at = [flat * Math.cos(turn), y, flat * Math.sin(turn)];
    if (isWanted(at)) {
      spots.push(at);
    }
  }

  return spots;
}

const isRidgeCountry = (seed) => (at) =>
  noise3(at[0] * COUNTRY_WIDTH, at[1] * COUNTRY_WIDTH, at[2] * COUNTRY_WIDTH, seed + 502) >
  COUNTRY_SHARE;

// two hubs are linked when no third one is nearer to both: every group of hubs stays in one piece,
// with a few rings, and no two links cross
function linksOf(spots, longest) {
  const links = [];

  for (let i = 0; i < spots.length; i++) {
    for (let j = i + 1; j < spots.length; j++) {
      const far = apart(spots[i], spots[j]);
      const isLinked =
        far < longest &&
        !spots.some((spot) => apart(spot, spots[i]) < far && apart(spot, spots[j]) < far);
      if (isLinked) {
        links.push([i, j]);
      }
    }
  }

  return links;
}

export function makeNetwork(seed, radius) {
  const wanted = (4 * Math.PI * radius * radius) / (SPACING * SPACING * 0.87);
  const count = Math.round(Math.min(MOST, Math.max(FEWEST, wanted)));
  const spots = scatter(seed, count, isRidgeCountry(seed));

  const random = new Rng(seed, 503);
  const hubs = spots.map((at) => ({
    at,
    rise: random.range(0.3, 0.6),
    width: random.range(18, 34),
  }));
  const longest = LONGEST_LINK * Math.sqrt((4 * Math.PI) / count);
  const links = linksOf(spots, longest).map(([from, to]) => ({
    from,
    to,
    length: apart(spots[from], spots[to]),
    neck: random.range(6.5, 10.5),
    sag: random.range(0.02, 0.16),
    sway: random.range(-0.05, 0.05),
  }));

  return { seed, radius, hubs, links };
}
