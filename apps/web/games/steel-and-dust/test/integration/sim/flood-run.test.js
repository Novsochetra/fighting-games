import { afterAll, afterEach, beforeAll, describe, expect, it } from 'vitest';
import { createMemory, drive, keepAlive } from '../../../dev/tour/src/autopilot/drive.js';
import { seekRide } from '../../../dev/tour/src/timeline/ride-preview.js';
import { seekTo } from '../../../dev/tour/src/timeline/seek.js';
import { FLOOD } from '../../../src/data/flood.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { exitWaiting } from '../../../src/sim/stage/exits.js';
import { floodLevelAt } from '../../../src/sim/stage/flood-level.js';
import { startPlay } from '../../../src/sim/stage/flow.js';
import { floorBelow } from '../../../src/sim/stage/terrain.js';
import { tick } from '../../../src/sim/tick.js';
import { addFloodRoad } from '../../support/flood-road.js';
import { createScenarioGame } from '../../support/game-driver.js';
import { seededRandom } from '../../support/seeded-random.js';

const random = Math.random;
let index;

beforeAll(() => {
  index = addFloodRoad();
});

afterEach(() => {
  Math.random = random;
});

afterAll(() => {
  MISSIONS.pop();
});

function start(seed, partner) {
  Math.random = seededRandom(seed);
  const game = createScenarioGame('moss', index, partner);
  startPlay(game);

  return game;
}

const levels = (game) => MISSIONS[index].zones.map((zone) => floodLevelAt(game, zone.left + 200));

function deepestWading(game) {
  const standing = game.fighters.filter(
    (fighter) => fighter.state !== 'ko' && !fighter.airborne && !fighter.entering,
  );

  return Math.max(
    ...standing.map(({ x, y }) => {
      const floor = 184 - floorBelow(game.terrain, x, y);

      return (floodLevelAt(game, x) ?? -Infinity) - floor;
    }),
  );
}

// the autopilot plays one hero; a second is given the same keys, and stands with him at the lift
function playTo(game, zone, { quickFights = false, limit = 20000 } = {}) {
  const memory = createMemory();
  const track = [];
  let most = -Infinity;
  for (let i = 0; i < limit && game.stage.zoneIndex < zone; i++) {
    keepAlive(game);
    drive(game, memory, { quickFights });
    if (game.partner && exitWaiting(game)) {
      game.partner.x = game.player.x - 20;
    }

    tick(game);
    most = Math.max(most, deepestWading(game));
    track.push(game.player.x, game.terrain.floods[0].level, game.score);
  }

  return { track, most };
}

function stand(game, ticks) {
  for (let i = 0; i < ticks; i++) {
    game.player.invincible = 9;
    for (const enemy of game.fighters.filter(({ side, def }) => side === 'enemy' && !def.boss)) {
      enemy.hp = enemy.maxHp;
    }

    tick(game);
  }
}

describe('a run up the flood road', () => {
  it('is won, and never leaves anyone standing out of his depth', () => {
    for (const seed of [1, 2, 3]) {
      const game = start(seed);
      const { most } = playTo(game, 2);
      expect(game.stage.zoneIndex, `seed ${seed}`).toBe(2);
      expect(most, `seed ${seed}`).toBeLessThanOrEqual(FLOOD.wade);
    }
  });

  it('is won by two heroes too', () => {
    const game = start(5, 'ember');
    game.partner.input = game.input;
    const { most } = playTo(game, 2, { quickFights: true });
    expect(game.stage.zoneIndex).toBe(2);
    expect(most).toBeLessThanOrEqual(FLOOD.wade);
  });

  it('replays the same to the last bit', () => {
    expect(playTo(start(7), 1).track).toEqual(playTo(start(7), 1).track);
  });

  it('climbs in a long fight to the level its end brings, and no further', () => {
    const game = start(3);
    seekTo(game, MISSIONS[index], 500);
    stand(game, 60 * 180);
    expect(game.stage.waveIndex).toBe(0);
    expect(levels(game)[0]).toBe(12);
  });

  it('stands on a seek where a run would have it, forward and back, and all through a ride', () => {
    const game = start(1);
    const mission = MISSIONS[index];
    const seen = [1240, 450, 2160].map((x) => {
      seekTo(game, mission, x);

      return levels(game).slice(0, 2);
    });
    expect(seen).toEqual([
      [28, -12],
      [-8, -12],
      [54, 8],
    ]);

    seekRide(game, mission, { zone: 0, share: 0.5 });
    expect(game.stage.exit.phase).toBe('ride');
    expect(levels(game).slice(0, 2)).toEqual([54, -12]);
  });

  it('is raised by a boss who turns, and let go once he is down', () => {
    const game = start(2);
    seekTo(game, MISSIONS[index], MISSIONS[index].zones[2].left + 150);
    stand(game, 200);
    expect(levels(game)[2]).toBe(44);

    game.boss.hp = game.boss.maxHp * 0.3;
    stand(game, 400);
    expect(levels(game)[2]).toBe(52);

    game.lootTime = 1;
    stand(game, 400);
    expect(levels(game)[2]).toBe(38);
  });
});
