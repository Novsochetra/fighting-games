import {
  ARMOR_PALETTE,
  FLASH_PALETTE,
  ICE_PALETTE,
  TELEGRAPH_PALETTE,
} from '../../art/tinted-palettes.js';
import { isOutOfReach } from '../../sim/combat/boxes.js';
import { isPlayer } from '../../sim/fighters/loadout.js';
import { drawSkeletonAfterimages } from './afterimages.js';
import { drawBody } from './body.js';
import { drawDangerZone } from './danger-zone.js';
import { drawDropRope } from './drop-rope.js';
import { drawEnemyHealth, drawWindupWarning } from './enemy-markers.js';
import { drawSpriteEnemy } from './enemy-fighter.js';
import { enemySheetReady } from './enemy-sheets.js';
import { drawShadow } from './fighter-shadow.js';
import { drawHeroFighter } from './hero-fighter.js';
import { isBossWindingUp, isTelegraphing } from './windup.js';

// beaten, one who yields and lions that go home stay whole in sight
const staysInSight = ({ resting, yielding }) => Boolean(resting || yielding);

const isBlinkingAway = (fighter) =>
  fighter.state === 'ko' &&
  !fighter.airborne &&
  !staysInSight(fighter) &&
  fighter.stateTime > 30 &&
  Boolean((fighter.stateTime >> 2) % 2);

// knocked-out raiders blink out; the hero blinks while invincible after a hit, and is not there at all
// while he has `vanished` in his ultimate
export function isBlinkedOut(fighter, tickCount) {
  if (fighter.vanished || isBlinkingAway(fighter)) {
    return true;
  }

  const blinking = isPlayer(fighter) && fighter.state !== 'dash' && fighter.state !== 'ult';

  return fighter.invincible > 0 && blinking && (tickCount >> 2) % 2;
}

function hitShakeOffset(fighter) {
  if (fighter.hitShake > 0 && fighter.hitstop > 0) {
    return fighter.hitstop & 1 ? 1 : -1;
  }

  return 0;
}

function bodyPalette(fighter, tickCount) {
  if (fighter.flashTime > 0) {
    return FLASH_PALETTE;
  }

  if (fighter.armorFlash > 0) {
    return ARMOR_PALETTE;
  }

  if (fighter.frozen) {
    return ICE_PALETTE;
  }

  return isTelegraphing(fighter, tickCount) ? TELEGRAPH_PALETTE : fighter.palette;
}

function drawSkeletonFighter(painter, { fighter, shakeX, tickCount, floor }) {
  if (isBossWindingUp(fighter)) {
    drawDangerZone(painter, fighter, tickCount, floor);
  }

  drawSkeletonAfterimages(painter, fighter);
  const palette = bodyPalette(fighter, tickCount);
  if (shakeX) {
    painter.context.translate(shakeX, 0);
  }

  const { joints, pose } = fighter;
  drawBody(painter, {
    fighter,
    joints,
    pose,
    palette,
    ghost: false,
    headStyle: fighter.palette.headStyle,
  });
  if (shakeX) {
    painter.context.translate(-shakeX, 0);
  }

  if (fighter.side === 'enemy') {
    drawWindupWarning(painter, fighter, tickCount);
    drawEnemyHealth(painter, fighter);
  }
}

// a raider dropping from overhead has its shadow drawn on the spot it falls on (drop-shadow.js),
// and one coming down on a rope hangs from it
function drawUnder(painter, fighter, under) {
  if (fighter.dropping && fighter.def.dropStrip) {
    drawDropRope(painter, fighter);
  }

  const { def } = fighter;
  if (!isOutOfReach(fighter) && !fighter.dropping && !def?.wades && !def?.floats) {
    drawShadow(painter, fighter, under);
  }
}

// the floor is the surface under the fighter, a deck or the `ground` itself, both worked out by the
// caller from the terrain
export function drawFighter(painter, options) {
  const { fighter, sheet, fxSheets, enemySheets: sheets, tickCount, floor } = options;
  if (!fighter.joints || isBlinkedOut(fighter, tickCount)) {
    return;
  }

  drawUnder(painter, fighter, options);

  const shakeX = hitShakeOffset(fighter);
  if (isPlayer(fighter) && sheet.ready) {
    const rim = options.zoneTint?.rim;
    drawHeroFighter(painter, { sheet, fxSheets, fighter, shakeX, tickCount, rim });
  } else if (!isPlayer(fighter) && enemySheetReady(sheets, fighter.def.sprite)) {
    drawSpriteEnemy(painter, { ...options, sheets, shakeX });
  } else {
    drawSkeletonFighter(painter, { fighter, shakeX, tickCount, floor });
  }
}
