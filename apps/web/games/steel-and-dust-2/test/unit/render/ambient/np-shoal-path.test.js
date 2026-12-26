import { describe, expect, it } from 'vitest';
import { shoal as shoalOf } from '../../../../src/data/backdrops/neak-pean-air-life.js';
import { placeOnPath } from '../../../../src/render/scene/ambient/np-paths.js';

const view = { cameraX: 0, hero: 0, parallax: 1 };
const path = { kind: 'shoal', x: [100, 200], y: 150, ticks: 200, rest: 20, bend: 5 };
const at = (tick, more = {}) => placeOnPath({ ...path, ...more }, tick, view);

describe('the way of a shoal', () => {
  it('goes over in a bow and comes back in a bow under it', () => {
    expect(at(0)).toMatchObject({ x: 100, y: 150, direction: 1 });
    expect(at(100)).toMatchObject({ x: 150, y: 145, direction: 1 });
    expect(at(320)).toMatchObject({ x: 150, y: 155, direction: -1 });
  });

  it('comes round in a picture of its own at each end', () => {
    expect(at(205)).toMatchObject({ x: 200, pose: 'turning', direction: 1 });
    expect(at(215)).toMatchObject({ x: 200, pose: 'turning', direction: -1 });
    expect(at(230).pose).toBeUndefined();
  });

  it('never jumps along its line', () => {
    const places = Array.from({ length: 460 }, (_, tick) => at(tick));
    const steps = places
      .slice(1)
      .map(({ x, y }, i) => Math.hypot(x - places[i].x, y - places[i].y));

    expect(Math.max(...steps)).toBeLessThan(1);
  });

  it('lets each fish follow the one before it on the same line', () => {
    expect(at(140, { late: 40, aside: 1 })).toMatchObject({ x: 150, y: 146 });
  });
});

describe('a shoal of small fish', () => {
  it('sets them clear of one another, each with the pictures it swims and turns in', () => {
    const fish = shoalOf([100, 200], 150, { count: 4 });
    const places = fish.map((one) => placeOnPath(one.path, 300, view).x);
    const gaps = places.slice(1).map((x, i) => places[i] - x);

    expect(fish).toHaveLength(4);
    expect(fish[0].poses.turning).toEqual(['fry-barb-3']);
    expect(Math.min(...gaps)).toBeGreaterThan(15);
  });
});
