import { describe, expect, it } from 'vitest';
import {
  drawSeaTrails,
  trailAt,
  trailRuns,
} from '../../../../src/render/scene/ambient/sea-trails.js';

const FISH = { sprite: 'fish', from: 0, to: 300, speed: 2, y: 200, every: 600 };

describe('a trail of light under the sea', () => {
  it('crosses its stretch at its speed, then waits for its next time', () => {
    expect(trailAt(FISH, 0)).toEqual({ x: 0, flip: false, share: 0 });
    expect(trailAt(FISH, 75).x).toBe(150);
    expect(trailAt(FISH, 200)).toBeNull();
    expect(trailAt(FISH, 675).x).toBe(150);
  });

  it('swims left, mirrored, where its stretch runs right to left', () => {
    const back = trailAt({ ...FISH, from: 300, to: 0, start: 100 }, 150);

    expect(back).toMatchObject({ x: 200, flip: true });
  });

  it('rises out of the dark and sinks back into it', () => {
    const alphas = [];
    const context = {
      save: () => {},
      restore: () => {},
      translate: () => {},
      scale: () => {},
      drawImage: () => alphas.push(context.globalAlpha),
    };
    const sprites = { fish: { ready: true, image: { width: 30, height: 6 } } };

    for (const tick of [1, 75, 149]) {
      drawSeaTrails({ context }, { effect: { trails: [FISH] }, tick, cameraX: 0, sprites });
    }

    expect(alphas[0]).toBeLessThan(0.1);
    expect(alphas[1]).toBe(1);
    expect(alphas[2]).toBeLessThan(0.1);
  });
});

describe('a trail that warns of a wave', () => {
  const wake = { ...FISH, near: [500, 620] };
  // the zone's left wall at 1000
  const gameAt = (x) => ({ player: { x }, camera: { x: 1100 } });

  it('runs only while the lead hero is near it', () => {
    expect(trailRuns(wake, { game: gameAt(1550), cameraX: 100 })).toBe(true);
    expect(trailRuns(wake, { game: gameAt(1300), cameraX: 100 })).toBe(false);
    expect(trailRuns(FISH, { game: null, cameraX: 100 })).toBe(true);
  });
});
