import { expect, it } from 'vitest';
import { BOMBS, CHARGE, CRUSH, HAMMER } from '../../../src/data/enemies/siege-brute-beats.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { arena, duelWithSiegeBrute, heal } from '../../support/siege-brute-duel.js';
import { stand } from '../../support/ride-game.js';
import { runTicks } from '../../support/test-game.js';

const AFTER = 40;

// thin rings drawn by code stood round every hero he struck, over his painted fire
it.each([
  ['siegeHammer', HAMMER.over],
  ['siegeGun', 130],
  ['siegeCharge', CHARGE.over],
  ['siegeBombs', BOMBS.over],
  ['siegeCrush', CRUSH.over],
])('draws no ring round the hero when %s strikes', (move, ticks) => {
  const game = duelWithSiegeBrute();
  heal(game);
  game.boss.x = arena + 290;
  stand(game, game.player, arena + 200);
  startMove(game, game.boss, move);
  let lowest = game.player.hp;
  const rings = [];
  for (let i = 0; i < ticks + AFTER; i++) {
    runTicks(game, 1);
    lowest = Math.min(lowest, game.player.hp);
    rings.push(...game.effects.filter(({ kind }) => kind === 'ring'));
  }

  expect(lowest).toBeLessThan(game.player.maxHp);
  expect(rings).toEqual([]);
});
