import { roadReached } from '../hazards/crossing.js';
import { isPosted } from '../hazards/posts.js';

// in a wide zone the next wave comes once the hero walks up to it and at most one raider is
// left; on a single screen, and before and after one who is met `alone`, the field has to be clear. One
// that comes `atLatest` somewhere is there by then though more of them are left, `left` of them at most
export function isNextWaveDue(game, standing, zone) {
  const { waveIndex } = game.stage;
  const wave = zone.waves[waveIndex + 1];
  const isMetAlone = wave?.alone || zone.waves[waveIndex]?.alone;
  const mostLeft = zone.screens > 1 && !isMetAlone ? 1 : 0;
  const fighting = standing - game.fighters.filter(isPosted).length;
  const isBy = (at, left) => roadReached(game) >= at && fighting <= left;

  return (
    wave &&
    (isBy(wave.at, mostLeft) || (wave.atLatest && isBy(wave.atLatest.at, wave.atLatest.left)))
  );
}
