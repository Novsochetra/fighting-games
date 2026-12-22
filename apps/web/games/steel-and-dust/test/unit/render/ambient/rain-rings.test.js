import { afterEach, describe, expect, it, vi } from 'vitest';
import {
  drawRainRings,
  openWaterAt,
  rainedOn,
  ringParts,
  ringSpots,
} from '../../../../src/render/scene/ambient/rain-rings.js';
import { drawRainSplashes } from '../../../../src/render/scene/ambient/rain-splashes.js';
import { floodLevelAt } from '../../../../src/sim/stage/flood-level.js';
import { pictureRecorder } from '../../../support/picture-recorder.js';

vi.mock('../../../../src/sim/stage/flood-level.js', () => ({ floodLevelAt: vi.fn(() => null) }));

const effect = { from: 0, to: 2000, count: 12 };
const colors = { rain: '#dfe9ee' };
const gameAt = (level) => ({
  camera: { x: 100 },
  stage: {},
  terrain: {
    heights: null,
    platforms: [{ x: 100, y: 150, width: 100 }],
    water: [{ from: 0, to: 5000, level, pool: true }],
  },
});

describe('rain on open water', () => {
  it('rings the same spots of the road while the camera moves', () => {
    const near = ringSpots({ effect, tick: 50, cameraX: 100 });
    const moved = ringSpots({ effect, tick: 50, cameraX: 130 });
    const shared = near.filter(({ x }) => x >= 130);

    expect(shared.length).toBeGreaterThan(5);
    expect(moved).toEqual(expect.arrayContaining(shared));
  });

  it('keeps to its stretch', () => {
    const spots = ringSpots({ effect: { ...effect, from: 200, to: 300 }, tick: 9, cameraX: 100 });

    expect(spots.every(({ x }) => x >= 200 && x < 300)).toBe(true);
  });

  it('falls on the water only where neither ground nor deck stands over it', () => {
    expect(openWaterAt(gameAt(170), 300)).toBe(170);
    expect(openWaterAt(gameAt(170), 150)).toBeNull();
    expect(openWaterAt(gameAt(190), 300)).toBeNull();
  });

  it('draws rings on the surface, and down over the water before the viewer (`ringDepth`)', () => {
    const rowsOf = (ringDepth) => {
      const { painter, rects } = pictureRecorder();
      const air = { effect: { ...effect, ringDepth }, tick: 200, cameraX: 100, colors };
      drawRainRings(painter, { ...air, game: gameAt(170) });

      return rects.map(({ y }) => y);
    };

    expect(Math.max(...rowsOf(0))).toBe(171);
    expect(Math.max(...rowsOf(30))).toBeGreaterThan(180);
    expect(Math.max(...rowsOf(30))).toBeLessThanOrEqual(201);
  });

  it('widens a ring as it ages, its far side seen only on the water before the viewer', () => {
    const [young, old] = [0.1, 0.9].map((grow) => ringParts(50, 180, { grow, reach: 6 }));

    expect(old[0].x).toBeLessThan(young[0].x);
    expect(young).toHaveLength(3);
    expect(ringParts(50, 180, { grow: 0.5, reach: 6, far: true })).toHaveLength(4);
  });

  it('takes the place of the crowns on the ground under it', () => {
    const crownsOn = (game) => {
      const { painter, rects } = pictureRecorder();
      const air = { effect: { ...effect, from: 220 }, tick: 200, cameraX: 100, colors };
      drawRainSplashes(painter, { ...air, game });

      return rects.filter(({ y }) => y > 178 && y <= 184);
    };

    expect(crownsOn(gameAt(190)).length).toBeGreaterThan(0);
    expect(crownsOn(gameAt(170))).toEqual([]);
  });
});

describe('rain on a flood', () => {
  afterEach(() => {
    floodLevelAt.mockImplementation(() => null);
  });

  const dry = { ...gameAt(0), terrain: { heights: null, platforms: [], water: [] } };
  const ringsAt = (rise) => {
    floodLevelAt.mockImplementation(() => rise);
    const { painter, rects } = pictureRecorder();
    drawRainRings(painter, { effect, tick: 200, cameraX: 100, colors, game: dry });

    return rects;
  };

  it('rings its whole sheet, which lies before the ground, down to the edge of the screen', () => {
    floodLevelAt.mockImplementation(() => -8);

    expect(rainedOn({}, dry, 300)).toEqual({ row: 192, rows: 21 });
    expect(rainedOn({ ringDepth: 6 }, dry, 300)).toEqual({ row: 192, rows: 6 });
    expect(ringsAt(-8).every(({ y }) => y >= 189 && y < 216)).toBe(true);
  });

  it('has more rings the more of it is seen', () => {
    expect(ringsAt(40).length).toBeGreaterThan(ringsAt(-12).length);
  });
});
