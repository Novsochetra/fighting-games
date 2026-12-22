const RING_TICKS = 36;
const RING_REACH = 14;
const DROP_TICKS = 70;
const GLINT_LENGTH = 10;
const GLINT_TICKS = 260;

// still water is seen edge-on: a ring is two dashes on the surface row and its front a row under
export function ringDashes(x, surface, grow, reach = RING_REACH) {
  const half = Math.round(3 + grow * reach);
  const dash = Math.max(2, Math.round(5 - grow * 3));

  return [
    [x - half, surface, dash, 1],
    [x + half - dash, surface, dash, 1],
    [x - Math.round(half * 0.6), surface + 1, Math.round(half * 1.2), 1],
  ];
}

function drawRing(painter, { x, surface, grow, strength, reach }) {
  painter.alpha(strength * (1 - grow));
  for (const [left, top, width, height] of ringDashes(x, surface, grow, reach)) {
    painter.rect(left, top, width, height);
  }
}

export function drawWaderRings(painter, { xs, surface, tick, color }) {
  painter.use(color);
  for (const x of xs) {
    [0, RING_TICKS / 2].forEach((offset) => {
      const grow = ((tick + offset) % RING_TICKS) / RING_TICKS;
      drawRing(painter, { x, surface, grow, strength: 0.95 });
    });
  }
}

export function drawDropRings(painter, { xs, surface, tick, color, reach }) {
  painter.use(color);
  xs.forEach((x, i) => {
    const age = (tick + i * 29) % DROP_TICKS;
    if (age < RING_TICKS) {
      drawRing(painter, { x, surface, grow: age / RING_TICKS, strength: 0.8, reach });
    }
  });
}

export function drawGlintLine(painter, { left, width, surface, tick, color }) {
  const run = Math.max(1, width - GLINT_LENGTH);
  const phase = (tick % GLINT_TICKS) / GLINT_TICKS;
  const along = Math.round(run * (0.5 - 0.5 * Math.cos(phase * Math.PI * 2)));
  painter
    .use(color)
    .alpha(0.45 + 0.35 * Math.sin(phase * Math.PI))
    .rect(left + along, surface, GLINT_LENGTH, 1);
  painter.alpha(0.3).rect(left + along + 3, surface + 2, GLINT_LENGTH - 6, 1);
}
