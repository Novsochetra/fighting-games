import { describe, expect, it } from 'vitest';
import { createHistory, record, redo, undo } from '../../../src/edit/history.js';

describe('the undo history', () => {
  it('steps back and on through what was recorded', () => {
    const history = record(record(createHistory('a'), 'b'), 'c');

    expect(undo(history).present).toBe('b');
    expect(undo(undo(history)).present).toBe('a');
    expect(redo(undo(undo(history))).present).toBe('b');
  });

  it('forgets what was undone once something new is recorded, and leaves the ends as they are', () => {
    const history = record(undo(record(createHistory('a'), 'b')), 'c');

    expect(history.future).toEqual([]);
    expect(undo(createHistory('a')).present).toBe('a');
    expect(redo(history)).toBe(history);
    expect(record(history, history.present)).toBe(history);
  });
});
