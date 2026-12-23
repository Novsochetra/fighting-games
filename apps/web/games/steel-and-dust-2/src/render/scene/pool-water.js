import { PAINTED_THEMES } from '../../art/painted-themes/index.js';
import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { POOL_LEVEL } from '../../data/missions/moats.js';
import { drawPoolRipples } from './pool-ripples.js';

// a pool's water is seen in the gaps between its piers, and along the shallows its causeway stands
// in: a band from its level to the screen's foot, laid over the feet of what stands in it, with a
// pale line along its top and slow glints on it (the theme's `pool`: body, line, glint)
const ALPHA = 0.85;
// waded water (its `foot` is the floor under it) is clear, as its nearer half lies over whoever stands
// in it (wade-water.js)
const CLEAR = 0.42;
const GLINT_EVERY = 11;
const GLINT_LENGTH = 3;
// a little standing water has no whole line along its top (a span's `dashed`): it lies in lengths, none
// as long as the next, that draw together and apart
const DASHES = [9, 4, 14, 3, 6, 19, 5];
const GAPS = [4, 7, 3, 6];
const BETWEEN = 0.16;

function drawGlints(painter, span, { tick, color }) {
  painter.use(color).alpha(0.7);
  for (let x = span.from + 3; x < span.to - GLINT_LENGTH; x += GLINT_EVERY) {
    const row = span.level + 3 + ((x * 7 + Math.floor(tick / 20)) % 9);
    const shift = Math.floor(tick / 30 + x) % 3;
    if (row < (span.foot ?? VIEW_HEIGHT)) {
      painter.rect(x + shift, row, GLINT_LENGTH, 1);
    }
  }
}

function drawDashes(painter, span, tick) {
  let x = span.from;
  for (let turn = 0; x < span.to; turn++) {
    const long = DASHES[turn % DASHES.length] + Math.round(Math.sin(tick / 46 + turn * 2));
    painter.rect(x, span.level, Math.min(long, span.to - x), 1);
    x += long + GAPS[turn % GAPS.length];
  }
}

function drawLine(painter, span, tick) {
  painter.alpha(span.dashed ? BETWEEN : 1);
  painter.rect(span.from, span.level, span.to - span.from, 1);
  if (span.dashed) {
    painter.alpha(1);
    drawDashes(painter, span, tick);
  }
}

// the water of one span, down to the screen's foot or, waded, to its own floor
function drawWater(painter, span, { colors, tick }) {
  const width = span.to - span.from;
  const depth = span.foot ? span.foot - span.level : VIEW_HEIGHT;

  painter.alpha(span.foot ? CLEAR : ALPHA).use(colors.body);
  painter.rect(span.from, span.level, width, depth);
  painter.use(colors.line);
  drawLine(painter, span, tick);
}

const inView = ({ from, to }, cameraX) => to > cameraX && from < cameraX + VIEW_WIDTH;

export function drawPools(painter, { water, shallows = [], theme, cameraX, tick, ripples }) {
  const look = PAINTED_THEMES[theme];
  if (!look?.pool) {
    return;
  }

  // a pool inside the shallows is already under their water
  const inShallows = (span) => shallows.some(({ from, to }) => span.from >= from && span.to <= to);
  const wet = [
    ...(water ?? []).filter((span) => span.pool && !inShallows(span)),
    ...shallows.map((span) => ({ level: POOL_LEVEL, ...span })),
  ];
  for (const span of wet.filter((each) => inView(each, cameraX))) {
    const colors = look[span.water] ?? look.pool;
    drawWater(painter, span, { colors, tick });
    drawGlints(painter, span, { tick, color: colors.glint });
    if (ripples) {
      drawPoolRipples(painter, span, { tick, color: colors.line });
    }
  }

  painter.alpha(1);
}
