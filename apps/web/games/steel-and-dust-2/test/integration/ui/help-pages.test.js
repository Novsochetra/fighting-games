// @vitest-environment happy-dom
import { beforeEach, describe, expect, it } from 'vitest';
import { openMenu, openPage, selected } from '../../support/menu-page.js';

const title = () => document.getElementById('helpTitle').textContent.trim();
const openTab = () => document.querySelector('#helpTabs [aria-selected="true"]')?.textContent;
const press = (query) => document.querySelector(query).click();

describe('the pages of How to play', () => {
  let page;
  let key;
  beforeEach(() => {
    page = openPage();
    key = page.key;
    page.game.settings.hero = 'breakspin';
    page.act('help');
  });

  it('go down to a hero and back up one page at a time', () => {
    press('[data-page="heroes"]');
    expect(title()).toBe('Heroes');

    press('[data-help-hero="moss"]');
    expect(title()).toBe('Moss Shade');
    expect(openTab()).toBe('Combos');

    page.act('back');
    expect(title()).toBe('Heroes');
    page.act('back');
    expect(title()).toBe('How to play');
    page.act('back');
    expect(openMenu().id).toBe('m-title');
  });

  it("put the player's own hero first, and every hero once", () => {
    press('[data-page="heroes"]');
    const heroes = [...document.querySelectorAll('[data-help-hero]')].map(
      ({ dataset }) => dataset.helpHero,
    );

    expect(heroes[0]).toBe('breakspin');
    expect(new Set(heroes).size).toBe(13);
    expect(heroes).toHaveLength(13);
  });

  it('show the first hero for a saved hero the game does not know', () => {
    page.game.settings.hero = 'gone';
    press('[data-page="heroes"]');

    expect(document.querySelector('.help-own').dataset.helpHero).toBe('moss');
  });

  it('are walked with the keys, and Back lands on the button that led down', () => {
    key('ArrowRight');
    expect(selected().dataset.page).toBe('heroes');
    key('Enter');
    key('ArrowDown');
    key('Enter');
    expect(title()).toBe('Moss Shade');

    key('Escape');
    expect(selected().dataset.helpHero).toBe('moss');
    key('Escape');
    expect(selected().dataset.page).toBe('heroes');
  });

  it('turn their tabs with left and right from anywhere on them', () => {
    press('[data-page="heroes"]');
    press('[data-help-hero="moss"]');
    key('ArrowDown');
    key('ArrowRight');
    expect(openTab()).toBe('Moves');
    expect(selected().dataset.demo).toBe('L1');

    key('ArrowRight');
    key('ArrowRight');
    expect(openTab()).toBe('Special');
  });

  it('open Controls on the buttons the player has in hand', () => {
    page.ui.noteInput('pad');
    press('[data-page="controls"]');
    expect(openTab()).toBe('Pad');
    page.act('back');

    page.ui.noteInput('key');
    press('[data-page="controls"]');
    expect(openTab()).toBe('Keys');
  });

  it('tick as a button is picked', () => {
    page.audio.sfx.mockClear();
    press('[data-page="tips"]');

    expect(page.audio.sfx.mock.calls).toEqual([['ui']]);
  });

  it('start from the first one each time How to play opens', () => {
    press('[data-page="tips"]');
    page.act('back');
    page.act('back');
    page.act('help');

    expect(title()).toBe('How to play');
    expect(document.getElementById('helpTabs').hidden).toBe(true);
  });
});
