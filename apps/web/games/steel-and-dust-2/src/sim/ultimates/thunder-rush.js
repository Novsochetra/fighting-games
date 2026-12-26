import { WRATH_OF_THUNDER } from '../../data/ultimates/wrath-of-thunder.js';
import { applyHit } from '../combat/apply-hit.js';
import { playUltStrike } from '../combat/hit-sound.js';
import { rushTargets } from './lion-rush.js';
import { moveAlong, rushSpot, rushTarget } from './rush-spot.js';
import { THUNDER_BLOWS, thunderBlowAt } from './thunder-timing.js';
import { leaveUltShadow } from './ult-shadows.js';

const { dashAt, dashTicks, blows, blow: BLOW } = WRATH_OF_THUNDER;
// how far on he goes with nobody there
const STEP_ON = 10;
const STEP_TICKS = 3;
const BODY_MIDDLE = 20;

export const middleOf = ({ x, y, scale }) => ({ x, y: y - BODY_MIDDLE * scale });

export function sparkAt(game, player, { x, y }) {
  const { facing } = player;
  player.blowBursts.push({ sprite: 'thundermasterBlast', x, y, facing, born: game.tickCount });
}

export function strikeOne(game, player, { target, move, ahead }) {
  const at = target
    ? middleOf(target)
    : middleOf({ x: player.x + player.facing * ahead, y: player.y, scale: 1 });
  playUltStrike(game, move, at.x);
  if (target) {
    applyHit(game, { attacker: player, target, move, ...at });
  }

  sparkAt(game, player, at);
}

export function headFor(game, player, { index, reach }) {
  const { wrath } = player;
  wrath.from = { x: player.x, y: player.y };
  wrath.spot = rushSpot(game, player, {
    target: rushTarget(wrath, index),
    reach,
    stepOn: STEP_ON,
  });
  player.facing = wrath.spot.facing;
}

export function startDash(game, player) {
  player.wrath = { targets: rushTargets(game, player), from: null, spot: null };
  headFor(game, player, { index: 0, reach: blows[0].reach });
  game.io.sfx('heavyThundermasterRelease');
}

export function dash(_game, player, time) {
  moveAlong(player, player.wrath, (time - dashAt + 1) / dashTicks);
  leaveUltShadow(player);
}

export function runBlows(game, player, time) {
  const blow = thunderBlowAt(time);
  if (time === blow.start) {
    headFor(game, player, { index: THUNDER_BLOWS.indexOf(blow), reach: blow.reach });
  }

  const since = time - blow.start;
  if (since < STEP_TICKS) {
    moveAlong(player, player.wrath, (since + 1) / STEP_TICKS);
    leaveUltShadow(player);
  }

  if (time === blow.strikeAt) {
    strikeOne(game, player, { target: player.wrath.spot.target, move: BLOW, ahead: blow.reach });
  }
}
