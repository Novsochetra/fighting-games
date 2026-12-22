import { describe, expect, it } from 'vitest';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { turnTo, wadingFrame } from '../../../src/sim/bosses/wading.js';
import { enemyAnimation } from '../../../src/sim/enemy-animation.js';
import { applyHit } from '../../../src/sim/combat/apply-hit.js';
import { separateFighters } from '../../../src/sim/fighters/separate.js';
import { runTicks } from '../../support/test-game.js';
import { ROAD, yeakGame } from '../../support/yeak-game.js';

const def = ENEMY_TYPES.yeak;
const STEP = [
  [200, 0],
  [200, 16],
  [232, 16],
  [232, 0],
];

describe('a giant coming round', () => {
  it('faces the other way half through his turn, and stands again at its end', () => {
    const giant = { def, facing: -1 };
    const facings = Array.from({ length: def.turns.ticks }, () => {
      turnTo(giant, 60);

      return giant.facing;
    });

    expect(facings[0]).toBe(-1);
    expect(facings.at(-1)).toBe(1);
    expect(giant.turning).toBe(0);
  });

  it('takes no notice of a hero running to and fro right under him', () => {
    const giant = { def, facing: -1 };
    turnTo(giant, def.turns.past - 1);

    expect(giant).toEqual({ def, facing: -1 });
  });
});

describe('the frames a wader stands on', () => {
  it('are his rise while he comes up, his turn while he turns and otherwise his own', () => {
    expect(wadingFrame({ def, surfacing: def.surfaces.ticks })).toEqual(['rise', 0]);
    expect(wadingFrame({ def, surfacing: 1 })).toEqual(['rise', 3]);
    expect(wadingFrame({ def, turning: 12, state: 'walk' })[0]).toBe('walk');
    expect(wadingFrame({ def, turning: 12, state: 'attack' })).toBeNull();
    expect(wadingFrame({ def, state: 'idle' })).toBeNull();
  });

  it('play slower than a man breathes and walks', () => {
    const sprite = ENEMY_SPRITES.yeak;
    const giant = { def, state: 'idle', animTime: 0, spriteName: null };
    enemyAnimation(giant, sprite);
    giant.animTime = 9;

    expect(enemyAnimation(giant, sprite)).toEqual(['idle', 0]);
    giant.animTime = sprite.pace.idle;
    expect(enemyAnimation(giant, sprite)).toEqual(['idle', 1]);
  });
});

describe('the Yeak beside the causeway', () => {
  it('keeps his height over steps and blocks, held only by the arena', () => {
    const { game, boss } = yeakGame({ at: 260, ground: STEP });
    boss.x = 190;
    boss.vx = 1;
    for (let i = 0; i < 40; i++) {
      Object.assign(boss, { state: 'walk', vx: 2 });
      runTicks(game, 1);
      expect(boss.y).toBe(ROAD);
    }

    expect(boss.airborne).toBe(false);
  });

  it('is not thrown by a launcher, only made to flinch', () => {
    const { game, boss } = yeakGame();
    const launcher = { damage: 20, launch: true, knockback: [2, -6], hitstop: 4, hitstun: 20 };
    const at = { x: boss.x, y: boss.y - 20 };
    applyHit(game, { attacker: game.player, target: boss, move: launcher, ...at });

    expect(boss.airborne).toBe(false);
    expect(boss.state).toBe('hurt');
    expect(boss.y).toBe(ROAD);
  });

  it('lets a hero walk past in front of him', () => {
    const { game, boss } = yeakGame({ at: 200, hero: 200 });
    separateFighters(game.fighters, game.terrain);

    expect(game.player.x).toBe(200);
    expect(boss.x).toBe(200);
  });
});
