import { describe, expect, it } from 'vitest';
import { stripCellOf } from '../../../../src/render/tiles/strip-cells.js';
import { runCellOf } from '../../../../src/render/tiles/strip-tops.js';

const atlas = { name: 'atlas' };
const tops = { image: { name: 'tops' }, width: 384, height: 96 };
const cellOf = (look, piece, place) => {
  const { image, sx, sy } = runCellOf(look, piece, place);

  return [image.name, sx, sy];
};

describe("a strip kit's long runs", () => {
  it('leave a kit without them its atlas, cell by cell', () => {
    for (const piece of ['lip', 't', 'l', 'tr', 'capM']) {
      const place = { column: 7, top: 5 };

      expect(runCellOf({ atlas, tops: null }, piece, place)).toEqual({
        image: atlas,
        ...stripCellOf(piece, place),
      });
    }
  });

  it('run on for the whole picture before a top comes round again', () => {
    const columns = Array.from({ length: 24 }, (_, column) =>
      cellOf({ atlas, tops }, 't', { column }),
    );

    expect(new Set(columns.map(String)).size).toBe(24);
    expect(cellOf({ atlas, tops }, 't', { column: 24 })).toEqual(columns[0]);
    expect(cellOf({ atlas, tops }, 't', { column: -1 })).toEqual(columns[23]);
  });

  it('keep the blades of a top in the column of its stones', () => {
    const place = { column: 9, top: 0 };

    expect(cellOf({ atlas, tops }, 'lip', place)).toEqual(['tops', 144, 0]);
    expect(cellOf({ atlas, tops }, 't', place)).toEqual(['tops', 144, 16]);
  });

  it('take undersides, whole ledges and treads from the rows under the tops', () => {
    const rows = ['b', 'capM', 'halfM'].map((piece) =>
      cellOf({ atlas, tops }, piece, { column: 9 }),
    );

    expect(rows).toEqual([32, 48, 64].map((sy) => ['tops', 144, sy]));
  });

  it('take the two sides from their own eight cells, a course after another', () => {
    const [left, right] = ['l', 'r'].map((piece) => cellOf({ atlas, tops }, piece, { top: 18 }));

    expect(left).toEqual(['tops', 16, 80]);
    expect(right).toEqual(['tops', 144, 80]);
  });

  it('leave the corners to the atlas', () => {
    expect(cellOf({ atlas, tops }, 'tl', { column: 3, top: 2 })[0]).toBe('atlas');
  });

  it('are lips and tops alone in a picture two cells tall, all else from the atlas', () => {
    const look = { atlas, tops: { ...tops, height: 32 } };
    const place = { column: 9, top: 18 };
    const from = (pieces) => new Set(pieces.map((piece) => cellOf(look, piece, place)[0]));

    expect(from(['lip', 't'])).toEqual(new Set(['tops']));
    expect(from(['b', 'capM', 'halfM', 'l', 'r'])).toEqual(new Set(['atlas']));
  });
});
