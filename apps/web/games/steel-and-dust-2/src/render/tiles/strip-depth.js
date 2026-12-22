import { depthAlpha, shadeColumn, smoothedSurface } from './auto-depth.js';
import { HALF } from './auto-grid.js';
import { TILE } from './tile-cells.js';
import { surfaceOf } from './tile-ground.js';

const REACH = 6;

// the surfaces round a column, straight from the road, so two stretches side by side shade alike
const surfacesRound = (heightAt, column) =>
  Array.from({ length: REACH * 2 + 1 }, (_, i) => heightAt(column - REACH + i));

const baseAt = (heightAt, column) => smoothedSurface(surfacesRound(heightAt, column), REACH);

function shadeGround(context, { terrain, column, depthMax, bottom }) {
  const heightAt = (at) => surfaceOf(terrain, at);
  const surface = heightAt(column);
  if (Number.isFinite(surface)) {
    const base = baseAt(heightAt, column);
    shadeColumn(context, { x: column * TILE, surface, base, bottom, depthMax });
  }
}

// a roof reaches past the top of the screen
const isRoof = ({ top }) => top <= 0;

function undersideOf(masses, column) {
  const x = column * TILE + TILE / 2;
  const over = masses.filter((mass) => isRoof(mass) && x >= mass.from && x < mass.to);

  return over.length ? Math.max(...over.map((mass) => mass.bottom)) : Infinity;
}

const BAND = 2;

// the rock of a roof darkens upward from its underside, as the ground does down from its top
function shadeRoof(context, { masses, column, depthMax }) {
  const heightAt = (at) => undersideOf(masses, at);
  if (!Number.isFinite(heightAt(column))) {
    return;
  }

  const base = baseAt(heightAt, column);
  for (let y = 0; y < base; y += BAND) {
    context.globalAlpha = depthAlpha(base - y, depthMax);
    context.fillRect(column * TILE, y, TILE, BAND);
  }
}

// the shade falls on the sheet's own paint alone (`source-atop`), so the air of a hollow, the wall
// behind it and the gaps of a fringe stay as they are
export function shadeStrip(context, { layer, terrain, looks, masses }) {
  const bottom = layer.rows * HALF;

  context.save();
  context.globalCompositeOperation = 'source-atop';
  for (let index = 1; index < layer.columns - 1; index++) {
    const { depthShade, depthMax = 1, color } = looks[layer.looks[index]].shading;
    const column = layer.first + index;
    if (depthShade && color) {
      context.fillStyle = color;
      shadeGround(context, { terrain, column, depthMax, bottom });
      shadeRoof(context, { masses, column, depthMax });
    }
  }

  context.restore();
}
