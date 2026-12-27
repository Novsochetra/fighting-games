import { screenEdges } from '../fighters/arena-bounds.js';
import { groundAt } from '../stage/terrain.js';
import { FEATHER, TIP, stick } from './krut-feathers.js';

// feathers come down in ranks, this far apart: between two there is room to stand, about half a step
// from where the last rank left it. Where each rank begins, from the screen's left edge, leaves no spot
// that every rank misses, the two corners neither
const APART = 48;
const BEGINS = [12, 36, 20, 44, 28];
export const RAIN = { warn: 44, falls: 14 };
const FADES = 34;
// they neither fall nor come apart as one: how many ticks later than the first of its rank each comes (all are down
// before the next rank is called), and how much longer it stands
const LAGS = [0, 3, 1, 2, 3, 0, 2, 1];
const STANDS = [0, 14, 7, 19, 4, 11, 22, 9];
// out of sight over the screen
const FROM = -TIP;

export function rankColumns(game, rank) {
  const { left, right } = screenEdges(game);
  const first = left + BEGINS[rank % BEGINS.length];

  return Array.from({ length: Math.ceil((right - first) / APART) }, (_, i) => first + i * APART);
}

export function rainFeathers(game, boss, rank) {
  for (const [i, x] of rankColumns(game, rank).entries()) {
    const floor = groundAt(game.terrain, x);
    const turn = (i + rank * 3) % LAGS.length;

    game.projectiles.push({
      kind: 'krutRain',
      x,
      y: floor,
      direction: turn % 2 ? 1 : -1,
      angle: Math.PI / 2,
      speed: 0,
      side: boss.side,
      time: -LAGS[turn],
      damage: FEATHER.damage,
      hitTargets: new Set(),
      fades: FADES + STANDS[turn],
    });
  }

  game.io.sfx('swingSpear', true, { x: boss.x });
}

export const isFallingNow = ({ time }) => time >= RAIN.warn;

// the middle of the feather on its way down
export const rainAt = ({ time, y }) => FROM + ((time - RAIN.warn) / RAIN.falls) * (y - TIP - FROM);

export function fallRain(game, shot) {
  if (shot.time >= RAIN.warn + RAIN.falls) {
    stick(game, shot, shot.x);
  }
}
