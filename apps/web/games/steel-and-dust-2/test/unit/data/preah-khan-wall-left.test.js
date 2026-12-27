import { describe, expect, it } from 'vitest';
import { PAINTED_THEMES } from '../../../src/art/painted-themes/index.js';
import { PREAH_KHAN } from '../../../src/data/backdrops/preah-khan.js';
import { WALL_AIR } from '../../../src/data/backdrops/preah-khan-wall-air.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { coverBox } from '../../../src/sim/hazards/covers.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const mission = MISSIONS.find(({ theme }) => theme === 'preahKhan');
const pictureOf = (file) =>
  readPngAlpha(
    new URL(`../../../assets/backdrops/preah-khan/${file}.png`, import.meta.url).pathname,
  );

const isDust = ({ kind }) => kind === 'beamMotes';

// a cone of light strews white dots two pixels wide over whatever stands in it
it('has gold dust a pixel wide in the shafts of the Outer Wall, and no white dots', () => {
  expect(WALL_AIR.filter(isDust)).toHaveLength(2);
  expect(PAINTED_THEMES.preahKhan.lights.mote).toBeUndefined();
});

describe('the left end of the Outer Wall', () => {
  it('has flames on the old gate that change shape and never their place', () => {
    const { frames } = PREAH_KHAN.dress['painted-lamps'];
    const pictures = frames.map(pictureOf);

    expect(new Set(frames).size).toBe(3);
    expect(new Set(pictures.map(({ width, height }) => `${width} x ${height}`)).size).toBe(1);
  });

  // a blow lands on the cover's box: beside a smaller picture it would land on the air
  it('has a load at least as high and as wide as the cover it is drawn for', () => {
    const load = coverBox(mission.covers.find(({ piece }) => piece === 'hide-sledge'));
    const { file } = PREAH_KHAN.dress['hide-sledge'];
    const { width, height } = pictureOf(file);

    expect(width).toBeGreaterThanOrEqual(load.width);
    expect(height).toBeGreaterThanOrEqual(load.height);
  });
});
