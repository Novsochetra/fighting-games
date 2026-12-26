import { describe, expect, it } from 'vitest';
import { drawLine, linesOf } from '../../../../../src/render/scene/clear-water/clear-line.js';
import { clearArt } from '../../../../support/clear-art.js';
import { sketchContext } from '../../../../support/flood-art.js';

const ROW = 172;

function drawnLine(things, flood = { glints: 'glints' }) {
  const context = sketchContext();
  const run = { from: 0, to: 300, row: ROW, flood };
  const lines = [{ from: 40, to: 200, top: ROW }];
  drawLine(context, { run, lines, things }, { art: clearArt(), tick: 0 });

  return context.drawn;
}

const spansOf = (drawn, name) =>
  drawn.filter((one) => one.name === name).map(({ at }) => [at[4], at[4] + at[6]]);

describe('the line of a clear water', () => {
  it('is one for the stretches side by side that reach it', () => {
    const stretches = [
      { from: 0, to: 16, top: ROW },
      { from: 16, to: 48, top: ROW },
      { from: 48, to: 64, top: ROW + 20 },
      { from: 64, to: 80, top: ROW },
    ];
    expect(linesOf(stretches, ROW)).toEqual([
      { from: 0, to: 48, top: ROW },
      { from: 64, to: 80, top: ROW },
    ]);
  });

  it('is bright in the open and dark across what stands in it, with no gap between', () => {
    const drawn = drawnLine([{ from: 100, to: 130 }]);
    expect(spansOf(drawn, 'line')).toEqual([
      [40, 100],
      [130, 200],
    ]);
    expect(spansOf(drawn, 'dark line')).toEqual([[100, 130]]);
  });

  it('glitters in the open only', () => {
    const drawn = drawnLine([{ from: 100, to: 130 }]);
    expect(spansOf(drawn, 'glints')).toEqual(spansOf(drawn, 'line'));
    expect(spansOf(drawnLine([], { glints: null }), 'glints')).toEqual([]);
  });
});
