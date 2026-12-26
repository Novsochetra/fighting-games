import { COLORS } from '../../art/colors.js';
import { FX_COLORS } from '../../art/fx-colors.js';
import { ENEMY_SPRITES } from '../../data/enemies/enemy-sprites.js';
import { LEAP_SHEET } from '../../data/enemies/neak-pean-sheets.js';
import { enemyAnimation } from '../../sim/enemy-animation.js';
import { leapFrame } from '../../sim/stage/ride-leap.js';
import { drawApBehind, isGone } from './ap-light.js';
import { drawApOver } from './ap-over.js';
import { drawBoardCracks } from './board-cracks.js';
import { crushedLook } from './crushed-look.js';
import { drawDangerZone } from './danger-zone.js';
import { drawEnemyHealth, drawWindupWarning } from './enemy-markers.js';
import { enemySheetReady } from './enemy-sheets.js';
import { drawEnemyFrame, spriteSize } from './enemy-sprites.js';
import { drawFalseNagaBody } from './false-naga-body.js';
import { drawGuardianBehind, drawGuardianOver } from './guardian-light.js';
import { drawHair } from './hair-at-stone.js';
import { hitTint, washOf } from './hit-wash.js';
import { drawMirages } from './mirages.js';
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
function drawTelegraph(painter, sheets, at) {
  painter.alpha(0.55);
  drawEnemyFrame(painter, sheets, { ...at, tint: FX_COLORS.telegraph });
  painter.alpha(1);
}

const RIM = [
  [-1, 0],
  [1, 0],
  [0, -1],
];

// a zone's tint may outline its raiders (`rim`, a colour): the sprite's shape in it a pixel out on
// each side and over the head, under the sprite, so its silhouette holds against the rock behind
function drawRim(painter, sheets, { at, rim }) {
  if (!rim) {
    return;
  }

  for (const [dx, dy] of RIM) {
    drawEnemyFrame(painter, sheets, { ...at, x: at.x + dx, y: at.y + dy, tint: rim });
  }
}

// red or gold washed over a giant's teal skin turns all of him a dead brown or olive, so his wind-up
// and a blow his armour takes show as an edge of that colour, his own left as they are
function rimOf(fighter, { zoneTint, tickCount }) {
  if (fighter.def.wades && isTelegraphing(fighter, tickCount)) {
    return FX_COLORS.telegraph;
  }

  const isArmoured = fighter.def.wades && hitTint(fighter) === COLORS.gold;

  return isArmoured ? COLORS.gold : (zoneTint?.rim ?? null);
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
    drawEnemyFrame(painter, sheets, { ...at, tint });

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
  const { sheets, fighter, tickCount, zoneTint = null } = options;
  const crushed = crushedLook(fighter, tickCount);
  const tint = crushed.tint ?? hitTint(fighter);

  drawRim(painter, sheets, { at, rim: crushed.rim ?? rimOf(fighter, { zoneTint, tickCount }) });
  drawHair(painter, options, () => drawBody(painter, sheets, { fighter, at, tint }));
  drawBoardCracks(painter, sheets, { hits: fighter.boardHits, at });
  if (zoneTint) {
    drawZoneTint(painter, sheets, { at, zoneTint });
  }
}

function lookOf(sheets, fighter) {
  const leap = leapFrame(fighter);
  if (leap && enemySheetReady(sheets, LEAP_SHEET)) {
    return { id: LEAP_SHEET, frame: leap };
  }

  const id = fighter.def.sprite;

  return { id, frame: enemyAnimation(fighter, ENEMY_SPRITES[id]) };
}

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
    facing: fighter.facing,
    size: spriteSize(fighter),
  };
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
  if (isTelegraphing(fighter, tickCount) && !fighter.def.wades) {
    drawTelegraph(painter, sheets, at);
  }

  drawWindupWarning(painter, fighter, tickCount);
  drawEnemyHealth(painter, fighter);
}
