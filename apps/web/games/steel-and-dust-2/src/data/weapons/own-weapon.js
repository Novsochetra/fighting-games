import { WEAPONS } from './index.js';

// what the menus and the HUD show of the weapon in hand: one of the four, or a hero's own by its own
// name where it is not one of them (`ownWeapon`, data/heroes.js)
export const shownWeapon = (hero, weaponId) => ({ ...WEAPONS[weaponId], ...hero.ownWeapon });
