import { describe, expect, it } from 'vitest';
import { ROAD_LIFE } from '../../../src/data/backdrops/preah-khan-road-pieces-life.js';
import { WALL_LIFE } from '../../../src/data/backdrops/preah-khan-wall-life.js';
import { WALL_RIDES } from '../../../src/data/backdrops/preah-khan-wall-rides.js';
import { birdAt } from '../../../src/render/ride/floor-birds.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const pictureOf = (file) =>
  readPngAlpha(new URL(`../../../assets/backdrops/preah-khan/${file}.png`, import.meta.url));

function clearColumnsBetween({ width, height, alpha }) {
  const isPainted = (x) => Array.from({ length: height }, (_, y) => alpha(x, y)).some(Boolean);
  const painted = Array.from({ length: width }, (_, x) => x).filter(isPainted);

  return painted.map((x, i) => x - (painted[i - 1] ?? x) - 1).filter((gap) => gap > 0);
}

// a flock's pictures on the wing are its last ones
const onTheWing = ({ frames, bolts }) => frames.slice(-bolts.wings);
const sitting = ({ frames, bolts }) => [...new Set(frames.slice(0, bolts.rests))];
const LANDING = WALL_LIFE['w-sparrows'];
const TRESTLE = ROAD_LIFE.sparrows;
const WINGS = [...new Set([...onTheWing(LANDING), ...onTheWing(TRESTLE)])];

// Bug: the tail or a wing of one sparrow touched the beak of the next, so that two of them flew as one lump.
describe('sparrows that fly off together', () => {
  it.each(WINGS)('three fly apart: %s', (file) => {
    const gaps = clearColumnsBetween(pictureOf(file));

    expect(gaps).toHaveLength(2);
    expect(Math.min(...gaps)).toBeGreaterThanOrEqual(8);
  });

  it.each(sitting(TRESTLE))('the three of the first road sit apart: %s', (file) => {
    expect(clearColumnsBetween(pictureOf(file))).toHaveLength(2);
  });

  it('the pair by the falling gate fly apart, as the one ahead leaves first', () => {
    const { birds } = WALL_RIDES.pkFall.breaks;
    const { width } = pictureOf(birds.frames[1]);

    for (let time = 1; time <= 48; time++) {
      const [ahead, behind] = birds.at.map((place, index) =>
        birdAt(place, { ride: { time }, index, frames: birds.flying, tick: 0, sits: birds.sits }),
      );

      expect(ahead.x - behind.x, `tick ${time}`).toBeGreaterThanOrEqual(width);
    }
  });
});
