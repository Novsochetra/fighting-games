import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../../src/config.js';
import { placeDress, placeHanger } from '../../../../src/render/tiles/tile-dress.js';
import { buildTerrain } from '../../../support/terrain-game.js';

const terrain = buildTerrain({
  ground: [
    [64, 0],
    [64, 32],
    [128, 32],
    [128, 0],
  ],
  platforms: [{ at: 300, width: 64, rise: 48, kind: 'tile' }],
});
const ceiling = { from: 400, to: 464, top: 40, bottom: 72 };
const road = { terrain, masses: [ceiling] };
const art = (width, height, extra = {}) => ({ image: { width, height }, ready: true, ...extra });
const dress = (x, on, raise = 0) => ({ x, name: 'piece', on, raise, behind: false });

describe('a piece of dressing set by hand', () => {
  it('stands on the ground under its spot, centred or by its left edge, raised as it says', () => {
    const bank = GROUND_Y - 32;

    expect(placeDress(dress(96, 'ground'), art(16, 24), road)).toMatchObject({
      left: 88,
      top: bank - 24,
      sways: false,
    });
    expect(placeDress(dress(96, 'ground', 8), art(16, 24), road).top).toBe(bank - 32);
    expect(placeDress(dress(96, 'ground'), art(16, 24, { anchor: 'left' }), road).left).toBe(96);
  });

  it('stands on the deck over its spot when it is set on the top', () => {
    expect(placeDress(dress(320, 'top'), art(16, 24), road).top).toBe(GROUND_Y - 48 - 24);
  });

  it('is lifted over the ledge or the hook it is set on by its raise', () => {
    expect(placeDress(dress(320, 'top', 10), art(16, 24), road).top).toBe(GROUND_Y - 48 - 24 - 10);
    expect(placeDress(dress(420, 'hang', 8), art(16, 20), road).top).toBe(72 - 8);
  });

  it('hangs from the block over its spot or from the top of the screen, reaching clear of the floor', () => {
    const hanging = placeDress(dress(420, 'hang'), art(16, 200), road);

    expect(hanging).toMatchObject({ top: 72, sways: true, reach: GROUND_Y - 24 - 72 });
    expect(placeDress(dress(600, 'sky'), art(16, 40), road)).toMatchObject({ top: 0, reach: 40 });
  });

  it('hangs `lift` rows up into what it hangs from when its art asks', () => {
    const plain = placeDress(dress(420, 'hang'), art(16, 40), road);
    const lifted = placeDress(dress(420, 'hang'), art(16, 40, { lift: 2 }), road);

    expect(lifted.top).toBe(plain.top - 2);
  });

  it('hangs from a hollow in the ground, down to the hollow’s own floor', () => {
    const hollow = { from: 64, to: 128, bottom: GROUND_Y - 8, floor: GROUND_Y + 56 };
    const hung = placeDress(dress(96, 'hang'), art(16, 60), { terrain, masses: [hollow] });

    expect(hung).toMatchObject({ top: GROUND_Y - 8, sways: true, reach: 40 });
  });

  it('is not hung where nothing is overhead', () => {
    expect(placeDress(dress(600, 'hang'), art(16, 40), road)).toBeNull();
  });
});

describe('a hanger', () => {
  const pieces = {
    'hang-root': art(16, 120),
    'hang-root-60': art(16, 60),
    'hang-root-30': art(16, 30),
    vine: art(16, 200),
  };

  it('hangs its own picture when it ends clear of what is under it', () => {
    const placed = placeHanger({ ...dress(600, 'sky'), name: 'hang-root-60' }, { ...road, pieces });

    expect(placed.art).toBe(pieces['hang-root-60']);
  });

  it('gives way to the tallest of its kind that fits, and to none when none does', () => {
    const tooLong = { ...dress(420, 'hang'), name: 'hang-root' };
    const lowCeiling = { ...ceiling, bottom: GROUND_Y - 80 };

    expect(placeHanger(tooLong, { terrain, masses: [ceiling], pieces }).art).toBe(
      pieces['hang-root-60'],
    );
    expect(
      placeHanger({ ...tooLong, name: 'vine' }, { terrain, masses: [lowCeiling], pieces }),
    ).toBe(null);
  });
});
