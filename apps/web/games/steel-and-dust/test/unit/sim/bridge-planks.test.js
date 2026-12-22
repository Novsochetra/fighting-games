import { describe, expect, it } from 'vitest';
import { FALLING_PLANKS } from '../../../src/data/lake-hazards.js';
import { pulledDown, waterRowUnder } from '../../../src/sim/hazards/bridge-planks.js';
import {
  createFallingPlanks,
  plankPlatforms,
  updateFallingPlanks,
} from '../../../src/sim/hazards/falling-planks.js';
import { createLootGame, soundKeys } from '../../support/loot-game.js';

const AT = 300;
const { width, shake, gone } = FALLING_PLANKS;

function bridgeGame(water = [{ from: 0, to: 900, level: 196, pool: true }]) {
  const { game, sounds } = createLootGame();
  const { y } = game.player;
  const places = [0, 1, 2, 3].map((place) => ({ x: AT + place * width, y, place }));
  game.fallingPlanks = createFallingPlanks(places);
  game.terrain = { ...game.terrain, water, platforms: plankPlatforms(game.fallingPlanks) };
  game.player.x = 100;

  return { game, sounds, planks: game.fallingPlanks };
}

function stand(game, x, ticks = 1) {
  game.player.x = x;
  for (let i = 0; i < ticks; i++) {
    updateFallingPlanks(game);
  }
}

const states = (planks) => planks.map((plank) => plank.state);

describe('a rope bridge of falling planks', () => {
  it('comes down one place after another behind whoever walks it', () => {
    const { game, planks } = bridgeGame();
    for (const { x } of planks) {
      stand(game, x, 24);
    }

    expect(states(planks)).toEqual(['falling', 'falling', 'shaking', 'shaking']);
  });

  it('lets go of a place he jumped over with the one he lands on, so none hangs in the air', () => {
    const { game, planks } = bridgeGame();
    stand(game, planks[0].x);
    stand(game, planks[2].x);
    updateFallingPlanks(game);

    expect(states(planks)).toEqual(['shaking', 'shaking', 'shaking', 'whole']);
  });

  it('goes on to its far end by itself once its first place is down', () => {
    const { game, planks } = bridgeGame();
    stand(game, planks[0].x);
    stand(game, 100, 4 * (shake + 1) + gone);

    expect(states(planks)).toEqual(['gone', 'gone', 'gone', 'gone']);
  });

  it('stays whole while nobody is on it', () => {
    const { game, planks } = bridgeGame();
    stand(game, 100, 200);

    expect(states(planks)).toEqual(['whole', 'whole', 'whole', 'whole']);
  });

  it('is no part of planks that lie by themselves', () => {
    const single = { x: AT, state: 'falling' };

    expect(pulledDown([single], { x: AT + width, place: 1 })).toBe(false);
  });
});

describe('the boards of a bridge', () => {
  it('go into the water under it once, with a splash at both their ends', () => {
    const { game, sounds, planks } = bridgeGame();
    stand(game, planks[0].x);
    stand(game, 100, shake + 20);
    const splashes = game.summons.filter((summon) => summon.kind === 'splash');

    expect(splashes.map((splash) => splash.y)).toEqual([196, 196]);
    expect(soundKeys(sounds).filter((key) => key === 'splash')).toHaveLength(1);
  });

  it('stir a flood where one lies under them', () => {
    const { game, planks } = bridgeGame([]);
    const flood = { from: 0, to: 900, level: 192, joined: {}, stirs: [], zone: 0 };
    game.terrain.floods = [flood];
    stand(game, planks[0].x);
    stand(game, 100, shake + 20);

    expect(waterRowUnder(game.terrain, planks[0].x)).toBe(192);
    expect(flood.stirs.map((one) => one.kind)).toEqual(['plunge', 'plunge']);
  });

  it('fall without a sound where there is no water', () => {
    const { game, sounds, planks } = bridgeGame([]);
    stand(game, planks[0].x);
    stand(game, 100, shake + 40);

    expect(waterRowUnder(game.terrain, planks[0].x)).toBeNull();
    expect(soundKeys(sounds)).not.toContain('splash');
  });
});
