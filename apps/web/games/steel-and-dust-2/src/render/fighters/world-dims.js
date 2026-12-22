import { HERO_THEMES } from '../../art/hero-themes.js';
import { heroById } from '../../data/heroes.js';
import { heroIdOf, ultCaster } from '../../sim/coop/heroes.js';
import { bossDim, isBossUltimate } from './boss-ultimate.js';

export function castingHero(game) {
  const caster = ultCaster(game) ?? game.player;

  return game.ultFreeze > 0 || caster.state === 'ult' ? caster : null;
}

// the world dims around the hero during the ultimate, in the Shade's own night color
export function heroDim(game, caster) {
  const { dim } = HERO_THEMES[heroById(heroIdOf(game, caster)).id].ult;

  return { color: dim, alpha: game.ultFreeze > 0 ? 0.6 : 0.4 };
}

export function worldDims(game) {
  const bosses = game.fighters.filter(isBossUltimate).map(bossDim);
  const caster = castingHero(game);

  return caster ? [...bosses, heroDim(game, caster)] : bosses;
}
