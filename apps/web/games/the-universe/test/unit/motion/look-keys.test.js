import { describe, expect, it } from 'vitest';
import { createKeyLook } from '../../../src/motion/look-keys.js';

const FRAME = 1 / 60;

function holdFor(look, codes, seconds) {
  const turned = { x: 0, y: 0 };

  for (let time = 0; time < seconds; time += FRAME) {
    const { x, y } = look(new Set(codes), FRAME);
    turned.x += x;
    turned.y += y;
  }

  return turned;
}

describe('looking round with the arrow keys', () => {
  it.each([
    ['ArrowRight', 'x', 1],
    ['ArrowLeft', 'x', -1],
    ['ArrowDown', 'y', 1],
    ['ArrowUp', 'y', -1],
    ['KeyR', 'x', 1],
    ['KeyQ', 'x', -1],
  ])('turns with %s as a drag that way does', (code, axis, way) => {
    const turned = holdFor(createKeyLook(), [code], 1);

    expect(turned[axis] * way).toBeGreaterThan(300);
    expect(turned[axis === 'x' ? 'y' : 'x']).toBe(0);
  });

  it('starts softly, and comes to rest after the key comes up', () => {
    const look = createKeyLook();
    const [first] = [look(new Set(['ArrowRight']), FRAME).x];
    holdFor(look, ['ArrowRight'], 1);
    const steady = look(new Set(['ArrowRight']), FRAME).x;

    expect(first).toBeLessThan(steady / 4);
    holdFor(look, [], 1);
    expect(look(new Set(), FRAME)).toEqual({ x: 0, y: 0 });
  });

  it('holds still with two keys that pull apart', () => {
    expect(holdFor(createKeyLook(), ['ArrowLeft', 'ArrowRight'], 1).x).toBe(0);
  });
});
