import { describe, expect, it } from 'vitest';
import { rectsOf } from './ambient-recorder.js';

const colors = { stars: 'pale' };
const effect = {
  kind: 'firstStars',
  plane: 'back',
  power: (game) => game.out,
  stars: [
    [40, 20, 1],
    [90, 35, 0.5],
  ],
};

const starsAt = (out, tick = 0) => rectsOf(effect, { colors, tick, game: { out } });

describe('the first stars', () => {
  it('are single points, the bright one with four short weaker rays', () => {
    const [bright, across, upright, faint] = starsAt(1);

    expect(bright).toMatchObject({ x: 40, y: 20, width: 1, height: 1, color: 'pale' });
    expect(across).toMatchObject({ x: 39, y: 20, width: 3, height: 1 });
    expect(upright).toMatchObject({ x: 40, y: 19, width: 1, height: 3 });
    expect(across.alpha).toBeLessThan(bright.alpha);
    expect(faint).toMatchObject({ x: 90, y: 35, width: 1, height: 1 });
    expect(starsAt(1)).toHaveLength(4);
  });

  it('come out as far as the fight says', () => {
    expect(starsAt(0)).toEqual([]);
    expect(starsAt(0.5)[0].alpha).toBeCloseTo(starsAt(1)[0].alpha / 2);
  });

  it('stand still and only twinkle', () => {
    const [now, later] = [starsAt(1), starsAt(1, 60)];

    expect(later.map(({ x, y }) => [x, y])).toEqual(now.map(({ x, y }) => [x, y]));
    expect(later[0].alpha).not.toBe(now[0].alpha);
    expect(later[0].alpha).toBeGreaterThanOrEqual(0.5);
  });
});
