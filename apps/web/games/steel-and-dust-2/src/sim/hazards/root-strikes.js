import { GUARDIAN_MOVES } from '../../data/enemies/moves/guardian-moves.js';
import { bossTurned } from '../brains/enemy/boss-kit.js';
import { plantRoot } from './fig-roots.js';

// the spot cracks and glows this long before the root bursts, as under the Bayon Guardian's hero
const MARK = GUARDIAN_MOVES.figRoots.roots.underHero;

// a zone's last wave fights once the camera has locked on it; one named earlier fights as it comes
function waveHasCome({ stage, arena }, { wave, lastWave }) {
  return wave === undefined
    ? Boolean(arena) && stage.waveIndex === lastWave
    : stage.waveIndex === wave;
}

function isWaveFighting(game, strike) {
  if (game.stage.zoneIndex !== strike.zone || !waveHasCome(game, strike)) {
    return false;
  }

  if (strike.turned && !bossTurned(game.boss)) {
    return false;
  }

  return game.fighters.some(
    (fighter) => fighter.side === 'enemy' && fighter.state !== 'ko' && !fighter.posted,
  );
}

// a root of the tree bursts up through the road at its spot every so often (`rootStrikes`), only
// while its zone's last wave, or the wave it names, fights there: the first sign the tree knows the
// heroes are here
export function updateRootStrikes(game) {
  for (const strike of game.rootStrikes ?? []) {
    if (!isWaveFighting(game, strike)) {
      strike.time = 0;
      continue;
    }

    strike.time++;

    if (strike.time >= strike.first && (strike.time - strike.first) % strike.every === 0) {
      const root = { x: strike.x, delay: MARK, marked: true, direction: 1, side: 'enemy' };
      plantRoot(game, { ...root, glow: strike.glow ?? null, sprite: strike.sprite });
    }
  }
}

export function createRootStrikes(strikes = []) {
  return strikes.map((strike) => ({ ...strike, time: 0 }));
}
