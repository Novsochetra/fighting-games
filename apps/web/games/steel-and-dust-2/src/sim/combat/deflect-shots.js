import { COLORS } from '../../art/colors.js';
import { isHeavyMove } from '../../data/moves/heavy-moves.js';
import { addFloatText, addRing } from '../fx/effects.js';
import { addSparks } from '../fx/particles.js';
import { isSun, strikeSun, sunBox } from '../hazards/gravity-warden-sun.js';
import { isFeather, sendBack } from '../hazards/krut-feather-back.js';
import { reverseDive } from '../hazards/shot-aim.js';
import { SHOT_RULES, isDeflectable } from '../hazards/shot-rules.js';
import { knifeBox, overlaps } from './boxes.js';
import { addUltMeter } from './ult-bar.js';

const DEFLECT_SPEED = 4.6;

function turnKnife(attacker, knife) {
  reverseDive(knife, DEFLECT_SPEED);
  Object.assign(knife, {
    side: 'player',
    direction: attacker.facing,
    speed: DEFLECT_SPEED,
    damage: 10,
  });
  knife.color = COLORS.gold;
  knife.time = 0;
  knife.hitTargets.clear();
}

const STOPS_AT_SUN = 9;

function deflectSun(game, attacker, ball) {
  attacker.hitstop = Math.max(attacker.hitstop, STOPS_AT_SUN);
  strikeSun(game, ball);
}

function deflect(game, attacker, knife) {
  if (isFeather(knife)) {
    sendBack(game, knife, attacker);
  } else {
    turnKnife(attacker, knife);
  }

  attacker.hitstop = Math.max(attacker.hitstop, 5);
  addSparks(game, { x: knife.x, y: knife.y, count: 10, color: COLORS.gold, speed: 2.8 });
  addRing(game, { x: knife.x, y: knife.y, color: COLORS.gold });
  game.io.sfx('armor');
  addFloatText(game, { x: knife.x, y: knife.y - 10, text: 'deflect!', color: COLORS.gold });
  // a knife turned with a light blow charges the bar, as the blow itself would
  if (!isHeavyMove(attacker.move)) {
    addUltMeter(game, 4);
  }
}

// a feather is struck anywhere along what it strikes with, a knife a little round it
function deflectBox(shot) {
  if (isSun(shot)) {
    return sunBox(shot);
  }

  return isFeather(shot) ? SHOT_RULES[shot.kind].area(shot) : knifeBox(shot);
}

export function deflectShots(game, attacker, area) {
  for (const shot of game.projectiles) {
    if (isDeflectable(shot) && overlaps(area, deflectBox(shot))) {
      (isSun(shot) ? deflectSun : deflect)(game, attacker, shot);
    }
  }
}
