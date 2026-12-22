import { drawDropRings } from './water-rings.js';

const REACH = 6;

export function drawPuddleRings(painter, { effect, tick, cameraX, colors }) {
  const [, glint] = colors.glints;
  for (const spot of effect.spots) {
    const xs = [spot.x - cameraX];
    drawDropRings(painter, {
      xs,
      surface: spot.y,
      tick: tick + spot.x,
      color: glint,
      reach: REACH,
    });
  }

  painter.alpha(1);
}
