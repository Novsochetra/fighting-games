import { describe, expect, it } from 'vitest';
import { designOf, dressOf } from '../../../src/data/missions/specs/14-phnom-kulen-design.js';

const design = designOf(-300);

describe('Phnom Kulen laid in the columns and rows of its designs', () => {
  it("counts a column from the zone's left wall", () => {
    expect(design.at(0)).toBe(-300);
    expect(design.at(330)).toBe(30);
  });

  it('writes floors as sheer steps, each level up to the next', () => {
    const steps = [
      [112, 152],
      [144, 192],
    ];

    expect(design.floors({ to: 200, row: 160 }, steps)).toEqual([
      [-300, 24],
      [-188, 24],
      [-188, 32],
      [-156, 32],
      [-156, -8],
      [-100, -8],
    ]);
  });

  it('reads hanging stone, back walls and painted floors off the screen', () => {
    for (const read of [design.blocks, design.backs, design.painted]) {
      expect(read([[1056, 1136, 96, 136]])).toEqual([[756, 836, 88, 48]]);
    }
  });

  it('gives what is stood on no picture, as the scene has it painted', () => {
    const bare = { at: 634, width: 62, top: 90, kind: 'tile', bare: true };
    const row = [934, 62, 94];

    expect(design.highWays([row])).toEqual([{ ...bare, roof: true }]);
    expect(design.highSteps([row])).toEqual([{ ...bare, roof: true, tread: true }]);
    expect(design.boards([row])).toEqual([{ ...bare, tread: true }]);
  });

  it('hangs a roof that stops a head, and lays water waded from its line down', () => {
    expect(design.roofs([[1056, 1136, 96, 136]])).toEqual([[756, 836, 88, 48, { solid: true }]]);
    expect(design.waters([[480, 700, 176]])).toEqual([[180, 400, { wade: 0.84, rise: 8 }]]);
  });

  it('stands a raider on a painted row', () => {
    expect(design.standing('sling', 236, 93)).toEqual(['sling', -64, 91]);
  });

  it('sets small things on the ground there, as deep in it as the design has their foot', () => {
    const steps = [
      [0, 160],
      [112, 152],
    ];

    const dress = dressOf({ at: design.at, art: 'trail' }, steps, [
      ['fern', 90, 160],
      ['jar', 120, 154],
    ]);
    expect(dress).toEqual([
      [-210, 'pk2-trail-fern', 0],
      [-180, 'pk2-trail-jar', -2],
    ]);
  });
});
