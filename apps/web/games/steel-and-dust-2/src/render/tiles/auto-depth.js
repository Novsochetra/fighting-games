import { EMPTY_TILE } from '../../../../../packages/map/src/tile-grid.js';
import { TILE } from './tile-cells.js';
import { surfaceOf } from './tile-ground.js';

// the ground is lit a course and a half under its surface, then eases into its kit's shade (`color`,
// up to `depthMax`) over three courses, in bands too fine to read as steps
const RAMP_FROM = 24;
const RAMP_TO = 72;
const BAND = 2;
const HALF = TILE / 2;

// how deep a column's ground is is measured from its surface smoothed with its neighbours' (six
// either side, nearer ones counting more), so a stair or a pit never shades in rectangles or steps
const REACH = 6;

export function smoothedSurface(surfaces, index) {
  let [sum, weights] = [0, 0];
  for (let near = -REACH; near <= REACH; near++) {
    const surface = surfaces[index + near];
    if (Number.isFinite(surface)) {
      const weight = REACH + 1 - Math.abs(near);
      sum += surface * weight;
      weights += weight;
    }
  }

  return sum / weights;
}

export function depthAlpha(depth, depthMax = 1) {
  const eased = Math.min(1, Math.max(0, (depth - RAMP_FROM) / (RAMP_TO - RAMP_FROM)));

  return depthMax * eased;
}

export function shadeColumn(context, { x, surface, base, bottom, depthMax, width = TILE }) {
  for (let y = Math.max(surface, Math.ceil(base + RAMP_FROM)); y < bottom; y += BAND) {
    const alpha = depthAlpha(y - base, depthMax);
    context.globalAlpha = alpha;

    if (alpha >= depthMax) {
      context.fillRect(x, y, width, bottom - y);

      return;
    }

    context.fillRect(x, y, width, Math.min(BAND, bottom - y));
  }
}

// a column's ground ends in the air over a hollow, else at the grid's own foot
function footOf(layer, index, surface) {
  let row = Math.round(surface / HALF);
  while (row < layer.rows && layer.data[row * layer.columns + index] !== EMPTY_TILE) {
    row++;
  }

  return row * HALF;
}

export function drawDepthShade(context, { layer, terrain, shading }) {
  if (!shading?.depthShade || !shading.color) {
    return;
  }

  const surfaces = Array.from({ length: layer.columns }, (_, i) =>
    surfaceOf(terrain, layer.first + i),
  );

  context.fillStyle = shading.color;
  for (let index = 1; index < layer.columns - 1; index++) {
    const surface = surfaces[index];
    if (Number.isFinite(surface)) {
      const base = smoothedSurface(surfaces, index);
      const x = (layer.first + index) * TILE;
      const bottom = footOf(layer, index, surface);
      shadeColumn(context, { x, surface, base, bottom, depthMax: shading.depthMax ?? 1 });
    }
  }

  context.globalAlpha = 1;
}
