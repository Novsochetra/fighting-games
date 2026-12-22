import { CELL, GRID } from '../config.js';
import { clamp } from '../lib/scalar.js';
import { rowReader } from './rows.js';

function facingSun(heightAt, x, y, sun) {
  const slopeX = (heightAt(x + 1, y) - heightAt(x - 1, y)) / (2 * CELL);
  const slopeY = (heightAt(x, y + 1) - heightAt(x, y - 1)) / (2 * CELL);
  const facing = sun.y - slopeX * sun.x - slopeY * sun.z;

  return facing / Math.sqrt(1 + slopeX * slopeX + slopeY * slopeY);
}

function slopeOf(groundAt, x, y) {
  const across = groundAt(x + 1, y) - groundAt(x - 1, y);
  const along = groundAt(x, y + 1) - groundAt(x, y - 1);

  return Math.sqrt(across * across + along * along) / (2 * CELL);
}

function writePixel(pixels, index, color, shade) {
  pixels[index * 4] = clamp(color[0] * shade, 0, 255);
  pixels[index * 4 + 1] = clamp(color[1] * shade, 0, 255);
  pixels[index * 4 + 2] = clamp(color[2] * shade, 0, 255);
}

// The rgb of water is what floats on it (a reef, an ice sheet); black is open water.
const OPEN_WATER = [0, 0, 0];

function paintWater({ recipe, pixels, sunlit }, index, spot) {
  writePixel(pixels, index, recipe.floating(spot) ?? OPEN_WATER, 1);
  pixels[index * 4 + 3] = sunlit[index];
}

function paintLand({ recipe, pixels, sunlit, open }, index, spot) {
  const terrace = spot.kind > 0 ? 0 : (Math.floor(spot.height / 13) & 1) * recipe.terraces;
  const shade = open[index] / 255 + 0.12 - terrace;
  const glow = clamp((spot.facing / recipe.sun.y) * 0.66 - terrace, 0, 1);

  writePixel(pixels, index, recipe.land(spot), shade);
  pixels[index * 4 + 3] = glow * sunlit[index];
}

export function paint(job) {
  const { recipe, surface, ground, shoreline, crown, kinds, from, upto, margin } = job;
  const surfaceAt = rowReader(surface, from, margin);
  const groundAt = rowReader(ground, from, margin);
  const pixels = new Uint8Array((upto - from) * GRID * 4);
  const sheet = { recipe, pixels, sunlit: job.sunlit, open: job.open };

  for (let y = from; y < upto; y++) {
    for (let x = 0; x < GRID; x++) {
      const index = (y - from) * GRID + x;
      const isWater = shoreline[index] <= 0;
      const spot = {
        mapX: x / GRID,
        mapY: y / GRID,
        height: groundAt(x, y),
        slope: isWater ? 0 : slopeOf(groundAt, x, y),
        facing: isWater ? 0 : facingSun(surfaceAt, x, y, recipe.sun),
        shore: shoreline[index],
        kind: kinds[index] >> 4,
        tone: kinds[index] & 15,
        crown: crown[index],
      };
      (isWater ? paintWater : paintLand)(sheet, index, spot);
    }
  }

  return { pixels };
}
