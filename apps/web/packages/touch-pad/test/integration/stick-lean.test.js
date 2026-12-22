// @vitest-environment happy-dom
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { installTouchPad } from '../../src/install-touch-pad.js';
import { renderPad } from '../../src/pad-markup.js';

const STEER = { up: 'up', right: 'right', down: 'down', left: 'left' };
const STICK = { id: 'stick', kind: 'stick', inputs: STEER };

// happy-dom lays nothing out: the stick is a 100px circle at (100, 300) with a knob of 44px, so a
// thumb pushes it 39px at most
const REACH = 39;
const [MIDDLE_X, MIDDLE_Y] = [100, 300];

function stubRects() {
  vi.spyOn(Element.prototype, 'getBoundingClientRect').mockImplementation(() => ({
    left: MIDDLE_X - 50,
    top: MIDDLE_Y - 50,
    right: MIDDLE_X + 50,
    bottom: MIDDLE_Y + 50,
    width: 100,
    height: 100,
  }));
  vi.spyOn(HTMLElement.prototype, 'offsetWidth', 'get').mockImplementation(function width() {
    return this.classList.contains('pad-knob') ? 44 : 100;
  });
}

function install(extra) {
  document.body.innerHTML = '<div id="layer"></div>';
  const layer = document.getElementById('layer');
  const steer = vi.fn();
  renderPad(layer, { items: [STICK] });
  installTouchPad(layer, {
    handler: { press: () => {}, release: () => {}, steer, ...extra },
    stickMode: () => 'fixed',
    stickRest: () => ({ x: 0, y: 0 }),
  });
  const zone = layer.querySelector('.pad-zone');
  const thumb = (type, dx, dy) =>
    zone.dispatchEvent(
      new PointerEvent(type, {
        bubbles: true,
        pointerId: 1,
        clientX: MIDDLE_X + dx,
        clientY: MIDDLE_Y + dy,
      }),
    );

  return { steer, thumb };
}

beforeEach(stubRects);
afterEach(() => vi.restoreAllMocks());

describe('a stick that tells how far it is pushed', () => {
  it('says the lean each way, y down, and nothing once let go', () => {
    const lean = vi.fn();
    const { thumb } = install({ lean });
    thumb('pointerdown', 0, 0);
    thumb('pointermove', REACH / 2, -REACH / 4);
    thumb('pointerup', REACH / 2, -REACH / 4);

    expect(lean.mock.calls).toEqual([
      [0, 0],
      [0.5, -0.25],
      [0, 0],
    ]);
  });

  it('never says more than a full push, however far the thumb goes', () => {
    const lean = vi.fn();
    const { thumb } = install({ lean });
    thumb('pointerdown', 0, 0);
    thumb('pointermove', 300, 400);
    const [x, y] = lean.mock.calls.at(-1);

    expect(x).toBeCloseTo(0.6);
    expect(y).toBeCloseTo(0.8);
  });

  it('steers as before for a game that does not ask for the lean', () => {
    const { steer, thumb } = install({});
    thumb('pointerdown', 0, 0);
    thumb('pointermove', REACH, 0);
    thumb('pointerup', REACH, 0);

    expect(steer.mock.calls).toEqual([
      ['right', true],
      ['right', false],
    ]);
  });
});
