import { describe, expect, it } from 'vitest';
import { ordinal, placeOf, standingsOf, winnerOf } from '../../../src/sim/standings.js';

const seat = (id, points, downs = 0) => ({ id, points, downs });

describe('who wins', () => {
  it('gives the match to the pilot with the most points', () => {
    expect(winnerOf([seat(1, 2), seat(11, 5), seat(12, 3)])).toBe(11);
  });

  it('gives it to nobody when nobody scored', () => {
    expect(winnerOf([seat(1, 0), seat(11, 0, 2)])).toBe(0);
  });

  it('gives level points to the one who fell less, and to nobody when that is level too', () => {
    expect(winnerOf([seat(1, 4, 3), seat(11, 4, 1), seat(12, 1)])).toBe(11);
    expect(winnerOf([seat(1, 4, 1), seat(11, 4, 1), seat(12, 1)])).toBe(0);
  });

  it('lets a lone pilot who scored win', () => {
    expect(winnerOf([seat(1, 1)])).toBe(1);
  });
});

describe('the table', () => {
  it('orders by points, then by fewest downs, then by seat, and leaves the seats alone', () => {
    const seats = [seat(3, 1, 4), seat(2, 5, 3), seat(1, 1, 4), seat(4, 5, 1)];

    expect(standingsOf(seats).map(({ id }) => id)).toEqual([4, 2, 1, 3]);
    expect(seats[0].id).toBe(3);
    expect(placeOf(seats, seats[0])).toBe(4);
  });

  it('names each place as it is said', () => {
    const places = [1, 2, 3, 4, 8, 11, 12, 13, 21, 22].map(ordinal);

    expect(places.join(' ')).toBe('1st 2nd 3rd 4th 8th 11th 12th 13th 21st 22nd');
  });
});
