import { beforeEach, describe, expect, it } from 'vitest';
import { settleGear } from '../../../../src/sim/gallop/gear.js';

const roof = { x: 1060, y: 140, width: 90 };
const raft = { x: 1000, y: 184, width: 192, roofs: [roof] };
const roofEnd = roof.x + roof.width;
let board;

beforeEach(() => {
  board = { kind: 'gear', x: roofEnd - 4, floor: roof.y, landed: true, floats: false, time: 60 };
});

function settledFrom(changes) {
  Object.assign(board, changes);
  settleGear({ effects: [board] }, raft);

  return board.x;
}

describe('a board let go of on the raft', () => {
  it('slides off the end of the thatch it came down across, whichever end that is', () => {
    expect(settledFrom({ x: roofEnd - 4 })).toBeGreaterThan(roofEnd - 4);
    expect(settledFrom({ x: roof.x + 4 })).toBeLessThan(roof.x + 4);
    expect(settledFrom({ x: raft.x + 4, floor: raft.y })).toBeLessThan(raft.x + 4);
  });

  it('rests there a moment first, and stays where all of it lies on its deck', () => {
    expect(settledFrom({ time: 2 })).toBe(roofEnd - 4);
    expect(settledFrom({ x: roof.x + 40, time: 60 })).toBe(roof.x + 40);
  });

  it('is let alone in the air and in the lake', () => {
    expect(settledFrom({ landed: false })).toBe(roofEnd - 4);
    expect(settledFrom({ landed: true, floats: true })).toBe(roofEnd - 4);
  });

  it('keeps whole on the deck of one who will take it up again', () => {
    settledFrom({ by: {} });
    const [least, most] = board.within;

    expect(board.x).toBe(roofEnd - 4);
    expect(least).toBeGreaterThan(roof.x);
    expect(most).toBeLessThan(roofEnd);
  });
});
