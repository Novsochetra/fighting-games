// @vitest-environment happy-dom
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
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
const picked = () => document.querySelector('[data-demo][aria-pressed="true"]').dataset.demo;
const litKeys = () => document.querySelectorAll('.demo-key.done').length;

describe('the demos of How to play', () => {
  let page;
  let view;
  beforeEach(() => {
    page = openPage();
    page.game.settings.hero = 'bokator';
    view = createGameView();
    page.act('help');
    press('[data-page="heroes"]');
    press('[data-help-hero="bokator"]');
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
    press('[data-demo="knee"]');

    expect(picked()).toBe('knee');
    expect(litKeys()).toBe(0);

    playUntilLit(1);
  });

  it('stops as the player goes back to the heroes', () => {
    page.key('Escape');

    expect(openMenu().id).toBe('m-help');
    expect(page.demoStage.isOn()).toBe(false);
  });

  it('is played from the keyboard too', () => {
    page.key('ArrowDown');
    for (let i = 0; i < 20 && selected()?.dataset.demo !== 'knee'; i++) {
      page.key('ArrowDown');
    }

    page.key('Enter');
    expect(picked()).toBe('knee');
    expect(selected().dataset.demo).toBe('knee');
  });

  it('leaves the list where it was scrolled to as a move is picked', () => {
    document.querySelector('.demo-list').scrollTop = 120;
    press('[data-demo="knee"]');

    expect(document.querySelector('.demo-list').scrollTop).toBe(120);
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

  it('plays what a button does on the Controls page', () => {
    page.act('back');
    page.act('back');
    press('[data-page="controls"]');
    expect(picked()).toBe('run');

    playUntilLit(1);
    press('[data-demo="light"]');
    playUntilLit(5);
  });

  it('plays the moves and the special moves of a hero on tabs of their own', () => {
    press('[data-help-tab="moves"]');
    expect(picked()).toBe('L1');

    press('[data-demo="K2"]');
    playUntilLit(2);

    press('[data-help-tab="special"]');
    expect(picked()).toBe('S1');
    playUntilLit(2);
  });
});
