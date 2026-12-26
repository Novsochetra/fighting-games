import { ENEMY_MOVES } from '../../data/enemies/enemy-moves.js';
import { heroById } from '../../data/heroes.js';
import { heroMoves } from '../../data/styles/index.js';
import { WEAPONS } from '../../data/weapons/index.js';
import { heroIdOf } from '../coop/heroes.js';

export function isPlayer(fighter) {
  return fighter.side === 'player';
}

// the hero fights with the chosen Shade's take on the weapon in hand
export function movesetOf(game, fighter) {
  return isPlayer(fighter) ? heroMoves(heroIdOf(game, fighter), fighter.weapon.id) : ENEMY_MOVES;
}

export function guardOf(fighter) {
  return isPlayer(fighter) ? WEAPONS[fighter.weapon.id].guardPose : fighter.def.guardPose || {};
}

export function setWeapon(game, fighter, id) {
  fighter.weapon = { id, durability: WEAPONS[id].durability };
  if (fighter === game.player) {
    game.durabilityWarned = false;
  }
}

export function takesWeapons(game, fighter) {
  return !heroById(heroIdOf(game, fighter)).keepsWeapon;
}

// the picked hero's own weapon never breaks, so a Shade never loses its sword: only a weapon
// picked up does
export function takeOwnWeapon(game, player) {
  player.weapon = { id: heroById(heroIdOf(game, player)).weapon, durability: Infinity };
  if (player === game.player) {
    game.durabilityWarned = false;
  }
}

export function holdsOwnWeapon(player) {
  return player.weapon.durability === Infinity;
}
