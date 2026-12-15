import { describe, expect, it } from 'vitest';
import { laidPrints } from '../../../../src/render/scene/ambient/glow-prints.js';

describe('glowing footprints behind a walker', () => {
  it('leaves a print every few ticks and lets each fade out', () => {
    const fighter = { x: 100, y: 184 };
    const trail = { every: 10, keep: 30 };

    for (let tick = 0; tick <= 25; tick += 5) {
      fighter.x += 4;
      laidPrints(fighter, { tick, ...trail });
    }

    expect(laidPrints(fighter, { tick: 25, ...trail }).map(({ tick }) => tick)).toEqual([
      0, 10, 20,
    ]);
    expect(laidPrints(fighter, { tick: 45, ...trail }).map(({ tick }) => tick)).toEqual([20, 45]);
  });
});
