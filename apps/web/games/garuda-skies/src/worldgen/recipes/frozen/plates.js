import { seededRandom } from '../../../lib/random.js';

const SQUARES_AROUND = 9;

function scatterPoints(cells, seed) {
  const random = seededRandom(seed);

  return Float32Array.from({ length: cells * cells * 4 }, () => random());
}

function createPair() {
  const near = { gap: 0, x: 0, y: 0, index: 0 };
  const next = { gap: 0, x: 0, y: 0 };

  const meet = (x, y, index) => {
    const gap = x * x + y * y;
    if (gap >= next.gap) {
      return;
    }

    const isNearest = gap < near.gap;
    next.gap = isNearest ? near.gap : gap;
    next.x = isNearest ? near.x : x;
    next.y = isNearest ? near.y : y;
    if (isNearest) {
      near.gap = gap;
      near.x = x;
      near.y = y;
      near.index = index;
    }
  };

  return { near, next, meet };
}

// The answer is one object used again, as this runs for every cell of the sea.
export function plateReader(cells, seed) {
  const points = scatterPoints(cells, seed);
  const { near, next, meet } = createPair();
  const found = { edge: 0, chance: 0, tone: 0 };

  const meetAround = (spotX, spotY) => {
    const homeX = Math.floor(spotX) - 1;
    const homeY = Math.floor(spotY) - 1;

    for (let i = 0; i < SQUARES_AROUND; i++) {
      const column = homeX + (i % 3);
      const row = homeY + ((i / 3) | 0);
      const index = (((row + cells) % cells) * cells + ((column + cells) % cells)) * 4;
      meet(column + points[index] - spotX, row + points[index + 1] - spotY, index);
    }
  };

  return (mapX, mapY) => {
    near.gap = 9;
    next.gap = 9;
    meetAround(mapX * cells, mapY * cells);

    const apartX = next.x - near.x;
    const apartY = next.y - near.y;
    const apart = Math.sqrt(apartX * apartX + apartY * apartY);
    found.edge = (next.gap - near.gap) / (2 * Math.max(apart, 0.05));
    found.chance = points[near.index + 2];
    found.tone = points[near.index + 3];

    return found;
  };
}
