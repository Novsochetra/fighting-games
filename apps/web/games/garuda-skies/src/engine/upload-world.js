import { GRAIN_SIZE, GRID, PUFF_GRID } from '../config.js';
import { MATCH_SIZE } from '../worldgen/palette-match.js';
import { PANORAMA_HEIGHT, PANORAMA_WIDTH } from '../worldgen/panorama.js';
import { createCube, createTexture } from './textures.js';

function uploadLand(gl, { land }) {
  const crisp = [gl.NEAREST_MIPMAP_NEAREST, gl.NEAREST];
  const soft = [gl.LINEAR_MIPMAP_LINEAR, gl.LINEAR];
  const peaks = { levels: land.peaks, width: GRID, filter: crisp };
  const heights = { levels: land.heights, width: GRID, filter: soft };
  const paint = { levels: [land.pixels], width: GRID, filter: soft };

  const textures = {
    uPeaks: createTexture(gl, { ...peaks, format: [gl.R32F, gl.RED, gl.FLOAT] }),
    uRelief: createTexture(gl, { ...heights, format: [gl.RG16F, gl.RG, gl.FLOAT] }),
    uPaint: createTexture(gl, { ...paint, format: [gl.RGBA8, gl.RGBA, gl.UNSIGNED_BYTE] }),
  };
  gl.generateMipmap(gl.TEXTURE_2D);

  return textures;
}

function uploadSky(gl, { clouds, panorama, grain }) {
  const crisp = [gl.NEAREST_MIPMAP_NEAREST, gl.NEAREST];
  const soft = [gl.LINEAR_MIPMAP_LINEAR, gl.LINEAR];
  const smooth = [gl.LINEAR, gl.LINEAR];
  const peaks = { levels: clouds.peaks, width: PUFF_GRID, filter: crisp };
  const puffs = { levels: clouds.surface, width: PUFF_GRID, filter: soft };
  const banks = {
    levels: [panorama.pixels],
    width: PANORAMA_WIDTH,
    height: PANORAMA_HEIGHT,
    filter: smooth,
    wrapY: gl.CLAMP_TO_EDGE,
  };
  const noise = { levels: [grain.pixels], width: GRAIN_SIZE, filter: smooth };

  return {
    uPuffPeaks: createTexture(gl, { ...peaks, format: [gl.R32F, gl.RED, gl.FLOAT] }),
    uPuffs: createTexture(gl, { ...puffs, format: [gl.RG16F, gl.RG, gl.FLOAT] }),
    uPanorama: createTexture(gl, { ...banks, format: [gl.RG8, gl.RG, gl.UNSIGNED_BYTE] }),
    uGrain: createTexture(gl, { ...noise, format: [gl.RGBA8, gl.RGBA, gl.UNSIGNED_BYTE] }),
  };
}

export function uploadWorld(gl, world, colors) {
  const palette = createTexture(gl, {
    levels: [new Uint8Array(colors.flatMap((color) => [...color, 255]))],
    width: colors.length,
    height: 1,
    format: [gl.RGBA8, gl.RGBA, gl.UNSIGNED_BYTE],
    filter: [gl.NEAREST, gl.NEAREST],
  });

  return {
    ...uploadLand(gl, world),
    ...uploadSky(gl, world),
    uPalette: palette,
    uMatch: createCube(gl, { cells: world.match.cells, size: MATCH_SIZE }),
  };
}
