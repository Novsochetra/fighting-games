import { describe, expect, it } from 'vitest';
import { designOf } from '../../../src/data/missions/specs/13-tonle-sap-design.js';

const { at, floors, hollows, painted, gaps, highWays, highSteps, boards, standing } = designOf(68);

describe('the Tonle Sap laid in the columns and rows of its paintings', () => {
  it("counts a column from the zone's left wall", () => {
    expect(at(0)).toBe(68);
    expect(at(100)).toBe(168);
  });

  it('writes floors as sheer steps, each level up to the next', () => {
    expect(
      floors({ from: -300, to: 400, row: 184 }, [
        [0, 160],
        [80, 192],
      ]),
    ).toEqual([
      [-300, 0],
      [68, 0],
      [68, 24],
      [148, 24],
      [148, -8],
      [400, -8],
    ]);
  });

  it('reads hollows and gaps off the screen', () => {
    expect(hollows([[96, 128, 152]])).toEqual([[164, 196, 32]]);
    expect(gaps([[168, 192]])).toEqual([[236, 260, 'pool', 'grey']]);
  });

  it('lays no tile at all where every floor is a picture, a block going with the floor under its middle', () => {
    const steps = [
      [0, 160],
      [80, 192],
    ];

    expect(painted({ from: -304, to: 400, row: 184 }, steps)).toEqual([
      [-304, 64, 0],
      [64, 144, 24],
      [144, 400, -8],
    ]);
  });

  it('gives what is stood on no picture, as the scene has it painted', () => {
    const [porch] = highWays([[192, 240, 112]]);
    const [plank] = boards([[119, 48, 153]]);

    expect(porch).toEqual({ at: 260, width: 240, top: 72, kind: 'tile', bare: true, roof: true });
    expect(plank).toEqual({ at: 187, width: 48, top: 31, kind: 'tile', bare: true, tread: true });
  });

  it('lets feet step along high ways that lie close, as up a roof', () => {
    expect(highSteps([[192, 240, 112]])).toEqual([
      { ...highWays([[192, 240, 112]])[0], tread: true },
    ]);
  });

  it('stands a raider on a painted row', () => {
    expect(standing('sling', 268, 112)).toEqual(['sling', 336, 72]);
  });
});
