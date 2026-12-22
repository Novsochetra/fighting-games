import { GROUND_Y, VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { stripLayer } from '../tiles/auto-grid.js';
import { layWorldTile } from '../tiles/strip-cells.js';
import { layStripMass } from '../tiles/strip-ground.js';
import { stripLooks } from '../tiles/strip-looks.js';
import { TILE, tileHash } from '../tiles/tile-cells.js';

// a strip kit's ground goes on past the cut of its zone's picture on the same rows and columns, so
// nothing tells where the picture ends: under a zone three courses, a foot and its fringe, over
// one a ragged course
const COURSES = 3;
const SHEET_TOP = -TILE;
const SHEET_HEIGHT = VIEW_HEIGHT + TILE * (COURSES + 4) - SHEET_TOP;
const OPEN_ROAD = { heights: null, water: [{ from: -Infinity, to: Infinity }] };

const leftOf = (cameraX) => Math.floor(cameraX / TILE) * TILE;
const right = VIEW_WIDTH + TILE;

// the stone either side of a hole the heroes fell through, in the world's columns
function massesBeside(gap, cameraX) {
  const from = leftOf(cameraX);
  const mass = { top: GROUND_Y, bottom: VIEW_HEIGHT + COURSES * TILE };
  if (!gap) {
    return [{ ...mass, from: from - TILE, to: from + right + TILE }];
  }

  return [
    { ...mass, from: from - TILE, to: Math.floor((cameraX + gap.from) / TILE) * TILE },
    { ...mass, from: Math.ceil((cameraX + gap.to) / TILE) * TILE, to: from + right + TILE },
  ];
}

function layUnder(context, looks, { cameraX, gap }) {
  const fromColumn = leftOf(cameraX) / TILE;
  const layer = stripLayer(OPEN_ROAD, {
    fromColumn,
    toColumn: fromColumn + right / TILE,
    height: SHEET_HEIGHT + SHEET_TOP,
    masses: massesBeside(gap, cameraX),
  });
  layStripMass(context, { layer, looks });
}

function layOver(context, { fill }, cameraX) {
  const left = leftOf(cameraX);
  for (let x = left; x < left + right; x += TILE) {
    const ragged = tileHash(x, 0) % 3 === 0 ? TILE / 2 : 0;
    layWorldTile(context, fill, { x, y: ragged - TILE, width: TILE, height: TILE - ragged });
  }
}

function shadeAll(context, { depthMax = 0, color }, left) {
  context.globalCompositeOperation = 'source-atop';
  context.globalAlpha = depthMax;
  context.fillStyle = color;
  context.fillRect(left, SHEET_TOP, right, SHEET_HEIGHT);
}

function laySheet({ kit, shade, createCanvas }, { cameraX, below, gap }) {
  const canvas = createCanvas(right, SHEET_HEIGHT);
  const context = canvas.getContext('2d');
  const left = leftOf(cameraX);
  const looks = stripLooks([kit], shade);

  context.imageSmoothingEnabled = false;
  context.translate(-left, -SHEET_TOP);
  if (below) {
    layUnder(context, looks, { cameraX, gap });
  } else {
    layOver(context, looks[1], cameraX);
  }

  shadeAll(context, looks[1].shading, left);

  return canvas;
}

// a ride's camera and its hole stand still, so each side's seam is laid once and kept by its kit
const laid = new WeakMap();

function seamSheet(strip, { cameraX, below, gap }) {
  const sheets = laid.get(strip.kit) ?? new Map();
  laid.set(strip.kit, sheets);

  const key = [cameraX, gap?.from, gap?.to].join();
  if (sheets.get(below)?.key !== key) {
    sheets.set(below, { key, canvas: laySheet(strip, { cameraX, below, gap }) });
  }

  return sheets.get(below).canvas;
}

// `edge` is the row of the screen the zone's picture ends on, `below` whether the shaft is under it
export function drawStripSeam(painter, strip, { edge, below, gap, ...view }) {
  const rows = below ? SHEET_TOP + SHEET_HEIGHT - VIEW_HEIGHT : TILE;
  const y = below ? edge : edge - TILE;
  if (y >= VIEW_HEIGHT || y + rows <= 0) {
    return;
  }

  const cameraX = Math.round(view.cameraX);
  const sheet = seamSheet(strip, { cameraX, below, gap });
  const from = below ? VIEW_HEIGHT : SHEET_TOP;
  const x = leftOf(cameraX) - cameraX;
  painter.context.drawImage(sheet, 0, from - SHEET_TOP, right, rows, x, y, right, rows);
}
