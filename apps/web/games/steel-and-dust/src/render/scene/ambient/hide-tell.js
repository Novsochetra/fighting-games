import { VIEW_WIDTH } from '../../../config.js';
import { HIDE } from '../../../data/ambush.js';
import { drawFx } from './fx-sprite.js';

const BURST_TICKS = 16;

function drawHat(painter, { x, y, colors }) {
  const [straw, shade, edge] = colors.hat;
  const rows = [
    [7, 2, 0],
    [5, 6, 2],
    [3, 10, 3],
    [1, 14, 5],
  ];
  rows.forEach(([dx, width, shaded], row) => {
    painter.use(straw).rect(x + dx, y + row, width - shaded, 1);
    painter.use(shade).rect(x + dx + width - shaded, y + row, shaded, 1);
  });
  painter.use(edge).rect(x, y + rows.length, 16, 1);
}

const BODY = [
  [6, 4],
  [6, 4],
  [6, 4],
  [4, 8],
  [2, 12],
  [1, 14],
  [1, 14],
];

function drawShoulders(painter, { x, y, colors }) {
  BODY.forEach(([dx, width], row) => {
    painter.use(colors.hat[2]).rect(x + dx, y + 5 + row, width, 1);
    painter.use(colors.hat[1]).rect(x + dx, y + 5 + row, 1, 1);
  });
}

function riseOf(share) {
  if (share > 0.75) {
    return 14;
  }

  return share < 0.4 ? 5 : 8;
}

function drawGathering(painter, { cover, left, top, tick, colors }) {
  const share = Math.min(1, cover.hider.ready / HIDE.ready);
  const x = Math.round(left + cover.halfWidth * 0.6);
  const y = Math.round(top - riseOf(share) - (Math.floor(tick / 8) % 2));

  // the cover hides all of him below its top
  const { context } = painter;
  context.save();
  context.beginPath();
  context.rect(0, 0, VIEW_WIDTH, top);
  context.clip();
  if (share > 0.75) {
    drawShoulders(painter, { x, y, colors });
  }

  drawHat(painter, { x, y, colors });
  context.restore();

  painter.use(colors.bird);
  for (let i = 0; i < 3; i++) {
    const fall = (tick * 0.8 + i * 7) % 10;
    painter.alpha(0.6).rect(x - 3 + i * 6, top + Math.round(fall), 1, 1);
  }

  painter.alpha(1);
}

function drawBurst(painter, { sprites, cover, left, top, since }) {
  const share = since / BURST_TICKS;
  const size = Math.round(14 + share * 18);
  for (const side of [-1, 1]) {
    const x = left + cover.halfWidth + side * (6 + share * 14) - size / 2;
    const box = { x, y: top - size * 0.6, width: size, height: size, blend: 'source-over' };
    drawFx(painter, sprites, 'tide-part-3', { ...box, alpha: 0.7 * (1 - share) });
  }
}

// a fleeing tell (the crow) is flushed while he gathers himself, so its tick is not his leap's
const leapTicks = new WeakMap();

function sinceLeap(cover, tick) {
  if (cover.leaper) {
    if (!leapTicks.has(cover.leaper)) {
      leapTicks.set(cover.leaper, tick);
    }

    return tick - leapTicks.get(cover.leaper);
  }

  const struck = cover.flushed && !cover.flushed.tell?.flees;

  return struck ? tick - cover.flushed.tick : BURST_TICKS;
}

export function drawHideTell(painter, { tick, colors, game, sprites }) {
  for (const cover of game?.covers ?? []) {
    const left = cover.x - cover.halfWidth - game.camera.x;
    const top = cover.y - cover.height;
    if (cover.hider?.ready) {
      drawGathering(painter, { cover, left, top, tick, colors });
    }

    const since = sinceLeap(cover, game.tickCount);
    if (since < BURST_TICKS) {
      drawBurst(painter, { sprites, cover, left, top, since });
    }
  }

  painter.alpha(1);
}
