import { describe, expect, it } from 'vitest';
import { HER_MIST, SANCTUARY_AIR } from '../../../src/data/backdrops/beng-mealea-sanctuary-air.js';

const FIGHT = [...SANCTUARY_AIR, ...HER_MIST];

describe('the air of the Fallen Sanctuary', () => {
  // a brown leaf passed over her cheek in a swoop and was seen as a wound
  it('lets no leaf fall before whoever fights in it', () => {
    const leaves = FIGHT.filter(({ kind }) => kind === 'leaves');
    expect(leaves.map(({ plane }) => plane)).toEqual(['standing']);
  });

  it('has nothing that flies about before her once the lamps are out', () => {
    const drifting = ['fireflies', 'moths', 'leaves', 'motes', 'dust'];
    const before = FIGHT.filter(({ kind, plane }) => plane === 'front' && drifting.includes(kind));
    expect(before).toEqual([]);
  });
});
