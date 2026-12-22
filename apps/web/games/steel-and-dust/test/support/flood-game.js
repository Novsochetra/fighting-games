import { createLootGame } from './loot-game.js';
import { buildTerrain, useTerrain } from './terrain-game.js';

export const rowAt = (rise) => 184 - rise;

// a low dike at 0, a breach at -16, a road dike at +16 with a watch platform over it, under one
// water standing at `rise`, which has nowhere further to go
const DIKES = {
  ground: [
    [0, 0],
    [300, 0],
    [300, -16],
    [364, -16],
    [364, 16],
    [1100, 16],
  ],
  platforms: [{ at: 420, width: 48, top: 48, kind: 'planks' }],
};

export function standingFlood(rise, more = {}) {
  const level = rowAt(rise);

  return {
    zone: 0,
    boss: false,
    lake: false,
    from: -Infinity,
    to: Infinity,
    joined: { before: false, after: false },
    levels: [level, level],
    floors: [-Infinity],
    limits: [-Infinity, -Infinity],
    places: [110],
    leave: 1152,
    past: [],
    turned: null,
    floats: [],
    rushes: [],
    look: 'canal',
    level,
    target: level,
    fought: 0,
    surge: null,
    stirs: [],
    ...more,
  };
}

export const floodedTerrain = (rise, { spec = DIKES, flood = {} } = {}) => ({
  ...buildTerrain(spec),
  floods: [standingFlood(rise, flood)],
});

export function createFloodGame(rise, options = {}) {
  const { game, sounds } = createLootGame();
  useTerrain(game, floodedTerrain(rise, options));
  game.arena = { left: 0, right: 1152 };
  game.camera.x = 100;
  Object.assign(game.stage, { zoneIndex: 0, waveIndex: 0 });

  return { game, sounds, flood: game.terrain.floods[0], hero: game.player };
}
