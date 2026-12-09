import { describe, expect, it } from 'vitest';
import { addMark, clearMarks, marksKey, marksOn, readMarks } from '../../src/play-marks.js';

function memoryStorage() {
  const values = new Map();

  return {
    getItem: (key) => values.get(key) ?? null,
    setItem: (key, value) => values.set(key, value),
  };
}

const fall = (map, x) => ({ map, kind: 'fall', x, y: 200 });

describe('the marks of test plays', () => {
  it('keeps each game its own marks, in order', () => {
    const storage = memoryStorage();

    addMark(storage, 'brawler', fall(0, 10));
    addMark(storage, 'brawler', fall(1, 20));
    addMark(storage, 'platformer', fall(0, 30));

    expect(readMarks(storage, 'brawler')).toEqual([fall(0, 10), fall(1, 20)]);
    expect(readMarks(storage, 'platformer')).toEqual([fall(0, 30)]);
    expect(marksOn(readMarks(storage, 'brawler'), 1)).toEqual([fall(1, 20)]);
  });

  it('clears one map and leaves the others', () => {
    const storage = memoryStorage();
    addMark(storage, 'brawler', fall(0, 10));
    addMark(storage, 'brawler', fall(1, 20));

    clearMarks(storage, 'brawler', 0);

    expect(readMarks(storage, 'brawler')).toEqual([fall(1, 20)]);
  });

  it('keeps only the newest marks once there are thousands', () => {
    const storage = memoryStorage();
    const many = Array.from({ length: 4000 }, (_, i) => fall(0, i));
    storage.setItem(marksKey('brawler'), JSON.stringify(many));

    addMark(storage, 'brawler', fall(0, -1));

    const marks = readMarks(storage, 'brawler');
    expect(marks).toHaveLength(4000);
    expect(marks[0].x).toBe(1);
    expect(marks.at(-1).x).toBe(-1);
  });

  it('reads none and writes nothing when storage is blocked', () => {
    const blocked = {
      getItem: () => {
        throw new Error('blocked');
      },

      setItem: () => {
        throw new Error('blocked');
      },
    };

    expect(readMarks(blocked, 'brawler')).toEqual([]);
    expect(addMark(blocked, 'brawler', fall(0, 1))).toBe(false);
  });
});
