import { describe, expect, it } from 'vitest';
import { createDarkroom } from '../../src/photo/darkroom.js';

const workerThat = (answer) => () => ({
  postMessage({ job, input }, [reply]) {
    reply.postMessage(answer(job, input));
  },
});

describe('the darkroom', () => {
  it('gets the file of a picture back from its worker', async () => {
    const jobs = [];
    const { develop } = createDarkroom(
      workerThat((job, { width }) => {
        jobs.push(job);

        return { blob: `${width} wide` };
      }),
    );

    await expect(develop({ pixels: new Uint8Array(4), width: 1 })).resolves.toBe('1 wide');
    expect(jobs).toEqual(['develop']);
  });

  it('tells when the picture could not be made', async () => {
    const { asPng } = createDarkroom(workerThat(() => ({ problem: 'no room' })));

    await expect(asPng({})).rejects.toThrow('no room');
  });

  it('tells when the worker does not start, and opens a new one next time', async () => {
    const opened = [];
    const { asPng } = createDarkroom(() => {
      const worker = { postMessage: () => queueMicrotask(() => worker.onerror()) };
      opened.push(worker);

      return worker;
    });

    await expect(asPng({})).rejects.toThrow('did not start');
    await expect(asPng({})).rejects.toThrow('did not start');
    expect(opened).toHaveLength(2);
  });
});
