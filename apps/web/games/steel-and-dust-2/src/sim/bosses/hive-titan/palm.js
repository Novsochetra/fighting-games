import { PALM } from '../../../data/enemies/hive-titan-beats.js';
import { clamp, lerp } from '../../../lib/math.js';
import { heroNear } from '../../coop/heroes.js';
import { shake } from '../../fx/camera-fx.js';
import { releaseWaves } from '../../hazards/hive-titan-waves.js';
import { addBurst } from '../../summons/bursts.js';
import { easeTo, inside, passes, shareOf } from './duel.js';
import { show, strikePose } from './poses.js';
import { PALM_HIT, pebbles, strikeHeroes } from './strikes.js';

const LIFTED = 57;
const FOLLOWS = 3.1;
const DAMAGE = 14;
const HALF = 21;
const TALL = 40;

// a palm comes down no nearer than this to a hand that lies there, so beside an open hand is the safe place
const CLEAR = 48;

const underPalm = ({ x, y }) => ({ x: x - HALF, y: y - TALL, width: HALF * 2, height: TALL });

function clearOf(duel, hand, x) {
  const lying = duel.struck.find((other) => other !== hand);
  if (!lying || Math.abs(x - lying.x) >= CLEAR) {
    return x;
  }

  const side = Math.sign(hand.x - lying.x) || hand.side;
  const beside = lying.x + side * CLEAR;

  return inside(duel, beside) === beside ? beside : lying.x - side * CLEAR;
}

// it hangs still for a moment before it falls, so there is time to walk out from under it
function lift(game, duel, act) {
  const { hand } = act;
  if (act.age < PALM.lock) {
    const { x } = heroNear(game, hand.x);
    act.x += clamp(clearOf(duel, hand, inside(duel, x)) - act.x, -FOLLOWS, FOLLOWS);
  }

  easeTo(hand, { x: act.x, y: duel.floor - LIFTED }, { share: 0.16, most: 6 });
  hand.x += act.age >= PALM.lock ? Math.sin(act.age * 2.2) * 0.8 : 0;
  act.from = hand.y;
}

function slam(game, duel, act) {
  const { hand } = act;
  const at = { x: hand.x, y: duel.floor };
  strikePose(hand, 'down');
  strikeHeroes(game, {
    area: underPalm(at),
    x: hand.x,
    damage: DAMAGE,
    hit: PALM_HIT,
    struck: act.struck,
  });

  releaseWaves(game, at);
  addBurst(game, { sprite: 'hiveTitanDust', ...at });
  pebbles(game, { ...at, count: 10, spread: 20, up: 3.4 });
  shake(game, 5, 18);
  game.io.sfx('hiveTitanSlam', false, { x: hand.x });
  duel.struck.push(hand);
}

export function playPalm(game, duel, act) {
  const { hand, age } = act;
  duel.look = 'wrath';
  if (passes(act, 0)) {
    Object.assign(act, { x: hand.x, struck: new Set() });
    show(hand, 'fist');
    game.io.sfx('hiveTitanLift', false, { x: hand.x });
  }

  if (age < PALM.fall) {
    lift(game, duel, act);

    return;
  }

  if (passes(act, PALM.fall)) {
    strikePose(hand, 'fist');
  }

  hand.x = act.x;
  hand.y = lerp(act.from, duel.floor, shareOf(act, PALM.fall, PALM.land) ** 2);
  if (passes(act, PALM.land)) {
    slam(game, duel, act);
  }

  if (passes(act, PALM.turn)) {
    show(hand, 'palmLit');
  }
}
