import { FX_COLORS } from '../../../art/fx-colors.js';
import { CLIMB } from '../../../data/gallop-fight.js';
import { BUBBLES, RING, WATERLINE } from '../../../data/gallop-scenery.js';
import { haulAt } from '../../../sim/gallop/climbers.js';
import { trait } from '../ambient/motion.js';
import { drawLakeFrame } from '../lake-sprites.js';
import { drawDrips } from './drips.js';
import { drawFootFoam } from './foot-foam.js';

const SALT = 9400;
const TALL = 80;

function drawRings(painter, { x, time }) {
  for (const age of [time % RING.every, (time + RING.every / 2) % RING.every]) {
    const half = 4 + Math.round((age / RING.every) * RING.half);
    painter.alpha(0.9 * (1 - age / RING.every));
    painter.rect(x - half, BUBBLES.y, 5, 1);
    painter.rect(x + half - 5, BUBBLES.y, 5, 1);
    painter.rect(x - half + 3, BUBBLES.y + 3, half * 2 - 6, 1);
  }
}

// round once it is wide enough to be
function drawBubble(painter, { x, y, size }) {
  if (size < 3) {
    painter.rect(x, y, size, size);
    return;
  }

  painter.rect(x + 1, y, 1, 3);
  painter.rect(x, y + 1, 3, 1);
}

function drawBubbles(painter, { x, time }) {
  const near = Math.min(1, time / CLIMB.bubbles);
  painter.use(FX_COLORS.lakeShade).alpha(0.3 + 0.35 * near);
  painter.rect(x - 12, BUBBLES.y + 3, 24, 7);
  painter.rect(x - 8, BUBBLES.y + 1, 16, 2);

  painter.use(FX_COLORS.jadeFoam);
  drawRings(painter, { x, time });
  painter.alpha(1);

  for (let i = 0; i < 3 + Math.round(BUBBLES.count * near); i++) {
    const age = (time + i * 11) % BUBBLES.rise;
    const out = x + Math.round((trait(SALT + i, 0) - 0.5) * 2 * BUBBLES.spread);
    drawBubble(painter, {
      x: out,
      y: BUBBLES.y + 6 - Math.round(age / 3),
      size: 1 + Math.round((age / BUBBLES.rise) * 2 * near),
    });
  }
}

function drawHauling(painter, { x, edge, pose, time, facing, sheets, tick }) {
  const { context } = painter;
  context.save();
  context.beginPath();
  context.rect(x - TALL, WATERLINE - TALL * 2, TALL * 2, TALL * 2);
  context.clip();
  drawLakeFrame(context, sheets, {
    name: 'npClimb',
    frame: pose.frame,
    x,
    y: edge - pose.up,
    facing,
  });
  context.restore();

  drawFootFoam(painter, { x, width: 22, y: WATERLINE - 1, tick, trail: 8 });
  drawDrips(painter, { x, y: WATERLINE, time, left: 1 });
}

function drawWet(painter, { fighter, time }) {
  if (fighter.state === 'ko') {
    return;
  }

  const left = 1 - time / CLIMB.wet;
  painter.use(FX_COLORS.lakeShade).alpha(0.4 * left);
  painter.rect(Math.round(fighter.x) - 11, Math.round(fighter.y), 22, 1);
  drawDrips(painter, { x: Math.round(fighter.x), y: Math.round(fighter.y), time, left });
}

export function drawClimbers(painter, { gallop, raft, sheets, tick }) {
  for (const { along, time } of gallop.climbers) {
    const x = Math.round(raft.x + along);
    const pose = haulAt(time);
    if (pose) {
      const facing = along > raft.width / 2 ? -1 : 1;
      const edge = raft.y + (raft.bob ?? 0);
      drawHauling(painter, { x, edge, pose, time, facing, sheets, tick });
    } else {
      drawBubbles(painter, { x, time });
    }
  }

  gallop.wet.forEach((one) => drawWet(painter, one));
}
