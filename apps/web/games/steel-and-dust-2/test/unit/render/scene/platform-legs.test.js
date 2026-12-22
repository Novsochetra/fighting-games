import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../../src/config.js';
import { legLength, legTopOf } from '../../../../src/render/scene/platforms.js';
import { buildTerrain } from '../../../support/terrain-game.js';

const terrain = buildTerrain({ ground: [[0, 0]] });
const sprite = { topY: 2, legs: [16, 64] };
const image = { height: 20 };

describe("a deck's legs", () => {
  it('reach down to the ground, or stop as far over it as the deck says', () => {
    const deck = { x: 300, y: GROUND_Y - 30 };
    const legTop = legTopOf(deck, { image, sprite });

    expect(legTop).toBe(GROUND_Y - 30 + 9);
    expect(legLength(deck, { terrain, legX: 16, legTop })).toBe(21);
    expect(legLength({ ...deck, legsUp: 20 }, { terrain, legX: 16, legTop })).toBe(1);
  });
});
