import { HERO_THEMES } from '../../art/hero-themes.js';
import { heroById } from '../../data/heroes.js';
import { ultimateOf } from '../../data/ultimates/index.js';
import { heroIdOf, ultCaster } from '../../sim/coop/heroes.js';
import { inBlack } from '../../sim/ultimates/crew-timing.js';
import { bossDim, isBossUltimate } from './boss-ultimate.js';

export function castingHero(game) {
  const caster = ultCaster(game) ?? game.player;

  return game.ultFreeze > 0 || caster.state === 'ult' ? caster : null;
}

// an ultimate with a `night` of its own lays it behind every fighter, so the raiders stay bright
export function nightOf(game, caster) {
  return ultimateOf(heroIdOf(game, caster)).night ?? null;
}

function dimAlpha(game, caster) {
  const night = nightOf(game, caster) ?? { intro: 0.6, fight: 0.4 };
  const black = nightOf(game, caster) && inBlack(caster.stateTime);

  return game.ultFreeze > 0 || black ? night.intro : night.fight;
}

// the world dims around the hero during the ultimate, in the Shade's own night color
export function heroDim(game, caster) {
  const { dim } = HERO_THEMES[heroById(heroIdOf(game, caster)).id].ult;

  return { color: dim, alpha: dimAlpha(game, caster) };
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
