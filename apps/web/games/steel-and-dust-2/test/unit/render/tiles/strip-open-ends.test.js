import { describe, expect, it } from 'vitest';
import { crestRuns, layCrest } from '../../../../src/render/tiles/strip-crest.js';
import { breakReturns, endStones } from '../../../../src/render/tiles/strip-returns.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';
import { stripLook } from '../../../support/strip-kit.js';

const back = { from: 160, to: 352, top: 120, bottom: 200, cap: true };
const kit = stripLook('kit');
const crested = { ...kit, shading: { ...kit.shading, crests: true } };

function logOf(draw, look = crested, wall = back) {
  const { context, log } = createRecordingContext(null);
  draw(context, [null, look], { back: wall, masses: [], materials: [] });

  return log;
}

describe('the top of a back wall open to the sky', () => {
  it('is broken into runs that cover it, none long and level', () => {
    const runs = crestRuns(back);

    expect(runs[0].x).toBe(back.from);
    expect(runs.at(-1).x + runs.at(-1).width).toBe(back.to);
    runs.slice(1).forEach((run, i) => expect(run.x).toBe(runs[i].x + runs[i].width));
    expect(Math.max(...runs.map(({ width }) => width))).toBeLessThanOrEqual(22);
    expect(new Set(runs.map(({ drop }) => drop)).size).toBeGreaterThan(2);
  });

  it('is laid again in the light where its kit asks and the wall is capped, and nowhere else', () => {
    expect(logOf(layCrest).filter((call) => call.startsWith('drawImage(')).length).toBe(2 * 192);
    expect(logOf(layCrest, kit)).toEqual([]);
    expect(logOf(layCrest, crested, { ...back, cap: false })).toEqual([]);
  });
});

describe('the end of a back wall in the open', () => {
  it('breaks off stone by stone, no two in a row on one line', () => {
    const stones = endStones(back, 'right');

    expect(stones.reduce((sum, { height }) => sum + height, 0)).toBe(back.bottom - back.top);
    stones.slice(1).forEach(({ bite }, i) => expect(bite).not.toBe(stones[i].bite));
    expect(Math.max(...stones.map(({ bite }) => bite))).toBeLessThanOrEqual(12);
  });

  it('is broken on the sides it names alone', () => {
    const cutsOf = (ragged) =>
      logOf(breakReturns, kit, { ...back, ragged }).filter((call) => call.startsWith('clearRect('));
    const [left, right] = [endStones(back, 'left').length, endStones(back, 'right').length];

    expect(cutsOf(null)).toHaveLength(0);
    expect(cutsOf('left')).toHaveLength(left);
    expect(cutsOf('both')).toHaveLength(left + right);
  });
});
