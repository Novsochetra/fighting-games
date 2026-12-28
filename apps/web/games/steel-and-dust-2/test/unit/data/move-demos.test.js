import { describe, expect, it } from 'vitest';
import { HEROES } from '../../../src/data/heroes.js';
import { MOVE_ORDER, TECHNIQUE_ORDER } from '../../../src/data/move-list.js';
import { basicDemosOf } from '../../../src/data/move-demos/basics.js';
import { DEMO_HEROES, demosOf, pickDemo } from '../../../src/data/move-demos/index.js';
import { moveDemosOf } from '../../../src/data/move-demos/moves.js';
import { DEMO_PRESSES } from '../../../src/data/move-demos/presses.js';

describe('move demos', () => {
  it('has the moves of every hero, in the order of the heroes', () => {
    expect(DEMO_HEROES).toEqual(HEROES);
  });

  it.each(DEMO_HEROES)('gives every demo of $name a name, a tip and keys to press', ({ id }) => {
    const demos = demosOf(id);
    expect(new Set(demos.map((demo) => demo.id)).size).toBe(demos.length);

    for (const demo of demos) {
      expect(demo.name, demo.id).toBeTruthy();
      expect(demo.tip, demo.id).toBeTruthy();
      expect(demo.steps.filter((step) => !DEMO_PRESSES[step])).toEqual([]);
    }
  });

  it('shows the four techniques and the ultimate beside the combos', () => {
    const kinds = demosOf('bokator').map(({ kind }) => kind);

    expect(kinds.filter((kind) => kind === 'special')).toHaveLength(4);
    expect(kinds.filter((kind) => kind === 'ultimate')).toHaveLength(1);
    expect(kinds).toContain('combo');
  });

  it('falls back to the first demo for one that is not in the list', () => {
    const demos = demosOf('bokator');

    expect(pickDemo(demos, null)).toBe(demos[0]);
    expect(pickDemo(demos, 'S2').name).toBe('Naga Knee');
  });

  it('shows every move in the list once, and the ultimate, with keys to press', () => {
    const demos = moveDemosOf('bokator');
    const ids = demos.map(({ id }) => id);

    expect(ids.toSorted()).toEqual([...MOVE_ORDER, ...TECHNIQUE_ORDER, 'ult'].toSorted());
    expect(demos.flatMap(({ steps }) => steps).filter((step) => !DEMO_PRESSES[step])).toEqual([]);
  });

  it('tells what each button does, with keys to press', () => {
    const basics = basicDemosOf('bokator');

    expect(basics.every(({ name, tip }) => name && tip)).toBe(true);
    expect(basics.flatMap(({ steps }) => steps).filter((step) => !DEMO_PRESSES[step])).toEqual([]);
  });
});
