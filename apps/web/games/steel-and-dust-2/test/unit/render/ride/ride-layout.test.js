import { describe, expect, it } from 'vitest';
import {
  arrivalRow,
  carrierBob,
  rideCameras,
  ropeHeld,
  ropeSkyRow,
  swayOf,
} from '../../../../src/render/ride/ride-layout.js';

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

  it('are held by that pulley once it is in sight', () => {
    const heldAt = (scroll, offsetY) =>
      ropeHeld(ropeSkyRow({ ropeTop: 20 }, { layout: rising(scroll), offsetY }), offsetY);

    expect([heldAt(500, 10), heldAt(1290, 4), heldAt(1296, 0)]).toEqual([false, true, true]);
  });
});

describe("a carrier's sway", () => {
  it('swings as far as it is given to each side, and not at all where it is given none', () => {
    const carrier = { sway: { amount: 3, period: 80 } };

    expect([0, 20, 40, 60].map((tick) => swayOf(carrier, tick) + 0)).toEqual([0, 3, 0, -3]);
    expect(swayOf(undefined, 20)).toBe(0);
  });
});

describe('a carrier that rocks on what struck it', () => {
  const struck = { amount: 4, ticks: [10, 50], every: 20 };

  it('rocks less and less, and is still before and after', () => {
    const rocks = Array.from({ length: 60 }, (_, time) => carrierBob(struck, time));

    expect(rocks.slice(0, 11).every((row) => row === 0)).toBe(true);
    expect(Math.max(...rocks.slice(10, 30))).toBeGreaterThan(Math.max(...rocks.slice(30, 50)));
    expect(rocks.slice(50).every((row) => row === 0)).toBe(true);
  });

  it('takes several of them, and none', () => {
    const later = { ...struck, ticks: [100, 140] };

    expect(carrierBob([struck, later], 105)).toBe(carrierBob(struck, 15));
    expect(carrierBob(undefined, 15)).toBe(0);
  });
});

describe("the zones' cameras on a ride", () => {
  const across = {
    kind: 'lift',
    time: 0,
    length: 100,
    brace: 0,
    from: { cameraX: 1000, screenX: 300 },
    to: { cameraX: 2000, screenX: 60 },
  };

  it('stand still while the heroes go across the screen', () => {
    expect(rideCameras(across, {})).toEqual([1000, 2000]);
    expect(rideCameras({ ...across, time: 100 }, null)).toEqual([1000, 2000]);
  });

  it('turn after them on a ride that is panned, so the deck never slides along its wall', () => {
    const panned = { panned: true };

    expect(rideCameras(across, panned)).toEqual([1000, 2000 - 240]);
    expect(rideCameras({ ...across, time: 100 }, panned)).toEqual([1000 + 240, 2000]);
  });
});
