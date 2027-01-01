import { describe, expect, it } from 'vitest';
import { CLEAR_LINES } from '../../../../../src/render/scene/clear-water/clear-art.js';
import {
  drawFace,
  drawNotch,
  seenOf,
} from '../../../../../src/render/scene/clear-water/clear-sheets.js';
import { clearArt } from '../../../../support/clear-art.js';
import { sketchContext } from '../../../../support/flood-art.js';

// the five columns a basin goes on into the wall on its left
const rim = { flood: { level: 120 }, from: 95, to: 100, row: 120, side: -1 };

function notched(flood = rim.flood) {
  const context = sketchContext();
  drawNotch(context, { ...rim, flood }, { art: clearArt(), tick: 0 });

  return context.drawn;
}

describe('the notch a basin leaves in its wall', () => {
  it("shows the water's own rows from its line down, not one flat deep bar", () => {
    const [water] = notched().filter(({ name }) => name === 'flood');
    const [, sourceY, , , , y] = water.at;

    expect(sourceY).toBe(CLEAR_LINES.flood);
    expect(y).toBe(rim.row);
  });

  it('is shaded a few px into the wall, where the notch ends', () => {
    const edge = notched().at(-1);
    const [x, y, width] = edge.at;

    expect(edge.name).toBe('rect');
    expect([x, y, width]).toEqual([rim.to - 4, rim.row, 1]);
  });

  it('has no shade where the basin is open at its end', () => {
    expect(notched({ ...rim.flood, open: true }).map(({ name }) => name)).not.toContain('rect');
  });
});

describe('the face of the water', () => {
  const placesAt = (flood, tick) => {
    const context = sketchContext();
    const run = { flood: { look: 'edge', ...flood }, from: 0, to: 40, row: 196, lift: 6 };
    drawFace(context, run, { art: clearArt(), tick });

    return context.drawn.filter(({ name }) => name === 'flood').map(({ at }) => at[0]);
  };

  it('lies still where the lake does', () => {
    expect(placesAt({}, 0).length).toBeGreaterThan(0);
    expect(placesAt({}, 600)).toEqual(placesAt({}, 0));
  });

  it('goes along with the scenery at a gallop', () => {
    expect(placesAt({ slide: 30 }, 0)).not.toEqual(placesAt({}, 0));
  });
});

describe("a basin whose start lies behind the scene's own picture", () => {
  const run = (hidden, from = 100) => ({ flood: { from: 100, hidden }, from, to: 132, row: 140 });

  it('is drawn only from where the picture ends', () => {
    expect(seenOf(run(19))).toMatchObject({ from: 119, to: 132 });
  });

  it('is drawn whole where nothing hides it, or once its start is out of view', () => {
    expect(seenOf(run(0))).toEqual(run(0));
    expect(seenOf(run(19, 125))).toEqual(run(19, 125));
  });
});
