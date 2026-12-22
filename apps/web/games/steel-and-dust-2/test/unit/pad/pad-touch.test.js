// @vitest-environment happy-dom
import { describe, expect, it, vi } from 'vitest';
import { createPadTouchActions, installPadKeys } from '../../../src/pad/pad-touch.js';
import { createTestGame } from '../../support/test-game.js';

function fakePad() {
  const held = new Map();

  return { held, set: (name, on) => held.set(name, on) };
}

const audio = { unlock: vi.fn() };

describe('the touch controls of a phone that is a pad', () => {
  it('press each move’s button on a standard pad, as the gamepad reader plays it', () => {
    const pad = fakePad();
    const actions = createPadTouchActions({ pad, game: createTestGame(), audio });

    for (const move of ['jump', 'dash', 'light', 'heavy', 'ult']) {
      actions.press(move);
    }

    expect(Object.fromEntries(pad.held)).toEqual({ a: true, b: true, x: true, y: true, r: true });

    actions.release('light');

    expect(pad.held.get('x')).toBe(false);
  });

  it('hold a direction on the d-pad, and press nothing for an input a pad has no button for', () => {
    const pad = fakePad();
    const actions = createPadTouchActions({ pad, game: createTestGame(), audio });

    actions.steer('left', true);
    actions.press('pause');

    expect(Object.fromEntries(pad.held)).toEqual({ left: true });
  });

  it('give the pad START, held as long as the thumb is on it', () => {
    const pad = fakePad();
    const start = document.createElement('button');
    start.dataset.padKey = 'start';
    installPadKeys([start], { pad, audio });

    start.dispatchEvent(new PointerEvent('pointerdown', { pointerId: 1 }));

    expect(pad.held.get('start')).toBe(true);
    expect(start.classList.contains('on')).toBe(true);

    start.dispatchEvent(new PointerEvent('pointerup', { pointerId: 1 }));

    expect(pad.held.get('start')).toBe(false);
    expect(start.classList.contains('on')).toBe(false);
  });
});
