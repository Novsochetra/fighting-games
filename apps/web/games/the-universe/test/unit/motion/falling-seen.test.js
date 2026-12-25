import { describe, expect, it } from 'vitest';
import { fallingSeen } from '../../../src/motion/falling-seen.js';

const STORM = { rain: 1, snow: 0, wind: 0.8, dust: 0.2, cloud: 1 };

describe('what is seen falling', () => {
  it('is the weather below the clouds, and no rain above them', () => {
    expect(fallingSeen(STORM, { isUnder: false, height: 10 })).toBe(STORM);
    expect(fallingSeen(STORM, { isUnder: false, height: 500 })).toMatchObject({ rain: 0, dust: 0 });
  });

  it('drifts without wind under water', () => {
    expect(fallingSeen(STORM, { isUnder: true, height: 0 }).wind).toBe(0);
  });

  it('is no rain and no dust in a cave', () => {
    const seen = fallingSeen(STORM, { isUnder: false, height: 10, shelter: 0.9 });
    expect(seen).toMatchObject({ rain: 0, dust: 0 });
  });
});
