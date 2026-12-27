import { describe, expect, it } from 'vitest';
import { COLORS } from '../../../../src/art/colors.js';
import { FX_COLORS } from '../../../../src/art/fx-colors.js';
import { ENEMY_TYPES } from '../../../../src/data/enemies/enemy-types.js';
import { hitTint, washOf } from '../../../../src/render/fighters/hit-wash.js';

const { ap, guardian, knife, yeak } = ENEMY_TYPES;

describe('the colour of a blow over whoever takes it', () => {
  it('covers a raider, and a boss of his own size', () => {
    for (const type of [knife, guardian]) {
      expect(washOf(type, COLORS.white)).toBe(1);
      expect(washOf(type, COLORS.gold)).toBe(1);
    }
  });

  it('is a thin white over a giant, whose gold is an edge round him', () => {
    expect(washOf(yeak, COLORS.white)).toBeLessThan(0.5);
    expect(washOf(yeak, COLORS.gold)).toBe(0);
  });

  // Bug: most blows of a fight with her leave her as she is, and each turned her head and her hair one
  // flat yellow, her face and her tells with it
  it('leaves the face of the Ap to see through the gold', () => {
    expect(washOf(ap, COLORS.gold)).toBeGreaterThan(0.2);
    expect(washOf(ap, COLORS.gold)).toBeLessThan(0.5);
  });
});

const SHORT = { lasts: 3, again: 18 };
const boss = (own) => ({
  def: { boss: true, flash: SHORT },
  flashTime: 0,
  armorFlash: 0,
  ...own,
});

describe('the flash of a blow', () => {
  it('lights a boss with a `flash` of his own under quick blows for three ticks and leaves him be for fifteen', () => {
    const krut = boss({ flashTime: 4 });
    const lit = Array.from({ length: 60 }, (_, tick) => hitTint(krut, 100 + tick) !== null);

    expect(lit.filter(Boolean)).toHaveLength(12);
    expect(lit.slice(0, 4)).toEqual([true, true, true, false]);
    expect(lit.slice(3, 18).some(Boolean)).toBe(false);
    expect(lit[18]).toBe(true);
  });

  it('is the same for the gold of a blow his armour takes', () => {
    const krut = boss({ armorFlash: 4 });

    expect(hitTint(krut, 7)).toBe(COLORS.gold);
    expect(hitTint(krut, 12)).toBeNull();
  });

  it('comes at once again in a new run, whose ticks start over', () => {
    const krut = boss({ flashTime: 4 });

    expect(hitTint(krut, 900)).toBe(COLORS.white);
    expect(hitTint(krut, 3)).toBe(COLORS.white);
  });

  it('lights a raider at every blow, and any other boss, and ice shows between them', () => {
    const raider = { def: {}, flashTime: 4, armorFlash: 0 };
    const lit = Array.from({ length: 30 }, (_, tick) => hitTint(raider, tick));

    expect(lit.every((color) => color === COLORS.white)).toBe(true);
    expect(hitTint(boss({ def: { boss: true }, flashTime: 4 }), 10)).toBe(COLORS.white);
    expect(hitTint({ ...raider, flashTime: 0, frozen: true }, 0)).toBe(FX_COLORS.iceBody);
  });
});
