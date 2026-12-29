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
import { drawMarks } from './enemy-markers.js';
import { drawRoofRope } from './roof-rope.js';
import { drawSpriteEnemy } from './enemy-fighter.js';
import { enemySheetReady } from './enemy-sheets.js';
import { drawShadow } from './fighter-shadow.js';
import { drawHeroFighter } from './hero-fighter.js';
import { drawFooting } from './perch-footing.js';
import { drawKrutTurning } from './krut-stone.js';
import { drawWingLight, drawWingShadow } from './wing-light.js';
import { isBossWindingUp, isTelegraphing } from './windup.js';

const staysInSight = ({ resting, yielding, goingHome }) =>
  Boolean(resting || yielding || goingHome);

const blinksOff = (ticks) => (ticks >> 2) % 2;

// while invincible after a hit, but not where he fell off a ride (`fallen`), where he must be seen, nor
// in the blow out of a dash (`DA`), which would hide its wind-up in what the dash leaves him
const isBlinkingHero = (fighter) =>
  fighter.invincible > 0 &&
  isPlayer(fighter) &&
  !fighter.fallen &&
  fighter.state !== 'dash' &&
  fighter.move?.id !== 'DA' &&
  fighter.state !== 'ult';

const isBlinkingAway = (fighter) =>
  fighter.state === 'ko' &&
  !fighter.airborne &&
  !staysInSight(fighter) &&
  fighter.stateTime > 30 &&
  Boolean(blinksOff(fighter.stateTime));

// knocked-out raiders blink out; the hero blinks while invincible after a hit, and is not there at all
// while he has `vanished` in his ultimate
export function isBlinkedOut(fighter, tickCount) {
  if (fighter.vanished || isBlinkingAway(fighter)) {
    return true;
  }

  return isBlinkingHero(fighter) && blinksOff(tickCount);
}

// a raider crossing the roof on his rope is out of sight for a moment
function isUnseen(fighter) {
  const span = fighter.state === 'attack' && fighter.move?.unseen;

  return Boolean(span) && fighter.moveTime >= span[0] && fighter.moveTime < span[1];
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

function drawSkeletonFighter(painter, { fighter, shakeX, tickCount, floor, marks = true }) {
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

  if (fighter.side === 'enemy' && marks) {
    drawMarks(painter, fighter, tickCount);
  }
}

function drawUnderWings(painter, { fighter, fxSheets, floor, floorAt, ink }) {
  drawWingShadow(painter, fxSheets, { fighter, floor, floorAt });
  drawFooting(painter, fxSheets, { fighter });
  if (!ink) {
    drawWingLight(painter, fxSheets, { fighter, floor, floorAt });
  }
}

const castsShadow = ({ def, dropping }) => !dropping && !def?.wades && !def?.floats && !def?.hangs;

// a raider dropping from overhead has its shadow drawn on the spot it falls on (drop-shadow.js),
// and one coming down on a rope hangs from it
function drawUnder(painter, options) {
  const { fighter, fxSheets, aloft } = options;
  if (fighter.def?.flies && fxSheets) {
    drawUnderWings(painter, options);
    return;
  }

  if (fighter.def.roofRope) {
    drawRoofRope(painter, fighter);
  } else if (fighter.dropping && fighter.def.dropStrip) {
    drawDropRope(painter, fighter);
  }

  if (!aloft && castsShadow(fighter) && !isOutOfReach(fighter)) {
    drawShadow(painter, fighter, options);
  }
}

// the floor is the surface under the fighter, a deck or the `ground` itself, both worked out by the
// caller from the terrain; one who falls with none under him (`aloft`) throws no shadow
export function drawFighter(painter, options) {
  const { fighter, sheet, enemySheets: sheets, tickCount } = options;
  if (!fighter.joints || isUnseen(fighter) || isBlinkedOut(fighter, tickCount)) {
    return;
  }

  if (!options.shapeOnly) {
    drawUnder(painter, options);
  }

  const shakeX = hitShakeOffset(fighter);
  if (isPlayer(fighter) && sheet.ready) {
    drawHeroFighter(painter, { ...options, shakeX, rim: options.zoneTint?.rim });
  } else if (!isPlayer(fighter) && enemySheetReady(sheets, fighter.def.sprite)) {
    drawKrutTurning(painter, options, () =>
      drawSpriteEnemy(painter, { ...options, sheets, shakeX }),
    );
  } else {
    drawSkeletonFighter(painter, { ...options, shakeX });
  }
}
