import { describe, expect, it } from 'vitest';

import { deckBox } from '../../../../../dev/tour/src/editor/deck-box.js';
import { GROUND_Y } from '../../../../../src/config.js';
import { buildTerrain } from '../../../../support/terrain-game.js';

const terrain = buildTerrain({ ground: [[0, 0]] });
const LAYERS = { art: 5, line: 2 };
const sheets = { ready: { oldtimber: true }, images: { oldtimber: { width: 160, height: 20 } } };

describe('the box a deck is picked by', () => {
  it('runs from a deck on legs down to the end of its legs, so a leg picks it too', () => {
    const deck = { x: 300, y: GROUND_Y - 30, width: 80, kind: 'oldtimber' };

    expect(deckBox(deck, { sheets, terrain, layers: LAYERS }).box).toEqual({
      left: 300,
      top: GROUND_Y - 33,
      width: 80,
      height: 33,
    });
    expect(deckBox({ ...deck, legsUp: 20 }, { sheets, terrain, layers: LAYERS }).box.height).toBe(
      13,
    );
  });

  it('ends at the ground where the road is higher than the picture is long', () => {
    const deck = { x: 300, y: GROUND_Y - 30, width: 80, kind: 'oldtimber' };
    const long = { ready: { oldtimber: true }, images: { oldtimber: { width: 160, height: 100 } } };
    const { box } = deckBox(deck, { sheets: long, terrain, layers: LAYERS });

    expect(box.top + box.height).toBe(GROUND_Y);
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
