import { LEAVING, WALL_STEP, YIELDING, partAt, partTicks } from '../../data/wall-soldiers.js';
import { lerp } from '../../lib/math.js';
import { releaseToken } from '../fighters/tokens.js';
import { groundAt } from '../stage/terrain.js';
import { homeOf } from './places.js';
import { settle, shower, thud } from './wall-fx.js';

// a soldier thrown down gets up again first, and kneels then
const KNEELING = YIELDING.slice(1);
const FALLEN = [['lie', 26], ['up', 16], ...KNEELING];

const go = (soldier, parts) => {
  soldier.goingHome = { parts, time: 0 };
};

function startOf(parts, name) {
  const before = parts.slice(
    0,
    parts.findIndex(([part]) => part === name),
  );

  return before.reduce((sum, [, ticks]) => sum + ticks, 0);
}

// one struck into the air comes down first
export function startYieldingHome(soldier, { direction, thrown }) {
  go(soldier, thrown ? FALLEN : YIELDING);
  if (!thrown) {
    Object.assign(soldier, { airborne: false, vy: 0, vx: direction * 1.8 });
  }
}

// an enemy nobody has beaten, and a soldier walking home: the road opens only once he is a carving
// again, so that a fight ends on that
export const holdsTheRoad = ({ side, state, goingHome }) =>
  side === 'enemy' && (state !== 'ko' || goingHome?.parts === LEAVING);

export function leaveFight(game, soldier) {
  releaseToken(game, soldier);
  Object.assign(soldier, { state: 'ko', stateTime: 0, move: null, hitboxActive: false, vx: 0 });
  go(soldier, LEAVING);
}

// before his place on the side he comes from
const outOf = (home, { x }) => home.x + (Math.sign(x - home.x) || home.facing) * WALL_STEP.out;

function canWalkHome(game, soldier, home) {
  const level = [outOf(home, soldier), (outOf(home, soldier) + soldier.x) / 2].every(
    (x) => Math.abs(groundAt(game.terrain, x) - soldier.y) <= WALL_STEP.level,
  );

  return level && Math.abs(home.x - soldier.x) <= WALL_STEP.home;
}

function lower(game, soldier, { since }) {
  const home = homeOf(game, soldier);
  soldier.home = home;
  if (since < partTicks(LEAVING, 'lower') - 1) {
    return;
  }

  if (!home || !canWalkHome(game, soldier, home)) {
    go(soldier, KNEELING);
  }
}

function walk(_game, soldier) {
  const { goingHome, home } = soldier;
  const gap = outOf(home, soldier) - soldier.x;
  const pace = Math.min(Math.abs(gap), WALL_STEP.pace);
  if (pace > 0) {
    soldier.facing = Math.sign(gap);
  }

  soldier.x += Math.sign(gap) * pace;
  soldier.strode = (soldier.strode ?? 0) + pace;
  if (Math.abs(gap) < 1) {
    goingHome.time = startOf(goingHome.parts, 'climb');
  }
}

function climb(_game, soldier, { since, share }) {
  const { home } = soldier;
  if (since === 0) {
    soldier.inStone = { from: { x: soldier.x, y: soldier.y } };
    soldier.facing = home.facing;
  }

  const { from } = soldier.inStone;
  soldier.x = lerp(from.x, home.x, share);
  soldier.y = lerp(from.y, home.y, share) - Math.sin(share * Math.PI) * WALL_STEP.hop;
}

function homeAgain(game, soldier) {
  const { home } = soldier;
  soldier.removed = true;
  if (home) {
    Object.assign(home, { state: 'asleep', time: 0, soldier: null });
  }
}

function turnToLight(game, soldier, { since }) {
  if (since > 0) {
    return;
  }

  const home = homeOf(game, soldier);
  soldier.home = home;
  if (home) {
    Object.assign(home, { state: 'filling', soldier });
  }

  game.io.sfx('relief', false, { vol: 0.7, x: soldier.x });
}

const PARTS = {
  reel() {},
  lie() {},
  up() {},

  kneel(game, soldier, { since }) {
    if (since === partTicks(YIELDING, 'kneel') - 1) {
      settle(game, soldier);
    }
  },

  bow() {},
  light: turnToLight,
  flight() {},

  settled(game, { home }, { since }) {
    if (since === 0 && home) {
      shower(game, home);
    }
  },

  lower,
  walk,
  climb,

  back(game, { home }, { since }) {
    if (since === 0) {
      thud(game, { ...home, soft: true });
    }
  },
};

export function updateGoingHome(game, soldier) {
  const { goingHome } = soldier;
  const part = partAt(goingHome.parts, goingHome.time++);
  if (part) {
    PARTS[part.name](game, soldier, part);
  } else {
    homeAgain(game, soldier);
  }
}
