import { VIEW_HEIGHT, VIEW_WIDTH } from '../../../config.js';
import { drawRain } from './rain.js';

// clipped to one stretch of its zone, so the rain stops under a roof
export function drawRainSpan(painter, air) {
  const { effect, cameraX, game } = air;
  const left = effect.from - cameraX;
  const right = effect.to - cameraX;
  // on a ride the zone scrolls past but its air stays on the screen, so a span's clip would
  // stand as a pale column of rain over the shaft
  if (game?.stage?.exit?.phase === 'ride' || right <= 0 || left >= VIEW_WIDTH) {
    return;
  }

  const { context } = painter;
  context.save();
  context.beginPath();
  context.rect(left, 0, right - left, VIEW_HEIGHT);
  context.clip();
  drawRain(painter, air);
  context.restore();
}
