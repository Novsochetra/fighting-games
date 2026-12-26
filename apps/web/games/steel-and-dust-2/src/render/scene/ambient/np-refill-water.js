import { CLEAR_WATER_COLORS } from '../../../art/clear-water-colors.js';
import { groundAt } from '../../../data/missions/terrain.js';
import { clamp } from '../../../lib/math.js';

// a wall's edge comes on this grid at the finest
const CELL = 8;
// what a filling pool stirs up settles, and its water clears, over this part of its way up; how thick
// the silt lies from the line down to the bed
const SETTLES = { from: 0.25, to: 0.95 };
const SILT = { alpha: 0.86, bands: [0.6, 0.82, 1] };
// the jade the water has taken on in the end, more of it the deeper, in steps of a few rows: what lies
// in it keeps more than half of its own colour, as in the garden's other pools
const JADE = { line: 0.1, bed: 0.32, rows: 2 };

// how far a basin has come back from its bed to the level it goes to, 0 to 1; null while it is dry
export function filledShare({ bed, level, target }) {
  return level >= bed ? null : clamp((bed - level) / Math.max(1, bed - target), 0, 1);
}

export function openSpans(terrain, { from, to }, row) {
  const spans = [];
  for (let x = from; x < to; x += CELL) {
    const last = spans[spans.length - 1];
    if (groundAt(terrain, x) > row + 1) {
      if (last?.to === x) {
        last.to = x + CELL;
      } else {
        spans.push({ from: x, to: x + CELL });
      }
    }
  }

  return spans;
}

export function floorsUnder(terrain, spans) {
  const floors = [];
  for (const { from, to } of spans) {
    for (let x = from; x < to; x += CELL) {
      const foot = Math.round(groundAt(terrain, x));
      const last = floors[floors.length - 1];
      if (last?.to === x && last.foot === foot) {
        last.to = x + CELL;
      } else {
        floors.push({ from: x, to: x + CELL, foot });
      }
    }
  }

  return floors;
}

export const settledShare = (share) =>
  clamp((share - SETTLES.from) / (SETTLES.to - SETTLES.from), 0, 1);

const fill = (context, { from, to }, top, foot) =>
  foot > top && context.fillRect(from, top, to - from, foot - top);

function drawSilt(context, { floors, row, bed }, thick) {
  const deep = (bed - row) / SILT.bands.length;
  context.fillStyle = CLEAR_WATER_COLORS.silt;
  SILT.bands.forEach((band, i) => {
    const [top, end] = [i, i + 1].map((one) => Math.round(row + deep * one));
    context.globalAlpha = SILT.alpha * band * thick;
    floors.forEach((floor) => fill(context, floor, top, Math.min(end, floor.foot)));
  });
}

function drawJade(context, { floors, row, bed }, clear) {
  context.fillStyle = CLEAR_WATER_COLORS.jade;
  for (let top = row; top < bed; top += JADE.rows) {
    const deep = (top - row) / (bed - row);
    context.globalAlpha = clear * (JADE.line + (JADE.bed - JADE.line) * deep);
    floors.forEach((floor) => fill(context, floor, top, Math.min(top + JADE.rows, floor.foot)));
  }
}

export function drawBody(context, water) {
  const settled = settledShare(water.share);
  context.save();
  if (settled < 1) {
    drawSilt(context, water, 1 - settled);
  }

  if (settled > 0) {
    drawJade(context, water, settled);
  }

  context.restore();
}
