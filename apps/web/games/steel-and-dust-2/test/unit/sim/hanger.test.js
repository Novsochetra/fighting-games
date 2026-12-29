import { describe, expect, it } from 'vitest';
import { tryRopeAway } from '../../../src/sim/brains/enemy/hanger.js';
import { spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { roofOver } from '../../../src/sim/stage/roofs.js';
import { buildTerrain, useTerrain } from '../../support/terrain-game.js';
import { createPlayingGame } from '../../support/test-game.js';

const ROOF = { from: 0, to: 600, bottom: 40 };

function hangerOn(terrain) {
  const game = useTerrain(createPlayingGame(), terrain);
  const hanger = spawnRaiderAt(game, 'hanger', { x: 200, y: game.player.y });

  return { game, hanger };
}

const road = () => buildTerrain({ ground: [[0, 0]] });
const roofed = () => ({ ...road(), ceilings: [ROOF] });

function hurtTwice(game, hanger) {
  hanger.hp -= 5;
  const first = tryRopeAway(game, hanger);
  hanger.hp -= 5;

  return [first, tryRopeAway(game, hanger)];
}

describe('the roof over a floor', () => {
  const terrain = {
    ...roofed(),
    platforms: [{ x: 100, y: 100, width: 80 }],
  };

  it('is the underside next over it, a deck or a block', () => {
    expect(roofOver(terrain, 300, 184)).toBe(40);
    expect(roofOver(terrain, 120, 184)).toBe(108);
    expect(roofOver(terrain, 120, 100)).toBe(40);
  });

  it('is none under the open sky or where there is no room to hang', () => {
    expect(roofOver(terrain, 700, 184)).toBeNull();
    expect(
      roofOver({ ...terrain, platforms: [{ x: 0, y: 140, width: 600 }] }, 300, 184),
    ).toBeNull();
  });
});

describe('a Roof Hanger hurt', () => {
  it('stays for the first blow and goes up his rope after the second', () => {
    const { game, hanger } = hangerOn(roofed());

    expect(hurtTwice(game, hanger)).toEqual([false, true]);
    expect(hanger.move.id).toBe('hangerRopeAway');
    expect(hanger.ropeTop).toBe(ROOF.bottom);
  });

  it('throws himself back where there is no roof', () => {
    const { game, hanger } = hangerOn(road());

    hurtTwice(game, hanger);

    expect(hanger.move.id).toBe('hangerFlip');
    expect(hanger.ropeTop).toBeNull();
  });

  it('keeps fighting with no roof and a drop behind him', () => {
    const { game, hanger } = hangerOn(buildTerrain({ moats: [[220, 420]] }));
    hanger.facing = -1;

    expect(hurtTwice(game, hanger)).toEqual([false, false]);
  });
});
