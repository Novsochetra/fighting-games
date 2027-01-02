import { FX_COLORS } from '../../art/fx-colors.js';
import { ENEMY_SPRITES } from '../../data/enemies/enemy-sprites.js';
import { LEAP_SHEET } from '../../data/enemies/neak-pean-sheets.js';
import { enemyAnimation } from '../../sim/enemy-animation.js';
import { leapFrame } from '../../sim/stage/ride-leap.js';
import { drawApBehind, isGone } from './ap-light.js';
import { drawApOver } from './ap-over.js';
import { drawBoardCracks } from './board-cracks.js';
import { bodyLook, tellLook } from './body-look.js';
import { crushedLook } from './crushed-look.js';
import { drawDangerZone } from './danger-zone.js';
import { drawMarks, drawWindupWarning } from './enemy-markers.js';
import { drawRim, drawSunRim, rimOf } from './enemy-rims.js';
import { enemySheetReady } from './enemy-sheets.js';
import { drawEnemyFrame, spriteSize } from './enemy-sprites.js';
import { drawFalseNagaBody } from './false-naga-body.js';
import { drawGuardianBehind, drawGuardianOver } from './guardian-light.js';
import { drawGravityWarden } from './gravity-warden/draw-warden.js';
import { drawSiegeBrute } from './siege-brute/draw-brute.js';
import { drawPrismHunter } from './prism-hunter/draw-hunter.js';
import { drawSignalTyrant } from './signal-tyrant/draw-tyrant.js';
import { drawHair } from './hair-at-stone.js';
import { hitTint, washOf } from './hit-wash.js';
import { drawMirages } from './mirages.js';
import { drawPressureKing } from './pressure-king/draw-king.js';
import { drawStoneGlow } from '../wall/stone-glow.js';
import { isBossWindingUp, isTelegraphing } from './windup.js';

function drawAfterimages(painter, sheets, fighter) {
  for (const image of fighter.afterimages) {
    if (!image.sprite) {
      continue;
    }

    painter.alpha((0.45 * image.life) / 12);
    drawEnemyFrame(painter, sheets, {
      id: fighter.def.sprite,
      frame: image.sprite,
      x: image.x,
      y: image.y,
      facing: image.facing,
      tint: FX_COLORS[image.ghost] ?? FX_COLORS.enemyGhost,
      size: spriteSize(fighter),
    });
  }

  painter.alpha(1);
}

// the red wash over the sprite blinks in the last frames of a wind-up
function drawTelegraph(painter, sheets, { fighter, at }) {
  const { alpha, ...look } = tellLook(fighter);
  painter.alpha(alpha);
  drawEnemyFrame(painter, sheets, { ...at, ...look });
  painter.alpha(1);
}

function drawZoneTint(painter, sheets, { at, zoneTint }) {
  const { context } = painter;
  context.save();
  context.globalCompositeOperation = zoneTint.blend ?? 'multiply';
  painter.alpha(zoneTint.alpha);
  drawEnemyFrame(painter, sheets, { ...at, tint: zoneTint.color });
  context.restore();
}

function drawBody(painter, sheets, { fighter, at, tint }) {
  const wash = washOf(fighter.def, tint);
  if (!tint || wash === 1) {
    drawEnemyFrame(painter, sheets, { ...at, ...bodyLook(fighter, tint) });

    return;
  }

  drawEnemyFrame(painter, sheets, at);
  if (wash === 0) {
    return;
  }

  painter.alpha(wash);
  drawEnemyFrame(painter, sheets, { ...at, tint });
  painter.alpha(1);
}

function drawFigure(painter, options, at) {
  const { sheets, fighter, tickCount, zoneTint = null, rimLight } = options;
  const crushed = crushedLook(fighter, tickCount);
  const tint = crushed.tint ?? hitTint(fighter, tickCount);

  drawRim(painter, sheets, { at, rim: crushed.rim ?? rimOf(fighter, { zoneTint, tickCount }) });
  drawSunRim(painter, sheets, { at, rimLight });
  drawHair(painter, options, () => drawBody(painter, sheets, { fighter, at, tint }));
  drawBoardCracks(painter, sheets, { hits: fighter.boardHits, at });
  if (zoneTint) {
    drawZoneTint(painter, sheets, { at, zoneTint });
  }
}

const isPainted = ([strip]) => strip in ENEMY_SPRITES[LEAP_SHEET].strips;

// a raider with no leap painted for him stands as he does on the road
export function lookOf(sheets, fighter) {
  const leap = leapFrame(fighter);
  if (leap && isPainted(leap) && enemySheetReady(sheets, LEAP_SHEET)) {
    return { id: LEAP_SHEET, frame: leap };
  }

  const id = fighter.def.sprite;

  return { id, frame: enemyAnimation(fighter, ENEMY_SPRITES[id]) };
}

function drawTells(painter, { sheets, fighter, tickCount, marks = true }, at) {
  if (isTelegraphing(fighter, tickCount) && !fighter.def.wades) {
    drawTelegraph(painter, sheets, { fighter, at });
  }

  if (marks) {
    drawMarks(painter, fighter, tickCount);
  }
}

// the bosses with a drawing of their own, from their lights to their shadow
const WHOLE_DRAWERS = {
  warden: drawGravityWarden,
  tyrant: drawSignalTyrant,
  pressureKing: drawPressureKing,
  siegeBrute: drawSiegeBrute,
  prismHunter: drawPrismHunter,
};

export function drawSpriteEnemy(painter, options) {
  const { sheets, fighter, shakeX, tickCount, floor, zoneTint = null } = options;
  if (isBossWindingUp(fighter) && !fighter.def.wades && !fighter.def.ownTells) {
    drawDangerZone(painter, fighter, tickCount, floor);
  }

  drawAfterimages(painter, sheets, fighter);
  const at = {
    ...lookOf(sheets, fighter),
    x: fighter.x + shakeX,
    y: fighter.y,
    facing: fighter.def.facesLeft ? -fighter.facing : fighter.facing,
    size: spriteSize(fighter),
  };

  const drawWhole = WHOLE_DRAWERS[fighter.kind];
  if (drawWhole) {
    drawWhole(painter, options, { at, drawFigure });

    return;
  }

  if (fighter.def.inPools) {
    drawFalseNagaBody(painter, sheets, { fighter, at, zoneTint });
    drawWindupWarning(painter, fighter, tickCount);

    return;
  }

  if (options.ink) {
    drawEnemyFrame(painter, sheets, { ...at, tint: options.ink });

    return;
  }

  drawMirages(painter, sheets, { fighter, frame: at.frame, tickCount });
  drawGuardianBehind(painter, sheets, { fighter, at, floor, tickCount });
  drawApBehind(painter, options);
  if (isGone(fighter)) {
    painter.alpha(1);
    return;
  }

  drawFigure(painter, options, at);
  drawGuardianOver(painter, { fighter, tickCount });
  drawApOver(painter, { ...options, at });
  drawStoneGlow(painter, sheets, { fighter, at, tickCount });
  drawTells(painter, options, at);
}
