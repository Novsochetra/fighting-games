import { GONG_COLORS } from '../../art/gong-colors.js';
import { easeOutCubic } from '../../lib/math.js';

// how far behind the front each ring of one stroke runs
const TRAILS = [0, 0.16, 0.34];
const INKS = [GONG_COLORS.flash, GONG_COLORS.bright, GONG_COLORS.bronze];
const DOTS = 72;

// one circle of whole pixels, broken at its crown and foot so it reads as sound and not as a shield
function circle(painter, { x, y }, radius, size) {
  for (let i = 0; i < DOTS; i++) {
    const angle = (i / DOTS) * Math.PI * 2;
    if (Math.abs(Math.cos(angle)) < 0.34) {
      continue;
    }

    const dx = Math.round(Math.cos(angle) * radius);
    const dy = Math.round(Math.sin(angle) * radius * 0.82);
    painter.rect(x + dx, y + dy, size, size);
  }
}

export function drawSoundRing(painter, effect, progress) {
  const at = { x: Math.round(effect.x), y: Math.round(effect.y) };
  TRAILS.forEach((trail, i) => {
    const share = progress - trail;
    if (share <= 0) {
      return;
    }

    // it holds bright for most of its run and dies at the end
    painter.alpha(Math.max(0, 1 - progress * progress) * (1 - i * 0.18));
    painter.use(INKS[i]);
    circle(painter, at, 5 + easeOutCubic(share) * effect.reach, i === 0 && share < 0.75 ? 2 : 1);
  });

  painter.alpha(1);
}
