import { existsSync, readFileSync } from 'node:fs';
import { describe, expect, it } from 'vitest';
import { fileNote } from '../../../../src/dev/notes/file-note.js';

const note = { title: '--tree', description: '- floats', picture: Buffer.from('png') };

function fakeTracker({ attach = () => '' } = {}) {
  const calls = [];
  const run = async (args) => {
    calls.push(args);

    return args[0] === 'create' ? '{"key":"SAD-8"}' : attach(args);
  };

  return { calls, run };
}

describe('filing a note in the tracker', () => {
  it('makes a ticket, attaches the picture to it and leaves no file behind', async () => {
    let attached = null;
    const tracker = fakeTracker({
      attach: ([, , file]) => (attached = readFileSync(file, 'utf8')),
    });

    expect(await fileNote(note, tracker.run)).toEqual({ key: 'SAD-8', picture: true });

    const [create, attach] = tracker.calls;
    // words that start with a dash stay the option's value
    expect(create).toEqual([
      'create',
      'SAD',
      '--title=--tree',
      '--description=- floats',
      '--json',
      '--as=Map tour',
    ]);
    expect(attach.slice(0, 2)).toEqual(['attach', 'SAD-8']);
    expect(attached).toBe('png');
    expect(existsSync(attach[2])).toBe(false);
  });

  it('keeps the ticket when its picture cannot follow, and says why', async () => {
    const tracker = fakeTracker({
      attach: () => {
        throw new Error('too big');
      },
    });

    expect(await fileNote(note, tracker.run)).toEqual({
      key: 'SAD-8',
      picture: false,
      problem: 'too big',
    });
  });
});
