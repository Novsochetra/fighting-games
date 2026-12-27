import { describe, expect, it } from 'vitest';
import { chipStone, splitSand } from '../../../../src/sim/fx/split-sand.js';
import { createTestGame } from '../../../support/test-game.js';

const FACE = { x: 500, y: 200, height: 40 };
const GUSTS = 40;

function thrownBy(throwAt, way) {
  const game = createTestGame();
  for (let i = 0; i < GUSTS; i++) {
    throwAt(game, { ...FACE, way });
  }

  return game.particles;
}

describe('the sand of a gust that breaks on a stone', () => {
  it('is six grains and two clods a tick', () => {
    const kinds = thrownBy(splitSand, 1).map(({ kind }) => kind);

    expect(kinds.filter((kind) => kind === 'grit')).toHaveLength(6 * GUSTS);
    expect(kinds.filter((kind) => kind === 'dust')).toHaveLength(2 * GUSTS);
  });

  it.each([1, -1])('starts on the face, from its foot to its top, blown the way %i', (way) => {
    const thrown = thrownBy(splitSand, way);
    const [ahead, up] = [
      thrown.map(({ x }) => (x - FACE.x) * way),
      thrown.map(({ y }) => FACE.y - y),
    ];

    expect(Math.min(...ahead)).toBeGreaterThanOrEqual(-5);
    expect(Math.max(...ahead)).toBeLessThanOrEqual(12);
    expect(Math.min(...up)).toBeGreaterThan(0);
    expect(Math.max(...up)).toBeLessThanOrEqual(FACE.height + 2);
  });

  it.each([1, -1])(
    'goes on over the top with the gust, and back at the foot, blown the way %i',
    (way) => {
      const thrown = thrownBy(splitSand, way);
      const middle = FACE.y - FACE.height * 0.45;
      const [over, under] = [
        thrown.filter(({ y }) => y < middle),
        thrown.filter(({ y }) => y > middle),
      ];

      expect(over).toHaveLength(under.length);
      expect(over.every(({ vx }) => vx * way > 0)).toBe(true);
      expect(under.every(({ vx }) => vx * way < 0)).toBe(true);
      expect(thrown.every(({ vy }) => vy < 0)).toBe(true);
    },
  );

  it('is gone again in half a second', () => {
    expect(Math.max(...thrownBy(splitSand, 1).map(({ life }) => life))).toBeLessThanOrEqual(30);
  });
});

describe('what the gust knocks off the stone', () => {
  it.each([1, -1])('flies back off its upper edge, blown the way %i', (way) => {
    const flakes = thrownBy(chipStone, way);

    expect(flakes).toHaveLength(7 * GUSTS);
    expect(flakes.every(({ y }) => y <= FACE.y - FACE.height * 0.7)).toBe(true);
    expect(flakes.every(({ vx, vy }) => vx * way < 0 && vy < 0)).toBe(true);
  });
});
