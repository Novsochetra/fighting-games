import { STUFF } from '../materials.js';
import { createMeshBuilder } from '../mesh-builder.js';
import { addAllStairs } from './temple-gallery.js';
import { addTerrace } from './temple-blocks.js';

function buildPyramid({ footHalf, topHalf, tall, steps, stairs }) {
  const mesh = createMeshBuilder();
  const rise = tall / steps;

  for (let i = 0; i < steps; i++) {
    const wide = footHalf + ((topHalf - footHalf) * i) / (steps - 1);
    const skin = i % 2 ? STUFF.stone : STUFF.rock;
    addTerrace(mesh, {
      halfX: wide,
      halfZ: wide,
      low: i ? rise * i : -4,
      high: rise * (i + 1),
      lean: rise * 0.14,
      skin,
    });
  }

  addAllStairs(mesh, {
    halfX: topHalf,
    halfZ: topHalf,
    half: stairs,
    low: 0,
    high: tall,
    foot: footHalf - topHalf + 8,
    head: 0,
    bands: steps * 3,
  });

  return mesh.finish();
}

export const PYRAMID = { footHalf: 58, topHalf: 29, tall: 34 };
export const HIGH_PYRAMID = { footHalf: 62, topHalf: 17, tall: 66 };

export const buildPyramidLow = () => buildPyramid({ ...PYRAMID, steps: 4, stairs: 6 });
export const buildPyramidHigh = () => buildPyramid({ ...HIGH_PYRAMID, steps: 7, stairs: 6 });
