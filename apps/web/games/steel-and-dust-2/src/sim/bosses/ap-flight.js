import { AP_HEIGHT, AP_HIGHEST } from '../../data/ap.js';
import { clamp } from '../../lib/math.js';
import { isOutOfReach } from '../combat/boxes.js';
import { arenaBounds } from '../fighters/arena-bounds.js';
import { spareFencesNear } from '../hazards/low-fences.js';
import { groundAt } from '../stage/terrain.js';
import { trailHair } from './ap-drift.js';
import { trailRibbon } from './ap-ribbon.js';

const LIFT = { pull: 0.08, most: 3.4, ease: 0.24 };
const BOB = { tall: 2.5, rate: 0.055 };
const SLOWS = 0.9;
const RECOIL = { most: 26, speed: 3.4, up: 1.4 };
// thrown back once, she takes blow after blow without being thrown again for so long
const STEADY = 150;
const SWEPT = { move: { hitstun: 26 }, knockback: [3, -3] };
const TUMBLING = new Set(['juggle', 'air']);

// `held`: a move sets her height itself; otherwise she eases to `height` over the ground under her
export function flightOf(boss) {
  boss.ai.flight ??= { height: AP_HEIGHT.drift, held: false };

  return boss.ai.flight;
}

export const flyAt = (boss, height) => Object.assign(flightOf(boss), { height, held: false });

export function holdStill(boss) {
  flightOf(boss).held = true;
  Object.assign(boss, { vx: 0, vy: 0 });
}

// eases toward x, never stopping short or starting with a jerk
export function steerTo(boss, x, { most, pull = 0.06, ease = 0.12 }) {
  const wanted = clamp((x - boss.x) * pull, -most, most);
  boss.vx += (wanted - boss.vx) * ease;
}

function rise(game, boss) {
  const { height, held } = flightOf(boss);
  if (held) {
    return;
  }

  const bob = Math.sin(boss.animTime * BOB.rate) * BOB.tall;
  const to = Math.max(groundAt(game.terrain, boss.x) - height, AP_HIGHEST) + bob;
  const wanted = clamp((to - boss.y) * LIFT.pull, -LIFT.most, LIFT.most);
  boss.vy += (wanted - boss.vy) * LIFT.ease;
  boss.y += boss.vy;
}

// only landing ends a tumble, and she never lands: whatever throws her into one, she rights herself
function rightHerself(boss) {
  if (TUMBLING.has(boss.state)) {
    Object.assign(boss, { state: 'idle', airborne: false, vy: 0 });
  }
}

// one who `floats` is out of the ground's hands: no walls, no steps, no falling, in place of
// applyPhysics (physics.js)
export function applyFloat(game, boss) {
  rightHerself(boss);

  const { min, max } = arenaBounds(game, boss);
  boss.x = clamp(boss.x + boss.vx, min, max);
  if (boss.state !== 'walk') {
    boss.vx *= SLOWS;
  }

  rise(game, boss);
  trailHair(boss);
  trailRibbon(game, boss);
  spareFencesNear(game, boss);
}

// nothing throws her down: a heavy blow only sends her swinging back like a lantern
export function swayBack(game, boss, { move, direction, knockback }) {
  if (game.tickCount < (boss.ai.steadyUntil ?? 0)) {
    boss.armorFlash = 6;
    return;
  }

  boss.ai.steadyUntil = game.tickCount + STEADY;
  flyAt(boss, AP_HEIGHT.drift);
  Object.assign(boss, {
    move: null,
    hitboxActive: false,
    state: 'hurt',
    stateTime: Math.min(RECOIL.most, move.hitstun),
    vx: direction * Math.min(RECOIL.speed, knockback[0] + 1),
    vy: -RECOIL.up,
  });
}

// a hero getting up throws her back with the rest, whatever she is about and however lately she was
// thrown, but not while her light is out, when nothing can touch her
export function sweepOff(game, boss, direction) {
  if (!isOutOfReach(boss)) {
    boss.ai.steadyUntil = 0;
    swayBack(game, boss, { ...SWEPT, direction });
  }
}
