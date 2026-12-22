import { CELL, GRID } from '../config.js';
import { seededRandom } from '../lib/random.js';
import { WRAP, rowReader } from './rows.js';

const STEP = 4.76;
const TREE_CELLS = Math.round(GRID / STEP);
const TREE_STEP = GRID / TREE_CELLS;
const REACH = 6;

const CROWN_SHAPES = {
  cone: (reach) => 1 - reach * 0.85,
  dome: (reach) => 0.32 + 0.68 * Math.sqrt(Math.max(0, 1 - reach * reach)),
  flat: (reach) => (reach < 0.8 ? 1 : 0.55),
};

const slopeAt = (heightAt, x, y) =>
  Math.hypot(heightAt(x + 2, y) - heightAt(x - 2, y), heightAt(x, y + 2) - heightAt(x, y - 2)) /
  (4 * CELL);

function plantTree({ recipe, heightAt, shoreAt }, cellX, cellY) {
  const column = ((cellX % TREE_CELLS) + TREE_CELLS) % TREE_CELLS;
  const row = ((cellY % TREE_CELLS) + TREE_CELLS) % TREE_CELLS;
  const random = seededRandom(row * 4099 + column * 7 + 5);
  const x = (cellX + 0.5 + (random() - 0.5) * 0.95) * TREE_STEP;
  const y = (cellY + 0.5 + (random() - 0.5) * 0.95) * TREE_STEP;
  const nearX = Math.round(x);
  const nearY = Math.round(y);
  const tree = recipe.tree({
    mapX: x / GRID,
    mapY: y / GRID,
    height: heightAt(nearX, nearY),
    shore: shoreAt(nearX, nearY),
    slope: slopeAt(heightAt, nearX, nearY),
    random,
  });

  return tree && { x, y, tone: Math.floor(random() * 16), ...tree };
}

function growCrown(tree, { crown, kinds }, { from, upto }) {
  const { x, y, radius, tall, species, tone } = tree;
  const shape = CROWN_SHAPES[tree.shape];
  const last = Math.min(upto - 1, y + radius);

  for (let cellY = Math.max(from, Math.ceil(y - radius)); cellY <= last; cellY++) {
    for (let cellX = Math.ceil(x - radius); cellX <= x + radius; cellX++) {
      const reach = Math.hypot(cellX - x, cellY - y) / radius;
      const height = tall * shape(reach);
      const index = (cellY - from) * GRID + (cellX & WRAP);
      if (reach <= 1 && height > crown[index]) {
        crown[index] = height;
        kinds[index] = species * 16 + tone;
      }
    }
  }
}

export function forest({ recipe, ground, shoreline, from, upto, margin }) {
  const land = {
    recipe,
    heightAt: rowReader(ground, from, margin),
    shoreAt: rowReader(shoreline, from, margin),
  };
  const sheets = {
    crown: new Float32Array((upto - from) * GRID),
    kinds: new Uint8Array((upto - from) * GRID),
  };
  const firstRow = Math.floor((from - REACH) / TREE_STEP);
  const lastRow = Math.ceil((upto + REACH) / TREE_STEP);

  for (let cellY = firstRow; cellY <= lastRow; cellY++) {
    const middle = (cellY + 0.5) * TREE_STEP;
    const isSeen = middle >= from - margin + REACH && middle <= upto + margin - REACH - 1;

    for (let cellX = 0; isSeen && cellX < TREE_CELLS; cellX++) {
      const tree = plantTree(land, cellX, cellY);
      if (tree) {
        growCrown(tree, sheets, { from, upto });
      }
    }
  }

  return sheets;
}
