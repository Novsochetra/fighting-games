import { describe, expect, it } from 'vitest';
import { EngineGlow } from '../../src/view/sculpt/engine-glow.js';
import { ionFlame } from '../../src/view/sculpt/ion-flame.js';
import { jetFlame } from '../../src/view/sculpt/jet-flame.js';
import { Ship } from '../../src/view/ship.js';
import { AdditiveBlending, BackSide, Vector3 } from '../../src/vendor/three/three.module.min.js';

const MOST_TRIANGLES = 100;
const MOST_LOOKS_THROUGH = 12;

const paint = () => ({ value: new Vector3() });
const newShip = () => new Ship({ uTime: { value: 4 } }, { uHull: paint(), uTrim: paint() });

function engineLight(controls) {
  const ship = newShip();

  for (let i = 0; i < 80; i++) {
    ship.update(0.05, controls);
  }

  return ship.engines.material.uniforms;
}

describe('the ion flames of the ship', () => {
  it('are three, drawn from one light shape and one material', () => {
    const { children } = newShip().engines.group;
    const [{ geometry, material }] = children;

    expect(children).toHaveLength(3);
    expect(new Set(children.map((flame) => flame.geometry)).size).toBe(1);
    expect(new Set(children.map((flame) => flame.material)).size).toBe(1);
    expect(geometry.index.count / 3).toBeLessThan(MOST_TRIANGLES);
    expect(material.fragmentShader).toContain('uPower');
  });

  it('look through the plasma only a few times a pixel, to stay cheap on a phone', () => {
    const { fragmentShader } = ionFlame().material;
    const [, looks] = fragmentShader.match(/i<(\d+);/);

    expect(Number(looks)).toBeLessThanOrEqual(MOST_LOOKS_THROUGH);
  });

  it('burn with the full power of the ship, and with its warp', () => {
    expect(engineLight({ power: 1 }).uPower.value).toBeCloseTo(1);
    expect(engineLight({ power: 0.5 }).uPower.value).toBeCloseTo(0.5);
    expect(engineLight({ power: 1, warp: 0.6 }).uWarp.value).toBe(0.6);
    expect(engineLight({ power: 1 }).uTime.value).toBe(4);
  });

  it('start just behind the ship and add light, seen also from inside', () => {
    const { shape, material } = ionFlame();
    shape.computeBoundingBox();

    expect(shape.boundingBox.max.y).toBeCloseTo(0);
    expect(shape.boundingBox.min.y).toBeCloseTo(-1);
    expect(material.side).toBe(BackSide);
    expect(material.blending).toBe(AdditiveBlending);
    expect(material.depthWrite).toBe(false);
  });

  it('are longer than the jets of the pack', () => {
    const longest = ({ material }) => {
      const { x, y } = material.uniforms.uReach.value;

      return x + y;
    };

    expect(longest(jetFlame())).toBeLessThan(longest(ionFlame()) / 3);
  });

  it('leave the lift its short glow', () => {
    const glow = new EngineGlow([{ at: [0, 0, 0], toward: [0, -1, 0], wide: 1, long: 1 }]);

    expect(glow.material.fragmentShader).not.toBe(ionFlame().material.fragmentShader);
    expect(newShip().lift.material.fragmentShader).toBe(glow.material.fragmentShader);
  });
});
