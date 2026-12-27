import { VIEW_WIDTH } from '../../../../src/config.js';
import { settleFloods } from '../../../../src/sim/hazards/flood-rise.js';
import { settleSlabs } from '../../../../src/sim/hazards/false-naga-stones.js';
import { floorAt } from '../../../../src/sim/stage/ride.js';
import { putBack } from './put-back.js';
import { reachableX, roadStartAt, zoneIndexAt } from './road.js';
import { placeDecks } from './seek-decks.js';
import { settleTopples } from './settle-topples.js';

// the camera keeps the hero this far into the screen, as the game's own camera does
const HERO_ON_SCREEN = 0.42;

export function placeHero(game, x) {
  const hero = game.player;
  Object.assign(hero, { x, vx: 0, vy: 0, airborne: false });
  Object.assign(hero, { state: 'idle', move: null, stateTime: 0 });
  hero.y = floorAt(game.terrain, x);
}

// the hero goes to x as if the road before it had been walked: the zones behind are done, the
// one he stands in starts again as he walks on, and nothing he left behind follows him
export function seekTo(game, mission, x) {
  const to = reachableX(mission, x);
  const roadFrom = roadStartAt(mission, to);

  game.fighters = game.fighters.filter((fighter) => fighter.side !== 'enemy');
  Object.assign(game, { projectiles: [], shockwaves: [], arena: null, banner: null, boss: null });
  game.wingShadow = null;
  Object.assign(game.stage, { spawnQueue: [], exit: null, landed: null, roadFrom });
  game.stage.zoneIndex = zoneIndexAt(mission, to);
  putBack(game, mission);

  settleTopples(game, mission, to);
  settleSlabs(game);
  placeDecks(game, mission, to);
  placeHero(game, to);
  settleFloods(game, to);

  const cameraX = to - VIEW_WIDTH * HERO_ON_SCREEN;
  game.camera.x = Math.min(Math.max(cameraX, roadFrom), mission.length - VIEW_WIDTH);

  return to;
}
