import { BOSS_ULT_COLORS } from '../../art/boss-colors.js';
import { layDim } from './lay-dim.js';

export function isBossUltimate(fighter) {
  const move = fighter.move;

  return (
    fighter.state === 'attack' &&
    Boolean(move?.bossUltimate) &&
    fighter.moveTime < move.startup + move.active
  );
}

// how far the world dims behind a boss loosing its ultimate, deepest while it gathers itself
export function ultimateDim(fighter) {
  if (!isBossUltimate(fighter)) {
    return 0;
  }

  return fighter.moveTime < fighter.move.startup ? 0.5 : 0.3;
}

export function bossDim(fighter) {
  return { color: BOSS_ULT_COLORS[fighter.kind].dim, alpha: ultimateDim(fighter) };
}

export function dimForBossUltimate(painter, fighter, cameraX) {
  layDim(painter, bossDim(fighter), cameraX);
}
