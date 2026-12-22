import { describe, expect, it } from 'vitest';
import {
  SURFACE_TICKS,
  riseFromWater,
  startSurfacing,
  surfaceSpot,
} from '../../../src/sim/stage/surfacing.js';
import { createPlayingGame } from '../../support/test-game.js';

describe('a boss rising out of his pool', () => {
  it('comes up just inside the screen, all of his length inside its edge', () => {
    const game = createPlayingGame();
    game.arena = { left: 100, right: 484 };

    expect(surfaceSpot(game, { halfWidth: 60, scale: 1.25 })).toBe(484 - 75 - 12);
  });

  it('starts still, facing the hero, with the splash of his coming up', () => {
    const heard = [];
    const game = { io: { sfx: (key) => heard.push(key) } };
    const boss = { state: 'walk', facing: 1, x: 300 };

    startSurfacing(game, boss);

    expect(boss).toMatchObject({ surfacing: SURFACE_TICKS, state: 'idle', facing: -1 });
    expect(heard).toEqual(['splash']);
  });

  it('rises a step a tick, and says when he is up', () => {
    const boss = { surfacing: 2 };

    expect(riseFromWater(boss)).toBe(true);
    expect(riseFromWater(boss)).toBe(true);
    expect(riseFromWater(boss)).toBe(false);
    expect(boss.surfacing).toBe(0);
    expect(riseFromWater({})).toBe(false);
  });
});
