import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { POOL_LEVEL } from '../../../../src/data/missions/moats.js';
import { giveOf, toppleSpan } from '../../../../src/data/topples.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawToppleDanger } from '../../../../src/render/scene/topple-danger.js';
import { floorBelow } from '../../../../src/sim/stage/terrain.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const sambor = MISSIONS.find(({ theme }) => theme === 'samborPreiKuk');
const { terrain, topples, index: missionIndex } = sambor;
const named = (look) => topples.find((topple) => topple.look === look);

// the rows and columns marked red, a band [x, y, width] each
function marksOf(topple, state, { time = 0 } = {}) {
  const { context, log } = createRecordingContext(null);
  const game = { tickCount: time, missionIndex, terrain };
  drawToppleDanger(createPainter(context), { topple: { ...topple, state, time }, game });

  return log
    .filter((entry) => entry.startsWith('fillRect('))
    .map((entry) => entry.slice(9, -1).split(',').map(Number))
    .filter(([, , , height]) => height > 1)
    .map(([x, y, , height]) => ({ x, y, foot: y + height }));
}

describe('the warning on the floor under a thing that comes down', () => {
  it.each(['shell', 'tower', 'pier'])(
    'runs all along under the %s, from its last shore out till it is down',
    (look) => {
      const topple = named(look);
      const { from, to } = toppleSpan(topple);
      const whole = Array.from({ length: (to - from) / 8 }, (_, i) => from + i * 8);

      for (let time = 0; time < giveOf(topple); time++) {
        expect(marksOf(topple, 'giving', { time }).map(({ x }) => x)).toEqual(whole);
      }

      expect(marksOf(topple, 'falling').map(({ x }) => x)).toEqual(whole);
      expect(marksOf(topple, 'standing')).toEqual([]);
    },
  );

  it('lies on the water over a bed waded in, where the water would hide it', () => {
    const marks = marksOf(named('shell'), 'giving');

    expect(marks.every(({ foot }) => foot < POOL_LEVEL)).toBe(true);
  });

  it('lies on the floor everywhere else', () => {
    const tower = named('tower');

    for (const { x, y } of marksOf(tower, 'giving')) {
      expect(y + 2).toBe(floorBelow(terrain, x + 4, tower.y));
    }
  });
});
