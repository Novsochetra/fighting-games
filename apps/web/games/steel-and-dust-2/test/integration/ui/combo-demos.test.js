// @vitest-environment happy-dom
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { HEROES } from '../../../src/data/heroes.js';
import { hasDemos } from '../../../src/data/move-demos/index.js';
import { createView } from '../../../src/render/create-view.js';
import { FakeImage } from '../../support/fake-image.js';
import { openMenu, openPage, selected } from '../../support/menu-page.js';
import { createRecordingContext } from '../../support/recording-canvas.js';

function createCanvas(width, height) {
  const canvas = Object.assign(document.createElement('canvas'), { width, height });
  const { context } = createRecordingContext(canvas);
  canvas.getContext = () => context;

  return canvas;
}

const createGameView = () =>
  createView({
    context: createCanvas(768, 432).getContext('2d'),
    createCanvas,
    createImage: () => new FakeImage(),
    baseUrl: '',
  });

const press = (query) => document.querySelector(query).click();
const picked = () => document.querySelector('[data-demo][aria-selected="true"]').dataset.demo;
const litKeys = () => document.querySelectorAll('.demo-key.done').length;

describe('the demos of How to play', () => {
  let page;
  let view;
  beforeEach(() => {
    page = openPage();
    page.game.settings.hero = 'bokator';
    view = createGameView();
    page.game.settings.hero = 'bokator';
    page.act('help');
    press('[data-tab="combos"]');
  });

  afterEach(() => vi.restoreAllMocks());

  function playFrames(count) {
    for (let i = 0; i < count; i++) {
      page.demoStage.frame(1, view);
    }
  }

  // a demo starts over by itself, so its keys are read as soon as so many are lit
  function playUntilLit(count) {
    for (let i = 0; i < 400 && litKeys() < count; i++) {
      playFrames(1);
    }

    expect(litKeys()).toBe(count);
  }

  it('plays the first combo of the hero on a screen of its own', () => {
    expect(page.demoStage.isOn()).toBe(true);
    expect(picked()).toBe('sky');

    playUntilLit(4);
    expect(document.querySelector('.demo-screen canvas')).not.toBeNull();
  });

  it('plays the move picked, from its first key', () => {
    playFrames(200);
    press('[data-demo="S1"]');

    expect(picked()).toBe('S1');
    expect(litKeys()).toBe(0);

    playUntilLit(2);
  });

  it('stops as the player leaves the tab or the menu', () => {
    press('[data-tab="tips"]');
    expect(page.demoStage.isOn()).toBe(false);

    press('[data-tab="combos"]');
    expect(page.demoStage.isOn()).toBe(true);
    page.key('Escape');
    expect(openMenu().id).toBe('m-title');
    expect(page.demoStage.isOn()).toBe(false);
  });

  it('is played from the keyboard too', () => {
    press('[data-demo-hero="bokator"]');
    page.key('ArrowDown');
    for (let i = 0; i < 20 && selected()?.dataset.demo !== 'knee'; i++) {
      page.key('ArrowDown');
    }

    page.key('Enter');
    expect(picked()).toBe('knee');
    expect(selected().dataset.demo).toBe('knee');
  });

  it("keeps the player's own game and hero as they were", () => {
    const { game } = page;
    const { hero } = game.settings;
    playFrames(200);

    expect(game.mode).toBe('title');
    expect(game.settings.hero).toBe(hero);
    expect(page.saveSettings).not.toHaveBeenCalled();
    expect(page.saveRun).not.toHaveBeenCalled();
  });

  it('plays what a button does on the Controls tab, over the tables of keys', () => {
    press('[data-tab="controls"]');
    expect(picked()).toBe('run');
    expect(document.getElementById('helpBody').textContent).toContain('Gamepad');

    playUntilLit(1);
    press('[data-demo="light"]');
    playUntilLit(5);
  });

  it('plays the moves of a hero on the Moves tab', () => {
    press('[data-tab="moves"]');
    press('[data-demo-hero="bokator"]');
    expect(picked()).toBe('L1');

    press('[data-demo="K2"]');
    playUntilLit(2);
  });

  it('keeps the picked hero in the middle of the row of heroes, and brings the picture in sight', () => {
    vi.spyOn(HTMLElement.prototype, 'offsetLeft', 'get').mockReturnValue(500);
    vi.spyOn(HTMLElement.prototype, 'offsetWidth', 'get').mockReturnValue(100);
    vi.spyOn(HTMLElement.prototype, 'clientWidth', 'get').mockReturnValue(200);
    const broughtInSight = vi.spyOn(HTMLElement.prototype, 'scrollIntoView');
    const isPictureShown = () =>
      broughtInSight.mock.contexts.some(({ classList }) => classList.contains('demo-show'));

    press('[data-tab="moves"]');
    expect(isPictureShown()).toBe(false);

    press('[data-demo-hero="moss"]');
    expect(document.querySelector('.hero-tabs').scrollLeft).toBe(450);
    expect(isPictureShown()).toBe(true);
  });

  it("keeps the table of moves for the player's own hero while his are not played out", () => {
    const { id } = HEROES.find((hero) => !hasDemos(hero.id));
    page.game.settings.hero = id;
    press('[data-tab="moves"]');

    expect(document.querySelector('table.moves')).not.toBeNull();
    expect(document.querySelector(`[data-demo-hero="${id}"]`)).not.toBeNull();
    expect(page.demoStage.isOn()).toBe(false);
  });

  it("opens on the player's new hero after one without demos was picked", () => {
    const { id } = HEROES.find((hero) => !hasDemos(hero.id));
    page.game.settings.hero = id;
    press('[data-tab="moves"]');
    press(`[data-demo-hero="${id}"]`);
    page.key('Escape');

    page.game.settings.hero = 'moss';
    page.act('help');

    expect(document.querySelector('[data-demo-hero][aria-selected="true"]').dataset.demoHero).toBe(
      'moss',
    );
  });
});
