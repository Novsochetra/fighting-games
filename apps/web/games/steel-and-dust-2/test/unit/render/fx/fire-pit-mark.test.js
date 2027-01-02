import { describe, expect, it } from 'vitest';
import { drawFirePit, pitFrame } from '../../../../src/render/fx/fire-pit-mark.js';

const CLAW = 9;
const image = {};
const sheets = { ready: { siegeMark: true }, images: { siegeMark: image } };

// what of the picture comes to stand where: [left, right] in the world
function spansOf(mark) {
  const spans = [];
  let at = { x: 0, turned: 1 };
  const context = {
    save: () => {},
    restore: () => {},
    translate: (x) => (at = { ...at, x }),
    scale: (turned) => (at = { ...at, turned }),

    drawImage: (...[, , , width]) =>
      spans.push(at.turned < 0 ? [at.x - width, at.x] : [at.x, at.x + width]),
  };
  drawFirePit({ context }, sheets, { x: 100, floor: 150, tick: 0, share: 0.5, ...mark });

  return spans.sort(([one], [other]) => one - other);
}

const isWithoutGaps = (spans) => spans.every(([left], i) => i === 0 || left === spans[i - 1][1]);

describe('the floor that breaks open where a blow will fall', () => {
  it.each([17, 24, 30, 140])('is as wide as the blow, with no gap in it: half of it %i', (half) => {
    const spans = spansOf({ half });
    expect(spans[0][0]).toBe(100 - half);
    expect(spans[spans.length - 1][1]).toBe(100 + half);
    expect(isWithoutGaps(spans)).toBe(true);
  });

  it('has no claws yet while he still looks for his place', () => {
    const spans = spansOf({ half: 24, isLoose: true });
    expect(spans[0][0]).toBe(100 - 24 + CLAW);
    expect(spans[spans.length - 1][1]).toBe(100 + 24 - CLAW);
  });

  it('burns higher as the blow comes near, and flickers at the last', () => {
    const frames = [0, 0.3, 0.6, 0.83].map((share) => pitFrame({ half: 24, share, tick: 0 }));
    expect(frames).toEqual([...frames].sort((one, other) => one - other));
    expect(pitFrame({ half: 24, share: 0.95, tick: 0 })).toBe(6);
    expect(pitFrame({ half: 24, share: 0.95, tick: 4 })).toBe(7);
  });

  it('only glows along the whole way he will run', () => {
    expect(pitFrame({ half: 140, share: 1, tick: 0 })).toBeLessThan(6);
  });
});
