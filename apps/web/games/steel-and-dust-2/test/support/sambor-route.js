import { FENCE } from '../../src/data/lake-hazards.js';
import { MISSIONS } from '../../src/data/missions/index.js';
import { selectMission, startPlay } from '../../src/sim/stage/flow.js';
import { floorBelow } from '../../src/sim/stage/terrain.js';
import { tick } from '../../src/sim/tick.js';
import { stand } from './ride-game.js';
import { createTestGame } from './test-game.js';

export const SAMBOR = MISSIONS.find((one) => one.theme === 'samborPreiKuk');
export const zoneOf = (scene) => SAMBOR.zones.findIndex((zone) => zone.scene === scene);

const LOOK_AHEAD = 14;
const STEP_UP = 8;
const JUMP_UP = 32;

// the zone with its waves beaten, nobody in hiding and its palisade down, so only its ground is tried
export function clearedZone(index) {
  const game = createTestGame();
  selectMission(game, SAMBOR.index);
  startPlay(game);
  game.gateRun = null;

  const zone = SAMBOR.zones[index];
  Object.assign(game.stage, { zoneIndex: index, waveIndex: zone.waves.length - 1, spawnQueue: [] });
  game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');
  game.covers.forEach((cover) => Object.assign(cover, { hider: null }));
  game.fences.forEach((fence) => Object.assign(fence, { hits: FENCE.hits }));

  return { game, zone };
}

function step(game, direction, reach) {
  const hero = game.player;
  const spot = hero.x + direction * LOOK_AHEAD;
  const ahead = floorBelow(game.terrain, spot, hero.y - reach);
  const blocked = Math.abs(hero.y - ahead) > STEP_UP;

  game.input.held.right = direction > 0;
  game.input.held.left = direction < 0;
  game.input.pressed.jump = blocked && !hero.airborne;
  game.input.held.jump = game.input.pressed.jump;
  game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');
  game.stage.spawnQueue = [];

  tick(game);
}

// only a player's own inputs, so a gap he cannot cross fails the walk: he jumps where the floor
// ahead rises or falls by more than a step. `low` keeps him off the decks over his head
export function walk(game, to, { low = false, limit = 6000 } = {}) {
  const hero = game.player;
  const direction = Math.sign(to - hero.x);
  for (let i = 0; i < limit && (to - hero.x) * direction > 0; i++) {
    step(game, direction, low ? 0 : JUMP_UP);
  }

  Object.assign(game.input.held, { left: false, right: false });

  return hero.x;
}

export function walkZone(index, { from, to, ...how }) {
  const { game, zone } = clearedZone(index);
  stand(game, game.player, zone.left + from);
  Object.assign(game, { arena: null, camera: { ...game.camera, x: zone.left } });

  return { game, zone, reached: walk(game, zone.left + to, how) - zone.left };
}
