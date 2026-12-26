import { WEAPONS } from './index.js';

// the weapon in hand as the menus and the HUD show it and as its blows sound: one of the four, or a
// hero's own by its own name where it is not one of them (`ownWeapon`, data/heroes.js)
export const shownWeapon = (hero, weaponId) => ({ ...WEAPONS[weaponId], ...hero.ownWeapon });
