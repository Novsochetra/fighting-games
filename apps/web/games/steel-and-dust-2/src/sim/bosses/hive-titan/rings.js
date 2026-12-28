import { RINGS } from '../../../data/enemies/hive-titan-beats.js';
import { lerp, shareOver } from '../../../lib/math.js';
import { heroNear } from '../../coop/heroes.js';
import { shake } from '../../fx/camera-fx.js';
import { flareSun, setSunStep } from '../../stage/sun.js';
import { FACE_UP, passes } from './duel.js';
import { strikeRing } from './ring-strike.js';

const RISES = 16;
const RING_CLOSED = 9;

function radiusOf(duel, age) {
  const open = (duel.right - duel.left) / 2 - 6;

  return lerp(open, RING_CLOSED, shareOver([RINGS.wait, RINGS.closed], age));
}

function openRing(game, duel, act, index) {
  const { left, right, floor } = duel;
  const x = (left + right) / 2;
  act.gap ??= heroNear(game, x).x < x ? -1 : 1;
  duel.rings.push({
    x,
    y: floor - 20,
    age: 0,
    radius: radiusOf(duel, 0),
    gap: index % 2 ? -act.gap : act.gap,
    struck: new Set(),
  });
  game.io.sfx('hiveTitanRing', false, { x });
}

function closeRings(game, duel, pace) {
  for (const ring of duel.rings) {
    ring.was = ring.radius;
    ring.age += pace;
    ring.radius = radiusOf(duel, ring.age);
    if (ring.age >= RINGS.wait) {
      strikeRing(game, ring);
    }
  }

  duel.rings = duel.rings.filter(({ age }) => age < RINGS.closed);
}

function swallow(game, duel, act) {
  if (passes(act, 0)) {
    setSunStep(game, 1);
    game.io.sfx('hiveTitanRoar', false, { x: duel.face.x });
  }

  if (passes(act, RINGS.rise)) {
    flareSun(game);
  }

  if (passes(act, RINGS.swallow)) {
    setSunStep(game, 0);
    shake(game, 4, 20);
    game.io.sfx('hiveTitanBite', false, { x: duel.face.x });
  }
}

const lookAt = (age) => {
  if (age < RINGS.swallow) {
    return 'wide';
  }

  return age < RINGS.first ? 'full' : 'blow';
};

export function playRings(game, duel, act) {
  Object.assign(duel.want, {
    x: (duel.left + duel.right) / 2,
    y: duel.floor - FACE_UP - RISES,
  });
  duel.look = lookAt(act.age);
  duel.offers = true;
  swallow(game, duel, act);
  for (let i = 0; i < act.count; i++) {
    if (passes(act, RINGS.first + RINGS.every * i)) {
      openRing(game, duel, act, i);
    }
  }

  closeRings(game, duel, act.age - act.last);
}
