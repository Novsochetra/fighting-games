import { MISSIONS } from '../../src/data/missions/index.js';
import { createWallPlaces } from '../../src/sim/wall/places.js';
import { createPlayingGame } from './test-game.js';

const FLOOR = 184;

// a flat road with a carved wall behind it: one place for each kind, in sight of the hero, whose
// zone has nobody of its own to send
export function createWallGame(places = []) {
  const heard = [];
  const game = createPlayingGame({ io: { sfx: (name) => heard.push(name) } });
  const { x } = game.player;
  const wall = places.map(({ ahead, ...place }) => ({
    y: FLOOR - 6,
    facing: 1,
    zone: 0,
    x: x + ahead,
    ...place,
  }));
  game.wallPlaces = createWallPlaces(wall);
  game.stage.spawnQueue = [];

  return { game, heard };
}

export const chhmar = () => MISSIONS.find((mission) => mission.theme === 'banteayChhmar');
