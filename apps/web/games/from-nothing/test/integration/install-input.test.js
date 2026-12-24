// @vitest-environment happy-dom
import { beforeEach, describe, expect, it } from 'vitest';
import { installInput } from '../../src/input/install-input.js';

let page;
let layer;
let game;
let pressed;

const send = (type, code) => page.dispatchEvent(Object.assign(new Event(type), { code }));
const touch = (type, id) =>
  layer
    .querySelector(`[data-control="${id}"]`)
    .dispatchEvent(new PointerEvent(type, { bubbles: true }));

beforeEach(() => {
  document.body.innerHTML = '<div id="touch"></div>';
  layer = document.getElementById('touch');
  page = Object.assign(new EventTarget(), { innerWidth: 844, innerHeight: 390 });
  game = { keys: new Set(), ground: { fly: false }, stick: { x: 0, y: 0 } };
  pressed = [];
  installInput({ window: page, layer, game, ui: { pressKey: ({ code }) => pressed.push(code) } });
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

  it('rises only while the key is held, and flies or walks by turns', () => {
    touch('pointerdown', 'rise');
    expect(game.keys.has('Space')).toBe(true);

    touch('pointerup', 'rise');
    expect(game.keys.has('Space')).toBe(false);

    touch('pointerdown', 'fly');
    expect(game.ground.fly).toBe(true);
  });
});
