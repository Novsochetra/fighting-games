import { HERO_THEMES } from '../../art/hero-themes.js';
import { heroById } from '../../data/heroes.js';
import { ultimateOf } from '../../data/ultimates/index.js';
import { heroIdOf, ultCaster } from '../../sim/coop/heroes.js';
import { isBlackedOut } from '../../sim/ultimates/black-out.js';
import { bossDim, isBossUltimate } from './boss-ultimate.js';

export function castingHero(game) {
  const caster = ultCaster(game) ?? game.player;

  return game.ultFreeze > 0 || caster.state === 'ult' ? caster : null;
}

// an ultimate with a `night` of its own lays it behind every fighter, so the raiders stay bright
export function nightOf(game, caster) {
  return ultimateOf(heroIdOf(game, caster)).night ?? null;
}

const themeOfCaster = (game, caster) => HERO_THEMES[heroById(heroIdOf(game, caster)).id].ult;

const inBlack = (game, caster) => isBlackedOut(heroIdOf(game, caster), caster.stateTime);

function dimAlpha(game, caster) {
  const night = nightOf(game, caster) ?? { intro: 0.6, fight: 0.4 };

  return game.ultFreeze > 0 || inBlack(game, caster) ? night.intro : night.fight;
}

// the world dims around the hero during the ultimate, in the Shade's own night color, or in the
// `blackout` it names for the moment that hides all else
export function heroDim(game, caster) {
  const { dim, blackout = dim } = themeOfCaster(game, caster);

  return { color: inBlack(game, caster) ? blackout : dim, alpha: dimAlpha(game, caster) };
}

// a `blackout` in a color of its own names the `ink` its raiders stand in, as on black they stay bright
export function raiderInk(game) {
  const caster = castingHero(game);

  return caster && inBlack(game, caster) ? (themeOfCaster(game, caster).ink ?? null) : null;
}

// the black an ultimate's own night falls into leaves only the fighters to see
export function isPitchDark(game) {
  const caster = castingHero(game);

  return Boolean(caster) && heroDim(game, caster).alpha === 1;
}

export function worldDims(game) {
  const bosses = game.fighters.filter(isBossUltimate).map(bossDim);
  const caster = castingHero(game);

  return caster ? [...bosses, heroDim(game, caster)] : bosses;
}
