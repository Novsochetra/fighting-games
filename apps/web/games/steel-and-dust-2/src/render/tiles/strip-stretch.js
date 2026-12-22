import { stripLayer } from './auto-grid.js';
import { letGoCanvas, stretchCanvas } from './stretch-canvas.js';
import { stripGroundSteps } from './strip-ground.js';
import { TILE } from './tile-cells.js';

// the ground is laid on a sheet of its own, then put on the stretch over its back walls, so its
// shade falls on the ground alone
export function* stripStretchSteps(context, { stretch, terrain, masses, looks, height, tiles }) {
  const { materials } = stretch;
  const { hollows } = stretch.zone.tiles;
  const layer = stripLayer(terrain, {
    fromColumn: Math.floor(stretch.from / TILE),
    toColumn: Math.ceil(stretch.to / TILE),
    height,
    masses,
    materials,
    hollows,
    openTreads: stretch.shading.openTreads,
  });

  yield;

  const sheet = stretchCanvas(tiles, stretch, height);
  yield* stripGroundSteps(sheet.context, { layer, terrain, looks, masses });
  yield;

  context.drawImage(sheet.canvas, stretch.from, 0);
  letGoCanvas(sheet.canvas);
}
