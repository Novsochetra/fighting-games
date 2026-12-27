import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { layoutRoadProps } from '../../../src/data/missions/hazards-layout.js';
import { layoutTerrain } from '../../../src/data/missions/terrain.js';

const ZONE = { left: 300, right: 1068, waves: [{}] };

describe("a zone's fences, kegs and trees", () => {
  it('stand on the road, or raised that far over it when written as [place, height]', () => {
    const spec = { ground: [[0, 0]], fences: [100, [200, 12]] };
    const terrain = layoutTerrain([spec], [ZONE], 1400);

    expect(layoutRoadProps([spec], [ZONE], terrain).fences).toEqual([
      { x: 400, y: GROUND_Y },
      { x: 500, y: GROUND_Y - 12 },
    ]);
  });

  it('keep what else is written of them', () => {
    const spec = { ground: [[0, 0]], fences: [[100, 0, { ownFloor: true }]] };
    const terrain = layoutTerrain([spec], [ZONE], 1400);

    expect(layoutRoadProps([spec], [ZONE], terrain).fences).toEqual([
      { x: 400, y: GROUND_Y, ownFloor: true },
    ]);
  });
});

describe("a zone's fence with a look of its own", () => {
  it('carries the name of its look to the road', () => {
    const spec = { ground: [[0, 0]], fences: [[100, 0, 'gate'], 200] };
    const terrain = layoutTerrain([spec], [ZONE], 1400);

    expect(layoutRoadProps([spec], [ZONE], terrain).fences).toEqual([
      { x: 400, y: GROUND_Y, look: 'gate' },
      { x: 500, y: GROUND_Y },
    ]);
  });
});

describe("a zone's breakables", () => {
  it('stand raised over the road or the deck by a number, as the map tour sets them', () => {
    const spec = {
      ground: [[0, 0]],
      platforms: [{ at: 100, width: 64, rise: 48, kind: 'tile' }],
      breakables: [
        [120, 'jar', 10],
        [120, 'jar', 'top', 4],
      ],
    };
    const terrain = layoutTerrain([spec], [ZONE], 1400);

    const { breakables } = layoutRoadProps([spec], [ZONE], terrain);

    expect(breakables.map(({ y }) => y)).toEqual([GROUND_Y - 10, GROUND_Y - 48 - 4]);
  });

  it('keep the sheet of their own they name', () => {
    const spec = { ground: [[0, 0]], breakables: [[120, 'jar', 0, 0, 'bmFinds']] };
    const terrain = layoutTerrain([spec], [ZONE], 1400);

    const { breakables } = layoutRoadProps([spec], [ZONE], terrain);

    expect(breakables).toEqual([{ x: 420, y: GROUND_Y, kind: 'jar', sheet: 'bmFinds' }]);
  });

  it('stand on the road, or on the deck over their spot when they say so', () => {
    const spec = {
      ground: [[0, 0]],
      platforms: [{ at: 100, width: 64, rise: 48, kind: 'tile' }],
      breakables: [
        [120, 'jar', 'top'],
        [120, 'jar'],
        [300, 'jar', 'top'],
      ],
    };
    const terrain = layoutTerrain([spec], [ZONE], 1400);

    const { breakables } = layoutRoadProps([spec], [ZONE], terrain);

    expect(breakables).toEqual([
      { x: 420, y: GROUND_Y - 48, kind: 'jar' },
      { x: 420, y: GROUND_Y, kind: 'jar' },
      { x: 600, y: GROUND_Y, kind: 'jar' },
    ]);
  });
});

describe("a zone's planks that give way", () => {
  const spec = {
    ground: [
      [0, 0],
      [400, 0],
      [400, -16],
      [768, -16],
    ],
    fallingPlanks: [300, [500, 64], [600, 64, 32], [700, 64, 48, 'slab']],
  };
  const terrain = layoutTerrain([spec], [ZONE], 1400);

  it('lie flush with the bank beside them, or at a rise of their own, as wide as they are written', () => {
    expect(layoutRoadProps([spec], [ZONE], terrain).fallingPlanks).toEqual([
      { x: 600, y: GROUND_Y },
      { x: 800, y: GROUND_Y - 64, place: 0 },
      { x: 900, y: GROUND_Y - 64, width: 32, roof: true, place: 0 },
      { x: 1000, y: GROUND_Y - 64, width: 48, roof: true, look: 'slab', place: 0 },
    ]);
  });
});
