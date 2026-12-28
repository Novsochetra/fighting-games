import { COLORS } from '../../art/colors.js';
import { showBanner } from '../fx/effects.js';

const LOOT_CALL = 'Grab the loot';

// one who yields has his own words, low on the screen, and the loot's come only with the loot; one still
// moving as the last blow lands (`isToldLater`) is told of once it lies still (sim/bosses/false-naga-freed.js,
// sim/bosses/hive-titan/end.js)
export function callItOver(game, { yields, fallText, name }) {
  if (yields?.isToldLater) {
    return;
  }

  const text = yields?.banner ?? fallText ?? `${name} down`;
  const rest = yields?.low ? { low: true } : { sub: LOOT_CALL };
  showBanner(game, { text, color: COLORS.gold, time: 120, ...rest });
}

export function callLoot(game) {
  if (game.lootTime) {
    showBanner(game, { text: LOOT_CALL, color: COLORS.sand, time: 90, low: true });
  }
}
