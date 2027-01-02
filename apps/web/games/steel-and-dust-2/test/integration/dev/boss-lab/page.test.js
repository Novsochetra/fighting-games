import { readFileSync } from 'node:fs';
import { describe, expect, it } from 'vitest';
import { ACTS } from '../../../../dev/boss-lab/src/acts.js';

const page = readFileSync(new URL('../../../../dev/boss-lab/index.html', import.meta.url), 'utf8');
const parts = readFileSync(
  new URL('../../../../dev/boss-lab/src/view/find-parts.js', import.meta.url),
  'utf8',
);
const all = (text, pattern) => [...text.matchAll(pattern)].map(([, name]) => name);

describe('the page of the boss lab', () => {
  it('has an act for each of its buttons', () => {
    const buttons = all(page, /data-do="(\w+)"/g);
    expect(buttons).toHaveLength(9);
    buttons.forEach((name) => expect(ACTS[name], name).toBeTypeOf('function'));
  });

  it('has each part its code looks for', () => {
    const wanted = all(parts.slice(0, parts.indexOf('const BUTTONS')), /'(\w+)'/g);
    const there = all(page, /data-lab="(\w+)"/g);
    expect([...there].sort()).toEqual([...wanted].sort());
  });
});
