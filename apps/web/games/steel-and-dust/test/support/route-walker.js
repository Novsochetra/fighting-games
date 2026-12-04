import { MISSIONS } from '../../src/data/missions/index.js';
import { selectMission, startPlay } from '../../src/sim/stage/flow.js';
import { floorBelow } from '../../src/sim/stage/terrain.js';
import { GROUND_Y } from '../../src/config.js';
import { createTestGame, press, release, runTicks, tap } from './test-game.js';
import { stand } from './ride-game.js';

export function routeGame(theme, zoneIndex) {
  const game = createTestGame();
  const mission = MISSIONS.find((one) => one.theme === theme);
  selectMission(game, mission.index);
  startPlay(game);
  game.gateRun = null;

  const zone = mission.zones[zoneIndex];
  Object.assign(game.stage, { zoneIndex, roadFrom: zone.left - 400 });

  return { game, zone, at: (offset) => zone.left + offset };
}

function clearRoad(game) {
  game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');
  Object.assign(game.stage, { spawnQueue: [] });
  game.arena = null;
  game.camera.x = game.player.x - 160;
}

export function startAt(game, x, { onDeck = false } = {}) {
  stand(game, game.player, x);
  if (onDeck) {
    game.player.y = floorBelow(game.terrain, x, -Infinity);
  }

  clearRoad(game);
}

export function step(game, ticks = 1) {
  for (let i = 0; i < ticks; i++) {
    runTicks(game, 1);
    clearRoad(game);
  }
}

function stride(game, { side, pending }) {
  if (pending.length && side * (game.player.x - pending[0]) >= 0 && !game.player.airborne) {
    pending.shift();
    tap(game, 'jump');
    clearRoad(game);
  } else {
    step(game);
  }
}

export function walkTo(game, x, { jumps = [], limit = 900 } = {}) {
  const direction = x > game.player.x ? 'right' : 'left';
  press(game, direction);

  const side = direction === 'right' ? 1 : -1;
  const pending = [...jumps];
  for (let i = 0; i < limit && side * (x - game.player.x) > 0; i++) {
    stride(game, { side, pending });
  }

  release(game, direction);
  step(game, 30);

  return game.player;
}

export const riseOf = (fighter) => GROUND_Y - fighter.y;

export function hop(game, { from = game.player.x, to, settle = 40 }) {
  walkTo(game, from);
  // a second press of the direction soon after the last is a dash, and a running leap is longer
  step(game, settle);

  const direction = to > game.player.x ? 'right' : 'left';
  press(game, direction);
  tap(game, 'jump');
  clearRoad(game);
  for (let i = 0; i < 120 && (game.player.airborne || i < 2); i++) {
    if ((direction === 'right') === game.player.x >= to) {
      release(game, direction);
    }

    step(game);
  }

  release(game, direction);
  step(game, 10);

  return game.player;
}
