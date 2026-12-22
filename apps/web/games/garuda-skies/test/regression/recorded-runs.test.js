import { describe, expect, it } from 'vitest';
import { recordRun } from '../support/record.js';

const RUNS = {
  'tropical-four-normal': { world: 'tropical', count: 4, level: 1, seed: 11 },
  'frozen-six-hard': { world: 'frozen', count: 6, level: 2, seed: 2026 },
  'angkor-eight-easy': { world: 'angkor', count: 8, level: 0, seed: 31 },
};

const SECONDS = 60;
const RULES = { seconds: SECONDS - 5, goal: 99, countdown: 3.4 };

const play = (run) => recordRun({ ...run, rules: RULES, seconds: SECONDS });
const lines = (list) => list.map((item) => `  ${JSON.stringify(item)}`).join(',\n');

// one event or pilot a line, so a change of rules shows as the lines it moved
const written = ({ end: { seats, ...end }, counted, events }) =>
  [
    '{',
    ` "end": ${JSON.stringify(end)},`,
    ` "counted": ${JSON.stringify(counted)},`,
    ` "seats": [\n${lines(seats)}\n ],`,
    ` "events": [\n${lines(events)}\n ]`,
    '}\n',
  ].join('\n');

// The fixtures are bot matches as the rules flew them, over a stubbed land. Run
// `npm run test:regression -- -u` only when a change of rules or tuning is meant, and review the diff.
describe.each(Object.entries(RUNS))('the recorded match %s', (name, run) => {
  const flown = play(run);

  it('flies again event for event, to the same places', async () => {
    await expect(written(flown)).toMatchFileSnapshot(`./fixtures/run-${name}.json`);
  });

  it('was a fight, ended by the clock', () => {
    expect(flown.end.phase).toBe('over');
    expect(flown.events.filter(({ type }) => type === 'down').length).toBeGreaterThan(0);
  });
});
