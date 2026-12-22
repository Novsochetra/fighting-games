import { isStone } from '../../sim/bosses/stone.js';

// the knocked-out go behind the living, and a lion turned to stone behind the one that fights, whose
// blows it would hide
const DEPTHS = { fallenRaider: 0, fallenHero: 1, statue: 2, raider: 3, hero: 4 };

function depthOf(fighter) {
  const isHero = fighter.side === 'player';
  if (fighter.state === 'ko') {
    return isHero ? DEPTHS.fallenHero : DEPTHS.fallenRaider;
  }

  if (isStone(fighter)) {
    return DEPTHS.statue;
  }

  return isHero ? DEPTHS.hero : DEPTHS.raider;
}

export function drawOrder(fighters) {
  return fighters.slice().sort((first, second) => depthOf(first) - depthOf(second));
}
