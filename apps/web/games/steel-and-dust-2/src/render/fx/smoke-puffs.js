import { EMBER_FLASH, SMOKE_PUFF } from '../../art/smoke-colors.js';

const SWELL_OVER_LIFE = 3;
// its last third comes apart pixel by pixel, never by going see-through
const BREAKING = 0.35;

function puffTone(column, row, radius) {
  const lit = Math.hypot(column + radius * 0.35, row + radius * 0.4);

  if (Math.hypot(column, row) > radius - 0.8) {
    return lit < radius * 0.9 ? SMOKE_PUFF.body : SMOKE_PUFF.edge;
  }

  return lit < radius * 0.55 ? SMOKE_PUFF.light : SMOKE_PUFF.body;
}

function puffPixel(painter, { left, top, column, row, radius }) {
  if (Math.hypot(column, row) <= radius + 0.3) {
    painter.use(puffTone(column, row, radius)).rect(left + column, top + row, 1, 1);
  }
}

function smokePuff(painter, { x, y, size, life, maxLife }) {
  const share = life / maxLife;
  const radius = Math.round(size + (1 - share) * SWELL_OVER_LIFE);
  const left = Math.round(x);
  const top = Math.round(y);

  for (let row = -radius; row <= radius; row++) {
    for (let column = -radius; column <= radius; column++) {
      if (share > BREAKING || (column + row) & 1) {
        puffPixel(painter, { left, top, column, row, radius });
      }
    }
  }
}

function ray(painter, [x, y], reach, wide) {
  painter.rect(x - reach, y, reach * 2 + 1, wide).rect(x, y - reach, wide, reach + 2);
}

function emberFlash(painter, { x, y, life, maxLife }) {
  const spot = [Math.round(x), Math.round(y)];
  const reach = 4 + Math.round((maxLife - life) * 1.2);

  ray(painter.use(EMBER_FLASH.coal), spot, reach, 2);
  ray(painter.use(EMBER_FLASH.flame), spot, Math.round(reach * 0.65), 2);
  ray(painter.use(EMBER_FLASH.core), spot, Math.round(reach * 0.3), 1);
}

export const SMOKE_PARTICLE_DRAWS = { smokePuff, emberFlash };
