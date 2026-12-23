import { LURE_FRIGHT, LURE_REACH } from '../../data/lure.js';
import { stopOf } from './lure-path.js';

const EYES = 24;
const SHINES = 0.4;

// a boss, a heavy in his armour and one behind a shield stand their ground
export const isOrdinary = ({ boss, armor, shield }) => !boss && !armor && !shield;

export const seesHer = (raider, lure) =>
  lure.glow > SHINES && Math.hypot(lure.x - raider.x, lure.y - raider.y + EYES) <= LURE_REACH.sight;

// at a stop where she waits to be seen the first who do see her always run
export const isThereToFrighten = (lure) =>
  lure.state === 'waiting' && stopOf(lure)?.until === 'fright' && lure.ran < LURE_FRIGHT.raiders;

const standsBeforeHer = ({ stage }, lure) => {
  const nextWave = stage.waveIndex + 1;

  return (raider) =>
    raider.posted?.zone === lure.zone &&
    raider.posted.wave <= nextWave &&
    isOrdinary(raider.def) &&
    seesHer(raider, lure);
};

// those who stand there for the fight to come do not wait for it: they see her as the hero comes up
export function frightenFromPosts(game, lure) {
  if (lure.met === 0 || !isThereToFrighten(lure)) {
    return;
  }

  const seers = game.fighters.filter(standsBeforeHer(game, lure));
  for (const raider of seers.slice(0, LURE_FRIGHT.raiders - lure.ran)) {
    raider.posted = null;
  }
}
