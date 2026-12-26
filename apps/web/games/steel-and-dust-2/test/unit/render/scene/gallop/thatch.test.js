import { describe, expect, it } from 'vitest';
import { hangOf } from '../../../../../src/render/scene/gallop/thatch.js';

const CLUMPS = Array.from({ length: 12 }, (_, i) => i);
const hangs = (parts) => {
  const gallop = { horse: { gait: 0 }, rustle: Infinity, run: { speed: 2 }, ...parts };

  return CLUMPS.map((clump) => hangOf(gallop, clump));
};

describe("the straw of the raft's thatch", () => {
  it('hangs still while the raft lies still', () => {
    expect(hangs({ run: { speed: 0 } })).toEqual(CLUMPS.map(() => 0));
  });

  it('sways in a wave that runs along it with his stride', () => {
    const [now, later] = [hangs(), hangs({ horse: { gait: 3 } })];

    expect(new Set(now)).toEqual(new Set([0, 1]));
    expect(later).not.toEqual(now);
  });

  it('gives as one under whoever lands on it, further than it sways, so no hole opens in it', () => {
    const [given] = hangs({ rustle: 0 });

    expect(given).toBeGreaterThan(Math.max(...hangs()));
    expect(new Set(hangs({ rustle: 0 }))).toEqual(new Set([given]));
    expect(new Set(hangs({ rustle: 6 })).size).toBe(1);
  });
});
