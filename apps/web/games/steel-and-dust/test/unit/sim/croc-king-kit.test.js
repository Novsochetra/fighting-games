import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { CROC_KING_KIT } from '../../../src/data/enemies/boss-kits/croc-king.js';
import { thinkKitBoss } from '../../../src/sim/brains/enemy/boss-kit.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { createPlayingGame } from '../../support/test-game.js';

const originalRandom = Math.random;
const TONLE_SAP = 12;

function crocAt(distance, { share = 1 } = {}) {
  const game = createPlayingGame();
  game.missionIndex = TONLE_SAP;
  game.player.x = 120;
  spawnEnemy(game, 'crocKing', 1);
  const croc = game.fighters.find((fighter) => fighter.kind === 'crocKing');
  Object.assign(croc, { entering: false, x: 120 + distance, facing: -1 });
  croc.ai.cooldown = 0;
  croc.hp = share * croc.maxHp;

  return { game, croc };
}

const think = (game, croc) =>
  thinkKitBoss(game, croc, { kit: CROC_KING_KIT, distance: Math.abs(croc.x - game.player.x) });

describe("the Crocodile King's kit", () => {
  beforeEach(() => {
    Math.random = () => 0;
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('bites or slams a hero on the ground within his reach', () => {
    const { game, croc } = crocAt(50);
    think(game, croc);

    expect(CROC_KING_KIT.close.moves).toContain(croc.move.id);
  });

  it('whips his tail at a hero who jumps him, and only at one in the air', () => {
    const jumping = crocAt(70);
    jumping.game.player.airborne = true;
    think(jumping.game, jumping.croc);
    expect(jumping.croc.move.id).toBe('tailWhip');

    const standing = crocAt(70);
    think(standing.game, standing.croc);
    expect(standing.croc.move?.id).not.toBe('tailWhip');
  });

  it('rushes a hero standing off just past his bite, never leaving him unthreatened', () => {
    const { game, croc } = crocAt(70);
    think(game, croc);

    expect(croc.move.id).toBe('jawsRush');
  });

  it('rushes a hero with the length of the raft between them', () => {
    const { game, croc } = crocAt(150);
    think(game, croc);

    expect(croc.move.id).toBe('jawsRush');
  });

  it('death-rolls below 40% on his own road', () => {
    const { game, croc } = crocAt(150, { share: 0.36 });
    think(game, croc);

    expect(croc.move.id).toBe('deathRoll');
  });

  it('rushes twice running below half health', () => {
    const { game, croc } = crocAt(150, { share: 0.45 });
    think(game, croc);

    expect(croc.move.id).toBe('jawsRush');
    expect(croc.ai.kit.chain).toEqual({ move: 'jawsRush', left: 1 });
  });
});
