import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../../src/config.js';
import { layStripMass } from '../../../../src/render/tiles/strip-ground.js';
import { drawnBy, gridOf, stripLook } from '../../../support/strip-kit.js';
import { buildTerrain } from '../../../support/terrain-game.js';

// level ground with one step of half a block up from x 128 to 192
const terrain = buildTerrain({
  ground: [
    [128, 0],
    [128, 8],
    [192, 8],
    [192, 0],
  ],
});
const tops = { image: { recordingId: () => 'low-mat' }, width: 512, height: 96 };
const low = { ...stripLook('low'), tops, from: GROUND_Y - 56 };

const jointsOf = (look) => {
  const { draws } = drawnBy((context) =>
    layStripMass(context, { layer: gridOf(terrain), looks: [null, look] }),
  );

  return draws.filter(([, , , width]) => width === 1).map(([, , , , , x, y]) => [x, y]);
};

describe('the ends of a low top’s own stones', () => {
  it('get a joint where they run into stones laid from another top', () => {
    const joints = jointsOf(stripLook('kit', { low }));

    expect(joints).toContainEqual([127, GROUND_Y + 8]);
    expect(joints).toContainEqual([128, GROUND_Y]);
    expect(joints).toHaveLength(4);
  });

  it('stay as they are on a kit with no low look', () => {
    expect(jointsOf(stripLook())).toHaveLength(0);
  });
});
