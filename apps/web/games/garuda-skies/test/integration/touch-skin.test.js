import { describe, expect, it } from 'vitest';
import { skinProblems } from '../../../../packages/touch-pad/src/skin-check.js';
import { FLIGHT_STICK } from '../../src/data/skins/flight-stick.js';
import { Controls } from '../../src/input/controls.js';

const { landscape, portrait } = FLIGHT_STICK.layouts;
const SHEETS = [
  [landscape, { width: 667, height: 331 }],
  [portrait, { width: 360, height: 560 }],
];

const circleOf = ({ width, height }, { id, at, size }) => ({
  id,
  x: at.x * width + (at.dx ?? 0),
  y: at.y * height + (at.dy ?? 0),
  reach: size / 2,
});

function crossings(circles) {
  const gap = (one, other) =>
    Math.hypot(one.x - other.x, one.y - other.y) - one.reach - other.reach;

  return circles.flatMap((one, i) =>
    circles
      .slice(i + 1)
      .filter((other) => gap(one, other) < 0)
      .map(({ id }) => [one.id, id]),
  );
}
const keys = landscape.items.filter(({ kind }) => kind === 'button');

describe('the flight stick skin', () => {
  it('passes the touch pad’s check', () => {
    expect(skinProblems(FLIGHT_STICK)).toEqual([]);
  });

  it('has a stick and every key the game answers to, held either way up', () => {
    expect(keys.flatMap(({ inputs }) => inputs).sort()).toEqual(
      ['burner', 'fire', 'pause', 'roll', 'view'].sort(),
    );
    expect(landscape.items.filter(({ kind }) => kind === 'stick')).toHaveLength(1);
    expect(portrait.items.map(({ id }) => id)).toEqual(landscape.items.map(({ id }) => id));
  });

  it.each(SHEETS)('fits a small phone held either way, no key over another', (layout, sheet) => {
    const circles = layout.items.map((item) => circleOf(sheet, item));
    const isInside = ({ x, y, reach }) =>
      Math.min(x, y, sheet.width - x, sheet.height - y) >= reach;

    expect(circles.filter((circle) => !isInside(circle))).toEqual([]);
    expect(crossings(circles)).toEqual([]);
  });

  it('keeps a pill for what runs the game only', () => {
    expect(keys.filter(({ aspect }) => aspect !== undefined)).toEqual([]);
  });

  it('hands the game each key it presses', () => {
    const hands = new Controls({ flight: () => null, menu: () => [] });
    for (const name of ['fire', 'roll', 'view', 'pause']) {
      hands.act(name, 'touch');
    }

    expect(hands.flight(0)).toMatchObject({
      device: 'touch',
      actions: ['fire', 'roll', 'view', 'pause'],
    });
  });
});
