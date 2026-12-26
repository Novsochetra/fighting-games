// a run for two keeps its second hero, the partner, beside the player; every helper here gives
// the player alone when there is no partner, so a run for one plays exactly as it always has

export function heroesOf(game) {
  return game.partner ? [game.player, game.partner] : [game.player];
}

// a hero's own blow, not a wave, thorn or shot that strikes through a stand-in on their side
export const isHero = (game, fighter) =>
  Boolean(fighter) && (fighter === game.player || fighter === game.partner);

export const inputOf = (game, hero) => hero.input ?? game.input;

export const heroIdOf = (game, hero) => hero?.heroId ?? game.settings.hero;

// the hero whose ultimate runs, if one does: the world stands still for them alone
export function ultCaster(game) {
  return heroesOf(game).find((hero) => hero.state === 'ult') ?? null;
}

// a hero who fell for good lies where they fell, and one away between roads is off the road
export const inFight = (hero) => !hero.away && !hero.out && hero.state !== 'ko';

export function allHeroesDown(game) {
  return !heroesOf(game).some(inFight);
}

// raiders, bosses and what they throw go for the nearest hero still fighting
export function heroNear(game, x) {
  const { player, partner } = game;
  if (!partner || !inFight(partner)) {
    return player;
  }

  if (!inFight(player)) {
    return partner;
  }

  return Math.abs(partner.x - x) < Math.abs(player.x - x) ? partner : player;
}

// one left lying where he fell for good (falls.js) is no part of the road ahead
export const isOnTheWay = (hero) => Boolean(hero) && !hero.away && !hero.leftBehind;

// the hero furthest down the road opens its zones and calls its waves
export function leadHero(game) {
  const { player, partner } = game;
  if (!isOnTheWay(partner) || (isOnTheWay(player) && partner.x <= player.x)) {
    return player;
  }

  return partner;
}
