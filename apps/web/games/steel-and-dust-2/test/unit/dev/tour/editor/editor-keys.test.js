import { describe, expect, it, vi } from 'vitest';

import { editorKey } from '../../../../../dev/tour/src/editor/editor-keys.js';

const actions = () =>
  Object.fromEntries(
    [
      'toggle',
      'undo',
      'redo',
      'save',
      'copy',
      'nudge',
      'remove',
      'behind',
      'cycle',
      'escape',
      'pan',
    ].map((name) => [name, vi.fn(() => true)]),
  );

const key = (name, extra = {}) => ({ key: name, target: null, ...extra });

describe("the scene editor's keys", () => {
  it('turns editing on with E, and leaves every other key to the tour until then', () => {
    const doing = actions();

    expect(editorKey(key('e'), { editing: false, picked: null, actions: doing })).toBe(true);
    expect(editorKey(key('ArrowLeft'), { editing: false, picked: null, actions: doing })).toBe(
      false,
    );
    expect(doing.toggle).toHaveBeenCalled();
  });

  it('nudges what is picked, a screen along the road when nothing is', () => {
    const doing = actions();
    editorKey(key('ArrowUp', { shiftKey: true }), { editing: true, picked: {}, actions: doing });
    editorKey(key('ArrowRight'), { editing: true, picked: null, actions: doing });

    expect(doing.nudge).toHaveBeenCalledWith(0, -8);
    expect(doing.pan).toHaveBeenCalledWith(1);
  });

  it('saves, undoes and copies with ⌘ or Ctrl, even from a field', () => {
    const doing = actions();
    const field = { matches: () => true };
    editorKey(key('s', { metaKey: true, target: field }), {
      editing: true,
      picked: null,
      actions: doing,
    });
    editorKey(key('z', { ctrlKey: true, shiftKey: true }), {
      editing: true,
      picked: null,
      actions: doing,
    });
    editorKey(key('d', { metaKey: true }), { editing: true, picked: {}, actions: doing });

    expect(doing.save).toHaveBeenCalled();
    expect(doing.redo).toHaveBeenCalled();
    expect(doing.copy).toHaveBeenCalled();
    expect(
      editorKey(key('e', { target: field }), { editing: true, picked: null, actions: doing }),
    ).toBe(false);
  });
});
