import { describe, expect, it } from 'vitest';
import { tumbleIn } from '../../../../src/sim/gallop/tumbles.js';

const raft = { x: 1000, y: 184, width: 192 };

function stateOf(changes) {
  const raider = {
    ...{ side: 'enemy', airborne: true, state: 'attack', x: 960, y: 192, vy: 4 },
    ...{ def: {}, ai: {}, ...changes },
  };
  tumbleIn({ fighters: [raider], settings: { difficulty: 'normal' } }, raft);

  return raider.state;
}

describe('a raider whose leap ends beside the raft', () => {
  it('falls into the lake, and never stands on it', () => {
    expect(stateOf({})).toBe('juggle');
  });

  it('is left to his leap while he may still come down on the deck, and once he is down', () => {
    expect(stateOf({ y: 170 })).toBe('attack');
    expect(stateOf({ y: 184, vy: 0, airborne: false })).toBe('attack');
    expect(stateOf({ state: 'ko' })).toBe('ko');
  });

  it('is not one on his way up out of the lake', () => {
    expect(stateOf({ state: 'air', vy: -4 })).toBe('air');
  });

  it('is never the hero', () => {
    expect(stateOf({ side: 'player' })).toBe('attack');
  });
});
