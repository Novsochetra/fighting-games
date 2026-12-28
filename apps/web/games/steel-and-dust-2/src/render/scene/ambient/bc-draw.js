import { VIEW_WIDTH } from '../../../config.js';
import { drawFx } from './fx-sprite.js';

// `x` is its middle and `foot` its last row, both on the screen; one heading left is turned round, as they are
// all painted heading right
export function drawStanding(painter, sprites, name, spot) {
  const image = sprites?.[name]?.image;
  if (!image || spot.x + image.width < 0 || spot.x - image.width > VIEW_WIDTH) {
    return;
  }

  const box = {
    x: Math.round(spot.x) - (image.width >> 1),
    y: Math.round(spot.foot) - image.height,
  };
  const look = { alpha: spot.alpha ?? 1, blend: spot.blend ?? 'source-over', flip: spot.flip };
  drawFx(painter, sprites, name, { ...box, ...look, shown: spot.shown });
}

export const cycled = (frames, tick, period = 6) =>
  frames[Math.floor(Math.max(0, tick) / period) % frames.length];
