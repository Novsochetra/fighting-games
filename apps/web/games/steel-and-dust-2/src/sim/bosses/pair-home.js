import { FX_COLORS } from '../../art/fx-colors.js';
import { shake } from '../fx/camera-fx.js';
import { addRing } from '../fx/effects.js';
import { addDust, addSparks } from '../fx/particles.js';
import { bodyPoint } from '../fighters/body-point.js';
import { clamp } from '../../lib/math.js';
import { plinthSpot, sittingFace } from './pair-ground.js';

// as far as its paws carry it at the walk strip's ticks a frame below, so they hold the ground
const PACE = 1.16;
const SHAKE_TICKS = 30;
// its climb is a leap like any other: it gathers itself, flies, and lands on its fore paws first
const HOP = {
  strip: 'pounce',
  leaves: 10,
  lands: 36,
  ticks: 48,
  arc: 22,
  frameAt: [0, 4, 7, 10, 14, 19, 28, 36, 42],
  frameOrder: [1, 2, 3, 4, 5, 6, 8, 9, 10],
};
// the grey has climbed all over it, and the garland lies round its neck (the strip's last frame)
const STONE_AT = 40;
const GARLAND_AT = 48;
// it leaps up onto a raised plinth from its foot, and from anywhere if something bars its way
const LEAP_FROM = 34;
const NEAR = 2;
const WALK_LIMIT = 420;

const next = (lion, step) => {
  lion.resting = { step, time: 0 };
};

const homeOf = (game, lion) => plinthSpot(game, lion.ai.ground, lion.ai.home);

function shakeOff(game, lion) {
  if (lion.airborne) {
    lion.resting.time = 0;
    return;
  }

  if (lion.resting.time % 8 === 0) {
    addDust(game, { x: lion.x, y: lion.y, count: 4, color: FX_COLORS.sandstone });
  }

  if (lion.resting.time >= SHAKE_TICKS) {
    next(lion, 'walk');
  }
}

function walkBack(game, lion) {
  const home = homeOf(game, lion);
  const gap = home.x - lion.x;
  const near = home.y < lion.y - 1 ? LEAP_FROM : NEAR;
  if (Math.abs(gap) > NEAR) {
    lion.facing = Math.sign(gap);
  }

  if (Math.abs(gap) <= near || lion.resting.time > WALK_LIMIT) {
    lion.vx = 0;
    lion.resting = { step: 'hop', time: 0, from: { x: lion.x, y: lion.y } };
    return;
  }

  lion.vx = lion.facing * Math.min(PACE, Math.abs(gap));
}

function takeSeat(game, lion, seat) {
  lion.facing = sittingFace(lion.ai.ground, lion.ai.home);
  lion.ai.held = seat;
  Object.assign(lion, { ...seat, vx: 0, vy: 0, airborne: false });
  next(lion, 'sit');
}

function hopUp(game, lion) {
  const { from, time } = lion.resting;
  const to = homeOf(game, lion);
  if (to.y >= from.y - 1 || time >= HOP.ticks) {
    takeSeat(game, lion, to);
    return;
  }

  const share = clamp((time - HOP.leaves) / (HOP.lands - HOP.leaves), 0, 1);
  const arc = 4 * HOP.arc * share * (1 - share);
  Object.assign(lion, { x: from.x + (to.x - from.x) * share, vx: 0, vy: 0 });
  Object.assign(lion, { y: from.y + (to.y - from.y) * share - arc });
  lion.airborne = share > 0 && share < 1;

  if (time === HOP.leaves || time === HOP.lands) {
    addDust(game, { x: lion.x, y: lion.y, count: 8, color: FX_COLORS.sandstone });
  }
}

function sitForGood(game, lion) {
  Object.assign(lion, { ...lion.ai.held, vx: 0, vy: 0 });
  if (lion.resting.time === STONE_AT) {
    addRing(game, { ...bodyPoint(lion, { up: 18 }), color: FX_COLORS.amberGold });
    shake(game, 1, 8);
    game.io.sfx('stoneGaze', false, { x: lion.x });
  }

  if (lion.resting.time === GARLAND_AT) {
    const at = bodyPoint(lion, { ahead: 10, up: 24 });
    addSparks(game, { ...at, count: 10, color: FX_COLORS.amberGold, speed: 1.6 });
  }
}

const STEPS = { shake: shakeOff, walk: walkBack, hop: hopUp, sit: sitForGood };

export function walkHome(game, lion) {
  lion.resting.time++;
  STEPS[lion.resting.step](game, lion);
}

// [strip, ticks a frame, whether it loops], as enemy-animation.js plays it
const STRIP_OF = { shake: ['idle', 9, true], walk: ['walk', 3, true] };

export const restStrip = ({ step }) => STRIP_OF[step] ?? ['stone', 8, false];

export const hopOf = ({ step }) => (step === 'hop' ? HOP : null);
