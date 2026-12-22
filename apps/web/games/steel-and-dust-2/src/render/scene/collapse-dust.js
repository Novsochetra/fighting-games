import { clamp, easeOutCubic } from '../../lib/math.js';
import { groundAt } from '../../sim/stage/terrain.js';
import { trait } from './ambient/motion.js';

const FRAMES = 6;
const ROLL = { width: 60, ticks: 6 };
const PLUME = { width: 72, ticks: 9 };
const POUR = 60;
const SETTLE = 190;

const ROLLS = [
  { side: -1, reach: 22, delay: 5 },
  { side: 1, reach: 22, delay: 5 },
  { side: -1, reach: 46, delay: 0 },
  { side: 1, reach: 46, delay: 0 },
];

function drawFrame(context, piece, { frame, width, x, y, side = 1 }) {
  const { height } = piece.image;
  context.save();
  context.translate(Math.round(x), y);
  context.scale(side, 1);
  context.drawImage(
    piece.image,
    ...[frame * width, 0, width, height],
    ...[-width / 2, -height, width, height],
  );
  context.restore();
}

// the dust follows the floor over a tread or down one, never up a wall or into a pit
const TREAD = 16;

const floorAt = (terrain, x, floor) =>
  terrain ? clamp(groundAt(terrain, x), floor - TREAD, floor + TREAD) : floor;

function drawRoll(context, piece, { roll, block, age, terrain }) {
  const { width, ticks } = ROLL;
  const frame = Math.floor((age - roll.delay) / ticks);
  if (frame >= 0 && frame < FRAMES) {
    const share = easeOutCubic((age - roll.delay) / (FRAMES * ticks));
    const x = block.x + roll.side * (8 + roll.reach * share);
    const y = floorAt(terrain, x, block.floor) + 1;
    drawFrame(context, piece, { frame, width, x, y, side: roll.side });
  }
}

function drawPlume(context, piece, { block, age }) {
  const { width, ticks } = PLUME;
  const frame = Math.floor(age / ticks);
  if (frame < FRAMES) {
    drawFrame(context, piece, { frame, width, x: block.x, y: block.floor });
  }
}

const GRAINS = 16;
const FALL = 22;

function drawPour(painter, { block, age, colors }) {
  const share = age / POUR;
  if (share >= 1) {
    return;
  }

  const top = block.ceiling - (block.size?.[1] ?? 0);
  const drop = block.floor - (block.stays ? (block.size?.[1] ?? 0) : 0) - top;
  painter.use(colors.dust).alpha(0.85 * (1 - share * 0.6));
  for (let i = 0; i < GRAINS * (1 - share); i++) {
    const down = ((age + trait(i, 1) * FALL) % FALL) / FALL;
    const x = block.x + (trait(i, 2) - 0.5) * 20;
    painter.rect(Math.round(x), Math.round(top + down * down * drop), 1, i % 3 ? 2 : 3);
  }

  painter.alpha(1);
}

const MOTES = 22;

function drawSettling(painter, { block, age, colors }) {
  const share = age / SETTLE;
  if (share >= 1) {
    return;
  }

  for (let i = 0; i < MOTES; i++) {
    const x = block.x + (trait(i, 3) - 0.5) * 96 + Math.sin(age / 26 + i) * 3;
    const y = block.floor - (8 + trait(i, 4) * 52) * Math.min(1, age / 12) + share * 26;
    if (y < block.floor) {
      painter.use(colors.dust).alpha(0.7 * (1 - share) * (0.4 + 0.6 * trait(i, 5)));
      painter.rect(Math.round(x), Math.round(y), 1, 1);
    }
  }

  painter.alpha(1);
}

// only a block of old footing, which comes down in crumbs, has a `landedAt` (sim/fx/block-fx.js)
export function drawCollapse(painter, { block, game, fx, colors }) {
  const age = game.tickCount - (block.landedAt ?? Infinity);
  if (!(age >= 0 && age < SETTLE)) {
    return;
  }

  drawPour(painter, { block, age, colors });
  drawSettling(painter, { block, age, colors });

  const [roll, plume] = [fx?.['dig-roll'], fx?.['dig-plume']];
  if (roll?.ready && plume?.ready) {
    const { context } = painter;
    drawPlume(context, plume, { block, age });
    ROLLS.forEach((one) =>
      drawRoll(context, roll, { roll: one, block, age, terrain: game.terrain }),
    );
  }
}
