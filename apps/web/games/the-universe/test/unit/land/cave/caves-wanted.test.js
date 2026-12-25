import { describe, expect, it } from 'vitest';
import { cavesWanted, spreadOut } from '../../../../src/land/cave/caves-wanted.js';
import { MOST_CAVES } from '../../../../src/land/cave/cave-shape.js';

const RADIUS = 1000;
const hubAt = (id, metres) => ({
  id,
  at: [Math.cos(metres / RADIUS), Math.sin(metres / RADIUS), 0],
});
const HERE = [RADIUS, 0, 0];
const none = { radius: RADIUS, made: new Map(), empty: new Set() };

describe('the hubs that may hold a cave', () => {
  it('are left out where two caves would touch', () => {
    const hubs = [hubAt(1, 0), hubAt(2, 200), hubAt(3, 600)];
    expect(spreadOut(hubs, RADIUS).map(({ id }) => id)).toEqual([1, 3]);
  });
});

describe('the caves wanted round the player', () => {
  it('are the few nearest, the nearest one first', () => {
    const hubs = [500, 100, 400, 300, 200].map((metres) => hubAt(metres, metres));
    const { kept, next } = cavesWanted(hubs, HERE, none);
    expect([...kept]).toEqual([100, 200, 300].slice(0, MOST_CAVES));
    expect(next.id).toBe(100);
  });

  it('leave out what is made, and hubs with no room for a cave', () => {
    const hubs = [hubAt(1, 100), hubAt(2, 200), hubAt(3, 300)];
    const state = { ...none, made: new Map([[1, {}]]), empty: new Set([2]) };
    expect(cavesWanted(hubs, HERE, state).next.id).toBe(3);
  });

  it('keep a far cave a while, but make no new one there', () => {
    const { kept, next } = cavesWanted([hubAt(1, 900)], HERE, none);
    expect(kept.has(1)).toBe(true);
    expect(next).toBeNull();
    expect(cavesWanted([hubAt(1, 1200)], HERE, none).kept.size).toBe(0);
  });
});
