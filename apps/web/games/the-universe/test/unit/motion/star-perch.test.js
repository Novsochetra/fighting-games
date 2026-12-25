import { describe, expect, it } from 'vitest';
import { roomAround, starPerch } from '../../../src/motion/star-perch.js';

const sun = { size: 3000, phase: 'alive' };
const hole = { size: 1000, phase: 'hole' };
const hyper = { size: 30000, phase: 'alive' };

describe('flying near a star with no planets', () => {
  it('takes the star as the nearest world, with its surface as the ground', () => {
    const { world, ground } = starPerch(sun);

    expect(world).toMatchObject({ isStar: true, radius: sun.size });
    expect(ground.height()).toBe(sun.size);
  });

  it('keeps the ship clear of the disk round a black hole', () => {
    expect(starPerch(hole).world.radius).toBeGreaterThan(hole.size * 4);
  });

  it('leaves room to fly round it, more round a bigger star', () => {
    expect(roomAround([], 100, sun)).toBeGreaterThan(sun.size * 2);
    expect(roomAround([], 100, hyper)).toBeGreaterThan(hyper.size * 2);
  });

  it('reaches to the last planet where there are some', () => {
    expect(roomAround([{ dist: 2 }, { dist: 7 }], 100, sun)).toBe(700);
  });
});
