import { describe, expect, it } from 'vitest';
import { PRESSURE, STEAM_AT } from '../../../../src/data/enemies/pressure-king-beats.js';
import { FX_SPRITES } from '../../../../src/data/fx-sprites.js';
import { blastFrame } from '../../../../src/render/fx/pressure-king-burst.js';
import { columnFrame, puffsOver } from '../../../../src/render/fx/pressure-king-strips.js';
import { BURSTS_FOR } from '../../../../src/sim/hazards/pressure-king-bombs.js';
import { KING_WAVE } from '../../../../src/sim/hazards/pressure-king-wave.js';

describe("the Pressure King's painted steam and water", () => {
  it('is as wide and as high as what strikes', () => {
    const { kingSteamColumn, kingWave } = FX_SPRITES;
    expect(kingSteamColumn.frameWidth).toBeGreaterThanOrEqual(STEAM_AT.half * 2);
    expect(kingSteamColumn.anchorY).toBeGreaterThanOrEqual(STEAM_AT.tall);
    expect(kingWave.anchorX).toBeGreaterThanOrEqual(KING_WAVE.half);
    expect(kingWave.anchorY).toBeGreaterThanOrEqual(KING_WAVE.tall);
  });

  it('shoots up before it strikes, is whole for as long as it does, and goes with the joint', () => {
    const framesIn = (from, to) => [
      ...new Set(Array.from({ length: to - from }, (_, i) => columnFrame(from + i))),
    ];
    expect(framesIn(-5, 0)).toEqual([0, 1]);
    expect(framesIn(0, PRESSURE.blows)).toEqual([2, 3]);
    expect(framesIn(PRESSURE.blows, PRESSURE.blows + PRESSURE.fades)).toEqual([4, 5]);
  });

  it('climbs off a valve in puffs that swell as they go, fewer as he runs out', () => {
    const valve = { x: 10, y: 100, time: 27 };
    const hard = puffsOver({ ...valve, steams: 1 });
    expect(hard.map(({ frame }) => frame)).toEqual([4, 2, 1]);
    expect(hard[0].y).toBeLessThan(hard[2].y);
    expect(puffsOver({ ...valve, steams: 0.4 })).toHaveLength(1);
  });
});

describe("the blast of the Pressure King's bombs", () => {
  it('burns down to its last smoke while the burst lasts', () => {
    expect(blastFrame(0)).toBe(1);
    expect(blastFrame(BURSTS_FOR - 1)).toBe(FX_SPRITES.falseNagaFlash.frames - 1);
  });
});
