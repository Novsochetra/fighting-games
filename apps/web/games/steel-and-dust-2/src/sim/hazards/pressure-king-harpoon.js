import { HARPOON, HARPOON_AT } from '../../data/enemies/pressure-king-beats.js';
import { smoothstep } from '../../lib/math.js';
import { bits, hotSparks } from '../bosses/pressure-king/dust.js';
import { shake } from '../fx/camera-fx.js';

const DAMAGE = 14;
const SPEED = 8;
const REELS = 7;
const HEAD = { long: 34, half: 8 };
// so near the muzzle it is still over the head of who stands there
const OVERHEAD = 44;
const CREAKS_EVERY = 8;
const LONGEST = 120;

// it goes no further than the wall at the end of the dock, where its point sticks
export function throwHarpoon(game, { from, to, row, direction }) {
  game.projectiles.push({
    ...{ kind: 'kingHarpoon', side: 'enemy', ...from, from, row, direction, speed: 0 },
    ...{ far: 0, most: Math.abs(to - from.x), sticksAt: null, time: 0 },
    ...{ damage: DAMAGE, hitTargets: new Set() },
  });
}

// the row it is on so far from the muzzle: it drops to its own in the first of its way, and flies level after
export const harpoonRow = ({ from, row }, far) =>
  from.y + (row - from.y) * smoothstep(far / HARPOON_AT.drops);

export const isFlying = ({ sticksAt }) => sticksAt === null;

export function harpoonBox({ x, y, direction, far }) {
  const long = Math.max(0, Math.min(HEAD.long, far - OVERHEAD));

  return {
    ...{ x: direction < 0 ? x : x - long, y: y - HEAD.half },
    ...{ width: long, height: HEAD.half * 2 },
  };
}

function stick(game, shot) {
  Object.assign(shot, { far: shot.most, sticksAt: shot.time });
  hotSparks(game, { x: shot.x, y: shot.y, count: 14, speed: 3 });
  bits(game, { x: shot.x - shot.direction * 4, y: shot.y, count: 8, spread: 4, up: 2.4 });
  shake(game, 3, 10);
  game.io.sfx('kingSticks', false, { x: shot.x });
}

// pulled in again it hurts nobody, so who has jumped it once is done with it
function reelIn(game, shot) {
  const since = shot.time - shot.sticksAt - HARPOON.holds;
  if (since < 0) {
    return;
  }

  shot.far -= REELS;
  if (since % CREAKS_EVERY === 0) {
    game.io.sfx('kingReels', false, { x: shot.x });
  }

  shot.dead = shot.far <= 0;
}

export function flyHarpoon(game, shot) {
  if (isFlying(shot)) {
    shot.far += SPEED;
  } else {
    reelIn(game, shot);
  }

  const far = Math.min(shot.most, Math.max(0, shot.far));
  shot.x = shot.from.x + shot.direction * far;
  shot.y = harpoonRow(shot, far);
  if (isFlying(shot) && shot.far >= shot.most) {
    stick(game, shot);
  }
}

export const HARPOON_RULE = {
  range: LONGEST,
  area: harpoonBox,
  hit: { knockback: [3.2, -3.2], knockdown: true, hitstop: 8, hitstun: 22 },
  enemyWeapon: 'hammer',
  armed: (shot) => isFlying(shot) && shot.far > OVERHEAD,
};
