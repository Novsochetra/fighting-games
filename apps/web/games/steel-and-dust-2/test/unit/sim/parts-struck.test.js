import { describe, expect, it } from 'vitest';
import { updateShockwaves } from '../../../src/sim/hazards/shockwaves.js';
import { hitArea } from '../../../src/sim/hazards/shot-hits.js';
import { spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { strikeArea } from '../../../src/sim/summons/strike.js';
import { createPlayingGame } from '../../support/test-game.js';

const HIT = { damage: 5, knockback: [0, 0], hitstop: 2, hitstun: 4 };

// one whose parts stand far apart, the nearest of them listed first
function apart() {
  const game = createPlayingGame();
  const { x, y } = game.player;
  const target = spawnRaiderAt(game, 'grunt', { x: x + 60, y });
  const partAt = (left) => ({ x: left, y: y - 20, width: 10, height: 20 });
  target.parts = [partAt(x + 60), partAt(x + 160)];

  return { game, target, y, far: x + 165 };
}

const FROM_AFAR = {
  'a shot': ({ game, far, y }) => {
    const shot = { kind: 'knife', side: 'player', x: far, y, damage: 5, hitTargets: new Set() };
    hitArea(game, { shot, area: { x: far - 2, y: y - 10, width: 4, height: 4 }, hit: HIT });
  },

  'a wave along the floor': ({ game, far, y }) => {
    const wave = { side: 'player', direction: 1, time: 0, damage: 8, hitTargets: new Set() };
    game.shockwaves = [{ ...wave, x: far, y }];
    updateShockwaves(game);
  },

  'a summon': ({ game, far, y }) => {
    const summon = { side: 'player', x: far, y, direction: 1, hit: HIT, hitTargets: new Set() };
    strikeArea(game, summon, { x: far - 2, y: y - 10, width: 4, height: 4 });
  },
};

describe('one whose parts stand far apart', () => {
  it.each(Object.keys(FROM_AFAR))('is struck by %s on the part it reaches', (name) => {
    const scene = apart();
    const { hp } = scene.target;
    FROM_AFAR[name](scene);

    expect(scene.target.hp).toBeLessThan(hp);
  });
});
