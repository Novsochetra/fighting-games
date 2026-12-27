import { VIEW_WIDTH } from '../../config.js';
import { BLUE_CYCLONE } from '../../data/ultimates/blue-cyclone.js';
import { clamp } from '../../lib/math.js';
import { shake } from '../fx/camera-fx.js';
import { addBurst } from '../summons/bursts.js';
import { runBlowList, sparkAt, startBlowRush, strikeOne } from './blow-rush.js';
import { ultTargets } from './common.js';
import { BACK_AT, CATCH_AT, CYCLONE_BLOWS, FLY_AT, TURN_AT } from './cyclone-timing.js';
import { leaveUltShadow } from './ult-shadows.js';

const { blows, thrown: THROWN, outTicks, backTicks, fling, haul, blow: BLOW } = BLUE_CYCLONE;
// the strip lights up in its first frame, then these turn until he has it back
const TURNING = [1, 5];

const aheadOf = (player, { x }) => (x - player.x) * player.facing;

function faceMost(game, player) {
  const sides = ultTargets(game).reduce((sum, { x }) => sum + Math.sign(x - player.x), 0);
  player.facing = Math.sign(sides) || player.facing;
}

function farOut(game, player) {
  const edge = player.facing > 0 ? game.camera.x + VIEW_WIDTH : game.camera.x;
  const room = Math.abs(edge - player.x) - THROWN.edge;
  const last = Math.max(0, ...ultTargets(game).map((target) => aheadOf(player, target)));

  return clamp(last + THROWN.past, Math.min(THROWN.least, room), Math.max(THROWN.hand, room));
}

export function windUp(game, player) {
  startBlowRush(game, player, { reach: blows[0].reach, spark: 'bluetigerBlast' });
  faceMost(game, player);
  game.io.sfx('heavyBluetigerCharge');
}

export function letFly(game, player) {
  const at = { ahead: THROWN.hand, up: THROWN.up };
  Object.assign(player.blowRush, { thrown: at, far: farOut(game, player), struck: new Set() });
  addBurst(game, {
    sprite: 'bluetigerThrown',
    x: player.x,
    y: player.y - THROWN.up,
    follow: { fighter: player, at, loop: TURNING, whileStrip: 'chain_throw' },
  });
  leaveUltShadow(player);
  shake(game, 3, 8);
  game.io.sfx('heavyBluetigerRelease');
}

// quick off his hand and slow at the far end, so it seems to hang there before it comes back
function aheadAt(time, far) {
  const { hand } = THROWN;
  if (time < TURN_AT) {
    const left = 1 - (time - FLY_AT + 1) / outTicks;

    return hand + (far - hand) * (1 - left * left);
  }

  const back = Math.max(0, time - BACK_AT + 1) / backTicks;

  return hand + (far - hand) * (1 - back * back);
}

// what it cuts through going out flies on, and what it meets coming back it brings along with it
function strikePassed(game, player, { from, to, move }) {
  const { struck } = player.blowRush;
  const near = Math.min(from, to) - THROWN.radius;
  const far = Math.max(from, to) + THROWN.radius;
  const passed = ultTargets(game).filter((target) => {
    const ahead = aheadOf(player, target);

    return !struck.has(target) && ahead >= near && ahead <= far;
  });

  const { facing } = player;
  player.facing = move === haul ? -facing : facing;
  for (const target of passed) {
    struck.add(target);
    strikeOne(game, player, { target, move });
  }

  player.facing = facing;
}

export function runThrow(game, player, time) {
  if (time < FLY_AT || time >= CATCH_AT) {
    return;
  }

  const { blowRush } = player;
  if (time === BACK_AT) {
    blowRush.struck.clear();
    game.io.sfx('warp');
  }

  const from = blowRush.thrown.ahead;
  blowRush.thrown.ahead = aheadAt(time, blowRush.far);
  const move = time < BACK_AT ? fling : haul;
  strikePassed(game, player, { from, to: blowRush.thrown.ahead, move });
}

export function catchIt(game, player) {
  sparkAt(game, player, { x: player.x + player.facing * THROWN.hand, y: player.y - THROWN.up });
  shake(game, 2, 6);
  game.io.sfx('heavyBluetigerRelease');
}

export function runBlows(game, player, time) {
  runBlowList(game, player, { list: CYCLONE_BLOWS, time, move: BLOW });
}
