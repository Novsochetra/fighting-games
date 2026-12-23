// @vitest-environment happy-dom
import { beforeEach, describe, expect, it } from 'vitest';
import { openMenu, selected } from '../../support/menu-page.js';
import {
  button,
  count,
  device,
  heading,
  note,
  openPlayersPage,
  seatButton,
  seatCard,
} from '../../support/players-screen.js';

const SAVED = {
  mission: 3,
  score: 6200,
  coins: 57,
  playTime: 14400,
  continues: 1,
  lives: 3,
  ultMeter: 40,
};
const BUTTON_A = 0;
const START = 9;

let page;

beforeEach(() => {
  page = openPlayersPage();
});

describe('Who plays? for one player', () => {
  it('opens on Start with the keyboard ready, so Enter plays alone', () => {
    page.key('Enter');
    expect(openMenu().id).toBe('m-players');
    expect([device(1), device(2), count()]).toEqual(['Keyboard', 'Not playing', '1 player']);
    expect(selected()).toBe(button('startPlayers'));
    page.key('Enter');
    expect(heading()).toBe('Choose your hero');
    page.key('Enter');
    page.menus.sync();

    expect(page.game.mode).toBe('play');
    expect(page.game.partner).toBeNull();
  });

  it('gives Player 1 to the gamepad that opened it, whose START then starts', () => {
    page.press(0, START);
    expect(openMenu().id).toBe('m-players');
    expect(device(1)).toBe('Gamepad');
    page.press(0, START);

    expect(openMenu().id).toBe('m-heroes');
    expect(page.seats.partner).toBeNull();
  });

  it('lets a phone play as Player 1', () => {
    page.act('play');
    page.scanInBox(1, 1);
    expect(device(1)).toBe('Phone');
    page.pressPhone(1, 'a');
    page.pressPhone(1, 'a');
    page.menus.sync();
    page.holdPhone(1, 'right');

    expect(page.game.mode).toBe('play');
    expect(page.game.input.held.right).toBe(true);
  });
});

describe('Who plays? for two', () => {
  it('seats Player 2 on this keyboard, and lets them leave again', () => {
    page.key('Enter');
    button('shareKeys').click();
    expect([note(1), note(2)]).toEqual(['W A S D keys · Ready', 'Arrow keys · Ready']);
    expect(count()).toBe('2 players');
    expect(selected()).toBe(button('startPlayers'));
    expect(button('shareKeys').hidden).toBe(true);
    button('dropPartner').click();

    expect(device(2)).toBe('Not playing');
    expect(count()).toBe('1 player');
  });

  it('has each player pick a Shade, Player 1 first, and gives Player 2 the arrow keys', () => {
    page.act('play');
    page.act('shareKeys');
    page.act('startPlayers');
    expect(heading()).toBe('Player 1: choose your hero');
    page.act('hero-bokator');
    expect(heading()).toBe('Player 2: choose your hero');
    page.act('hero-angkor');
    page.menus.sync();
    page.key('ArrowLeft');
    page.key('KeyD');

    expect(page.game.settings.hero).toBe('bokator');
    expect(page.game.partner.heroId).toBe('angkor');
    expect(page.game.coop.input.held.left).toBe(true);
    expect(page.game.input.held.left).toBeFalsy();
    expect(page.game.input.held.right).toBe(true);
  });

  it('seats a gamepad on START, which cannot start the run for Player 1', () => {
    page.key('Enter');
    page.press(0, START);
    expect(device(2)).toBe('Gamepad');
    page.press(0, BUTTON_A);

    expect(openMenu().id).toBe('m-players');
  });

  it('seats the phone that scans in the box of Player 2, and it picks its own Shade', () => {
    page.key('Enter');
    page.scanInBox(2, 1);
    expect(device(2)).toBe('Phone');
    expect(page.phones.toldSeats).toEqual([2, 0, 0, 0]);
    expect(selected()).toBe(button('startPlayers'));
    page.key('Enter');
    page.pressPhone(1, 'a');
    expect(heading()).toBe('Player 1: choose your hero');
    page.key('Enter');
    expect(heading()).toBe('Player 2: choose your hero');
    page.pressPhone(1, 'a');
    page.menus.sync();
    page.holdPhone(1, 'right');

    expect(page.game.mode).toBe('play');
    expect(page.game.coop.input.held.right).toBe(true);
    expect(page.game.input.held.right).toBeFalsy();
  });

  it('seats two phones, each in the box it scanned, in either order', () => {
    page.key('Enter');
    page.scanInBox(2, 1);
    page.scanInBox(1, 2);

    expect(page.phones.toldSeats).toEqual([2, 1, 0, 0]);

    expect([device(1), device(2), count()]).toEqual(['Phone', 'Phone', '2 players']);
  });

  it('names the phone first among the ways in for Player 2, and the keyboard last', () => {
    page.key('Enter');
    const words = seatCard(2).textContent;

    expect(seatButton(2).textContent).toBe('Use a phone');
    expect(words.indexOf('Use a phone')).toBeLessThan(words.indexOf('share this keyboard'));
  });

  it('keeps Start picked when the mouse rests on sharing the keyboard', () => {
    page.key('Enter');
    const move = new Event('pointermove', { bubbles: true });
    button('shareKeys').dispatchEvent(Object.assign(move, { pointerType: 'mouse' }));
    expect(selected()).toBe(button('startPlayers'));
    page.key('Enter');

    expect(heading()).toBe('Choose your hero');
  });

  it('empties the seat of a phone that goes, and tells a removed phone it has none', () => {
    page.act('play');
    page.scanInBox(2, 1);
    button('dropPartner').click();
    expect(page.phones.toldSeats).toEqual([0, 0, 0, 0]);
    page.phones.askSeat(1, 2);
    page.phones.pads.drop(1);
    page.poll();

    expect(device(2)).toBe('Not playing');
  });

  it('continues a saved mission with two, and keeps the saved run as it was', () => {
    page = openPlayersPage({ checkpoint: SAVED });
    page.act('continueSaved');
    page.act('shareKeys');
    page.act('startPlayers');
    page.act('hero-moss');
    page.act('hero-ember');

    expect(page.game).toMatchObject({ mode: 'play', missionIndex: 3, score: 6200, lives: 3 });
    expect(page.game.partner.heroId).toBe('ember');
    expect(page.game.checkpoint).toEqual(SAVED);
    expect(page.saveRun).not.toHaveBeenCalled();
  });

  it('plays alone again once Player 2 is removed', () => {
    page.act('play');
    page.act('shareKeys');
    page.act('startPlayers');
    page.key('Escape');
    expect(openMenu().id).toBe('m-players');
    page.act('dropPartner');
    page.act('startPlayers');
    page.act('hero-moss');

    expect(page.game.mode).toBe('play');
    expect(page.game.coop).toBeNull();
  });
});
