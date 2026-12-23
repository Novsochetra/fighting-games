import { afterEach, describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../../src/config.js';
import { farBank, tryVault, vaultAcross } from '../../../../src/sim/brains/enemy/vault.js';
import { spawnRaiderAt } from '../../../../src/sim/stage/spawn-enemy.js';
import { buildTerrain, createTerrainGame } from '../../../support/terrain-game.js';
import { runTicks } from '../../../support/test-game.js';

const originalRandom = Math.random;
// a breach 80 wide with two broken columns standing in it, then a dry pit 48 deep, and a small sag
const ROAD = {
  length: 1600,
  moats: [[600, 680]],
  platforms: [
    { at: 612, width: 16, rise: 0, kind: 'log' },
    { at: 640, width: 16, rise: 0, kind: 'log' },
  ],
  ground: [
    [0, 0],
    [900, 0],
    [900, -48],
    [964, -48],
    [964, 0],
    [1200, 0],
    [1200, -16],
    [1240, -16],
    [1240, 0],
  ],
};
const TERRAIN = buildTerrain(ROAD);
const at = (x) => ({ x, y: GROUND_Y });

function vaulterAt(x, hero, fields = {}) {
  const game = createTerrainGame(ROAD);
  const left = Math.max(0, x - 190);
  Object.assign(game, { arena: { left, right: left + 384 }, crates: [] });
  Object.assign(game.player, { x: hero, y: GROUND_Y });
  const raider = spawnRaiderAt(game, 'vaulter', { x, y: GROUND_Y });
  Object.assign(raider, { state: 'walk', walkDirection: 1, ...fields });

  return { game, raider };
}

const think = (game, raider) =>
  tryVault(game, raider, { distance: Math.abs(game.player.x - raider.x), playerDown: false });

afterEach(() => {
  Math.random = originalRandom;
});

describe('the far bank of a gap', () => {
  it('is past the whole breach, not on the columns standing in it, from either side', () => {
    expect(farBank(TERRAIN, at(590), 1)).toBeCloseTo(694, -1);
    expect(farBank(TERRAIN, at(690), -1)).toBeCloseTo(586, -1);
  });

  it('is there over a dry pit too, where a span has dropped', () => {
    expect(farBank(TERRAIN, at(890), 1)).toBeCloseTo(978, -1);
  });

  it('is nowhere on level road, over a sag, or from too far back', () => {
    expect(farBank(TERRAIN, at(400), 1)).toBeNull();
    expect(farBank(TERRAIN, at(1190), 1)).toBeNull();
    expect(farBank(TERRAIN, at(570), 1)).toBeNull();
  });
});

describe('a Pole Vaulter at a gap', () => {
  it('goes over it on his pole to a hero beyond', () => {
    const { game, raider } = vaulterAt(592, 740);

    expect(vaultAcross(game, raider, 740)).toBe(true);
    expect(raider.move.id).toBe('poleHop');
    expect(raider.ai.vaultTo.x).toBeGreaterThan(684);
  });

  it('stays at the lip when the hero is not past it, and when he is backing off', () => {
    expect(vaultAcross(...Object.values(vaulterAt(592, 640)), 640)).toBe(false);
    const { game, raider } = vaulterAt(592, 740, { walkDirection: -1 });

    expect(vaultAcross(game, raider, 740)).toBe(false);
  });

  it('lands on the far bank on his feet, dry', () => {
    const { game, raider } = vaulterAt(592, 740);
    vaultAcross(game, raider, 740);
    runTicks(game, 50);

    expect(raider.state).not.toBe('ko');
    expect(raider.airborne).toBe(false);
    expect(raider.y).toBe(GROUND_Y);
    expect(raider.x).toBeGreaterThan(680);
  });
});

describe('a Pole Vaulter and a hero who comes close', () => {
  it('is gone over his head, to land well past him', () => {
    Math.random = () => 0;
    const { game, raider } = vaulterAt(424, 400);
    expect(think(game, raider)).toBe(true);
    expect(raider.move.id).toBe('poleHop');
    expect(raider.facing).toBe(-1);

    Math.random = () => 0.5;
    runTicks(game, 45);
    expect(raider.x).toBeLessThan(400 - 60);
    expect(raider.x).toBeGreaterThan(400 - 80);
  });

  it('goes back over a breach when there is one behind him', () => {
    Math.random = () => 0;
    const { game, raider } = vaulterAt(710, 730, { facing: 1 });
    think(game, raider);

    expect(raider.ai.vaultTo.x).toBeLessThan(600);
  });

  it('backs off along the road where there is no room past the hero', () => {
    Math.random = () => 0;
    const { game, raider } = vaulterAt(60, 40);
    think(game, raider);

    expect(raider.ai.vaultTo.x).toBeGreaterThan(120);
  });

  it('does not vault again at once, nor every time he could', () => {
    Math.random = () => 0;
    const { game, raider } = vaulterAt(424, 400);
    think(game, raider);
    expect(think(game, raider)).toBe(false);

    const second = vaulterAt(424, 400);
    Math.random = () => 0.5;
    expect(think(second.game, second.raider)).toBe(false);
  });
});

describe('a Pole Vaulter further off', () => {
  it('drops in on the hero when it is his turn, his landing marked on the floor', () => {
    Math.random = () => 0;
    const { game, raider } = vaulterAt(500, 400, { hasToken: true });
    raider.ai.cooldown = 0;
    expect(think(game, raider)).toBe(true);
    expect(raider.move.id).toBe('vaultIn');

    Math.random = () => 0.5;
    runTicks(game, 14);
    const mark = game.projectiles.find(({ kind }) => kind === 'pounceMark');
    expect(mark.x).toBeCloseTo(game.player.x, -1);
    expect(mark.life).toBeGreaterThanOrEqual(30);
  });

  it('waits for his turn, and for a hero on his own level', () => {
    Math.random = () => 0;
    const { game, raider } = vaulterAt(500, 400);
    expect(think(game, raider)).toBe(false);

    Object.assign(raider, { hasToken: true });
    raider.ai.cooldown = 0;
    game.player.y -= 40;
    expect(think(game, raider)).toBe(false);
  });
});
