// @vitest-environment happy-dom
import { beforeEach, describe, expect, it } from 'vitest';
import { installInput } from '../../src/input/install-input.js';
import { phonePage } from '../support/phone-page.js';

let page;
let layer;
let game;
let pressed;
let ran;

const send = (type, code) => page.dispatchEvent(Object.assign(new Event(type), { code }));
const touch = (type, id) =>
  layer
    .querySelector(`[data-control="${id}"]`)
    .dispatchEvent(new PointerEvent(type, { bubbles: true }));

beforeEach(() => {
  document.body.innerHTML = `<div id="touch"></div><canvas id="view" tabindex="0"></canvas>
    <button id="play">Play</button><dialog><button id="inside">Close</button></dialog>`;
  layer = document.getElementById('touch');
  page = phonePage({ isUpright: false, document });
  game = { keys: new Set(), ground: { fly: false }, stick: { x: 0, y: 0 } };
  pressed = [];
  ran = [];
  installInput({
    window: page,
    layer,
    game,
    view: document.getElementById('view'),
    ui: { pressKey: ({ code }) => pressed.push(code), run: (command) => ran.push(command) },
  });
});

describe('the keyboard and the touch pad', () => {
  it('hands each key to the screen, and lets go of it as it comes up', () => {
    game.keys.add('KeyW');
    send('keydown', 'KeyM');
    send('keyup', 'KeyW');

    expect(pressed).toEqual(['KeyM']);
    expect(game.keys.size).toBe(0);
  });

  it('lets go of every key as the window loses the player', () => {
    game.keys.add('KeyW').add('Space');
    page.dispatchEvent(new Event('blur'));

    expect(game.keys.size).toBe(0);
  });

  it.each([
    ['rise', 'Space'],
    ['sink', 'KeyX'],
    ['noseUp', 'KeyE'],
    ['noseDown', 'KeyX'],
    ['boost', 'ShiftLeft'],
  ])('holds the key of %s only while it is touched', (control, code) => {
    touch('pointerdown', control);
    expect(game.keys.has(code)).toBe(true);

    touch('pointerup', control);
    expect(game.keys.has(code)).toBe(false);
  });

  it('flies or walks with the same command as the keyboard', () => {
    touch('pointerdown', 'fly');

    expect(ran).toEqual(['fly']);
  });
});

describe('a button clicked with the mouse', () => {
  const click = (id, detail) => {
    const button = document.getElementById(id);
    button.focus();
    button.dispatchEvent(new MouseEvent('click', { bubbles: true, detail }));
  };

  it('gives the keys back to the world, so Space does not press it again', () => {
    click('play', 1);

    expect(document.activeElement.id).toBe('view');
  });

  it('keeps the focus when the keyboard pressed it, or inside a dialog', () => {
    click('play', 0);
    expect(document.activeElement.id).toBe('play');

    click('inside', 1);
    expect(document.activeElement.id).toBe('inside');
  });
});
