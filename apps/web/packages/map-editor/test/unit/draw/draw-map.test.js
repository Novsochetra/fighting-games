import { describe, expect, it, vi } from 'vitest';
import { drawMap } from '../../../src/draw/draw-map.js';
import { KIT, testMap } from '../../support/test-map.js';

const SIZE = { width: 640, height: 400, ratio: 1 };
const VIEW = { x: 100, y: 0, zoom: 1 };

function recordingContext() {
  const calls = [];
  const alphas = [];
  const record =
    (name) =>
    (...args) =>
      calls.push([name, ...args]);
  const context = new Proxy(
    {},
    {
      get: (_, name) => record(name),

      set: (_, name, value) => {
        if (name === 'globalAlpha') {
          alphas.push(value);
        }

        return true;
      },
    },
  );

  return { context, calls, alphas };
}

function draw(kit, shown) {
  const recorded = recordingContext();
  drawMap(recorded.context, { map: testMap(), kit, view: VIEW, palette: {}, size: SIZE, ...shown });

  return recorded;
}

describe('the map drawn with the game art under it', () => {
  it("has the kit draw the game's art under the map, for the span in view", () => {
    const art = { draw: vi.fn(), watch: vi.fn() };
    draw({ ...KIT, art }, { art: true, index: 3, selection: [] });

    expect(art.draw.mock.calls[0][1]).toEqual({
      map: testMap(),
      index: 3,
      span: { left: 100, right: 740 },
    });
  });

  it('leaves the art out when it is turned off, or the kit has none', () => {
    const art = { draw: vi.fn(), watch: vi.fn() };

    draw({ ...KIT, art }, { art: false, selection: [] });
    draw(KIT, { art: true, selection: [] });

    expect(art.draw).not.toHaveBeenCalled();
  });

  it('fills the objects faintly and lines the ground over the art, so it shows through', () => {
    const art = { draw: () => {}, watch: () => {} };
    const plain = draw({ ...KIT, art }, { art: false, selection: [] });
    const over = draw({ ...KIT, art }, { art: true, selection: [] });

    expect(Math.min(...over.alphas.filter(Boolean))).toBeLessThan(Math.min(...plain.alphas));
    expect(over.calls.filter(([name]) => name === 'fill')).toHaveLength(0);
    expect(plain.calls.filter(([name]) => name === 'fill').length).toBeGreaterThan(0);
  });
});
