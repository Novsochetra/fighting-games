import { drawFx } from './fx-sprite.js';

// an animal cut from a painting, its middle on (x, y); every picture of one looks right, so `flip`
// turns it to fly left
export function drawPaintedAnimal(painter, sprites, name, { x, y, flip = false }) {
  const image = sprites?.[name]?.image;
  if (!image) {
    return;
  }

  const left = Math.round(x) - (image.width >> 1);
  const top = Math.round(y) - (image.height >> 1);
  drawFx(painter, sprites, name, { x: left, y: top, blend: 'source-over', flip });
}
