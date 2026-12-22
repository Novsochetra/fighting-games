import { describe, expect, it } from 'vitest';
import { PAINT } from '../../../src/ui/paint.js';
import { headlessMenu } from '../../support/screen.js';

const SIZE = { width: 4, height: 3 };

function laidAt(place) {
  const [sheet, other] = [headlessMenu(SIZE).pixels, headlessMenu(SIZE).pixels];
  other.box([0, 0, SIZE.width, SIZE.height], PAINT.red);
  sheet.lay(other, place);

  return Array.from({ length: SIZE.height }, (_, row) =>
    [...sheet.dots.slice(row * SIZE.width, (row + 1) * SIZE.width)]
      .map((dot) => (dot === 0 ? '.' : '#'))
      .join(''),
  );
}

describe('a sheet laid over another', () => {
  it('lands where it is asked, and is cut at the edges', () => {
    expect(laidAt({})).toEqual(['####', '####', '####']);
    expect(laidAt({ across: -1, down: 1 })).toEqual(['....', '###.', '###.']);
    expect(laidAt({ across: 2, down: -2 })).toEqual(['..##', '....', '....']);
    expect(laidAt({ across: 9 })).toEqual(['....', '....', '....']);
  });
});
