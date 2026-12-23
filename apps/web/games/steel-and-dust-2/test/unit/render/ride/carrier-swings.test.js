import { describe, expect, it } from 'vitest';
import { drawCarrier } from '../../../../src/render/ride/carrier.js';

const piece = (name, ready = true) => ({ ready, image: { name, width: 88, height: 84 } });
const SPOT = { x: 100, width: 96, floor: 150 };

function shownAt(tick, { arrived = true, ...own }) {
  const drawn = [];
  const context = {
    save: () => {},
    restore: () => {},
    drawImage: ({ name }) => drawn.push(name),
  };
  const painter = { context, alpha: () => painter, use: () => painter, rect: () => painter };
  const carrier = {
    picture: piece('riding'),
    rested: piece('rested'),
    frames: [],
    top: 63,
    ...own,
  };

  drawCarrier(painter, { carrier, spot: SPOT, look: { tick, arrived }, colors: {} });

  return drawn;
}

describe('what hangs in a carrier that has set the heroes down', () => {
  const swings = { period: 10, pictures: [piece('left'), piece('right')] };

  it('swings on, its pictures in turn', () => {
    expect([0, 9, 10, 20].map((tick) => shownAt(tick, { swings })[0])).toEqual([
      ...['left', 'left', 'right', 'left'],
    ]);
  });

  it('hangs still where it has no such pictures, or they are not there yet', () => {
    const missing = { period: 10, pictures: [piece('left', false)] };

    expect(shownAt(0, {})).toEqual(['rested']);
    expect(shownAt(0, { swings: missing })).toEqual(['rested']);
  });

  it('is part of the carrier’s own picture on the way', () => {
    expect(shownAt(10, { swings, arrived: false })).toEqual(['riding']);
  });
});
