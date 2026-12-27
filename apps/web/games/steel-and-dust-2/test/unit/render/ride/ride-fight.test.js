import { describe, expect, it, vi } from 'vitest';
import { drawInFront } from '../../../../src/render/draw-in-front.js';
import {
  drawFightOver,
  fightersAboard,
  gameAboard,
  sceneWithoutFight,
} from '../../../../src/render/ride/ride-fight.js';

vi.mock('../../../../src/render/draw-in-front.js', () => ({ drawInFront: vi.fn() }));

const hero = { side: 'player' };
const raider = { side: 'enemy', onRide: true };
const boss = { side: 'enemy' };

describe('who is drawn on a ride deck', () => {
  it('is the heroes and the raiders who came aboard, never one who waits in the zone ahead', () => {
    expect(fightersAboard({ fighters: [hero, raider, boss] }, {})).toEqual([hero, raider]);
  });

  it('is a raider over its end too, but not one who has yet to set off', () => {
    const leaping = { side: 'enemy', name: 'leaping' };
    const boarders = [
      { wait: 0, raider: leaping },
      { wait: 9, raider: { side: 'enemy' } },
    ];

    expect(fightersAboard({ fighters: [hero] }, { boarders })).toEqual([hero, leaping]);
  });
});

describe('the loot about as a ride goes', () => {
  const game = { fighters: [hero, boss], loot: [1], chests: [2], tickCount: 7 };

  it('is left to the band of the zone it lies in', () => {
    expect(gameAboard(game, {})).toEqual({ fighters: [hero], loot: [], chests: [], tickCount: 7 });
  });

  it('is drawn with the deck where a fight left it there', () => {
    expect(gameAboard(game, { fights: [] })).toEqual({ ...game, fighters: [hero] });
  });
});

describe("a fight's blows on a ride", () => {
  const game = { particles: [1], projectiles: [2], floaters: [3], loot: [4], tickCount: 7 };

  it('are left out of the zones that scroll past, as they are drawn with the deck', () => {
    const road = sceneWithoutFight({ game, theme: 'cave' }, { fights: [] });

    expect(road).toMatchObject({ theme: 'cave', game: { tickCount: 7, particles: [], loot: [] } });
    expect(game.particles).toEqual([1]);
  });

  it('are laid over the deck, on a ride that fights only', () => {
    const plain = { game };
    expect(sceneWithoutFight(plain, {})).toBe(plain);

    drawFightOver({}, { game, view: {}, ride: {} });
    expect(drawInFront).not.toHaveBeenCalled();

    drawFightOver({}, { game, view: {}, ride: { fights: [] } });
    expect(drawInFront).toHaveBeenCalledTimes(1);
  });
});
