import { BC_BOAT_COLORS as COLORS } from '../../../art/banteay-chhmar-boat-colors.js';
import { VIEW_WIDTH } from '../../../config.js';
import { BOAT_KINDS, LAKE } from '../../../data/boats.js';
import { drawOars } from './oars.js';
import { drawTurning } from './turning.js';
import { drawBowWave, drawBrokenMirror, drawFoamLine, drawWake } from './water.js';

// which way she is rowed: over to the gate, or backing water toward the quay behind her
const WAY = { coming: -1, crossing: 1, backing: -1 };
// where her gear hangs, from the deck's left end and the deck's row
const CANOPY = { x: 44, y: -54 };
const LAMP = { x: 184, y: -32, width: 11, height: 20, frames: 3 };
// the hull reaches this far past its deck each way, and this far under it
const REACH = { stern: 28, bow: 38, keel: 22 };

// the water slaps a pixel higher and lower along her, so she rides it while her deck stays still
const swellAt = (tick) => LAKE.swell + Math.round(Math.sin(tick / 34) * 0.8);

function drawLamp(painter, { boat, image, tick }) {
  const x = Math.round(boat.x) + LAMP.x;
  const y = boat.y + LAMP.y;

  const sway = Math.round(Math.sin(tick / 41));
  const frame = (tick >> 3) % LAMP.frames;
  const { width, height } = LAMP;
  painter.context.drawImage(image, frame * width, 0, width, height, x + sway, y, width, height);

  const breath = 0.04 * Math.sin(tick / 9);
  painter.context.globalCompositeOperation = 'lighter';
  painter.use(COLORS.lamp).alpha(0.16 + breath);

  painter
    .rect(x - 22, boat.y, 50, 1)
    .rect(x - 14, boat.y + 1, 36, 2)
    .rect(x - 8, boat.y - 1, 26, 1);

  painter
    .alpha(0.1 + breath)
    .rect(x - 1, y + 7, 13, 9)
    .rect(x + 1, y + 5, 9, 13);

  painter.context.globalCompositeOperation = 'source-over';
  painter.alpha(1);
}

function drawBody(painter, { boat, sheets, tick }) {
  const { deckLeft, topY } = BOAT_KINDS[boat.kind];
  const x = Math.round(boat.x) - deckLeft;
  const y = boat.y - topY;

  const { context } = painter;
  context.drawImage(sheets.images[boat.kind], x, y);
  painter.alpha(0.5 + 0.35 * Math.sin(tick / 37));
  context.drawImage(sheets.parts.glow, x, y);
  painter.alpha(1);

  context.drawImage(sheets.parts.canopy, Math.round(boat.x) + CANOPY.x, boat.y + CANOPY.y);
  drawLamp(painter, { boat, image: sheets.parts.lamp, tick });
}

function drawHullWater(painter, { boat, tick, way }) {
  const row = swellAt(tick);
  const [stern, bow] = [boat.x - REACH.stern, boat.x + boat.width + REACH.bow];
  painter
    .use(COLORS.wet)
    .alpha(0.45)
    .rect(boat.x - 8, row - 2, boat.width + 20, 2)
    .alpha(1);
  drawFoamLine(painter, { from: stern + 10, to: bow - 14, row, tick });
  drawBrokenMirror(painter, { from: stern + 6, to: bow - 10, row: boat.y + REACH.keel + 1, tick });
  if (way) {
    const [lead, trail] = way > 0 ? [bow - 12, stern + 8] : [stern + 8, bow - 12];
    drawBowWave(painter, { x: lead, row, way, tick });
    drawWake(painter, { x: trail, row: row + 1, way, tick });
  }
}

const isSeen = (boat, cameraX) =>
  boat.x + boat.width + 60 > cameraX && boat.x - 60 < cameraX + VIEW_WIDTH;

export function drawWarBoat(painter, { boat, sheets, tick, cameraX }) {
  if (boat.stage === 'turning') {
    drawTurning(painter, boat, () => drawBody(painter, { boat, sheets, tick }));
    return;
  }

  if (boat.absent || !isSeen(boat, cameraX)) {
    return;
  }

  const way = WAY[boat.stage] ?? 0;
  drawBody(painter, { boat, sheets, tick });
  drawHullWater(painter, { boat, tick, way });
  drawOars(painter, { boat, image: sheets.parts.oar, tick, way });
}
