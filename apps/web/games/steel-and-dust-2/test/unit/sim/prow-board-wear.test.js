import { afterEach, describe, expect, it, vi } from 'vitest';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { blockHit } from '../../../src/sim/combat/block-hit.js';
import { blocksHit } from '../../../src/sim/combat/guard.js';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { enemyAnimation } from '../../../src/sim/enemy-animation.js';
import { thinkMelee } from '../../../src/sim/brains/enemy/melee.js';
import { spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { createPlayingGame, runTicks } from '../../support/test-game.js';

// a Prow Bearer facing a hero whose light blows meet his board `up` over its foot
function struck({ times = 1, up = 18, kind = 'prow' } = {}) {
  const game = createPlayingGame();
  const sounds = [];
  game.io.sfx = (key) => sounds.push(key);

  const { player } = game;
  const raider = spawnRaiderAt(game, kind, { x: player.x + 26, y: player.y });
  for (let i = 0; i < times; i++) {
    blockHit(game, {
      attacker: player,
      target: raider,
      move: { damage: 7 },
      x: raider.x - 6,
      y: raider.y - up,
    });
  }

  return { game, raider, sounds };
}

const impactOf = (game) => game.effects.find((effect) => effect.kind === 'impact');

describe('a light blow on the bow board', () => {
  it('sparks where the blade meets the board, high or low', () => {
    const low = struck({ up: 6 });
    const high = struck({ up: 26 });

    expect(low.raider.y - impactOf(low.game).y).toBeCloseTo(6);
    expect(high.raider.y - impactOf(high.game).y).toBeCloseTo(26);
    expect(low.raider.x - impactOf(low.game).x).toBeGreaterThan(14);
  });

  it('sparks at the foot of it under a low swing, and at its top under a high one', () => {
    const heights = ['L1', 'L2'].map((moveId) => {
      const game = createPlayingGame();
      const { player } = game;
      const raider = spawnRaiderAt(game, 'prow', { x: player.x + 24, y: player.y });
      raider.ai.cooldown = 9999;
      startMove(game, player, moveId);
      for (let tick = 0; tick < 20 && !raider.boardHits; tick++) {
        runTicks(game, 1);
      }

      return raider.y - impactOf(game).y;
    });

    expect(heights[0]).toBeLessThan(10);
    expect(heights[1]).toBeGreaterThan(26);
  });

  it('has its word over the board, clear of both heads', () => {
    const { game, raider } = struck();
    const word = game.floaters.find(({ text }) => text === 'block');

    expect(raider.y - word.y).toBeGreaterThanOrEqual(42);
  });

  it('leaves an iron shield as it was: a spark at the hand, no wear', () => {
    const { game, raider } = struck({ kind: 'shield', times: 8, up: 4 });

    expect(raider.y - impactOf(game).y).toBeCloseTo(20 * raider.scale);
    expect(raider.boardHits).toBeUndefined();
    expect(raider.state).not.toBe('hurt');
  });
});

describe('the bow board under blow after blow', () => {
  it('cracks, splits, and breaks on the sixth', () => {
    const states = [1, 2, 4, 5, 6].map((times) => struck({ times }));

    expect(states.map(({ raider }) => raider.boardHits)).toEqual([1, 2, 4, 5, 0]);
    expect(states.map(({ raider }) => raider.state === 'hurt')).toEqual([
      false,
      false,
      false,
      false,
      true,
    ]);
    expect(states[1].sounds).toContain('boardCrack');
    expect(states[4].sounds).toContain('break');
    expect(states[4].game.floaters.map(({ text }) => text)).toEqual(['guard break!']);
  });
});

describe('the Prow Bearer once his board has broken', () => {
  afterEach(() => {
    vi.restoreAllMocks();
  });

  const drawn = (raider) => enemyAnimation(raider, ENEMY_SPRITES.prow);
  const pieces = ({ effects }) =>
    effects.filter(({ kind }) => kind === 'gear').map(({ piece }) => piece);

  it('sees its two halves fly, and reels before he takes the paddle in both hands', () => {
    const { game, raider } = struck({ times: 6 });

    expect(pieces(game)).toEqual(['halfHigh', 'halfLow']);
    expect(drawn(raider)).toEqual(['reel', 0]);
    raider.animTime += 12;
    expect(drawn(raider)).toEqual(['reel', 1]);
    raider.animTime += 12;
    expect(drawn(raider)[0]).toBe('bare-hurt');
  });

  it('stands, walks, swings and gets up without it', () => {
    const { raider } = struck({ times: 6 });
    const strips = ['idle', 'walk', 'getup', 'juggle'].map(
      (state) => drawn(Object.assign(raider, { state }))[0],
    );

    expect(strips).toEqual(['bare-idle', 'bare-walk', 'bare-getup', 'dead']);
  });

  it('has no guard left and no charge, only his swing', () => {
    const { game, raider } = struck({ times: 6 });
    Object.assign(raider, { state: 'idle', hasToken: true });
    raider.ai.cooldown = 0;
    vi.spyOn(Math, 'random').mockReturnValue(0);

    const { player } = game;
    expect(blocksHit(player, raider, { damage: 7 })).toBe(false);
    thinkMelee(game, raider, { distance: 60, playerDown: false });
    expect(raider.move).toBeFalsy();
    thinkMelee(game, raider, { distance: 30, playerDown: false });
    expect(raider.move.id).toBe('prowSwing');
  });

  it('lets go of his paddle alone when he is knocked out', () => {
    const { game, raider } = struck({ times: 6 });
    game.effects.length = 0;

    knockOut(game, raider, 1);

    expect(pieces(game)).toEqual(['oar']);
  });

  it('leaves the next Prow Bearer his board', () => {
    const { game } = struck({ times: 6 });
    const next = spawnRaiderAt(game, 'prow', { x: game.player.x + 60, y: game.player.y });

    expect(blocksHit(game.player, next, { damage: 7 })).toBe(true);
  });
});
