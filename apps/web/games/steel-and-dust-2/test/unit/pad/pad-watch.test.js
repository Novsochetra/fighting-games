import { describe, expect, it, vi } from 'vitest';
import { installPadWatch } from '../../../src/pad/pad-watch.js';

function fakeWindow() {
  const document = new EventTarget();
  document.hidden = false;
  const request = vi.fn(() => Promise.resolve());

  return { document, navigator: { wakeLock: { request } }, request };
}

const turn = (window, hidden) => {
  window.document.hidden = hidden;
  window.document.dispatchEvent(new Event('visibilitychange'));
};

describe('a phone that is a pad, put away and taken out', () => {
  it('keeps the screen lit from the start', () => {
    const window = fakeWindow();
    installPadWatch(window, { pad: { releaseAll: vi.fn() } });

    expect(window.request).toHaveBeenCalledWith('screen');
  });

  it('lets go of every button as it is hidden, and asks for the screen again as it comes back', () => {
    const window = fakeWindow();
    const releaseAll = vi.fn();
    installPadWatch(window, { pad: { releaseAll } });

    turn(window, true);
    expect(releaseAll).toHaveBeenCalledTimes(1);

    turn(window, false);
    expect(window.request).toHaveBeenCalledTimes(2);
  });

  it('runs on a phone with no wake lock', () => {
    const window = { ...fakeWindow(), navigator: {} };

    expect(() => installPadWatch(window, { pad: { releaseAll: vi.fn() } })).not.toThrow();
  });
});
