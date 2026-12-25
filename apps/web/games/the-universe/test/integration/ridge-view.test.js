import { describe, expect, it } from 'vitest';
import { NO_RIDGE } from '../../src/land/ridge/lift.js';
import { RidgeView } from '../../src/land/ridge/ridge-view.js';
import { aimsAround, ridgeWorld } from '../support/ridge-world.js';

const { planet, crust, ground } = ridgeWorld();
const moved = { ...planet, shape: { ...planet.shape, drift: 1.4 } };
const heightsIn = ({ uniforms }) => Array.from(uniforms.uRidgeLinks.value.image.data);

describe('the ridges of a planet in view', () => {
  it('are flat land until they are made', () => {
    expect(new RidgeView().at(1, 0, 0, 0.3)).toBe(NO_RIDGE);
  });

  it('are made once while the land stands still', () => {
    const view = new RidgeView();
    expect(view.settle(planet, crust)).toBe(true);
    const { key } = view;
    expect(view.settle(planet, crust)).toBe(false);
    expect(view.key).toBe(key);
    const lifts = aimsAround(800).map((at) => view.at(...at, ground(at)).lift);
    expect(Math.max(...lifts)).toBeGreaterThan(0);
  });

  it('move with the land and with the sea', () => {
    const view = new RidgeView();
    view.settle(planet, crust);
    const [key, heights] = [view.key, heightsIn(view)];
    expect(view.settle({ ...planet, sea: 0.4 }, crust)).toBe(true);
    expect(view.key).not.toBe(key);
    expect(heightsIn(view)).not.toEqual(heights);

    const drowned = view.key;
    expect(view.settle(moved, crust)).toBe(true);
    expect(view.key).not.toBe(drowned);
  });
});
