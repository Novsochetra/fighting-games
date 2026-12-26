import { FALSE_NAGA_POINTS } from '../../data/enemies/false-naga-sheet.js';
import { isFledFrom, stonesOf } from '../bosses/false-naga-bank.js';
import { isInOpenPool, middleOf } from '../bosses/false-naga-places.js';
import { shake } from '../fx/camera-fx.js';
import { addDust } from '../fx/particles.js';
import { addBurst } from '../summons/bursts.js';

const SPEED = 2.5;
const DAMAGE = 11;
const RISES = 8;
export const WAVE_BREAKS = 16;
const WAVE_HIT = { knockback: [2.8, -3.8], knockdown: true, hitstop: 6, hitstun: 20 };
// where its blades lie on the stones, and the crest they throw up before them
const BLADES = FALSE_NAGA_POINTS.blades.ahead;
const FRONT = 14;
// they knock so much dust off the stones
const CHIPS = 8;
const AHEAD = 13;

function release(game, boss, { x, direction }) {
  const { left, right, row } = stonesOf(game, boss);
  game.projectiles.push({
    kind: 'falseNagaWave',
    x,
    y: row,
    ends: direction > 0 ? right : left,
    direction,
    speed: 0,
    side: boss.side,
    time: 0,
    breakAt: null,
    damage: DAMAGE,
    hitTargets: new Set(),
  });
}

// its tail and its neck need room on the stones before it, so it turns to the longer end of them, and
// out in the open pool to the bank if the hero has fled there
export function turnToRoom(game, boss) {
  const { x } = boss;
  const isToBank = isInOpenPool(game, x) && isFledFrom(game, boss);
  boss.facing = isToBank || x < middleOf(game) - FRONT ? 1 : -1;
}

export function lanesOf(game, boss) {
  const { x, facing } = boss;
  const { left, right } = stonesOf(game, boss);
  const blades = Math.min(right - FRONT, Math.max(left + FRONT, x + facing * BLADES));
  if (isInOpenPool(game, x)) {
    return [facing > 0 ? { from: left, blades, to: right } : { from: right, blades, to: left }];
  }

  return [
    { from: blades, blades, to: facing > 0 ? right : left },
    { from: blades, blades, to: facing > 0 ? left : right },
  ];
}

export function slapWater(game, boss) {
  const lanes = lanesOf(game, boss);
  for (const { blades, to } of lanes) {
    const direction = Math.sign(to - blades);
    release(game, boss, { x: blades + direction * AHEAD, direction });
  }

  const at = { x: Math.round(lanes[0].blades), y: stonesOf(game, boss).row + 3 };
  addBurst(game, { sprite: 'falseNagaSmack', ...at, scale: 1 });
  addDust(game, { ...at, count: CHIPS });
  shake(game, 5, 18);
  game.io.sfx('falseNagaStrikes', false, { x: at.x });
  game.io.sfx('tide', false, { x: boss.x, dir: boss.facing });
}

const isWaveRolling = ({ time, breakAt }) => time >= RISES && breakAt === null;

export function rollWave(_game, wave) {
  const left = (wave.ends - wave.x) * wave.direction;
  if (wave.breakAt === null && left <= FRONT) {
    wave.breakAt = wave.time;
  }

  wave.speed = isWaveRolling(wave) ? SPEED : 0;
  wave.dead = wave.breakAt !== null && wave.time >= wave.breakAt + WAVE_BREAKS;
}

export const WAVE_RULES = {
  falseNagaWave: {
    range: 200,
    area: ({ x, y }) => ({ x: x - 13, y: y - 12, width: 26, height: 12 }),
    hit: WAVE_HIT,
    enemyWeapon: 'none',
    armed: isWaveRolling,
  },
};
