import { describe, expect, it } from 'vitest';
import { FX_COLORS } from '../../../src/art/fx-colors.js';
import { FX_SPRITES } from '../../../src/data/fx-sprites.js';
import { LAKE_SPRITES } from '../../../src/data/lake-sprites.js';
import { washNamed, washOf } from '../../../src/data/lake-washes.js';

const NAMES = [undefined, 'silt', 'teal', 'jade', 'grey'];

describe("what a lake's water throws up", () => {
  it('is drawn from sheets and colors the game has, whatever the water', () => {
    for (const wash of NAMES.map(washNamed)) {
      expect([null, ...Object.keys(LAKE_SPRITES)]).toContain(wash.fish);
      expect(FX_SPRITES).toHaveProperty(wash.splash);
      expect(FX_COLORS).toHaveProperty(wash.foam);
    }
  });

  it("has a boat's wake and spray from the same sheets, or none where the lake draws its own", () => {
    for (const { wake, spray } of [washNamed(), washNamed('silt'), washNamed('teal')]) {
      expect(LAKE_SPRITES).toHaveProperty(wake);
      expect(LAKE_SPRITES).toHaveProperty(spray);
    }

    expect(washNamed('jade').wake).toBeUndefined();
    expect(washNamed('jade').spray).toBeUndefined();
  });

  it('has egrets from the same sheets, or none where the scenes fly their own', () => {
    expect(LAKE_SPRITES).toHaveProperty(washNamed().egret);
    expect(LAKE_SPRITES).toHaveProperty(washNamed('silt').egret);
    expect(LAKE_SPRITES).toHaveProperty(washNamed('teal').egret);
    expect(washNamed('jade').egret).toBeUndefined();
  });

  it("is the Tonle Sap's blue unless the lake says silt or teal", () => {
    expect(washOf([{ lake: true }]).wake).toBe('wake');
    expect(washOf([{ pool: true }, { lake: true, wash: 'silt' }]).wake).toBe('pdWake');
    expect(washOf([{ lake: true, wash: 'teal' }])).toMatchObject({ wake: 'spWake', fish: null });
    expect(washOf(undefined).splash).toBe('splash');
  });
});
