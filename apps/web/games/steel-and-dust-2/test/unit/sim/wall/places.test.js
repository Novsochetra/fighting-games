import { describe, expect, it } from 'vitest';
import { homeOf, sleeperNear, wakeSoldier } from '../../../../src/sim/wall/places.js';
import { createWallGame } from '../../../support/wall-game.js';

const WALL = [
  { kind: 'stonespear', ahead: 60 },
  { kind: 'stonespear', ahead: 140 },
  { kind: 'stoneshield', ahead: 100, facing: -1 },
  { kind: 'stonedrum', ahead: 3000 },
];

describe('waking a soldier of the wall', () => {
  it('picks the nearest carving of the kind asked for', () => {
    const { game } = createWallGame(WALL);
    const { x } = game.player;

    expect(sleeperNear(game, { kind: 'stonespear', x: x + 130 }).x).toBe(x + 140);
    expect(wakeSoldier(game, { kind: 'stonespear' })).toMatchObject({
      kind: 'stonespear',
      x: x + 60,
    });
    expect(wakeSoldier(game, { kind: 'stonespear' }).x).toBe(x + 140);
    expect(wakeSoldier(game, { kind: 'stonespear' })).toBeNull();
  });

  it('takes any kind when none is named, and turns him as his carving is', () => {
    const { game } = createWallGame(WALL);
    const soldier = wakeSoldier(game, { near: game.player.x + 105 });

    expect(soldier).toMatchObject({ kind: 'stoneshield', facing: -1, state: 'waking' });
    expect(game.fighters).toContain(soldier);
    expect(soldier.home).toMatchObject({ state: 'waking', soldier });
  });

  it('leaves alone what nobody can see', () => {
    const { game } = createWallGame(WALL);

    expect(wakeSoldier(game, { kind: 'stonedrum' })).toBeNull();
  });

  it('wakes nobody on a road without a carved wall', () => {
    const { game } = createWallGame();

    expect(wakeSoldier(game)).toBeNull();
  });
});

describe("a soldier's home", () => {
  it('is his own place, or an empty one of his kind for one who came by boat', () => {
    const { game } = createWallGame(WALL);
    const [near] = game.wallPlaces;
    const guest = { kind: 'stonespear', x: near.x };

    expect(homeOf(game, guest)).toBeNull();
    near.state = 'empty';
    expect(homeOf(game, guest)).toBe(near);
    expect(homeOf(game, { ...guest, home: game.wallPlaces[1] })).toBe(game.wallPlaces[1]);
  });
});
