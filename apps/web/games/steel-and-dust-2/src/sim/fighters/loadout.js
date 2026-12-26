import { ENEMY_MOVES } from '../../data/enemies/enemy-moves.js';
import { heroById } from '../../data/heroes.js';
import { heroMoves } from '../../data/styles/index.js';
import { WEAPONS } from '../../data/weapons/index.js';
import { shownWeapon } from '../../data/weapons/own-weapon.js';
import { heroIdOf, isHero } from '../coop/heroes.js';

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

// what a wave or a shot strikes with is one of the four, whoever sent it
export function weaponOf(game, fighter) {
  const { id } = fighter.weapon;

  return isHero(game, fighter) ? shownWeapon(heroById(heroIdOf(game, fighter)), id) : WEAPONS[id];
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
