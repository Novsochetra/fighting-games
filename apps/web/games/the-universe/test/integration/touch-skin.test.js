// @vitest-environment happy-dom
import { beforeEach, describe, expect, it } from 'vitest';
import { skinProblems } from '../../../../packages/touch-pad/src/skin-check.js';
import { EXPLORER } from '../../src/data/skins/explorer.js';
import { installTouch } from '../../src/input/touch.js';

const PHONES = [
  ['landscape', { width: 740, height: 360 }, 68],
  ['portrait', { width: 375, height: 667 }, 68],
];

const circleOf = ({ width, height }, { at, size }) => ({
  x: at.x * width + (at.dx ?? 0),
  y: at.y * height + (at.dy ?? 0),
  reach: size / 2,
});

const heard = { pressed: [], released: [] };

function install(size) {
  document.body.innerHTML = '<div id="touch"></div>';
  const layer = document.getElementById('touch');
  Object.defineProperty(layer, 'clientWidth', { value: size.width });
  Object.defineProperty(layer, 'clientHeight', { value: size.height });
  const page = Object.assign(new EventTarget(), {
    innerWidth: size.width,
    innerHeight: size.height,
  });
  const touch = installTouch({
    window: page,
    layer,
    press: (input) => heard.pressed.push(input),
    release: (input) => heard.released.push(input),
    lean: () => {},
  });

  return { layer, touch };
}

beforeEach(() => {
  heard.pressed = [];
  heard.released = [];
});

describe('the explorer skin', () => {
  it('passes the touch pad’s check', () => {
    expect(skinProblems(EXPLORER)).toEqual([]);
  });

  it.each(PHONES)(
    'stays on the screen and clear of the bar of time, in %s',
    (way, size, timeBar) => {
      const circles = EXPLORER.layouts[way].items.map((item) => circleOf(size, item));
      const isClear = ({ x, y, reach }) =>
        x >= reach && x + reach <= size.width && y >= reach && y + reach <= size.height - timeBar;

      expect(circles.filter((circle) => !isClear(circle))).toEqual([]);
    },
  );

  it.each(PHONES)('has no two keys under one thumb at once, in %s', (way, size) => {
    const onlyInShip = ['boost', 'noseUp', 'noseDown'];
    const keys = EXPLORER.layouts[way].items.filter(({ id }) => !onlyInShip.includes(id));
    const circles = keys.map((item) => circleOf(size, item));
    const touching = circles.filter((one) =>
      circles.some(
        (other) =>
          other !== one && Math.hypot(one.x - other.x, one.y - other.y) < one.reach + other.reach,
      ),
    );

    expect(touching).toEqual([]);
  });

  it('hands the game each key as it is pressed and let go', () => {
    const { layer } = install(PHONES[0][1]);
    const rise = layer.querySelector('[data-control="rise"]');
    rise.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true }));
    rise.dispatchEvent(new PointerEvent('pointerup', { bubbles: true }));

    expect(heard).toEqual({ pressed: ['rise'], released: ['rise'] });
  });

  it('shows only when asked, and names the fly key by what it does next', () => {
    const { layer, touch } = install(PHONES[1][1]);
    expect(layer.classList.contains('is-on')).toBe(false);

    touch.show(true);
    touch.label('fly', 'Walk');

    expect(layer.classList.contains('is-on')).toBe(true);
    expect(layer.querySelector('[data-control="fly"]').textContent).toBe('Walk');
  });
});
