import { describe, expect, it } from 'vitest';
import { recordHistory } from '../support/record-history.js';

const UNIVERSES = {
  'home-star': { seed: 'phnom-penh' },
  'short-lived-giant': { seed: 'angkor', kind: 'giant', starMass: 2.4, planets: 3 },
};
const MOMENTS = [1200, 1800, 2400];

const lines = (list) => list.map((item) => `  ${JSON.stringify(item)}`).join(',\n');

// one planet or event a line, so a change of rules shows as the lines it moved
const written = ({ moments, events }) =>
  `{\n "moments": [\n${lines(moments)}\n ],\n "events": [\n${lines(events)}\n ]\n}\n`;

// The fixtures are universes as the rules played them. Run `npm run test:regression -- -u` only when
// a change of rules or tuning is meant, and review the diff.
describe.each(Object.entries(UNIVERSES))('the recorded universe %s', (name, setup) => {
  it('has the same worlds, life and events again', async () => {
    const history = recordHistory(setup, MOMENTS);

    await expect(written(history)).toMatchFileSnapshot(`./fixtures/history-${name}.json`);
  });
});
