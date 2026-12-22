import { describe, expect, it } from 'vitest';
import { GUARDIAN_MOVES } from '../../../src/data/enemies/moves/guardian-moves.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { FX_SPRITES } from '../../../src/data/fx-sprites.js';
import { burstRoots } from '../../../src/sim/hazards/fig-roots.js';
import { createTerrainGame } from '../../support/terrain-game.js';

function rootsOf(kind) {
  const game = createTerrainGame({ ground: [[0, 0]] });
  const boss = { x: 300, facing: 1, side: 'enemy', scale: 1, def: ENEMY_TYPES[kind] };
  game.player.x = 200;

  burstRoots(game, boss, GUARDIAN_MOVES.figRoots);

  return game.projectiles.filter((shot) => shot.kind === 'figRoot');
}

describe("a boss's fig roots", () => {
  it("glow in the boss's own colour when it names one, and gold otherwise", () => {
    const amber = rootsOf('neakta');
    const gold = rootsOf('guardian');

    expect(amber.length).toBeGreaterThan(1);
    expect(amber.every((root) => root.glow === 'amber')).toBe(true);
    expect(gold.every((root) => root.glow === null)).toBe(true);
  });

  it("are drawn from the boss's own strip when it names one", () => {
    const [lions, guardian] = ['singha', 'guardian'].map((kind) => rootsOf(kind)[0]);

    expect(FX_SPRITES[lions.sprite]).toMatchObject({ frames: FX_SPRITES.figRoot.frames });
    expect(guardian.sprite).toBeUndefined();
  });
});
