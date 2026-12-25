import { clamp, lerp, noise3, smooth } from '../../sim/core.js';
import { unit } from '../vectors.js';
import { cellOf, placeOnLink } from './cells.js';
import {
  CLIFF,
  CUT_WIDTH,
  HUB_REACH,
  MOST_LINKS,
  NOISE_KEYS,
  RAGGED,
  ROLL,
  TALUS,
  WARP,
} from './shape.js';

export const NO_RIDGE = Object.freeze({ lift: 0, crest: 0, path: 1e3 });

export function flankShare(beyond) {
  const cliff = 1 - smooth(0, CLIFF.width, beyond);
  const talus = 1 - clamp((beyond - TALUS.from) / TALUS.width);

  return CLIFF.share * cliff + (1 - CLIFF.share) * talus * talus;
}

export function crestTop([first, second, third, fourth], share) {
  const step = share * 3;

  return (
    first +
    (second - first) * smooth(0, 1, step) +
    (third - second) * smooth(1, 2, step) +
    (fourth - third) * smooth(2, 3, step)
  );
}

function warped(at, { radius, seed }) {
  const wave = radius / WARP.width;
  const move = WARP.reach / radius;
  const shift = (id) => move * noise3(at[0] * wave, at[1] * wave, at[2] * wave, seed + id);

  return unit([
    at[0] + shift(NOISE_KEYS.warp),
    at[1] + shift(NOISE_KEYS.warp + 1),
    at[2] + shift(NOISE_KEYS.warp + 2),
  ]);
}

const ripple = (at, { width, reach }, { radius, seed }) => {
  const wave = radius / width;

  return reach * noise3(at[0] * wave, at[1] * wave, at[2] * wave, seed);
};

// folded where the noise crosses nothing, which cuts the cliffs into sharp standing pillars
const folded = (at, shape, place) => 2 * Math.abs(ripple(at, shape, place)) - shape.reach * 0.35;

function widthAt(link, hubs, { share, radius }) {
  const [from, to] = [hubs[link.from], hubs[link.to]];
  const long = link.length * radius;
  const near = (far) => 1 - smooth(0, HUB_REACH, far);

  return (
    link.neck +
    (from.width - link.neck) * near(share * long) +
    (to.width - link.neck) * near((1 - share) * long)
  );
}

export function ridgeAt(ridges, at, base) {
  const { network, cells, crests } = ridges;
  if (!cells.isNear[cellOf(at)]) {
    return NO_RIDGE;
  }

  const { hubs, links, radius, seed } = network;
  const spot = warped(at, network);
  const start = cellOf(spot) * MOST_LINKS;
  const rag =
    folded(at, RAGGED[0], { radius, seed: seed + NOISE_KEYS.ragged }) +
    folded(at, RAGGED[1], { radius, seed: seed + NOISE_KEYS.ragged + 1 });
  let [up, cut, crest, path] = [0, 0, 0, 1e3];

  for (let i = start; i < start + MOST_LINKS && cells.lists[i] >= 0; i++) {
    const link = links[cells.lists[i]];
    const { tops, life } = crests[cells.lists[i]];
    const { share, far } = placeOnLink(spot, hubs[link.from].at, hubs[link.to].at);
    const beyond = far * radius - widthAt(link, hubs, { share, radius }) - rag;
    const rise = crestTop(tops, share) - base;

    up = Math.max(up, rise * life * flankShare(beyond));
    cut = Math.min(cut, rise * life * (1 - smooth(0, CUT_WIDTH, beyond)));
    crest = Math.max(crest, life * (1 - smooth(-3, 2, beyond)));
    path = Math.min(path, lerp(1e3, far * radius, life > 0.5 ? 1 : 0));
  }

  const roll = ripple(at, ROLL, { radius, seed: seed + NOISE_KEYS.roll }) * crest;

  return { lift: up + cut + roll / ridges.relief, crest, path };
}
