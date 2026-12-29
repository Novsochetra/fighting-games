import { COLORS } from '../../art/colors.js';
import { VIEW_WIDTH } from '../../config.js';
import { LAKE_PROP_SETS } from '../../data/lake-prop-sets.js';
import { TEMPLE_BOULDER } from '../../data/temple-boulders.js';
import { rollFrame } from '../../sim/hazards/boulder-roll.js';
import { missionOf } from '../../sim/stage/mission.js';
import { groundAt } from '../../sim/stage/terrain.js';
import { drawFxFrame } from '../fx/fx-sheets.js';
import { drawText } from '../text/draw-text.js';
import { drawLakeFrame } from './lake-sprites.js';

const { direction } = TEMPLE_BOULDER;
// the '!' stands on a flashing diamond just in from the edge the boulder comes from, about as high
// as its middle, an arrow beside it pointing out at the edge
const INSET = 20;
const RAISE = 30;
const HALF = 8;

function drawDiamond(painter, { x, y, half, color }) {
  painter.use(color);
  for (let row = -half; row <= half; row++) {
    const width = half - Math.abs(row);

    painter.rect(x - width, y + row, width * 2 + 1, 1);
  }
}

function drawArrow(painter, { x, y, color }) {
  painter.use(color);
  for (let i = 0; i < 4; i++) {
    painter.rect(x - direction * i, y - (3 - i), 1, (3 - i) * 2 + 1);
  }
}

function drawWarning(painter, { terrain, cameraX, tick }) {
  const x = direction < 0 ? cameraX + VIEW_WIDTH - INSET : cameraX + INSET;
  const y = groundAt(terrain, x) - RAISE;
  const color = (tick >> 2) & 1 ? COLORS.amber : COLORS.scarlet;

  drawDiamond(painter, { x, y, half: HALF + 1, color: COLORS.outline });
  drawDiamond(painter, { x, y, half: HALF, color });
  drawText(painter, '!', { x: x + 1, y: y - 5, color: COLORS.white, scale: 2, align: 'center' });
  drawArrow(painter, { x: x - direction * (HALF + 6), y, color });
}

// a road's own stone looks the same every quarter turn, and its four frames are the way to one, so
// it is never mirrored and the light on it stays where it is
const TURN_STEP = (Math.PI * TEMPLE_BOULDER.diameter) / 16;

function ownFrame(rolled) {
  const step = Math.floor(rolled / TURN_STEP) % 4;

  return direction < 0 ? (4 - step) % 4 : step;
}

function drawRolling(painter, { fxSheets, lakeSheets }, { boulder, own }) {
  const { x, y, rolled } = boulder;
  if (own) {
    drawLakeFrame(painter.context, lakeSheets, { name: own, frame: ownFrame(rolled), x, y });
    return;
  }

  // the sheet turns it rolling right, so it is drawn facing left to roll left
  const frame = rollFrame(rolled);
  drawFxFrame(painter, fxSheets, { name: 'templeBoulder', frame, x, y, facing: direction });
}

export function drawTempleBoulders(painter, view, { game, cameraX }) {
  if (!game.boulders.length) {
    return;
  }

  const own = LAKE_PROP_SETS[missionOf(game).lakeProps ?? 'lake'].boulder;
  for (const boulder of game.boulders) {
    if (boulder.state === 'loose') {
      drawWarning(painter, { terrain: game.terrain, cameraX, tick: game.tickCount });
    } else if (boulder.state === 'rolling') {
      drawRolling(painter, view, { boulder, own });
    }
  }
}
