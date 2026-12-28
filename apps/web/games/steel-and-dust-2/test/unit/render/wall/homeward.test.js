import { describe, expect, it } from 'vitest';
import { YIELDING } from '../../../../src/data/wall-soldiers.js';
import { drawGoingHome, drawHomeward, isGone } from '../../../../src/render/wall/homeward.js';

const startOf = (name) => {
  const index = YIELDING.findIndex(([part]) => part === name);

  return YIELDING.slice(0, index).reduce((sum, [, ticks]) => sum + ticks, 0) + 1;
};

const kneeling = (part, more = {}) => ({
  x: 200,
  y: 184,
  facing: 1,
  def: { sprite: 'stonespear' },
  goingHome: { parts: YIELDING, time: startOf(part) + 12 },
  ...more,
});

function motesOf(fighter) {
  const spots = [];
  const painter = {
    use: () => painter,
    alpha: () => painter,

    rect: (x, y) => {
      spots.push({ x, y });

      return painter;
    },
  };
  drawHomeward(painter, { fighters: [fighter] });

  return spots;
}

const middleOf = (spots) => spots.reduce((sum, { x }) => sum + x, 0) / spots.length;

describe('a soldier going home as light', () => {
  it('is there until the light has taken all of him', () => {
    expect(['kneel', 'bow', 'light'].map((part) => isGone(kneeling(part)))).toEqual([
      false,
      false,
      false,
    ]);
    expect(['flight', 'settled'].map((part) => isGone(kneeling(part)))).toEqual([true, true]);
    expect(isGone({})).toBe(false);
  });

  it('is drawn as he is on any other day', () => {
    let count = 0;
    drawGoingHome({}, { fighter: { x: 0, y: 0 }, sheets: {} }, () => {
      count++;
    });

    expect(count).toBe(1);
  });

  it('crosses to the shape he left', () => {
    const home = { x: 60, y: 178 };
    const early = motesOf(kneeling('light', { home }));
    const late = motesOf(kneeling('flight', { home }));

    expect(middleOf(early)).toBeGreaterThan(middleOf(late));
    expect(middleOf(late)).toBeLessThan(150);
  });

  it('goes up and away on a road without one', () => {
    const spots = motesOf(kneeling('flight'));

    expect(Math.min(...spots.map(({ y }) => y))).toBeLessThan(100);
  });

  it('sends out nothing before he turns to light', () => {
    expect(motesOf(kneeling('bow'))).toEqual([]);
  });
});
