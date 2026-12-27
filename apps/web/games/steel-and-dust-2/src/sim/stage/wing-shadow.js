import { WING_SHADOW } from '../../data/wing-shadow.js';
import { leadHero } from '../coop/heroes.js';
import { isConvoy } from '../hazards/boat-motion.js';
import { currentZone } from './mission.js';

const isUnder = ({ at, to = Infinity }, { x }) => x >= at && x <= to;

// a zone's `wingShadow` ({ at, to }): once, a moment after the lead hero has come to `at`, a shadow with its
// wings wide goes over him, and the bell of the boat he stands on falls still. It is drawn to lie on that zone's
// water, so whoever starts past the end of it (`to`) sees none
export function updateWingShadow(game) {
  const omen = currentZone(game)?.wingShadow;
  if (!omen || game.wingShadow || !isUnder(omen, leadHero(game))) {
    return;
  }

  const { wait, ticks, hush } = WING_SHADOW;
  const from = game.tickCount + wait;
  game.wingShadow = { from };

  for (const boat of game.boats.filter(isConvoy)) {
    boat.hush = { from: game.tickCount, to: from + ticks + hush };
  }
}

// how far it is on its way over the screen, 0 to 1, or null
export function wingShadowShare({ wingShadow, tickCount }) {
  const age = wingShadow ? tickCount - wingShadow.from : -1;

  return age >= 0 && age <= WING_SHADOW.ticks ? age / WING_SHADOW.ticks : null;
}
