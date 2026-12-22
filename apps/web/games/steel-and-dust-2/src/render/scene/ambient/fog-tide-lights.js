import { drawFx } from './fx-sprite.js';
import { drawDisc } from './fog-tide-shape.js';

const THROUGH = 40;

const nearFront = (x, front) => x > front - 6 && x < front + THROUGH;

export function drawLampHalos(painter, { sprites, effect, front, cameraX, tick, share, alpha }) {
  const flicker = share < 1 && Math.floor(tick / 5) % 2 ? 0.45 : 0.8;
  for (const [offset, row] of effect.lamps ?? []) {
    const x = offset - cameraX;
    if (nearFront(x, front)) {
      drawFx(painter, sprites, 'halo-amber', { x: x - 24, y: row - 24, alpha: flicker * alpha });
    }
  }
}

export function drawLampDiscs(painter, { front, effect, cameraX, tick, share, amber }) {
  const rolling = share < 1;
  for (const [offset, row] of effect.lamps ?? []) {
    const x = offset - cameraX;
    if (nearFront(x, front)) {
      const flicker = rolling && Math.floor(tick / 5) % 2 ? 0.1 : 0.25;
      painter.use(amber).alpha(flicker);
      drawDisc(painter, { x, y: row, radius: 10 });
      painter.alpha(flicker * 1.6);
      drawDisc(painter, { x, y: row, radius: 4 });
    }
  }
}
