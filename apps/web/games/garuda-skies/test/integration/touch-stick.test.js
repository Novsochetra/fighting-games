// @vitest-environment happy-dom
import { beforeEach, describe, expect, it } from 'vitest';
import { FLIGHT_STICK } from '../../src/data/skins/flight-stick.js';
import { Controls } from '../../src/input/controls.js';
import { installTouch } from '../../src/input/touch.js';

const WIDE = { innerWidth: 844, innerHeight: 390 };
const TALL = { innerWidth: 402, innerHeight: 660 };
const ZONE_TOP = 130;

let layer;
let page;
let controls;

const fix = (node, sizes) =>
  Object.entries(sizes).forEach(([name, value]) =>
    Object.defineProperty(node, name, { configurable: true, get: value }),
  );

const spotOf = (layout, { innerWidth, innerHeight }) => {
  const { at } = FLIGHT_STICK.layouts[layout].items.find(({ kind }) => kind === 'stick');

  return { x: at.x * innerWidth, y: at.y * innerHeight };
};

function standing() {
  const { left, top } = layer.querySelector('.pad-stick').style;

  return { x: parseFloat(left), y: parseFloat(top) + ZONE_TOP };
}

const near = ({ x, y }) => ({ x: expect.closeTo(x), y: expect.closeTo(y) });

beforeEach(() => {
  document.body.innerHTML = '<div id="touch"></div>';
  layer = document.getElementById('touch');
  page = Object.assign(new EventTarget(), WIDE);
  fix(layer, { clientWidth: () => page.innerWidth, clientHeight: () => page.innerHeight });
  fix(HTMLElement.prototype, { offsetTop: () => ZONE_TOP });
  controls = new Controls({ flight: () => null, menu: () => [] }, { device: 'touch' });
});

describe('the touch stick on the page', () => {
  it('stands on the skin’s spot, though its zone starts under the open sky', () => {
    installTouch({ window: page, layer, controls });

    expect(standing()).toEqual(near(spotOf('landscape', WIDE)));
  });

  it('moves to its upright spot as the phone is turned', () => {
    installTouch({ window: page, layer, controls });
    Object.assign(page, TALL);
    page.dispatchEvent(new Event('resize'));

    expect(standing()).toEqual(near(spotOf('portrait', TALL)));
  });

  it('shows in a flight only, and only to a finger', () => {
    const touch = installTouch({ window: page, layer, controls });
    const isOn = () => layer.classList.contains('is-on');
    touch.show(true);
    expect(isOn()).toBe(true);

    touch.show(false);
    expect(isOn()).toBe(false);

    controls.device = 'mouse';
    touch.show(true);
    expect(isOn()).toBe(false);
  });
});
