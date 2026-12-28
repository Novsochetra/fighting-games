import { WALL_SOLDIER_COLORS as COLORS } from '../../art/wall-soldier-colors.js';
import { shake } from '../fx/camera-fx.js';
import { fxBetween, fxRandom } from '../fx/fx-random.js';

const HALF_WIDE = 11;
const TALL = 32;

const pick = (game, colors) => colors[Math.floor(fxRandom(game) * colors.length)];

function grain(game, { x, y, vx = 0, vy = 0 }) {
  game.particles.push({
    kind: 'grit',
    x,
    y,
    vx,
    vy,
    bounced: false,
    resting: false,
    life: 60,
    maxLife: 60,
    color: pick(game, COLORS.grains),
  });
}

function puff(game, { x, y, vx, size = 2, life = 26 }) {
  game.particles.push({
    kind: 'dust',
    x,
    y,
    vx,
    vy: -fxBetween(game, 0.05, 0.4),
    life,
    maxLife: life,
    size,
    color: pick(game, COLORS.dust),
  });
}

export function trickle(game, { x, y }) {
  const side = fxRandom(game) < 0.5 ? -1 : 1;
  const up = fxBetween(game, 4, TALL);
  grain(game, { x: x + side * fxBetween(game, HALF_WIDE - 4, HALF_WIDE), y: y - up });
}

export function breakFree(game, { x, y }) {
  for (let i = 0; i < 12; i++) {
    const side = i % 2 ? 1 : -1;
    grain(game, {
      x: x + side * HALF_WIDE,
      y: y - fxBetween(game, 4, TALL),
      vx: side * fxBetween(game, 0.2, 1),
      vy: -fxBetween(game, 0, 1),
    });
  }

  for (let i = 0; i < 5; i++) {
    puff(game, {
      x: x + fxBetween(game, -9, 9),
      y: y - fxBetween(game, 0, 20),
      vx: fxBetween(game, -0.3, 0.3),
    });
  }

  game.io.sfx('crumble', false, { vol: 0.7, x });
  shake(game, 1, 6);
}

// a `soft` one only sets a foot down
export function thud(game, { x, y, soft = false }) {
  for (let i = 0; i < (soft ? 5 : 14); i++) {
    const side = i % 2 ? 1 : -1;
    puff(game, {
      x: x + side * fxBetween(game, 3, 10),
      y: y - 1,
      vx: side * fxBetween(game, 0.4, 1.9),
      size: i < 6 ? 4 : 2,
      life: 30,
    });
  }

  if (soft) {
    game.io.sfx('blunt', false, { vol: 0.5, x });
    return;
  }

  for (let i = 0; i < 6; i++) {
    grain(game, { x, y: y - 2, vx: fxBetween(game, -1.6, 1.6), vy: -fxBetween(game, 1, 2.4) });
  }

  game.io.sfx('heavy', false, { x });
  shake(game, 3, 10);
}

export const settle = (game, { x, y }) => thud(game, { x, y, soft: true });

export function shower(game, { x, y }) {
  for (let i = 0; i < 16; i++) {
    game.particles.push({
      kind: 'mote',
      x: x + fxBetween(game, -HALF_WIDE, HALF_WIDE),
      y: y - fxBetween(game, 0, TALL),
      vx: fxBetween(game, -0.2, 0.2),
      vy: fxBetween(game, 0.1, 0.7),
      life: 30,
      maxLife: 30,
      color: pick(game, COLORS.motes),
    });
  }

  game.io.sfx('reform', false, { vol: 0.6, x });
}
