import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { seededRandom } from '../../src/lib/random.js';
import { offsetBetween } from '../../src/lib/wrapped.js';
import { spotOf } from '../../src/sim/jet.js';
import { placeOf } from '../../src/sim/standings.js';
import { startNetMatch } from '../support/arena-wire.js';
import { STEP } from '../support/pilots.js';

const ROOM_IDS = [1, 2, 11];
const seatOf = (page, id) => page.match.seats.find((seat) => seat.id === id);
const table = (page) =>
  ROOM_IDS.map((id) => {
    const seat = seatOf(page, id);

    return [id, seat.points, seat.downs, placeOf(page.match.seats, seat)];
  });

function fly(net, seconds, watch = () => {}) {
  for (let i = 0; i < Math.round(seconds / STEP); i++) {
    net.frame();
    watch();
  }
}

beforeEach(() => vi.spyOn(Math, 'random').mockImplementation(seededRandom(99)));
afterEach(() => vi.restoreAllMocks());

describe('two pages in one match', () => {
  it('seats the same pilots on both, each flying their own', () => {
    const [maker, friend] = startNetMatch().wire.pages;
    const controls = (page) => ROOM_IDS.map((id) => seatOf(page, id).control);

    expect(controls(maker)).toEqual(['you', 'far', 'bot']);
    expect(controls(friend)).toEqual(['far', 'you', 'far']);
  });

  it('shows each far jet close to where its own page has it', () => {
    const net = startNetMatch();
    const [maker, friend] = net.wire.pages;
    const trail = [];
    let worst = 0;

    fly(net, 12, () => {
      const mine = seatOf(maker, 1);
      trail.push({ spot: spotOf(mine.jet), alive: mine.alive });
      const recent = trail.slice(-12);
      const shown = seatOf(friend, 1);
      if (trail.length > 240 && shown.alive && recent.every(({ alive }) => alive)) {
        const gaps = recent.map(({ spot }) =>
          Math.hypot(...offsetBetween(spotOf(shown.jet), spot)),
        );
        worst = Math.max(worst, Math.min(...gaps));
      }
    });

    expect(worst).toBeLessThan(30);
  });

  it('agrees on the score and the places after a fight', () => {
    const net = startNetMatch();
    const [maker, friend] = net.wire.pages;
    fly(net, 75);
    net.settle();
    const falls = ROOM_IDS.reduce((sum, id) => sum + net.wire.room.tally[id][1], 0);

    expect(falls).toBeGreaterThan(2);
    expect(table(friend)).toEqual(table(maker));
    for (const id of ROOM_IDS) {
      const { points, downs } = seatOf(maker, id);
      expect([points, downs]).toEqual(net.wire.room.tally[id]);
    }
    // a fight of over a minute on two pages: seconds alone, longer while the whole suite runs
  }, 30000);

  it('lets only the server end it, with the winner it names', () => {
    const net = startNetMatch();
    fly(net, 6);
    net.wire.pages.forEach((page) => {
      page.match.left = 0;
    });
    net.frame();
    expect(net.wire.pages.map(({ match }) => match.phase)).toEqual(['flying', 'flying']);
    net.wire.tell({ type: 'over', winner: 2, tally: { 1: [1, 3], 2: [3, 1], 11: [0, 0] } });
    fly(net, 0.2);

    for (const { match } of net.wire.pages) {
      expect([match.phase, match.winner]).toEqual(['over', 2]);
    }
  });

  it('hands the bots to the pilot left behind when the maker goes, and they fly on', () => {
    const net = startNetMatch();
    fly(net, 8);
    net.leave(1);
    fly(net, 1);
    const [friend] = net.wire.pages;
    const bot = seatOf(friend, 11);
    const before = spotOf(bot.jet);
    fly(net, 2);

    expect(friend.match.seats.map(({ id }) => id)).toEqual([2, 11]);
    expect(bot.control).toBe('bot');
    expect(Math.hypot(...offsetBetween(before, spotOf(bot.jet)))).toBeGreaterThan(200);
  });
});
