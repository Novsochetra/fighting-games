import { BREAKSPIN_HEAVY_ART as ART } from '../../art/heavy-fx/breakspin.js';
import { SHADOW_CREW } from '../../data/ultimates/shadow-crew.js';
import { clamp } from '../../lib/math.js';
import { applyHit } from '../combat/apply-hit.js';
import { playUltStrike } from '../combat/hit-sound.js';
import { arenaBounds } from '../fighters/arena-bounds.js';
import { bodyPoint } from '../fighters/body-point.js';
import { groundAt } from '../stage/terrain.js';
import { addBurst } from '../summons/bursts.js';
import { CREW_BLOWS, crewBlowAt } from './crew-timing.js';
import { rushTargets } from './lion-rush.js';

const { zipTicks, blow: BLOW } = SHADOW_CREW;
// px from a raider he strikes it from, and how far on he goes with nobody there
const REACH = 18;
const STEP_ON = 16;
const SWEEP_AT = { ahead: 22, up: 26 };

export function startCrewRush(game, player) {
  player.crewRush = { targets: rushTargets(game, player), from: null, spot: null, slowMotion: 0 };
}

export function crewTarget(player, index) {
  const alive = player.crewRush.targets.filter(
    (target) => target.state !== 'ko' && !target.removed,
  );

  return alive.length ? alive[index % alive.length] : null;
}

// he keeps to the side he comes from, so he drives them on; past a screen edge he takes the other
function blowSpot(game, player, index) {
  const target = crewTarget(player, index);
  const { min, max } = arenaBounds(game, player);
  if (!target) {
    const x = clamp(player.x + player.facing * STEP_ON, min, max);

    return { x, y: groundAt(game.terrain, x), target, facing: player.facing };
  }

  const side = target.x >= player.x ? 1 : -1;
  const reach = REACH * target.scale;
  const near = target.x - side * reach;
  const x = near < min || near > max ? target.x + side * reach : near;

  return {
    x: clamp(x, min, max),
    y: Math.min(target.y, groundAt(game.terrain, x)),
    target,
    facing: target.x >= x ? 1 : -1,
  };
}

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
    rush.spot = blowSpot(game, player, index);
    player.facing = rush.spot.facing;
  }

  const since = time - blow.start;
  if (since < zipTicks) {
    const along = (since + 1) / zipTicks;
    player.x = rush.from.x + (rush.spot.x - rush.from.x) * along;
    player.y = rush.from.y + (rush.spot.y - rush.from.y) * along;
    fireImage(player, index + since);
  }

  if (time === blow.strikeAt) {
    strike(game, player, rush.spot.target);
  }
}
