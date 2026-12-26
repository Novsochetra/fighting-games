import { BOARD, HOLDS } from '../../data/gallop-boarding.js';
import { clamp } from '../../lib/math.js';
import { GRAVITY } from '../fighters/physics.js';

const roofOf = ({ kind }, raft) => (HOLDS.kinds.includes(kind) ? raft.roofs?.[0] : null);

const underThatch = (raft, x) => raft.roofs?.some((roof) => x > roof.x && x < roof.x + roof.width);

function ontoThatch(raft, roof, raider) {
  const ends = [roof.x + HOLDS.inset, roof.x + roof.width - HOLDS.inset];
  const to = clamp(raider.x, ...ends);
  const vy = -Math.sqrt(2 * GRAVITY * (raider.y - roof.y + HOLDS.over));
  const aloft = -vy / GRAVITY + Math.sqrt((2 * HOLDS.over) / GRAVITY);

  return { vy, vx: (to - raider.x) / aloft };
}

// one from before the bow comes down on the open deck there, not under the thatch
const leastFor = ({ x, roofs = [] }, raider) =>
  Math.max(
    x + BOARD.inside,
    ...roofs.map((roof) => roof.x + roof.width + BOARD.off).filter((edge) => raider.x > edge),
  );

function overRail(raft, raider) {
  const toward = raider.x < raft.x + raft.width / 2 ? 1 : -1;
  const { inside, reach, rise } = BOARD;
  const least = leastFor(raft, raider);
  const to = clamp(raider.x + toward * reach, least, raft.x + raft.width - inside);
  const vy = underThatch(raft, raider.x) || underThatch(raft, to) ? rise.thatch : rise.open;

  return { vy, vx: (to - raider.x) / ((-2 * vy) / GRAVITY) };
}

export function leapAboard(raft, raider) {
  const roof = roofOf(raider, raft);

  return roof ? ontoThatch(raft, roof, raider) : overRail(raft, raider);
}

export function keepThatch(raft, raider) {
  if (raider.ai && roofOf(raider, raft)?.y === raider.y) {
    raider.ai.hopWait = HOLDS.ticks;
  }
}
