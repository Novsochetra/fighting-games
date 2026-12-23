import { describe, expect, it } from 'vitest';
import { SAIL_OFF, sailOff } from '../../../src/sim/hazards/sail-off.js';

function leaving() {
  const boat = { kind: 'bmDugout', x: 300, y: 178, width: 88, side: 1 };
  const game = { terrain: { platforms: [boat] }, camera: { x: 100 }, arena: null };

  return { boat, game };
}

function sailUntilGone(game, boat) {
  const seen = [];
  for (let i = 0; i < 900 && !boat.gone; i++) {
    sailOff(game, boat);
    seen.push(boat.x);
  }

  return seen;
}

describe('a poled boat seen off in clear light', () => {
  it('is no deck any more from its first stroke, so nobody boards it', () => {
    const { boat, game } = leaving();
    sailOff(game, boat);

    expect(game.terrain.platforms).toEqual([]);
  });

  it.each([1, -1])('goes back down the road, whichever side it lay on (%i)', (side) => {
    const { boat, game } = leaving();
    Object.assign(boat, { side });
    const seen = sailUntilGone(game, boat);
    const steps = seen.slice(1).map((x, i) => Math.abs(x - seen[i]));

    expect(boat.gone).toBe(true);
    expect(boat.x + boat.width).toBeLessThan(100);
    expect(Math.max(...steps)).toBeCloseTo(SAIL_OFF.speed);
    expect(steps[0]).toBeLessThan(0.2);
    expect(boat.y).toBe(178);
  });
});
