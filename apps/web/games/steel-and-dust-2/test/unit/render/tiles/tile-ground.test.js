import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../../src/config.js';
import { drawTileGround } from '../../../../src/render/tiles/tile-ground.js';
import { drawMass } from '../../../../src/render/tiles/tile-masses.js';
import { buildTerrain } from '../../../support/terrain-game.js';

const PIECES = {
  '0,0': 'top',
  '0,1': 'fill',
  '0,2': 'deep',
  '0,3': 'capL',
  '1,3': 'capR',
  '2,3': 'faceL',
  '3,3': 'faceL',
  '4,3': 'faceR',
  '5,3': 'faceR',
  '6,3': 'innerL',
  '7,3': 'innerR',
  '6,4': 'underL',
  '7,4': 'underR',
  '4,6': 'ledgeL',
  '5,6': 'ledgeM',
  '6,6': 'ledgeM',
  '7,6': 'ledgeR',
};

const ROWS = ['top', 'fill', 'deep', 'edge', 'under', 'hang', 'half', 'back'];

// the cells laid, by where they land: [x, y] -> the piece of the atlas
function lay(draw) {
  const cells = new Map();
  const context = {
    drawImage: (...args) => {
      const [, sx, sy, , , x, y] = args;
      const piece = PIECES[`${sx / 16},${sy / 16}`] ?? ROWS[sy / 16];
      cells.set(`${x},${y}`, piece);
    },

    fillRect: () => {},
  };

  draw(context);

  return cells;
}

describe('the tiled ground', () => {
  // a bank 32 high between x 64 and 128, a tread 8 high from 160 to 176
  const terrain = buildTerrain({
    ground: [
      [64, 0],
      [64, 32],
      [128, 32],
      [128, 0],
      [160, 0],
      [160, 8],
      [176, 8],
      [176, 0],
    ],
  });
  const cells = lay((context) =>
    drawTileGround(context, {}, { terrain, fromColumn: 2, toColumn: 12 }),
  );
  const top = GROUND_Y - 32;

  it('caps a high run where the ground drops away, and tucks the low run under its face', () => {
    expect(cells.get(`64,${top}`)).toBe('capL');
    expect(cells.get(`112,${top}`)).toBe('capR');
    expect(cells.get(`80,${top}`)).toBe('top');
    expect(cells.get(`48,${GROUND_Y}`)).toBe('innerR');
    expect(cells.get(`128,${GROUND_Y}`)).toBe('innerL');
  });

  it('shows the faces of the courses that stand over the low ground, and fill and deep inside', () => {
    expect(cells.get(`64,${top + 16}`)).toBe('faceL');
    expect(cells.get(`112,${top + 16}`)).toBe('faceR');
    expect(cells.get(`80,${top + 16}`)).toBe('fill');
    expect(cells.get(`80,${top + 48}`)).toBe('deep');
  });

  it('lays a tread half a block high as a half block', () => {
    expect(cells.get(`160,${GROUND_Y - 8}`)).toBe('half');
  });

  it('turns a narrow rise deep on the same row as the ground beside it, if its kit says so', () => {
    const shading = { deepFrom: 'neighbours' };
    const even = lay((context) =>
      drawTileGround(context, {}, { terrain, fromColumn: 2, toColumn: 12, shading }),
    );

    // the ground beside it shows two courses before the bottom of the view, both of fill
    const rows = [16, 32, 48].map((below) => top + below);
    expect(rows.map((y) => cells.get(`80,${y}`))).toContain('deep');
    expect(rows.map((y) => even.get(`80,${y}`))).toEqual(['fill', 'fill', 'fill']);
    expect(even.get(`48,${GROUND_Y + 16}`)).toBe('fill');
  });
});

describe('a block standing free of the ground', () => {
  it('is a ledge one course tall, and a top, faces, body and underside when taller', () => {
    const ledge = lay((context) =>
      drawMass(context, {}, { from: 0, to: 48, top: 100, bottom: 116 }),
    );

    expect([0, 16, 32].map((x) => ledge.get(`${x},100`))).toEqual(['ledgeL', 'ledgeM', 'ledgeR']);

    const block = lay((context) =>
      drawMass(context, {}, { from: 0, to: 48, top: 100, bottom: 148 }),
    );

    expect(block.get('0,100')).toBe('capL');
    expect(block.get('16,100')).toBe('top');
    expect(block.get('0,116')).toBe('faceL');
    expect(block.get('16,116')).toBe('fill');
    expect(block.get('16,132')).toBe('under');
    expect(block.get('32,132')).toBe('underR');
  });
});
