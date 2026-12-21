import { describe, expect, it } from 'vitest';
import { endStoneX, endsNear } from '../../../../src/render/tiles/end-stones.js';

// stones 32 wide whose courses start 0, 16, 8 and 24 along
const STONES = { width: 32, course: 16, shifts: [0, 16, 8, 24] };
const cells = (from, to) => Array.from({ length: (to - from) / 8 }, (_, i) => from + i * 8);
const read = (y, xs, ends) => xs.map((x) => endStoneX(STONES, { x, y, ...ends }));

describe('the whole stones a course ends in', () => {
  it('leaves a stone the wall ends on, and one far from its ends, as it is laid', () => {
    expect(read(0, cells(64, 96), { left: null, right: 96 })).toEqual(cells(64, 96));
    expect(read(0, cells(0, 32), { left: null, right: null })).toEqual(cells(0, 32));
  });

  it('narrows a stone the wall would cut: both its rounded ends, less of its middle', () => {
    expect(read(16, cells(80, 96), { left: null, right: 96 })).toEqual([80, 104]);
    expect(read(48, cells(88, 112), { left: null, right: 112 })).toEqual([88, 96, 112]);
  });

  it('shares a sliver out with the stone before it, two whole stones in their place', () => {
    const [first, second] = [cells(72, 96), cells(96, 112)];
    const offsets = (xs) => read(32, xs, { left: null, right: 112 }).map((x) => (x - 8) % 32);

    expect(offsets(first)).toEqual([0, 8, 24]);
    expect(offsets(second)).toEqual([0, 24]);
  });

  it('does the same at a wall that begins, its widest stone further in', () => {
    const offsets = (xs) => read(32, xs, { left: 96, right: null }).map((x) => (x - 8) % 32);

    expect(offsets(cells(96, 112))).toEqual([0, 24]);
    expect(offsets(cells(112, 136))).toEqual([0, 8, 24]);
  });

  it("finds a wall's ends as far off as its last two stones reach", () => {
    const sidesOf = ({ column }) => ({ left: column === 10, right: column === 20 });

    expect(endsNear(sidesOf, { column: 16, row: 0 }, STONES)).toEqual({ left: null, right: 168 });
    expect(endsNear(sidesOf, { column: 12, row: 0 }, STONES)).toEqual({ left: 80, right: null });
    expect(endsNear(sidesOf, { column: 15, row: 0 }, STONES)).toEqual({ left: null, right: null });
  });
});
