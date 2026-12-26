import { describe, expect, it } from 'vitest';
import { frameCount, HERO_SPRITES, stripRows, stripsOf } from '../../../src/data/hero-sprites.js';
import { HEROES, heroById } from '../../../src/data/heroes.js';
import { WEAPON_IDS } from '../../../src/data/weapons/index.js';

describe("the strips a hero's sheet loads", () => {
  it('loads every strip, the ultimate too, for a hero with an ultimate strip', () => {
    for (const hero of HEROES.filter(({ ultStrip }) => ultStrip)) {
      const own = hero.ownStrips ?? [];
      expect(stripsOf(hero), hero.id).toEqual([...Object.keys(HERO_SPRITES.frames), ...own]);
    }
  });

  it('loads no ultimate strip for Bokator, who fights his bare-handed from his other strips', () => {
    const strips = stripsOf(heroById('bokator'));
    expect(strips).not.toContain('ult');
    expect(strips).toHaveLength(Object.keys(HERO_SPRITES.frames).length - 1);
  });

  it('loads the strips only Break Spin has for him alone, each as long as its frames say', () => {
    const own = ['side_kick', 'handstand_kick', 'drop_kick'];
    expect(stripsOf(heroById('breakspin'))).toEqual(expect.arrayContaining(own));
    expect(stripsOf(heroById('moss'))).not.toEqual(expect.arrayContaining(own));
    expect(own.map(frameCount)).toEqual([5, 11, 6]);
  });

  it('has a row for every weapon, but one for a bare-handed hero and for an ultimate', () => {
    expect(stripRows('idle', heroById('moss'))).toBe(WEAPON_IDS.length);
    expect(stripRows('ult', heroById('moss'))).toBe(1);
    expect(stripRows('idle', heroById('breakspin'))).toBe(1);
  });
});
