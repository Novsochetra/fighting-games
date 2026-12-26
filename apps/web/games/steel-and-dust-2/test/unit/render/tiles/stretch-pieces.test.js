import { describe, expect, it } from 'vitest';
import { layoutZoneTiles } from '../../../../src/data/missions/tile-layout.js';
import { piecesOf } from '../../../../src/render/tiles/stretch-pieces.js';

const ZONE = { left: 0, right: 384 };
const LAMP = { ready: true, dressName: 'lamp', anchor: 'top', frames: [], image: { height: 20 } };
const terrain = {
  profile: [
    [0, 184],
    [384, 184],
  ],
  platforms: [
    { kind: 'tile', x: 0, y: 120, width: 32 },
    { kind: 'tile', x: 200, y: 120, width: 32, bare: true },
  ],
};

function piecesUnder(blocks) {
  const tiles = layoutZoneTiles({ tiles: 'kit', blocks, dress: [[110, 'lamp', 'hang']] }, ZONE);

  return piecesOf(
    { from: 0, to: 384, zone: { ...ZONE, tiles } },
    { terrain, tiles: { dress: { lamp: LAMP } } },
  );
}

// a zone that is one painting has its ceiling and its decks in that painting (the Passages of Beng Mealea)
describe("a stretch's stones", () => {
  const { masses, placed } = piecesUnder([
    [0, 96, 216, 136],
    [96, 192, 216, 136, { solid: true, bare: true }],
  ]);

  it('are laid by the kit for each block and deck but the bare ones', () => {
    expect(masses.map(({ from, to }) => [from, to])).toEqual([
      [0, 96],
      [0, 32],
    ]);
  });

  it('still have a bare block to hang a lamp from', () => {
    expect(placed.map(({ top }) => top)).toEqual([48]);
  });

  it('keep a bare block solid over a rising head', () => {
    const { blocks } = layoutZoneTiles(
      { tiles: 'kit', blocks: [[96, 192, 216, 136, { solid: true, bare: true }]] },
      ZONE,
    );

    expect(blocks[0]).toMatchObject({ solid: true, bare: true, bottom: 48 });
  });
});
