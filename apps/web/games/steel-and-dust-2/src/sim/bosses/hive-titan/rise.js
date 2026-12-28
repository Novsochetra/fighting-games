import { RISE, WRATH } from '../../../data/enemies/hive-titan-beats.js';
import { smoothstep, lerp } from '../../../lib/math.js';
import { shake } from '../../fx/camera-fx.js';
import { announceBoss } from '../../stage/spawn-enemy.js';
import { flareSun, moveSun } from '../../stage/sun.js';
import { addBurst } from '../../summons/bursts.js';
import { HANDS_APART, HOVER, easeTo, passes, shareOf } from './duel.js';
import { show, strikePose } from './poses.js';
import { pebbles } from './strikes.js';

// over the top of the screen, all of his head and all of a claw
const SKY = -80;
const CLAW_SKY = -12;
const RUMBLES = [0, 24, 48, 72];

function comeDown(duel, act) {
  const share = smoothstep(shareOf(act, RISE.stir, RISE.there));
  duel.carried = act.age < RISE.there;
  if (duel.carried) {
    Object.assign(duel.face, { x: duel.home.x, y: lerp(SKY, duel.home.y, share) });
  }
}

function landClaw(game, duel, hand) {
  const at = { x: hand.x, y: duel.floor };
  strikePose(hand, 'down');
  addBurst(game, { sprite: 'hiveTitanDust', ...at });
  pebbles(game, { ...at, count: 8, spread: 18, up: 3 });
  shake(game, 4, 14);
  game.io.sfx('hiveTitanSlam', false, { x: hand.x });
}

function dropClaw(game, duel, act, { hand, from }) {
  const lands = from + RISE.falls;
  hand.x = duel.home.x + hand.side * HANDS_APART;
  if (act.age < lands) {
    hand.y = lerp(CLAW_SKY, duel.floor, shareOf(act, from, lands) ** 2);

    return;
  }

  if (passes(act, lands)) {
    hand.y = duel.floor;
    landClaw(game, duel, hand);
  }

  if (act.age >= lands + RISE.stands) {
    show(hand, 'hang');
    easeTo(hand, { x: hand.x, y: duel.floor - HOVER }, { share: 0.1, most: 5 });
  }
}

function wake(game, duel, act) {
  duel.look = act.age < RISE.lights ? 'peace' : 'calm';
  if (act.age >= RISE.roar - 14) {
    duel.look = act.age < RISE.calm ? 'wide' : 'wrath';
  }

  if (passes(act, RISE.lights)) {
    game.io.sfx('hiveTitanWake', false, { x: duel.face.x });
  }

  if (passes(act, RISE.roar)) {
    announceBoss(game, game.boss);
    flareSun(game);
    shake(game, 4, 30);
    game.io.sfx('hiveTitanRoar', false, { x: duel.face.x });
  }
}

export function playRise(game, duel, act) {
  duel.comes = act.age < RISE.lights;
  if (passes(act, 0)) {
    moveSun(game, 1);
    strikePose(duel.face, 'peace');
    duel.hands.forEach((hand) => strikePose(hand, 'fist'));
  }

  if (RUMBLES.some((beat) => passes(act, beat))) {
    shake(game, 2, 16);
    game.io.sfx('hiveTitanRise', false, { x: duel.home.x });
  }

  comeDown(duel, act);
  duel.hands.forEach((hand, i) => dropClaw(game, duel, act, { hand, from: RISE.claws[i] }));
  wake(game, duel, act);
}

export function playWrath(game, duel, act) {
  duel.want.y -= 8;
  duel.offers = true;
  duel.look = act.age >= WRATH.roar - 12 && act.age < WRATH.calm ? 'wide' : 'wrath';
  if (passes(act, WRATH.roar)) {
    flareSun(game);
    shake(game, 5, 40);
    game.io.sfx('hiveTitanRoar', false, { x: duel.face.x });
  }

  if (act.age >= WRATH.roar && act.age < WRATH.calm && Math.floor(act.age) % 4 === 0) {
    const { left, right, floor } = duel;
    pebbles(game, { x: (left + right) / 2, y: floor - 120, count: 1, spread: 170 });
  }
}
