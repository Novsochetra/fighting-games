import { describe, expect, it } from 'vitest';
import { demosShown } from '../../../src/ui/help/demo-shown.js';

const shownOn = (page, tab, demo = null) => demosShown({ page, tab, demo }, 'blue');

describe('the move How to play opens on', () => {
  it.each([
    ['controls', 'touch'],
    ['hero', 'combos'],
    ['hero', 'moves'],
    ['hero', 'special'],
  ])('is the first of the list on %s, %s', (page, tab) => {
    const { demos, demo } = shownOn(page, tab);

    expect(demo).toBe(demos[0]);
  });

  it('is the one picked', () => {
    expect(shownOn('hero', 'moves', 'K2').demo.id).toBe('K2');
  });

  it.each([
    ['hub', null],
    ['heroes', null],
    ['tips', 'basics'],
    ['controls', 'two'],
  ])('is none on %s, %s', (page, tab) => {
    expect(shownOn(page, tab)).toEqual({ demos: [], demo: null });
  });
});
