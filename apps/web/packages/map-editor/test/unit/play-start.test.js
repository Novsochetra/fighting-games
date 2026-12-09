import { describe, expect, it } from 'vitest';
import { readMarks } from '../../../map/src/play-marks.js';
import { mapStartAddress, readMapStart, testPlayPorts } from '../../src/play-start.js';

const PAGE = 'http://localhost:8765/games/a-game/index.html';

describe('the spot the map editor opens a game at', () => {
  it('reads a map and a spot on it', () => {
    expect(readMapStart('?map-start=3:1200')).toEqual({ map: 3, x: 1200 });
    expect(readMapStart('?code=AB12&map-start=0:70')).toEqual({ map: 0, x: 70 });
  });

  it('reads nothing from an ordinary address or a broken spot', () => {
    expect(readMapStart('')).toBeNull();
    expect(readMapStart('?map-start=one:two')).toBeNull();
    expect(readMapStart('?map-start=1.5:20')).toBeNull();
  });

  it('opens again at another spot, keeping the rest of the address', () => {
    expect(mapStartAddress(`${PAGE}?map-start=2:100&code=X`, { map: 2, x: 1234.6 })).toBe(
      `${PAGE}?map-start=2%3A1235&code=X`,
    );
  });

  it("marks a test play's deaths under the game's own name", () => {
    const values = new Map();
    const storage = {
      getItem: (key) => values.get(key) ?? null,
      setItem: (key, value) => values.set(key, value),
    };

    testPlayPorts(storage, 'a-game').markDeath({ map: 1, x: 40, y: 90 });

    expect(readMarks(storage, 'a-game')).toEqual([{ map: 1, kind: 'death', x: 40, y: 90 }]);
  });
});
