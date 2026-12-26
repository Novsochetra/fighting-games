import { describe, expect, it } from 'vitest';
import { RIVER_CREW } from '../../../../src/data/missions/specs/25-neak-pean-crew.js';
import { tryFlank } from '../../../../src/sim/brains/enemy/flank.js';
import { besideHero, standing } from '../../../support/river-crew.js';

const { from, every } = RIVER_CREW.flanks;
const HERO = 640;

function crew(...places) {
  const scene = standing('causeway', HERO);
  scene.game.tickCount = 1000;

  return { game: scene.game, raiders: besideHero(scene, HERO, places) };
}

describe('a crew that stands all on one side of the hero', () => {
  it('sends a light one over him to the other', () => {
    const { game, raiders } = crew(['oarsman', 40], ['diver', 66]);
    const [, diver] = raiders;

    expect(tryFlank(game, diver)).toBe(true);
    expect(diver).toMatchObject({ airborne: true, state: 'air' });
    expect(diver.vx).toBeLessThan(0);
  });

  it('sends one at a time, and none who stands first, carries a board or is too far', () => {
    const { game, raiders } = crew(
      ['oarsman', 40],
      ['prow', 60],
      ['diver', from + 10],
      ['poler', 76],
      ['poler', 80],
    );

    expect(raiders.map((raider) => tryFlank(game, raider))).toEqual([
      false,
      false,
      false,
      true,
      false,
    ]);
  });

  it('sends another once a while has passed', () => {
    const { game, raiders } = crew(['oarsman', 40], ['diver', 50], ['poler', 60], ['poler', 70]);
    const [, diver, poler] = raiders;
    tryFlank(game, diver);
    game.tickCount += every;
    expect(tryFlank(game, poler)).toBe(false);
    game.tickCount += 1;
    expect(tryFlank(game, poler)).toBe(true);
  });

  it('sends one sooner who has no room behind him', () => {
    const { game, raiders } = crew(['oarsman', 40], ['diver', 66], ['poler', -50]);
    const [, diver] = raiders;
    expect(tryFlank(game, diver)).toBe(false);
    diver.ai.barred = 1;
    expect(tryFlank(game, diver)).toBe(true);
  });
});
