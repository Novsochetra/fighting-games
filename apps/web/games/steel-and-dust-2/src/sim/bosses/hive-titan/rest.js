import { LIE, STUN, TIRED } from '../../../data/enemies/hive-titan-beats.js';
import { shake } from '../../fx/camera-fx.js';
import { flareSun, setSunStep } from '../../stage/sun.js';
import { FACE_LOW, HANDS_APART, easeTo, inside, passes } from './duel.js';
import { show } from './poses.js';
import { pebbles } from './strikes.js';

// the light goes out of a hand a little before it lifts, so its best moment is seen to end
const GOES_OUT = { palmLit: 'limp', limpLit: 'limp' };
const FALL_APART = 34;
const FALLS = { share: 0.16, most: 7 };

function cutShort({ share }, act, { takes, at }) {
  act.from ??= share;
  if (act.age < at && act.from - share >= takes) {
    act.age = at;
  }
}

const dim = (hand) => show(hand, GOES_OUT[hand.pose] ?? hand.pose);

export function playLie(game, duel, act) {
  cutShort(duel, act, { takes: LIE.takes, at: LIE.dims });
  duel.look = 'calm';
  for (const hand of duel.struck) {
    if (hand.pose === 'wall') {
      show(hand, 'limpLit');
      act.x ??= duel.struck.reduce((sum, { x }) => sum + x, 0) / duel.struck.length;
    }

    const x = act.x === undefined ? hand.x : inside(duel, act.x + hand.side * FALL_APART);
    easeTo(hand, { x, y: duel.floor }, FALLS);
  }

  if (passes(act, LIE.dims)) {
    duel.struck.forEach(dim);
  }

  if (act.age >= LIE.over - 1) {
    duel.struck = [];
  }
}

function sink(duel, spread) {
  Object.assign(duel.want, { x: duel.home.x, y: duel.floor - FACE_LOW + 2 });
  duel.look = 'sad';
  for (const hand of duel.hands) {
    const x = inside(duel, duel.home.x + hand.side * spread);
    easeTo(hand, { x, y: duel.floor }, FALLS);
  }
}

export function playTired(game, duel, act) {
  cutShort(duel, act, { takes: TIRED.takes, at: TIRED.lifts });
  sink(duel, HANDS_APART - 32);
  if (passes(act, 0)) {
    duel.hands.forEach((hand) => show(hand, 'limpLit'));
  }

  if (passes(act, TIRED.lifts)) {
    duel.hands.forEach(dim);
  }
}

function strikeDumb(game, duel) {
  duel.rings = [];
  duel.struck = [];
  duel.hands.forEach((hand) => show(hand, 'limpLit'));
  setSunStep(game, 2);
  flareSun(game);
  shake(game, 4, 22);
}

export function playStun(game, duel, act) {
  cutShort(duel, act, { takes: STUN.takes, at: STUN.wake });
  if (passes(act, 0)) {
    strikeDumb(game, duel);
  }

  sink(duel, HANDS_APART - 14);
  if (act.age < STUN.reel) {
    duel.face.x += Math.sin(act.age * 1.6) * 1.8;
    pebbles(game, { x: duel.face.x, y: duel.face.y - 30, count: 1, spread: 30 });
  } else {
    duel.want.x += Math.sin(act.age * 0.09) * 7;
  }

  if (passes(act, STUN.wake)) {
    setSunStep(game, 0);
    duel.hands.forEach(dim);
  }
}
