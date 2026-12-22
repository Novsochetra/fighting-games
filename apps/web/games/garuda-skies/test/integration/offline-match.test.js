import { describe, expect, it } from 'vitest';
import { BOT_LEVELS, DOGFIGHT } from '../../src/data/rules.js';
import { createTerrain } from '../../src/sim/terrain.js';
import { winnerOf } from '../../src/sim/standings.js';
import { botMatch, flyFor } from '../support/bot-match.js';
import { hillLand, landArrays } from '../support/land.js';

const MINUTES = 3;
const SEATS = 5;

const hills = hillLand(600);
const terrain = createTerrain(landArrays(hills.height));

const isSound = ({ jet, hull }) =>
  [jet.x, jet.y, jet.z, jet.heading, jet.pitch, jet.bank, jet.speed, hull].every(Number.isFinite);

function watchOver(match) {
  const seen = { unsound: 0, buried: 0, counts: {} };
  flyFor(match, MINUTES * 60 + 5, (events) => {
    for (const { type } of events) {
      seen.counts[type] = (seen.counts[type] ?? 0) + 1;
    }

    for (const { alive, jet } of match.seats) {
      seen.buried += alive && jet.y < terrain.height(jet.x, jet.z) ? 1 : 0;
    }

    seen.unsound += match.seats.filter((seat) => !isSound(seat)).length;
  });

  return seen;
}

describe.each(BOT_LEVELS.map(({ name }, level) => ({ name, level })))(
  'a match against $name bots',
  ({ level }) => {
    const rules = { seconds: MINUTES * 60, goal: 99, countdown: 3.4 };
    const match = botMatch({ world: 'tropical', count: SEATS, level, terrain, rules });
    const seen = watchOver(match);

    it('flies for minutes with every number sound and nobody under the ground', () => {
      expect([seen.unsound, seen.buried]).toEqual([0, 0]);
    });

    it('is a fight: missiles fly and jets go down', () => {
      expect(seen.counts.launch).toBeGreaterThan(5);
      expect(seen.counts.round).toBeGreaterThan(0);
      expect(seen.counts.down).toBeGreaterThan(0);
      expect(seen.counts.back).toBeGreaterThan(0);
    });

    it('is ended by the clock, once, with the table’s winner', () => {
      expect([match.phase, match.left]).toEqual(['over', 0]);
      expect([seen.counts.start, seen.counts.over]).toEqual([1, 1]);
      expect(match.winner).toBe(winnerOf(match.seats));
    });

    it('never gives more points than there were falls', () => {
      const total = (name) => match.seats.reduce((sum, seat) => sum + seat[name], 0);

      expect(total('downs')).toBe(seen.counts.down);
      expect(total('points')).toBeLessThanOrEqual(total('downs'));
    });
  },
);

describe('a match to a goal', () => {
  it('ends as soon as a pilot reaches it, long before the clock', () => {
    const rules = { ...DOGFIGHT, goal: 2 };
    const match = botMatch({ world: 'frozen', count: 6, level: 2, terrain, rules });
    flyFor(match, DOGFIGHT.seconds);

    expect(match.phase).toBe('over');
    expect(match.left).toBeGreaterThan(0);
    expect(Math.max(...match.seats.map(({ points }) => points))).toBe(2);
  });
});
