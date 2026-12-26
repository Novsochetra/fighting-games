import { readFileSync } from 'node:fs';
import { describe, expect, it } from 'vitest';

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
  it('follows the numbers of their files, so none takes the place of another', () => {
    const numbers = numbersByName();
    const order = listedNames().map((name) => numbers.get(name));

    expect(order).toEqual([...new Set(order)].sort((first, second) => first - second));
    expect(order).toHaveLength(numbers.size);
  });
});
