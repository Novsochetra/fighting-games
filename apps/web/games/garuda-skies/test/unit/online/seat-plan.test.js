import { describe, expect, it } from 'vitest';
import { seatPlan } from '../../../src/online/seat-plan.js';

const room = {
  maker: 1,
  pilots: [
    { id: 1, name: 'Red Hawk', look: 2 },
    { id: 2, name: 'Jade Kite', look: 4 },
  ],
  tally: { 1: [0, 0], 2: [0, 0], 11: [0, 0], 12: [0, 0] },
};

const PAGES = [1, 2];

const seenBy = (you) => seatPlan(room, you);
const shared = (plan) => plan.map(({ id, name, look }) => ({ id, name, look }));
const controls = (plan) => plan.map(({ control }) => control);

describe('who flies in a room, and on whose page', () => {
  it('gives every page the same seats in the same order', () => {
    const [first, second] = PAGES.map(seenBy);

    expect(shared(first)).toEqual(shared(second));
    expect(first.map(({ id }) => id)).toEqual([1, 2, 11, 12]);
    expect(first.every(({ name }) => name)).toBe(true);
  });

  it('flies each pilot on their own page and the bots on the maker’s alone', () => {
    expect(controls(seenBy(1))).toEqual(['you', 'far', 'bot', 'bot']);
    expect(controls(seenBy(2))).toEqual(['far', 'you', 'far', 'far']);
  });

  it('hands the bots to whoever becomes the maker', () => {
    const left = { ...room, maker: 2, pilots: [room.pilots[1]] };

    expect(controls(seatPlan(left, 2))).toEqual(['you', 'bot', 'bot']);
  });
});
