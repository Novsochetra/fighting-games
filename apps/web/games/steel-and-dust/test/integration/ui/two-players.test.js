// @vitest-environment happy-dom
import { beforeEach, describe, expect, it } from 'vitest';
import { openMenu, openPage } from '../../support/menu-page.js';

function padPressing(start) {
  const buttons = Array.from({ length: 17 }, () => ({ pressed: false, value: 0 }));
  buttons[9] = { pressed: start, value: start ? 1 : 0 };

  return { index: 1, id: 'Pad 1', connected: true, mapping: 'standard', buttons, axes: [] };
}

const heading = () => openMenu().querySelector('h2').textContent;
const centerCard = () => openMenu().querySelector('.hero-card.picked')?.dataset.hero;

describe('2 Players on the real page', () => {
  let page;
  beforeEach(() => {
    page = openPage();
  });

  it('waits for Player 2, then has each player pick a Shade, Player 1 first', () => {
    page.act('twoPlayers');
    expect(openMenu().id).toBe('m-join');
    expect(openMenu().textContent).toContain('press START');
    page.seat.watch([padPressing(false)]);
    page.seat.watch([padPressing(true)]);
    expect(openMenu().id).toBe('m-heroes');
    expect(heading()).toBe('Player 1: choose your hero');
    page.act('hero-bokator');
    expect(heading()).toBe('Player 2: choose your hero');
    expect(centerCard()).not.toBe('bokator');
    page.act('hero-angkor');
    page.menus.sync();
    expect(page.game.mode).toBe('play');
    expect(page.game.settings.hero).toBe('bokator');
    expect(page.game.partner.heroId).toBe('angkor');
    expect(page.seat.device).toMatchObject({ kind: 'pad', name: 'Pad 1' });
  });

  it('lets Player 2 join with a phone linked from the Player 2 panel', () => {
    page.act('twoPlayers');
    page.act('phone');
    expect(openMenu().id).toBe('m-phone');
    page.seat.watch([padPressing(false)]);
    page.seat.watch([padPressing(true)]);
    expect(openMenu().id).toBe('m-heroes');
    page.act('back');
    expect(openMenu().id).toBe('m-title');
  });

  it('gives Player 2 the arrow keys on a shared keyboard', () => {
    page.act('twoPlayers');
    page.act('shareKeys');
    page.act('hero-moss');
    page.act('hero-ember');
    page.menus.sync();
    page.key('ArrowLeft');
    page.key('KeyD');
    expect(page.game.coop.input.held.left).toBe(true);
    expect(page.game.input.held.left).toBeFalsy();
    expect(page.game.input.held.right).toBe(true);
  });

  it('gives the seat up on backing out, and Play is a run for one again', () => {
    page.act('twoPlayers');
    page.key('Escape');
    expect(openMenu().id).toBe('m-title');
    expect(page.seat.waiting).toBe(false);
    page.act('twoPlayers');
    page.act('shareKeys');
    page.key('Escape');
    page.act('play');
    page.act('hero-moss');
    page.menus.sync();
    expect(page.game.coop).toBeNull();
    expect(page.game.partner).toBeNull();
  });
});
