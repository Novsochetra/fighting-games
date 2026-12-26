import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../../../src/config.js';
import { FRONTS } from '../../../../../src/data/gallop-fronts.js';
import { frontsIn } from '../../../../../src/render/scene/gallop/fronts.js';
import { pngSize } from '../../../../support/png-size.js';

const DRESS = join(import.meta.dirname, '../../../../../assets/backdrops/neak-pean/dress');
// the raft's deck is at row 184; a head of grass may come so far over it
const DECK = 181;

const MARKS = [
  { way: 0, field: 'forest' },
  { way: 2600, field: 'lotus' },
  { way: 3200, field: 'pillars' },
];
const STEP = 2;

const rideTo = (last) =>
  Array.from({ length: last / STEP }, (_, i) => frontsIn({ way: i * STEP, marks: MARKS }));

const newIn = (first, second) =>
  second.filter(({ name }) => !first.some((one) => one.name === name));

describe('the dark plants nearer than the raft', () => {
  it('come in and go out past the edges of the screen, never in it', () => {
    const ride = rideTo(7000);
    const [left, right] = [-10, VIEW_WIDTH + 10];

    ride.slice(1).forEach((now, i) => {
      const come = newIn(ride[i], now);
      const gone = newIn(now, ride[i]);

      come.forEach(({ column }) => expect(column).toBeGreaterThan(right));
      gone.forEach(({ column }) => expect(column).toBeLessThan(left));
    });
    expect(ride.some((shown) => shown.length)).toBe(true);
  });

  it('are one at a time', () => {
    rideTo(7000).forEach((shown) => expect(shown.length).toBeLessThan(2));
  });

  it('never hide the feet on the deck', () => {
    FRONTS.kinds.forEach(({ name, y }) => {
      const { height } = pngSize(join(DRESS, `${name}.png`));

      expect(y - height / 2, name).toBeGreaterThanOrEqual(DECK);
    });
  });

  it('stay out of the field where the gold one swims', () => {
    const across = VIEW_WIDTH / FRONTS.rate + 60;

    for (let way = 2600 + across; way < 3200; way += STEP) {
      expect(frontsIn({ way, marks: MARKS })).toEqual([]);
    }
  });
});
