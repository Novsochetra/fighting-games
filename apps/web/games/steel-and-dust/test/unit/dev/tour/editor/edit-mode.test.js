import { describe, expect, it, vi } from 'vitest';

import { holdAgainOnStart, startEditing } from '../../../../../dev/tour/src/editor/edit-mode.js';

function context({ mode = 'play', mission = 3, fadeIn = 0, editing = false } = {}) {
  const game = { mode, fadeIn, stage: {}, camera: { zoom: {} } };

  return {
    editor: { editing, picked: { key: 'old' }, listeners: new Set() },
    live: { game, handle: { view: () => null } },
    tour: { mission },
    time: { paused: false },
    panel: {},
    overlay: { hidden: true, focus: () => {} },
    start: vi.fn(),
    refreshPause: vi.fn(),
    holding: null,
  };
}

describe('editing the scene', () => {
  it('starts the mission picked only when none is under way', () => {
    for (const [mode, mission, starts] of [
      ['play', 3, false],
      ['pause', 3, false],
      ['over', 3, false],
      ['title', 3, true],
      ['clear', 3, true],
      ['play', null, true],
    ]) {
      const editing = context({ mode, mission });
      startEditing(editing);

      expect(editing.start).toHaveBeenCalledTimes(starts ? 1 : 0);
    }
  });

  it('holds the road again once a mission started while editing has played its reveal', () => {
    const restarted = context({ editing: true, fadeIn: 12 });
    holdAgainOnStart(restarted);

    expect(restarted.holding).toEqual({ cameraX: null });
    expect(restarted.editor.picked).toBeNull();

    const still = context({ editing: true, fadeIn: 0 });
    holdAgainOnStart(still);
    expect(still.holding).toBeNull();
  });
});
