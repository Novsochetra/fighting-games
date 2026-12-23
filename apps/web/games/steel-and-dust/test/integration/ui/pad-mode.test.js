// @vitest-environment happy-dom
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { installPadScreen } from '../../../src/pad/pad-screen.js';
import { openMenu, openPage } from '../../support/menu-page.js';

describe('a phone that is another game’s pad, on the real page', () => {
  let page;
  beforeEach(() => {
    page = openPage();
    page.game.mode = 'pad';
    page.menus.sync();
  });

  it('shows no menu over its controls, and its menu over them on Menu', () => {
    expect(openMenu()).toBeNull();
    expect(document.getElementById('touch').classList.contains('live')).toBe(true);

    page.act('padMenu');
    page.menus.sync();

    expect(openMenu().id).toBe('m-padmenu');
    expect(document.getElementById('menus').dataset.scene).toBe('on');
  });

  it('opens the game’s own Skins screen from its menu, and goes back to the pad', () => {
    page.act('padMenu');
    page.menus.sync();
    document.querySelector('#m-padmenu [data-act="skins"]').click();

    expect(openMenu().id).toBe('m-skins');

    page.act('back');
    expect(openMenu().id).toBe('m-padmenu');

    page.act('back');
    page.menus.sync();
    expect(page.game.mode).toBe('pad');
    expect(openMenu()).toBeNull();
  });

  it('asks who the player is, and takes the one tapped', () => {
    const beSeat = vi.fn();
    installPadScreen({ document, padMode: { beSeat, listen() {} }, act: vi.fn() });
    page.act('padMenu');
    page.menus.sync();
    document.querySelector('#m-padmenu [data-act="padSeat"]').click();
    page.menus.sync();

    expect(openMenu().id).toBe('m-padseat');

    document.querySelector('[data-pad-seat="2"]').click();

    expect(beSeat).toHaveBeenCalledWith(2);
  });

  it('says on its screen how it is linked, offers to join again once closed, and opens its menu', () => {
    const listeners = [];
    const act = vi.fn();
    installPadScreen({
      document,
      padMode: { listen: (listener) => listeners.push(listener) },
      act,
    });
    const status = document.getElementById('padScreenStatus');

    listeners[0]({ status: 'playing', slot: 1, seat: 1, way: 'direct' });

    expect(document.getElementById('padScreen').hidden).toBe(false);
    expect(status.textContent).toBe('Player 1 · on Wi-Fi, direct');
    expect(document.getElementById('padAgain').hidden).toBe(true);

    listeners[0]({ status: 'closed', reason: 'closed', way: 'relay' });
    document.getElementById('padMenuBtn').dispatchEvent(new PointerEvent('pointerup'));

    expect(document.getElementById('padMenuStatus').textContent).toBe('The game closed its room');
    expect(document.getElementById('padAgain').hidden).toBe(false);
    expect(act).toHaveBeenCalledWith('padMenu');
  });
});
