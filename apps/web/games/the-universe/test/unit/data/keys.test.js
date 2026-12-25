import { describe, expect, it } from 'vitest';
import { capOf } from '../../../src/data/cap-names.js';
import { KEY_GUIDE } from '../../../src/data/keys.js';
import { shortcutFor } from '../../../src/input/shortcuts.js';

const ARROWS = ['ArrowLeft', 'ArrowUp', 'ArrowDown', 'ArrowRight'];
const MOVING = ['KeyW', 'KeyA', 'KeyS', 'KeyD', 'KeyE', 'KeyX', 'ShiftLeft', 'Space'];
const HELD = [...MOVING, 'KeyQ', 'KeyR', ...ARROWS];
const EVERYWHERE = ['time', 'screen'];

describe('the guide to the keys', () => {
  it('names only keys that do something there', () => {
    const idle = KEY_GUIDE.flatMap(({ id, keys }) =>
      keys
        .flatMap(({ codes }) => codes)
        .filter((code) => !HELD.includes(code))
        .filter((code) => {
          const isScreenKey = EVERYWHERE.includes(id);

          return !shortcutFor(code, {
            situation: isScreenKey ? 'orbit' : id,
            isPanelOpen: isScreenKey,
          });
        })
        .map((code) => `${id}: ${code}`),
    );

    expect(idle).toEqual([]);
  });

  it('writes a key the way it is printed on a keyboard', () => {
    expect(['KeyF', 'Digit1', 'ShiftLeft', 'Escape', 'Space'].map(capOf)).toEqual([
      'F',
      '1',
      'Shift',
      'Esc',
      'Space',
    ]);
  });
});
