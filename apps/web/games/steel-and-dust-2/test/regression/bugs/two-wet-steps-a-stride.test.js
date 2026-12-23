import { describe, expect, it } from 'vitest';
import { addMotionEffects } from '../../../src/sim/fighters/motion-effects.js';
import { createWading } from '../../../src/sim/hazards/wading.js';
import { RUN_STRIDE_TICKS } from '../../../src/sim/hero-animation.js';
import { createLootGame, soundKeys } from '../../support/loot-game.js';

// Bug: a hero who ran through water sounded every stride twice, once for the ring he left on the
// water and once for the stride itself
const WATER = { from: 200, to: 320, wade: 0.6, level: 196, foot: 201 };

function stepsOfOneStride(wading) {
  const { game, sounds } = createLootGame();
  game.camera.x = 60;
  game.wading = createWading([WATER]);
  const start = { x: 250, y: 200, state: 'run', airborne: false, spriteStart: 0 };
  Object.assign(game.player, { ...start, wading });

  for (let tick = 0; tick < RUN_STRIDE_TICKS; tick++) {
    game.player.animTime = tick;
    addMotionEffects(game, game.player);
  }

  return soundKeys(sounds);
}

describe('a stride of a running hero', () => {
  it('sounds once in water, wet', () => {
    expect(stepsOfOneStride(WATER)).toEqual(['wetStep']);
  });

  it('sounds once on dry ground', () => {
    expect(stepsOfOneStride(null)).toEqual(['step']);
  });
});
