// @vitest-environment happy-dom
import { beforeEach, describe, expect, it } from 'vitest';
import { installHoldButton } from '../../src/hud/hold-button.js';

let button;
let keys;

const send = (type) => button.dispatchEvent(new PointerEvent(type, { bubbles: true }));

beforeEach(() => {
  button = document.createElement('button');
  button.setPointerCapture = () => {};
  keys = new Set();
  installHoldButton(button, keys, 'Space');
});

describe('a button that is held', () => {
  it.each(['pointerup', 'pointercancel', 'lostpointercapture'])(
    'holds its key from the press to %s',
    (end) => {
      send('pointerdown');
      expect(keys.has('Space')).toBe(true);

      send(end);
      expect(keys.has('Space')).toBe(false);
    },
  );
});
