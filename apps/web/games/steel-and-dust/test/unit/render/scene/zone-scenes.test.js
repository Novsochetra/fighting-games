import { describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../../src/config.js';
import { layerTiles, sceneSpan } from '../../../../src/render/scene/zone-scenes.js';
import { lightStrength } from '../../../../src/render/scene/scene-lights.js';

const MISSION = {
  length: 3000,
  zones: [
    { left: 300, right: 1068 },
    { left: 1368, right: 2520 },
    { left: 2820, right: 3204 },
  ],
};
const layer = (width, parallax) => ({ image: { width }, parallax });

describe("a zone's own scene", () => {
  it('runs from halfway along the road before its zone to halfway along the road after it', () => {
    expect(sceneSpan(MISSION, 0)).toEqual({ from: -VIEW_WIDTH, to: 1218 });
    expect(sceneSpan(MISSION, 1)).toEqual({ from: 1218, to: 2670 });
    expect(sceneSpan(MISSION, 2)).toEqual({ from: 2670, to: 3000 + VIEW_WIDTH });
  });

  it('lays only whole copies of a layer, never past the end of its span', () => {
    const near = layer(200, 0.5);
    const span = { from: 1000, to: 2000 };
    const end = (cameraX) => (span.to - cameraX) * 0.5 + (VIEW_WIDTH / 2) * 0.5;

    for (const cameraX of [700, 1000, 1400, 1800]) {
      for (const x of layerTiles(near, span, cameraX)) {
        expect(x + 200).toBeLessThanOrEqual(Math.ceil(end(cameraX)));
      }
    }
  });

  it("meets the next zone's scene at the road between them when that road is mid-screen", () => {
    const near = layer(100, 0.45);
    const boundary = 1218;
    const cameraX = boundary - VIEW_WIDTH / 2;
    const [first] = layerTiles(near, { from: boundary, to: 2670 }, cameraX);

    expect(first).toBe(VIEW_WIDTH / 2);
  });

  it('skips the copies out of sight', () => {
    const tiles = layerTiles(layer(100, 1), { from: 0, to: 5000 }, 2000);

    expect(tiles.every((x) => x < VIEW_WIDTH && x + 100 > 0)).toBe(true);
    expect(tiles.length).toBeLessThanOrEqual(5);
  });
});

describe('a lamp glow', () => {
  it('breathes gently and never goes out', () => {
    const strengths = Array.from({ length: 200 }, (_, tick) => lightStrength(tick, 3));

    expect(Math.min(...strengths)).toBeGreaterThan(0.2);
    expect(Math.max(...strengths)).toBeLessThan(0.5);
    expect(new Set(strengths).size).toBeGreaterThan(10);
  });
});
