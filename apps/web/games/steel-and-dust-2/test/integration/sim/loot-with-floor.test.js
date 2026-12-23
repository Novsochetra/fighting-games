import { describe, expect, it } from 'vitest';
import { startShaking } from '../../../src/sim/hazards/falling-planks.js';
import { crackSlab } from '../../../src/sim/hazards/slabs.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { tick } from '../../../src/sim/tick.js';
import { clearedZone } from '../../support/beng-mealea-route.js';
import { piece } from '../../support/loot-game.js';
import { stand } from '../../support/ride-game.js';

const SPOTS = [-14, 0, 14];

function coinsOn(scene, deckOf) {
  const { game, zone } = clearedZone(scene);
  const deck = deckOf(game, zone);
  stand(game, game.player, deck.x - 150);
  game.camera.x = deck.x - 192;
  game.loot = SPOTS.map((off) => piece({ x: deck.x + off, y: deck.y, landed: true }));

  return { game, deck };
}

function play(game, ticks) {
  for (let i = 0; i < ticks; i++) {
    game.fighters = [game.player];
    game.stage.spawnQueue = [];
    tick(game);
  }
}

const floors = (game) => game.loot.map(({ x }) => groundAt(game.terrain, x));

describe('coins on a floor that goes', () => {
  it('go down with a weak stone of the roof, onto the floor of the gallery', () => {
    const { game, deck } = coinsOn('roofs', ({ slabs }) => slabs[0]);
    crackSlab(game, deck);
    play(game, 130);

    expect(deck.state).toBe('broken');
    expect(game.loot).toHaveLength(SPOTS.length);
    expect(game.loot.map(({ y }) => y)).toEqual(floors(game));
    expect(Math.min(...floors(game))).toBeGreaterThan(deck.y);
  });

  it('go down with an old span over dry ground', () => {
    const { game, deck } = coinsOn('field', ({ fallingPlanks }, { left }) =>
      fallingPlanks.find(({ x }) => x > left),
    );
    startShaking(game, deck);
    play(game, 190);

    expect(deck.state).toBe('gone');
    expect(game.loot).toHaveLength(SPOTS.length);
    expect(game.loot.map(({ y }) => y)).toEqual(floors(game));
    expect(Math.min(...floors(game))).toBeGreaterThan(deck.y);
  });
});
