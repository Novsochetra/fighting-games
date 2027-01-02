import { describe, expect, it } from 'vitest';
import { FX_SPRITES } from '../../../../src/data/fx-sprites.js';
import { heatSpans, hoppingStones } from '../../../../src/render/fx/pressure-king-heat.js';
import { streaksOn } from '../../../../src/render/fighters/pressure-king/draw-signs.js';

const widthOf = ({ near, far }) => far - near;

describe('the floor that heats up under the Pressure King', () => {
  const claw = { from: 78, to: 122, start: 100 };

  it('is cracked first, then warm, and red-hot last, from the middle out', () => {
    const early = heatSpans({ ...claw, share: 0.25 });
    expect(early.map(widthOf).map((width) => width > 0)).toEqual([true, false, false]);
    expect((early[0].near + early[0].far) / 2).toBe(100);

    const late = heatSpans({ ...claw, share: 0.75 });
    expect(widthOf(late[1])).toBeGreaterThan(widthOf(late[2]));
    expect(widthOf(late[2])).toBeGreaterThan(0);
  });

  it('is red-hot exactly where he will strike', () => {
    expect(heatSpans({ ...claw, share: 1 })[2]).toEqual({ near: 78, far: 122 });
  });

  it('runs from his drill to the wall on either side of him', () => {
    const [left] = heatSpans({ from: 200, to: 0, start: 200, share: 0.2 });
    const [right] = heatSpans({ from: 200, to: 384, start: 200, share: 0.2 });
    expect(left.far).toBeGreaterThanOrEqual(200);
    expect(left.near).toBeGreaterThan(0);
    expect(right.near).toBeLessThanOrEqual(200);
    expect(right.far).toBeLessThan(384);
  });

  it('cools behind him first, and wholly', () => {
    const run = { from: 200, to: 0, start: 0, share: 1 };
    const [cracked, , hot] = heatSpans({ ...run, cools: 0.25 });
    expect(hot.far).toBeLessThan(cracked.far);
    expect(heatSpans({ ...run, cools: 1 }).map(widthOf)).toEqual([0, 0, 0]);
  });

  it('makes stones hop on it and nowhere else', () => {
    const seen = Array.from({ length: 60 }, (_, time) =>
      hoppingStones({ near: 100, far: 200 }, { share: 1, time }),
    ).flat();
    expect(seen.length).toBeGreaterThan(0);
    expect(seen.every(({ x, up }) => x > 90 && x < 210 && up >= 0)).toBe(true);
    expect(hoppingStones({ near: 100, far: 100 }, { share: 1, time: 4 })).toEqual([]);
  });
});

describe("the streaks of the harpoon's way", () => {
  const line = { from: { x: 200, y: 106 }, to: 0 };

  it('fly on from his muzzle and never past the wall', () => {
    expect(streaksOn({ ...line, share: 0.05 }, 30)).toEqual([18]);
    const shown = streaksOn({ ...line, share: 1 }, 30);
    expect(shown).toEqual([18, 72, 126, 180]);
    expect(Math.max(...shown)).toBeLessThan(200);
  });

  it('follow one another with a gap between', () => {
    const [first, second] = streaksOn({ ...line, share: 1 }, 0);
    expect(second - first).toBeGreaterThan(FX_SPRITES.kingStreak.frameWidth);
  });
});
