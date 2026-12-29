import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { FALLING_BLOCK } from '../../../src/data/falling-blocks.js';
import {
  layoutFallingBlocks,
  layoutRootStrikes,
  layoutTimberProps,
} from '../../../src/data/missions/root-hazards-layout.js';
import { layoutTerrain } from '../../../src/data/missions/terrain.js';
import { createFallingBlocks } from '../../../src/sim/hazards/falling-blocks.js';

const ZONE = { left: 300, right: 1068, waves: [{}, {}, {}] };
const SPEC = {
  ground: [
    [0, 0],
    [700, 0],
    [700, 16],
    [800, 16],
  ],
  blocks: [
    [200, 300, 216, 136],
    [250, 260, 216, 100],
  ],
  fallingBlocks: [
    { at: 220, trigger: 100, stays: true },
    { at: 255, trigger: 150 },
    { at: 400, trigger: 350 },
  ],
  timberProps: [{ at: 500 }, { at: 720 }],
  rootStrikes: [
    { at: 600, every: 120, first: 30, glow: 'amber' },
    { at: 640, every: 90, first: 0 },
  ],
};
const terrain = layoutTerrain([SPEC], [ZONE], 1400);

describe('the hazards the roots hold over a tiled zone', () => {
  it('hangs each falling block from the lowest underside over it, or the top of the view', () => {
    const blocks = layoutFallingBlocks([SPEC], [ZONE], terrain);

    expect(blocks).toEqual([
      { x: 520, trigger: 400, stays: true, ceiling: GROUND_Y - 136, floor: GROUND_Y },
      { x: 555, trigger: 450, stays: false, ceiling: GROUND_Y - 100, floor: GROUND_Y },
      { x: 700, trigger: 650, stays: false, ceiling: 0, floor: GROUND_Y },
    ]);
  });

  it('hangs a block by its own foot where it says how high, one that stays under the grip that holds it', () => {
    const spec = {
      ...SPEC,
      fallingBlocks: [
        { at: 220, trigger: 100, stays: true, foot: 92, size: [24, 20] },
        { at: 220, trigger: 100, foot: 92 },
      ],
    };
    const [load, plug] = layoutFallingBlocks([spec], [ZONE], terrain);

    expect(load).toMatchObject({ ceiling: GROUND_Y - 92 - FALLING_BLOCK.held, size: [24, 20] });
    expect(plug).toEqual({
      ...{ x: 520, trigger: 400, stays: false },
      ...{ ceiling: GROUND_Y - 92, floor: GROUND_Y },
    });
    expect(createFallingBlocks([load, plug]).map(({ y }) => y)).toEqual([
      GROUND_Y - 92,
      GROUND_Y - 92,
    ]);
  });

  it('keeps the dust a block names for the stones it lands on', () => {
    const spec = { ...SPEC, fallingBlocks: [{ at: 220, dust: 'lateriteDust' }, { at: 400 }] };
    const [onRed, plain] = layoutFallingBlocks([spec], [ZONE], terrain);

    expect(onRed.dust).toBe('lateriteDust');
    expect(plain).not.toHaveProperty('dust');
  });

  it('keeps the picture a block names for itself', () => {
    const spec = { fallingBlocks: [{ at: 220, trigger: 100, stone: 'long-stone' }] };

    expect(layoutFallingBlocks([spec], [ZONE], terrain)[0].stone).toBe('long-stone');
  });

  it('keeps how far under the ceiling a dripstone hangs', () => {
    const spec = { ...SPEC, fallingBlocks: [{ at: 255, trigger: 150, hang: 48 }] };

    expect(layoutFallingBlocks([spec], [ZONE], terrain)).toMatchObject([{ x: 555, hang: 48 }]);
  });

  it('stands each timber prop on the road under its spot', () => {
    const props = layoutTimberProps([SPEC], [ZONE], terrain);

    expect(props).toEqual([
      { x: 800, floor: GROUND_Y },
      { x: 1020, floor: GROUND_Y - 16 },
    ]);
  });

  it('finds the floor a crane drops its block onto, `drop` beside its post', () => {
    const spec = {
      ...SPEC,
      timberProps: [
        { at: 690, drop: 36, rise: 22 },
        { at: 720, drop: -40 },
      ],
    };

    expect(layoutTimberProps([spec], [ZONE], terrain)).toEqual([
      { x: 990, floor: GROUND_Y, drop: 36, rise: 22, dropFloor: GROUND_Y - 16 },
      { x: 1020, floor: GROUND_Y - 16, drop: -40, dropFloor: GROUND_Y },
    ]);
  });

  it('keeps which block comes down in crumbs and dust, and the look of a prop', () => {
    const spec = {
      fallingBlocks: [{ at: 400, crumbs: true }],
      timberProps: [{ at: 500, crumbs: true, look: 'b' }],
    };

    expect(layoutFallingBlocks([spec], [ZONE], terrain)[0]).toMatchObject({ crumbs: true });
    expect(layoutTimberProps([spec], [ZONE], terrain)).toEqual([
      { x: 800, floor: GROUND_Y, crumbs: true, look: 'b' },
    ]);
  });

  it('never lets go by itself a block without a trigger', () => {
    const [block] = layoutFallingBlocks([{ fallingBlocks: [{ at: 400 }] }], [ZONE], terrain);

    expect(block.trigger).toBe(Infinity);
  });

  it('keeps a prop whose block stays, and how big it is', () => {
    const spec = { timberProps: [{ at: 500, stays: true, size: [28, 24] }] };

    expect(layoutTimberProps([spec], [ZONE], terrain)).toEqual([
      { x: 800, floor: GROUND_Y, stays: true, size: [28, 24] },
    ]);
  });

  it('keeps the wave a root strike names, that it waits for the boss to turn, and its own strip', () => {
    const beat = { at: 600, every: 120, first: 30 };
    const spec = {
      rootStrikes: [
        { ...beat, wave: 0 },
        { ...beat, turned: true },
        { ...beat, sprite: 'spRoot' },
      ],
    };
    const [named, turned, ownRoot] = layoutRootStrikes([spec], [ZONE]);

    expect(named).toMatchObject({ wave: 0, lastWave: 2 });
    expect(turned).toMatchObject({ turned: true });
    expect(turned).not.toHaveProperty('wave');
    expect(ownRoot).toMatchObject({ sprite: 'spRoot' });
  });

  it("sets each root strike's beat to the zone's last wave, its glow gold unless it names one", () => {
    const strikes = layoutRootStrikes([SPEC], [ZONE]);

    expect(strikes).toEqual([
      { x: 900, glow: 'amber', every: 120, first: 30, zone: 0, lastWave: 2 },
      { x: 940, glow: null, every: 90, first: 0, zone: 0, lastWave: 2 },
    ]);
  });

  it('lays nothing for a zone without them', () => {
    const bare = [{ ground: [[0, 0]] }];

    expect(layoutFallingBlocks(bare, [ZONE], terrain)).toEqual([]);
    expect(layoutTimberProps(bare, [ZONE], terrain)).toEqual([]);
    expect(layoutRootStrikes(bare, [ZONE])).toEqual([]);
  });
});
