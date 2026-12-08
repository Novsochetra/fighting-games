import { describe, expect, it } from 'vitest';
import { TIDE } from '../../../../src/render/scene/ambient/fog-tide-shape.js';
import { tideOnWaves, tideWave } from '../../../../src/render/scene/ambient/fog-tide-waves.js';

const effect = {
  zone: 1,
  waves: [
    [0, 0.34],
    [2, 0.5],
  ],
};
const raider = { side: 'enemy', state: 'idle' };
const gameOn = (zoneIndex, waveIndex, fighters = [raider]) => ({
  stage: { zoneIndex, waveIndex },
  fighters,
});

describe('the fog tide on its waves', () => {
  it("is in only while one of its zone's listed waves is up and its raiders stand", () => {
    expect(tideWave(effect, gameOn(1, 0))).toBe(0.34);
    expect(tideWave(effect, gameOn(1, 2))).toBe(0.5);
    expect(tideWave(effect, gameOn(1, 1))).toBe(0);
    expect(tideWave(effect, gameOn(0, 0))).toBe(0);
    expect(tideWave(effect, gameOn(1, 0, [{ ...raider, state: 'ko' }]))).toBe(0);
  });

  it('rolls in over its roll and back over its back, keeping the cover it had as it goes', () => {
    const game = gameOn(1, 2);
    tideOnWaves(effect, { game, tick: 0 });
    const half = tideOnWaves(effect, { game, tick: TIDE.roll / 2 });
    expect(half.share).toBeCloseTo(0.5, 5);

    for (let tick = TIDE.roll / 2; tick <= TIDE.roll; tick += 10) {
      tideOnWaves(effect, { game, tick });
    }

    expect(tideOnWaves(effect, { game, tick: TIDE.roll + 1 }).share).toBe(1);

    game.fighters = [];
    const going = tideOnWaves(effect, { game, tick: TIDE.roll + 1 + TIDE.back / 2 });
    expect(going.share).toBeCloseTo(0.5, 5);
    expect(going.cover).toBe(0.5);
  });
});
