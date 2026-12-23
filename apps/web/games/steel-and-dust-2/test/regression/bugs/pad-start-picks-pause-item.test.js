// @vitest-environment happy-dom
import { beforeEach, describe, expect, it } from 'vitest';
import { withButton } from '../../../../../packages/phone-pad/src/buttons.js';
import { createGamepadReader } from '../../../src/input/gamepad.js';
import { openMenu, openPage } from '../../support/menu-page.js';

// START on a phone pad (or any gamepad) in the pause menu always resumed, so a player who moved
// down to Settings and pressed START was thrown back into the fight. START now picks what is
// highlighted, and the pause menu opens on Resume, so START twice still pauses and resumes.
describe('START on a pad in the pause menu', () => {
  let page;
  let reader;

  function press(button) {
    page.phones.pads.set(1, withButton(0, button, true));
    reader.poll();
    page.phones.pads.set(1, 0);
    reader.poll();
  }

  beforeEach(() => {
    page = openPage();
    const { game, menus, ui, phones, seats } = page;
    reader = createGamepadReader({ navigator: phones.navigator, game, menus, ui, seats });
    page.act('hero-moss');
    game.mode = 'pause';
    menus.sync();
  });

  it('opens Settings when Settings is highlighted', () => {
    press('down');
    press('down');
    press('start');

    expect(openMenu().id).toBe('m-settings');
  });

  it('resumes when Resume is highlighted, as it is when the menu opens', () => {
    press('start');

    expect(page.game.mode).toBe('play');
  });
});
