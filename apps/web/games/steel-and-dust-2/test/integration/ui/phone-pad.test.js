// @vitest-environment happy-dom
import { beforeEach, describe, expect, it } from 'vitest';
import { withButton } from '../../../../../packages/phone-pad/src/buttons.js';
import { createGamepadReader } from '../../../src/input/gamepad.js';
import { openMenu, openPage } from '../../support/menu-page.js';
import { createPlayerSeats } from '../../../src/input/player-seats.js';

const ROOM = {
  code: 'ABCDEF',
  link: 'http://192.168.1.20:8765/games/steel-and-dust-2/pad/?code=ABCDEF',
  qr: 'data:image/svg+xml;base64,PHN2Zy8+',
};

const pairText = () => document.getElementById('phonePair').textContent;

describe('a phone as the pad, on the real page', () => {
  let page;
  beforeEach(() => {
    page = openPage();
  });

  it('opens Connect a phone, and shows the room as it opens and closes', () => {
    page.act('phone');

    expect(openMenu().id).toBe('m-phone');
    expect(page.phones.opened).toBe(1);
    expect(pairText()).toContain('Opening a room');

    page.phones.tell({ status: 'open', room: ROOM, phones: [{ slot: 1, way: 'direct' }] });

    expect(document.querySelector('.phone-pair-qr').getAttribute('src')).toBe(ROOM.qr);
    expect(pairText()).toContain('ABCDEF');
    expect(pairText()).toContain('Phone 1 · on Wi-Fi, direct');

    page.phones.tell({
      status: 'open',
      room: ROOM,
      phones: [{ slot: 1, way: 'direct', lag: { usual: 4, worst: 31 } }],
    });

    expect(pairText()).toContain('Phone 1 · on Wi-Fi, direct · 4 ms, up to 31 ms');

    page.phones.tell({ status: 'closed', reason: 'lost' });

    expect(pairText()).toContain('Check your connection');

    page.act('back');

    expect(openMenu().id).toBe('m-title');
  });

  it('opens Connect a phone from the pause menu', () => {
    page.act('hero-moss');
    page.game.mode = 'pause';
    page.menus.sync();
    document.querySelector('#m-pause [data-act="phone"]').click();

    expect(openMenu().id).toBe('m-phone');
    page.act('back');
    expect(openMenu().id).toBe('m-pause');
  });

  it('shows the code on any touch device too, as each can be the screen others play on', () => {
    page.game.device.coarsePointer = true;
    page.act('phone');

    expect(page.phones.opened).toBe(1);
    expect(pairText()).toContain('Opening a room');
    expect(document.querySelector('#m-phone .phone-join-code')).toBeNull();
  });

  it('plays a phone’s presses through the game’s own gamepad reader', () => {
    const { game, menus, ui, phones } = page;
    const reader = createGamepadReader({
      navigator: phones.navigator,
      game,
      menus,
      ui,
      seats: createPlayerSeats(),
    });
    page.act('hero-moss');
    menus.sync();

    phones.pads.set(1, withButton(withButton(0, 'a', true), 'right', true));
    reader.poll();

    expect(reader.state.connected).toBe(true);
    expect(game.input.pressed.jump).toBe(true);
    expect(game.input.held.right).toBe(true);
  });
});
