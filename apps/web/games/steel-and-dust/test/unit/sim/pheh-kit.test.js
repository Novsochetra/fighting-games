import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { PHEH_KIT } from '../../../src/data/enemies/boss-kits/pheh.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { thinkKitBoss } from '../../../src/sim/brains/enemy/boss-kit.js';
import { playMoveCues } from '../../../src/sim/bosses/move-cues.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { createPlayingGame } from '../../support/test-game.js';

const originalRandom = Math.random;
const CITADEL = MISSIONS.findIndex((mission) => mission.theme === 'banteaySrei');

function kingAt(distance, { missionIndex = CITADEL, share = 1 } = {}) {
  const game = createPlayingGame();
  game.missionIndex = missionIndex;
  game.player.x = 120;

  spawnEnemy(game, 'pheh', 1);
  const king = game.fighters.find((fighter) => fighter.kind === 'pheh');
  Object.assign(king, { entering: false, x: 120 + distance, facing: -1 });
  king.ai.cooldown = 0;
  king.hp = share * king.maxHp;

  game.stage.spawnQueue = [];

  return { game, king };
}

const think = (game, king) =>
  thinkKitBoss(game, king, { kit: PHEH_KIT, distance: Math.abs(king.x - game.player.x) });

function strike(game, king, move) {
  startMove(game, king, move);
  playMoveCues(game, king, king.move, king.move.startup);
}

describe("the Ash King's kit", () => {
  beforeEach(() => {
    Math.random = () => 0;
  });

  afterEach(() => {
    Math.random = originalRandom;
  });

  it("is the last road's own boss", () => {
    expect(MISSIONS[CITADEL].boss).toBe('pheh');
    expect(CITADEL).toBe(MISSIONS.length - 1);
  });

  it('cuts at a hero near him, rolls at one further off, then shoots and lobs fire pots', () => {
    const near = kingAt(30);

    think(near.game, near.king);

    expect(['swipe', 'emberCleave']).toContain(near.king.move.id);

    const far = kingAt(200);

    think(far.game, far.king);

    expect(far.king.move.id).toBe('crescentDash');

    const shooting = kingAt(200);
    shooting.king.ai.kit = { readyAt: { crescentDash: 1e9 }, ultReadyAt: 0, chain: null };

    think(shooting.game, shooting.king);

    expect(shooting.king.move.id).toBe('crossbowBolt');

    const waiting = kingAt(200);
    const spent = { crescentDash: 1e9, crossbowBolt: 1e9 };
    waiting.king.ai.kit = { readyAt: spent, ultReadyAt: 0, chain: null };

    think(waiting.game, waiting.king);

    expect(waiting.king.move.id).toBe('firePot');
  });

  it('beats his war drum the moment he falls under half health, then drags fire with every dash', () => {
    const { game, king } = kingAt(200, { share: 0.47 });

    think(game, king);

    expect(king.move.id).toBe('warDrum');

    Object.assign(king, { state: 'idle', move: null });
    think(game, king);

    expect(king.move.id).toBe('fireLine');
  });

  it('leaps at the hero in place of the crossbow below half health', () => {
    const { game, king } = kingAt(200, { share: 0.47 });
    king.ai.kit = { readyAt: { crescentDash: 1e9 }, ultReadyAt: 0, chain: null, opened: true };

    think(game, king);

    expect(king.move.id).toBe('burningLeap');
  });

  it('throws his fire pots three at a time below half health', () => {
    const { game, king } = kingAt(200, { share: 0.47 });
    const spent = { crescentDash: 1e9, crossbowBolt: 1e9 };
    king.ai.kit = { readyAt: spent, ultReadyAt: 0, chain: null, opened: true };

    think(game, king);

    expect(king.move.id).toBe('firePot');
    expect(king.ai.kit.chain).toEqual({ move: 'firePot', left: 2 });
  });

  it('calls the Ash Tempest below 40% on his own road, and never as a mid-boss', () => {
    const own = kingAt(150, { share: 0.37 });
    own.king.ai.kit = { readyAt: {}, ultReadyAt: 0, chain: null, opened: true };

    think(own.game, own.king);

    expect(own.king.move.id).toBe('ashTempest');

    const other = kingAt(150, { missionIndex: 0, share: 0.37 });
    other.king.ai.kit = { readyAt: {}, ultReadyAt: 0, chain: null, opened: true };

    think(other.game, other.king);

    expect(other.king.move.id).not.toBe('ashTempest');
  });
});

describe("the Ash King's moves", () => {
  it('lob a fire pot at the hero', () => {
    const { game, king } = kingAt(160);

    strike(game, king, 'firePot');

    expect(game.projectiles.map((shot) => shot.kind)).toEqual(['slagPot']);
  });

  it('lay a line of fire along the paving ahead of his dash, and before his tempest', () => {
    const dash = kingAt(200);

    strike(dash.game, dash.king, 'fireLine');

    const line = dash.game.projectiles.filter((shot) => shot.kind === 'blaze');

    expect(line).toHaveLength(5);
    expect(line.every((blaze) => blaze.x < dash.king.x)).toBe(true);

    const tempest = kingAt(200);

    strike(tempest.game, tempest.king, 'ashTempest');

    expect(tempest.game.projectiles.filter((shot) => shot.kind === 'blaze')).toHaveLength(7);
  });

  it('cleave the paving alight where his axe lands', () => {
    const { game, king } = kingAt(40);

    strike(game, king, 'emberCleave');

    expect(game.projectiles.filter((shot) => shot.kind === 'blaze')).toHaveLength(2);
  });

  it('spring at the spot the hero stands on, his landing marked there', () => {
    const { game, king } = kingAt(160);

    startMove(game, king, 'burningLeap');
    playMoveCues(game, king, king.move, king.move.leapAt);

    expect(king.airborne).toBe(true);
    expect(king.vx).toBeLessThan(0);
    expect(game.projectiles.some((shot) => shot.kind === 'pounceMark')).toBe(true);
  });

  it('beat the war drum for three raiders from both sides', () => {
    const { game, king } = kingAt(160);

    strike(game, king, 'warDrum');

    expect(game.stage.spawnQueue.map((raider) => raider.side)).toEqual([-1, 1, -1]);
  });
});
