import { describe, expect, it, vi } from 'vitest';
import {
  createReel,
  isReady,
  isStill,
  startReel,
  steerReel,
  stopReel,
} from '../../../../../src/audio/score/tape/reel.js';
import { SCORES } from '../../../../../src/data/scores/index.js';
import { endFades } from './fake-howler.js';

vi.mock('../../../../../../../packages/howler/src/vendor/howler.js', async () =>
  (await import('./fake-howler.js')).fakeHowler(),
);

const source = SCORES.phnomDa.fields;
const levelsOf = ({ layers }) => layers.map(({ howl }) => howl.heard);
const loudAt = (heat) => Object.values(source.layers).map((loud) => loud[heat]);

describe('a reel', () => {
  it('is ready when every layer is', () => {
    const reel = createReel(source);

    expect(isReady(reel)).toBe(true);
    reel.layers[1].howl.isLoaded = false;
    expect(isReady(reel)).toBe(false);
  });

  it('starts every layer at once and brings up those the fight asks for', () => {
    const reel = createReel(source);
    startReel(reel, 0);

    expect(reel.layers.every(({ howl }) => howl.play.mock.calls.length === 1)).toBe(true);
    expect(levelsOf(reel)).toEqual(loudAt(0));
    [1, 2, 0].forEach((heat) => {
      steerReel(reel, heat);
      expect(levelsOf(reel)).toEqual(loudAt(heat));
    });
  });

  it('fades once for a change', () => {
    const reel = createReel(source);
    startReel(reel, 0);
    steerReel(reel, 1);
    steerReel(reel, 1);

    expect(reel.layers[1].howl.fade).toHaveBeenCalledTimes(1);
  });

  it('fades out before it stops, but for the layer nobody heard', () => {
    const reel = createReel(source);
    startReel(reel, 0);
    const [{ howl, id }, , silent] = reel.layers;
    stopReel(reel);

    expect(howl.heard).toBe(0);
    expect(howl.stop).not.toHaveBeenCalled();
    expect(silent.howl.stop).toHaveBeenCalledTimes(1);
    expect(isStill(reel)).toBe(false);

    endFades(reel);
    expect(howl.stop).toHaveBeenCalledWith(id);
    expect(isStill(reel)).toBe(true);
  });

  it('plays on when it is started anew while it still fades', () => {
    const reel = createReel(source);
    startReel(reel, 0);
    const [first] = reel.layers.map(({ id }) => id);
    stopReel(reel);
    startReel(reel, 0);
    const [again] = reel.layers.map(({ id }) => id);
    endFades(reel);

    expect(again).not.toBe(first);
    expect(reel.layers[0].howl.stop.mock.calls).toEqual([[first]]);
    expect(reel.layers[0].id).toBe(again);
  });
});
