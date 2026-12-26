import { describe, expect, it } from 'vitest';
import {
  drawFalls,
  fallsOf,
  rimsOf,
  taperedRuns,
} from '../../../../../src/render/scene/clear-water/weirs.js';
import { placeOf, standingRoad } from '../../../../support/basin-road.js';
import { clearArt } from '../../../../support/clear-art.js';
import { namesOf, sketchContext } from '../../../../support/flood-art.js';
import { rowAt } from '../../../../support/flood-game.js';

function fallsFrom(index, change = () => {}) {
  const { mission, floods, terrain } = standingRoad();
  const basin = floods.filter((one) => one.basin && one.zone === 0)[index];
  change(basin);

  return { at: (block) => placeOf(mission, 0, block), falls: fallsOf(basin, { terrain, mission }) };
}

describe('a basin that runs over', () => {
  it('falls to bare ground, to the next basin or into the lake, whichever way is lower', () => {
    const [first, second] = [fallsFrom(0), fallsFrom(1)];
    expect(first.falls).toEqual([{ x: first.at(5), side: -1, row: rowAt(20), foot: rowAt(0) }]);
    expect(second.falls).toEqual([{ x: second.at(9), side: -1, row: rowAt(44), foot: rowAt(20) }]);

    const [third, last] = [fallsFrom(2), fallsFrom(3)];
    expect(third.falls).toEqual([{ x: third.at(32), side: 1, row: rowAt(52), foot: rowAt(28) }]);
    expect(last.falls).toEqual([{ x: last.at(38), side: 1, row: rowAt(28), foot: rowAt(-12) }]);
  });

  it('does not where walls hold it, where it is dry, or where the zone hangs a fall of its own', () => {
    expect(fallsFrom(4).falls).toEqual([]);
    expect(fallsFrom(0, (basin) => (basin.level = basin.bed)).falls).toEqual([]);
    expect(fallsFrom(0, (basin) => (basin.falls = false)).falls).toEqual([]);
  });
});

describe('the face of a basin that runs over', () => {
  const run = { from: 100, to: 200, row: 150, lift: 8 };

  it('thins out toward the end it falls from, with no gap in it', () => {
    const parts = taperedRuns(run, [{ side: 1 }]).sort((one, two) => one.from - two.from);
    expect(parts.map(({ from, to, lift }) => [from, to, lift])).toEqual([
      [100, 194, 8],
      [194, 196, 6],
      [196, 198, 4],
      [198, 200, 2],
    ]);
  });

  it('is one piece between two walls', () => {
    expect(taperedRuns(run, [])).toEqual([run]);
  });

  it('goes on under its line behind the notched edge of a wall, and not where it falls', () => {
    const walled = { ...run, flood: { from: 100, to: 200 } };
    const spans = (falls, more = {}) =>
      rimsOf({ ...walled, ...more }, falls).map(({ from, to }) => [from, to]);
    expect(spans([])).toEqual([
      [95, 100],
      [200, 205],
    ]);
    expect(spans([{ side: 1 }])).toEqual([[95, 100]]);
    expect(spans([], { from: 120, to: 180 })).toEqual([]);
  });
});

describe('a fall', () => {
  it('runs down from its lip to the froth at its foot, turned round to the left', () => {
    const art = clearArt();
    const context = sketchContext();
    drawFalls(context, [{ x: 100, side: 1, row: 100, foot: 140 }], { art, tick: 0 });
    const streams = context.drawn.filter(({ name }) => name === 'stream');
    expect(streams[0].at.slice(4, 6)).toEqual([100, 100]);
    expect(streams.reduce((rows, { at }) => rows + at[7], 0)).toBe(40);
    expect(namesOf(context).slice(-2)).toEqual(['lip', 'foam']);

    const other = sketchContext();
    drawFalls(other, [{ x: 100, side: -1, row: 100, foot: 140 }], { art, tick: 0 });
    expect(other.drawn[0]).toMatchObject({ name: 'stream turned' });
    expect(other.drawn[0].at[4]).toBe(92);
  });

  it('lays its froth on the water it falls into, and none on the dry wall behind it', () => {
    const frothOf = (side) => {
      const context = sketchContext();
      drawFalls(context, [{ x: 100, side, row: 100, foot: 140 }], { art: clearArt(), tick: 0 });
      const [, , wide, , left] = context.drawn.at(-1).at;

      return [left, left + wide];
    };

    const [near, far] = frothOf(1);
    expect(near).toBe(99);
    expect(far).toBeGreaterThan(108);
    expect(frothOf(-1)).toEqual([200 - far, 101]);
  });
});
