import { HERO_THEMES } from '../../art/hero-themes.js';
import { heroById } from '../../data/heroes.js';
import { WEAPONS } from '../../data/weapons/index.js';
import { heroIdOf } from '../coop/heroes.js';

// the sword glows in the chosen Shade's color; the other weapons keep their own unless the
// Shade's theme claims them too; each hero of a run for two glows in their own Shade's colors
export function themeOf(game, hero = game.player) {
  return HERO_THEMES[heroById(heroIdOf(game, hero)).id];
}

export function weaponGlowOf(theme, weaponId) {
  if (weaponId === 'sword') {
    return { trail: theme.blade, spark: theme.spark };
  }

  const weapon = WEAPONS[weaponId];

  return theme.weapons?.[weaponId] || { trail: weapon.trailColor, spark: weapon.sparkColor };
}

export function trailColorOf(game, hero) {
  return weaponGlowOf(themeOf(game, hero), hero.weapon.id).trail;
}

export function sparkColorOf(game, hero) {
  return weaponGlowOf(themeOf(game, hero), hero.weapon.id).spark;
}
