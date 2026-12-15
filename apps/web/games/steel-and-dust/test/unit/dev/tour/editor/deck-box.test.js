import { describe, expect, it } from 'vitest';

import { deckBox } from '../../../../../dev/tour/src/editor/deck-box.js';
import { GROUND_Y } from '../../../../../src/config.js';
import { buildTerrain } from '../../../../support/terrain-game.js';

const terrain = buildTerrain({ ground: [[0, 0]] });
const LAYERS = { art: 5, line: 2 };
const sheets = { ready: { bamboo: true }, images: { bamboo: { width: 160, height: 20 } } };

describe('the box a deck is picked by', () => {
  it('runs from a deck on legs down to the end of its legs, so a leg picks it too', () => {
    const deck = { x: 300, y: GROUND_Y - 30, width: 80, kind: 'bamboo' };

    expect(deckBox(deck, { sheets, terrain, layers: LAYERS }).box).toEqual({
      left: 300,
      top: GROUND_Y - 31,
      width: 80,
      height: 31,
    });
    expect(deckBox({ ...deck, legsUp: 20 }, { sheets, terrain, layers: LAYERS }).box.height).toBe(
      11,
    );
  });

  it('is the walk line of a deck drawn by other means, and a tile deck its depth', () => {
    expect(
      deckBox({ x: 10, y: 100, width: 40, kind: 'lift' }, { sheets, terrain, layers: LAYERS }).box
        .height,
    ).toBe(6);
    expect(
      deckBox(
        { x: 10, y: 100, width: 40, kind: 'tile', depth: 32 },
        { sheets, terrain, layers: LAYERS },
      ).box.height,
    ).toBe(32);
  });
});
