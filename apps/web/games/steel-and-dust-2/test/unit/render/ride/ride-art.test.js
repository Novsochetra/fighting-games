import { describe, expect, it } from 'vitest';
import { loadRides, ridePieces } from '../../../../src/render/ride/ride-art.js';

const loaders = { createImage: () => ({}), baseUrl: '' };
const FLOOR = {
  pieces: [
    { name: 'floor-0', x: -20, rise: 2 },
    { name: 'floor-1', x: 4, rise: 3 },
  ],
  puffs: ['puff-0'],
};
const load = (ride) => loadRides(loaders, { folder: 'cave', rides: { fall: ride } });

const waitedFor = (rides) =>
  ridePieces(rides)
    .filter(Boolean)
    .map(({ image }) => image.src.split('/').at(-1));

describe('the pictures of a floor that gives in pieces of its own', () => {
  it('are loaded with the place each piece has in the floor', () => {
    const { breaks } = load({ breaks: FLOOR }).fall;

    expect(breaks.pieces.map(({ x, rise }) => [x, rise])).toEqual([
      [-20, 2],
      [4, 3],
    ]);
    expect(breaks.pieces[1].picture.image.src).toBe('assets/backdrops/cave/floor-1.png');
  });

  it('are waited for with the rest of the road, so none is missing as it breaks', () => {
    expect(waitedFor(load({ breaks: FLOOR }))).toEqual([
      'floor-0.png',
      'floor-1.png',
      'puff-0.png',
    ]);
  });

  it('are asked of no other ride', () => {
    expect(waitedFor(load({ hole: 'hole' }))).toEqual(['hole.png']);
  });
});
