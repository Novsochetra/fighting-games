// @vitest-environment happy-dom
import { beforeEach, describe, expect, it } from 'vitest';
import { KEY_GUIDE } from '../../src/data/keys.js';
import { pressCaps } from '../../src/hud/key-caps.js';
import { createKeyGuide } from '../../src/hud/key-guide.js';
import { createKeyStrip } from '../../src/hud/key-strip.js';

const find = (selector) => document.querySelector(selector);

beforeEach(() => {
  document.body.innerHTML = `<ul id="hints"></ul>
    <dialog id="guide"><button id="guideClose"></button><div id="guideSheet"></div></dialog>`;
});

describe('the guide to the keys', () => {
  it('lists every group, and opens and closes with one command', () => {
    const guide = createKeyGuide(find('#guide'));
    expect(document.querySelectorAll('#guideSheet section')).toHaveLength(KEY_GUIDE.length);

    guide.toggle();
    expect(guide.isOpen).toBe(true);

    find('#guideClose').click();
    expect(guide.isOpen).toBe(false);
  });
});

describe('the keys at the edge of the screen', () => {
  it('change with what the player does', () => {
    const strip = createKeyStrip(find('#hints'));
    strip.show('swim');
    expect(find('#hints').textContent).toContain('Dive');

    strip.show('fly');
    expect(find('#hints').textContent).not.toContain('Dive');

    strip.show('warp');
    expect(find('#hints').children).toHaveLength(0);
  });

  it('light up while their key is held', () => {
    createKeyStrip(find('#hints')).show('swim');
    const cap = find('[data-code="KeyC"]');

    pressCaps(document, 'KeyC', true);
    expect(cap.classList.contains('down')).toBe(true);

    pressCaps(document, 'KeyC', false);
    expect(cap.classList.contains('down')).toBe(false);
  });
});
