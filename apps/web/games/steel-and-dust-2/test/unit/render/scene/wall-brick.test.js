import { describe, expect, it } from 'vitest';
import { holeOf, wallBrickOf } from '../../../../src/render/scene/wall-brick.js';

const tile = { width: 144, height: 64 };
const kit = {
  block: { ready: true, image: tile },
  shading: {
    shade: 'gallery',
    depthMax: 0.4,
    bricks: { width: 24, course: 16, shifts: [0, 8, 16, 8] },
  },
};

describe('a stone loose in a ceiling of bricks', () => {
  it('is the brick of the lowest course over it, from joint to joint', () => {
    const brick = wallBrickOf(kit, { x: 1988, ceiling: 120 });

    expect(brick).toMatchObject({ left: 1976, top: 112, width: 25, height: 8 });
  });

  it('is shaded as deep ground, in its kit’s own shade', () => {
    const brick = wallBrickOf(kit, { x: 1988, ceiling: 120 }, { gallery: 'slate' });

    expect(brick.shade).toEqual({ color: 'slate', alpha: 0.4 });
  });

  it('is no brick for a block that stays, or in a kit that names no bricks', () => {
    expect(wallBrickOf(kit, { x: 1988, ceiling: 120, stays: true })).toBeNull();
    expect(wallBrickOf({ ...kit, shading: {} }, { x: 1988, ceiling: 120 })).toBeNull();
  });
});

describe('the hole a brick leaves', () => {
  it('runs between the joints round it, through the line under the wall', () => {
    const hole = holeOf({ left: 1976, top: 112, width: 25, height: 8 });

    expect(hole).toEqual({ x: 1977, y: 113, width: 23, height: 8 });
  });
});
