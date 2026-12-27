import { describe, expect, it } from 'vitest';
import { WADE_COLORS } from '../../../../../src/art/lake-colors.js';
import { PAINTED_THEMES } from '../../../../../src/art/painted-themes/index.js';
import { MISSIONS } from '../../../../../src/data/missions/index.js';
import { POOL_LEVEL } from '../../../../../src/data/missions/moats.js';
import { drawInPool } from '../../../../../src/render/scene/wading/feet-in-pool.js';

const mission = { wades: true, shallows: [{ from: 100, to: 300 }] };
const hero = {
  ...{ x: 200, y: POOL_LEVEL + 4, vx: 0, scale: 1, state: 'idle', airborne: false },
  ...{ animTime: 40, landedAt: -99 },
};

function drawnIn(place) {
  const calls = [];
  const context = {};
  for (const name of ['save', 'beginPath', 'rect', 'clip', 'restore']) {
    context[name] = (...args) => calls.push([name, ...args]);
  }

  context.fillRect = (x, y, width) => calls.push(['mark', x, y, width, context.fillStyle]);
  const options = { fighter: hero, mission, floor: hero.y, tick: 0, ...place };
  drawInPool({ context }, options, () => calls.push(['body']));

  return calls;
}

const marksOf = (calls) => calls.filter(([name]) => name === 'mark');

describe('feet in a pool', () => {
  it('are cut off at its water, with a ring and a likeness on it', () => {
    const calls = drawnIn({});
    const [, , top, , height] = calls.find(([name]) => name === 'rect');

    expect(top + height).toBe(POOL_LEVEL);
    expect(calls.map(([name]) => name).slice(0, 6)).toEqual([
      ...['save', 'beginPath', 'rect', 'clip', 'body', 'restore'],
    ]);
    expect(marksOf(calls).length).toBeGreaterThan(4);
  });

  it('are drawn whole on dry stone, and on a road whose pool nobody wades', () => {
    const dry = { floor: POOL_LEVEL - 4 };
    const older = { mission: { ...mission, wades: undefined } };

    for (const place of [dry, older, { fighter: { ...hero, x: 90 } }]) {
      expect(drawnIn(place)).toEqual([['body']]);
    }
  });

  it('leave the water alone while he is over it', () => {
    expect(marksOf(drawnIn({ fighter: { ...hero, y: 150, airborne: true } }))).toEqual([]);
  });

  it('push the water before them, whichever way they go', () => {
    const pushAt = (vx) => {
      const above = marksOf(drawnIn({ fighter: { ...hero, vx } })).filter(
        ([, , y]) => y === POOL_LEVEL - 1,
      );

      return above.map(([, x]) => Math.sign(x - hero.x));
    };

    expect(pushAt(1.4)).toEqual([1]);
    expect(pushAt(-1.4)).toEqual([-1]);
  });
});

describe('the marks round his feet', () => {
  const road = MISSIONS.find(({ theme }) => theme === 'preahKhan');
  const [{ from }] = road.shallows;
  const colorsOf = (place) => new Set(marksOf(drawnIn(place)).map((mark) => mark[4]));
  const seenAt = (place) => [0, 1.4].map((vx) => colorsOf(place(vx)));

  it('are as brown as the water of the galleries he stands in', () => {
    const brown = Object.values(PAINTED_THEMES.preahKhan.pools.hall.wade);
    const inTheBay = (vx) => ({ mission: road, fighter: { ...hero, x: from + 290, vx } });

    for (const colors of seenAt(inTheBay)) {
      expect(colors.size).toBeGreaterThan(2);
      expect(brown).toEqual(expect.arrayContaining([...colors]));
    }
  });

  it('are the pale green of every other water elsewhere', () => {
    const usual = Object.values(WADE_COLORS);

    for (const colors of seenAt((vx) => ({ fighter: { ...hero, vx } }))) {
      expect(usual).toEqual(expect.arrayContaining([...colors]));
    }
  });
});
