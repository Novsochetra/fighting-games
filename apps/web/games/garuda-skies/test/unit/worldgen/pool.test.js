import { afterEach, describe, expect, it, vi } from 'vitest';
import { createPool } from '../../../src/worldgen/pool.js';

function stubWorkers() {
  const crew = [];

  class HeldWorker {
    jobs = [];
    stopped = false;

    constructor() {
      crew.push(this);
    }

    postMessage(job) {
      this.jobs.push(job);
      if (job.name === 'ping') {
        queueMicrotask(() => this.answer({ result: {} }));
      }
    }

    answer(data) {
      this.onmessage({ data });
    }

    terminate() {
      this.stopped = true;
    }
  }

  vi.stubGlobal('Worker', HeldWorker);
  vi.stubGlobal('navigator', { hardwareConcurrency: 3 });

  return crew;
}

function refusedOutright() {
  throw new TypeError('Module workers are not supported');
}

function failsToLoad() {
  this.postMessage = () => queueMicrotask(() => this.onerror({ message: '' }));
}

const settled = () => new Promise((resolve) => setTimeout(resolve, 0));
const jobOf = (worker) => worker.jobs.at(-1);

describe('the pool that builds a world', () => {
  afterEach(() => vi.unstubAllGlobals());

  it('gives each job to a free worker, and holds the rest until one is free', async () => {
    const crew = stubWorkers();
    const onDone = vi.fn();
    const pool = await createPool({ world: 'tropical', onDone });
    const results = ['grain', 'clouds', 'panorama'].map((name) => pool.run(name, { from: 1 }));
    const busy = crew.map((worker) => jobOf(worker).name);

    expect(pool.size).toBe(2);
    expect(busy.sort()).toEqual(['clouds', 'grain']);

    const first = crew.find((worker) => jobOf(worker).name === 'grain');
    first.answer({ result: 'grained' });
    await settled();

    expect(jobOf(first)).toEqual({ name: 'panorama', input: { world: 'tropical', from: 1 } });
    crew.forEach((worker) => worker.answer({ result: jobOf(worker).name }));
    expect(await Promise.all(results)).toEqual(['grained', 'clouds', 'panorama']);
    expect(onDone.mock.calls.map(([name]) => name).sort()).toEqual(['clouds', 'grain', 'panorama']);
  });

  it('passes a job’s failure on, and keeps the worker for the next one', async () => {
    const crew = stubWorkers();
    const onDone = vi.fn();
    const pool = await createPool({ world: 'frozen', onDone });
    const failed = pool.run('erode');
    crew.find((worker) => jobOf(worker).name === 'erode').answer({ error: 'no land' });

    await expect(failed).rejects.toThrow('no land');
    expect(onDone).not.toHaveBeenCalled();

    pool.run('grain');
    pool.run('clouds');
    await settled();
    expect(crew.map((worker) => jobOf(worker).name).sort()).toEqual(['clouds', 'grain']);
  });

  it('stops every worker', async () => {
    const crew = stubWorkers();
    const pool = await createPool({ world: 'frozen', onDone: () => {} });
    pool.stop();

    expect(crew.every((worker) => worker.stopped)).toBe(true);
  });

  it.each([
    ['refused outright', refusedOutright],
    ['that fail to load', failsToLoad],
  ])('runs the jobs on the page with workers %s', async (_case, Refused) => {
    vi.stubGlobal('Worker', Refused);
    vi.stubGlobal('navigator', {});
    const onDone = vi.fn();
    const pool = await createPool({ world: 'tropical', onDone });

    expect(pool.size).toBe(1);
    expect(await pool.run('ping')).toEqual({});
    expect(onDone).toHaveBeenCalledWith('ping');
    pool.stop();
  });
});
