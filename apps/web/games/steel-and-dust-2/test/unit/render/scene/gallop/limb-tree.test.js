import { describe, expect, it } from 'vitest';
import { LIMB, PERCHED } from '../../../../../src/data/gallop-fight.js';
import { LAKE_SPRITES } from '../../../../../src/data/lake-sprites.js';
import { limbBefore, perchedLook } from '../../../../../src/render/scene/gallop/limb-tree.js';
import { createGallopGame } from '../../../../support/gallop-game.js';

const [raft] = createGallopGame().boats;
const [roof] = raft.roofs;
const { frameWidth, anchorY, density } = LAKE_SPRITES.npLimb;

describe('the drowned tree that leans over the raft', () => {
  it('is cut by nothing but the top of the thatch: over it the whole width lies before the raft', () => {
    const [over] = limbBefore(raft);

    expect(over).toMatchObject({ from: 0, width: frameWidth / density, top: 0 });
    expect(LIMB.y - anchorY / density + over.rows).toBe(roof.y);
  });

  it('has its twigs under that before the straw they sweep, and before whoever they strike', () => {
    const [over, twigs] = limbBefore(raft);

    expect(twigs.top).toBe(over.rows);
    expect(LIMB.y - anchorY / density + twigs.top + twigs.rows).toBeGreaterThan(roof.y + 20);
  });

  it('rides up and down with the thatch it goes behind', () => {
    const [over] = limbBefore({ ...raft, bob: 1 });

    expect(over.rows).toBe(limbBefore(raft)[0].rows + 1);
  });

  it('carries raiders who wait in frames painted for them, and gather themselves before they drop', () => {
    for (const kind of PERCHED.kinds) {
      const sitting = { kind, along: 40, drop: 0 };
      const cameTo = (off) => ({ limb: { x: roof.x - sitting.along + off } });
      const [far, near] = [cameTo(300), cameTo(PERCHED.gathers / 2)];
      const waiting = new Set(
        Array.from({ length: 240 }, (_, tick) =>
          String(perchedLook({ gallop: far, raft, tick }, sitting).frame),
        ),
      );

      expect(waiting.size).toBeGreaterThan(1);
      expect(waiting).not.toContain(
        String(perchedLook({ gallop: near, raft, tick: 0 }, sitting).frame),
      );
    }
  });
});
