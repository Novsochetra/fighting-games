import { describe, expect, it } from 'vitest';
import { createGlance } from '../../../src/input/glance.js';

const PHONE = { innerWidth: 400, innerHeight: 800 };

const finger = (pointerId, clientX, clientY) => ({ pointerId, clientX, clientY });

function dragged(across, down) {
  const glance = createGlance();
  glance.press(finger(1, 200, 200));
  glance.move(finger(1, 200 + across, 200 + down), PHONE);

  return glance;
}

describe('a finger that looks round', () => {
  it('turns the view by how far it goes, in shares of the short side', () => {
    expect(dragged(100, -40).look).toEqual({ x: 0.25, y: -0.1 });
    expect(dragged(900, 0).look.x).toBe(1);
  });

  it('is one finger only, so the thumb on a key does not pull it', () => {
    const glance = dragged(100, 0);
    glance.press(finger(2, 0, 0));
    glance.move(finger(2, 300, 300), PHONE);
    glance.release(finger(2, 300, 300));
    glance.move(finger(1, 340, 200), PHONE);

    expect(glance.look.x).toBeCloseTo(0.35);
  });

  it('holds the view while it is down, and a moment after, and then lets it back', () => {
    const glance = dragged(200, 0);
    glance.update(5);
    expect(glance.look.x).toBe(0.5);

    glance.release(finger(1, 400, 200));
    glance.update(0.3);
    expect(glance.look.x).toBe(0.5);

    for (let i = 0; i < 120; i++) {
      glance.update(1 / 60);
    }

    expect(Math.abs(glance.look.x)).toBeLessThan(0.01);
  });

  it('looks ahead again at once as the flight stops', () => {
    const glance = dragged(200, 100);
    glance.rest();

    expect(glance.look).toEqual({ x: 0, y: 0 });
  });
});
