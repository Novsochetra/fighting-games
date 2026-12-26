import { COLORS } from '../../art/colors.js';
import { missionOf } from '../stage/mission.js';

const ARRIVING = new Set(['far', 'near', 'coming', 'rearing']);

// the road's name waits while Balaha comes, so his coming is not read through it, and then stands in
// the colour of his marigolds
export function holdTitle(game, gallop) {
  const coming = ARRIVING.has(gallop.horse.mode);
  if (coming && game.banner && game.banner.text === missionOf(game).zones[gallop.index].label) {
    gallop.title = game.banner;
    game.banner = null;
  } else if (!coming && gallop.title) {
    game.banner = { ...gallop.title, color: COLORS.amber };
    gallop.title = null;
  }
}
