import { lastOf } from '../../lib/lists.js';

const TILE = 16;
const STEP = 8;

const lastRise = (hollows) => lastOf(hollows)?.[2];

// the hollows of one arch: a block wide each, their undersides rising in half blocks from `spring`
// at both ends to `crown` in the middle, quickly first and then flatter, as a vault does; blocks
// side by side at one height are one hollow
export function archOf(from, to, { spring, crown, floor }) {
  const blocks = Math.round((to - from) / TILE);
  const hollows = [];
  for (let i = 0; i < blocks; i++) {
    const inward = (2 * Math.min(i, blocks - 1 - i)) / Math.max(1, blocks - 1);
    const height = (crown - spring) * Math.sqrt(1 - (1 - inward) ** 2);
    const rise = spring + Math.round(height / STEP) * STEP;
    const right = from + (i + 1) * TILE;

    if (lastRise(hollows) === rise) {
      lastOf(hollows)[1] = right;
    } else {
      const end = floor === undefined ? [] : [floor];
      hollows.push([right - TILE, right, rise, ...end]);
    }
  }

  return hollows;
}
