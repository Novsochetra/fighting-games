import { comboRank } from '../../sim/combat/combo.js';
import { heroesOf } from '../../sim/coop/heroes.js';
import { standingEnemies } from '../../sim/stage/zones.js';

const TOP = 10;

export const createWatch = () => ({ combo: 0, down: 0, standing: 0 });

const look = (game) => ({
  combo: game.combo.count,
  down: game.fighters.filter(({ side, state }) => side === 'enemy' && state === 'ko').length,
  standing: standingEnemies(game) + game.stage.spawnQueue.length,
});

export function eventsOf(game, watch) {
  const seen = look(game);
  const before = { ...watch };
  Object.assign(watch, seen);
  const isCleared = before.standing && !seen.standing && !game.lootTime;

  return [
    ...(seen.combo > before.combo ? [{ kind: 'hit', count: seen.combo }] : []),
    ...(seen.down > before.down ? [{ kind: 'down', count: seen.combo }] : []),
    ...(isCleared ? [{ kind: 'cleared' }] : []),
  ];
}

// a combo climbs the ladder a step a hit, and at the top it rocks between its last notes
const clipOf = (count) => `hit${count <= TOP ? count - 1 : TOP - 1 - (count % 3)}`;

const isNewRank = (count) => comboRank(count) !== comboRank(count - 1);

const CLIPS = {
  hit: ({ count }) => [
    { clip: clipOf(count), level: 0.6 + Math.min(count, 20) * 0.02 },
    ...(isNewRank(count) ? [{ clip: 'rank', level: 1 }] : []),
  ],

  down: () => [{ clip: 'down', level: 0.9 }],
  cleared: () => [{ clip: 'cleared', level: 1 }],
};

export const clipsFor = (events) => events.flatMap((event) => CLIPS[event.kind](event));

const HEAVY_STOP = 9;

export const isStruck = (game) => heroesOf(game).some(({ hitstop }) => hitstop >= HEAVY_STOP);
