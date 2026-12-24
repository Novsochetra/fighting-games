import { describe, expect, it } from 'vitest';
import { nextView } from '../../../src/hud/next-view.js';

const VIEWS = [
  ['Behind', 9],
  ['High up', 260],
  ['Through my eyes', 0.6],
];

describe('the next view', () => {
  it('goes round the list', () => {
    expect(nextView(VIEWS, 9)[0]).toBe('High up');
    expect(nextView(VIEWS, 10)[0]).toBe('High up');
    expect(nextView(VIEWS, 0.6)[0]).toBe('Behind');
  });

  it('starts the list from a distance that is none of them', () => {
    expect(nextView(VIEWS, 60)[0]).toBe('Behind');
  });
});
