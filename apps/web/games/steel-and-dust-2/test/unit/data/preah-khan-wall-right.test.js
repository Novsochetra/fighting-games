import { describe, expect, it } from 'vitest';
import { PREAH_KHAN } from '../../../src/data/backdrops/preah-khan.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { placeDress } from '../../../src/render/tiles/tile-dress.js';
import { readPngAlpha } from '../../support/png-alpha.js';

// the row under the screen the painted stones end on
const FOOT = 232;

const { terrain, zones } = MISSIONS.find(({ theme }) => theme === 'preahKhan');
const wall = zones.find(({ scene }) => scene === 'wall');
const galleries = zones[zones.indexOf(wall) + 1];

function placedIn(zone, wanted) {
  const dress = zone.tiles.dress.find(({ name }) => name === wanted);
  const art = PREAH_KHAN.dress[wanted];
  const image = readPngAlpha(
    new URL(`../../../assets/backdrops/preah-khan/${art.file}.png`, import.meta.url),
  );
  const { left, top } = placeDress(dress, { ...art, image }, { terrain });

  return { left, top, image };
}

const gate = placedIn(wall, 'painted-gate');
const isStone = (x, y) => Boolean(gate.image.alpha(x - gate.left, y - gate.top));

describe('the right end of the Outer Wall', () => {
  // the ground kit is solid in these two cells, and its bare fill would show in the open door
  it.each([
    [4560, 4576],
    [4608, 4624],
  ])('has painted stones over the corner of the passage from %i to %i', (from, past) => {
    for (let x = from; x < past; x++) {
      for (let y = 136; y < 144; y++) {
        expect(isStone(x, y), `${x}, ${y}`).toBe(true);
      }
    }
  });

  it('lets the evening in at the small door', () => {
    expect(isStone(4593, 154)).toBe(false);
    expect(isStone(4593, 180)).toBe(false);
  });

  it('lays the hall on the same spot from the wall and from the galleries', () => {
    const here = placedIn(wall, 'painted-hall');
    const there = placedIn(galleries, 'painted-hall');

    expect([there.left, there.top]).toEqual([here.left, here.top]);
  });

  // Bug: the broken wall hung half over the screen, as the ground it is counted from is the galleries' own.
  it.each([
    ['painted-gate', wall],
    ['painted-hall', wall],
    ['painted-end', galleries],
  ])('stands %s on the row under the screen', (name, zone) => {
    const { top, image } = placedIn(zone, name);

    expect(top + image.height).toBe(FOOT);
  });
});
