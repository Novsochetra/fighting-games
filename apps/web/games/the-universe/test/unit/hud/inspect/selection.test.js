import { describe, expect, it, vi } from 'vitest';
import { chooseOnMap, isGone, pickedOnMap } from '../../../../src/hud/inspect/selection.js';
import { galaxyTarget, planetTarget, starTarget } from '../../../../src/hud/inspect/targets.js';
import { SHIP } from '../../../../src/view/chart.js';

const STAR = { id: 'home', name: 'Ellon' };
const HERE = { key: 'here', name: 'Sador' };
const SARIA = { key: 'saria', name: 'Saria' };
const ORTH = { i: 0, name: 'Orth' };
const pickedAt = (level, sel = STAR) =>
  pickedOnMap({ chart: { level, sel, gsel: SARIA, g: HERE } })?.name;

describe('what is picked on the map', () => {
  it('follows the level of the map', () => {
    expect(pickedAt('stars')).toBe('Ellon');
    expect(pickedAt('galaxy')).toBe('Sador');
    expect(pickedAt('universe')).toBe('Saria');
  });

  it('is nothing in a galaxy where no star is picked yet', () => {
    expect(pickedAt('stars', null)).toBeUndefined();
  });

  it('is nothing while the player flies the ship, which is no star to read about', () => {
    expect(pickedAt('stars', { id: SHIP, name: 'Your ship' })).toBeUndefined();
  });

  it('is chosen by its kind', () => {
    const chart = { select: vi.fn(), selectGalaxy: vi.fn() };
    chooseOnMap({ chart }, starTarget(STAR));
    chooseOnMap({ chart }, galaxyTarget(SARIA));

    expect(chart.select.mock.calls).toEqual([[STAR]]);
    expect(chart.selectGalaxy.mock.calls).toEqual([[SARIA]]);
  });
});

describe('a picked planet', () => {
  const orth = planetTarget(ORTH, STAR);
  const isGoneFrom = (planets, star = STAR) => isGone({ g: { planets }, s: { star } }, orth);

  it('is gone once it is lost, or once you are at another star', () => {
    expect(isGoneFrom([ORTH])).toBe(false);
    expect(isGoneFrom([{ ...ORTH, lost: true }])).toBe(true);
    expect(isGoneFrom([ORTH], { id: 'away' })).toBe(true);
    expect(isGoneFrom(null)).toBe(true);
  });

  it('is the only thing that can go', () => {
    expect(isGone({ g: {}, s: { star: STAR } }, starTarget(STAR))).toBe(false);
  });
});
