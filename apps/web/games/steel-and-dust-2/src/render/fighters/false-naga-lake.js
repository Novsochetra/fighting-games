import { RENDER_SCALE } from '../../config.js';
import { pavingOf } from '../../sim/bosses/false-naga-places.js';
import { missionOf } from '../../sim/stage/mission.js';
import { createPainter } from '../painter.js';

// the lake before the island as the screen shows it, from the zone's left wall and the paving's top:
// a little past both sides, for when the camera shakes, and down past its foot
const LAKE = { left: -24, top: 14, width: 432, height: 72 };
// from that wall to the paving's first column
const WALL = 8;

const sheets = new WeakMap();

// the stones before the lake, as one picture, clear where the water is seen
export const stonesOf = ({ view, game }) =>
  view.backdrops?.[missionOf(game).theme]?.tiles?.dress?.['is-joins'];

function sheetOf(painter) {
  if (!sheets.has(painter)) {
    const canvas = painter.stamps.createCanvas(
      LAKE.width * RENDER_SCALE,
      LAKE.height * RENDER_SCALE,
    );
    sheets.set(painter, { canvas, own: createPainter(canvas.getContext('2d')) });
  }

  return sheets.get(painter);
}

function laidClear({ canvas, own: { context } }, { left, top }) {
  context.setTransform(1, 0, 0, 1, 0, 0);
  context.imageSmoothingEnabled = false;
  context.clearRect(0, 0, canvas.width, canvas.height);
  context.setTransform(RENDER_SCALE, 0, 0, RENDER_SCALE, -left * RENDER_SCALE, -top * RENDER_SCALE);
}

// what is in the lake is drawn on a sheet of its own, and those stones are cut out of it: a rect for each
// arch and pool would cut it on ruler lines
export function drawInLake(painter, { game, stones }, draw) {
  if (!painter.stamps || !stones?.ready) {
    draw(painter);

    return;
  }

  const { left, row } = pavingOf(game);
  const wall = left - WALL;
  const at = { left: wall + LAKE.left, top: row + LAKE.top };
  const sheet = sheetOf(painter);
  laidClear(sheet, at);
  draw(sheet.own);

  const { context } = sheet.own;
  context.globalCompositeOperation = 'destination-out';
  context.drawImage(stones.image, wall, row);
  context.globalCompositeOperation = 'source-over';
  painter.context.drawImage(sheet.canvas, at.left, at.top, LAKE.width, LAKE.height);
}
