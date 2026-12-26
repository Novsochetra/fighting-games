import { describe, expect, it } from 'vitest';
import { cutTufts, drawStir, stirStep } from '../../../../src/render/scene/layer-stir.js';
import { loadZoneScenes } from '../../../../src/render/scene/zone-scenes.js';

const createCanvas = (width, height) => ({
  width,
  height,
  getContext: () => ({ fillRect: () => {}, drawImage: () => {} }),
});
const image = { width: 200, height: 60 };
const tufts = cutTufts({ createCanvas }, { image, stir: [[20, 10, 80, 30]] });

function laidAt(tick) {
  const laid = [];
  drawStir({ drawImage: (canvas, x, y) => laid.push([x, y]) }, { tufts }, { x: 5, y: 2, tick });

  return laid;
}

const TICKS = Array.from({ length: 3000 }, (_, tick) => tick);

describe("a crown's leaves stirring", () => {
  it('lays a tuft a pixel off its own place at the most, on whole pixels', () => {
    const places = TICKS.flatMap(laidAt);

    expect(places.length).toBeGreaterThan(0);
    for (const [x, y] of places) {
      expect([25, 26]).toContain(x);
      expect([12, 13]).toContain(y);
    }
  });

  it('is still for a good part of the time, and seldom all in one step', () => {
    const still = TICKS.filter((tick) => laidAt(tick).length === 0);
    const steps = TICKS.map((tick) => tufts.map(({ seed }) => stirStep(seed, tick)));
    const together = steps.filter(
      ([first, ...rest]) => first && rest.every((step) => step === first),
    );

    expect(still.length).toBeGreaterThan(TICKS.length * 0.08);
    expect(together.length).toBeLessThan(TICKS.length * 0.08);
  });

  it('does nothing on a layer that asks for none', () => {
    expect(() => drawStir({}, {}, { x: 0, y: 0, tick: 5 })).not.toThrow();
  });
});

// a picture already in hand calls back while its source is still being set
function createImageAtOnce() {
  return {
    set src(value) {
      Object.assign(this, { name: value, width: 200, height: 60 });
      this.onload();
    },
  };
}

describe('a stirring layer as its scene loads', () => {
  it('has its tufts cut when its picture loads before the layer has its own fields', () => {
    const layer = { name: 'crown', stir: [[20, 10, 80, 30]] };
    const spec = { folder: 'road', scenes: { yard: { layers: [layer] } } };
    const loaders = { createCanvas, createImage: createImageAtOnce, baseUrl: '' };

    const [loaded] = loadZoneScenes(loaders, spec).byName.yard.layers;

    expect(loaded.ready).toBe(true);
    expect(loaded.tufts).toHaveLength(tufts.length);
  });
});
