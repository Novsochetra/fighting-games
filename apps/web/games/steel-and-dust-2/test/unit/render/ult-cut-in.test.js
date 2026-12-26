import { describe, expect, it } from 'vitest';
import { HEROES } from '../../../src/data/heroes.js';
import { WEAPONS } from '../../../src/data/weapons/index.js';
import { portraitRow } from '../../../src/render/overlays/ult-cut-in.js';

const BARE_HANDED = ['bokator', 'breakspin'];

describe("the ultimate cut-in's portrait", () => {
  it('shows Bokator and Break Spin bare-handed, as they fight their ultimates', () => {
    for (const id of BARE_HANDED) {
      expect(portraitRow(id), id).toBe(WEAPONS.fists.spriteRow);
    }
  });

  it('shows every other hero with the sword', () => {
    for (const hero of HEROES.filter(({ id }) => !BARE_HANDED.includes(id))) {
      expect(portraitRow(hero.id), hero.id).toBe(WEAPONS.sword.spriteRow);
    }
  });
});
