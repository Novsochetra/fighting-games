import { COLORS } from '../../art/colors.js';
import { difficultyOf } from '../../data/difficulty.js';
import { WEAPONS } from '../../data/weapons/index.js';
import { addUltMeter } from '../combat/ult-bar.js';
import { setWeapon, takesWeapons } from '../fighters/loadout.js';
import { addFloatText, addRing } from '../fx/effects.js';
import { buzz } from '../fx/haptics.js';
import { addSparks } from '../fx/particles.js';
import { floorBelow } from '../stage/terrain.js';
import { heroesOf } from '../coop/heroes.js';

// a pickup's middle floats this far above the floor it rests on
const REST_HEIGHT = 6;
const REACH_HEIGHT = 24;
// what a weapon is worth to a hero who takes up no other
const BURNT_WEAPON_ULT = 25;

function fall(pickup, terrain) {
  if (pickup.landed) {
    return;
  }

  const floor = floorBelow(terrain, pickup.x, pickup.y + REST_HEIGHT);
  pickup.vy += 0.25;
  pickup.y += pickup.vy;
  if (pickup.y >= floor - REST_HEIGHT) {
    pickup.y = floor - REST_HEIGHT;
    pickup.landed = true;
  }
}

// the hero has to stand on the same floor, not on a platform above it or the ground below
function canCollect(player, pickup) {
  return (
    pickup.landed &&
    player.state !== 'ko' &&
    Math.abs(player.x - pickup.x) < 12 &&
    Math.abs(player.y - (pickup.y + REST_HEIGHT)) < REACH_HEIGHT
  );
}

function eatRation(game, player, pickup) {
  const heal = difficultyOf(game.settings).heal;
  player.hp = Math.min(player.maxHp, player.hp + heal);
  addFloatText(game, { x: pickup.x, y: pickup.y - 14, text: `+${heal} HP`, color: COLORS.mint });
  game.io.sfx('heal');
  addRing(game, { x: player.x, y: player.y - 16, color: COLORS.mint });
}

function takeWeapon(game, player, pickup) {
  const weapon = WEAPONS[pickup.item];
  setWeapon(game, player, pickup.item);
  addFloatText(game, {
    x: pickup.x,
    y: pickup.y - 14,
    text: `${weapon.name}!`,
    color: weapon.trailColor,
  });
  game.io.sfx('pickup');
  addRing(game, { x: pickup.x, y: pickup.y, color: weapon.trailColor });
  game.weaponPopup = 50;
  buzz(game, 'weapon');
}

function burnWeapon(game, pickup) {
  addUltMeter(game, BURNT_WEAPON_ULT);

  const { x, y } = pickup;
  addFloatText(game, { x, y: y - 14, text: `+${BURNT_WEAPON_ULT} ULT`, color: COLORS.amber });
  addRing(game, { x, y, color: COLORS.amber });
  game.io.sfx('pickup');
}

function collect(game, pickup, hero) {
  pickup.taken = true;
  if (pickup.item === 'ration') {
    eatRation(game, hero, pickup);
  } else if (!takesWeapons(game, hero)) {
    burnWeapon(game, pickup);
  } else {
    takeWeapon(game, hero, pickup);
  }

  addSparks(game, { x: pickup.x, y: pickup.y, count: 10, color: COLORS.butter, speed: 2.2 });
}

export function updatePickups(game) {
  for (const pickup of game.pickups) {
    pickup.time++;
    fall(pickup, game.terrain);
    const hero = heroesOf(game).find((one) => !one.away && canCollect(one, pickup));
    if (hero) {
      collect(game, pickup, hero);
    }
  }

  game.pickups = game.pickups.filter((pickup) => !pickup.taken);
}
