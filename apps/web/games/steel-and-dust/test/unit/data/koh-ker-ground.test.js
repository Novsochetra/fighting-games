import { describe, expect, it } from 'vitest';
import { groundOf } from '../../../src/data/missions/specs/17-koh-ker-ground.js';

describe('a Koh Ker ground written as text', () => {
  it('reads its `offset rise` pairs in order, a corner each', () => {
    expect(
      groundOf(`
      -300 16  144 16
      144 24   160 24
    `),
    ).toEqual([
      [-300, 16],
      [144, 16],
      [144, 24],
      [160, 24],
    ]);
  });
});
