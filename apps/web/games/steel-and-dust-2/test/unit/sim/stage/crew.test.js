import { describe, expect, it } from 'vitest';
import { RIVER_CREW } from '../../../../src/data/missions/specs/25-neak-pean-crew.js';
import { joinCrew, claimLeap } from '../../../../src/sim/stage/crew.js';
import { standing } from '../../../support/river-crew.js';

const DIVER = { dives: true };

describe('the divers of the river crew', () => {
  it('never leave together', () => {
    const { game } = standing('causeway', 640);
    game.tickCount = 500;

    expect(claimLeap(game, DIVER)).toBe(true);
    expect(claimLeap(game, DIVER)).toBe(false);

    game.tickCount += RIVER_CREW.divesApart - 1;
    expect(claimLeap(game, DIVER)).toBe(false);

    game.tickCount += 1;
    expect(claimLeap(game, DIVER)).toBe(true);
  });

  it('leaves everyone else to leap when he likes', () => {
    const { game } = standing('causeway', 640);
    claimLeap(game, DIVER);

    expect(claimLeap(game, { dives: false })).toBe(true);
  });

  it('gives a poler of this road his own timing of the vault', () => {
    const { game, putAt } = standing('causeway', 640);
    const poler = putAt('poler', 700);
    joinCrew(game, poler);

    expect(poler.timelines.poleVault.frameAt[6]).toBe(40);
  });
});
