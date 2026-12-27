import { describe, expect, it } from 'vitest';
import { moveTrailOf } from '../../../src/sim/fighters/move-trail.js';

const SWEEP = { sprite: 'bokatorSweep', ahead: 1, up: 2 };
const TRAIL = {
  moves: { DL: { burst: 'low' } },
  strips: { cleave: { sweep: SWEEP }, plunge: { shadows: true } },
};

describe('what a move leaves in a trail', () => {
  it('is what the data names by the move, before what it names by the strip', () => {
    expect(moveTrailOf(TRAIL, { id: 'DL', sprite: ['cleave', 3] })).toBe(TRAIL.moves.DL);
  });

  it('is that of the strip it is drawn with, its own or the one its id is drawn with', () => {
    expect(moveTrailOf(TRAIL, { id: 'C1', sprite: ['cleave', 3] }).sweep).toBe(SWEEP);
    expect(moveTrailOf(TRAIL, { id: 'K1' })).toEqual({ sweep: SWEEP, shadows: false });
  });

  it('has shadows for a move that rushes or a strip that always leaves them', () => {
    const rush = { id: 'K2', sprite: ['cleave', 3], afterimages: true };
    expect(moveTrailOf(TRAIL, rush).shadows).toBe(true);
    expect(moveTrailOf(TRAIL, { id: 'ADK' }).shadows).toBe(true);
  });

  it('is nothing for a hero with no trail, for no move, or for a move his data leaves out', () => {
    expect(moveTrailOf(undefined, { id: 'K1' })).toBeUndefined();
    expect(moveTrailOf(TRAIL, null)).toBeUndefined();
    expect(moveTrailOf({ moves: {} }, { id: 'K1' })).toBeUndefined();
  });
});
