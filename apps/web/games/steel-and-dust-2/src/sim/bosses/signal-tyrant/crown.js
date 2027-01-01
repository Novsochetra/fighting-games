import { CROWN } from '../../../data/enemies/signal-tyrant-beats.js';
import { shareOver } from '../../../lib/math.js';
import { heroesOf, inFight } from '../../coop/heroes.js';
import { fillDig } from '../../hazards/signal-tyrant-flood.js';
import { isInDig } from './place.js';

const EASES = 0.08;
// it forgets one who is out of the dig faster than it minds one who is in it
const FORGETS = 3;
const QUIET = new Set(['tyrantRise', 'tyrantFullSignal']);

const isSomeoneIn = (game, { places }) =>
  heroesOf(game).some((hero) => inFight(hero) && isInDig(places, hero));

export function mindTheDig(game, boss) {
  const { duel } = boss;
  if (QUIET.has(boss.move?.id)) {
    duel.digTime = 0;
    return;
  }

  const isIn = isSomeoneIn(game, duel);
  duel.digTime = isIn || duel.digTime >= CROWN.hums ? duel.digTime + 1 : duel.digTime - FORGETS;
  duel.digTime = Math.max(0, duel.digTime);
  if (duel.digTime === CROWN.hums) {
    game.io.sfx('tyrantCrown', false, { x: duel.places.crown.x });
  }

  if (duel.digTime === CROWN.climbs) {
    const { floods, climbs, burns } = CROWN;
    fillDig(game, { dig: duel.places.dig, warn: floods - climbs, burns });
  }

  if (duel.digTime >= CROWN.floods + CROWN.burns) {
    duel.digTime = 0;
  }
}

// how brightly the crown and the masts burn, over their own quiet light: eased, as a lamp takes a moment
export function lightShip({ duel }) {
  const hums = shareOver([CROWN.hums - 30, CROWN.floods], duel.digTime);
  const isAwake = duel.fan > 0 || duel.threads !== null;
  const goal = Math.max(hums, duel.roar, isAwake ? 0.5 : 0);
  duel.crown += (goal - duel.crown) * EASES;
  duel.masts += (Math.max(duel.roar, duel.fan) - duel.masts) * EASES;
}
