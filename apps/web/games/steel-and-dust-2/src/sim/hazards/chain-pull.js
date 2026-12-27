import { COLORS } from '../../art/colors.js';
import { activeEnd } from '../../data/moves/define-move.js';
import { clamp } from '../../lib/math.js';
import { startMove } from '../fighters/actions.js';
import { isFlat } from '../fighters/terrain-motion.js';
import { shake } from '../fx/camera-fx.js';
import { addSparks } from '../fx/particles.js';
import { missionOf } from '../stage/mission.js';
import { STEP_UP, floorBelow } from '../stage/terrain.js';
import { fistOf } from './chain-fist.js';

// the hook bites a hero at the chest and holds them where his chop lands (ox-moves.js): his own
// units ahead of him, and a hero's height in pixels. Its ring is drawn this far in his units short
// of the middle of its curve, which closes round the hero (warden-hazards.js)
const CHEST = 14;
const HOLD_AT = 22;
export const HOOK_SIZE = 0.7;
const HOOK_BITE = 14;
// held close, the ring stays at least this far ahead of his fist, in his units
const RING_LEAD = 3;
const HELD = 999;
const PULL_SPEED = 6;
// up onto the deck he stands on, or down off one over him: more than a step a tick, or the floor under
// the hero's feet would take them back each time (terrain-motion.js)
const LIFT_SPEED = STEP_UP * 1.5;
// let go as he raises the hammer, a hero stays reeling till the chop comes down
const LET_GO_STUN = 18;
// over a gap the blow comes so many ticks after he lets go, before a hero has fallen out of its way
const STRIKES_IN = 4;

// the ring sits on the hero's near side, so the hook's curve closes round them; a hero dragged in
// close would put it behind his fist, and the chain would run back into his own legs
function pinHook(hook, hero) {
  const boss = hook.owner;
  const toward = Math.sign(boss.x - hero.x) || -boss.facing;
  const ring = hero.x + toward * (boss.def.hook?.bite ?? HOOK_BITE) * boss.scale;
  const lead = fistOf(boss).x + boss.facing * RING_LEAD * boss.scale;
  hook.x = (ring - lead) * boss.facing < 0 ? lead : ring;
  hook.y = hero.y - CHEST;
}

export function grab(game, hook) {
  const { hero } = hook;
  hero.move = null;
  hero.hitboxActive = false;
  hero.trail.length = 0;
  Object.assign(hero, { state: 'hurt', stateTime: HELD, vx: 0, vy: 0, airborne: false });
  hook.state = 'pull';
  addSparks(game, { x: hook.x, y: hook.y, count: 8, color: COLORS.steel, speed: 2.2 });
  shake(game, 3, 8);
  game.io.sfx('blunt', false, { x: hook.x });
}

// on a road that asks (`yanksOverGaps` on its mission) nobody on his line sags into a gap, or drops into it as
// he lets go
const hangsOverGap = (game, hero) =>
  Boolean(missionOf(game).yanksOverGaps) &&
  floorBelow(game.terrain, hero.x, hero.y - STEP_UP) > hero.y + STEP_UP;

// a caught hero is brought to the level he stands on himself, a deck as much as the road; over a gap
// the line holds them up
function level(game, hero, boss) {
  const { terrain } = game;
  if (isFlat(terrain)) {
    return;
  }

  const floor = floorBelow(terrain, hero.x, boss.y - STEP_UP);
  const line = hangsOverGap(game, hero) ? boss.y : Math.max(hero.y, boss.y);
  const to = Math.min(floor, line);
  hero.y += clamp(to - hero.y, -LIFT_SPEED, LIFT_SPEED);
  Object.assign(hero, { vy: 0, airborne: false });
}

// the hero is dragged along the ground to the spot his chop lands on, reeling all the way
export function dragIn(game, hook) {
  const { owner: boss, chop } = hook;
  const { hero } = hook;
  const gap = boss.x + boss.facing * HOLD_AT * boss.scale - hero.x;
  hero.x += Math.sign(gap) * Math.min(PULL_SPEED, Math.abs(gap));
  Object.assign(hero, { vx: 0, stateTime: HELD });
  level(game, hero, boss);
  pinHook(hook, hero);
  if (Math.abs(gap) <= PULL_SPEED) {
    hook.state = 'held';
    startMove(game, boss, chop);
  }
}

export const isCaught = ({ state }) => state === 'pull' || state === 'held';

export function letGo(game, hook) {
  hook.dead = true;
  const { hero } = hook;
  if (isCaught(hook) && hero.state === 'hurt') {
    hero.stateTime = Math.min(hero.stateTime, LET_GO_STUN);
  }
}

// a hero who slips off the hook leaves him nothing to pull, and he stands down
export function loseHero(game, hook) {
  const { owner } = hook;
  letGo(game, hook);
  if (owner.move?.hook) {
    owner.moveTime = Math.max(owner.moveTime, activeEnd(owner.move));
  }
}

// the blow sends them back to the floor they came from
function strikeOverGap(game, { owner, hero }) {
  if (hangsOverGap(game, hero)) {
    owner.moveTime = Math.max(owner.moveTime, owner.move.startup - STRIKES_IN);
  }
}

export function holdHero(game, hook) {
  const { hero } = hook;
  hero.vx = 0;
  level(game, hero, hook.owner);
  pinHook(hook, hero);
  if (hook.owner.moveTime >= hook.owner.move.letGoAt) {
    strikeOverGap(game, hook);
    letGo(game, hook);
  }
}
