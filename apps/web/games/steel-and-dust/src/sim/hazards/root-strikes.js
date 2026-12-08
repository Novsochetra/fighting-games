import { GUARDIAN_MOVES } from '../../data/enemies/moves/guardian-moves.js';
import { plantRoot } from './fig-roots.js';

// the spot cracks and glows this long before the root bursts, as under the Bayon Guardian's hero
const MARK = GUARDIAN_MOVES.figRoots.roots.underHero;

function isLockWaveFighting(game, strike) {
  const { stage } = game;
  if (stage.zoneIndex !== strike.zone || !game.arena || stage.waveIndex !== strike.lastWave) {
    return false;
  }

  return game.fighters.some((fighter) => fighter.side === 'enemy' && fighter.state !== 'ko');
}

// a root of the tree bursts up through the road at its spot every so often (`rootStrikes`), only
// while a zone's last wave fights there: the first sign the tree knows the heroes are here
export function updateRootStrikes(game) {
  for (const strike of game.rootStrikes ?? []) {
    if (!isLockWaveFighting(game, strike)) {
      strike.time = 0;
      continue;
    }

    strike.time++;

    if (strike.time >= strike.first && (strike.time - strike.first) % strike.every === 0) {
      const root = { x: strike.x, delay: MARK, marked: true, direction: 1, side: 'enemy' };
      plantRoot(game, { ...root, glow: strike.glow ?? null });
    }
  }
}

export function createRootStrikes(strikes = []) {
  return strikes.map((strike) => ({ ...strike, time: 0 }));
}
