import { describe, expect, it } from 'vitest';
import { startIndex } from '../../../src/boot/start-map.js';

describe('the map a page starts on', () => {
  it('is the one the editor asks for, or the first when there is no such map', () => {
    const maps = ['meadow', 'cave'];

    expect(startIndex(maps, { map: 1, x: 40 })).toBe(1);
    expect(startIndex(maps, { map: 4, x: 40 })).toBe(0);
    expect(startIndex(maps, null)).toBe(0);
  });
});
