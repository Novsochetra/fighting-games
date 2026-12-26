import { describe, expect, it } from 'vitest';
import { drawLooseGear } from '../../../../../src/render/fighters/loose-gear.js';
import { drawAfloat } from '../../../../../src/render/scene/gallop/afloat.js';

const board = { kind: 'gear', x: 900, y: 196, duration: 400, time: 60, afloat: true };

describe('a board that drifts in the lake', () => {
  it('is drawn with the lake, behind the hulls, and not again over them', () => {
    const untouched = null;

    expect(() => drawLooseGear(untouched, [board], untouched)).not.toThrow();
    expect(() => drawLooseGear(untouched, [{ ...board, afloat: false }], untouched)).toThrow();
  });

  it('is only what the raft has left in the water, not what lies on its deck', () => {
    const untouched = null;
    const look = { effects: [{ ...board, afloat: undefined }], enemySheets: untouched, tick: 0 };

    expect(() => drawAfloat(untouched, look)).not.toThrow();
  });
});
