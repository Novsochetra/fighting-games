import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { SINGHA_KIT, SINGHA_MOSS_KIT } from '../../../src/data/enemies/boss-kits/singha.js';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { PAIR_MOVES } from '../../../src/data/enemies/moves/pair-moves.js';
import { SINGHA_MOVES } from '../../../src/data/enemies/moves/singha-moves.js';
import { moveLength } from '../../../src/data/moves/define-move.js';
import { thinkKitBoss } from '../../../src/sim/brains/enemy/boss-kit.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { SAMBOR_INDEX } from '../../support/lion-terrace.js';
import { createPlayingGame } from '../../support/test-game.js';

const originalRandom = Math.random;
const KITS = { singha: SINGHA_KIT, singhaMoss: SINGHA_MOSS_KIT };

// one lion by itself, so its own choices show: each call gives the move it picks next
function lionAt(kind, distance, { share = 1 } = {}) {
  const game = createPlayingGame();
  game.missionIndex = SAMBOR_INDEX;
  game.player.x = 120;
  spawnEnemy(game, kind, 1);

  const lion = game.fighters.find((fighter) => fighter.kind === kind);
  Object.assign(lion, { entering: false, x: 120 + distance, facing: -1 });
  lion.hp = share * lion.maxHp;

  return function pick() {
    Object.assign(lion, { state: 'idle', move: null });
    lion.ai.cooldown = 0;
    thinkKitBoss(game, lion, { kit: KITS[kind], distance });

    return lion.move.id;
  };
}

describe('the moves each lion picks for itself', () => {
  beforeEach(() => {
    Math.random = () => 0;
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('are a paw or a slam up close, a roar and a pounce from afar for the Roarer', () => {
    expect(SINGHA_KIT.close.moves).toContain(lionAt('singha', 40)());
    expect(lionAt('singha', 150)()).toBe('lionRoar');
  });

  it('are the lintel for the Watcher, whose road it is not the boss of', () => {
    expect(SINGHA_MOSS_KIT.close.moves).toContain(lionAt('singhaMoss', 30)());
    expect(lionAt('singhaMoss', 150)()).toBe('lionPerch');
  });

  it('turn the slam into roots below half health, once the Roarer has roared awake', () => {
    const pick = lionAt('singha', 40, { share: 0.45 });

    expect(pick()).toBe('lionWakeRoar');

    Math.random = () => 0.9;

    expect(pick()).toBe('lionRoots');
  });
});

describe('the frames of the lions', () => {
  const sprites = ['singha', 'singhaMoss'].map((kind) => ENEMY_SPRITES[ENEMY_TYPES[kind].sprite]);
  const moves = { ...SINGHA_MOVES, ...PAIR_MOVES };

  it('are named by their moves in order, inside the move and inside the strip', () => {
    for (const [id, move] of Object.entries(moves)) {
      const steps = move.frameOrder ?? move.frameAt.map((_, frame) => frame);

      expect(steps, id).toHaveLength(move.frameAt.length);
      expect(move.frameAt.at(-1), id).toBeLessThan(moveLength(move));

      for (const { strips } of sprites) {
        expect(strips[move.strip], `${id} ${move.strip}`).toBeDefined();
        expect(Math.max(...steps, ...(move.loopFrames ?? [0]).slice(0, 2)), id).toBeLessThan(
          strips[move.strip].frames,
        );
      }
    }
  });

  it('lead on only to moves that exist, and time their beats inside the move', () => {
    for (const [id, move] of Object.entries(moves)) {
      if (move.then) {
        expect(ENEMY_MOVES[move.then], id).toBeDefined();
      }

      const beats = [move.flight?.span[1], move.landsAt, move.crosses, move.sitsAt, move.stirsAt];
      for (const beat of beats.filter((each) => each !== undefined)) {
        expect(beat, id).toBeLessThan(moveLength(move));
      }
    }
  });
});
