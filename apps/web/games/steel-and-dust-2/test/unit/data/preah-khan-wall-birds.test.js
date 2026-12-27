import { describe, expect, it } from 'vitest';
import { PREAH_KHAN } from '../../../src/data/backdrops/preah-khan.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { placeDress } from '../../../src/render/tiles/tile-dress.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const { terrain, zones } = MISSIONS.find(({ theme }) => theme === 'preahKhan');
const { dress } = zones.find(({ scene }) => scene === 'wall').tiles;
const pictureOf = (file) =>
  readPngAlpha(new URL(`../../../assets/backdrops/preah-khan/${file}.png`, import.meta.url));

function placed(piece, file = PREAH_KHAN.dress[piece.name].file) {
  const art = { ...PREAH_KHAN.dress[piece.name], image: pictureOf(file) };

  return { ...placeDress(piece, art, { terrain }), image: art.image };
}

function paints({ left, top, image }, x, y) {
  const [column, row] = [x - left, y - top];
  const inside = column >= 0 && column < image.width && row >= 0 && row < image.height;

  return inside && image.alpha(column, row) > 0;
}

const stones = dress
  .filter(({ name }) => name.startsWith('painted-'))
  .map((piece) => placed(piece));

const columnsOf = ({ left, image }) =>
  Array.from({ length: image.width }, (_, column) => left + column);

function feetOf(bird) {
  const row = bird.top + bird.image.height - 1;

  return columnsOf(bird)
    .filter((x) => paints(bird, x, row))
    .map((x) => [x, row]);
}

const mynas = dress.filter(({ name }) => name.startsWith('w-myna'));
const poses = mynas.flatMap((piece) => {
  const { frames, bolts } = PREAH_KHAN.dress[piece.name];

  return [...new Set(frames.slice(0, bolts.rests))].map((file) => ({ piece, file }));
});

// Bug: a myna sat on the evening beside the wall, as the stone it was set on had moved.
describe('the mynas of the Outer Wall', () => {
  it('sit in three places', () => {
    expect(mynas).toHaveLength(3);
  });

  it.each(poses)('sits on painted stone: $piece.name as $file', ({ piece, file }) => {
    const feet = feetOf(placed(piece, file));

    expect(feet.length).toBeGreaterThan(0);
    for (const [x, y] of feet) {
      expect(
        stones.some((stone) => paints(stone, x, y)),
        `${x}, ${y}`,
      ).toBe(true);
    }
  });
});
