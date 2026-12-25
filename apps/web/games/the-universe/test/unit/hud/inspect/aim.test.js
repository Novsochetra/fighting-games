import { describe, expect, it } from 'vitest';
import { nearestTo } from '../../../../src/hud/inspect/aim.js';

const at = (target, place) => ({ target, place });
const planet = at('planet', { x: 100, y: 100, radius: 60 });
const moon = at('moon', { x: 130, y: 100, radius: 12 });

describe('what the pointer aims at', () => {
  it('is what lies under it', () => {
    expect(nearestTo({ x: 95, y: 110 }, [planet, moon])).toBe('planet');
  });

  it('is the moon rather than the planet behind it', () => {
    expect(nearestTo({ x: 131, y: 101 }, [planet, moon])).toBe('moon');
  });

  it('is a small thing just beside it, but nothing far from it', () => {
    expect(nearestTo({ x: 150, y: 110 }, [moon])).toBe('moon');
    expect(nearestTo({ x: 260, y: 100 }, [moon, planet])).toBeNull();
  });

  it('is the clearer of two in one spot, and never one out of view', () => {
    const far = at('far', { x: 200, y: 200, radius: 14, haze: 20 });
    const near = at('near', { x: 200, y: 200, radius: 14, haze: 1 });

    expect(nearestTo({ x: 200, y: 200 }, [far, near, at('behind', null)])).toBe('near');
  });
});
