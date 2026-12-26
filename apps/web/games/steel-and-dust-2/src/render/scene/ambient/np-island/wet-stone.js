import { hashInt } from '../../../../lib/math.js';
import { pavingOf } from '../../../../sim/bosses/false-naga-places.js';

const CELL = 3;
const DRIES = 170;
const DRIPS = 120;
const HALF_WAVE = 12;
const EDGE = 5;
const FALLS = 26;

const wetAt = new WeakMap();

// the stones a wave of its has gone over, each with the tick it last did: `game.projectiles` knows
// only the waves still rolling, and wet stone outlasts them
export function soakedCells(game, tick) {
  const soaked = wetAt.get(game) ?? new Map();
  wetAt.set(game, soaked);

  for (const { kind, x } of game.projectiles ?? []) {
    if (kind === 'falseNagaWave') {
      for (let at = x - HALF_WAVE; at <= x + HALF_WAVE; at += CELL) {
        soaked.set(Math.floor(at / CELL), tick);
      }
    }
  }

  for (const [cell, since] of soaked) {
    if (tick - since > DRIES || tick < since) {
      soaked.delete(cell);
    }
  }

  return soaked;
}

function drawCell(painter, { x, row, age, seed }, [deep, , pale, glint]) {
  painter.alpha(0.42 * (1 - age / DRIES)).use(deep);
  painter.rect(x, row, CELL, EDGE - (seed % 2));

  if (seed % 5 === 0 && age < DRIPS) {
    painter.alpha(1 - age / DRIPS).use(glint);
    painter.rect(x, row, 2, 1);
  }

  if (seed % 4 === 0 && age < DRIPS) {
    const down = (age * 0.7 + seed) % FALLS;
    painter.alpha(0.85 * (1 - age / DRIPS)).use(pale);
    painter.rect(x + 1, Math.round(row + EDGE + down), 1, 2 + (seed % 2));
  }

  painter.alpha(1);
}

export function drawWetStone(painter, { game, tick, cameraX, zoneLeft = 0, colors }) {
  if (!game?.boss?.pool) {
    return;
  }

  const { left, right, row } = pavingOf(game);
  for (const [cell, since] of soakedCells(game, tick)) {
    const at = cell * CELL;
    if (at >= left - 8 && at < right) {
      const x = Math.round(at - zoneLeft - cameraX);
      const seed = hashInt(cell * 131) % 97;
      drawCell(painter, { x, row, age: tick - since, seed }, colors.cisternWater);
    }
  }
}
