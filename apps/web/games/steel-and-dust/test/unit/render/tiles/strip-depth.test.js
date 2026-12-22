import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../../src/config.js';
import { shadeStrip } from '../../../../src/render/tiles/strip-depth.js';
import { gridOf, stripLook } from '../../../support/strip-kit.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';
import { buildTerrain } from '../../../support/terrain-game.js';

const terrain = buildTerrain({
  ground: [
    [0, 64],
    [600, 64],
  ],
});

function shadesOf({ masses = [], look = stripLook(), ...spec } = {}) {
  const { context, log } = createRecordingContext(null);
  let alpha = 1;
  shadeStrip(context, { layer: gridOf(terrain, spec), terrain, looks: [null, look], masses });

  return log.flatMap((call) => {
    alpha = call.startsWith('globalAlpha=') ? Number(call.slice(12)) : alpha;
    const box = call
      .match(/^fillRect\((.*)\)$/)?.[1]
      .split(',')
      .map(Number);

    return box ? [{ x: box[0], y: box[1], height: box[3], alpha }] : [];
  });
}

const alphaAt = (shades, x, y) =>
  shades.findLast((shade) => shade.x === x && y >= shade.y && y < shade.y + shade.height)?.alpha ??
  0;

describe('the depth shade of a strip kit', () => {
  it('eases in under the walk line down to the kit’s own deepest', () => {
    const shades = shadesOf();
    const top = GROUND_Y - 64;

    expect(alphaAt(shades, 96, top + 20)).toBe(0);
    expect(alphaAt(shades, 96, top + 48)).toBeGreaterThan(0.1);
    expect(alphaAt(shades, 96, top + 48)).toBeLessThan(0.2);
    expect(alphaAt(shades, 96, top + 80)).toBeCloseTo(0.3);
  });

  it('shades a stretch’s last columns as the stretch beside it does', () => {
    const near = shadesOf({ fromColumn: 2, toColumn: 10 });
    const far = shadesOf({ fromColumn: 9, toColumn: 20 });

    expect(alphaAt(near, 144, 180)).toBe(alphaAt(far, 144, 180));
  });

  it('darkens a roof upward from its underside, and leaves a shelf as it is', () => {
    const roof = { from: 0, to: 400, top: -16, bottom: 88 };
    const shades = shadesOf({ masses: [roof, { from: 64, to: 128, top: 90, bottom: 106 }] });

    expect(alphaAt(shades, 96, 2)).toBeCloseTo(0.3);
    expect(alphaAt(shades, 96, 50)).toBeLessThan(alphaAt(shades, 96, 30));
    expect(alphaAt(shades, 96, 80)).toBe(0);
    expect(alphaAt(shades, 96, 100)).toBe(0);
  });

  it('is not laid for a kit that asks for none', () => {
    expect(shadesOf({ look: stripLook('kit', { shading: { color: 'dark' } }) })).toEqual([]);
  });
});
