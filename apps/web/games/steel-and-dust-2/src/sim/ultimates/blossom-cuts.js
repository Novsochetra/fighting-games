import { VIEW_WIDTH } from '../../config.js';
import { SILENT_BLOSSOM } from '../../data/ultimates/silent-blossom.js';
import { clamp } from '../../lib/math.js';
import { arenaBounds } from '../fighters/arena-bounds.js';
import { shake } from '../fx/camera-fx.js';
import { addBurst } from '../summons/bursts.js';
import { strikeOne } from './blow-rush.js';
import { BLOSSOM_CUTS, cutAt, PASS_AT } from './blossom-timing.js';
import { hitEveryTarget, ultTargets } from './common.js';
import { keepThemUp, roadUnder } from './keep-up.js';
import { rushTargets } from './lion-rush.js';
import { rushTarget } from './rush-spot.js';
import { leaveUltShadow } from './ult-shadows.js';

const { cut: CUT, pass: PASS, passReach, passTicks } = SILENT_BLOSSOM;
const SHADOW = ['dash', 2];
const BODY_MIDDLE = 24;
// ticks into the pass at which he is in the middle of them
const PASS_STRIKE = 3;

const screenMiddle = (game) => game.camera.x + VIEW_WIDTH / 2;

export function vanish(game, player) {
  const { x, y } = player;
  player.blowRush = { targets: rushTargets(game, player), spark: 'blossomroninBlow', still: true };
  addBurst(game, { sprite: 'blossomroninGone', x, y: y - BODY_MIDDLE });
  game.io.sfx('warp');
}

// on the far side of the raider, or on the near one where the road ends; with nobody left he cuts the
// air round the middle of the screen
function spotOf(game, player, { target, side, reach, up }) {
  const { min, max } = arenaBounds(game, player);
  const centre = target ?? { x: screenMiddle(game), y: roadUnder(game, player), scale: 1 };
  const away = side * reach * centre.scale;
  const wanted = centre.x + away;
  const x = clamp(wanted < min || wanted > max ? centre.x - away : wanted, min, max);
  const y = Math.min(centre.y - up, roadUnder(game, { x }));

  return { x, y, facing: centre.x >= x ? 1 : -1 };
}

function appearAt(player, spot) {
  const facing = spot.x >= player.x ? 1 : -1;
  leaveUltShadow(player, { sprite: SHADOW, facing });
  leaveUltShadow(player, {
    sprite: SHADOW,
    facing,
    x: (player.x + spot.x) / 2,
    y: (player.y + spot.y) / 2,
  });
  Object.assign(player, spot);
}

export function cutFromAllSides(game, player, time) {
  keepThemUp(game);
  const cut = cutAt(time);
  if (time !== cut.start) {
    return;
  }

  const target = rushTarget(player.blowRush, BLOSSOM_CUTS.indexOf(cut));
  appearAt(player, spotOf(game, player, { ...cut, target }));
  strikeOne(game, player, { target, move: CUT, ahead: cut.reach });
}

// he ends on the side fewer of them are on, so they hang in front of the moon behind him
function restingSide(game, player) {
  const targets = ultTargets(game);
  const middle = screenMiddle(game);
  const right = targets.filter(({ x }) => x > middle).length;
  if (right * 2 === targets.length) {
    return player.facing;
  }

  return right * 2 > targets.length ? -1 : 1;
}

function restingPlace(game, player, side) {
  const { min, max } = arenaBounds(game, player);

  return clamp(screenMiddle(game) + side * passReach, min, max);
}

function startPass(game, player) {
  const side = restingSide(game, player);
  const from = restingPlace(game, player, -side);
  appearAt(player, { x: from, y: roadUnder(game, { x: from }), facing: side });
  Object.assign(player.blowRush, { passFrom: from, passTo: restingPlace(game, player, side) });
  game.io.sfx('heavyBlossomroninRelease');
}

function strikePass(game, player) {
  const x = screenMiddle(game);
  const y = roadUnder(game, player) - BODY_MIDDLE * 2;
  addBurst(game, { sprite: 'blossomroninCrescent', x, y, direction: player.facing });
  hitEveryTarget(game, player, PASS);
  shake(game, 4, 12);
}

export function passThrough(game, player, time) {
  keepThemUp(game);
  if (time === PASS_AT) {
    startPass(game, player);
  }

  const since = time - PASS_AT;
  const { passFrom, passTo } = player.blowRush;
  leaveUltShadow(player, { sprite: SHADOW });
  player.x = passFrom + ((passTo - passFrom) * (since + 1)) / passTicks;
  player.y = roadUnder(game, player);
  if (since === PASS_STRIKE) {
    strikePass(game, player);
  }
}
