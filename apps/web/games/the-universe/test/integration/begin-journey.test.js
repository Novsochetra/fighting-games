// @vitest-environment happy-dom
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { createNarration } from '../../src/hud/narration.js';
import { createStory } from '../../src/hud/story.js';
import { UI } from '../../src/ui.js';

const PAGE = readFileSync(join(import.meta.dirname, '../../index.html'), 'utf8');
const SECOND = 20;
let ui;
let told;

// the whole screen needs a graphics card, so this one has only what the story touches
beforeEach(() => {
  document.body.innerHTML = PAGE.slice(PAGE.indexOf('<body'), PAGE.lastIndexOf('</body>'));
  told = [];

  const sound = {
    tell: (scene, { isSpoken }) => told.push([scene, isSpoken]),
    hush: vi.fn(),
  };
  ui = Object.assign(Object.create(UI.prototype), {
    g: { T: 0, mode: 'cosmic', focus: 0, voyage: {} },
    s: { cfg: { planets: 6 }, changes: [] },
    sound,
    send: vi.fn(),
    refresh: vi.fn(),
    story: createStory({
      narration: createNarration(document.getElementById('narration'), globalThis),
      soundNow: () => sound,
    }),
  });
});

function play(seconds) {
  for (let i = 0; i < seconds * SECOND; i++) {
    ui.tick(1 / SECOND);
  }
}

const words = () => document.getElementById('narration').textContent;

describe('the Begin journey', () => {
  it('opens on nothing, and time starts with the blast after the first line', () => {
    ui.begin();
    play(7);
    expect(told).toEqual([['nothing', true]]);
    expect(ui.g.T).toBe(0);
    expect(words()).toContain('There was nothing.');

    play(1);
    expect(told.at(-1)).toEqual(['bang', true]);
    expect(ui.g.T).toBeGreaterThan(0);
    expect(words()).toContain('everything begins');
  });

  it('tells every scene up to the planets in turn', () => {
    ui.begin();
    play(90);

    expect(told.map(([scene]) => scene)).toEqual([
      'nothing',
      'bang',
      'dark',
      'stars',
      'galaxies',
      'home',
      'giant',
      'dust',
    ]);
    expect(told.every(([, isSpoken]) => isSpoken)).toBe(true);
  });

  it('waits in the silence while time is paused', () => {
    ui.begin();
    ui.setPlay(false);
    play(20);

    expect(told).toEqual([['nothing', true]]);
  });

  it('tells the line of the moment the player jumps to', () => {
    ui.begin();
    ui.moment(1);
    expect(told.at(-1)).toEqual(['bang', true]);
    expect(ui.story.isSilent()).toBe(false);

    ui.moment(1);
    expect(told.at(-1)).toEqual(['dark', true]);
  });

  it('stops the voice as the player drags time', () => {
    ui.begin();
    ui.drag(300);

    expect(ui.sound.hush).toHaveBeenCalled();
    expect(document.getElementById('narration').classList.contains('told')).toBe(false);
  });

  it('has no spoken line at a pace of the player, as time would run past it', () => {
    ui.begin();
    play(8);
    ui.speed = 60;
    play(3);

    expect(told.at(-1)).toEqual(['dark', false]);
  });

  it('has no opening for a player who starts among the planets', () => {
    ui.begin(1001);

    expect(told).toEqual([]);
    expect(ui.g.T).toBe(1001);
  });
});
