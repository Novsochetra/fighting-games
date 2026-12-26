import { FX_COLORS } from '../../art/fx-colors.js';
import { lastOf } from '../../lib/lists.js';
import { isAtBank } from '../bosses/false-naga-bank.js';
import { middleOf, pavingOf } from '../bosses/false-naga-places.js';
import { dropsUp, plopAt, ringAt } from '../bosses/false-naga-water.js';
import { heroNear } from '../coop/heroes.js';
import { addSparks } from '../fx/particles.js';
import { hopAt, pointOf, shadowRow, wayOf } from './false-naga-drone-way.js';

const DAMAGE = 7;
// they fly in pairs, and the second leaves room to come down between them
const DRONES = 2;
const APART = 24;
// the lake is stirred where they will come up, this many ticks before the first
export const DRONE_TELL = 42;
// the first string has gone into the water before the second comes out of it
const SECOND_WAITS = 156;
const DRONE_HIT = { knockback: [2, -2.4], knockdown: false, hitstop: 4, hitstun: 18 };

function sendString(game, boss, { end, late }) {
  const { row } = pavingOf(game);
  const hops = wayOf(game, end);
  const { x, y } = hops[0].from;
  // the whole string strikes a hero once
  const hitTargets = new Set();
  for (let i = 0; i < DRONES; i++) {
    game.projectiles.push({
      kind: 'falseNagaDrone',
      x,
      y,
      hops,
      row,
      shadow: null,
      direction: end === 'left' ? 1 : -1,
      speed: 0,
      side: boss.side,
      leads: i === 0,
      time: -DRONE_TELL - late - i * APART,
      damage: DAMAGE,
      hitTargets,
    });
  }
}

function farEnd(game) {
  const { x } = heroNear(game, middleOf(game));
  if (isAtBank(game, x)) {
    return 'bank';
  }

  return x > middleOf(game) - 40 ? 'left' : 'right';
}

const OTHER_END = { left: 'right', right: 'left', bank: 'left' };

export function turnToDrones(game, boss) {
  const end = farEnd(game);
  boss.pool.dronesFrom = end;
  boss.facing = end === 'left' ? -1 : 1;
}

export function callDrones(game, boss, { drones }) {
  const first = boss.pool.dronesFrom ?? farEnd(game);
  sendString(game, boss, { end: first, late: 0 });
  if (drones.ends === 'both') {
    sendString(game, boss, { end: OTHER_END[first], late: SECOND_WAITS });
  }
}

function touchDown(game, { x, y, isWater, row }) {
  if (isWater) {
    plopAt(game, x);
    dropsUp(game, { x, y: row }, 0.3);
  } else {
    addSparks(game, { x, y: y + 4, count: 6, color: FX_COLORS.falseNagaSpark, speed: 1.8 });
    game.io.sfx('falseNagaPlate', false, { x, vol: 0.35 });
  }
}

function tellOf(game, { leads, time, x }) {
  if (!leads || time < -DRONE_TELL) {
    return;
  }

  if (time % 10 === 0) {
    ringAt(game, x);
  }

  if (time === -DRONE_TELL) {
    game.io.sfx('falseNagaDrones', false, { x });
  }
}

const BODY = 46;
const crossesIt = ({ boss }, { x }) =>
  Boolean(boss?.pool?.seat) && boss.pool.sunk < BODY && Math.abs(x - boss.pool.seat.x) < BODY;

export function flyAlong(game, drone) {
  if (drone.time < 0) {
    tellOf(game, drone);

    return;
  }

  const { from, since } = hopAt(drone);
  if (drone.time === since) {
    touchDown(game, from);
  }

  Object.assign(drone, pointOf(drone));
  drone.crosses = crossesIt(game, drone);
  drone.shadow = shadowRow(game, drone.x);

  const last = lastOf(drone.hops);
  drone.dead = drone.time >= last.since + last.ticks;
  if (drone.dead) {
    touchDown(game, last.to);
  }
}

export const DRONE_RULES = {
  falseNagaDrone: {
    range: 200,
    area: ({ x, y }) => ({ x: x - 6, y: y - 11, width: 12, height: 10 }),
    hit: DRONE_HIT,
    enemyWeapon: 'none',
    armed: ({ time }) => time >= 4,
  },
};
