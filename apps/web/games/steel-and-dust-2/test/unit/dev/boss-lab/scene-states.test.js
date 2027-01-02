import { describe, expect, it } from 'vitest';
import { createStates } from '../../../../dev/boss-lab/src/scene-states.js';

function fakeStorage(text = null) {
  let kept = text;

  return { getItem: () => kept, setItem: (key, value) => (kept = value) };
}

describe('the marks the user puts on scenes', () => {
  it('are still there when the page is opened again', () => {
    const storage = fakeStorage();
    createStates(storage).set('hammer-hits', 'good');

    const opened = createStates(storage);
    expect(opened.of('hammer-hits')).toBe('good');
    expect(opened.of('gun-hits')).toBe('');
  });

  it('start empty when what the browser kept is broken', () => {
    expect(createStates(fakeStorage('{broken')).of('hammer-hits')).toBe('');
  });
});
