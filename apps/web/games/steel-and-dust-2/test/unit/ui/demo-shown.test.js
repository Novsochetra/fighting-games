import { describe, expect, it } from 'vitest';
import { HEROES } from '../../../src/data/heroes.js';
import { demoShown } from '../../../src/ui/help/demo-shown.js';

const shownOn = (tab, { demoHero = null, own = 'blue' } = {}) =>
  demoShown({ tab, demoHero, demo: null }, own);

describe('the demo How to play opens on', () => {
  it("is of the player's own hero until another is picked", () => {
    expect(shownOn('combos').heroId).toBe('blue');
    expect(shownOn('combos', { demoHero: 'moss' }).heroId).toBe('moss');
  });

  it.each(['controls', 'combos', 'moves'])(
    'is of the first hero on %s for a saved hero the game does not know',
    (tab) => {
      expect(shownOn(tab, { own: 'gone' }).heroId).toBe(HEROES[0].id);
    },
  );

  it('is none on a tab without demos', () => {
    expect(shownOn('tips')).toBeNull();
  });
});
