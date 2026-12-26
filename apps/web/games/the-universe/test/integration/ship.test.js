import { describe, expect, it } from 'vitest';
import { engineLevels } from '../../src/sound/engine.js';
import { readScene } from '../../src/sound/scene.js';
import { CORE, Ship } from '../../src/view/ship.js';
import { Quaternion, Vector3 } from '../../src/vendor/three/three.module.min.js';

const paint = () => ({ value: new Vector3() });
const newShip = () => new Ship({ uTime: { value: 0 } }, { uHull: paint(), uTrim: paint() });

function flown(controls) {
  const ship = newShip();
  ship.put(new Vector3(0, 100, 0), new Quaternion());

  for (let i = 0; i < 60; i++) {
    ship.update(0.05, controls);
  }

  return ship;
}

describe('the ship', () => {
  it('glows at its engines only under power, and under it only as it lifts', () => {
    const flying = flown({ power: 1, gear: 0 });
    const lifting = flown({ hover: 1 });

    expect([flying.engines.group.visible, flying.lift.group.visible]).toEqual([true, false]);
    expect([lifting.engines.group.visible, lifting.lift.group.visible]).toEqual([false, true]);
  });

  it('has its three engines behind it, the big one in the middle', () => {
    const [middle, right, left] = flown({ power: 1 }).engines.group.children;

    expect(middle.position.z).toBeLessThan(-5);
    expect(middle.scale.x).toBeGreaterThan(left.scale.x);
    expect(left.position.x).toBeCloseTo(-right.position.x);
  });

  it('is put by its middle, above the ground its gear stands on', () => {
    expect(flown({}).group.position.y).toBeCloseTo(100 - CORE);
  });

  it('draws in its gear to fly', () => {
    expect(flown({ gear: 0 }).anim.array[1]).toBeLessThan(0.01);
    expect(flown({ gear: 1 }).anim.array[1]).toBeCloseTo(1);
  });

  it('is heard as it flies: its power, its speed and its lift', () => {
    const ship = flown({ power: 1, hover: 1, warp: 0.6 });
    const ui = { playing: true, open: undefined, card: null, guide: { isOpen: false } };
    const scene = readScene({ mode: 'ship', T: 4400, ship, opt: { lamp: true, ship: true } }, ui);

    expect(scene.drive).toBeCloseTo(1);
    expect(scene.lift).toBeCloseTo(1);
    expect(scene.rush).toBe(0.6);
    expect(Object.values(engineLevels(scene)).every((level) => level > 0)).toBe(true);
  });
});
