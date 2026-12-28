import { heroById } from '../heroes.js';
import { WEAPONS } from '../weapons/index.js';
import { ANGKOR_STYLE } from './angkor.js';
import { ANTLER_STYLE } from './antler.js';
import { applyStyle } from './apply-style.js';
import { BLUE_STYLE } from './blue.js';
import { BOKATOR_STYLE } from './bokator.js';
import { BREAKSPIN_STYLE } from './breakspin.js';
import { EMBER_STYLE } from './ember.js';
import { FIREFLY_STYLE } from './firefly.js';
import { MOSS_STYLE } from './moss.js';
import { REDSTORM_STYLE } from './redstorm.js';
import { THUNDERMASTER_STYLE } from './thundermaster.js';
import { BLUETIGER_STYLE } from './bluetiger.js';
import { NIGHTVIPER_STYLE } from './nightviper.js';
import { BLOSSOMRONIN_STYLE } from './blossomronin.js';

export const STYLES = {
  moss: MOSS_STYLE,
  firefly: FIREFLY_STYLE,
  antler: ANTLER_STYLE,
  blue: BLUE_STYLE,
  ember: EMBER_STYLE,
  bokator: BOKATOR_STYLE,
  angkor: ANGKOR_STYLE,
  breakspin: BREAKSPIN_STYLE,
  redstorm: REDSTORM_STYLE,
  thundermaster: THUNDERMASTER_STYLE,
  bluetiger: BLUETIGER_STYLE,
  nightviper: NIGHTVIPER_STYLE,
  blossomronin: BLOSSOMRONIN_STYLE,
};

// every Shade's take on every weapon, built once: STYLED_MOVES[heroId][weaponId][moveId]
const STYLED_MOVES = Object.fromEntries(
  Object.entries(STYLES).map(([heroId, style]) => [
    heroId,
    Object.fromEntries(
      Object.entries(WEAPONS).map(([weaponId, weapon]) => [
        weaponId,
        applyStyle(weapon.moves, style, weaponId),
      ]),
    ),
  ]),
);

export function styleOf(heroId) {
  return STYLES[heroById(heroId).id];
}

export function heroMoves(heroId, weaponId) {
  return STYLED_MOVES[heroById(heroId).id][weaponId];
}

export const ownMoves = (heroId) => heroMoves(heroId, heroById(heroId).weapon);
