import { describe, expect, it } from 'vitest';
import { drawCorners } from '../../../../src/render/tiles/strip-corners.js';
import { drawnBy, gridOf, stripLook } from '../../../support/strip-kit.js';
import { buildTerrain } from '../../../support/terrain-game.js';

const corner = { image: { recordingId: () => 'kit-corner' }, width: 192, height: 32 };
const flat = [[0, 0]];
const steps = (rise) => [
  [0, 0],
  [160, 0],
  [160, rise],
  [600, rise],
];

function drawn({ ground = flat, masses = [], look = { corner } }) {
  const layer = gridOf(buildTerrain({ ground }), { masses });
  const { draws } = drawnBy((context) =>
    drawCorners(context, { layer, looks: [null, stripLook('kit', look)] }),
  );

  return draws;
}

const stones = (spec) =>
  drawn(spec)
    .filter(([name]) => name === 'kit-corner')
    .map(([, ...draw]) => draw);

describe('the whole stones over a strip kit’s corners', () => {
  it('lie over the foot of a wall, two blocks wide and tall, the corner in their middle', () => {
    expect(stones({ ground: steps(48) })).toEqual([[0, 0, 32, 32, 144, 168]]);
  });

  it('leave a step its own top stone: they go up a wall to half a block under it', () => {
    expect(stones({ ground: steps(8) })).toEqual([[0, 16, 32, 16, 144, 184]]);
    expect(stones({ ground: steps(16) })).toEqual([[0, 8, 32, 24, 144, 176]]);
  });

  it('wipe nothing of a roof only a block thick, which is walked on', () => {
    const wall = { from: 64, to: 96, top: 40, bottom: 104 };
    const fillsUnder = (bottom) =>
      drawn({ masses: [wall, { from: 96, to: 192, top: 40, bottom }] }).filter(
        ([name]) => name === 'kit-fill',
      );

    expect(fillsUnder(72).length).toBeGreaterThan(0);
    expect(fillsUnder(56)).toEqual([]);
  });

  it('take the place of the ends of the two runs that meet there', () => {
    const fills = drawn({ ground: steps(48) }).filter(([name]) => name === 'kit-fill');

    expect(fills.length).toBeGreaterThan(0);
    expect(fills.every(([, , , , , x]) => x >= 152 && x < 176)).toBe(true);
  });

  it('leave the slabs of a floor lying on under them where the kit asks for it (`floorsRunOn`)', () => {
    const look = { corner, shading: { ...stripLook().shading, floorsRunOn: true } };
    const besideWall = drawn({ ground: steps(48), look }).filter(
      ([name, , , , , x]) => name === 'kit-fill' && x < 160,
    );

    expect(besideWall).toEqual([]);
    expect(stones({ ground: steps(48), look })).toEqual(stones({ ground: steps(48) }));
  });

  it('lie under both lower corners of a block that hangs free, and under a step in a roof', () => {
    const roof = { from: 64, to: 160, top: 40, bottom: 80 };
    const lower = { from: 160, to: 256, top: 40, bottom: 104 };

    expect(stones({ masses: [roof] })).toEqual([
      [128, 0, 32, 32, 64, 48],
      [160, 0, 32, 32, 128, 48],
    ]);
    expect(stones({ masses: [roof, lower] })).toContainEqual([64, 0, 32, 32, 144, 64]);
  });

  it('are not laid for a kit without them, nor where the ground is level', () => {
    expect(drawn({ ground: steps(48), look: {} })).toEqual([]);
    expect(stones({})).toEqual([]);
  });
});
