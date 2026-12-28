import { describe, expect, it } from 'vitest';
import {
  countByZone,
  numberMarks,
  rideOf,
  rideZoneId,
  stopFor,
  zoneIdAt,
} from '../../../../../dev/tour/src/marks/mark-places.js';
import { circleOfNote } from '../../../../../dev/tour/src/marks/note-circle.js';

const MISSION = { zones: [{ left: 0 }, { left: 1000 }, { left: 2400 }] };
const markAt = (x, more = {}) => ({
  ...{ id: `mark-${x}`, zone: '0', x, y: 90, width: 20, height: 20, state: 'open' },
  ...more,
});

describe('the zone a place is in', () => {
  it('goes on to where the next one starts', () => {
    expect([-5, 999, 1000, 9000].map((x) => zoneIdAt(MISSION, x))).toEqual(['0', '0', '1', '2']);
  });

  it('is told from a ride by its name', () => {
    expect(rideOf(rideZoneId(3))).toBe(3);
    expect(rideOf('3')).toBeNull();
  });
});

describe('where the camera goes for a mark', () => {
  const stops = [0, 320, 640].map((x) => ({ zone: '0', x, y: 0 }));

  it('is the picture that has it whole and nearest to the middle', () => {
    expect(stopFor(markAt(330), stops).x).toBe(320 - 320);
    expect(stopFor(markAt(500), stops).x).toBe(320);
  });

  it('is round the mark itself when its zone has no picture', () => {
    expect(stopFor(markAt(500, { zone: '1' }), stops)).toEqual({ zone: '1', x: 318, y: 0 });
  });
});

describe('the numbers of the marks', () => {
  it('count the open ones along the road, zone by zone', () => {
    const marks = [
      markAt(900),
      markAt(100),
      markAt(50, { state: 'fine' }),
      markAt(1200, { zone: '1' }),
    ];
    const numbered = numberMarks(marks);

    expect(numbered.map(({ mark, number }) => [mark.id, number])).toEqual([
      ['mark-100', 1],
      ['mark-900', 2],
      ['mark-1200', 1],
    ]);
    expect([...countByZone(numbered)]).toEqual([
      ['0', 2],
      ['1', 1],
    ]);
  });
});

describe('the circle of a note', () => {
  const area = { left: 100, top: 40, width: 50, height: 30 };

  it('stands on the road where the camera was', () => {
    const note = { area, cameraX: 899.6, mission: MISSION, ride: null };

    expect(circleOfNote(note, 0)).toEqual({ zone: '1', box: [1000, 40, 50, 30] });
  });

  it('stands on the tall picture of a ride', () => {
    const note = { area, cameraX: 899.6, mission: MISSION, ride: { zone: 1 } };

    expect(circleOfNote(note, 260.4)).toEqual({ zone: 'ride-1', box: [100, 300, 50, 30] });
  });
});
