import { describe, expect, it } from 'vitest';
import { frameCount } from '../../../src/data/hero-sprites.js';
import { THOUSAND_CUTS } from '../../../src/data/ultimates/thousand-cuts.js';
import { cutsFrame, inDark, PASSES, STILL_FRAME } from '../../../src/sim/ultimates/cut-timing.js';

const { poseTicks, passesAt, releaseAt, leapAt, turnAfter, landAt, end } = THOUSAND_CUTS;
const framesBetween = (from, to) => {
  const frames = new Set();
  for (let time = from; time < to; time++) {
    frames.add(cutsFrame(time).join(' '));
  }

  return [...frames];
};

describe("Thousand Cuts' frames", () => {
  it('raises the dav, then light climbs round him through the cut-in', () => {
    expect(cutsFrame(0)).toEqual(['ult', 0]);
    expect(cutsFrame(poseTicks)).toEqual(['ult', 1]);
    expect(cutsFrame(passesAt - 1)).toEqual(['ult', frameCount('ult', 'angkor') - 1]);
  });

  it('cuts each pass with his own sword strips', () => {
    for (const { cutAt, sprite } of PASSES) {
      expect(cutsFrame(cutAt)).toEqual(sprite);
    }
  });

  it('stands still with the dav lowered while the cuts wait to land, and after', () => {
    expect(cutsFrame(releaseAt - 1)).toEqual(STILL_FRAME);
    expect(cutsFrame(leapAt - 1)).toEqual(STILL_FRAME);
  });

  it('leaps, turns over in the air behind his blade, lands and stays low to the end', () => {
    expect(framesBetween(leapAt, leapAt + turnAfter)).toEqual(['dav_wheel 0']);
    expect(framesBetween(leapAt + turnAfter, landAt)).toEqual(
      [1, 2, 3, 4, 5].map((frame) => `dav_wheel ${frame}`),
    );
    expect(framesBetween(landAt, end)).toEqual(
      [6, 7, 8, 9, 10, 11].map((frame) => `dav_wheel ${frame}`),
    );
  });

  it('has every frame it shows on its strip', () => {
    for (let time = 0; time <= end; time++) {
      const [strip, frame] = cutsFrame(time);
      expect(frame, `${strip} at ${time}`).toBeLessThan(frameCount(strip, 'angkor'));
    }
  });

  it('is dark from the first pass until the cuts land', () => {
    expect([passesAt - 1, passesAt, releaseAt - 1, releaseAt].map(inDark)).toEqual([
      false,
      true,
      true,
      false,
    ]);
  });
});
