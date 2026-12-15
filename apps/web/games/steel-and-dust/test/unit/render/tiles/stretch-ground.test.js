import { describe, expect, it } from 'vitest';
import { autoAtlases } from '../../../../src/render/tiles/stretch-ground.js';

const kit = (name, ready = true, oddStones = false) => ({
  ready,
  atlas: `${name}-atlas`,
  image: `${name}-older`,
  shading: { autotile: true, oddStones },
});

describe('the atlases of an autotiled stretch', () => {
  const zoneTiles = { kit: 'kk-earth', materials: [{ from: 0, to: 64, kit: 'kk-brick' }] };

  it("number the zone's own kit 1 and its materials on from 2, each with its own odd stones", () => {
    const kits = { 'kk-earth': kit('earth', true, true), 'kk-brick': kit('brick') };

    expect(autoAtlases(kits, zoneTiles)).toEqual([
      null,
      { image: 'earth-atlas', oddStones: true, edgePieces: false },
      { image: 'brick-atlas', oddStones: false, edgePieces: false },
    ]);
  });

  it('are none until every kit the stretch is laid in has loaded', () => {
    expect(autoAtlases({ 'kk-earth': kit('earth') }, zoneTiles)).toBeNull();
    expect(
      autoAtlases({ 'kk-earth': kit('earth'), 'kk-brick': kit('brick', false) }, zoneTiles),
    ).toBeNull();
  });
});
