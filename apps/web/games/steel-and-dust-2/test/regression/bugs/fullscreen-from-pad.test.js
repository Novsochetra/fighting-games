// @vitest-environment happy-dom
import { afterEach, describe, expect, it, vi } from 'vitest';
import { openPage } from '../../support/menu-page.js';

// Full screen picked with a phone pad or a gamepad did nothing: a browser goes full screen only on
// a click or a key on its own computer, and refused the pad's press without a word. Now the button
// asks for that click, and the click goes full screen, even one on the button itself, whose press
// already went full screen before its click came to toggle it out again.
const settle = () => new Promise((resolve) => setTimeout(resolve, 0));

// a browser's full screen: refused until `allow`, as without a click on the computer
function fakeBrowserFullscreen() {
  const browser = { active: false, allow: false };
  const { documentElement } = document;
  Object.defineProperty(document, 'fullscreenElement', {
    configurable: true,
    get: () => (browser.active ? documentElement : null),
  });
  documentElement.requestFullscreen = vi.fn(async () => {
    if (!browser.allow) {
      throw new TypeError('Permissions check failed');
    }

    browser.active = true;
    document.dispatchEvent(new Event('fullscreenchange'));
  });
  document.exitFullscreen = vi.fn(async () => {
    browser.active = false;
    document.dispatchEvent(new Event('fullscreenchange'));
  });

  return browser;
}

const fullscreenButton = () => document.querySelector('#m-title [data-fs]');

describe('Full screen picked with a pad', () => {
  afterEach(() => {
    vi.restoreAllMocks();
    delete document.documentElement.requestFullscreen;
    delete document.exitFullscreen;
    delete document.fullscreenElement;
  });

  it('asks for a click on the computer, and that click on the button itself goes full screen', async () => {
    const browser = fakeBrowserFullscreen();
    const page = openPage();
    page.act('fullscreen');
    await settle();

    expect(browser.active).toBe(false);
    expect(fullscreenButton().textContent).toBe('Click to go full screen');

    browser.allow = true;
    fullscreenButton().dispatchEvent(new PointerEvent('pointerdown', { bubbles: true }));
    await settle();
    fullscreenButton().click();
    await settle();

    expect(browser.active).toBe(true);
    expect(document.exitFullscreen).not.toHaveBeenCalled();
    expect(fullscreenButton().textContent).toBe('Exit full screen');
  });

  it('goes full screen on the next key, and leaves on the button as before', async () => {
    const browser = fakeBrowserFullscreen();
    const page = openPage();
    page.act('fullscreen');
    await settle();

    browser.allow = true;
    window.dispatchEvent(new KeyboardEvent('keydown', { code: 'Space' }));
    window.dispatchEvent(new KeyboardEvent('keyup', { code: 'Space' }));
    await settle();

    expect(browser.active).toBe(true);

    fullscreenButton().click();
    await settle();

    expect(browser.active).toBe(false);
  });
});
