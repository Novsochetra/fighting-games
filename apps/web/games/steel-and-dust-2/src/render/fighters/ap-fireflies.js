import { AP_COLORS } from '../../art/ap-colors.js';
import { AP_LIGHTS } from '../../data/ap.js';

const COUNT = 16;
const KEEPS_AWAY = 30;

// the fireflies about the ring of lights: they drift through it and give one light a wide berth
export function firefliesRound(boss, tick, count) {
  const { ring } = boss.ai;

  return Array.from({ length: count }, (_, i) => {
    const angle = i * 2.4 + tick * 0.006 * (i % 2 ? 1 : -1);
    const out = 0.45 + ((i * 7) % 10) / 14;
    const x = ring.x + Math.cos(angle) * (AP_LIGHTS.wide + 14) * out;
    const y = ring.y + Math.sin(angle * 1.3 + i) * (AP_LIGHTS.tall + 12) * out;
    const [dx, dy] = [x - boss.x, y - boss.y];
    const apart = Math.hypot(dx, dy) || 1;
    const push = Math.max(1, KEEPS_AWAY / apart);

    return {
      x: boss.x + dx * push,
      y: boss.y + dy * push,
      lit: Math.sin(tick * 0.09 + i * 1.9) > -0.3,
    };
  });
}

function drawFirefly(context, { x, y, lit, size = 1 }) {
  const [left, top] = [Math.round(x), Math.round(y)];
  if (lit) {
    context.globalAlpha = 0.45;
    context.fillStyle = AP_COLORS.fireflyHalo;
    context.fillRect(left - 1, top, size + 2, size);
    context.fillRect(left, top - 1, size, size + 2);
  }

  context.globalAlpha = lit ? 1 : 0.5;
  context.fillStyle = AP_COLORS.firefly;
  context.fillRect(left, top, size, size);
}

// a few of them go round her crown while she is dazed, behind it and before it by turns
const CROWN = { count: 4, up: 25, wide: 21, tall: 6, pace: 0.085, from: 10, to: 158 };

export function firefliesOverCrown({ x, y, facing, move, moveTime }) {
  if (move?.beats !== 'found' || moveTime < CROWN.from || moveTime > CROWN.to) {
    return [];
  }

  return Array.from({ length: CROWN.count }, (_, i) => {
    const angle = moveTime * CROWN.pace + (i / CROWN.count) * Math.PI * 2;

    return {
      x: x - facing * 4 + Math.cos(angle) * CROWN.wide,
      y: y - CROWN.up + Math.sin(angle) * CROWN.tall,
      isBefore: Math.sin(angle) > 0,
      lit: true,
      size: 2,
    };
  });
}

export function drawOverCrown({ context }, boss, isBefore) {
  firefliesOverCrown(boss)
    .filter((firefly) => firefly.isBefore === isBefore)
    .forEach((firefly) => drawFirefly(context, firefly));
  context.globalAlpha = 1;
}

export function drawFireflies(context, boss, tick) {
  for (const firefly of firefliesRound(boss, tick, COUNT)) {
    drawFirefly(context, firefly);
  }

  context.globalAlpha = 1;
}
