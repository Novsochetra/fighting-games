import { FX_COLORS } from '../../../art/fx-colors.js';
import { SWEEP } from '../../../data/enemies/hive-titan-beats.js';
import { lerp } from '../../../lib/math.js';
import { shake } from '../../fx/camera-fx.js';
import { addDust, addSparks } from '../../fx/particles.js';
import { addBurst } from '../../summons/bursts.js';
import { easeTo, passes, shareOf } from './duel.js';
import { show } from './poses.js';
import { SWEEP_HIT, pebbles, strikeHeroes } from './strikes.js';

const DAMAGE = 12;
// low enough that who stands on a gong's plinth, or jumps, is over it
const TALL = 15;
const HALF = 21;
const EDGE = 28;
const FINGERS = 26;
const SCRAPES = [SWEEP.set, SWEEP.set + 18];
// how much higher the other hand keeps meanwhile
const OUT_OF_WAY = 12;

// away from the wall slowly, then all at once, and it slows as it comes to the other end
const rushed = (share) => share ** 1.5 * (1 - 0.12 * Math.sin(share * Math.PI));

function scrape(game, duel, act) {
  const { hand } = act;
  // the sparks fly from where the tips were before the claw jerks on
  const tips = { x: hand.x - hand.side * FINGERS, y: duel.floor - 2 };

  hand.x = act.from + Math.sin(act.age * 1.9) * 1.4;
  hand.y = duel.floor;
  if (SCRAPES.some((beat) => passes(act, beat))) {
    game.io.sfx('hiveTitanScrape', false, { x: hand.x });
  }

  if (Math.floor(act.age) % 3 === 0) {
    addSparks(game, { ...tips, count: 2, color: FX_COLORS.gazeGold, speed: 2.6 });
  }
}

function rush(game, duel, act) {
  const { hand } = act;
  const share = shareOf(act, SWEEP.rush, SWEEP.rush + SWEEP.crossing);
  const x = lerp(act.from, act.to, rushed(share));
  const area = { x: x - HALF, y: duel.floor - TALL, width: HALF * 2, height: TALL };

  hand.x = x;
  hand.y = duel.floor;

  if (share < 1) {
    const direction = -hand.side;
    strikeHeroes(game, { area, x, direction, damage: DAMAGE, hit: SWEEP_HIT, struck: act.struck });
    addDust(game, { x: x - hand.side * FINGERS, y: duel.floor, count: 2 });
    addSparks(game, {
      x: x - hand.side * FINGERS,
      y: duel.floor - 2,
      count: 1,
      color: FX_COLORS.gazeGold,
      speed: 2,
    });
  }
}

function stop(game, duel, { hand }) {
  addBurst(game, { sprite: 'hiveTitanBurst', x: hand.x, y: duel.floor, direction: -hand.side });
  pebbles(game, { x: hand.x, y: duel.floor, count: 6, up: 2.6 });
  shake(game, 3, 10);
  game.io.sfx('hiveTitanThud', false, { x: hand.x });

  show(hand, 'limpLit');
  duel.struck.push(hand);
}

export function playSweep(game, duel, act) {
  const { hand, age } = act;
  duel.look = 'wrath';
  duel.hands.find((each) => each !== hand).aside = OUT_OF_WAY;

  if (passes(act, 0)) {
    const [from, to] = [duel.left + EDGE, duel.right - EDGE];
    Object.assign(act, hand.side < 0 ? { from, to } : { from: to, to: from }, {
      struck: new Set(),
    });
    show(hand, 'lean');
  }

  if (age < SWEEP.set) {
    easeTo(hand, { x: act.from, y: duel.floor }, { share: 0.2, most: 11 });

    return;
  }

  if (passes(act, SWEEP.rush)) {
    game.io.sfx('hiveTitanRush', false, { x: hand.x });
  }

  if (age < SWEEP.rush) {
    scrape(game, duel, act);
  } else {
    rush(game, duel, act);
  }

  if (passes(act, SWEEP.rush + SWEEP.crossing)) {
    stop(game, duel, act);
  }
}
