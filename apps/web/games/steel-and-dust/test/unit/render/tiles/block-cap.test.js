import { describe, expect, it } from 'vitest';
import { capPiece, drawCap, drawGrass, hasGrass } from '../../../../src/render/tiles/block-cap.js';

const SHUT = { left: false, right: false };
const CAP = { width: 58, height: 8 };
const pieceAt = (x, open, cap = CAP) => capPiece(cap, { x, open: { ...SHUT, ...open } });

describe('the piece of a cap a cell takes', () => {
  it('is the middle, at the cell’s place in the world, where the top goes on both ways', () => {
    expect(pieceAt(0)).toEqual({ sx: 0, width: 8 });
    expect(pieceAt(72)).toEqual({ sx: 8, width: 8 });
    expect(pieceAt(-8)).toEqual({ sx: 24, width: 8 });
  });

  it('is a rounded end where the top meets the air', () => {
    expect(pieceAt(72, { left: true })).toEqual({ sx: 32, width: 8 });
    expect(pieceAt(72, { right: true })).toEqual({ sx: 40, width: 9 });
    expect(pieceAt(72, { left: true, right: true })).toEqual({ sx: 49, width: 9 });
  });

  it('keeps its ends past a middle as long as its picture leaves it', () => {
    const long = { width: 122, height: 8 };

    expect(pieceAt(72, {}, long)).toEqual({ sx: 72, width: 8 });
    expect(pieceAt(104, {}, long)).toEqual({ sx: 8, width: 8 });
    expect(pieceAt(72, { left: true }, long)).toEqual({ sx: 96, width: 8 });
    expect(pieceAt(72, { right: true }, long)).toEqual({ sx: 104, width: 9 });
  });

  it('is drawn over the cell, a right end on into the column past it', () => {
    const calls = [];
    const context = { drawImage: (...args) => calls.push(args) };

    drawCap(context, CAP, { x: 72, y: 96, open: { ...SHUT, right: true } });

    expect(calls).toEqual([[CAP, 40, 0, 9, 8, 72, 96, 9, 8]]);
  });
});

describe('a cap’s grass block', () => {
  it('is carried by a cap two cells tall', () => {
    expect(hasGrass({ height: 16 })).toBe(true);
    expect(hasGrass({ height: 8 })).toBe(false);
    expect(hasGrass(null)).toBe(false);
  });

  it('is drawn from the cap’s second row over the cell and the column past it', () => {
    const calls = [];
    const context = { drawImage: (...args) => calls.push(args) };

    drawGrass(context, 'cap', { x: 72, y: 96 });

    expect(calls).toEqual([['cap', 0, 8, 9, 8, 72, 96, 9, 8]]);
  });
});
