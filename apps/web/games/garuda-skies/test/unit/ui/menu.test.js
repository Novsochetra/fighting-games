import { describe, expect, it, vi } from 'vitest';
import { createMenu } from '../../../src/ui/menu.js';
import { nearestSpot, spotAt } from '../../../src/ui/nearest-spot.js';

const spot = (id, x, y) => ({ id, x, y, width: 40, height: 20 });

const DOWN = { x: 0, y: 1 };
const RIGHT = { x: 1, y: 0 };

describe('where an arrow key goes', () => {
  const spots = [spot('top', 0, 0), spot('below', 0, 90), spot('aside', 60, 40)];

  it('takes the button straight ahead over a nearer one aside', () => {
    expect(nearestSpot(spots, spots[0], DOWN).id).toBe('below');
    expect(nearestSpot(spots, spots[0], RIGHT).id).toBe('aside');
  });

  it('finds nothing where there is nothing that way', () => {
    expect(nearestSpot(spots, spots[0], { x: -1, y: 0 })).toBeNull();
  });

  it('gives a point to the button drawn last over it, with room for a finger', () => {
    const stacked = [spot('under', 0, 0), spot('over', 0, 0)];

    expect(spotAt(stacked, { x: 5, y: 5 }).id).toBe('over');
    expect(spotAt(stacked, { x: 43, y: 5 })).toBeNull();
    expect(spotAt(stacked, { x: 43, y: 5 }, 5).id).toBe('over');
  });
});

function drawnMenu() {
  const menu = createMenu({ pixels: {}, cue: vi.fn() });
  const pressed = [];
  menu.begin({ time: 1, area: {}, device: 'keys' });
  for (const id of ['first', 'second']) {
    const y = id === 'first' ? 0 : 40;
    menu.spot({ ...spot(id, 0, y), onPress: () => pressed.push(id) });
  }

  return { menu, pressed };
}

describe('a menu', () => {
  it('moves the focus with the arrows and presses what holds it', () => {
    const { menu, pressed } = drawnMenu();
    menu.hear({ type: 'go', ...DOWN });
    menu.hear({ type: 'accept' });

    expect(pressed).toEqual(['second']);
  });

  it('presses only the button a finger went down and came up on', () => {
    const { menu, pressed } = drawnMenu();
    menu.hear({ type: 'press', x: 5, y: 5, finger: true });
    menu.hear({ type: 'release', x: 5, y: 45 });
    menu.hear({ type: 'press', x: 5, y: 45, finger: true });
    menu.hear({ type: 'release', x: 5, y: 45 });

    expect(pressed).toEqual(['second']);
  });

  it('forgets the old screen’s buttons as a new one opens', () => {
    const { menu, pressed } = drawnMenu();
    menu.enter('first');
    menu.hear({ type: 'accept' });

    expect(pressed).toEqual([]);
  });
});
