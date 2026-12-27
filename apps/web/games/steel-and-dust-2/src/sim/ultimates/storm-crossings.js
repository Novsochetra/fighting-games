import { VIEW_WIDTH } from '../../config.js';
import { CRIMSON_STORM } from '../../data/ultimates/crimson-storm.js';
import { clamp } from '../../lib/math.js';
import { arenaBounds } from '../fighters/arena-bounds.js';
import { shake } from '../fx/camera-fx.js';
import { footingAt } from '../stage/terrain.js';
import { addBurst } from '../summons/bursts.js';
import { hitEveryTarget } from './common.js';
import { CROSS_AT, crossingAt, CUT_AT, FALL_AT } from './storm-timing.js';
import { leaveUltShadow } from './ult-shadows.js';

const { crossings, crossReach, crossTicks, cutFrom, cutEvery, crescentAfter } = CRIMSON_STORM;
const CUT_ON = 2;
// a cut goes through a raider's middle, not its feet, and the crescent through all of them
const BODY_MIDDLE = 18;
const CRESCENT_UP = 52;

const middleOf = (game) => game.camera.x + VIEW_WIDTH / 2;

function placeOf(game, player, { side, up }) {
  const { min, max } = arenaBounds(game, player);
  const x = clamp(middleOf(game) + side * crossReach, min, max);

  return { x, y: footingAt(game.terrain, x) - up };
}

// the painted cut rises to the right, and its mirror image to the left
function cutOf(from, to, name) {
  const risesRight = to.x > from.x === to.y < from.y;

  return {
    sprite: `redstormCut${name}`,
    x: (from.x + to.x) / 2,
    y: (from.y + to.y) / 2 - BODY_MIDDLE,
    facing: risesRight ? 1 : -1,
  };
}

export function startCrossings(game, player) {
  const first = player.x < middleOf(game) ? 1 : -1;
  let from = { x: player.x, y: player.y };
  player.storm.crossings = crossings.map(({ cut, up }, index) => {
    const to = placeOf(game, player, { side: index % 2 ? -first : first, up });
    const crossing = { from, to, cut: cutOf(from, to, cut) };
    from = to;

    return crossing;
  });
}

function cutThrough(game, player, { cut }) {
  player.blowBursts.push({ ...cut, born: game.tickCount });
  hitEveryTarget(game, player, CRIMSON_STORM.crossing);
  shake(game, 1, 4);
}

export function runCrossings(game, player, time) {
  const { from, to, cut } = player.storm.crossings[crossingAt(time)];
  const since = (time - CROSS_AT) % crossTicks;
  if (since === 0) {
    player.facing = to.x >= from.x ? 1 : -1;
    game.io.sfx('warp');
  }

  const along = 1 - (1 - (since + 1) / crossTicks) ** 2;
  player.x = from.x + (to.x - from.x) * along;
  player.y = from.y + (to.y - from.y) * along;
  leaveUltShadow(player);

  if (since === CUT_ON) {
    cutThrough(game, player, { cut });
  }
}

function lightUp(game, { sprite, x, y, facing }, time) {
  const hold = FALL_AT - time;
  addBurst(game, { sprite, x, y, direction: facing, scale: 1, behind: true, hold });
}

function lightCrescent(game, player, time) {
  const x = middleOf(game);
  const y = footingAt(game.terrain, player.x) - CRESCENT_UP;
  lightUp(game, { sprite: 'redstormCrescent', x, y, facing: player.facing }, time);
  shake(game, 3, FALL_AT - time);
  game.io.sfx('sever');
}

export function lightCuts(game, player, time) {
  const since = time - CUT_AT;
  const cut = player.storm.crossings[(since - cutFrom) / cutEvery]?.cut;
  if (cut) {
    lightUp(game, cut, time);
  }

  if (since === crescentAfter) {
    lightCrescent(game, player, time);
  }
}
