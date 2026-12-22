import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { seededRandom } from '../../src/lib/random.js';
import { results } from '../../src/screens/results.js';
import { startNetMatch } from '../support/arena-wire.js';
import { headlessMenu } from '../support/screen.js';

function overWith(winner) {
  const net = startNetMatch();
  net.wire.tell({ type: 'over', winner, tally: { 1: [1, 3], 2: [3, 1], 11: [0, 0] } });
  for (let i = 0; i < 6; i++) {
    net.frame();
  }

  return net;
}

function drawResults(net, you) {
  const page = net.wire.pages.find((each) => each.you === you);
  const flight = { match: page.match, you: page.me };
  flight.seatOf = (id) => page.match.seats.find((seat) => seat.id === id) ?? null;
  const room = { now: page.room.now, clock: page.room.clock, isMaker: () => true };
  const menu = headlessMenu();
  results.draw(menu, { flights: { now: flight }, room });

  return menu.spots.map(({ id }) => id);
}

beforeEach(() => vi.spyOn(Math, 'random').mockImplementation(seededRandom(5)));
afterEach(() => vi.restoreAllMocks());

describe('the results of a room’s match', () => {
  it('draws the table with its buttons', () => {
    expect(drawResults(overWith(2), 1)).toEqual(['again', 'quit']);
  });

  it('still draws them after the winner has left the room', () => {
    const net = overWith(2);
    net.leave(2);
    for (let i = 0; i < 6; i++) {
      net.frame();
    }

    expect(drawResults(net, 1)).toEqual(['again', 'quit']);
  });
});
