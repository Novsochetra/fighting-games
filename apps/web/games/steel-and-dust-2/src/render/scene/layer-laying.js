import { stirOf } from './last-fall.js';

export const layerStrength = (layer, game) =>
  Math.min(1, (layer.alpha ?? 1) * stirOf(layer.stirs, game));

// the canvas is touched only for what a layer asks for, so a plain one costs nothing more
export function laidWith(context, { alpha = 1, veiled, blend }, draw) {
  const thinned = veiled || alpha < 1;
  if (thinned) {
    context.globalAlpha = alpha;
  }

  if (blend) {
    context.globalCompositeOperation = blend;
  }

  draw();

  if (blend) {
    context.globalCompositeOperation = 'source-over';
  }

  if (thinned) {
    context.globalAlpha = 1;
  }
}
