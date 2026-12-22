import { describe, expect, it } from 'vitest';
import { lampBox, lampLightAt, litPixels } from '../../../../src/render/tiles/stone-glow.js';

const candles = { x: 200, y: 188, reach: 40, floor: 200 };
const niche = { x: 200, y: 160, reach: 40, floor: null };

describe("a lamp's light on the stone", () => {
  it('falls off in a few flat rings and ends at its reach', () => {
    const across = Array.from({ length: 48 }, (_, i) => lampLightAt(niche, 200 + i, 160));

    expect(new Set(across)).toEqual(new Set([1, 0.66, 0.38, 0.18, 0]));
    expect(across).toEqual([...across].sort((first, second) => second - first));
  });

  it('has no straight side: its rings are as uneven as the wall', () => {
    const reachAt = (y) => {
      let x = 200;
      while (lampLightAt(niche, x, y) > 0) {
        x += 1;
      }

      return x;
    };

    expect(new Set([140, 146, 152, 158, 164, 170, 176].map(reachAt)).size).toBeGreaterThan(3);
  });

  it('lies in a pool on its floor, wider than on the wall, and hardly lights the face under it', () => {
    expect(lampLightAt(candles, 243, 201)).toBeGreaterThan(0);
    expect(lampLightAt({ ...candles, floor: null }, 243, 201)).toBe(0);
    expect(lampLightAt(candles, 200, 212)).toBeLessThan(
      lampLightAt({ ...candles, floor: null }, 200, 212),
    );
  });

  // the quick look at a pixel's distance must never move a ring by a pixel
  it('ends each ring just where its unevenness puts it', () => {
    const ringAt = (across, down) => {
      const angle = Math.atan2(down, across);
      const uneven =
        1 + 0.07 * Math.sin(angle * 3 + niche.x) + 0.05 * Math.sin(angle * 7 + niche.x * 2.3);
      const far = Math.hypot(across, down / 0.86) / niche.reach / uneven;

      return [
        [0.36, 1],
        [0.6, 0.66],
        [0.81, 0.38],
        [1, 0.18],
      ].find(([edge]) => far <= edge)?.[1];
    };

    for (let down = -50; down <= 50; down++) {
      for (let across = -50; across <= 50; across++) {
        expect(lampLightAt(niche, niche.x + across, niche.y + down)).toBe(
          ringAt(across, down) ?? 0,
        );
      }
    }
  });

  it('is held whole by its box', () => {
    const box = lampBox(candles);
    for (let y = box.top - 6; y < box.bottom + 6; y++) {
      for (const x of [box.from - 1, box.to + 1]) {
        expect(lampLightAt(candles, x, y)).toBe(0);
      }
    }
  });

  it('warms and lightens the stone, an edge that faces it most, and lights no air', () => {
    // a dark joint, two pixels of a stone, and air; the lamp is off to their left
    const data = new Uint8ClampedArray(
      [
        [20, 30, 40, 255],
        [90, 90, 90, 255],
        [90, 90, 90, 255],
        [0, 0, 0, 0],
      ].flat(),
    );
    const spot = { lamp: niche, color: '#ff9c58', left: 206, top: 160 };
    const lit = litPixels({ data, width: 4, height: 1 }, spot);
    const [joint, edge, face, air] = [0, 4, 8, 12].map((at) => [...lit.slice(at, at + 4)]);

    expect(face[0]).toBeGreaterThan(face[2] + 40);
    expect(edge[0]).toBeGreaterThan(face[0]);
    expect(face[0]).toBeGreaterThan(joint[0]);
    expect(air).toEqual([0, 0, 0, 0]);
    expect(data[4]).toBe(90);
  });
});
