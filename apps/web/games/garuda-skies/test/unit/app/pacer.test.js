import { describe, expect, it } from 'vitest';
import { Pacer } from '../../../src/app/pacer.js';
import { cardPixelFor, isPhoneSized, worldPixelFor } from '../../../src/app/pixel-size.js';

function stage(coarsest = 3) {
  return {
    extra: 0,

    setExtra(extra) {
      this.extra = extra;
    },

    canCoarsen() {
      return this.extra < coarsest;
    },
  };
}

// Frames of one length for long enough to be measured `samples` times.
function frames(pacer, milliseconds, samples = 1) {
  for (let i = 0; i < samples * Math.ceil(800 / milliseconds); i++) {
    pacer.frame(milliseconds);
  }
}

describe('the pacer', () => {
  it('leaves a quick machine as it is', () => {
    const pacer = new Pacer(stage());
    frames(pacer, 16, 10);

    expect([pacer.reflects, pacer.stage.extra]).toEqual([true, 0]);
  });

  it('drops the reflections first, then draws with bigger dots while that helps', () => {
    const pacer = new Pacer(stage());
    frames(pacer, 50, 2);
    expect([pacer.reflects, pacer.stage.extra]).toEqual([false, 0]);
    frames(pacer, 40, 2);
    expect(pacer.stage.extra).toBe(1);
    frames(pacer, 25, 2);
    expect(pacer.stage.extra).toBe(2);
    frames(pacer, 16, 6);
    expect(pacer.stage.extra).toBe(2);
  });

  it('takes bigger dots back on a screen held to 30 frames, and stops trying', () => {
    const pacer = new Pacer(stage());
    frames(pacer, 33, 10);

    expect([pacer.stage.extra, pacer.isSettled]).toEqual([0, true]);
  });

  it('pays no heed to a frame from a page that was hidden', () => {
    const pacer = new Pacer(stage());
    for (let i = 0; i < 10; i++) {
      pacer.frame(2000);
    }

    expect([pacer.reflects, pacer.stage.extra]).toEqual([true, 0]);
  });

  it.each([
    ['sharp', true, 0],
    ['fast', false, 1],
  ])('holds the player’s choice of %s however slow the frames', (quality, reflects, extra) => {
    const pacer = new Pacer(stage());
    pacer.choose(quality);
    frames(pacer, 60, 10);

    expect([pacer.reflects, pacer.stage.extra]).toEqual([reflects, extra]);
  });
});

describe('dot sizes', () => {
  it('keeps about 340 rows of world, and never less than a screen dot a dot', () => {
    const dotFor = (tall) => worldPixelFor({ wide: tall * 1.8, tall });

    expect([100, 340, 1080, 2160].map(dotFor)).toEqual([1, 1, 3, 6]);
    expect(worldPixelFor({ wide: 1170, tall: 2532 })).toBe(3);
  });

  it('gives a phone cards big enough to tap', () => {
    const phone = { innerWidth: 844, innerHeight: 390 };

    expect(isPhoneSized(phone)).toBe(true);
    expect(cardPixelFor({ wide: 2532, tall: 1170 }, true)).toBe(4);
    expect(cardPixelFor({ wide: 1170, tall: 1980 }, true)).toBe(4);
    expect(cardPixelFor({ wide: 320, tall: 200 }, true)).toBe(1);
    expect(cardPixelFor({ wide: 1440, tall: 900 }, false)).toBe(2);
  });
});
