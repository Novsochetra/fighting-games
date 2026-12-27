import { describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../../src/config.js';
import { sinkOf } from '../../../../src/render/scene/zone-scenes.js';

const zone = { left: 1000, right: 1000 + VIEW_WIDTH + 200 };
const sunkAt = (layer, offset) =>
  sinkOf(layer, zone, { cameraX: zone.left + offset, rideShare: 0 });

describe('a layer that sinks as its zone is crossed', () => {
  it('goes down by its rows from wall to wall and stays there', () => {
    const ridge = { sinkY: 40 };

    expect([-50, 0, 100, 200, 400].map((offset) => sunkAt(ridge, offset))).toEqual([
      0, 0, 20, 40, 40,
    ]);
  });
});
