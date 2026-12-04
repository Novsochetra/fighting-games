import { GUARDIAN_MOVES } from '../../data/enemies/moves/guardian-moves.js';
import { groundAt } from '../stage/terrain.js';

const ROOT_DAMAGE = 12;
// the spot cracks and glows this long before the root bursts, as under the Bayon Guardian's hero
const MARK = GUARDIAN_MOVES.figRoots.roots.underHero;

const isLockWaveUp = (game, zoneIndex) => {
  const { stage } = game;
  const raiders = game.fighters.some(
    (fighter) => fighter.side === 'enemy' && fighter.state !== 'ko',
  );

  return stage.zoneIndex === zoneIndex && Boolean(game.arena) && stage.waveIndex >= 0 && raiders;
};

// a root of the tree bursts up through the road at its spot every so often (`rootStrikes`), only
// while a zone's last wave fights there: the first sign the tree knows the heroes are here
export function updateRootStrikes(game) {
  for (const strike of game.rootStrikes ?? []) {
    const lockWave = game.stage.waveIndex === strike.lastWave;
    if (!isLockWaveUp(game, strike.zone) || !lockWave) {
      strike.time = 0;
      continue;
    }

    strike.time++;
    if (strike.time >= strike.first && (strike.time - strike.first) % strike.every === 0) {
      game.projectiles.push({
        kind: 'figRoot',
        x: strike.x,
        y: groundAt(game.terrain, strike.x),
        direction: 1,
        speed: 0,
        side: 'enemy',
        time: -MARK,
        marked: true,
        glow: strike.glow ?? null,
        damage: ROOT_DAMAGE,
        hitTargets: new Set(),
      });
    }
  }
}

export function createRootStrikes(strikes = []) {
  return strikes.map((strike) => ({ ...strike, time: 0 }));
}
