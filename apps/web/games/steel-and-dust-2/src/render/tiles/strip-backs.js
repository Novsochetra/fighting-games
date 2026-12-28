import { VIEW_HEIGHT } from '../../config.js';
import { EDGE, EMPTY_TILE, tileAt } from '../../../../../packages/map/src/tile-grid.js';
import { breakIntoRubble } from './auto-backs.js';
import { stripLayer } from './auto-grid.js';
import { lipOf } from './auto-pieces.js';
import { letGoCanvas, stretchCanvas } from './stretch-canvas.js';
import { TUCK, castShade, shadeWalls } from './strip-back-shade.js';
import { layWorldTile } from './strip-cells.js';
import { layCrest } from './strip-crest.js';
import { breakReturns } from './strip-returns.js';
import { cellAt, drawLips, drawRims, fillBoxOf } from './strip-rims.js';
import { laySnugTexture } from './strip-snug.js';
import { TILE } from './tile-cells.js';

// a wall that reaches the screen's foot goes on under it, to the floor its hollow closes on
const UNDER_SCREEN = 32;
const HEIGHT = VIEW_HEIGHT + UNDER_SCREEN;

// a strip kit's back wall is the zone's own material a little out of step with the ground in front
const STEP = { x: 40, y: 24 };

const isLaid = (layer, index, row) => (tileAt(layer, index, row) ?? EMPTY_TILE) !== EMPTY_TILE;

// the walls' own cells are the ones the ground leaves open; their edges are open only to the air,
// so a wall ends in the ground, or in a rim of its own
function wallCells(road, spec) {
  const backs = road.backs.map((back) => ({
    ...back,
    bottom: back.bottom >= VIEW_HEIGHT ? HEIGHT : back.bottom,
  }));
  const ground = stripLayer(road.terrain, spec);
  const layer = stripLayer(road.terrain, { ...spec, masses: [...backs, ...spec.masses] });
  const cells = [];
  for (let index = 1; index < layer.columns - 1; index++) {
    for (let row = 0; row < layer.rows; row++) {
      if (isLaid(layer, index, row) && !isLaid(ground, index, row)) {
        cells.push({ ...cellAt(layer, index, row), index, row, look: layer.looks[index] });
      }
    }
  }

  return { cells, ground };
}

function tucked(ground, { index, row }, box) {
  const by = (across, down) => (isLaid(ground, index + across, row + down) ? TUCK : 0);
  const [left, up] = [by(-1, 0), by(0, -1)];

  return {
    x: box.x - left,
    y: box.y - up,
    width: box.width + left + by(1, 0),
    height: box.height + up + by(0, 1),
  };
}

function layFill(context, fill, box) {
  context.save();
  context.translate(-STEP.x, -STEP.y);
  layWorldTile(context, fill, { ...box, x: box.x + STEP.x, y: box.y + STEP.y });
  context.restore();
}

function lipsOf(cells, looks) {
  return cells
    .filter(({ pieces }) => !pieces.lower && !(pieces.mask & EDGE.up))
    .map((cell) => ({ cell, look: looks[cell.look], piece: lipOf(cell.pieces.mask) }));
}

function layWalls(context, { road, looks, spec }) {
  const { cells, ground } = wallCells(road, spec);
  cells.forEach((cell) =>
    layFill(context, looks[cell.look].fill, tucked(ground, cell, fillBoxOf(cell))),
  );
  cells.forEach((cell) => drawRims(context, looks[cell.look], cell));
  drawLips(context, lipsOf(cells, looks));
}

// a wall's own painting (its `texture`) tiles sideways from its left end, its bottom row on the
// wall's bottom, and is shown as it was painted
function layTexture(context, texture, back, isSnug) {
  if (!texture?.ready) {
    return;
  }

  if (isSnug) {
    laySnugTexture(context, texture.image, back);

    return;
  }

  const { image } = texture;
  const height = Math.min(image.height, back.bottom - back.top);
  for (let x = back.from; x < back.to; x += image.width) {
    const width = Math.min(image.width, back.to - x);
    const from = image.height - height;
    context.drawImage(image, 0, from, width, height, x, back.bottom - height, width, height);
  }
}

// the back walls of a strip zone, on a sheet of their own, so their shade falls on them alone
export function* stripBackSteps(context, { stretch, terrain, tiles, looks, masses }) {
  const { backs, hollows } = stretch.zone.tiles;
  if (!backs.length) {
    return;
  }

  const spec = {
    fromColumn: Math.floor(stretch.from / TILE),
    toColumn: Math.ceil(stretch.to / TILE),
    height: HEIGHT,
    masses,
    materials: stretch.materials,
    hollows,
  };
  const road = { terrain, backs };
  const sheet = stretchCanvas(tiles, stretch, HEIGHT);

  layWalls(sheet.context, { road, looks, spec });
  yield;

  shadeWalls(sheet.context, looks, spec);
  const isSnug = looks.some((look) => look?.shading.snug);
  backs.forEach((back) => layTexture(sheet.context, tiles.backs[back.texture], back, isSnug));
  castShade(sheet.context, looks, spec);
  yield;

  backs.forEach((back) => layCrest(sheet.context, looks, { ...spec, back }));
  backs.forEach((back) => breakReturns(sheet.context, looks, { ...spec, back }));
  backs.forEach((back) => breakIntoRubble(sheet.context, back));
  yield;

  context.drawImage(sheet.canvas, stretch.from, 0);
  letGoCanvas(sheet.canvas);
}
