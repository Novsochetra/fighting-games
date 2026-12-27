import { describe, expect, it } from 'vitest';
import { COLORS } from '../../../../src/art/colors.js';
import { FX_COLORS } from '../../../../src/art/fx-colors.js';
import { bodyLook, tellLook } from '../../../../src/render/fighters/body-look.js';

const raider = { def: {} };
const lit = { def: { flash: { lit: true } } };

describe('the body of one who is struck', () => {
  it('is one flat shape in the colour of the blow', () => {
    expect(bodyLook(raider, COLORS.white)).toEqual({ tint: COLORS.white });
    expect(bodyLook(raider, null)).toEqual({ tint: null });
  });

  it('keeps its lines and stands in the light of the blow where its type asks for that', () => {
    expect(bodyLook(lit, COLORS.white)).toEqual({ tint: FX_COLORS.blowWhite, lit: true });
    expect(bodyLook(lit, COLORS.gold)).toEqual({ tint: FX_COLORS.blowGold, lit: true });
    expect(bodyLook(lit, FX_COLORS.iceBody)).toEqual({ tint: FX_COLORS.iceBody, relief: true });
    expect(bodyLook(lit, null)).toEqual({ tint: null });
  });
});

describe('the body of one about to strike', () => {
  it('is washed in red, or keeps its dark lines and glows where its type asks for that', () => {
    expect(tellLook(raider)).toEqual({ tint: FX_COLORS.telegraph, alpha: 0.55 });
    expect(tellLook(lit)).toEqual({ tint: FX_COLORS.tellGlow, lit: true, alpha: 1 });
  });
});
