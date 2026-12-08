import { describe, expect, it } from 'vitest';
import { groundOf, withNoses } from '../../../src/data/missions/specs/17-koh-ker-ground.js';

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

describe('the noses on a Koh Ker ground', () => {
  const ground = [
    [-300, 16],
    [100, 16],
    [100, 32],
    [200, 32],
    [200, 16],
    [300, 16],
    [300, 32],
    [400, 32],
  ];
  const noses = (skip) => withNoses({ ground, dress: [['x', 'tuft']] }, 'top', skip).dress;

  it('puts a left nose just past a step up and a right nose just before a step down', () => {
    expect(noses()).toEqual([
      ['x', 'tuft'],
      [102, 'top-nose-l', -12],
      [198, 'top-nose-r', -12],
      [302, 'top-nose-l', -12],
    ]);
  });

  it('puts nothing on a flat corner, and leaves out a stretch with its own stair', () => {
    expect(noses([[280, 320]])).toEqual([
      ['x', 'tuft'],
      [102, 'top-nose-l', -12],
      [198, 'top-nose-r', -12],
    ]);
  });
});
