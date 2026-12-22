import { COLORS } from '../../art/colors.js';
import { FX_COLORS } from '../../art/fx-colors.js';
import { ENEMY_SPRITES } from '../../data/enemies/enemy-sprites.js';
import { enemyAnimation } from '../../sim/enemy-animation.js';
import { crushedLook } from './crushed-look.js';
import { drawDangerZone } from './danger-zone.js';
import { drawEnemyHealth, drawWindupWarning } from './enemy-markers.js';
import { drawEnemyFrame, spriteSize } from './enemy-sprites.js';
import { drawGuardianBehind, drawGuardianOver } from './guardian-light.js';
import { drawMirages } from './mirages.js';
import { isBossWindingUp, isTelegraphing } from './windup.js';

function hitTint(fighter) {
  if (fighter.flashTime > 0) {
    return COLORS.white;
  }

  if (fighter.frozen) {
    return FX_COLORS.iceBody;
  }

  return fighter.armorFlash > 0 ? COLORS.gold : null;
}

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

// a blow turns a whole raider white or gold; over a giant the white is only a flash of light, or it
// would blot him out for most of the fight
const GIANT_FLASH = 0.38;

function drawBody(painter, sheets, { fighter, at, tint }) {
  if (!tint || !fighter.def.wades) {
    drawEnemyFrame(painter, sheets, { ...at, tint });

    return;
  }

  drawEnemyFrame(painter, sheets, at);
  if (tint === COLORS.gold) {
    return;
  }

  painter.alpha(GIANT_FLASH);
  drawEnemyFrame(painter, sheets, { ...at, tint });
  painter.alpha(1);
}

export function drawSpriteEnemy(painter, options) {
  const { sheets, fighter, shakeX, tickCount, floor, zoneTint = null } = options;
  if (isBossWindingUp(fighter) && !fighter.def.wades) {
    drawDangerZone(painter, fighter, tickCount, floor);
  }

  drawAfterimages(painter, sheets, fighter);
  const id = fighter.def.sprite;
  const at = {
    id,
    frame: enemyAnimation(fighter, ENEMY_SPRITES[id]),
    x: fighter.x + shakeX,
    y: fighter.y,
    facing: fighter.facing,
    size: spriteSize(fighter),
  };
  drawMirages(painter, sheets, { fighter, frame: at.frame, tickCount });
  drawGuardianBehind(painter, sheets, { fighter, at, floor, tickCount });

  const crushed = crushedLook(fighter, tickCount);
  drawRim(painter, sheets, { at, rim: crushed.rim ?? rimOf(fighter, { zoneTint, tickCount }) });
  drawBody(painter, sheets, { fighter, at, tint: crushed.tint ?? hitTint(fighter) });
  if (zoneTint) {
    drawZoneTint(painter, sheets, { at, zoneTint });
  }

  drawGuardianOver(painter, { fighter, tickCount });
  if (isTelegraphing(fighter, tickCount) && !fighter.def.wades) {
    drawTelegraph(painter, sheets, at);
  }

  drawWindupWarning(painter, fighter, tickCount);
  drawEnemyHealth(painter, fighter);
}
