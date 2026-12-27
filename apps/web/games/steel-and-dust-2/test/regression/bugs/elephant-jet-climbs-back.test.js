import { describe, expect, it } from 'vitest';
import { PREAH_KHAN_BOATS } from '../../../src/data/preah-khan-boats.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const { file, frameWidth, sprays } = PREAH_KHAN_BOATS.elephant.under.find((one) => one.sprays);
const strip = readPngAlpha(new URL(`../../../assets/sprites/boats/${file}`, import.meta.url));

// all its splashes stand under this row
const SPLASH_FROM = 150;
const LETS_GO = sprays.raised.hold / sprays.period;

const rows = Array.from({ length: strip.height }, (_, row) => row);

function waterOn(frame, row) {
  let count = 0;
  for (let x = 0; x < frameWidth; x++) {
    count += strip.alpha(frame * frameWidth + x, row) > 0 ? 1 : 0;
  }

  return count;
}

const splashOf = (frame) =>
  rows.slice(SPLASH_FROM).reduce((sum, row) => sum + waterOn(frame, row), 0);
const topOf = (frame) => rows.find((row) => waterOn(frame, row) > 0) ?? strip.height;

const frames = Array.from({ length: sprays.frames }, (_, frame) => frame);

// Bug: as the jet let go of the trunk its falling water jumped up again and its first splash shrank, and drops hung
// over the splash once more after the last of them had fallen.
describe("the water the elephant blows, as it comes down on the pool's face", () => {
  it('splashes higher until most of it is down, and only then sinks', () => {
    const splashes = frames.map(splashOf);
    const peak = splashes.indexOf(Math.max(...splashes));
    const isGrowing = splashes.slice(1).map((size, i) => size >= splashes[i]);

    expect(isGrowing).toEqual(splashes.slice(1).map((_, i) => i < peak));
  });

  it('never climbs again once the trunk has let go of it', () => {
    const tops = frames.slice(LETS_GO).map(topOf);

    // the crest of the arc still goes over the top by a pixel
    for (const [i, top] of tops.slice(1).entries()) {
      expect(top, `frame ${LETS_GO + i + 1}`).toBeGreaterThanOrEqual(tops[i] - 1);
    }
  });
});
