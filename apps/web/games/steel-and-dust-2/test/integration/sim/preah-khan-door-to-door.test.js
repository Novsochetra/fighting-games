import { afterEach, describe, expect, it } from 'vitest';
import { everyWaveOf, playDoorToDoor } from '../../support/door-to-door.js';
import { PREAH_KHAN } from '../../support/preah-khan-route.js';

const { random } = Math;

describe('Preah Khan from door to door', () => {
  afterEach(() => {
    Math.random = random;
  });

  it.each([
    { hero: 'moss', difficulty: 1, seed: 5 },
    { hero: 'angkor', difficulty: 2, seed: 6 },
  ])(
    'lets every wave loose, ends, and holds nobody up: $hero, $difficulty',
    (run) => {
      const { ended, stuck, waves } = playDoorToDoor(PREAH_KHAN, run);

      expect(stuck).toEqual([]);
      expect(ended).toBe(true);
      expect(waves).toEqual(everyWaveOf(PREAH_KHAN));
    },
    120000,
  );
});
