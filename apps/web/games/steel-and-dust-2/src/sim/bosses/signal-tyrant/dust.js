import { SIGNAL_TYRANT_COLORS } from '../../../art/tyrant-colors.js';
import { chips as chipsIn, pound as poundIn } from '../duel-dust.js';

const { glow, light, stone } = SIGNAL_TYRANT_COLORS;

export const chips = (game, at) => chipsIn(game, { colors: stone, ...at });
export const pound = (game, at, how) => poundIn(game, at, { colors: stone, ...how });
export const lightChips = (game, at) =>
  chipsIn(game, { spread: 6, up: 2, ...at, colors: [glow, light] });
