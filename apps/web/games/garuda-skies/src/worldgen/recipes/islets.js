import { wrap } from '../../lib/scalar.js';
import { seededRandom } from '../../lib/random.js';

function isletOf(cellX, cellY, { cells, salt, chance, wide, tall }) {
  const random = seededRandom(wrap(cellY, cells) * 977 + wrap(cellX, cells) * 13 + salt);
  const isThere = random() < chance;

  return {
    x: (cellX + 0.2 + random() * 0.6) / cells,
    y: (cellY + 0.2 + random() * 0.6) / cells,
    radius: wide[0] + random() * (wide[1] - wide[0]),
    tall: isThere ? tall[0] + random() * (tall[1] - tall[0]) : 0,
  };
}

export function islets(mapX, mapY, settings) {
  const { cells, floor } = settings;
  const homeX = Math.floor(mapX * cells);
  const homeY = Math.floor(mapY * cells);
  let highest = floor;

  for (let i = 0; i < 9; i++) {
    const islet = isletOf(homeX + (i % 3) - 1, homeY + Math.floor(i / 3) - 1, settings);
    const gapX = (mapX - islet.x) / islet.radius;
    const gapY = (mapY - islet.y) / islet.radius;
    const gap = gapX * gapX + gapY * gapY;
    if (islet.tall > 0 && gap < 4) {
      highest = Math.max(highest, islet.tall * (1 - gap));
    }
  }

  return highest;
}
