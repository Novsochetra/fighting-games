import { describe, expect, it, vi } from 'vitest';
import { installAudioUnlock } from '../../src/install-unlock.js';

function listened() {
  const listeners = new Map();
  const options = new Map();

  return {
    listeners,
    options,

    addEventListener(type, listener, how) {
      listeners.set(type, listener);
      options.set(type, how);
    },
  };
}

function installed() {
  const window = listened();
  const document = { hidden: false, ...listened() };
  const audio = { unlock: vi.fn(), suspend: vi.fn(), resume: vi.fn() };

  installAudioUnlock({ window, document, audio });

  return { audio, window, document };
}

function hide(document, hidden) {
  document.hidden = hidden;
  document.listeners.get('visibilitychange')();
}

describe('the audio unlock on the page', () => {
  it.each(['touchend', 'pointerup', 'click', 'keydown'])('unlocks the sound on a %s', (gesture) => {
    const { audio, window } = installed();

    window.listeners.get(gesture)({ type: gesture });

    expect(audio.unlock).toHaveBeenCalledTimes(1);
  });

  it('hears a gesture before a part of the page can stop it', () => {
    const { window } = installed();

    for (const how of window.options.values()) {
      expect(how).toEqual({ capture: true, passive: true });
    }
  });

  it('rests the sound while the page is hidden and wakes it after', () => {
    const { audio, document } = installed();

    hide(document, true);

    expect(audio.suspend).toHaveBeenCalledTimes(1);
    expect(audio.resume).not.toHaveBeenCalled();

    hide(document, false);

    expect(audio.resume).toHaveBeenCalledTimes(1);
  });
});
