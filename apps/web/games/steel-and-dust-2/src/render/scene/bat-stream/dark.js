import { BAT_STREAM_COLORS } from '../../../art/bat-stream-colors.js';
import { VIEW_WIDTH } from '../../../config.js';
import { DARK_MARGIN, drawCell } from './stream-art.js';

const HOLE_FRAMES = 3;
const WIDE_ROUND = 34;
// the round lies on the floor and its fire: its middle is between the two
const HOLE_LIFT = 18;

// every fire flickers on its own beat
export const flicker = (fire, tick) =>
  [0, 1, 2, 1, 0, 2, 1, 1][Math.floor((tick + (fire.x % 97)) / 6) % 8] % HOLE_FRAMES;

export const roundRow = (fire) => (fire.round >= WIDE_ROUND ? 0 : 1);

// the dark lies thickest under the roof, among the bats, and thins toward the floor, where the fight is
const DEEP_ROWS = 84;
const BAND = 8;
const THINNEST = 0.4;

function fillDark(context, { width, height }) {
  context.fillStyle = BAT_STREAM_COLORS.dark;
  context.fillRect(0, 0, width, DEEP_ROWS);
  for (let y = DEEP_ROWS; y < height; y += BAND) {
    context.globalAlpha = 1 - ((1 - THINNEST) * (y - DEEP_ROWS)) / (height - DEEP_ROWS);
    context.fillRect(0, y, width, BAND);
  }

  context.globalAlpha = 1;
}

export const firesInView = (fires, cameraX, reach = 72) =>
  fires.filter((fire) => fire.x > cameraX - reach && fire.x < cameraX + VIEW_WIDTH + reach);

// the dark over the whole picture with a soft round hole at every fire
function cutDark(art, { fires, cameraX, tick }) {
  const { canvas, context } = art.dark;
  const { sheet, cell } = art.spec.hole;
  context.globalCompositeOperation = 'source-over';
  context.clearRect(0, 0, canvas.width, canvas.height);
  fillDark(context, canvas);
  context.globalCompositeOperation = 'destination-out';
  for (const fire of firesInView(fires, cameraX)) {
    drawCell(context, art.sheets[sheet], {
      cell: [cell, cell],
      column: flicker(fire, tick),
      row: roundRow(fire),
      x: Math.round(fire.x) - cameraX + DARK_MARGIN - cell / 2,
      y: Math.round(holeY(fire)) + DARK_MARGIN - cell / 2,
    });
  }
}

const holeY = (fire) =>
  fire.round === 0 ? fire.flameY : Math.min(fire.floor - HOLE_LIFT, fire.flameY + 12);

// cut once a frame and laid twice: thick behind the fighters, thin over them, so who fights in the
// dark is still seen
export function drawDark(context, art, { game, cameraX, share, x = 0, cut = true }) {
  if (cut) {
    cutDark(art, { fires: game.fires, cameraX, tick: game.tickCount });
  }

  context.save();
  context.globalAlpha = share;
  context.drawImage(art.dark.canvas, x - DARK_MARGIN, -DARK_MARGIN);
  context.restore();
}
