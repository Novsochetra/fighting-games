import { clamp } from '../../../lib/math.js';
import { UNDER } from '../../../sim/bosses/false-naga-swim.js';

const BEFORE_BOSS = new Set(['road', 'over']);
// its own room as it stands, from its place: this far to each side, up and down
const ROOM = { half: 42, over: 104, under: 26 };
const FADES = 14;
// fish draw off this far from its long dark shape
const SHIES = { from: 56, until: 96 };

function besideBoss({ boss, pool }, { x, y }) {
  if (y < boss.y - ROOM.over || y > boss.y + ROOM.under) {
    return 1;
  }

  const clear = clamp((Math.abs(boss.x - x) - ROOM.half) / FADES, 0, 1);

  return Math.max(clear, clamp(pool.sunk / UNDER, 0, 1));
}

const besideShape = ({ swim }, x) =>
  clamp((Math.abs(swim.x - x) - SHIES.from) / (SHIES.until - SHIES.from), 0, 1);

// how much of a small thing at `x`, `y` on the road is seen while the False Naga is about, 0 to 1:
// nothing flies between it and the hero, and the fish leave the water to it
export function shareBesideBoss({ game, plane }, { x, y }, { wet }) {
  const boss = game?.boss;
  const isGone = !boss?.pool || boss.yielding?.phase === 'rest';
  if (isGone || !BEFORE_BOSS.has(plane)) {
    return 1;
  }

  const { pool } = boss;
  if (pool.swim) {
    return wet ? besideShape(pool, x) : 1;
  }

  return besideBoss({ boss, pool }, { x, y });
}
