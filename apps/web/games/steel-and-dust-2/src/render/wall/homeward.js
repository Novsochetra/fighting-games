import { WALL_SOLDIER_COLORS as COLORS } from '../../art/wall-soldier-colors.js';
import { YIELDING, partTicks } from '../../data/wall-soldiers.js';
import { partOf, stoneFrame } from '../../sim/wall/stone-frames.js';
import { lerp, smoothstep } from '../../lib/math.js';
import { drawFighter } from '../fighters/draw-fighter.js';
import { drawEnemyFrame } from '../fighters/enemy-sprites.js';
import { flicker } from '../fx/fine-pixels.js';

const HALF_WIDE = 60;
const TALL = 36;
const MOTES = 96;
const TRAVEL = 32;
const LIGHT = partTicks(YIELDING, 'light');
// one with no place on this road goes up over the wall
const AWAY = { x: 70, y: -170 };
const ARC = 24;
const TAIL = [1, 0.5, 0.25];

const GONE = new Set(['flight', 'settled']);

export const isGone = (fighter) => Boolean(fighter.goingHome) && GONE.has(partOf(fighter)?.name);

export function drawGoingHome(painter, { fighter, sheets }, draw) {
  const part = fighter.goingHome ? partOf(fighter) : null;
  if (part?.name !== 'light') {
    draw();
    return;
  }

  const { context } = painter;
  const line = fighter.y + 2 - Math.round(part.share * TALL);

  const cut = (top, high, paint) => {
    context.save();
    context.beginPath();
    context.rect(fighter.x - HALF_WIDE, top, HALF_WIDE * 2, high);
    context.clip();
    paint();
    context.restore();
  };

  const at = {
    id: fighter.def.sprite,
    frame: stoneFrame(fighter),
    x: fighter.x,
    y: fighter.y,
    facing: fighter.facing,
  };

  cut(line - TALL * 2, TALL * 2, () => {
    draw();
    painter.alpha(0.2 + part.share * 0.5);
    drawEnemyFrame(painter, sheets, { ...at, tint: COLORS.seam });
    painter.alpha(1);
  });
  cut(line, 2, () => drawEnemyFrame(painter, sheets, { ...at, tint: COLORS.hot }));
}

export const drawFighterOrLight = (painter, options) =>
  drawGoingHome(painter, { ...options, sheets: options.enemySheets }, () =>
    drawFighter(painter, options),
  );

const alongArc = ({ from, end, high }, share) => ({
  x: lerp(from.x, end.x, share),
  y: lerp(from.y, end.y, share) - Math.sin(share * Math.PI) * high,
});

function drawMote(painter, { fighter, to, time, i }) {
  const up = flicker(i, 1);
  const age = time - up * LIGHT;
  if (age < 0 || age >= TRAVEL) {
    return;
  }

  const from = { x: fighter.x + (flicker(i, 2) - 0.5) * 20, y: fighter.y - up * TALL };
  const end = { x: to.x + (flicker(i, 3) - 0.5) * 16, y: to.y - up * TALL };
  const high = ARC * (0.5 + flicker(i, 4));

  painter.use(COLORS.motes[i % COLORS.motes.length]);
  TAIL.forEach((alpha, back) => {
    const { x, y } = alongArc(
      { from, end, high },
      smoothstep(Math.max(0, age - back * 1.5) / TRAVEL),
    );
    const size = i % 3 || back ? 1 : 2;
    painter.alpha(alpha).rect(x, y, size, size);
  });
}

export function drawHomeward(painter, game) {
  for (const fighter of game.fighters) {
    const part = fighter.goingHome && partOf(fighter);
    if (part?.name !== 'light' && part?.name !== 'flight') {
      continue;
    }

    const time = part.name === 'light' ? part.since : LIGHT + part.since;
    const to = fighter.home ?? { x: fighter.x + AWAY.x, y: fighter.y + AWAY.y };
    for (let i = 0; i < MOTES; i++) {
      drawMote(painter, { fighter, to, time, i });
    }

    painter.alpha(1);
  }
}
