import { bossTurned } from '../../../sim/brains/enemy/boss-kit.js';
import { drawFx } from './fx-sprite.js';

// `index` 0 is the rightmost lamp, the first lit
export function lampShare({ effect, heroOffset, boss, index }) {
  if (boss) {
    return bossTurned(boss) && boss.state !== 'ko' ? 0 : 1;
  }

  const start = effect.lightFrom + index * effect.step;

  return Math.max(0, Math.min(1, (heroOffset - start) / effect.ramp));
}

const catching = (share, tick) => (share < 1 ? share * (0.4 + 0.6 * ((tick >> 2) & 1)) : 1);

// full strength, as the picture's own cover peaks near 0.4
const POOL_ALPHA = 1;

function drawPool(painter, { lamp, alpha, screenX, sprites }) {
  const pool = sprites?.['pool-amber']?.image;
  if (pool) {
    const { y, width } = lamp.pool;
    const height = Math.round((pool.height * width) / pool.width);
    const box = { x: screenX - width / 2, y: y - height / 2, width, height };
    drawFx(painter, sprites, 'pool-amber', {
      ...box,
      alpha: alpha * POOL_ALPHA,
      blend: 'source-over',
    });
  }
}

function drawGlass(painter, { lamp, alpha, screenX, colors }) {
  painter
    .use(colors.lamps[0])
    .alpha(alpha)
    .rect(screenX - 4, lamp.head - 3, 8, 8);
  painter.use(colors.lamps[1]).rect(screenX - 2, lamp.head - 1, 4, 4);
}

// a lamp may carry a smaller or larger halo (`halo`, a share of the picture's size), so lamps side
// by side do not read as one stamped disc (Koh Rong's village, round 9, row 7)
export function haloBox(halo, lamp, screenX) {
  const scale = lamp.halo ?? 1;
  const width = Math.round(halo.width * scale);
  const height = Math.round(halo.height * scale);

  return { x: screenX - width / 2, y: lamp.head - height / 2, width, height };
}

function drawLamp(painter, at) {
  drawPool(painter, at);

  const { lamp, alpha, screenX, sprites } = at;
  const halo = sprites?.['halo-amber']?.image;
  if (halo) {
    drawFx(painter, sprites, 'halo-amber', { ...haloBox(halo, lamp, screenX), alpha });
  }

  if (lamp.glass) {
    drawGlass(painter, at);
  }
}

export function drawLampIntro(painter, { effect, tick, cameraX, colors, game, sprites }) {
  const hero = game?.player;
  if (!hero) {
    return;
  }

  const heroOffset = hero.x - (Math.round(game.camera.x) - cameraX);
  effect.lamps.forEach((lamp, index) => {
    const share = lampShare({ effect, heroOffset, boss: game.boss, index });
    if (share > 0) {
      const alpha = catching(share, tick + index * 3);
      drawLamp(painter, { lamp, alpha, screenX: lamp.x - cameraX, colors, sprites });
    }
  });

  painter.alpha(1);
}
