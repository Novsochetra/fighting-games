import { CELL, GRID } from '../config.js';
import { seededRandom } from '../lib/random.js';
import { WRAP, gridReader } from './rows.js';

// What stands on the land but is no part of its height map (a tower, an iceberg) still throws a
// shadow and still has to be flown over, so its shape is stamped on a copy of the land.
function stampSolid(solid, { x, z, y, radius, tall }) {
  const reach = Math.ceil(radius / CELL);
  const middleX = Math.round(x / CELL);
  const middleY = Math.round(z / CELL);

  for (let row = -reach; row <= reach; row++) {
    for (let column = -reach; column <= reach; column++) {
      const gap = (Math.hypot(column, row) * CELL) / radius;
      const index = ((middleY + row) & WRAP) * GRID + ((middleX + column) & WRAP);
      if (gap <= 1) {
        solid[index] = Math.max(solid[index], y + tall * (1 - gap ** 2 * 0.7));
      }
    }
  }
}

const toProp = ({ model, x, y, z, turn = 0, size = 1 }) => ({ model, x, y, z, turn, size });

export function scatter({ recipe, ground, shoreline, surface }) {
  const groundAt = gridReader(ground);
  const shoreAt = gridReader(shoreline);
  const spotOf = (reader) => (x, y) => reader(Math.round(x / CELL), Math.round(y / CELL));
  const props = recipe.props({
    heightAt: spotOf(groundAt),
    shoreAt: spotOf(shoreAt),
    surfaceAt: spotOf(gridReader(surface)),
    random: seededRandom(recipe.seed),
  });

  const solid = surface.slice();
  for (const prop of props) {
    prop.solids?.forEach((part) => stampSolid(solid, part));
  }

  return { props: props.map(toProp), solid };
}
