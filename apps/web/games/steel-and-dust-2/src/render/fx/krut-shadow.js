import { FX_COLORS } from '../../art/fx-colors.js';
import { VIEW_HEIGHT } from '../../config.js';
import { FX_SPRITES, WORLD_SIZE } from '../../data/fx-sprites.js';
import { trait } from '../scene/ambient/motion.js';
import { floorLevels } from './floor-levels.js';
import { drawFxFrame } from './fx-sheets.js';

const SHADE = 0.6;
// what goes ahead of him to warn is darker than the shadow he only casts
const WARNS = 0.8;
// the middle of the floor's lit top, which is all of a floor that is seen from the side
const ON_FLOOR = 2;
const CLOSING = ['krutShadowLarge', 'krutShadowMiddle', 'krutShadowClose'];
// the shares of the stoop's shadow at which it draws in
const DRAWS_IN = [0.4, 0.78];

const GRAINS = 20;
// how far the air under him rolls a grain before it lies still, and in how many ticks
const [ROLLS, ROLL_TICKS] = [34, 26];
const FLOOR_ROWS = 7;

function drawWhole(painter, sheets, { name, x, y, frame = 0, down = ON_FLOOR }) {
  drawFxFrame(painter, sheets, {
    ...{ name, frame, scale: WORLD_SIZE },
    ...{ x: Math.round(x), y: Math.round(y) + down },
  });
}

// what lies on the floor: over a step it lies on both its levels, and past an edge there is no floor for it. `down`:
// how many rows under the floor's edge its picture has its anchor
export function drawOnLevels(painter, sheets, { floorAt, ...mark }) {
  const { context } = painter;
  const { anchorX, frameWidth } = FX_SPRITES[mark.name];
  const from = Math.round(mark.x) - anchorX;

  for (const level of floorLevels(floorAt, { from, to: from + frameWidth, near: mark.y })) {
    context.save();
    context.beginPath();
    context.rect(level.from, 0, level.to - level.from, VIEW_HEIGHT);
    context.clip();
    drawWhole(painter, sheets, { ...mark, y: level.y });
    context.restore();
  }
}

export function drawShade(painter, sheets, { floorAt, alpha = SHADE, ...shade }) {
  painter.alpha(alpha);
  if (floorAt) {
    drawOnLevels(painter, sheets, { ...shade, floorAt });
  } else {
    drawWhole(painter, sheets, shade);
  }

  painter.alpha(1);
}

function grainAt({ x, y, time }, share, i) {
  const pace = time * (0.5 + share) + trait(i, 1) * ROLL_TICKS;
  const way = (pace % ROLL_TICKS) / ROLL_TICKS;
  const out = 5 + trait(i, 2) * 16 + ROLLS * way;
  const hop = Math.round(Math.sin(way * Math.PI) * (1 + 5 * share));

  return {
    x: Math.round(x + (i % 2 ? out : -out)),
    y: y - 1 - hop + Math.floor(trait(i, 3) * FLOOR_ROWS),
    width: way < 0.6 && share > 0.5 ? 2 : 1,
  };
}

function drawGrains(painter, shadow, share) {
  const count = Math.round(GRAINS * (0.3 + 0.7 * share));
  for (let i = 0; i < count; i++) {
    const { x, y, width } = grainAt(shadow, share, i);
    painter.use(i % 4 < 2 ? FX_COLORS.dustHighlight : FX_COLORS.dustRimDim).rect(x, y, width, 1);
  }
}

function drawGathering(painter, shadow, { sheets, floorAt }) {
  const share = shadow.time / shadow.life;
  const name = CLOSING[DRAWS_IN.filter((at) => share >= at).length];

  const { x, y } = shadow;
  drawShade(painter, sheets, { name, x, y, floorAt, alpha: 0.5 + 0.42 * share });
  drawGrains(painter, shadow, share);
}

export function drawKrutShadow(painter, shadow, sheets, { floorAt } = {}) {
  if (shadow.gather) {
    drawGathering(painter, shadow, { sheets, floorAt });
  } else {
    const { x, y } = shadow;
    drawShade(painter, sheets, { name: 'krutShadowMiddle', x, y, floorAt, alpha: WARNS });
  }
}
