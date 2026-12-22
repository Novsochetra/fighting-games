import { describe, expect, it } from 'vitest';
import {
  drawRainSplashes,
  splashSpots,
} from '../../../../src/render/scene/ambient/rain-splashes.js';

const effect = { from: 100, to: 300, count: 14 };
const terrain = { heights: new Array(600).fill(184), platforms: [{ x: 150, y: 120, width: 40 }] };

function recordingPainter() {
  const rects = [];
  const painter = {
    use: () => painter,
    alpha: () => painter,
    rect: (...args) => rects.push(args) && painter,
  };

  return { painter, rects };
}

describe('rain splashing on the tops under its stretch', () => {
  it('keeps its splashes inside its stretch on screen, fewer where less of it shows', () => {
    const spots = splashSpots({ effect, tick: 40, cameraX: 150 });

    expect(spots.length).toBe(Math.round((14 * 150) / 384));
    expect(spots.every(({ x }) => x >= 0 && x < 150)).toBe(true);
  });

  it('moves each splash to a new spot when it has played its two frames', () => {
    const first = splashSpots({ effect, tick: 0, cameraX: 0 })[0];
    const later = splashSpots({ effect, tick: 6, cameraX: 0 })[0];

    expect(first.frame).toBe(0);
    expect(later.x).not.toBe(first.x);
  });

  it('draws its crowns on the top under each splash, and nothing on a ride', () => {
    const { painter, rects } = recordingPainter();
    const game = { terrain, camera: { x: 0 }, stage: {} };
    drawRainSplashes(painter, { effect, tick: 0, cameraX: 0, colors: { rain: 'r' }, game });
    const quiet = recordingPainter();
    const riding = { ...game, stage: { exit: { phase: 'ride' } } };
    drawRainSplashes(quiet.painter, {
      effect,
      tick: 0,
      cameraX: 0,
      colors: { rain: 'r' },
      game: riding,
    });

    expect(rects.length).toBeGreaterThan(0);
    expect(rects.every(([, y]) => y >= 117 && y <= 184)).toBe(true);
    expect(quiet.rects).toEqual([]);
  });
});
