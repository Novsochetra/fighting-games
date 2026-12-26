import { describe, expect, it } from 'vitest';
import { DIP } from '../../../../src/data/gallop-boarding.js';
import { dipOf, weighDown } from '../../../../src/sim/gallop/weight.js';

const raft = { x: 1000, y: 184, width: 192, roofs: [{ x: 1100, y: 140, width: 62 }] };
const start = () => ({ dips: [], prints: [], aloft: new Set(), rustle: Infinity });

function land(gallop, fighter) {
  const game = { fighters: [fighter] };
  weighDown(game, gallop, raft);
  Object.assign(fighter, { airborne: false });
  weighDown(game, gallop, raft);

  return game;
}

describe('a body that comes down on the raft', () => {
  it('presses it into the water, which rocks it back up and is still again', () => {
    const gallop = start();
    const game = land(gallop, { x: 1060, y: 184, airborne: true, state: 'air' });
    const depths = [];
    for (let i = 0; i < DIP.ticks; i++) {
      weighDown(game, gallop, raft);
      depths.push(dipOf(gallop));
    }

    expect(Math.max(...depths)).toBeGreaterThan(0.8);
    expect(Math.min(...depths)).toBeLessThan(-0.2);
    expect(depths.at(-1)).toBe(0);
    expect(gallop.dips).toEqual([]);
  });

  it('throws a small wave out from the jars', () => {
    const gallop = start();
    land(gallop, { x: 1060, y: 184, airborne: true, state: 'air' });

    expect(gallop.prints.map(({ kind }) => kind)).toEqual(['ring', 'ring']);
  });

  it('shakes the thatch only when it lands on that', () => {
    const [onDeck, onRoof] = [start(), start()];
    land(onDeck, { x: 1060, y: 184, airborne: true, state: 'air' });
    land(onRoof, { x: 1120, y: 140, airborne: true, state: 'air' });

    expect(onDeck.rustle).toBe(Infinity);
    expect(onRoof.rustle).toBeLessThan(3);
  });

  it('is not one who comes down in the lake', () => {
    const gallop = start();
    land(gallop, { x: 900, y: 200, airborne: true, state: 'air' });

    expect(gallop.dips).toEqual([]);
  });
});
