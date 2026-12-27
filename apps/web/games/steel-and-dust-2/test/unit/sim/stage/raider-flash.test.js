import { describe, expect, it } from 'vitest';
import { ENEMY_TYPES } from '../../../../src/data/enemies/enemy-types.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { spawnEnemy, spawnRaiderAt } from '../../../../src/sim/stage/spawn-enemy.js';
import { createLootGame } from '../../../support/loot-game.js';

const LIT = MISSIONS.findIndex((mission) => mission.raiderFlash);

function onRoad(missionIndex) {
  const { game } = createLootGame();

  return Object.assign(game, { missionIndex });
}

const raiderOn = (missionIndex, kind) =>
  spawnRaiderAt(onRoad(missionIndex), kind, { x: 300, y: 200 });

describe('a road that lights its raiders in a way of its own', () => {
  it('lights whoever is struck there in his own lines, for two ticks a blow, and Krut as Krut is lit', () => {
    const { raiderFlash: flash } = MISSIONS[LIT];

    expect(flash).toMatchObject({ lasts: 2, lit: true });
    expect(raiderOn(LIT, 'knife').def.flash).toBe(flash);
    expect(raiderOn(LIT, 'runner').def.flash).toBe(flash);
    expect(raiderOn(LIT, 'krut').def).toBe(ENEMY_TYPES.krut);
  });

  it('lights one who walks in too', () => {
    const game = onRoad(LIT);
    spawnEnemy(game, 'grunt', 1);

    expect(game.fighters.at(-1).def.flash).toBe(MISSIONS[LIT].raiderFlash);
  });

  it('changes nothing else of him: he wears the sheet he wears on every road', () => {
    expect(raiderOn(LIT, 'knife').def.sprite).toBe(ENEMY_TYPES.knife.sprite);
    expect(raiderOn(0, 'knife').def).toBe(ENEMY_TYPES.knife);
  });
});
