import { describe, expect, it } from 'vitest';
import { arrivalRow, ropeSkyRow } from '../../../../src/render/ride/ride-layout.js';

const ride = { to: { floor: 152 } };
const layout = (direction) => ({ scroll: 1000, travel: 1416, direction });
const ending = { shaft: { endsAtArrival: true } };

describe("the row of the zone ahead's walk line on a ride", () => {
  it('is where a lift whose shaft ends at the zone ahead stops drawing it', () => {
    expect(arrivalRow(ride, ending, layout(1))).toBe(1000 - 1416 + 152);
  });

  it('is not set for a shaft that runs on, nor on a fall', () => {
    expect(arrivalRow(ride, { shaft: {} }, layout(1))).toBe(null);
    expect(arrivalRow(ride, null, layout(1))).toBe(null);
    expect(arrivalRow(ride, ending, layout(-1))).toBe(null);
  });
});

describe("a hanging carrier's ropes on a ride", () => {
  const rising = (scroll) => ({ scroll, travel: 1296, direction: 1 });

  it('run up off the top of the screen', () => {
    expect(ropeSkyRow({}, { layout: rising(500), offsetY: 10 })).toBe(-18);
  });

  it('end at the pulley of the zone ahead once it has come down into view', () => {
    const carrier = { ropeTop: 20 };

    expect(ropeSkyRow(carrier, { layout: rising(500), offsetY: 10 })).toBe(-18);
    expect(ropeSkyRow(carrier, { layout: rising(1296), offsetY: 0 })).toBe(20);
    expect(ropeSkyRow(carrier, { layout: rising(1290), offsetY: 4 })).toBe(10);
  });
});
