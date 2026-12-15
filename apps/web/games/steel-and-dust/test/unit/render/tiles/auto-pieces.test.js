import { describe, expect, it } from 'vitest';
import { EDGE } from '../../../../../../packages/map/src/tile-grid.js';
import { lipOf, pieceOfMask } from '../../../../src/render/tiles/auto-pieces.js';
import { layerOf, piece } from '../../../support/text-layer.js';

const { up, right, down, left } = EDGE;

describe('the piece of an autotiled cell', () => {
  it('has one for every way its four sides can meet its own material', () => {
    expect(Array.from({ length: 16 }, (_, mask) => pieceOfMask(mask))).toEqual([
      'single',
      'colB',
      'capL',
      'bl',
      'colT',
      'colM',
      'tl',
      'l',
      'capR',
      'br',
      'capM',
      'b',
      'tr',
      'r',
      't',
      'c',
    ]);
    expect(pieceOfMask(right | down)).toBe('tl');
    expect(pieceOfMask(up | left)).toBe('br');
    expect(pieceOfMask(right | left)).toBe('capM');
    expect(pieceOfMask(up | down)).toBe('colM');
  });

  it("lays a block three courses tall in its 3 x 3 pieces, its top by each side's own drop", () => {
    const block = layerOf(`
      .....
      .###.
      .###.
      .###.
      .###.
      .###.
      .###.
      .....
    `);

    expect([1, 2, 3].map((column) => piece(block, column, 1))).toEqual([
      ['tl', 't', false],
      ['t', false],
      ['t', 'tr', false],
    ]);
    expect([1, 2, 3].map((column) => piece(block, column, 2))).toEqual([
      ['tl', 't', true],
      ['t', true],
      ['t', 'tr', true],
    ]);
    expect([1, 2, 3].map((column) => piece(block, column, 4))).toEqual([
      ['l', true],
      ['c', true],
      ['r', true],
    ]);
    expect([1, 2, 3].map((column) => piece(block, column, 5))).toEqual([
      ['bl', false],
      ['b', false],
      ['br', false],
    ]);
  });

  it('lays a ledge one course tall from its caps, and a lone block as a single', () => {
    const ledges = layerOf(`
      .......
      ###..#.
      ###..#.
      .......
    `);

    expect([0, 1, 2, 5].map((column) => piece(ledges, column, 1)[0])).toEqual([
      'capM',
      'capM',
      'capR',
      'single',
    ]);
    expect(piece(layerOf('...\n.#.\n.#.\n...'), 1, 2)).toEqual(['single', true]);
    expect(piece(layerOf('....\n.##.\n.##.\n....'), 1, 1)).toEqual(['capL', false]);
  });

  it('lays a pillar one column wide from its top, middle and foot', () => {
    const pillar = layerOf(`
      ...
      .#.
      .#.
      .#.
      .#.
      .#.
      .#.
      ...
    `);

    expect(piece(pillar, 1, 1)).toEqual(['tl', 'tr', false]);
    expect([3, 5].map((row) => piece(pillar, 1, row)[0])).toEqual(['colM', 'colB']);
  });

  it('runs the ground on past the edge of the grid with no edge drawn there', () => {
    const ground = layerOf(`
      ...
      ###
      ###
    `);

    expect(piece(ground, 0, 1)).toEqual(['t', false]);
    expect(piece(ground, 2, 2)).toEqual(['t', true]);
  });
});

describe('the corners and steps of autotiled ground', () => {
  it('cuts an inner corner into the quarter where a taller face meets the ground beside it', () => {
    const step = layerOf(`
      .....
      ..###
      ..###
      #####
      #####
      #####
      #####
    `);

    expect(piece(step, 2, 3)).toEqual(['innerTL', 'c', false]);
    expect(piece(step, 2, 4)).toEqual(['c', true]);
    expect(piece(step, 1, 3)).toEqual(['t', false]);

    const mirrored = layerOf(`
      .....
      ###..
      ###..
      #####
      #####
    `);

    expect(piece(mirrored, 2, 3)).toEqual(['c', 'innerTR', false]);
  });

  it('cuts the inner corners under a ceiling into the lower quarters', () => {
    const cave = layerOf(
      `
      #####
      #####
      ##.##
      ##.##
      #####
      #####
    `,
      0,
    );

    expect(piece(cave, 1, 1)).toEqual(['c', 'innerBR', true]);
    expect(piece(cave, 3, 1)).toEqual(['innerBL', 'c', true]);
    expect(piece(cave, 1, 4)).toEqual(['c', 'innerTR', false]);
    expect(piece(cave, 3, 4)).toEqual(['innerTL', 'c', false]);
    expect(piece(cave, 2, 0)).toEqual(['b', false]);
    expect(piece(cave, 2, 1)).toEqual(['b', true]);
  });

  it('cuts both corners where a pillar one column wide stands on the ground', () => {
    const pillar = layerOf(`
      .....
      ..#..
      ..#..
      #####
      #####
    `);

    expect(piece(pillar, 2, 3)).toEqual(['innerTL', 'innerTR', false]);
  });

  it('lays the top course over a drop of half a block from its riser, never from fill', () => {
    const riser = layerOf(`
      .....
      ..###
      #####
      #####
      #####
    `);

    expect(piece(riser, 2, 1)).toEqual(['riserL', 't', false]);
    expect(piece(riser, 2, 2)).toEqual(['riserL', 't', true]);
    expect(piece(riser, 1, 2)).toEqual(['t', false]);
    expect(piece(riser, 1, 3)).toEqual(['c', false]);
  });

  it('closes each end of a stair tread half a block over the ground on either side', () => {
    const stair = layerOf(`
      .......
      ...#...
      ..###..
      .#####.
      #######
      #######
    `);

    expect(piece(stair, 3, 1)).toEqual(['riserL', 'riserR', false]);
    expect(piece(stair, 2, 2)).toEqual(['riserL', 't', false]);
    expect(piece(stair, 4, 2)).toEqual(['t', 'riserR', false]);
    expect(piece(stair, 0, 4)).toEqual(['t', false]);
  });

  it('keeps the full corner where the ground beside drops a whole block or more', () => {
    const step = layerOf(`
      .....
      ..###
      ..###
      #####
    `);

    expect(piece(step, 2, 1)).toEqual(['tl', 't', false]);
  });

  it('lays a free tread half a block tall from the half pieces, by its open ends', () => {
    const treads = layerOf('.......\n###.#..\n.......');

    expect([0, 1, 2, 4].map((column) => piece(treads, column, 1)[0])).toEqual([
      'halfM',
      'halfM',
      'halfR',
      'halfOne',
    ]);
  });

  it('draws edges where two materials meet, as where the ground meets the air', () => {
    const wall = layerOf(`
      ......
      ...bbb
      ...bbb
      ######
      ######
    `);

    expect(piece(wall, 3, 1)).toEqual(['capL', false]);
    expect(piece(wall, 3, 3)).toEqual(['t', false]);
    expect(piece(wall, 2, 3)).toEqual(['t', false]);
  });
});

describe('the lip on a top', () => {
  it('ends where the top ends, and stands alone on a single', () => {
    expect(lipOf(left | right | down)).toBe('lip');
    expect(lipOf(right | down)).toBe('lipL');
    expect(lipOf(left | down)).toBe('lipR');
    expect(lipOf(down)).toBe('lipOne');
  });
});
