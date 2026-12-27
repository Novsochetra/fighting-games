import { describe, expect, it } from 'vitest';
import {
  burstFrame,
  driftLefts,
  flightOf,
  layerPicture,
} from '../../../../src/render/ride/shaft-life.js';
import { layerTick } from '../../../../src/render/ride/shaft-windows.js';

const frame = (id) => ({ ready: true, image: { width: 8, id } });
const frames = [frame('sat'), frame('up'), frame('down')];
const bird = { picture: frames[0], frames, period: 4, flies: { at: 100, dx: -2, dy: -1 } };

describe('a bird sat on the shaft', () => {
  it('stays put till the ride brings its spot to its row, then flies off with the scroll', () => {
    expect(flightOf(bird, { top: 80, direction: 1 }).flying).toBe(false);
    expect(flightOf(bird, { top: 110, direction: 1 })).toEqual({ x: -20, y: -10, flying: true });
  });

  it('sits on its first frame and flaps on the others once it flies', () => {
    expect(layerPicture(bird, { tick: 0, flying: false }).image.id).toBe('sat');
    expect(layerPicture(bird, { tick: 0, flying: true }).image.id).toBe('up');
    expect(layerPicture(bird, { tick: 4, flying: true }).image.id).toBe('down');
  });
});

describe('a shaft layer that plays frames', () => {
  it('shows one every `period` ticks, and its own picture without any', () => {
    const rope = { picture: frames[0], frames, period: 9 };

    expect(layerPicture(rope, { tick: 9, flying: false }).image.id).toBe('up');
    expect(layerPicture({ picture: frames[2] }, { tick: 9 }).image.id).toBe('down');
    expect(flightOf(rope, { top: 500, direction: 1 }).flying).toBe(false);
  });
});

describe('a shaft layer shown for some of the ride', () => {
  it('plays from its own first tick, any other by the clock', () => {
    const layout = { tick: 1234, time: 18 };

    expect(layerTick({ ticks: [12, 40] }, layout)).toBe(6);
    expect(layerTick({}, layout)).toBe(1234);
  });
});

describe('what the heroes break through on their way', () => {
  const cloud = { frames, bursts: { at: 100, step: 10 } };
  const shownAt = (top, direction) => burstFrame(cloud, { top, direction })?.image.id ?? null;

  it('plays its frames once as the ride scrolls on from its row, down the shaft', () => {
    expect([101, 100, 91, 90, 80, 71, 70].map((top) => shownAt(top, -1))).toEqual([
      ...[null, 'sat', 'sat', 'up', 'down', 'down', null],
    ]);
  });

  it('and up it', () => {
    expect([99, 100, 110, 130].map((top) => shownAt(top, 1))).toEqual([null, 'sat', 'up', null]);
  });
});

describe('a shaft layer that drifts sideways', () => {
  it('slides on by its `drift` a tick, copy after copy across the screen', () => {
    const cloud = { drift: 0.5 };
    const image = { width: 200 };

    expect(driftLefts(cloud, image, 0)).toEqual([-200, 0, 200]);
    expect(driftLefts(cloud, image, 20)).toEqual([-190, 10, 210]);
    expect(driftLefts({ drift: -1 }, image, 50)).toEqual([-50, 150, 350]);
  });
});
