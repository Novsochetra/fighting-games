import { describe, expect, it } from 'vitest';
import { NEAK_PEAN_AIR } from '../../../src/data/backdrops/neak-pean-air.js';
import { NEAK_PEAN_LIFE } from '../../../src/data/backdrops/neak-pean-life.js';
import { playingFrame } from '../../../src/render/scene/ambient/playing-frame.js';

// so near to each other two leaves are seen as one group
const NEAR = 200;
const TICKS = 600;

const fallsIn = (zone) =>
  [...NEAK_PEAN_AIR[zone].ambient, ...(NEAK_PEAN_LIFE[zone]?.ambient ?? [])]
    .flatMap(({ movers = [] }) => movers)
    .filter(({ path, frames }) => path.kind === 'settle' && frames[0].startsWith('air-turn'));

const pairsOf = (leaves) =>
  leaves.flatMap((one, i) =>
    leaves
      .slice(i + 1)
      .filter((two) => Math.abs(one.path.from[0] - two.path.from[0]) < NEAR)
      .map((two) => [one, two]),
  );

const poseOf = (leaf, tick) => playingFrame(leaf, tick).slice(-1);

describe('the falling leaves of Neak Pean', () => {
  it.each(Object.keys(NEAK_PEAN_AIR))('never look alike beside one another: %s', (zone) => {
    for (const [one, two] of pairsOf(fallsIn(zone))) {
      for (let tick = 0; tick < TICKS; tick += 6) {
        expect(poseOf(one, tick), `${one.path.from} ${two.path.from}`).not.toBe(poseOf(two, tick));
      }
    }
  });
});
