// @vitest-environment happy-dom
import { beforeEach, describe, expect, it } from 'vitest';
import { openMenu } from '../../support/menu-page.js';
import {
  button,
  count,
  device,
  openPlayersPage,
  seatButton,
  seatCard,
} from '../../support/players-screen.js';

const START = 9;
const ROOM = { code: 'ABCDEF', link: 'https://a.test/?code=ABCDEF', qr: 'data:image/svg+xml,x' };

const codeBox = (number) => seatCard(number).querySelector('.phone-pair');

let page;

beforeEach(() => {
  page = openPlayersPage();
});

describe('the code for phones on Who plays?', () => {
  const shown = () => [1, 2].filter((number) => !codeBox(number).hidden);

  it('shows in the box that asks for it, and only there', () => {
    page.act('play');
    expect(shown()).toEqual([]);
    expect(page.phones.opened).toBe(0);
    seatButton(2).click();
    expect(shown()).toEqual([2]);
    expect(codeBox(2).textContent).toContain('Getting a code');
    page.phones.tell({ status: 'open', room: ROOM, phones: [] });
    expect(codeBox(2).querySelector('.phone-pair-qr').getAttribute('src')).toBe(ROOM.qr);
    expect(codeBox(2).textContent).toContain('ABCDEF');
    seatButton(1).click();

    expect(shown()).toEqual([1]);
    expect(seatButton(2).textContent).toBe('Use a phone');
  });

  it('goes away on Cancel, and on Back, which leaves the screen the next time', () => {
    page.act('play');
    seatButton(2).click();
    expect(seatButton(2).textContent).toBe('Cancel');
    seatButton(2).click();
    expect(shown()).toEqual([]);
    seatButton(1).click();
    page.key('Escape');
    expect([openMenu().id, shown()]).toEqual(['m-players', []]);
    page.key('Escape');

    expect(openMenu().id).toBe('m-title');
  });

  it('has the phone it seated freed by Remove, in either box', () => {
    page.act('play');
    page.scanInBox(1, 1);
    expect(seatButton(1).textContent).toBe('Remove');
    seatButton(1).click();

    expect(device(1)).toBe('Keyboard');
    expect(page.phones.toldSeats).toEqual([0, 0, 0, 0]);
  });

  it('stays in the box of Player 1 as a gamepad joins, and goes from the box a gamepad takes', () => {
    page.key('Enter');
    seatButton(1).click();
    page.press(0, START);
    expect([device(2), shown()]).toEqual(['Gamepad', [1]]);
    button('dropPartner').click();
    seatButton(2).click();
    page.press(0, START);

    expect([device(2), shown()]).toEqual(['Gamepad', []]);
  });

  it('leaves a phone in with no box open to say who it is', () => {
    page.act('play');
    page.phones.join(1);
    expect(page.seats.seatOfPhone('Phone pad 1')).toBe(0);
    page.phones.askSeat(1, 2);
    page.poll();

    expect(device(2)).toBe('Phone');
  });

  it('is on every touch device, which can be another game’s controller instead', () => {
    page.game.device.coarsePointer = true;
    page.act('play');
    expect(button('shareKeys').hidden).toBe(true);
    expect(device(1)).toBe('This screen');
    seatButton(2).click();
    expect(shown()).toEqual([2]);

    button('join').click();

    expect(openMenu().id).toBe('m-join');
    expect(document.querySelector('.phone-join-code')).not.toBeNull();
    page.act('back');
    expect(openMenu().id).toBe('m-players');
  });

  it('offers a computer no way to be a controller', () => {
    page.act('play');

    expect(button('join').hidden).toBe(true);
  });

  it('seats two phones on a touch device, which then plays neither hero', () => {
    page.game.device.coarsePointer = true;
    page.act('play');
    page.scanInBox(1, 1);
    page.scanInBox(2, 2);

    expect([device(1), device(2), count()]).toEqual(['Phone', 'Phone', '2 players']);
  });
});
