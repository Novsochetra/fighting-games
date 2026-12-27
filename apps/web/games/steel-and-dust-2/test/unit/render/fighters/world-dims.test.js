import { describe, expect, it } from 'vitest';
import {
  heroDim,
  isPitchDark,
  nightOf,
  raiderInk,
} from '../../../../src/render/fighters/world-dims.js';
import { HERO_THEMES } from '../../../../src/art/hero-themes.js';
import { LAND_ALL_AT, STILL_AT } from '../../../../src/sim/ultimates/blossom-timing.js';
import { LAND_AT, WAVE_AT } from '../../../../src/sim/ultimates/crew-timing.js';
import {
  BLAST_AT as GREAT_CROSS_AT,
  DARK_AT as BLADES_DARK_AT,
} from '../../../../src/sim/ultimates/blades-timing.js';
import {
  BLAST_AT,
  DARK_AT as CYCLONE_DARK_AT,
} from '../../../../src/sim/ultimates/cyclone-timing.js';
import { CUT_AT, FALL_AT, KNEEL_AT } from '../../../../src/sim/ultimates/storm-timing.js';
import { DARK_AT, WRATH_AT } from '../../../../src/sim/ultimates/thunder-timing.js';

function loosing(hero, { ultFreeze = 0, stateTime = 0, state = 'ult' } = {}) {
  const player = { state, stateTime };

  return { ultFreeze, settings: { hero }, player, fighters: [player] };
}

describe('the dark an ultimate lays over the world', () => {
  it("is pitch black for Break Spin's face and his landing, and half dark between them", () => {
    expect(isPitchDark(loosing('breakspin', { ultFreeze: 20 }))).toBe(true);
    expect(isPitchDark(loosing('breakspin', { stateTime: LAND_AT }))).toBe(true);
    expect(isPitchDark(loosing('breakspin', { stateTime: WAVE_AT }))).toBe(false);
  });

  it("turns crimson as Red Storm's cuts light up, with the raiders as shapes of ink", () => {
    const { ult } = HERO_THEMES.redstorm;
    const cutting = loosing('redstorm', { stateTime: CUT_AT });
    expect(isPitchDark(cutting)).toBe(true);
    expect(heroDim(cutting, cutting.player).color).toBe(ult.blackout);
    expect(raiderInk(cutting)).toBe(ult.ink);

    for (const stateTime of [KNEEL_AT, FALL_AT]) {
      const game = loosing('redstorm', { stateTime });
      expect(isPitchDark(game)).toBe(false);
      expect(heroDim(game, game.player).color).toBe(ult.dim);
      expect(raiderInk(game)).toBeNull();
    }
  });

  it('goes black as the thunderbolt strikes Thunder Master, and no longer once it runs over the floor', () => {
    expect(isPitchDark(loosing('thundermaster', { stateTime: DARK_AT }))).toBe(true);
    expect(isPitchDark(loosing('thundermaster', { stateTime: DARK_AT - 1 }))).toBe(false);
    expect(isPitchDark(loosing('thundermaster', { stateTime: WRATH_AT }))).toBe(false);
  });

  it("goes black as Night Viper's storm of cuts closes, until the great cross", () => {
    expect(isPitchDark(loosing('nightviper', { stateTime: BLADES_DARK_AT }))).toBe(true);
    expect(isPitchDark(loosing('nightviper', { stateTime: BLADES_DARK_AT - 1 }))).toBe(false);
    expect(isPitchDark(loosing('nightviper', { stateTime: GREAT_CROSS_AT }))).toBe(false);
  });

  it("goes black as Blue Tiger's cyclone turns, until it goes up in the blast", () => {
    expect(isPitchDark(loosing('bluetiger', { stateTime: CYCLONE_DARK_AT }))).toBe(true);
    expect(isPitchDark(loosing('bluetiger', { stateTime: CYCLONE_DARK_AT - 1 }))).toBe(false);
    expect(isPitchDark(loosing('bluetiger', { stateTime: BLAST_AT }))).toBe(false);
  });

  it('is only the tree, the moon and the fighters while Blossom Ronin stands still, the raiders dark shapes', () => {
    const { ink } = HERO_THEMES.blossomronin.ult;
    expect(isPitchDark(loosing('blossomronin', { stateTime: STILL_AT - 1 }))).toBe(false);
    expect(isPitchDark(loosing('blossomronin', { stateTime: STILL_AT }))).toBe(true);
    expect(raiderInk(loosing('blossomronin', { stateTime: STILL_AT }))).toBe(ink);
    expect(isPitchDark(loosing('blossomronin', { stateTime: LAND_ALL_AT }))).toBe(false);
  });

  it('leaves the raiders their own colours in every other black', () => {
    expect(raiderInk(loosing('thundermaster', { stateTime: DARK_AT }))).toBeNull();
    expect(raiderInk(loosing('breakspin', { stateTime: LAND_AT }))).toBeNull();
    expect(raiderInk(loosing('moss'))).toBeNull();
  });

  it('never goes pitch black for a hero with no night of their own, or with no ultimate loose', () => {
    const moss = loosing('moss', { ultFreeze: 20 });
    expect(nightOf(moss, moss.player)).toBeNull();
    expect(heroDim(moss, moss.player).alpha).toBe(0.6);
    expect(isPitchDark(moss)).toBe(false);
    expect(isPitchDark(loosing('breakspin', { state: 'idle' }))).toBe(false);
  });
});
