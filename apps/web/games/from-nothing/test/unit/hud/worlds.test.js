import { describe, expect, it } from 'vitest';
import { numberOfWorld, worldOfNumber } from '../../../src/hud/worlds.js';

const planets = Array.from({ length: 12 }, (_, i) => ({ i, lost: i === 1 }));

describe('the number key of a planet', () => {
  it('skips a planet that is gone', () => {
    expect(worldOfNumber(planets, 1)).toBe(planets[0]);
    expect(worldOfNumber(planets, 2)).toBe(planets[2]);
    expect(numberOfWorld(planets, planets[2])).toBe(2);
    expect(numberOfWorld(planets, planets[1])).toBeNull();
  });

  it('ends at nine, as there is no key after it', () => {
    expect(numberOfWorld(planets, planets[9])).toBe(9);
    expect(numberOfWorld(planets, planets[10])).toBeNull();
  });

  it('is of no planet before there are any', () => {
    expect(worldOfNumber(null, 1)).toBeNull();
    expect(worldOfNumber(planets, 40)).toBeNull();
  });
});
