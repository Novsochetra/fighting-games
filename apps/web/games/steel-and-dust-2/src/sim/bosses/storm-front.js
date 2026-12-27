import { bossTurned } from '../brains/enemy/kit-phase.js';
import { screenEdges } from '../fighters/arena-bounds.js';
import { isHovering } from '../fighters/hover.js';
import { nudge } from '../fighters/terrain-motion.js';
import { currentZone } from '../stage/mission.js';

const OUT = { left: 0, right: 0 };
// how much of each end a front takes where the zone does not say
const ANYWHERE = { left: 96, right: 96 };
// how long it takes to roll in, and to draw back
export const STORM_ROLL = 60;
export const STORM_BACK = 90;
// how long it takes to fall out of the air once he is beaten
export const STORM_FALL = 60;

// a move brings the dust in over one end or both for a while (its `storm`: { ticks, sides:
// ['left', 'right'] }); it hides who stands in it and hurts nobody
export function callStorm(game, boss, { storm }) {
  game.stormCall = {
    boss,
    sides: storm.sides ?? ['left', 'right'],
    until: game.tickCount + storm.ticks,
  };
}

const widths = (game) => currentZone(game)?.storm ?? null;

function calledFor({ stormCall, tickCount }) {
  const up = stormCall && tickCount < stormCall.until && stormCall.boss.state !== 'ko';

  return up ? stormCall.sides : [];
}

const standsAndTurned = (boss) => Boolean(boss) && boss.state !== 'ko' && bossTurned(boss);

// how many px of each end of the screen the storm is to cover now: both while the zone's boss is
// under half his health, and whatever a move has called
export function stormTarget(game) {
  const own = widths(game);
  const width = own ?? ANYWHERE;
  const sides = own && standsAndTurned(game.boss) ? ['left', 'right'] : calledFor(game);

  return sides.length
    ? {
        left: sides.includes('left') ? width.left : 0,
        right: sides.includes('right') ? width.right : 0,
      }
    : OUT;
}

// the ends of the screen between the two fronts, where they stand or will once they have rolled in
export function clearOfStorm(game) {
  const { left, right } = screenEdges(game);
  const now = game.storm ?? OUT;
  const target = stormTarget(game);

  return {
    left: left + Math.max(now.left, target.left),
    right: right - Math.max(now.right, target.right),
  };
}

const ease = (now, target, width) => {
  const step = width / (target > now ? STORM_ROLL : STORM_BACK);

  return target > now ? Math.min(target, now + step) : Math.max(target, now - step);
};

// the wind is his: once he is beaten the dust drops where it stands
function letFall(storm) {
  const fallen = (storm.fallen ?? 0) + 1;

  return fallen < STORM_FALL ? { ...storm, fallen } : OUT;
}

// the front rolls in and draws back, so nobody is hidden before the dust is seen to reach him
export function updateStorm(game) {
  const target = stormTarget(game);
  const now = game.storm ?? OUT;
  if (target === OUT && now === OUT) {
    return;
  }

  if (now.fallen || game.boss?.state === 'ko') {
    game.storm = letFall(now);
    return;
  }

  const width = widths(game) ?? ANYWHERE;
  const left = ease(now.left, target.left, width.left);
  const right = ease(now.right, target.right, width.right);
  game.storm = left > 0 || right > 0 ? { left, right } : OUT;
  blowInward(game);
}

// one on the wing flies as he likes, and one still coming in or done for is left alone
const isBlown = (fighter) =>
  !fighter.entering && !fighter.posted && fighter.state !== 'ko' && !isHovering(fighter);

// how far past a front it still blows, so that nobody comes to rest on the very edge of the dust
const PAST = 10;
const BLOWS = { least: 0.4, most: 0.9, deep: 70 };

const strengthAt = (depth) =>
  BLOWS.least + (BLOWS.most - BLOWS.least) * Math.min(1, depth / BLOWS.deep);

// the dust gives nobody a place to fight from: it blows whoever stands in it gently back into the open
function blowInward(game) {
  const { left, right } = screenEdges(game);
  const { storm } = game;
  for (const fighter of game.fighters.filter(isBlown)) {
    const inLeft = storm.left && left + storm.left + PAST - fighter.x;
    const inRight = storm.right && fighter.x - (right - storm.right - PAST);
    if (inLeft > 0) {
      nudge(game.terrain, fighter, strengthAt(inLeft));
    } else if (inRight > 0) {
      nudge(game.terrain, fighter, -strengthAt(inRight));
    }
  }
}

// which end's dust a spot stands in, or null
export function stormOver(game, x) {
  const storm = game.storm ?? OUT;
  if (storm.fallen) {
    return null;
  }

  const { left, right } = screenEdges(game);
  if (x < left + storm.left) {
    return 'left';
  }

  return x > right - storm.right ? 'right' : null;
}

export function showEyes(game, { x, y, ticks }) {
  game.stormEyes = { x, y, from: game.tickCount, until: game.tickCount + ticks };
}

export function clearStorm(game) {
  Object.assign(game, {
    storm: null,
    stormCall: null,
    stormEyes: null,
    stormTongue: null,
    gale: null,
    gustHeard: null,
  });
}
