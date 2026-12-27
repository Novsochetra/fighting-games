import { describe, expect, it } from 'vitest';
import { beamMoteAt, drawBeamMotes } from '../../../../src/render/scene/ambient/beam-motes.js';

const beam = { x: 140, width: 36, top: 10, bottom: 90, count: 12 };
const slope = -0.4;

function drawnOver(ticks) {
  const drawn = [];
  const painter = {
    use: () => painter,
    rect: (x, y, width, height) => drawn.push({ x, y, width, height }),
  };
  const effect = { beams: [beam], slope };
  for (let tick = 0; tick < ticks; tick += 23) {
    drawBeamMotes(painter, { effect, tick, cameraX: 0, colors: { beamMote: ['a', 'b'] } });
  }

  return drawn;
}

describe('dust in a beam that is a picture', () => {
  it('is seen in the leaning beam alone, a pixel each', () => {
    const drawn = drawnOver(3000);
    const outside = drawn.filter(({ x, y }) => {
      const across = x - (beam.x + y * slope);

      return across < 0 || across > beam.width || y < beam.top || y > beam.bottom;
    });

    expect(drawn.length).toBeGreaterThan(100);
    expect(outside).toEqual([]);
    expect(drawn.every(({ width, height }) => width === 1 && height === 1)).toBe(true);
  });

  it('goes out toward the side of the beam', () => {
    const all = Array.from({ length: 400 }, (_, i) =>
      beamMoteAt(beam, { i, tick: 0, cameraX: 0, slope }),
    );
    const byTheSide = all.filter(({ x, y }) => x - (beam.x + y * slope) < 1);

    expect(byTheSide.every(({ light }) => light < 0.22)).toBe(true);
  });
});
