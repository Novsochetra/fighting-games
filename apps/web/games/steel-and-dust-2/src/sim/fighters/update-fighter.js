import { thinkEnemy } from '../brains/enemy/think-enemy.js';
import { thinkPlayer } from '../brains/player/think-player.js';
import { updateFallen } from '../hazards/bed-fall.js';
import { refreshPose } from '../pose/refresh-pose.js';
import { updateScarf } from '../pose/scarf.js';
import { strikePoints } from '../pose/weapon-line.js';
import { missionOf } from '../stage/mission.js';
import { isPlayer } from './loadout.js';
import { addMotionEffects } from './motion-effects.js';
import { applyPhysics } from './physics.js';
import { keepStride } from '../wall/stride.js';
import { updateState } from './state-update.js';

const COUNTDOWNS = [
  'flashTime',
  'armorFlash',
  'blockFlash',
  'invincible',
  'hpBarTime',
  'shieldRest',
  'quickened',
];

function tickTimers(fighter) {
  fighter.hitShake = 0;
  fighter.animTime++;
  for (const key of COUNTDOWNS) {
    if (fighter[key] > 0) {
      fighter[key]--;
    }
  }
}

// a move drawn on a timeline of its own strip carries its own smear in the frames, and so does every
// swing of a boss, whose sheet draws its own arc where the drawn weapon really is
// a raider's blow leaves a trail; a throw that strikes nothing itself (a heaved rock) does not
function inSwing(fighter) {
  const move = fighter.move;

  return (
    fighter.state === 'attack' &&
    move &&
    move.hitbox !== null &&
    !move.frameAt &&
    !fighter.def?.boss &&
    fighter.moveTime >= move.startup - 1 &&
    fighter.moveTime <= move.startup + move.active + 1
  );
}

// on a road that asks (`crew.plainBlows`) the raiders' own drawings carry their blows
const leavesTrail = (game, fighter) => isPlayer(fighter) || !missionOf(game).crew?.plainBlows;

function updateTrail(game, fighter) {
  if (inSwing(fighter) && leavesTrail(game, fighter)) {
    const { tip, inner } = strikePoints(fighter);
    fighter.trail.push({ tipX: tip.x, tipY: tip.y, innerX: inner.x, innerY: inner.y });
    if (fighter.trail.length > 6) {
      fighter.trail.shift();
    }
  } else if (fighter.trail.length) {
    fighter.trail.shift();
  }
}

function easeHealthBar(fighter) {
  fighter.hpLag =
    fighter.hpLag > fighter.hp ? Math.max(fighter.hp, fighter.hpLag - 0.5) : fighter.hp;
}

function live(game, fighter) {
  if (isPlayer(fighter)) {
    thinkPlayer(game, fighter);
  } else {
    thinkEnemy(game, fighter);
  }

  updateState(game, fighter);
  if (fighter.def?.goesHome) {
    keepStride(fighter);
  }

  applyPhysics(game, fighter);
}

// a fighter in hitstop is frozen: logic and pose both pause
export function updateFighter(game, fighter) {
  if (fighter.hitstop > 0) {
    fighter.hitstop--;
    return;
  }

  tickTimers(fighter);
  if (fighter.fallen) {
    updateFallen(game, fighter);
  } else {
    live(game, fighter);
  }

  refreshPose(fighter);
  updateTrail(game, fighter);
  addMotionEffects(game, fighter);
  if (fighter.scarf) {
    updateScarf(fighter, game.tickCount);
  }

  easeHealthBar(fighter);
}
