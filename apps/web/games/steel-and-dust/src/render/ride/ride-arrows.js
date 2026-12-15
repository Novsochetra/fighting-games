import { drawFx } from '../scene/ambient/fx-sprite.js';
import { trait } from '../scene/ambient/motion.js';

// positions are kept on the wall (a row of the wall is a row of the screen less the ride's
// scroll), so a struck arrow never slides on it
const FLIGHT = 0.03;
const SPACING = 0.008;
const SHAFT = 13;
const GLOW = 22;
const SALT = 4100;

function arrowsOf(event) {
  const [from, to] = event.during;
  const volleys = event.volleys ?? 3;
  const each = event.each ?? 3;

  return Array.from({ length: volleys * each }, (_, i) => {
    const volley = Math.floor(i / each);
    const seed = SALT + i * 7;

    return {
      launch: from + (volley * (to - from)) / volleys + (i % each) * SPACING,
      from: [300 + trait(seed, 0) * 90, 236],
      to: [40 + trait(seed, 1) * 300, 30 + trait(seed, 2) * 110],
    };
  });
}

function arrowAt(arrow, { progress, travel }) {
  const share = Math.min(1, (progress - arrow.launch) / FLIGHT);

  const startY = arrow.from[1] - arrow.launch * travel;
  const endY = arrow.to[1] - (arrow.launch + FLIGHT) * travel;
  const wallY = startY + (endY - startY) * share;

  const x = arrow.from[0] + (arrow.to[0] - arrow.from[0]) * share;

  return { x, y: wallY + progress * travel, struck: share >= 1 };
}

function drawShaft(painter, { arrow, at, colors }) {
  const dx = arrow.to[0] - arrow.from[0];
  const dy = arrow.to[1] - arrow.from[1];
  const length = Math.hypot(dx, dy);
  const shown = at.struck ? SHAFT - 3 : SHAFT;

  painter.use(colors.ropeEdge);
  for (let step = 1; step <= shown; step++) {
    painter.rect(
      Math.round(at.x - (dx / length) * step),
      Math.round(at.y - (dy / length) * step),
      1,
      1,
    );
  }
}

function drawFlame(painter, { at, tick, colors, sprites }) {
  const x = Math.round(at.x);
  const y = Math.round(at.y);

  const glow = { x: x - GLOW / 2, y: y - GLOW / 2 - 2, width: GLOW, height: GLOW, alpha: 0.9 };
  drawFx(painter, sprites.fx, sprites.glow, glow);

  const flicker = Math.sin(tick * 0.6 + at.x) > 0;
  painter.use(colors.glow).rect(x - 2, y - 2, 4, 3);
  painter.use(colors.ring).rect(x - 1, y - (flicker ? 5 : 4), 3, flicker ? 4 : 3);
  painter.use(colors.core).rect(x, y - (flicker ? 4 : 3), 1, 2);
}

export function drawArrows(painter, { event, layout, tick, look }) {
  const { progress, travel } = layout;
  const { colors, sprites } = look;

  for (const arrow of arrowsOf(event)) {
    const at = progress >= arrow.launch ? arrowAt(arrow, { progress, travel }) : null;
    if (at && at.y > -12 && at.y < 232) {
      drawShaft(painter, { arrow, at, colors });
      drawFlame(painter, { at, tick, colors, sprites: { fx: sprites, glow: event.glow } });
    }
  }
}
