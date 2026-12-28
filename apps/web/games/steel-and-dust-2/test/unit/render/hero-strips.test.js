import { describe, expect, it } from 'vitest';
import {
  frameCount,
  frameWidthOf,
  HERO_SPRITES,
  stripRows,
  stripsOf,
} from '../../../src/data/hero-sprites.js';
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
    expect(strips).toEqual(expect.arrayContaining(['idle', 'cleave', 'plunge']));
  });

  it("draws Bokator's bare-hand strikes in one row each, and the strips he holds a weapon in in four", () => {
    const bokator = heroById('bokator');
    expect(bokator.ownStrips).toHaveLength(17);
    bokator.ownStrips.forEach((name) => expect(stripRows(name, bokator), name).toBe(1));
    expect(stripRows('cleave', bokator)).toBe(4);
  });

  it('loads the strips only Break Spin has for him alone, each as long as its frames say', () => {
    const own = ['side_kick', 'handstand_kick', 'drop_kick'];
    expect(stripsOf(heroById('breakspin'))).toEqual(expect.arrayContaining(own));
    expect(stripsOf(heroById('moss'))).not.toEqual(expect.arrayContaining(own));
    expect(own.map(frameCount)).toEqual([5, 11, 6]);
  });

  it("loads Red Storm's own strips in frames wide enough for his chain, his feet in the middle", () => {
    const own = ['hook_pull', 'hook_kick', 'red_whirl', 'storm_rise', 'diving_hook', 'storm_shade'];
    expect(stripsOf(heroById('redstorm'))).toEqual(expect.arrayContaining(own));
    expect(own.map(frameCount)).toEqual([15, 3, 12, 17, 8, 5]);
    expect(frameWidthOf(heroById('redstorm'))).toBe(352);
    expect(frameWidthOf(heroById('moss'))).toBe(HERO_SPRITES.frameWidth);
  });

  it("loads Thunder Master's own strips in frames wide enough for his spear of lightning", () => {
    const master = heroById('thundermaster');
    expect(stripsOf(master)).toEqual(expect.arrayContaining(master.ownStrips));
    expect(master.ownStrips.map(frameCount)).toEqual([8, 10, 10, 9, 8, 3, 3, 12, 12]);
    expect(frameWidthOf(master)).toBe(304);
  });

  it("loads Blue Tiger's own strips in frames wide enough for his chain at full length", () => {
    const tiger = heroById('bluetiger');
    expect(stripsOf(tiger)).toEqual(expect.arrayContaining(tiger.ownStrips));
    expect(tiger.ownStrips.map(frameCount)).toEqual([
      11, 11, 10, 9, 8, 8, 7, 7, 5, 4, 7, 6, 6, 6, 8, 3,
    ]);
    expect(frameWidthOf(tiger)).toBe(256);
  });

  it("loads Night Viper's own strips in frames wide enough for her longest lunge", () => {
    const viper = heroById('nightviper');
    expect(stripsOf(viper)).toEqual(expect.arrayContaining(viper.ownStrips));
    expect(viper.ownStrips.map(frameCount)).toEqual([10, 10, 11, 9, 7, 6, 5, 11, 10]);
    expect(frameWidthOf(viper)).toBe(288);
  });

  it("loads Blossom Ronin's own strips in frames wide enough for his very long sword", () => {
    const ronin = heroById('blossomronin');
    expect(stripsOf(ronin)).toEqual(expect.arrayContaining(ronin.ownStrips));
    expect(ronin.ownStrips.map(frameCount)).toEqual([11, 12, 11, 8, 7, 8, 6, 6, 7, 8]);
    expect(frameWidthOf(ronin)).toBe(272);
  });

  it('has a row for every weapon, but one for a hero who keeps his own and for an ultimate', () => {
    expect(stripRows('idle', heroById('moss'))).toBe(WEAPON_IDS.length);
    expect(stripRows('ult', heroById('moss'))).toBe(1);
    expect(stripRows('idle', heroById('breakspin'))).toBe(1);
    expect(stripRows('idle', heroById('redstorm'))).toBe(1);
    expect(stripRows('idle', heroById('thundermaster'))).toBe(1);
    expect(stripRows('idle', heroById('bluetiger'))).toBe(1);
    expect(stripRows('idle', heroById('nightviper'))).toBe(1);
    expect(stripRows('idle', heroById('blossomronin'))).toBe(1);
  });
});
