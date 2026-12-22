import { beforeEach, describe, expect, it, vi } from 'vitest';
import { Controls } from '../../src/input/controls.js';
import { installInput } from '../../src/input/install-input.js';

const PHONE = { innerWidth: 400, innerHeight: 800 };

let controls;
let surface;
let wakeTouch;

function finger(type, pointerId, [clientX, clientY]) {
  surface.dispatchEvent(
    Object.assign(new Event(type), { pointerType: 'touch', pointerId, clientX, clientY }),
  );
}

beforeEach(() => {
  controls = new Controls({ flight: () => null, menu: () => [] });
  surface = new EventTarget();
  wakeTouch = vi.fn();
  const window = Object.assign(new EventTarget(), PHONE);
  const isFlying = () => true;
  installInput({ window, document: new EventTarget(), surface, controls, isFlying, wakeTouch });
});

describe('a finger on the open sky', () => {
  it('looks round while the other thumb steers', () => {
    controls.lean(0.5, 0);
    finger('pointerdown', 7, [200, 200]);
    finger('pointermove', 7, [300, 200]);

    expect(controls.flight(0)).toMatchObject({ x: 0.5, look: { x: 0.25, y: 0 }, device: 'touch' });
  });

  it('brings the touch keys up on a page a mouse began', () => {
    finger('pointerdown', 7, [200, 200]);

    expect(wakeTouch).toHaveBeenCalled();
  });

  it('leaves the stick held when the phone takes the finger away', () => {
    controls.lean(0.5, 0);
    finger('pointerdown', 7, [200, 200]);
    finger('pointercancel', 7, [200, 200]);
    finger('pointerdown', 8, [100, 200]);
    finger('pointermove', 8, [140, 200]);

    expect(controls.flight(0)).toMatchObject({ x: 0.5, look: { x: expect.closeTo(0.1) } });
  });
});
