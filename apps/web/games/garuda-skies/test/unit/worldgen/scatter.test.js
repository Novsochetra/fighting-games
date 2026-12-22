import { beforeAll, describe, expect, it } from 'vitest';
import { CELL, GRID, TILE } from '../../../src/config.js';
import { scatter } from '../../../src/worldgen/scatter.js';

const at = (x, y) => y * GRID + x;

const recipe = {
  seed: 5,

  props: ({ heightAt, shoreAt, surfaceAt, random }) => [
    {
      model: 'tower',
      x: 100 * CELL,
      y: heightAt(100 * CELL, 200 * CELL),
      z: 200 * CELL,
      solids: [{ x: 100 * CELL, z: 200 * CELL, y: 7, radius: 3 * CELL, tall: 100 }],
    },
    {
      model: 'berg',
      x: shoreAt(-CELL, 0),
      y: surfaceAt(TILE, TILE),
      z: random(),
      turn: 2,
      size: 3,
      solids: [{ x: 0, z: 0, y: 0, radius: 2 * CELL, tall: 50 }],
    },
  ],
};

describe('what stands on the land', () => {
  let surface;
  let first;
  let second;

  beforeAll(() => {
    const ground = new Float32Array(GRID * GRID);
    const shoreline = new Float32Array(GRID * GRID);
    surface = new Float32Array(GRID * GRID);
    ground[at(100, 200)] = 33;
    shoreline[at(GRID - 1, 0)] = -12;
    surface[at(0, 0)] = 4;
    surface[at(102, 200)] = 500;
    [first, second] = [1, 2].map(() => scatter({ recipe, ground, shoreline, surface }));
  });

  it('asks for the land in metres, round the edges of the tile', () => {
    const [tower, berg] = first.props;

    expect(tower).toEqual({
      model: 'tower',
      x: 100 * CELL,
      y: 33,
      z: 200 * CELL,
      turn: 0,
      size: 1,
    });
    expect(berg).toMatchObject({ x: -12, y: 4, turn: 2, size: 3 });
    expect(berg).not.toHaveProperty('solids');
  });

  it('stands the same things in the same places from the same seed', () => {
    expect(second.props).toEqual(first.props);
  });

  it('stamps solid shapes on a copy of the land, never lower than the land is', () => {
    const { solid } = first;

    expect(solid[at(100, 200)]).toBe(107);
    expect(solid[at(103, 200)]).toBeCloseTo(7 + 100 * 0.3, 4);
    expect(solid[at(102, 200)]).toBe(500);
    expect(solid[at(104, 200)]).toBe(0);
    expect(surface[at(100, 200)]).toBe(0);
  });

  it('carries a shape that hangs over the edge to the far side of the map', () => {
    const { solid } = first;

    expect(solid[at(GRID - 1, 0)]).toBeGreaterThan(0);
    expect(solid[at(0, GRID - 1)]).toBe(solid[at(1, 0)]);
  });
});
