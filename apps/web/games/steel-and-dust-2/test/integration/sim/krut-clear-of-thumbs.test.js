import { describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../src/config.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { updateChests } from '../../../src/sim/items/loot-chest.js';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { releaseLoot } from '../../../src/sim/items/held-loot.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { krutArena, playWhile } from '../../support/krut-arena.js';

// a phone's buttons lie over this much of the right side of his court
const BUTTONS = 110;

const mission = MISSIONS.findIndex(({ theme }) => theme === 'preahKhan');
const { zones } = MISSIONS[mission];
const court = zones.at(-1);
const FREE = VIEW_WIDTH - BUTTONS;
const COURT = { mission, zone: zones.length - 1, left: court.left };

// the outer sides of its feet, off its middle (pk-chest.png)
const CHEST_FEET = [-15, 14];

function chestFor(hero) {
  const { game, krut } = krutArena({ ...COURT, hero });
  knockOut(game, krut, 1);
  releaseLoot(game, krut);
  const [chest] = game.chests;
  for (let i = 0; i < 200 && chest.landedAt === null; i++) {
    updateChests(game);
  }

  return { game, chest };
}

describe('what Krut brings down on his court', () => {
  it('stoops short of the buttons of a phone on a hero who stands under them', () => {
    const arena = krutArena({ ...COURT, hero: FREE + 60 });
    const { game, krut } = arena;
    game.player.invincible = 9999;
    startMove(game, krut, 'krutStoop');
    playWhile(arena, () => krut.move, { most: 400 });

    expect(krut.ai.stoopAt).toBeCloseTo(court.left + FREE, 0);
    expect(krut.x).toBeLessThan(court.left + FREE + 1);
  });

  it.each([60, FREE + 60])('brings his chest up clear of them, the hero at %i px in', (hero) => {
    const { chest } = chestFor(hero);

    expect(chest.landedAt).not.toBeNull();
    expect(chest.x).toBeLessThanOrEqual(court.left + FREE);
    expect(chest.x).toBeGreaterThan(court.left);
  });

  // Bug: with the hero in the right part of the court a foot of it hung over the end of the paving
  it('sets both feet of it on one floor, wherever the hero stands', () => {
    for (let hero = 16; hero < VIEW_WIDTH - 16; hero += 8) {
      const { game, chest } = chestFor(hero);
      const underFeet = CHEST_FEET.map((foot) => groundAt(game.terrain, chest.x + foot));

      expect(underFeet, `the hero ${hero} px in`).toEqual([chest.y, chest.y]);
      expect(chest.x).toBeLessThanOrEqual(court.left + FREE);
    }
  });
});
