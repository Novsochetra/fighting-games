import { afterEach, describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { everyWaveOf, playDoorToDoor } from '../../support/door-to-door.js';

const { random } = Math;
const PHNOM_KULEN = MISSIONS.find((mission) => mission.theme === 'phnomKulen');

describe("Phnom Kulen from the pickers' house to the shrine behind the Prism Hunter", () => {
  afterEach(() => {
    Math.random = random;
  });

  it.each([
    { hero: 'moss', difficulty: 1, seed: 5 },
    { hero: 'bokator', difficulty: 0, seed: 7 },
  ])(
    'lets every wave loose, ends, and holds nobody up: $hero, $difficulty',
    (run) => {
      const { ended, stuck, waves } = playDoorToDoor(PHNOM_KULEN, run);

      expect(stuck).toEqual([]);
      expect(ended).toBe(true);
      expect(waves).toEqual(everyWaveOf(PHNOM_KULEN));
    },
    120000,
  );
});
