import { describe, expect, it } from 'vitest';
import { noteCrossings } from '../../../../src/render/scene/ambient/storm-bursts.js';

const lookAt = (side, body, { x, tick }) =>
  noteCrossings(side, { fighters: [{ body, x, y: 170, scale: 1 }], front: 300, tick });

describe('dust thrown out of a storm front', () => {
  const newSide = () => ({ inside: new WeakMap(), bursts: [] });

  it('flies where somebody walks through it', () => {
    const [side, hero] = [newSide(), {}];
    lookAt(side, hero, { x: 290, tick: 1 });

    expect(lookAt(side, hero, { x: 302, tick: 2 })).toHaveLength(1);
  });

  it('stays still for a boss who is set down at the other end of the court, unseen', () => {
    const [side, boss] = [newSide(), {}];
    lookAt(side, boss, { x: 420, tick: 1 });

    expect(lookAt(side, boss, { x: -40, tick: 2 })).toHaveLength(0);
  });
});
