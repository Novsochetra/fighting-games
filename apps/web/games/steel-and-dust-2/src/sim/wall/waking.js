import { WALL_STEP, partAt } from '../../data/wall-soldiers.js';
import { directionOf, lerp } from '../../lib/math.js';
import { heroNear } from '../coop/heroes.js';
import { floorBelow } from '../stage/terrain.js';
import { breakFree, thud, trickle } from './wall-fx.js';

const TRICKLE_EVERY = 3;

function landing(game, { home }) {
  const x = home.x + home.facing * WALL_STEP.out;

  return { x, y: floorBelow(game.terrain, x, home.y) };
}

function step(game, soldier, { share }) {
  const { home } = soldier;
  const to = landing(game, soldier);
  const hop = Math.sin(share * Math.PI) * WALL_STEP.hop;

  soldier.x = lerp(home.x, to.x, share);
  soldier.y = lerp(home.y, to.y, share * share) - hop;
}

const PARTS = {
  seam(game, { home }, { since }) {
    if (since === 0) {
      game.io.sfx('relief', false, { vol: 0.8, x: home.x });
    }

    if (since % TRICKLE_EVERY === 0) {
      trickle(game, home);
    }
  },

  half(game, { home }, { since }) {
    if (since === 0) {
      home.state = 'empty';
      breakFree(game, home);
    }
  },

  whole() {},
  lean() {},
  step,

  land(game, soldier, { since }) {
    if (since === 0) {
      Object.assign(soldier, landing(game, soldier));
      thud(game, soldier);
    }
  },

  rise() {},
};

function joinFight(game, soldier) {
  Object.assign(soldier, { state: 'idle', stateTime: 0, inStone: null });
  soldier.facing = directionOf(soldier.x, heroNear(game, soldier.x).x);
  soldier.ai.cooldown = Math.min(soldier.ai.cooldown, 24);
}

export function updateWaking(game, soldier) {
  const { inStone } = soldier;
  const part = partAt(inStone.parts, inStone.time++);
  if (!part) {
    joinFight(game, soldier);
    return;
  }

  soldier.invincible = 2;
  PARTS[part.name](game, soldier, part);
}
