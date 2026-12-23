import { describe, expect, it } from 'vitest';
import { createFences, strikeFence, updateFences } from '../../../src/sim/hazards/fences.js';
import { lowerFences, spareFencesNear } from '../../../src/sim/hazards/low-fences.js';

const FLOOR = 184;

function fenceGame({ low }) {
  const hero = { x: 80, y: FLOOR, state: 'air' };
  const game = {
    fences: createFences([{ x: 100, y: FLOOR }]),
    fighters: [hero],
    particles: [],
    settings: { shake: false },
    io: { sfx: () => {} },
  };
  updateFences(game);
  if (low) {
    lowerFences(game, { left: 0, right: 384 });
  }

  return { game, hero, fence: game.fences[0] };
}

function hop({ game, hero }, up) {
  for (const x of [90, 100, 112]) {
    Object.assign(hero, { x, y: FLOOR - up });
    updateFences(game);
  }

  return hero.x;
}

describe('a thicket trodden low', () => {
  it('is jumped over, where any other fence holds whoever is on their side of it', () => {
    expect(hop(fenceGame({ low: true }), 30)).toBe(112);
    expect(hop(fenceGame({ low: false }), 30)).toBe(92);
  });

  it('holds feet that are not over it', () => {
    expect(hop(fenceGame({ low: true }), 10)).toBe(92);
  });

  it('lets whoever floats by', () => {
    const setting = fenceGame({ low: true });
    setting.hero.def = { floats: true };

    expect(hop(setting, 0)).toBe(112);
  });

  it('is spared the blows meant for one who hangs beside it, and no others', () => {
    const { game, fence } = fenceGame({ low: true });
    spareFencesNear(game, { x: 130 });
    strikeFence(game, fence);
    expect(fence.hits).toBe(0);

    fence.cooldown = 0;
    spareFencesNear(game, { x: 200 });
    strikeFence(game, fence);
    expect(fence.hits).toBe(1);
  });
});
