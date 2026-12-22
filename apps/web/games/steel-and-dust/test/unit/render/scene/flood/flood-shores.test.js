import { describe, expect, it } from 'vitest';
import { edgesOn, wallsOn } from '../../../../../src/render/scene/flood/flood-shores.js';
import { floodedTerrain, rowAt } from '../../../../support/flood-game.js';

// a dike at 32 from 200 to 500, a hollow under it open to the air from 16 down, a block standing in
// the open water after it and a ledge hung over it
const DIKE = {
  ground: [
    [0, -40],
    [200, -40],
    [200, 32],
    [400, 32],
    [400, 48],
    [500, 48],
    [500, -40],
    [1100, -40],
  ],
  platforms: [{ at: 700, width: 32, top: 64, kind: 'tile', depth: 16 }],
};

const TILES = {
  hollows: [{ from: 240, to: 304, bottom: rowAt(16), floor: 240 }],
  blocks: [{ from: 600, to: 632, top: rowAt(20), bottom: rowAt(-20) }],
};

function shore(rise, changes = {}) {
  const terrain = floodedTerrain(rise, { spec: DIKE });
  const zone = { right: 1000, tiles: TILES };
  const run = { flood: terrain.floods[0], row: rowAt(rise), from: 0, to: 1000, fall: 0 };
  const [flowing, place] = [
    { ...run, ...changes },
    { terrain, zone },
  ];

  return { walls: wallsOn(flowing, place), edges: edgesOn(flowing, place) };
}

describe('what stands in a water', () => {
  it('is the ground between its hollows, by its height, and a block', () => {
    expect(shore(0).walls).toEqual([
      { from: 200, to: 240, top: rowAt(32) },
      { from: 304, to: 400, top: rowAt(32) },
      { from: 400, to: 500, top: rowAt(48) },
      { from: 600, to: 632, top: rowAt(20) },
    ]);
  });

  it('is the whole dike once the water has closed over the hollow, and the ledge at its height', () => {
    expect(shore(24).walls).toEqual([
      { from: 200, to: 400, top: rowAt(32) },
      { from: 400, to: 500, top: rowAt(48) },
    ]);
    expect(shore(56).walls).toEqual([{ from: 700, to: 732, top: rowAt(64) }]);
  });

  it('meets the open water at its edges, but not where only its height changes', () => {
    expect(shore(0).edges).toEqual([
      { x: 200, side: -1 },
      { x: 240, side: 1 },
      { x: 304, side: -1 },
      { x: 500, side: 1 },
      { x: 600, side: -1 },
      { x: 632, side: 1 },
    ]);
  });

  it('is looked for by itself on a step of a join', () => {
    const step = { from: 420, to: 426, row: rowAt(10), fall: 6 };
    expect(shore(0, step)).toEqual({ walls: [{ from: 420, to: 426, top: rowAt(48) }], edges: [] });
    expect(shore(0, { ...step, from: 250, to: 256 }).walls).toEqual([]);
  });
});
