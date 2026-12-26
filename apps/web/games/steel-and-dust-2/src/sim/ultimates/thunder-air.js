import { WRATH_OF_THUNDER } from '../../data/ultimates/wrath-of-thunder.js';
import { bodyPoint } from '../fighters/body-point.js';
import { TUMBLE_GRAVITY } from '../fighters/physics.js';
import { shake } from '../fx/camera-fx.js';
import { groundAt } from '../stage/terrain.js';
import { hitEveryTarget, ultTargets } from './common.js';
import { moveAlong, rushTarget } from './rush-spot.js';
import { headFor, middleOf, sparkAt, strikeOne } from './thunder-rush.js';
import { DIVE_AT, HANG_AT, LIFT_AT, ROLL_AT, SPIN_AT } from './thunder-timing.js';
import { leaveUltShadow } from './ult-shadows.js';

const { rise, shadow, roll, shadows, shadowEvery, spinUp, hangUp } = WRATH_OF_THUNDER;
const { rollTicks, hangTicks, diveTicks } = WRATH_OF_THUNDER;
const ROLL_STRIKES_ON = 5;
const ROLL_REACH = 8;
const RISE_SPARK = { ahead: 22, up: 40 };
// both ends of the staff he holds over his head
const STAFF_ENDS = [
  { ahead: -16, up: 36 },
  { ahead: 9, up: 48 },
];
const SPARK_EVERY = 6;

const roadUnder = (game, { x }) => groundAt(game.terrain, x);

// as much speed up as the pull down the physics adds on this tick, so they hang still
export function keepThemUp(game) {
  for (const target of ultTargets(game)) {
    if (target.state === 'juggle') {
      target.vy = Math.min(target.vy, -TUMBLE_GRAVITY);
    }
  }
}

export function lift(game, player, time) {
  if (time === LIFT_AT) {
    hitEveryTarget(game, player, rise);
    sparkAt(game, player, bodyPoint(player, RISE_SPARK));
    shake(game, 3, 10);
  }

  if (time >= LIFT_AT) {
    const along = (time - LIFT_AT + 1) / (SPIN_AT - LIFT_AT);
    player.y = roadUnder(game, player) - spinUp * along;
  }
}

function castShadow(game, player, { index, target }) {
  const { frame, side, tip } = shadows[index];
  const [ahead, up] = tip;
  const at = middleOf(target);
  leaveUltShadow(player, {
    sprite: ['thunder_shade', frame],
    x: at.x + side * ahead,
    y: at.y + up,
    facing: -side,
  });
}

export function spin(game, player, time) {
  keepThemUp(game);

  const since = time - SPIN_AT;
  if (since % shadowEvery !== 0) {
    return;
  }

  const index = since / shadowEvery;
  const target = rushTarget(player.wrath, index);
  if (target) {
    castShadow(game, player, { index, target });
    strikeOne(game, player, { target, move: shadow });
  }
}

export function rollThrough(game, player, time) {
  keepThemUp(game);

  const since = time - ROLL_AT;
  const step = since % rollTicks;
  if (step === 0) {
    headFor(game, player, { index: since / rollTicks, reach: ROLL_REACH });
    const { spot } = player.wrath;
    spot.y = Math.min(spot.y, roadUnder(game, spot) - spinUp);
    game.io.sfx('warp');
  }

  moveAlong(player, player.wrath, Math.min(1, (step + 1) / ROLL_STRIKES_ON));
  leaveUltShadow(player, { sprite: ['falling_thunder', player.ultFrame[1]] });
  if (step === ROLL_STRIKES_ON) {
    strikeOne(game, player, { target: player.wrath.spot.target, move: roll, ahead: ROLL_REACH });
  }
}

export function hang(game, player, time) {
  keepThemUp(game);

  const since = time - HANG_AT;
  const from = player.wrath.spot.y;
  const top = Math.min(from, roadUnder(game, player) - hangUp);
  player.y = from + (top - from) * Math.min(1, (since * 2) / hangTicks);
  player.wrath.top = player.y;

  if (since % SPARK_EVERY === 0) {
    STAFF_ENDS.forEach((end) => sparkAt(game, player, bodyPoint(player, end)));
    game.io.sfx('zap', false, { x: player.x });
  }
}

export function dive(game, player, time) {
  const { top } = player.wrath;
  const along = (time - DIVE_AT + 1) / diveTicks;
  player.y = top + (roadUnder(game, player) - top) * along;
  leaveUltShadow(player);
}
