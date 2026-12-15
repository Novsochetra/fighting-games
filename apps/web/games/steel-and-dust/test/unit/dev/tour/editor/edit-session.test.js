import { describe, expect, it } from 'vitest';

import {
  changedMissions,
  createEditSession,
  record,
  redo,
  restoreSteps,
  saveRequest,
  specOf,
  storedSteps,
  undo,
} from '../../../../../dev/tour/src/editor/edit-session.js';
import { specFingerprint } from '../../../../../dev/tour/src/editor/spec-ops.js';

const spec = (x) => ({ zones: [{ fences: [x] }] });
const move = (value) => ({
  mission: 1,
  ops: [{ op: 'set', zone: 0, list: 'fences', index: 0, path: [], value }],
  label: `to ${value}`,
});

describe('the edits of a tour not saved yet', () => {
  it('undoes and redoes one step at a time', () => {
    const session = createEditSession([spec(10), spec(300)]);
    record(session, move(310));
    record(session, move(320));

    expect(specOf(session, 1).zones[0].fences).toEqual([320]);
    undo(session);
    expect(specOf(session, 1).zones[0].fences).toEqual([310]);
    redo(session);
    expect(specOf(session, 1).zones[0].fences).toEqual([320]);
    expect(changedMissions(session)).toEqual([1]);
    expect(specOf(session, 0)).toEqual(spec(10));
  });

  it('sends a save the spec it was made on and every step', () => {
    const session = createEditSession([spec(10), spec(300)]);
    record(session, move(310));

    expect(saveRequest(session, 1)).toEqual({
      mission: 1,
      base: specFingerprint(spec(300)),
      ops: move(310).ops,
    });
  });

  it('brings kept steps back after a reload only onto the spec they were made on', () => {
    const session = createEditSession([spec(10), spec(300)]);
    record(session, move(310));
    const kept = storedSteps(session);

    const same = createEditSession([spec(10), spec(300)]);
    expect(restoreSteps(same, kept)).toEqual([]);
    expect(specOf(same, 1).zones[0].fences).toEqual([310]);
    expect(same.steps[0].label).toBe('to 310');

    const changed = createEditSession([spec(10), spec(305)]);
    expect(restoreSteps(changed, kept)).toEqual([1]);
    expect(changed.steps).toEqual([]);
  });
});
