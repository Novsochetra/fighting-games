// @vitest-environment happy-dom
import { readFileSync } from 'node:fs';
import path from 'node:path';
import { beforeEach, describe, expect, it } from 'vitest';

import { findControls } from '../../../../dev/tour/src/panel.js';
import { wireBar } from '../../../../dev/tour/src/wire-bar.js';

const PAGE = path.join(import.meta.dirname, '../../../../dev/tour/index.html');

let more;
let gameWindow;

beforeEach(() => {
  const [, body] = readFileSync(PAGE, 'utf8').split(/<body>|<\/body>/);
  document.body.innerHTML = body.replace(/<iframe.*?<\/iframe>/s, '');
  more = document.querySelector('[data-more]');
  more.open = true;
  gameWindow = new EventTarget();
  wireBar({
    ...{ controls: findControls(document), time: {}, game: {}, tour: {} },
    ...{ start: () => {}, togglePause: () => {} },
    ...{ doc: document, win: gameWindow, more },
  });
});

describe('the menu of rare controls', () => {
  it('stays open for a click in it and closes for one beside it', () => {
    more.querySelector('input').dispatchEvent(new Event('pointerdown', { bubbles: true }));
    expect(more.open).toBe(true);

    document.body.dispatchEvent(new Event('pointerdown', { bubbles: true }));
    expect(more.open).toBe(false);
  });

  it('closes for a click in the game, whose window is another', () => {
    gameWindow.dispatchEvent(new Event('pointerdown'));

    expect(more.open).toBe(false);
  });

  it('closes on Escape', () => {
    more.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape' }));

    expect(more.open).toBe(false);
  });
});
