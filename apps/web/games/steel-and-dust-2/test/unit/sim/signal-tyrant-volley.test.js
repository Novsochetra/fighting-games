import { describe, expect, it } from 'vitest';
import { VOLLEY_AT } from '../../../src/data/enemies/signal-tyrant-beats.js';
import { volleySpots } from '../../../src/sim/bosses/signal-tyrant/full-signal.js';

const COURT = { left: 0, right: 384 };
const PICKS = [0, 0.3, 0.6, 0.999].map((share) => () => share);
const HEROES = [10, 90, 190, 300, 375];

const gapX = (row) => {
  const all = volleySpots(COURT, { x: 0, last: null, pick: () => 0 });
  const first = Math.min(...all.spots);

  return first + row.gap * VOLLEY_AT.apart;
};

describe("a row of columns in the Signal Tyrant's last move", () => {
  it('leaves exactly one place of the row free', () => {
    const counts = PICKS.map((pick) => volleySpots(COURT, { x: 190, pick }));
    const places = new Set(counts.flatMap(({ spots }) => spots));

    for (const row of counts) {
      expect(row.spots).toHaveLength(places.size - 1);
      expect(row.spots).not.toContain(gapX(row));
    }
  });

  it('has its gap one or two columns from the hero, so he must move and can get there', () => {
    for (const x of HEROES) {
      for (const pick of PICKS) {
        const away = Math.abs(gapX(volleySpots(COURT, { x, pick })) - x);
        expect(away).toBeGreaterThanOrEqual(VOLLEY_AT.apart / 2);
        expect(away).toBeLessThanOrEqual(VOLLEY_AT.apart * 2.5);
      }
    }
  });

  it('never has its gap where the last one was', () => {
    for (const x of HEROES) {
      const { gap: last } = volleySpots(COURT, { x, pick: () => 0 });
      for (const pick of PICKS) {
        expect(volleySpots(COURT, { x, last, pick }).gap).not.toBe(last);
      }
    }
  });
});
