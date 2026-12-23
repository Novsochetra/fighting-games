import { withButton } from '../../../../packages/phone-pad/src/buttons.js';
import { createGamepadReader } from '../../src/input/gamepad.js';
import { openMenu, openPage } from './menu-page.js';
import { testPad } from './test-pads.js';

export const seatCard = (number) => document.querySelector(`#m-players [data-seat="${number}"]`);
export const seatButton = (number) => seatCard(number).querySelector('.seat-btn');
export const device = (number) => seatCard(number).querySelector('.seat-device').textContent;
export const note = (number) => seatCard(number).querySelector('.seat-note').textContent;
export const count = () => document.getElementById('playersCount').textContent;
export const button = (action) => document.querySelector(`#m-players [data-act="${action}"]`);
export const heading = () => openMenu().querySelector('h2').textContent;

// the page with gamepads and phones to press, for the tests of Who plays?
export function openPlayersPage(options) {
  const page = openPage(options);
  const { game, menus, ui, phones, seats } = page;
  const pads = [];
  const navigator = { getGamepads: () => [...pads, ...phones.pads.read()] };
  const reader = createGamepadReader({ navigator, game, menus, ui, seats });

  function press(index, held) {
    for (const buttons of [[], [held], []]) {
      pads[index] = testPad(index, buttons);
      reader.poll();
    }
  }

  function holdPhone(slot, name) {
    phones.pads.set(slot, withButton(0, name, true));
    reader.poll();
  }

  function pressPhone(slot, name) {
    holdPhone(slot, name);
    phones.pads.set(slot, 0);
    reader.poll();
  }

  function scanInBox(number, slot) {
    seatButton(number).click();
    phones.join(slot);
    reader.poll();
  }

  return { ...page, poll: () => reader.poll(), press, holdPhone, pressPhone, scanInBox };
}
