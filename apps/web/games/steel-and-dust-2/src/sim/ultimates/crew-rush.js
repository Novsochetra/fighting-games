import { BREAKSPIN_HEAVY_ART as ART } from '../../art/heavy-fx/breakspin.js';
import { SHADOW_CREW } from '../../data/ultimates/shadow-crew.js';
import { applyHit } from '../combat/apply-hit.js';
import { playUltStrike } from '../combat/hit-sound.js';
import { bodyPoint } from '../fighters/body-point.js';
import { addBurst } from '../summons/bursts.js';
import { CREW_BLOWS, crewBlowAt } from './crew-timing.js';
import { rushTargets } from './lion-rush.js';
import { moveAlong, rushSpot, rushTarget } from './rush-spot.js';

const { zipTicks, blow: BLOW } = SHADOW_CREW;
// px from a raider he strikes it from, and how far on he goes with nobody there
const REACH = 18;
const STEP_ON = 16;
const SWEEP_AT = { ahead: 22, up: 26 };

export function startCrewRush(game, player) {
  player.crewRush = { targets: rushTargets(game, player), from: null, spot: null, slowMotion: 0 };
}

export const crewTarget = (player, index) => rushTarget(player.crewRush, index);

export function fireImage(player, index) {
  player.afterimages.push({
    x: player.x,
    y: player.y,
    facing: player.facing,
    sprite: player.ultFrame,
    color: ART.shadows[index % ART.shadows.length],
    life: 11,
  });
}

function strike(game, player, target) {
  const x = target ? target.x : player.x + player.facing * REACH;
  const y = target ? target.y - 18 * target.scale : player.y - 24;
  playUltStrike(game, BLOW, x);
  if (target) {
    applyHit(game, { attacker: player, target, move: BLOW, x, y });
  }

  const sweep = { sprite: 'breakspinArc', scale: 0.9, direction: player.facing };
  addBurst(game, { ...sweep, ...bodyPoint(player, SWEEP_AT) });
}

export function runCrewRush(game, player, time) {
  const blow = crewBlowAt(time);
  const index = CREW_BLOWS.indexOf(blow);
  const { crewRush: rush } = player;
  if (time === blow.start) {
    rush.from = { x: player.x, y: player.y };
    const target = crewTarget(player, index);
    rush.spot = rushSpot(game, player, { target, reach: REACH, stepOn: STEP_ON });
    player.facing = rush.spot.facing;
  }

  const since = time - blow.start;
  if (since < zipTicks) {
    moveAlong(player, rush, (since + 1) / zipTicks);
    fireImage(player, index + since);
  }

  if (time === blow.strikeAt) {
    strike(game, player, rush.spot.target);
  }
}
