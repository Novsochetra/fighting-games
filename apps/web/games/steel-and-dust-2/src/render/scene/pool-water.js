import { PAINTED_THEMES } from '../../art/painted-themes/index.js';
import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { POOL_LEVEL } from '../../data/missions/moats.js';
import { poolColors } from './pool-colors.js';
import { drawPoolLine } from './pool-line.js';
import { drawPoolRipples } from './pool-ripples.js';
import { drawPoolStrokes, drawWaterEdge } from './pool-strokes.js';

// a pool's water is seen in the gaps between its piers, and along the shallows its causeway stands
// in: a band from its level to the screen's foot, laid over the feet of what stands in it, with a
// pale line along its top and slow glints on it (the theme's `pool`: body, line, glint), or, where the
// theme names `strokes`, light to dark, still water with a lapping edge
const ALPHA = 0.85;
// waded water (its `foot` is the floor under it) is clear, as its nearer half lies over whoever stands
// in it (wade-water.js); colours may say how clear it is (`clear`, and the nearer half `veil`)
const CLEAR = 0.42;
const GLINT_EVERY = 11;
const GLINT_LENGTH = 3;
// where the theme names a `fade`, the water is as light at its edge as what lies behind it, and darker in
// steps of so many rows toward the viewer
const FADE_ROWS = 3;

function drawBody(painter, { from, to, level, rows }, { body, fade = [] }) {
  const steps = fade.filter((color) => color !== body);
  [...steps, body].forEach((color, step) => {
    const down = step * FADE_ROWS;
    const high = step < steps.length ? Math.min(FADE_ROWS, rows - down) : rows - down;
    if (high > 0) {
      painter.use(color).rect(from, level + down, to - from, high);
    }
  });
}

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

function drawEdge(painter, span, { colors, tick, cameraX }) {
  if (colors.strokes) {
    drawWaterEdge(painter, span, { colors, tick, cameraX });
    painter.alpha(1);
  } else {
    drawPoolLine(painter, span, { color: colors.line, tick });
  }
}

// the water over the foot of a thing that is drawn after the pools, down to the `floor` it rests on
export function drawWaterOver(painter, { from, to, floor }, { theme, cameraX, tick }) {
  const colors = poolColors(theme, cameraX + VIEW_WIDTH / 2);
  if (!colors) {
    return;
  }

  const foot = { from, to, level: POOL_LEVEL };
  painter.alpha(ALPHA);
  drawBody(painter, { ...foot, rows: floor - POOL_LEVEL }, colors);
  drawEdge(painter, foot, { colors, tick, cameraX });
}

function drawSurface(painter, span, { colors, tick, cameraX, ripples }) {
  if (colors.strokes) {
    drawPoolStrokes(painter, span, { colors, tick, cameraX });

    return;
  }

  drawPoolLine(painter, span, { color: colors.line, tick });
  drawGlints(painter, span, { tick, color: colors.glint });
  if (ripples) {
    drawPoolRipples(painter, span, { tick, color: colors.line });
  }
}

function drawWater(painter, span, look) {
  const rows = span.foot ? span.foot - span.level : VIEW_HEIGHT;

  painter.alpha(span.foot ? (look.colors.clear ?? CLEAR) : ALPHA);
  drawBody(painter, { ...span, rows }, look.colors);
  drawSurface(painter, span, look);
}

const inView = ({ from, to }, cameraX) => to > cameraX && from < cameraX + VIEW_WIDTH;

export function drawPools(painter, { water, shallows = [], theme, cameraX, tick, ripples }) {
  const pool = poolColors(theme, cameraX + VIEW_WIDTH / 2);
  if (!pool) {
    return;
  }

  // a pool inside the shallows is already under their water
  const inShallows = (span) => shallows.some(({ from, to }) => span.from >= from && span.to <= to);
  const wet = [
    ...(water ?? []).filter((span) => span.pool && !inShallows(span)),
    ...shallows.map((span) => ({ level: POOL_LEVEL, ...span })),
  ];
  for (const span of wet.filter((each) => inView(each, cameraX))) {
    const colors = PAINTED_THEMES[theme][span.water] ?? pool;
    drawWater(painter, span, { colors, tick, cameraX, ripples });
  }

  painter.alpha(1);
}
