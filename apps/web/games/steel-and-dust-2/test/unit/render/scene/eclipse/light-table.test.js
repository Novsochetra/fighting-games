import { describe, expect, it } from 'vitest';
import { BANTEAY_CHHMAR_ECLIPSE as COLORS } from '../../../../../src/art/painted-themes/banteay-chhmar-eclipse.js';
import { LIGHT } from '../../../../../src/data/backdrops/banteay-chhmar-light.js';
import { lightAt } from '../../../../../src/render/scene/eclipse/light-table.js';

const PHASES = Array.from({ length: 401 }, (_, i) => i / 200);
const channels = (color) => [1, 3, 5].map((i) => parseInt(color.slice(i, i + 2), 16));
const at = (phase) => lightAt(LIGHT, phase, COLORS.tones);
const brightness = (color) => {
  const [red, green, blue] = channels(color);

  return (red * 0.3 + green * 0.59 + blue * 0.11) / 255;
};

describe('what the world does as the sun is eaten', () => {
  it('names a tone of the theme in every row, the rows going on from phase to phase', () => {
    const phases = LIGHT.map((row) => row.at);

    expect(phases).toEqual([...phases].sort((first, second) => first - second));
    expect([phases[0], phases[phases.length - 1]]).toEqual([0, 2]);
    expect(LIGHT.every(({ tone }) => COLORS.tones[tone])).toBe(true);
  });

  it('never leaves the world under half its brightness, nor well over it at totality', () => {
    const darkest = Math.min(
      ...PHASES.flatMap((phase) => [at(phase).high, at(phase).low]).map(brightness),
    );

    expect(darkest).toBeGreaterThan(0.6);
    expect(brightness(at(1).high)).toBeLessThan(0.8);
  });

  it('leaves a whole sun nearly every colour as it was painted', () => {
    expect(brightness(at(0).high)).toBeCloseTo(1);
    expect(brightness(at(2).low)).toBeGreaterThan(0.95);
  });

  it('slides: no step of the sun changes anything by much', () => {
    const jumps = PHASES.slice(1).flatMap((phase, i) => {
      const [before, after] = [at(PHASES[i]), at(phase)];
      const tones = ['high', 'low'].map(
        (name) => brightness(after[name]) - brightness(before[name]),
      );

      return [...tones, after.hole - before.hole, after.lamps - before.lamps].map(Math.abs);
    });

    expect(Math.max(...jumps)).toBeLessThan(0.07);
  });

  it('goes from a cool ground to a bronze one as the last of it goes', () => {
    const warmth = (phase) => {
      const [red, , blue] = channels(at(phase).low);

      return red - blue;
    };

    expect(warmth(0.64)).toBeLessThan(30);
    expect(warmth(1)).toBeGreaterThan(60);
  });
});
