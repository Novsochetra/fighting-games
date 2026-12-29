import { streamShares } from '../../../sim/hazards/bat-stream.js';
import { firesInView, flicker, roundRow } from './dark.js';
import { drawCell } from './stream-art.js';

const FLAME_FRAMES = 8;
const FLAME_TICKS = 4;
const ROWS = { straight: 0, half: 1, lean: 2 };
const GLOW = { calm: 0.5, dark: 0.34 };

export function flameOf(fire, { tick, lean }) {
  const frame = Math.floor((tick + (fire.x % 89)) / FLAME_TICKS) % FLAME_FRAMES;

  if (lean > 0.7 || fire.bows > 0) {
    return { row: ROWS.lean, frame };
  }

  return { row: lean > 0.2 ? ROWS.half : ROWS.straight, frame };
}

// a lantern on its hook: it stirs a little in still air and hangs out to the left before the bats
export function swingOf(fire, { tick, lean }) {
  const turn = Math.sin(tick * 0.045 + fire.x);
  if (lean > 0.7) {
    return turn > -0.2 ? 3 : 2;
  }

  if (lean > 0.2) {
    return 2;
  }

  return [1, 1, 0, 1, 2, 1][Math.floor((tick + (fire.x % 53)) / 26) % 6];
}

function drawBase(context, art, { fire, look, column }) {
  const sheet = art.sheets[look.base];
  if (!sheet.ready) {
    return;
  }

  const cell = [sheet.image.width / look.states, sheet.image.height];
  const x = Math.round(fire.x - cell[0] / 2);
  const y = Math.round(fire.y) - (look.hangs ? 0 : cell[1]);
  drawCell(context, sheet, { cell, column, x, y });
}

function drawFire(context, art, { fire, tick, lean }) {
  const look = art.spec.fires[fire.kind];
  if (!look) {
    return;
  }

  if (look.hangs) {
    drawBase(context, art, { fire, look, column: swingOf(fire, { tick, lean }) });
    return;
  }

  drawBase(context, art, { fire, look, column: 0 });
  drawFlame(context, art, { fire, look, ...flameOf(fire, { tick, lean }) });
}

function drawFlame(context, art, { fire, look, row, frame }) {
  const { cell } = look;
  const left = Math.round(fire.x) + (look.dx ?? 0) - cell / 2 - leanShift(row, cell);
  const top = Math.round(fire.y) - look.up - cell + 3;
  context.save();
  context.beginPath();
  context.rect(left - cell, top, cell * 3, cell);
  context.clip();
  // the stream blows to the left, and a flame is painted so
  if (fire.bows > 0 && fire.bowsTo > 0) {
    context.translate(Math.round(fire.x) * 2, 0);
    context.scale(-1, 1);
  }

  drawCell(context, art.sheets[look.flame], {
    cell: [cell, cell],
    column: frame,
    row,
    x: left,
    y: top,
  });
  context.restore();
}

// the leaning flames stand off the middle of their cells, to leave room for their tips
const leanShift = (row, cell) => Math.round(cell * ({ 1: 0.08, 2: 0.18 }[row] ?? 0));

function drawGlow(context, art, { fire, tick, dark }) {
  const { sheet, cell } = art.spec.glow;
  context.globalAlpha = GLOW.calm + GLOW.dark * dark;
  drawCell(context, art.sheets[sheet], {
    cell: [cell, cell],
    column: flicker(fire, tick),
    row: roundRow(fire),
    x: Math.round(fire.x) - cell / 2,
    y: Math.round(fire.flameY - 6) - cell / 2,
  });
}

// the fires of a road's zones, on the road in world space: their light on what is near them first
export function drawFires(painter, art, { game, cameraX }) {
  const { context } = painter;
  const { lean, dark } = streamShares(game);
  const tick = game.tickCount;
  const seen = firesInView(game.fires, cameraX);
  if (!art || !seen.length) {
    return;
  }

  context.save();
  context.globalCompositeOperation = 'lighter';
  seen.forEach((fire) => drawGlow(context, art, { fire, tick, dark }));
  context.restore();
  seen
    .filter((fire) => !fire.unseen)
    .forEach((fire) => drawFire(context, art, { fire, tick, lean }));
}
