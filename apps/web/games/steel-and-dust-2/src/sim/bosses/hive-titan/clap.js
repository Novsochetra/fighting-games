import { FX_COLORS } from '../../../art/fx-colors.js';
import { CLAP } from '../../../data/enemies/hive-titan-beats.js';
import { lerp } from '../../../lib/math.js';
import { heroNear } from '../../coop/heroes.js';
import { shake } from '../../fx/camera-fx.js';
import { addRing } from '../../fx/effects.js';
import { addDust } from '../../fx/particles.js';
import { addBurst } from '../../summons/bursts.js';
import { easeTo, inside, passes, shareOf } from './duel.js';
import { show } from './poses.js';
import { CLAP_HIT, pebbles, strikeHeroes } from './strikes.js';

const DAMAGE = 14;
const HALF = 14;
const TALL = 33;
const EDGE = 20;
// each stops this far from the middle of the clap
const MEETS = 19;
const DRAWS_BACK = 7;

const endOf = (duel, { side }) => (side < 0 ? duel.left + EDGE : duel.right - EDGE);

function drawBack(duel, act) {
  const back = shareOf(act, CLAP.set, CLAP.rush);
  const { floor } = duel;
  for (const hand of duel.hands) {
    const x = endOf(duel, hand) + hand.side * DRAWS_BACK * back + Math.sin(act.age * 1.7) * back;
    easeTo(hand, { x, y: floor }, { share: 0.2, most: 11 });
  }
}

function closeIn(game, duel, act) {
  const share = shareOf(act, CLAP.rush, CLAP.meet) ** 2;
  for (const hand of duel.hands) {
    const direction = -hand.side;
    hand.x = lerp(act.from[hand.side], act.x + hand.side * MEETS, share);
    hand.y = duel.floor;
    const area = { x: hand.x - HALF, y: duel.floor - TALL, width: HALF * 2, height: TALL };
    strikeHeroes(game, {
      area,
      x: hand.x,
      direction,
      damage: DAMAGE,
      hit: CLAP_HIT,
      struck: act.struck,
    });
    addDust(game, { x: hand.x + hand.side * HALF, y: duel.floor, count: 1 });
  }
}

function meet(game, duel, act) {
  const at = { x: act.x, y: duel.floor };
  addBurst(game, { sprite: 'hiveTitanBurst', ...at });
  addBurst(game, { sprite: 'hiveTitanBurst', ...at, direction: -1 });
  addRing(game, { x: act.x, y: duel.floor - 26, color: FX_COLORS.gazeGold, big: true });
  pebbles(game, { ...at, count: 10, up: 4 });
  shake(game, 5, 16);
  game.io.sfx('hiveTitanClap', false, { x: act.x });
  duel.struck.push(...duel.hands);
}

export function playClap(game, duel, act) {
  const { age } = act;
  duel.look = 'wrath';
  if (passes(act, 0)) {
    act.struck = new Set();
    duel.hands.forEach((hand) => show(hand, 'wall'));
  }

  if (age < CLAP.aim) {
    act.x = inside(duel, heroNear(game, duel.face.x).x, 60);
  }

  if (age < CLAP.rush) {
    drawBack(duel, act);

    return;
  }

  if (passes(act, CLAP.rush)) {
    act.from = Object.fromEntries(duel.hands.map(({ side, x }) => [side, x]));
    game.io.sfx('hiveTitanRush', false, { x: act.x });
  }

  if (age < CLAP.meet) {
    closeIn(game, duel, act);

    return;
  }

  if (passes(act, CLAP.meet)) {
    closeIn(game, duel, act);
    meet(game, duel, act);
  }
}
