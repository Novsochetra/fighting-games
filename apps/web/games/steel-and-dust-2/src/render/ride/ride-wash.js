import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';

// the light dims as the heroes go down out of it (`wash`, how dark at the bottom), and is back
// as they land
export function drawWash(painter, { art, progress, colors }) {
  if (!art?.wash) {
    return;
  }

  const strength = art.wash * Math.sin(Math.PI * progress);
  painter.alpha(strength).use(colors.wash).rect(0, 0, VIEW_WIDTH, VIEW_HEIGHT);
  painter.alpha(1);
}
