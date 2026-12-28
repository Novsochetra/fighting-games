import { describe, expect, it } from 'vitest';
import { TIPS } from '../../../src/data/help-tips.js';
import { createHelpState } from '../../support/help-state.js';
import { helpPage } from '../../../src/ui/help/help-pages.js';
import { buttonWords, deviceOf } from '../../../src/ui/help/key-label.js';
import { keyRuns, runsText } from '../../../src/ui/help/key-runs.js';
import { rosterRow } from '../../../src/ui/help/help-roster.js';

const bodyOf = (state, player) => helpPage(createHelpState(state), player).body;

const player = ({ hero = 'bokator', touch = false } = {}) => ({
  game: { settings: { hero, stick: 'fixed' } },
  ui: { lastInput: touch ? 'touch' : 'key', isTouchOn: () => touch },
  layout: { padLayout: () => ({ items: [] }) },
});

describe('the names of the buttons', () => {
  it('are those of what the player holds', () => {
    expect(buttonWords('↓ + K, then J', 'keys')).toBe('↓ + K, then J');
    expect(buttonWords('↓ + K, then J', 'touch')).toBe('↓ + HEAVY, then ATTACK');
    expect(buttonWords('Shift, Space, L', 'pad')).toBe('B, A, RB');
  });

  it('follow the player from the screen to a gamepad', () => {
    expect(deviceOf({ lastInput: 'touch', isTouchOn: () => true })).toBe('touch');
    expect(deviceOf({ lastInput: 'pad', isTouchOn: () => true })).toBe('pad');
    expect(deviceOf({ lastInput: 'mouse', isTouchOn: () => false })).toBe('keys');
  });

  it('count a button pressed over and over once', () => {
    const runs = keyRuns(['L1', 'L2', 'L3', 'K1', 'L1'], 'touch');

    expect(runs.map(({ count }) => count)).toEqual([3, 1, 1]);
    expect(runsText(runs)).toBe('ATTACK x3, HEAVY, ATTACK');
  });
});

describe('the first page', () => {
  it('has a door to each of the others, and no page of sounds', () => {
    const doors = [...bodyOf({}, player()).matchAll(/data-page="(\w+)"/g)].map(([, page]) => page);

    expect(doors).toEqual(['controls', 'heroes', 'tips']);
  });
});

describe('the Tips pages', () => {
  it('show a picture of each enemy beside how to beat it', () => {
    const html = bodyOf({ page: 'tips', tab: 'enemies' }, player());

    expect(html.match(/class="help-foe"/g)).toHaveLength(TIPS.enemies.length);
    expect(html).toContain('Bulwark');
  });

  it('name the buttons the player has', () => {
    const basics = { page: 'tips', tab: 'basics' };

    expect(bodyOf(basics, player())).toContain('↓ + K throws');
    expect(bodyOf(basics, player({ touch: true }))).toContain('↓ + HEAVY throws');
  });
});

describe('the keys up and down over the heroes', () => {
  const from = (index, step) => rosterRow({ index, step, columns: 3, count: 14 });

  it("go from the player's own hero to the rows of the others", () => {
    expect(from(0, 1)).toBe(1);
    expect(from(2, 1)).toBe(5);
    expect(from(5, -1)).toBe(2);
    expect(from(2, -1)).toBe(0);
  });

  it('come to Back past the last row, and round to the top again', () => {
    expect(from(11, 1)).toBe(13);
    expect(from(13, 1)).toBe(0);
    expect(from(13, -1)).toBe(12);
    expect(from(0, -1)).toBe(13);
  });
});
