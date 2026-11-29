import { describe, expect, it, vi } from 'vitest';
import { createFullscreen, installFullscreen } from '../../src/fullscreen.js';

function fakeDocument({ request = vi.fn(async () => {}) } = {}) {
  const listeners = {};

  return {
    listeners,
    documentElement: { requestFullscreen: request },
    fullscreenElement: null,
    exitFullscreen: vi.fn(),

    addEventListener: (type, listener) => {
      listeners[type] = listener;
    },
  };
}

const settle = () => new Promise((resolve) => setTimeout(resolve, 0));

describe('full screen', () => {
  it('goes full screen without the browser’s bar, and locks a phone to landscape', async () => {
    const document = fakeDocument();
    const screen = { orientation: { lock: vi.fn(async () => {}) } };
    const fullscreen = createFullscreen({ document, screen, lockLandscape: () => true });

    fullscreen.enter();
    await settle();

    expect(document.documentElement.requestFullscreen).toHaveBeenCalledWith({
      navigationUI: 'hide',
    });
    expect(screen.orientation.lock).toHaveBeenCalledWith('landscape');
  });

  it('leaves the orientation alone when asked to, and comes out of full screen on a toggle', async () => {
    const document = fakeDocument();
    const screen = { orientation: { lock: vi.fn(async () => {}) } };
    const fullscreen = createFullscreen({ document, screen });

    fullscreen.toggle();
    await settle();
    expect(screen.orientation.lock).not.toHaveBeenCalled();
    document.fullscreenElement = document.documentElement;
    expect(fullscreen.isActive()).toBe(true);
    fullscreen.toggle();
    expect(document.exitFullscreen).toHaveBeenCalled();
  });

  it('says so where the browser has none, as Safari on iPhone, and does nothing', () => {
    const document = fakeDocument({ request: null });
    const fullscreen = createFullscreen({ document, screen: {} });

    expect(fullscreen.supported).toBe(false);
    expect(() => fullscreen.enter()).not.toThrow();
  });

  it('swallows a browser that refuses, or a lock it does not allow', async () => {
    const refusing = fakeDocument({ request: vi.fn(async () => Promise.reject(new Error('no'))) });
    const throwing = fakeDocument({
      request: () => {
        throw new TypeError('not allowed');
      },
    });
    const screen = { orientation: { lock: vi.fn(async () => Promise.reject(new Error('no'))) } };

    expect(() => createFullscreen({ document: refusing, screen }).enter()).not.toThrow();
    expect(() => createFullscreen({ document: throwing, screen }).enter()).not.toThrow();
    await settle();
  });

  it('toggles on F, not with a modifier or a held key, and tells of every change', () => {
    const document = fakeDocument();
    const window = {
      addEventListener: (type, listener) => (document.listeners[type] = listener),
    };
    const fullscreen = { toggle: vi.fn(), isWaiting: () => false };
    const changed = vi.fn();

    installFullscreen({ window, document, fullscreen, changed });
    document.listeners.keydown({ code: 'KeyF', repeat: false });
    document.listeners.keydown({ code: 'KeyF', repeat: true });
    document.listeners.keydown({ code: 'KeyF', ctrlKey: true });
    document.listeners.fullscreenchange();
    document.listeners.webkitfullscreenchange();

    expect(fullscreen.toggle).toHaveBeenCalledTimes(1);
    expect(changed).toHaveBeenCalledTimes(2);
  });

  it('waits for the next click or key after a browser refused it, as after a pad’s press', async () => {
    const request = vi.fn(async () => Promise.reject(new Error('needs a click')));
    const document = fakeDocument({ request });
    const refused = vi.fn();
    const fullscreen = createFullscreen({ document, screen: {}, refused });

    fullscreen.enter();
    await settle();

    expect(fullscreen.isWaiting()).toBe(true);
    expect(refused).toHaveBeenCalledTimes(1);

    request.mockResolvedValue(undefined);
    const window = { addEventListener: (type, listener) => (document.listeners[type] = listener) };
    installFullscreen({ window, document, fullscreen, changed: vi.fn() });
    document.listeners.pointerdown();
    await settle();

    expect(request).toHaveBeenCalledTimes(2);
    expect(fullscreen.isWaiting()).toBe(false);
  });

  it('takes a key that is not F as the one it waited for, and asks nothing while it waits for none', () => {
    const document = fakeDocument();
    const window = { addEventListener: (type, listener) => (document.listeners[type] = listener) };
    const fullscreen = { toggle: vi.fn(), answerWait: vi.fn(), isWaiting: vi.fn(() => true) };

    installFullscreen({ window, document, fullscreen, changed: vi.fn() });
    document.listeners.keydown({ code: 'Enter' });
    fullscreen.isWaiting.mockReturnValue(false);
    document.listeners.pointerdown();

    expect(fullscreen.answerWait).toHaveBeenCalledTimes(1);
    expect(fullscreen.toggle).not.toHaveBeenCalled();
  });

  it('lets the click that answered a wait go on without toggling back out, and then toggles again', async () => {
    const document = fakeDocument();
    const fullscreen = createFullscreen({ document, screen: {} });

    fullscreen.answerWait();
    document.fullscreenElement = document.documentElement;
    fullscreen.toggle();

    expect(document.exitFullscreen).not.toHaveBeenCalled();

    fullscreen.settle();
    fullscreen.toggle();

    expect(document.exitFullscreen).toHaveBeenCalledTimes(1);
  });

  it('settles a press with no click after it once the finger lifts', () => {
    vi.useFakeTimers();
    const document = fakeDocument();
    const window = {
      addEventListener: (type, listener) => (document.listeners[type] = listener),
      setTimeout,
    };
    const fullscreen = { toggle: vi.fn(), isWaiting: () => false, settle: vi.fn() };

    installFullscreen({ window, document, fullscreen, changed: vi.fn() });
    document.listeners.pointerup();

    expect(fullscreen.settle).not.toHaveBeenCalled();

    vi.runAllTimers();
    vi.useRealTimers();

    expect(fullscreen.settle).toHaveBeenCalledTimes(1);
  });
});
