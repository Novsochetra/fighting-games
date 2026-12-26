import { describe, expect, it } from 'vitest';
import { createStepBack } from '../../../src/photo/step-back.js';

const chart = { level: 'stars', dist: 26, far: { dist: 40 } };

describe('stepping back for a photo', () => {
  it.each([
    ['the astronaut', { mode: 'ground', view: { dist: 8 } }, ({ view }) => view],
    ['the ship by a planet', { mode: 'ship', sail: { dist: 34 } }, ({ sail }) => sail],
    ['the ship among the stars', { mode: 'deep', sail: { dist: 34 } }, ({ sail }) => sail],
    ['a planet', { mode: 'orbit', orbit: { dist: 900 } }, ({ orbit }) => orbit],
    ['the star map', { mode: 'map', chart }, (game) => game.chart],
    [
      'the map of galaxies',
      { mode: 'map', chart: { ...chart, level: 'universe', far: { dist: 40 } } },
      (game) => game.chart.far,
    ],
  ])('moves the camera away from %s and back', (_, game, placeIn) => {
    const place = placeIn(game);
    const { dist } = place;
    const step = createStepBack(game);

    step(3);
    expect(place.dist).toBe(dist * 3);

    step(1);
    expect(place.dist).toBe(dist);
  });

  it('lets go of the wall that held the camera close, as time stands still', () => {
    const view = { dist: 8, room: 2, clear: 0.3 };
    createStepBack({ mode: 'ground', view })(2);

    expect(view).toEqual({ dist: 16, room: null, clear: null });
  });

  it.each([
    ['a landing', { mode: 'flight' }],
    ['a jump', { mode: 'warp' }],
    ['a trip to a planet', { mode: 'orbit', orbit: { dist: 900 }, travel: { t: 0.5 } }],
  ])('has no way back during %s', (_, game) => {
    expect(createStepBack(game)).toBeNull();
  });
});
