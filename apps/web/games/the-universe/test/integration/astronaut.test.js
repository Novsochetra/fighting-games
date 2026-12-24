import { describe, expect, it } from 'vitest';
import { Astronaut } from '../../src/view/astronaut.js';
import { Vector3 } from '../../src/vendor/three/three.module.min.js';

const UP = new Vector3(0, 1, 0);
const FOOT = new Vector3(0, 100, 0);

function posed({ thrust = 0, isShown = true } = {}) {
  const hero = new Astronaut({}, {});
  hero.face.set(0, 0, 1);
  hero.body.visible = isShown;
  hero.pose(0.016, FOOT, UP, 0, null, thrust > 0, thrust, 1, 0);

  return hero;
}

const burning = (hero) => (hero.jets.group.visible ? hero.jets.group.children.length : 0);

const jetPlace = (jet) => jet.localToWorld(new Vector3());

describe('the astronaut', () => {
  it('burns both jets of the pack only while it pushes', () => {
    expect(burning(posed({ thrust: 0 }))).toBe(0);
    expect(burning(posed({ thrust: 1 }))).toBe(2);
  });

  it('shows no glow when the view is from the eyes', () => {
    expect(burning(posed({ thrust: 1, isShown: false }))).toBe(0);
  });

  it('has a jet each side of the pack, above the feet', () => {
    const [right, left] = posed({ thrust: 1 }).jets.group.children.map(jetPlace);

    expect(left.x).toBeCloseTo(-right.x);
    expect(left.y).toBeGreaterThan(FOOT.y + 0.5);
    expect(left.y).toBeCloseTo(right.y);
  });

  it('can land again after it is thrown away', () => {
    posed().dispose();

    expect(posed().body.geometry.index.count).toBeGreaterThan(0);
  });
});
