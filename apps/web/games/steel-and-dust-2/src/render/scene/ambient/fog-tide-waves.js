import { TIDE } from './fog-tide-shape.js';

// kept per game between frames, so the tide eases in and out
const reached = new WeakMap();

export const standing = (fighter) =>
  fighter.side === 'enemy' && fighter.state !== 'ko' && !fighter.removed;

export function tideWave(effect, game) {
  const { stage } = game;
  if (stage?.zoneIndex !== effect.zone || !game.fighters?.some(standing)) {
    return 0;
  }

  const listed = effect.waves.find(([wave]) => wave === stage.waveIndex);

  return listed ? listed[1] : 0;
}

export function tideOnWaves(effect, { game, tick }) {
  const target = tideWave(effect, game);
  const last = reached.get(game) ?? { share: 0, cover: target, tick };
  const elapsed = Math.max(0, Math.min(tick - last.tick, 60));
  const step = elapsed / (target > 0 ? TIDE.roll : TIDE.back);
  const share = target > 0 ? Math.min(1, last.share + step) : Math.max(0, last.share - step);
  const cover = target > 0 ? target : last.cover;

  reached.set(game, { share, cover, tick });

  return { share, cover };
}
