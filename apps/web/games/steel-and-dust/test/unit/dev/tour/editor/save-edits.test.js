import { describe, expect, it } from 'vitest';

import {
  changedMissions,
  createEditSession,
  record,
} from '../../../../../dev/tour/src/editor/edit-session.js';
import { SAVE_ADDRESS, saveEdits } from '../../../../../dev/tour/src/editor/save-edits.js';

const spec = () => ({ zones: [{ fences: [1] }] });
const move = (mission) => ({
  mission,
  ops: [{ op: 'set', zone: 0, list: 'fences', index: 0, path: [], value: 9 }],
  label: '',
});

function edited() {
  const session = createEditSession([spec(), spec(), spec()]);
  [0, 2].forEach((mission) => record(session, move(mission)));

  return session;
}

const answer = (status, json) => ({ ok: status === 200, status, json: async () => json });

describe('saving the edits of the tour', () => {
  it('writes each mission in turn and lets go of each one written', async () => {
    const sent = [];
    const session = edited();
    const result = await saveEdits(async (url, request) => {
      sent.push([url, request.method, JSON.parse(request.body)]);

      return answer(200, { saved: true, files: [`m${sent.length}.js`] });
    }, session);

    expect(result).toEqual({ files: ['m1.js', 'm2.js'], failed: null });
    expect(sent.map(([url, method, body]) => [url, method, body.game, body.mission])).toEqual([
      [SAVE_ADDRESS, 'PUT', 'steel-and-dust', 0],
      [SAVE_ADDRESS, 'PUT', 'steel-and-dust', 2],
    ]);
    expect(changedMissions(session)).toEqual([]);
  });

  it('stops at the first mission refused, keeping it and those after it', async () => {
    const session = edited();
    const result = await saveEdits(
      async () => answer(422, { error: 'worked out in code' }),
      session,
    );

    expect(result).toEqual({ files: [], failed: { mission: 0, message: 'worked out in code' } });
    expect(changedMissions(session)).toEqual([0, 2]);
  });

  it('says so when the dev server is not there', async () => {
    const result = await saveEdits(async () => {
      throw new TypeError('Failed to fetch');
    }, edited());

    expect(result.failed.message).toMatch(/npm run dev/);
  });
});
