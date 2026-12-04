import { describe, expect, it } from 'vitest';
import { drawDecks } from '../../../../src/render/tiles/tile-decks.js';

const decks = { hangingStone: { ready: true, image: { width: 32 }, walk: 10, sink: 2 } };
const terrain = { platforms: [{ x: 200, y: 120, width: 32, kind: 'hangingStone' }] };

function topOf(fighters) {
  const tops = [];
  const painter = { context: { drawImage: (image, x, y) => tops.push(y) } };
  drawDecks(painter, { terrain, decks, cameraX: 0, fighters });

  return tops[0];
}

describe('a deck drawn from a picture', () => {
  it('sits with its walk row on the deck, and a hanging one sinks while someone stands on it', () => {
    const standing = { x: 210, y: 120, airborne: false };

    expect(topOf([])).toBe(110);
    expect(topOf([standing])).toBe(112);
    expect(topOf([{ ...standing, airborne: true }])).toBe(110);
  });
});
