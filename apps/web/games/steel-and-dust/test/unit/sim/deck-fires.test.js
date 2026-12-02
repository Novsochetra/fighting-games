import { describe, expect, it } from 'vitest';
import { CAMPFIRE } from '../../../src/data/campfires.js';
import { updateDeckFires } from '../../../src/sim/hazards/deck-fires.js';
import { createChaseGame, raiderOn } from '../../support/lake-game.js';

function burningDeck() {
  const { game, deck } = createChaseGame();
  game.lakeRaid.fires.push({ deck, dx: 60, time: 0, singe: 0 });

  return { game, deck, at: deck.x + 60 };
}

describe('the fire a bomb leaves on a deck', () => {
  it('sets a raider standing in it alight', () => {
    const { game, deck, at } = burningDeck();
    const raider = raiderOn(game, 'grunt', { x: at, y: deck.y });

    updateDeckFires(game);
    const burning = game.summons.some(
      (summon) => summon.kind === 'burn' && summon.target === raider,
    );
    expect(burning).toBe(true);
  });

  it('singes the hero who walks into it, then not again until a while has passed', () => {
    const { game, at } = burningDeck();
    game.player.x = at;
    const hp = game.player.hp;

    updateDeckFires(game);
    const once = game.player.hp;
    expect(once).toBeLessThan(hp);

    Object.assign(game.player, { x: at, invincible: 0, hitstun: 0, state: 'idle' });
    updateDeckFires(game);
    expect(game.player.hp).toBe(once);
    expect(game.lakeRaid.fires[0].singe).toBe(CAMPFIRE.singeEvery - 1);
  });

  it('leaves a fighter beside it alone', () => {
    const { game, at } = burningDeck();
    game.player.x = at + 40;
    const hp = game.player.hp;

    updateDeckFires(game);
    expect(game.player.hp).toBe(hp);
  });
});
