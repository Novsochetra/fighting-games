import { describe, expect, it, vi } from 'vitest';
import {
  drawPartingPuffs,
  drawPartingWisps,
  partingFrame,
} from '../../../../src/render/scene/ambient/fog-tide-partings.js';

const recorder = () => {
  const rects = [];
  const painter = {
    rects,
    use: () => painter,
    alpha: () => painter,
    rect: (...args) => rects.push(args) && painter,
  };

  return painter;
};

describe('the fog parting round a raider', () => {
  it('plays four frames over sixteen ticks from when he reaches the front, then is gone', () => {
    const started = new Map();
    const raider = {};
    const frames = Array.from({ length: 20 }, (_, i) =>
      partingFrame(started, raider, { x: 200, front: 205, tick: 100 + i }),
    );

    expect(frames.slice(0, 16)).toEqual([0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3]);
    expect(frames.slice(16)).toEqual([null, null, null, null]);
  });

  it('shows nothing away from the front, and plays again when he comes back to it', () => {
    const started = new Map();
    const raider = {};
    partingFrame(started, raider, { x: 200, front: 205, tick: 0 });

    expect(partingFrame(started, raider, { x: 120, front: 205, tick: 40 })).toBeNull();
    expect(partingFrame(started, raider, { x: 200, front: 205, tick: 60 })).toBe(0);
  });

  it('draws the wisps round each standing raider in reach, centred on his feet', () => {
    const drawImage = vi.fn();
    const context = { save() {}, restore() {}, drawImage, globalAlpha: 1 };
    const image = { width: 80, height: 48 };
    const sprites = { 'tide-wisp-0': { ready: true, image } };
    const fighters = [
      { side: 'enemy', state: 'idle', x: 300, y: 196 },
      { side: 'enemy', state: 'ko', x: 300, y: 196 },
      { side: 'player', state: 'idle', x: 300, y: 196 },
    ];
    const game = { fighters, camera: { x: 100 } };
    drawPartingWisps({ context }, { sprites, front: 205, game, tick: 7, alpha: 1 });

    expect(drawImage).toHaveBeenCalledTimes(1);
    expect(drawImage.mock.calls[0].slice(5, 7)).toEqual([160, 152]);
  });

  it('parts the drawn fog round a standing raider at the front, not a fallen one or a hero', () => {
    const partedFor = (fighter) => {
      const painter = recorder();
      const game = { fighters: [fighter], camera: { x: 0 } };
      drawPartingPuffs(painter, { front: 200, game, body: 'b' });

      return painter.rects.length;
    };
    const raider = { side: 'enemy', state: 'idle', x: 205, y: 196 };

    expect(partedFor(raider)).toBeGreaterThan(0);
    expect(partedFor({ ...raider, state: 'ko' })).toBe(0);
    expect(partedFor({ ...raider, side: 'player' })).toBe(0);
    expect(partedFor({ ...raider, x: 260 })).toBe(0);
  });
});
