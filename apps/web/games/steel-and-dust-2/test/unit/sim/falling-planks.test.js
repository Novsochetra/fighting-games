import { describe, expect, it } from 'vitest';
import { FALLING_PLANKS } from '../../../src/data/lake-hazards.js';
import {
  createFallingPlanks,
  plankDrop,
  plankPlatforms,
  updateFallingPlanks,
} from '../../../src/sim/hazards/falling-planks.js';
import { createLootGame, soundKeys, spawnEnemy } from '../../support/loot-game.js';

const AT = 300;

function bridgeGame() {
  const { game, sounds } = createLootGame();
  game.fallingPlanks = createFallingPlanks([{ x: AT, y: game.player.y }]);
  game.terrain = { ...game.terrain, platforms: plankPlatforms(game.fallingPlanks) };

  return { game, sounds, plank: game.fallingPlanks[0] };
}

const run = (game, ticks) => {
  for (let i = 0; i < ticks; i++) {
    updateFallingPlanks(game);
  }
};

describe('the planks over a gap', () => {
  it('are a deck flush with the road, as wide as they are drawn, never dropped through', () => {
    const [plank] = createFallingPlanks([{ x: AT, y: 184 }]);

    expect(plank.platform).toMatchObject({ x: AT - 32, y: 184, width: FALLING_PLANKS.width });
    expect(plank.platform.afloat).toBe(true);
    expect(plank.platform.roof).toBeUndefined();
  });

  it('are a road over the one under them once they lie raised over it', () => {
    const [plank] = createFallingPlanks([{ x: AT, y: 120, roof: true }]);

    expect(plank.platform).toMatchObject({ y: 120, afloat: true, roof: true });
  });

  it('span as much of the road as they are written, and are stood on to their ends', () => {
    const { game } = bridgeGame();
    game.fallingPlanks = createFallingPlanks([{ x: AT, y: game.player.y, width: 32 }]);
    const [plank] = game.fallingPlanks;

    expect(plank.platform).toMatchObject({ x: AT - 16, width: 32 });

    game.player.x = AT + 20;
    run(game, 5);
    expect(plank.state).toBe('whole');

    game.player.x = AT + 16;
    run(game, 1);
    expect(plank.state).toBe('shaking');
  });

  it('lie still while nobody stands on them', () => {
    const { game, plank } = bridgeGame();
    run(game, 100);

    expect(plank.state).toBe('whole');
  });

  it('shake once someone stands on them, then give way a while later', () => {
    const { game, sounds, plank } = bridgeGame();
    game.player.x = AT + 10;

    run(game, 1);
    expect(plank.state).toBe('shaking');
    expect(soundKeys(sounds)).toEqual(['creak']);

    run(game, FALLING_PLANKS.shake - 1);
    expect(plank.state).toBe('shaking');
    run(game, 1);

    expect(plank.state).toBe('falling');
    expect(game.terrain.platforms).not.toContain(plank.platform);
    expect(soundKeys(sounds)).toContain('crumble');
  });

  it('give way under whoever is on them, even after the one who started them has gone', () => {
    const { game, plank } = bridgeGame();
    game.player.x = AT;
    run(game, 1);

    game.player.x = AT - 200;
    run(game, FALLING_PLANKS.shake);

    expect(plank.state).toBe('falling');
  });

  it('drop out of sight, picking up speed, and are gone', () => {
    const { game, plank } = bridgeGame();
    game.player.x = AT;
    run(game, FALLING_PLANKS.shake + 10);
    const early = plankDrop(plank);

    run(game, 10);
    expect(plankDrop(plank) - early).toBeGreaterThan(early);
    run(game, FALLING_PLANKS.gone);
    expect(plank.state).toBe('gone');
  });

  it('are left alone by a body in the air over them', () => {
    const { game, plank } = bridgeGame();
    Object.assign(game.player, { x: AT, airborne: true });

    run(game, 5);
    expect(plank.state).toBe('whole');
  });
});

describe('the planks and the raiders', () => {
  it('are never set off by a raider alone, who would drop them before the hero came', () => {
    const { game, plank } = bridgeGame();
    game.player.x = AT - 200;
    spawnEnemy(game, 'grunt', AT);

    run(game, 100);
    expect(plank.state).toBe('whole');
  });
});
