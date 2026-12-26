import { missionOf } from '../stage/mission.js';

export const SLAB = 'npPoolSlab28';

const NOTHING = { speed: 0, damage: 0 };

export const stoneShot = (boss, spec) => ({
  ...NOTHING,
  side: boss.side,
  time: 0,
  hitTargets: new Set(),
  ...spec,
});

// a road shares one set of decks between its runs: this one takes its own before one goes or comes
export function ownPlatforms(game) {
  if (game.terrain.platforms === missionOf(game).terrain.platforms) {
    game.terrain = { ...game.terrain, platforms: [...game.terrain.platforms] };
  }

  return game.terrain.platforms;
}
