import { describe, expect, it } from 'vitest';
import { CROW_TELL, cover } from '../../../src/data/missions/specs/18-bokor-life.js';

describe("Bokor's covers", () => {
  it('makes a cover of its size, with whatever else it is given', () => {
    expect(cover(24, 30)).toEqual({ width: 24, height: 30 });
    expect(cover(24, 30, { tell: CROW_TELL })).toEqual({ width: 24, height: 30, tell: CROW_TELL });
  });
});
