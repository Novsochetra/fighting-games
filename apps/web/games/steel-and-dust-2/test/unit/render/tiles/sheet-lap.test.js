import { describe, expect, it } from 'vitest';
import { lapUnder, sheetsLap } from '../../../../src/render/tiles/sheet-lap.js';

const still = { shakeTime: 0, kickX: 0, kickY: 0, zoom: { time: 0 } };

describe('the sheets of the ground', () => {
  it('lap only on a road that asks, and only while its picture shakes', () => {
    const road = { sheetsLap: true };

    expect(sheetsLap({ camera: { ...still, shakeTime: 3 } }, road)).toBe(true);
    expect(sheetsLap({ camera: { ...still, kickX: 1.4 } }, road)).toBe(true);
    expect(sheetsLap({ camera: { ...still, zoom: { time: 4 } } }, road)).toBe(true);
    expect(sheetsLap({ camera: still }, road)).toBe(false);
    expect(sheetsLap({ camera: { ...still, shakeTime: 3 } }, {})).toBe(false);
    expect(sheetsLap(undefined, road)).toBe(false);
  });

  it('go on with their last column half a pixel over the line', () => {
    const drawn = [];
    const canvas = { width: 1302 };
    lapUnder({ drawImage: (...args) => drawn.push(args) }, { canvas, height: 216, to: 4740 });

    expect(drawn).toEqual([[canvas, 1301, 0, 1, 216, 4739.5, 0, 1, 216]]);
  });
});
