import { PAINTED_THEMES } from '../../art/painted-themes/index.js';
import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { POOL_LEVEL } from '../../data/missions/moats.js';
import { drawPoolRipples } from './pool-ripples.js';

// a pool's water is seen in the gaps between its piers, and along the shallows its causeway stands
// in: a band from its level to the screen's foot, laid over the feet of what stands in it, with a
// pale line along its top and slow glints on it (the theme's `pool`: body, line, glint)
const ALPHA = 0.85;
const GLINT_EVERY = 11;
const GLINT_LENGTH = 3;

function drawGlints(painter, span, { tick, color }) {
  painter.use(color).alpha(0.7);
  for (let x = span.from + 3; x < span.to - GLINT_LENGTH; x += GLINT_EVERY) {
    const row = span.level + 3 + ((x * 7 + Math.floor(tick / 20)) % 9);
    const shift = Math.floor(tick / 30 + x) % 3;
    if (row < VIEW_HEIGHT) {
      painter.rect(x + shift, row, GLINT_LENGTH, 1);
    }
  }
}

export function drawPools(painter, { water, shallows = [], theme, cameraX, tick, ripples }) {
  const colors = PAINTED_THEMES[theme]?.pool;
  if (!colors) {
    return;
  }

  // a pool inside the shallows is already under their water
  const inShallows = (span) => shallows.some(({ from, to }) => span.from >= from && span.to <= to);
  const wet = [
    ...(water ?? []).filter((span) => span.pool && !inShallows(span)),
    ...shallows.map((span) => ({ ...span, level: POOL_LEVEL })),
  ];
  for (const span of wet) {
    if (span.to > cameraX && span.from < cameraX + VIEW_WIDTH) {
      const width = span.to - span.from;
      painter.alpha(ALPHA).use(colors.body).rect(span.from, span.level, width, VIEW_HEIGHT);
      painter.alpha(1).use(colors.line).rect(span.from, span.level, width, 1);
      drawGlints(painter, span, { tick, color: colors.glint });
      if (ripples) {
        drawPoolRipples(painter, span, { tick, color: colors.line });
      }
    }
  }

  painter.alpha(1);
}
