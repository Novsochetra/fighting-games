import { describe, expect, it } from 'vitest';
import { caveLabels, waysIn } from '../../../../src/land/cave/way-marks.js';

const mouth = (at, kind = 'mouth') => ({ kind, at, wide: 7 });
const cavesWith = (openings, isInside = false) => ({
  isInside: () => isInside,
  views: new Map([[1, { plan: { openings, theme: { kind: 'ice' } } }]]),
});

describe('the marks over the ways into a cave', () => {
  it('name the nearest way in, but not an arch', () => {
    const caves = cavesWith([
      mouth([1000, 90, 0]),
      mouth([1000, 60, 0], 'sky'),
      mouth([1000, 20, 0], 'arch'),
    ]);
    expect(waysIn(caves, [1000, 0, 0])).toMatchObject([{ far: 60, name: 'Ice cave' }]);
  });

  it('are gone at the door, far away and inside', () => {
    const caves = cavesWith([mouth([1000, 5, 0])]);
    expect(waysIn(caves, [1000, 0, 0])).toEqual([]);
    expect(waysIn(caves, [1000, 900, 0])).toEqual([]);
    expect(waysIn(cavesWith([mouth([1000, 60, 0])], true), [1000, 0, 0])).toEqual([]);
  });
});

describe('the label of a cave', () => {
  const gameSeeing = (spot, east) => ({
    caves: cavesWith([mouth([1000, 0, east])]),
    me: { x: 1000, y: 0, z: 0, clone: () => ({ set: (...at) => at }) },
    ground: { heading: { x: 0, y: 1, z: 0 } },
    size: { w: 1000, h: 600 },
    project: () => spot,
  });

  it('stands over a cave in sight', () => {
    const [label] = caveLabels(gameSeeing({ x: 400, y: 300 }, 100), 100);
    expect(label).toMatchObject({ x: 400, text: 'Ice cave 100 m' });
  });

  it('is at the edge to turn to when the cave is out of sight', () => {
    const [left] = caveLabels(gameSeeing(null, 100), 100);
    const [right] = caveLabels(gameSeeing({ x: -50, y: 300 }, -100), 100);
    expect(left).toMatchObject({ text: '< Ice cave 100 m' });
    expect(right).toMatchObject({ text: 'Ice cave 100 m >' });
    expect(left.x).toBeLessThan(right.x);
  });
});
