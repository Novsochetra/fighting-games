import { readFileSync } from 'node:fs';
import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { RELEASED } from '../../../src/data/missions/road.js';

const source = readFileSync(
  new URL('../../../src/data/missions/index.js', import.meta.url),
  'utf8',
);

function numbersByName() {
  const imports = source.matchAll(/import \{ (\w+) \} from '\.\/specs\/(\d+)-/g);

  return new Map([...imports].map(([, name, number]) => [name, Number(number)]));
}

function listedNames() {
  const [, list] = source.match(/MISSION_SPECS = \[([^\]]*)\]/);

  return list.match(/\w+/g);
}

describe('the order of the missions', () => {
  it('has each mission once, with a number no other has', () => {
    const numbers = numbersByName();
    const names = listedNames();

    expect([...names].sort()).toEqual([...numbers.keys()].sort());
    expect(new Set(numbers.values()).size).toBe(names.length);
  });

  // a saved run holds its mission's slot, and the boss's health and the loot go by it: a mission put in
  // or taken out before one players have would open saved runs on another road
  it('never moves a mission that players have', () => {
    const slots = RELEASED.map((theme) => [
      theme,
      MISSIONS.find((mission) => mission.theme === theme).slot,
    ]);

    expect(Object.fromEntries(slots)).toEqual({
      phnomDa: 20,
      samborPreiKuk: 21,
      bengMealea: 22,
      neakPean: 23,
      preahKhan: 24,
      banteayChhmar: 25,
      phnomBanan: 26,
      banteaySreiDawn: 27,
      tonleSap: 12,
      taProhm: 14,
      phnomKulen: 13,
    });
  });
});
