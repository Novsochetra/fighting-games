import { AP_COLORS } from '../../art/ap-colors.js';
import { AP_HEIGHT, AP_LASH } from '../../data/ap.js';
import { screenEdges } from '../fighters/arena-bounds.js';
import { clamp } from '../../lib/math.js';
import { fxBetween } from '../fx/fx-random.js';
import { currentZone } from '../stage/mission.js';
import { groundAt } from '../stage/terrain.js';
import { flyAt, steerTo } from './ap-flight.js';
import { loose } from './ap-shot.js';
import { lashTip } from './ap-times.js';
import { facePrey } from './ap-turning.js';

const FOLLOWS = 1.7;
const PILLAR_HALF = 6;
// as high as they are drawn, and so far before where her hair ends on one is the edge of it
const PILLAR_TALL = 64;
const PILLAR_EDGE = 5;
const STEP = 4;
const LOW_STONE = 8;
const STOPS = 12;
const CHIPS = 7;
// nearer to a stone that will stop it her hair would have no way to swing
const ROOM = 46;

export const nextLash = ({ lashes }, time) => lashes.find((at) => at >= time) ?? null;

// the pillars of the court (`pillars` of its zone) stand behind the road, yet her hair winds round the
// first in its way and goes no further
function pillarInWay(game, { x, facing }, reach) {
  const ahead = (currentZone(game)?.pillars ?? [])
    .map((at) => (at - x) * facing - PILLAR_HALF)
    .filter((gap) => gap > 0 && gap < reach);

  return ahead.length ? Math.min(...ahead) : null;
}

function firstGround({ terrain }, { x, facing }, { from, test }) {
  let gap = from;
  while (gap < AP_LASH.reach && !test(groundAt(terrain, x + facing * gap))) {
    gap += STEP;
  }

  return gap;
}

// the shoulder of the court she may hang over is under her hair, not in its way, and a lintel is over it
function stoneInWay(game, boss, y) {
  const past = firstGround(game, boss, { from: 0, test: (top) => top >= y - LOW_STONE });
  const gap = firstGround(game, boss, { from: past + STEP, test: (top) => top <= y - STOPS });

  return gap < AP_LASH.reach ? gap : null;
}

function reachOf(game, boss, y) {
  const { facing } = boss;
  const pillar = pillarInWay(game, boss, AP_LASH.reach) ?? Infinity;
  const rise = stoneInWay(game, boss, y) ?? Infinity;
  const reach = Math.min(AP_LASH.reach, pillar, rise);
  if (reach === AP_LASH.reach) {
    return { reach, stone: null };
  }

  const at = boss.x + facing * reach;
  if (pillar <= rise) {
    // it stands on the floor of the court, however high up her prey is
    const foot = groundAt(game.terrain, at + facing * PILLAR_HALF);

    const edge = at - facing * PILLAR_EDGE;

    return { reach, stone: { at, edge, top: foot - PILLAR_TALL, foot } };
  }

  const top = groundAt(game.terrain, at + facing * STEP);

  return { reach, stone: { at, edge: at, top, foot: y } };
}

// she sinks before her prey, her hair at the height of their waist, and keeps with them till the last beat
function comeLow(game, boss, prey) {
  const y = groundAt(game.terrain, prey.x);
  const side = -boss.facing;
  const { left, right } = screenEdges(game);
  const lash = { y, direction: boss.facing, ...reachOf(game, boss, y) };
  const x = lash.reach < ROOM ? boss.x + side * (ROOM - lash.reach) : prey.x + side * AP_LASH.gap;
  steerTo(boss, clamp(x, left + 24, right - 24), { most: FOLLOWS });
  flyAt(boss, AP_HEIGHT.lash + Math.max(0, groundAt(game.terrain, boss.x) - y));

  boss.ai.lash = lash;
}

// chips of the stone, off the edge her hair winds round and low: none falls over her
function chipStone(game, { x, y, direction }) {
  for (let i = 0; i < CHIPS; i++) {
    const life = Math.round(fxBetween(game, 20, 34));
    game.particles.push({
      kind: 'chunk',
      x: x + direction * fxBetween(game, 6, 11),
      y: y - fxBetween(game, 3, 14),
      vx: direction * fxBetween(game, -0.1, 0.8),
      vy: fxBetween(game, -1.5, -0.3),
      ...{ life, maxLife: life },
      color: AP_COLORS.stone[i % 2],
    });
  }
}

function letFly(game, boss) {
  const { y, direction, reach, stone } = boss.ai.lash;
  const [top, bottom] = AP_LASH.band;
  const level = y - (top + bottom) / 2;
  const own = { floor: y, from: boss.x, direction, reach, damage: AP_LASH.damage };
  // over a shoulder she hangs high, and the edge of the blow is seen between her hair and whom it strikes
  const seenAt = (level + boss.y + AP_LASH.under) / 2;
  const turned = Boolean(boss.ai.turned);
  loose(game, boss, { kind: 'apLash', x: boss.x, y: level, seenAt, turned, ...own });
  game.io.sfx('apLash', false, { x: boss.x, dir: direction });

  boss.ai.stone = stone;
  if (stone) {
    chipStone(game, { x: stone.at, y, direction });
  }
}

export function playLash(game, boss, move, time) {
  if (time === 0) {
    Object.assign(boss.ai, { lash: null, stone: null });
    game.io.sfx('apHair', false, { x: boss.x });
  }

  const next = nextLash(move, time);
  if (next === null) {
    return;
  }

  if (time === next) {
    letFly(game, boss);
  } else if (time < next - AP_LASH.lock || !boss.ai.lash) {
    comeLow(game, boss, facePrey(game, boss));
  } else {
    boss.vx *= 0.6;
  }
}

// the shot is the end of her hair, so a blow lands where it has got to
export function sweepLash(_game, lash) {
  lash.x = lash.from + lash.direction * lashTip(lash);
}
