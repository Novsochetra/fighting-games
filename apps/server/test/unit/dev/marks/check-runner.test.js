import { describe, expect, it, vi } from 'vitest';
import { createCheckRunner } from '../../../../src/dev/marks/check-runner.js';

const PLACE = { game: 'steel-and-dust-2', scene: 'phnomDa', zone: '2' };
const ORDER = { address: 'http://localhost:1', ...PLACE };

const settled = () => new Promise((resolve) => setTimeout(resolve));

function runnerWith({ scan, runChecker = async () => '' }) {
  return createCheckRunner({ scansRoot: '/scans', scan, runChecker });
}

describe('checking a zone', () => {
  it('scans the zone, then has the checker look at that zone alone', async () => {
    const scan = vi.fn(async () => ({ folder: '/scans/phnomDa' }));
    const runChecker = vi.fn(async () => '');
    const runner = runnerWith({ scan, runChecker });

    expect(runner.start(ORDER)).toBe(true);
    expect(runner.job()).toMatchObject({ ...PLACE, state: 'working' });

    await settled();
    expect(scan.mock.calls[0][0]).toMatchObject(ORDER);
    expect(runChecker).toHaveBeenCalledWith(['check', '/scans/phnomDa', '--zone', '2']);
    expect(runner.job().state).toBe('done');
  });

  it('tells what it does as it goes, and takes no second check meanwhile', async () => {
    let end;
    const scan = ({ report }) => {
      report('Taking pictures: 1 of 3');

      return new Promise((resolve) => (end = resolve));
    };
    const runner = runnerWith({ scan });
    runner.start(ORDER);

    expect(runner.job().words).toBe('Taking pictures: 1 of 3');
    expect(runner.start(ORDER)).toBe(false);

    end({ folder: '/scans/phnomDa' });
    await settled();
    expect(runner.start(ORDER)).toBe(true);
  });

  it('keeps the reason of a check that failed', async () => {
    const runner = runnerWith({ scan: async () => Promise.reject(new Error('No Chrome here.')) });
    runner.start(ORDER);
    await settled();

    expect(runner.job()).toMatchObject({ state: 'failed', words: 'No Chrome here.' });
  });
});
