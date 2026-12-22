import { describe, expect, it } from 'vitest';
import { RECIPES } from '../../src/worldgen/recipes/index.js';

const SIDE = 12;
const BEACH = [-60, 3, 40, 400];

const rounded = (value) => Math.round(value * 100) / 100;

// Spots spread over the whole tile: the rough height the map is drawn with, the height it ends at,
// and what the coast and the seabed make of it at a few distances from the shore.
function heightsAt(recipe, column, row) {
  const mapX = (column + 0.37) / SIDE;
  const mapY = (row + 0.61) / SIDE;
  const rough = recipe.outline(mapX, mapY);
  const height = recipe.detail({ mapX, mapY, height: rough });
  const shored = BEACH.map((distance) =>
    recipe[distance > 0 ? 'coast' : 'seabed']({ distance, height, mapX, mapY }),
  );

  return [rough, height, ...shored].map(rounded);
}

const gridOf = (recipe) =>
  Array.from({ length: SIDE * SIDE }, (_, i) =>
    JSON.stringify(heightsAt(recipe, i % SIDE, Math.floor(i / SIDE))),
  );

// Pilots online make the land each on their own machine, so these numbers must not move by chance.
// Run `npm run test:regression -- -u` only when a world is reshaped on purpose.
describe.each(Object.entries(RECIPES))('the land of %s', (name, recipe) => {
  const grid = gridOf(recipe);

  it('stands as high as it was recorded', async () => {
    await expect(`[\n${grid.join(',\n')}\n]\n`).toMatchFileSnapshot(`./fixtures/land-${name}.json`);
  });

  it('has land and water, all of it under the sky the jets fly in', () => {
    const heights = grid.map((line) => JSON.parse(line)[1]);

    expect(heights.every(Number.isFinite)).toBe(true);
    expect(Math.max(...heights)).toBeLessThan(1400);
    expect(Math.min(...heights)).toBeLessThan(5);
    expect(Math.max(...heights)).toBeGreaterThan(50);
  });
});
