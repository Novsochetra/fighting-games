import { BALAHA, GALLOP_PACE, GALLOP_STRIDE } from '../../data/gallop-run.js';
import { clamp } from '../../lib/math.js';
import { shake } from '../fx/camera-fx.js';
import { berthOf } from './balaha-comes.js';
import { stride } from './gait.js';
import { addPrint } from './prints.js';

const TAU = Math.PI * 2;
// the rope: how fast it draws tight, his surge against it each stride, the tick it comes taut and the
// raft's lurch then. CLEARS is how far short of the bank he leaps for it
const ROPE = { draws: 0.05, surge: 1.4, taut: 14, lurch: 3 };
const CLEARS = 30;

function drawTight(horse, speed) {
  const { slack, taut } = BALAHA.lead;
  const share = Math.min(1, speed / GALLOP_PACE.full);
  const surge = ROPE.surge * share * Math.sin((horse.gait / GALLOP_STRIDE.frames) * TAU);
  horse.lead += (slack + (taut - slack) * share + surge - horse.lead) * ROPE.draws;
}

// the rope comes taut and all the raft's weight is on it: one great sheet goes up at its bow
function takeUp(game, gallop, raft) {
  const x = raft.x + raft.width + 12;
  addPrint(gallop, { kind: 'great', x, y: BALAHA.waterY + 2 });
  gallop.dips.push({ time: 0, by: ROPE.lurch });
  shake(game, 3);
  game.io.sfx('splash', false, { x });
}

export function pull({ game, gallop, horse, raft }) {
  if (horse.clock === ROPE.taut) {
    takeUp(game, gallop, raft);
  }

  const { speed } = gallop.run;
  stride(game, gallop, speed, horse.gait < horse.heavyTo ? BALAHA.heavy.gait : null);
  drawTight(horse, speed);
  horse.x = berthOf(raft, horse);
  if (horse.x + CLEARS >= gallop.lake.to) {
    horse.mode = 'ashore';
  }
}

// px a tick he comes out of his leap at, and more with every tick
const [FIRST, QUICKENS] = [1.1, 0.14];

export function runAshore({ game, gallop, horse }) {
  const gap = gallop.lake.to + BALAHA.stop - horse.x;
  const speed = clamp(gap / 26, 0.5, Math.min(BALAHA.free * 0.8, FIRST + horse.clock * QUICKENS));
  stride(game, gallop, speed);
  horse.x += Math.min(speed, Math.max(0, gap));
  if (gap <= 1) {
    Object.assign(horse, { mode: 'standing', pose: 'stand' });
  }
}

const SPRING = { ticks: 18, height: 8 };

function strikeWater(game, gallop) {
  const { x, facing } = gallop.horse;
  for (const along of [-14, 12]) {
    addPrint(gallop, { kind: 'fan', x: x + along, y: BALAHA.leaves, facing });
    addPrint(gallop, { kind: 'ring', x: x + along, y: BALAHA.leaves });
  }

  game.io.sfx('splash', false, { x, vol: 0.6 });
}

export function gallopOn({ game, gallop, horse }) {
  const speed = Math.min(BALAHA.free, 0.6 + horse.clock * 0.05);
  stride(game, gallop, speed);
  horse.x -= speed;
  horse.y += clamp(BALAHA.leaves - horse.y, -1.5, 1.5);
  horse.hop =
    horse.clock < SPRING.ticks
      ? SPRING.height * Math.sin((Math.PI * horse.clock) / SPRING.ticks)
      : 0;
  if (horse.clock === SPRING.ticks) {
    strikeWater(game, gallop);
  }

  if (horse.x < game.camera.x - 60) {
    horse.mode = 'farewell';
  }
}
