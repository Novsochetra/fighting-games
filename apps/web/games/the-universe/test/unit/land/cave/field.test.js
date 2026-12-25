import { describe, expect, it } from 'vitest';
import {
  caveSpace,
  nearPart,
  slopeAt,
  smoothLeast,
  smoothMost,
} from '../../../../src/land/cave/field.js';
import { NO_FLOOR } from '../../../../src/land/cave/cave-shape.js';
import { size } from '../../../../src/land/vectors.js';

const UP = [0, 1, 0];
const ROOM = { at: [0, 0, 0], up: UP, wide: 30, tall: 16, floor: 8 };
const TUBE = {
  from: [30, 0, 0],
  way: [40, 0, 0],
  up: UP,
  longSquared: 1600,
  wide: 5,
  wideEnd: 5,
  floor: NO_FLOOR,
};
const plan = { noise: 3, rooms: [ROOM], tubes: [TUBE], columns: [] };

describe('the shape of a cave', () => {
  it('is open air in a room and in a tunnel, and rock outside', () => {
    expect(caveSpace(plan, [0, 0, 0])).toBeLessThan(-3);
    expect(caveSpace(plan, [60, 0, 0])).toBeLessThan(0);
    expect(caveSpace(plan, [0, 40, 0])).toBeGreaterThan(5);
    expect(caveSpace(plan, [60, 0, 20])).toBeGreaterThan(5);
  });

  it('has a flat floor above the bottom of its round room', () => {
    expect(caveSpace(plan, [0, -6, 0])).toBeLessThan(0);
    expect(caveSpace(plan, [0, -11, 0])).toBeGreaterThan(0);
  });

  it('stands a column of rock in the open', () => {
    const column = { from: [10, -9, 0], up: UP, tall: 26, wide: 2.5 };
    expect(caveSpace(plan, [10, 0, 0])).toBeLessThan(0);
    expect(caveSpace({ ...plan, columns: [column] }, [10, -7.5, 0])).toBeGreaterThan(0);
  });

  it('points its slope out of the air and into the rock', () => {
    expect(slopeAt(plan, [0, 14, 0])[1]).toBeGreaterThan(0.5);
    expect(size(slopeAt(plan, [0, 14, 0]))).toBeCloseTo(1, 6);
  });

  it('is the same near a place when only the near parts are asked', () => {
    const part = nearPart(plan, [64, 0, 0], 12);
    expect(part.rooms).toHaveLength(0);
    expect(caveSpace(part, [64, 0, 1])).toBeCloseTo(caveSpace(plan, [64, 0, 1]), 6);
  });
});

describe('the soft joins', () => {
  it('are the plain least and most once two shapes are far from each other', () => {
    expect(smoothLeast(1, 9, 2)).toBe(1);
    expect(smoothMost(1, 9, 2)).toBe(9);
    expect(smoothLeast(1, 1, 2)).toBeLessThan(1);
  });
});
