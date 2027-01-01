import { SIGNAL_TYRANT_COLORS } from '../../../art/tyrant-colors.js';
import { fineRect, flicker, snap } from '../../fx/fine-pixels.js';
import { drawFloorMark, drawLightColumn } from '../../fx/signal-tyrant-marks.js';

const { deep, heart, glow, light, shade } = SIGNAL_TYRANT_COLORS;
const COLUMN_HALF = 26;
const DASHES = 3;
const THREADS = [
  { aside: -3, sways: 5, beats: 0.09, ink: light },
  { aside: 0, sways: 3, beats: 0.13, ink: glow },
  { aside: 4, sways: 6, beats: 0.07, ink: light },
];
const BEADS = 9;
const STEAM = 11;

export function drawSigns(painter, { duel }) {
  for (const mark of duel.marks) {
    drawFloorMark(painter, { ...mark, tick: duel.time });
  }
}

export function drawComing(painter, { column, time }) {
  if (column && column.share > 0) {
    drawLightColumn(painter, { ...column, half: COLUMN_HALF, tick: time });
  }
}

function drawWay({ context }, { points, share }, tick) {
  const isBright = share < 0.75 || (tick >> 1) % 2 === 0;
  points.forEach(({ x, y }, i) => {
    if ((i - (tick >> 1)) % DASHES === 0) {
      return;
    }

    context.globalAlpha = 0.66;
    context.fillStyle = shade;
    fineRect(context, { x: x - 3, y: y - 1, width: 6, height: 3 });
    context.globalAlpha = 1;
    context.fillStyle = isBright ? heart : light;
    fineRect(context, { x: x - 3, y, width: 6, height: 1 });
  });
}

function drawBundle({ context }, { from, to, share, tick }) {
  const long = Math.abs(to.x - from.x);
  const way = Math.sign(to.x - from.x) || 1;
  const isBead = (far) => (far - tick * 2) % (BEADS * 3) === 0;
  THREADS.forEach(({ aside, sways, beats, ink }, i) => {
    for (let far = 0; far < long * share; far++) {
      const along = far / long;
      const belly = Math.sin(along * Math.PI);
      const sway = aside + Math.sin(tick * beats + along * 5 + i) * sways;
      const y = snap(from.y + (to.y - from.y) * along + belly * sway);
      const isBright = isBead(far + i * BEADS);
      const x = from.x + way * far;
      context.globalAlpha = 0.5;
      context.fillStyle = deep;
      fineRect(context, { x, y: y - 0.5, width: 1, height: isBright ? 2.5 : 2 });
      context.globalAlpha = 1;
      context.fillStyle = isBright ? heart : ink;
      fineRect(context, { x, y, width: 1, height: isBright ? 1.5 : 1 });
    }
  });
}

export function drawThreads(painter, { threads, places, time: tick }) {
  if (!threads) {
    return;
  }

  const { from, share, knot } = threads;
  const keeper = places.keeper.eyes[0];
  if (!knot) {
    drawBundle(painter, { from, to: keeper, share, tick });
    return;
  }

  drawBundle(painter, { from, to: knot, share: 1, tick });
  drawBundle(painter, { from: knot, to: keeper, share: 1, tick });
}

export function drawSteam({ context }, { boss, y }) {
  const { steams, time } = boss.duel;
  if (!steams) {
    return;
  }

  for (let i = 0; i < STEAM; i++) {
    const born = Math.floor((time + i * 7) / 40);
    const age = (time + i * 7) % 40;
    const ahead = flicker(i, born) * 90 - 38;
    const size = 1.5 + age * 0.11;
    context.globalAlpha = 0.5 * (1 - age / 40);
    context.fillStyle = i % 3 ? glow : heart;
    fineRect(context, {
      ...{
        x: boss.x + boss.facing * ahead + Math.sin(age * 0.2 + i) * 2,
        width: size,
        height: size,
      },
      y: y - (ahead > 20 ? 24 : 66) - age * 0.9,
    });
  }

  context.globalAlpha = 1;
}

export function drawSignsOver(painter, { duel }) {
  if (duel.line) {
    drawWay(painter, duel.line, duel.time);
  }
}
