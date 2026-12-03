import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { seededRandom } from '../../support/seeded-random.js';
import { createPlayingGame, runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const TONLE_SAP = 12;

function poolArena({ gap = 150, hp } = {}) {
  const game = createPlayingGame();
  game.missionIndex = TONLE_SAP;
  game.arena = { left: 0, right: 384 };
  game.player.x = 200;
  spawnEnemy(game, 'crocKing', 1);
  const croc = game.boss;
  Object.assign(croc, { entering: false, x: game.player.x + gap, facing: -1 });
  croc.hp = hp ?? croc.maxHp;

  return { game, croc };
}

// plays one move out, with nothing else for him to start, noting each move it turns into
function watch(game, croc, ticks) {
  const moves = [];
  for (let i = 0; i < ticks; i++) {
    runTicks(game, 1);
    croc.ai.cooldown = 9999;
    game.player.hp = game.player.maxHp;
    if (croc.move && moves.at(-1) !== croc.move.id) {
      moves.push(croc.move.id);
    }
  }

  return moves;
}

describe('the Crocodile King in a fight', () => {
  beforeEach(() => {
    Math.random = seededRandom(7);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('crawls in out of his pool, ahead of the hero', () => {
    const game = createPlayingGame();
    game.arena = { left: 0, right: 384 };
    game.player.x = 100;
    spawnEnemy(game, 'crocKing', -1);

    expect(game.boss.x).toBeGreaterThan(game.player.x);
    expect(game.boss.facing).toBe(-1);
  });

  it('is left dazed at the edge of the raft when his rush misses, with nothing knocked loose', () => {
    const { game, croc } = poolArena();
    game.player.invincible = 9999;
    startMove(game, croc, 'jawsRush');
    const moves = watch(game, croc, 220);

    expect(moves.slice(0, 2)).toEqual(['jawsRush', 'crocDazed']);
    expect(game.projectiles.filter((shot) => shot.kind === 'bamboo')).toEqual([]);
  });

  it('is not dazed when his rush runs the hero down first', () => {
    const { game, croc } = poolArena();
    startMove(game, croc, 'jawsRush');

    expect(watch(game, croc, 220)).not.toContain('crocDazed');
  });

  it('rolls along the raft there, back and there again, each faster, then lies dazed', () => {
    const { game, croc } = poolArena({ hp: 100 });
    game.player.invincible = 9999;
    startMove(game, croc, 'deathRoll');

    expect(watch(game, croc, 600).slice(0, 4)).toEqual([
      'deathRoll',
      'deathRollBack',
      'deathRollLast',
      'crocDazedLong',
    ]);
  });

  it('circles the stars of a daze over his head, not over his back', () => {
    const { game, croc } = poolArena({ gap: 60 });
    startMove(game, croc, 'crocDazed');
    runTicks(game, 2);
    const stars = game.summons.find((summon) => summon.sprite === 'stars');
    const head = croc.x + croc.facing * croc.def.head.ahead * croc.scale;

    expect(Math.abs(stars.x - head)).toBeLessThan(4);
  });

  it('swats a hero who jumps him out of the air with his tail', () => {
    const { game, croc } = poolArena({ gap: 20 });
    Object.assign(game.player, { airborne: true, y: game.player.y - 24, vy: -1, state: 'air' });
    startMove(game, croc, 'tailWhip');
    let launched = false;
    for (let i = 0; i < 40; i++) {
      runTicks(game, 1);
      launched ||= game.player.state === 'juggle';
    }

    expect(launched).toBe(true);
  });

  it('keeps his whole length on the screen, snout and tail, wherever he rushes or rolls', () => {
    const { game, croc } = poolArena({ hp: 100 });
    game.player.invincible = 9999;
    const half = croc.def.halfWidth * croc.scale;
    let furthest = 0;
    for (const move of ['jawsRush', 'deathRoll']) {
      startMove(game, croc, move);
      for (let i = 0; i < 400; i++) {
        runTicks(game, 1);
        furthest = Math.max(
          furthest,
          game.arena.left - (croc.x - half),
          croc.x + half - game.arena.right,
        );
      }
    }

    expect(furthest).toBeLessThanOrEqual(0);
  });

  // the hero cannot fall and now and then backs off across the arena, as a player keeping away would
  it('rushes, death-rolls and lies dazed in a whole bout', () => {
    const { game, croc } = poolArena({ hp: 100 });
    const used = new Set();
    for (let i = 0; i < 3600; i++) {
      if (i % 300 === 0) {
        game.player.x = croc.x > 192 ? 20 : 364;
      }

      runTicks(game, 1);
      game.player.hp = game.player.maxHp;
      croc.hp = Math.max(croc.hp, 40);
      used.add(croc.move?.id);
    }

    expect([...used]).toEqual(expect.arrayContaining(['jawsRush', 'deathRoll', 'crocDazedLong']));
  });
});
