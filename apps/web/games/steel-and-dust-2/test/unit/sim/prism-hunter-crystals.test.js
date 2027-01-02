import { describe, expect, it } from 'vitest';
import { FX_SPRITES } from '../../../src/data/fx-sprites.js';
import { CAGE } from '../../../src/data/enemies/prism-hunter-beats.js';
import { CRYSTALS } from '../../../src/data/enemies/prism-hunter-places.js';
import { crystalsAt } from '../../../src/sim/bosses/prism-hunter/crystals.js';

const bars = Array.from({ length: 17 }, (_, i) => 1000 + i * 24);
const SHIFTS = [0, 3, 6, 9];

describe('the crystals of the prism cage', () => {
  it.each(SHIFTS)('no two side by side are the same (row %i)', (shift) => {
    const crystals = crystalsAt(bars, { from: 1200, shift });
    crystals.slice(1).forEach(({ kind }, i) => expect(kind).not.toBe(crystals[i].kind));
  });

  it('come up one after the other, outward from him', () => {
    const waits = crystalsAt(bars, { from: bars[0], shift: 0 }).map((crystal) => crystal.waits);
    expect(waits[0]).toBe(0);
    waits.slice(1).forEach((wait, i) => expect(wait).toBeGreaterThan(waits[i]));
  });

  it('strike as high as they are painted, and one of each is', () => {
    const tallest = FX_SPRITES.hunterCrystal.frameHeight / 2;
    CRYSTALS.tall.forEach((tall) => expect(tall).toBeLessThan(tallest));
    expect(new Set(CRYSTALS.order).size).toBe(FX_SPRITES.hunterCrystal.frames);
  });

  it('are gone before the next row has broken out', () => {
    const [farthest] = crystalsAt([1384], { from: 1000, shift: 0 });
    const last = farthest.waits + CAGE.stands + CAGE.breaks;
    CAGE.rows.slice(1).forEach((row, i) => expect(CAGE.rows[i] + last).toBeLessThan(row));
    expect(CAGE.rows.at(-1) + last).toBeLessThanOrEqual(CAGE.over + CAGE.eases);
  });
});
