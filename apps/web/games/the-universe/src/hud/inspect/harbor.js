import { starState } from '../../sim/galaxy.js';
import { isAlone } from '../../sim/star-fate.js';

const LIT = ['new', 'alive'];

export function harborAmong(stars, { now, visited }) {
  const lit = stars.filter((star) => LIT.includes(starState(star, now)));

  return lit.find(({ id }) => visited[id]) ?? lit.find((star) => !isAlone(star)) ?? lit[0] ?? null;
}
